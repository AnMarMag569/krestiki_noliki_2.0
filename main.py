import tkinter as tk
from tkinter import messagebox

window = tk.Tk()
window.title("КРЕСТИКИ-НОЛИКИ")
window.geometry("600x600")
window.configure(bg="lightgray")   # цвет основного поля

current_player = "X"
buttons = []

# Рамка для игрового поля
board_frame = tk.Frame(window, bg="lightgray")
board_frame.place(relx=0.5, rely=0.5, anchor="center")


def check_winner():
    for i in range(3):
        if buttons[i][0]["text"] == buttons[i][1]["text"] == buttons[i][2]["text"] != "":
            return True

        if buttons[0][i]["text"] == buttons[1][i]["text"] == buttons[2][i]["text"] != "":
            return True

    if buttons[0][0]["text"] == buttons[1][1]["text"] == buttons[2][2]["text"] != "":
        return True

    if buttons[0][2]["text"] == buttons[1][1]["text"] == buttons[2][0]["text"] != "":
        return True

    return False


def check_draw():
    for i in range(3):
        for j in range(3):
            if buttons[i][j]["text"] == "":
                return False

    return True


def reset_game():
    global current_player

    for i in range(3):
        for j in range(3):
            buttons[i][j]["text"] = ""

    current_player = "X"


def on_click(row, col):
    global current_player

    if buttons[row][col]["text"] != "":
        return

    buttons[row][col]["text"] = current_player

    if check_winner():
        messagebox.showinfo("Игра окончена", f"Игрок {current_player} победил!")
        reset_game()
        return

    if check_draw():
        messagebox.showinfo("Игра окончена", "НИЧЬЯ")
        reset_game()
        return

    current_player = "O" if current_player == "X" else "X"


for i in range(3):
    row = []
    for j in range(3):
        btn = tk.Button(
            board_frame,
            text="",
            font=("Arial", 25, "bold"),
            width=4,
            height=2,
            bg="lightblue",          # цвет кнопки
            fg="darkblue",           # цвет X и O
            activebackground="#87CEFA",
            activeforeground="darkblue",
            command=lambda r=i, c=j: on_click(r, c)
        )
        btn.grid(row=i, column=j, padx=3, pady=3)
        row.append(btn)

    buttons.append(row)


window.mainloop()
