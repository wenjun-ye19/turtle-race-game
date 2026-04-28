# 🐢 Turtle Race Game

A interactive turtle racing game built with Python's `turtle` graphics and `tkinter` interface. Users place bets on their favourite colour, watch the race unfold, and receive instant feedback on their wagers.

## 🚀 Features

- **Interactive Betting System**: Validates user input against available colours with custom error dialogs for invalid entries.
- **Smart Colour Mapping**: Renders the "yellow" turtle as **"gold"** for better visual contrast on modern displays, while maintaining logical consistency in game messages (i.e., messages always refer to it as "yellow").
- **Replayability**: Seamless "Play Again" loop that clears the canvas completely between races, preventing graphical artifacts.
- **Robust Error Handling**: Graceful exit handling if the user cancels the input dialog.
- **Cross-Platform Compatibility**: Runs on any system with Python 3.x installed.

## 🛠️ Technical Highlights

- **Decoupled Logic & Presentation**: Uses a dictionary mapping (`COLOR_MAP`) to separate internal game logic (colour names) from visual rendering (hex/standard names), ensuring data integrity.
- **Event-Driven UI**: Leverages `tkinter` messagebox for user alerts and confirmations.
- **State Management**: Implements a clean reset mechanism (`screen.clear()`) to manage game state across multiple rounds without graphical glitches.

## 🎮 How to Play

1. **Run the Script**:

   ```bash
   python main.py

   ```

2. Place Your Bet:

- A dialog box will appear asking you to choose a winner.
- Enter one of the following colours: red, orange, yellow, green, blue, or purple.

3. Watch the Race:

- The turtles will race towards the finish line with randomised speeds.

4. Result:

- The winner is announced on-screen and in the console.
- Choose to race again or exit.
