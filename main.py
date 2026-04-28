from turtle import Turtle, Screen
import random
import time
import tkinter as tk
from tkinter import messagebox

# Constants (Configuration)
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 400
FINISH_LINE_X = 230
START_LINE_X = -230
TURTLE_COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
Y_POSITIONS = [-75, -50, -25, 0, 25, 50]

def setup_screen():
    """Initializes the game screen and draws the finish line."""
    screen = Screen()
    screen.setup(width=SCREEN_WIDTH, height=SCREEN_HEIGHT)
    screen.title("🐢 Turtle Race 🐢")
    
    # Draw Finish Line
    referee = Turtle()
    referee.hideturtle()
    referee.penup()
    referee.goto(FINISH_LINE_X, SCREEN_HEIGHT // 2)
    referee.pendown()
    referee.goto(FINISH_LINE_X, -SCREEN_HEIGHT // 2)
    referee.penup()
    referee.goto(FINISH_LINE_X, (-SCREEN_HEIGHT // 2) + 20)
    referee.write(" FINISH", align="left", font=("Arial", 12, "bold"))
    
    return screen

def create_turtles():
    """Creates and positions all racer turtles."""
    turtles = []
    
    COLOR_MAP = {
        "red": "red",
        "orange": "orange",
        "yellow": "gold",
        "green": "green",
        "blue": "blue",
        "purple": "purple"
    }
    
    for index, color_name in enumerate(TURTLE_COLORS):
        racer = Turtle(shape="turtle")
        draw_color = COLOR_MAP.get(color_name, color_name)
        racer.color(draw_color)
        racer.penup()
        racer.goto(x=START_LINE_X, y=Y_POSITIONS[index])
        turtles.append(racer)
    return turtles

def get_user_bet(screen):
    """Handles user input with validation."""
    while True:
        user_bet = screen.textinput(
            title="🎰 Make your bet!", 
            prompt=f"Which turtle will win? Enter a color:\n{', '.join(TURTLE_COLORS)}"
        )
        
        if user_bet is None:  # User clicked Cancel
            return None
            
        user_bet = user_bet.lower().strip()
        if user_bet in TURTLE_COLORS:
            return user_bet
        else:
            root = tk.Tk()
            root.withdraw()  # Hide the main window
            messagebox.showerror("Invalid Input", f"Please enter a valid color: {', '.join(TURTLE_COLORS)}")
            root.destroy()  # Close the error dialog
            continue

def start_race(turtles, finish_line_x):
    """Runs the race logic."""
    is_race_on = True
    while is_race_on:
        for turtle in turtles:
            # Random move between 0 and 10 steps
            distance = random.randint(0, 10)
            turtle.forward(distance)
            
            # Check for winner
            if turtle.xcor() > finish_line_x:
                is_race_on = False
                winning_index = turtles.index(turtle)
                return TURTLE_COLORS[winning_index]
        
        # Small delay to make the race visible (removes flicker)
        time.sleep(0.05) 

def ask_play_again():
    """Asks the user if they want to play again."""
    root = tk.Tk()
    root.withdraw()
    root.attributes('-topmost', True)
    response = messagebox.askyesno("Race Again?", "Do you want to race again?")
    root.destroy()
    return response

def main():
    """Main execution flow."""
    playing = True
    while playing:
        screen = setup_screen()
        turtles = create_turtles()
    
        user_bet = get_user_bet(screen)
    
        if user_bet is None:
            break  # Exit if user cancels the bet input
        
        winning_color = start_race(turtles, FINISH_LINE_X)
        
        # Final Result Display
        message = ""
        if user_bet == winning_color:
            message = f"🎉 You won! The {winning_color} turtle is the winner!"
            print(message)
        else:
            message = f"😅 You lost! The {winning_color} turtle won."
            print(message)
            
        # Show result on screen
        result_turtle = Turtle()
        result_turtle.hideturtle()
        result_turtle.penup()
        result_turtle.goto(0, 150)
        result_turtle.write(message, align="center", font=("Arial", 16, "bold"))
        
        if not ask_play_again():
            playing = False
        screen.clear()  # Clear the screen for the next race
        
    screen.bye()  # Close the current screen before starting a new one

if __name__ == "__main__":
    main()