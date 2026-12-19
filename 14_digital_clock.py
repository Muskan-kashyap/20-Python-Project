import tkinter as tk
import time
from time import strftime

def update_clock():
    current_time = strftime("%H:%M:%S %p \n %D")
    clock_label.config(text=current_time)
    clock_label.after(1000, update_clock)   
root = tk.Tk()
root.title("Digital Clock")
clock_label = tk.Label(root, font=("Arial", 50), bg="black", fg="white")
clock_label.pack(padx=20, pady=20)
update_clock()
root.mainloop()

