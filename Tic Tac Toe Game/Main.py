# Tic Tac Toe Game 

import tkinter as tk
from tkinter import messagebox

# ----- Game state -----
current_player = "X"
winner = False
buttons = []

# ----- Winner check -----
def check_winner():
    global winner
    winning_combos = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],   # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],   # cols
        [0, 4, 8], [2, 4, 6]               # diagonals
    ]

    for combo in winning_combos:
        b0, b1, b2 = buttons[combo[0]], buttons[combo[1]], buttons[combo[2]]
        if b0["text"] == b1["text"] == b2["text"] != " ":
            # Highlight winning cells
            b0.config(bg="green")
            b1.config(bg="green")
            b2.config(bg="green")
            winner = True
            messagebox.showinfo("Tic-Tac-Toe", f"Player {b0['text']} wins! 🙂")
            root.after(100, root.quit)  # close gracefully after showing dialog
            return

# ----- Draw check -----
def check_draw():
    if not winner and all(btn["text"] != " " for btn in buttons):
        messagebox.showinfo("Tic-Tac-Toe", "It's a draw! 😐")
        root.after(100, root.quit)

# ----- Handle a click -----
def button_click(index):
    global current_player
    if winner:
        return
    if buttons[index]["text"] == " ":
        buttons[index]["text"] = current_player
        check_winner()
        if not winner:
            # Switch turn
            current_player = "O" if current_player == "X" else "X"
            turn_label.config(text=f"Player {current_player}'s turn")
            check_draw()

# ----- UI -----
root = tk.Tk()
root.title("Tic-Tac-Toe")

turn_label = tk.Label(root, text=f"Player {current_player}'s turn", font=("Arial", 16))
turn_label.grid(row=0, column=0, columnspan=3, pady=(10, 10))

# Create 3x3 grid of buttons
for i in range(9):
    btn = tk.Button(
        root,
        text=" ",
        font=("Arial", 24),
        width=6,
        height=2,
        command=lambda i=i: button_click(i)
    )
    btn.grid(row=1 + i // 3, column=i % 3, padx=4, pady=4)
    buttons.append(btn)

root.mainloop()
