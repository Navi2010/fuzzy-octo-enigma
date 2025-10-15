import tkinter as tk
import random

def play_rock():
    play("Rock")

def play_paper():
    play("Paper")

def play_scissors():
    play("Scissors")

def play(user_choice):
    choices = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(choices)
    
    if user_choice == computer_choice:
        result = "It's a Tie 😐"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result = "You Win! 🎉"
    else:
        result = "Computer Wins! 💻"
    
    label_result.config(text=f"Your Choice: {user_choice}\nComputer's Choice: {computer_choice}\nResult: {result}")

# create main window
root = tk.Tk()
root.title("Rock-Paper-Scissors Game ✊✋✌️")
root.geometry("400x300")

# instruction label
tk.Label(root, text="Choose Rock, Paper, or Scissors:", font=("Arial", 12)).pack(pady=10)

# buttons for user choices
frame_buttons = tk.Frame(root)
frame_buttons.pack(pady=10)

tk.Button(frame_buttons, text="Rock", width=10, command=play_rock).grid(row=0, column=0, padx=5)
tk.Button(frame_buttons, text="Paper", width=10, command=play_paper).grid(row=0, column=1, padx=5)
tk.Button(frame_buttons, text="Scissors", width=10, command=play_scissors).grid(row=0, column=2, padx=5)

# result label
label_result = tk.Label(root, text="", font=("Arial", 12), fg="blue")
label_result.pack(pady=20)

# run the app
root.mainloop()
