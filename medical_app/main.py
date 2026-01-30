from fastapi import FastAPI, HTTPException
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Time
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from datetime import datetime, timedelta
from fastapi.responses import StreamingResponse
import csv
from io import StringIO
import schedule
import time
import threading

app = FastAPI()

# Database setup
SQLALCHEMY_DATABASE_URL = "sqlite:///./clinic.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Doctor(Base):
    __tablename__ = "doctors"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    specialty = Column(String)
    working_days = Column(String)
    working_start = Column(Time)
    working_end = Column(Time)

class Patient(Base):
    __tablename__ = "patients"
    ssn = Column(String, primary_key=True)
    name = Column(String)

class Slot(Base):
    __tablename__ = "slots"
    id = Column(Integer, primary_key=True)
    doctor_id = Column(Integer, ForeignKey("doctors.id"))
    start_time = Column(Time)
    end_time = Column(Time)
    is_booked = Column(Integer)

class Booking(Base):
    __tablename__ = "bookings"
    id = Column(Integer, primary_key=True)
    patient_ssn = Column(String, ForeignKey("patients.ssn"))
    slot_id = Column(Integer, ForeignKey("slots.id"))
    status = Column(String)
    cancel_reason = Column(String)

class Review(Base):
    __tablename__ = "reviews"
    id = Column(Integer, primary_key=True)
    doctor_id = Column(Integer, ForeignKey("doctors.id"))
    patient_ssn = Column(String, ForeignKey("patients.ssn"))
    rating = Column(Integer)
    comment = Column(String)

Base.metadata.create_all(bind=engine)

# Endpoints
@app.post("/doctors/{doctor_id}/availability")
def set_availability(doctor_id: int, days: str, start: str, end: str):
    db = SessionLocal()
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    if not doctor:
        raise HTTPException(404, "Doctor not found")
    doctor.working_days = days
    doctor.working_start = start
    doctor.working_end = end
    db.commit()
    db.close()
    return {"message": "Availability set"}

@app.get("/doctors/{doctor_id}/slots")
def get_doctor_slots(doctor_id: int, date: str):
    db = SessionLocal()
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    if not doctor:
        raise HTTPException(404, "Doctor not found")
    # Generate slots
    date_obj = datetime.strptime(date, "%Y-%m-%d").date()
    day_name = date_obj.strftime("%a").lower()
    if day_name not in doctor.working_days.split(","):
        return {"message": "Doctor not available on this day"}
    start = datetime.combine(date_obj, doctor.working_start)
    end = datetime.combine(date_obj, doctor.working_end)
    slot_duration = timedelta(minutes=30)
    slots = []
    while start + slot_duration <= end:
        slots.append({
            "start": start.strftime("%H:%M"),
            "end": (start + slot_duration).strftime("%H:%M"),
            "is_booked": False
        })
        start += slot_duration
    return slots

@app.post("/slots/{slot_id}/book")
def book_slot(slot_id: int, patient_ssn: str):
    db = SessionLocal()
    slot = db.query(Slot).filter(Slot.id == slot_id, Slot.is_booked == False).first()
    if not slot:
        raise HTTPException(400, "Slot unavailable")
    booking = Booking(patient_ssn=patient_ssn, slot_id=slot_id, status='booked')
    slot.is_booked = True
    db.add(booking)
    db.commit()
    db.close()
    return {"message": "Booking created"}

@app.post("/bookings/{booking_id}/cancel")
def cancel_booking(booking_id: int, reason: str):
    db = SessionLocal()
    booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if not booking:
        raise HTTPException(404, "Booking not found")
    booking.status = 'cancelled'
    booking.cancel_reason = reason
    db.commit()
    db.close()
    return {"message": "Booking cancelled"}

@app.get("/reports/successful-visits/csv")
def successful_visits_csv(start_date: str = None, end_date: str = None, doctor_id: int = None):
    db = SessionLocal()
    query = db.query(Booking, Slot, Doctor, Patient).join(Slot).join(Doctor).join(Patient).filter(Booking.status == 'completed')
    if start_date:
        query = query.filter(Slot.start_time >= start_date)
    if end_date:
        query = query.filter(Slot.start_time <= end_date)
    if doctor_id:
        query = query.filter(Doctor.id == doctor_id)
    visits = query.all()
    data = [
        {"Доктур": d.name, "Дата": s.start_time.strftime("%Y-%m-%d %H:%M"), "Пациент": p.name}
        for b, s, d, p in visits
    ]
    output = StringIO()
    writer = csv.DictWriter(output, fieldnames=["Доктур", "Дата", "Пациент"])
    writer.writeheader()
    writer.writerows(data)
    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=successful_visits.csv"}
    )

# Reminder scheduler
def send_reminders():
    db = SessionLocal()
    bookings = db.query(Booking, Slot, Doctor, Patient).join(Slot).join(Doctor).join(Patient).filter(Slot.start_time == datetime.now() + timedelta(days=1)).all()
    for b, s, d, p in bookings:
        print(f"Reminder: {p.name} has appointment with Dr. {d.name} tomorrow at {s.start_time}")
    db.close()

def start_scheduler():
    schedule.every().day.at("08:00").do(send_reminders)
    while True:
        schedule.run_pending()
        time.sleep(1)

threading.Thread(target=start_scheduler).start()