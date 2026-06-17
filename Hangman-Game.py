#Hangman-Game
import random

#Basic-outlook-structure-of-the-codeflow
#1.Choose-a-random-word-from-a-list-of-words
#2.Display-the-word-with-underscores-for-each-letter
#3.Ask-the-user-to-guess-a-letter
#4.If-the-letter-is-in-the-word,-reveal-its-position(s)
#5.If-the-letter-is-not-in-the-word,-decrease-the-number-of-lives
#6.Repeat-steps-3-to-5-until-the-user-guesses-the-word-or-runs-out-of-lives

def choose_random_word():
    words = ["python", "laughter", "invisible", "rizz", "Labyrinth", "Cascade"]
    return random.choice(words)

def display_word(word, guessed_letters):
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    return display.strip()

def play_hangman():
    secret_word = choose_random_word().lower()
    unique_letters = set(secret_word)
    guessed_letters = set()
    lives = 6
    print("\n========Welcome to Hangman!========")
    while lives > 0:
        print("\nWord: " + display_word(secret_word, guessed_letters))
        print("Remaining Lives: " + str(lives))
        guess = input("Guess a letter: ").lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter. Try again.")
        elif guess in secret_word:
            guessed_letters.add(guess)
            match_count = secret_word.count(guess)
            if match_count > 1:
                print("Good guess! '" + guess + "' appears " + str(match_count) + " times.")
            else:
                print("Good guess!")
        else:
            guessed_letters.add(guess)
            lives -= 1
            print("Wrong guess! Lives left: " + str(lives))
        if unique_letters.issubset(guessed_letters):
            print("\nCongratulations! You've guessed the word: " + secret_word)
            break
    else:
        print("\nGame Over! The word was: " + secret_word)

    
while True:

    play_hangman()

    choice = input("\nDo you want to play again? (yes/no): ").lower()

    if choice != "yes":
        print("\nThanks for playing! Goodbye!")
        break
