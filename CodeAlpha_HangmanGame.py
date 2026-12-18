import random

# -----------------------------------------
# CODEALPHA INTERNSHIP - TASK 1
# PROJECT: HANGMAN GAME
# -----------------------------------------

words = ["python", "hangman", "computer", "program", "developer"]

secret_word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_attempts = 6

print("\n" + "=" * 40)
print("          WELCOME TO HANGMAN")
print("=" * 40)

print("\nGuess the hidden word one letter at a time.")
print("You are allowed a maximum of 6 wrong guesses.")
print("Choose your letters carefully. Good luck!\n")


while wrong_guesses < max_attempts:

    # Display the current word
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter.upper() + " "
        else:
            display_word += "_ "

    print("\n" + "-" * 40)
    print("WORD          :", display_word.strip())
    print("WRONG GUESSES :", wrong_guesses, "/", max_attempts)
    print("CHANCES LEFT  :", max_attempts - wrong_guesses)

    # Display previously guessed letters
    if guessed_letters:
        print("GUESSED LETTERS:", ", ".join(guessed_letters).upper())
    else:
        print("GUESSED LETTERS: None")

    print("-" * 40)

    # Check whether the player has guessed the word
    if "_" not in display_word:
        break

    guess = input("\nEnter a letter: ").strip().lower()

    # Validate user input
    if len(guess) != 1 or guess not in "abcdefghijklmnopqrstuvwxyz":
        print("Invalid input! Please enter one English letter (A-Z).")
        continue

    # Check whether the letter was already guessed
    if guess in guessed_letters:
        print("You already guessed this letter. Try another one!")
        continue

    # Store the guessed letter
    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct guess! Great job!")
    else:
        wrong_guesses += 1
        print("Wrong guess! Try again.")
        print("Remaining chances:", max_attempts - wrong_guesses)

final_word = ""

for letter in secret_word:
    if letter in guessed_letters:
        final_word += letter.upper() + " "
    else:
        final_word += "_ "

print("\n" + "=" * 40)
print("             GAME RESULT")
print("=" * 40)

print("FINAL WORD:", final_word.strip())

if "_" not in final_word:
    print("\nCONGRATULATIONS! YOU WON!")
    print("You guessed the correct word!")
else:
    print("\nGAME OVER!")
    print("The correct word was:", secret_word.upper())

print("\nThank you for playing Hangman!")
print("=" *40)