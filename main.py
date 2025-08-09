import tkinter as tk
from tkinter import messagebox

# ---------- Functions ----------
def on_click(char):
    """Append a character (digit/operator) to the expression and update display."""
    global expression
    expression += str(char)
    display_var.set(expression)

def clear():
    """Clear the current expression."""
    global expression
    expression = ""
    display_var.set("")

def backspace():
    """Remove the last character."""
    global expression
    expression = expression[:-1]
    display_var.set(expression)

def calculate():
    """Evaluate the expression and handle errors."""
    global expression
    try:
        # Use a restricted eval environment (still run locally only).
        result = eval(expression, {"__builtins__": None}, {})
        display_var.set(str(result))
        expression = str(result)  # allow chaining calculations
    except ZeroDivisionError:
        messagebox.showerror("Error", "Division by zero")
        expression = ""
        display_var.set("")
    except Exception:
        messagebox.showerror("Error", "Invalid expression")
        expression = ""
        display_var.set("")

# ---------- GUI Setup ----------
root = tk.Tk()
root.title("Simple Calculator")
root.resizable(False, False)

expression = ""
display_var = tk.StringVar()

# Display entry
entry = tk.Entry(root, textvariable=display_var, font=('Arial', 20), bd=8,
                 insertwidth=2, width=14, borderwidth=4, justify='right')
entry.grid(row=0, column=0, columnspan=4, padx=6, pady=6)

# Buttons (text, row, column)
buttons = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,0), ('.',4,1), ('=',4,2), ('+',4,3),
]

for (txt, r, c) in buttons:
    if txt == '=':
        btn = tk.Button(root, text=txt, width=5, height=2, font=('Arial', 18),
                        command=calculate)
    else:
        # capture txt with default arg to avoid late-binding trap
        btn = tk.Button(root, text=txt, width=5, height=2, font=('Arial', 18),
                        command=lambda t=txt: on_click(t))
    btn.grid(row=r, column=c, padx=4, pady=4)

# Clear and Backspace buttons
clear_btn = tk.Button(root, text='C', width=11, height=2, font=('Arial', 18), command=clear)
clear_btn.grid(row=5, column=0, columnspan=2, padx=4, pady=6)

bksp_btn = tk.Button(root, text='⌫', width=11, height=2, font=('Arial', 18), command=backspace)
bksp_btn.grid(row=5, column=2, columnspan=2, padx=4, pady=6)

# ---------- Keyboard bindings ----------
root.bind('<Return>', lambda e: calculate())
root.bind('<BackSpace>', lambda e: backspace())
for key in '0123456789.+-*/':
    root.bind(key, lambda e, k=key: on_click(k))

entry.focus_set()
root.mainloop()
