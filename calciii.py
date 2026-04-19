import tkinter as tk
import math

# ---------- Functions ----------

def click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def square_root():
    try:
        value = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, math.sqrt(value))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def square():
    try:
        value = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, value ** 2)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def sine():
    try:
        value = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, math.sin(math.radians(value)))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def cosine():
    try:
        value = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, math.cos(math.radians(value)))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def tangent():
    try:
        value = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, math.tan(math.radians(value)))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def log():
    try:
        value = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, math.log10(value))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# ---------- UI ----------

root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("320x500")
root.resizable(False, False)

# Entry (display)
entry = tk.Entry(root, font=("Arial", 20), bd=5, relief=tk.RIDGE, justify="right")
entry.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=10, pady=10)

# Grid configuration
for i in range(8):
    root.grid_rowconfigure(i, weight=1)
for j in range(4):
    root.grid_columnconfigure(j, weight=1)

# Button helper
def create_button(text, row, col, command):
    tk.Button(root, text=text, font=("Arial", 14),
              command=command).grid(row=row, column=col,
                                    sticky="nsew", padx=5, pady=5)

# Basic buttons
buttons = [
    ('7','8','9','/'),
    ('4','5','6','*'),
    ('1','2','3','-'),
    ('0','.','=','+')
]

row_num = 1
for row in buttons:
    col_num = 0
    for btn in row:
        if btn == "=":
            create_button(btn, row_num, col_num, calculate)
        else:
            create_button(btn, row_num, col_num, lambda x=btn: click(x))
        col_num += 1
    row_num += 1

# Scientific buttons
create_button("√", row_num, 0, square_root)
create_button("x²", row_num, 1, square)
create_button("sin", row_num, 2, sine)
create_button("cos", row_num, 3, cosine)

row_num += 1
create_button("tan", row_num, 0, tangent)
create_button("log", row_num, 1, log)
create_button("C", row_num, 2, clear)

# Run app
root.mainloop()