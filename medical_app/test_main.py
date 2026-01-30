from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_cancel_booking():
    # Create booking
    response = client.post("/slots/1/book?patient_ssn=1120820190001")
    assert response.status_code == 200

    # Get booking ID
    response = client.get("/patients/1120820190001/bookings")
    booking_id = response.json()[0]["id"]

    # Cancel booking
    response = client.post(f"/bookings/{booking_id}/cancel?reason=test")
    assert response.status_code == 200
    assert response.json() == {"message": "Booking cancelled"}