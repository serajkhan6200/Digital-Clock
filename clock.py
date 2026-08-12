import time
import tkinter as tk

root = tk.Tk()
root.title("Digital Clock")
root.geometry("600x400")
root.configure(background="#53BA9A")

def current_time():
    string = time.strftime("%I:%M:%S %p")
    day = time.strftime("%A")
    date = time.strftime("%d/%m/%Y")

    clock_label.config(text=string)
    day_label.config(text=day)
    date_label.config(text=date)

    root.after(1000, current_time)

frame = tk.Frame(root, background="#53BA9A")
frame.pack(expand=True)

clock_label = tk.Label(
    frame,
    font=("Serif", 40, "bold"),
    background="#53BA9A",
    foreground="white"
)
clock_label.pack()

day_label = tk.Label(
    frame,
    font=("Arial", 16, "bold"),
    background="#53BA9A",
    foreground="white"
)
day_label.pack(pady=5)

date_label = tk.Label(
    frame,
    font=("Arial", 14),
    background="#53BA9A",
    foreground="white"
)
date_label.pack()

author_label = tk.Label(
    frame,
    text="Created by Mohammad Serajuddin",
    font=("Arial", 10),
    background="#C2CBE0",
    foreground="red"
)
author_label.pack(pady=15)
current_time()
root.mainloop()