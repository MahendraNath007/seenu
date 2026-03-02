# ==============================
# Calculator Logic (Business Logic Layer)
# ==============================

class CalculatorLogic:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b


# ==============================
# UI Layer (Tkinter Interface)
# ==============================

import tkinter as tk
from tkinter import messagebox

class CalculatorUI:
    def __init__(self, root):
        self.logic = CalculatorLogic()
        self.root = root
        self.root.title("Structured Tkinter Calculator")
        self.root.geometry("350x300")

        # Input Fields
        self.num1_label = tk.Label(root, text="Enter First Number:")
        self.num1_label.pack()

        self.num1_entry = tk.Entry(root)
        self.num1_entry.pack()

        self.num2_label = tk.Label(root, text="Enter Second Number:")
        self.num2_label.pack()

        self.num2_entry = tk.Entry(root)
        self.num2_entry.pack()

        # Result Label
        self.result_label = tk.Label(root, text="Result: ", font=("Arial", 12))
        self.result_label.pack(pady=10)

        # Buttons
        self.create_buttons()

    def create_buttons(self):
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="Add", width=10,
                  command=self.perform_add).grid(row=0, column=0, padx=5, pady=5)

        tk.Button(button_frame, text="Subtract", width=10,
                  command=self.perform_subtract).grid(row=0, column=1, padx=5, pady=5)

        tk.Button(button_frame, text="Multiply", width=10,
                  command=self.perform_multiply).grid(row=1, column=0, padx=5, pady=5)

        tk.Button(button_frame, text="Divide", width=10,
                  command=self.perform_divide).grid(row=1, column=1, padx=5, pady=5)

    def get_inputs(self):
        try:
            num1 = float(self.num1_entry.get())
            num2 = float(self.num2_entry.get())
            return num1, num2
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid numbers")
            return None, None

    def perform_add(self):
        a, b = self.get_inputs()
        if a is not None:
            result = self.logic.add(a, b)
            self.result_label.config(text=f"Result: {result}")

    def perform_subtract(self):
        a, b = self.get_inputs()
        if a is not None:
            result = self.logic.subtract(a, b)
            self.result_label.config(text=f"Result: {result}")

    def perform_multiply(self):
        a, b = self.get_inputs()
        if a is not None:
            result = self.logic.multiply(a, b)
            self.result_label.config(text=f"Result: {result}")

    def perform_divide(self):
        a, b = self.get_inputs()
        if a is not None:
            try:
                result = self.logic.divide(a, b)
                self.result_label.config(text=f"Result: {result}")
            except ZeroDivisionError as e:
                messagebox.showerror("Error", str(e))


# ==============================
# Run Application
# ==============================

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorUI(root)
    root.mainloop()