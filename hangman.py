"""Although Hangman may sound rather simple, you need to consider a few key points, such as:
You need to set a maximum limit for guesses.
The player needs to be notified about the remaining number of guesses.
Your player needs to be able to input their guesses.
To get started, you need a way to generate random words to be guessed.
The best way is to simply create a separate text file where you store the words or short phrases."""
import random

selections = ['victory', 'friends', 'love', 'communication', 'triangle']
def get_word():
    word = random.choice(selections)
    return word.upper()

def play(word):
    word_completion = "_" * len(word)
    guessed = False
    guessed_letters = []
    guessed_words = []
    tries = 6
    print("Let's play Hangman!")
    print(word_completion)

    while not guessed and tries > 0:
        guess = input("Please, guess a letter or word: ").upper()
        if len(guess) == 1 and guess.isalpha():
            if guess in guessed_letters:
                print("You already guessed the letter", guess)
            elif guess not in word:
                print(guess, "is not in the word")
                tries -= 1
                guessed_letters.append(guess)
            else:
                print("Good job,", guess, "is the word")
                guessed_letters.append(guess)
                word_as_list = list(word_completion)
                indices = [i for i, letter in enumerate(word) if letter == guess]
                for index in indices:
                    word_as_list[index] = guess
                word_completion = ''.join(word_as_list)
                if "_" not in word_completion:
                    guessed = True
        elif len(guess) == len(word) and guess.isalpha():
            if guess in guessed_words:
                print("You already guessed the word")
            elif guess != word:
                print(guess, "is not the word")
                tries -= 1
                guessed_words.append(guess)
            else:
                guessed = True
                word_completion = word
        else:
            print("Not a valid guess.")
        print(word_completion)
        print("\n")
    if guessed:
        print("Congrats, you guessed the word!")
    else:
        print("Sorry, you ran out of tries. The word was ", word)


def main():
    word = get_word()
    play(word)
    while input("Play again? (Y/N) ").upper() == "Y":
        word = get_word()
        play(word)

if __name__ == "__main__":
    main()