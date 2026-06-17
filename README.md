# 🎮 Hangman Game

A command-line implementation of the classic Hangman game built using Python. The player must guess a randomly selected word one letter at a time before running out of lives.

## 🚀 Features

* Random word selection from a predefined word list
* Letter-by-letter guessing
* Input validation for incorrect entries
* Duplicate guess detection
* Multiple lives system
* Handles words containing repeated letters
* Replay option to play multiple rounds
* Displays remaining lives after each guess

## 🛠️ Technologies Used

* Python 3
* Random Module
* Functions
* Loops
* Sets
* Conditional Statements
* User Input Handling

## 📂 Project Structure

```text
CodeAlpha_HangmanGame
│
├── hangman.py
├── README.md
└── screenshots/
```

## ▶️ How to Run

1. Clone the repository:

```bash
git clone https://github.com/your-username/CodeAlpha_HangmanGame.git
```

2. Navigate to the project folder:

```bash
cd CodeAlpha_HangmanGame
```

3. Run the program:

```bash
python hangman.py
```

## 🎯 How to Play

1. The program randomly selects a word.
2. The word is displayed as underscores (`_`) representing hidden letters.
3. Enter one letter at a time to guess the word.
4. Correct guesses reveal the letter's position(s).
5. Incorrect guesses reduce the number of remaining lives.
6. Win by guessing all letters before running out of lives.
7. After the game ends, choose whether to play again.

## 💻 Sample Gameplay

```text
======== Welcome to Hangman! ========

Word: _ _ _ _ _ _
Remaining Lives: 6

Guess a letter: a
Good guess!

Word: _ a _ _ _ _ _
Remaining Lives: 6

Guess a letter: z
Wrong guess! Lives left: 5

Guess a letter: b
Good guess!

Congratulations! You've guessed the word: labyrinth
```

## 🎯 Learning Outcomes

Through this project, I practiced:

* Using Python functions
* Working with loops and conditions
* Using sets to track unique letters and guesses
* Input validation techniques
* Implementing game logic
* Managing program flow and replay functionality

## 📜 Internship Task

This project was developed as part of the Python Programming Internship at CodeAlpha.

## 👩‍💻 Author

Riya Patel
