import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
import os

def run_game1():
    game1_path = os.path.join(os.getcwd(), 'game1.py')
    if os.path.exists(game1_path):
        subprocess.run([sys.executable, game1_path])
    else:
        messagebox.showerror("Ошибка", f"Файл не найден: {game1_path}")

def run_game2():
    game2_path = os.path.join(os.getcwd(), 'поле игра.py')
    if os.path.exists(game2_path):
        subprocess.run([sys.executable, game2_path])
    else:
        messagebox.showerror("Ошибка", f"Файл не найден: {game2_path}")

root = tk.Tk()
root.title("Game Launcher")
root.geometry("300x200")

tk.Button(root, text="Запустить Пятнашки", command=run_game1).pack(pady=20)
tk.Button(root, text="Запустить Поле Чудес", command=run_game2).pack(pady=20)

root.mainloop()

#изменено