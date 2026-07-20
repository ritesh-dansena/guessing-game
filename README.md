# 🎯 Terminal Number Guessing Game

A clean, production-ready CLI number guessing game built using Python. This project highlights simple algorithmic tracking, loop control optimization, and strict input validation loops to avoid code exceptions.

---

## 🚀 Key Features

- **Dynamic Range Generation:** Randomly generates a target secret integer between 1 and 50 using Python's native `random` utility.
- **Limited Turn Mechanics:** Restricts the user to 5 distinct guess validation turns to introduce a survival/score loop difficulty.
- **Exception Boundary Guardrails:** Implements interactive user validation loops (`try-except`) to safely process inputs and intercept invalid string selections without crashing the software execution stack.
- **Directional UI Prompts:** Provides clear higher/lower contextual advice strings to assist the player's arithmetic approach strategy dynamically.

---

## 🛠️ Code Highlight

Instead of executing an uncontrolled loop vector, this script relies on structural flow loops that check input conditions early to preserve engine health:

```python
try:
    guess = int(input("Enter your guess: "))
except ValueError:
    print("❌ Invalid input! Please enter a valid number.\n")
    continue
```

---

## 📦 Workspace Layout & Setup

### 1. Project Map Structure
```text
guessing-game/
├── .gitignore
├── guessing_game.py
└── README.md
```

### 2. Native Script Execution
Fire up your target operational terminal or native IDE control pane and type:
```bash
python guessing_game.py
```

---

## 💡 Engine Sample Terminal Flow

```text
🎯 WELCOME TO THE NUMBER GUESSING GAME! 🎯

I am thinking of a number between 1 and 50.
You have exactly 5 attempts to guess it right.

❤️  Attempts left: 5
Enter your guess: 25
🔼 Your guessed number is too high. Try a lower number.

❤️  Attempts left: 4
Enter your guess: 12
🎊 Congratulations! You guessed the number 12 correctly.
```