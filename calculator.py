import tkinter as tk
import ast
import operator

root = tk.Tk()
root.title("Python Calculator")
root.geometry("320x420")
root.configure(bg="#20242e")
root.resizable(False, False)

display = tk.Entry(root, font=("Arial", 25),
                   justify="right", bg="white")
display.pack(fill="x", padx=10, pady=20)

operations = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv
}

def evaluate(node):
    if isinstance(node, ast.Constant):
        return float(node.value)
    if isinstance(node, ast.BinOp):
        return operations[type(node.op)](
            evaluate(node.left),
            evaluate(node.right))
    if isinstance(node, ast.UnaryOp):
        if isinstance(node.op, ast.USub):
            return -evaluate(node.operand)
        if isinstance(node.op, ast.UAdd):
            return evaluate(node.operand)
    raise ValueError("Invalid expression")

def click(value):
    if value == "C":
        display.delete(0, tk.END)

    elif value == "=":
        try:
            expression = ast.parse(
                display.get(), mode="eval")
            result = evaluate(expression.body)
            display.delete(0, tk.END)
            display.insert(0, f"{result:g}")
        except Exception:
            display.delete(0, tk.END)
            display.insert(0, "Error")

    else:
        if display.get() == "Error":
            display.delete(0, tk.END)
        display.insert(tk.END, value)

buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["C", "0", ".", "+"],
    ["="]
]

for row in buttons:
    frame = tk.Frame(root, bg="#20242e")
    frame.pack(fill="both", expand=True)

    for value in row:
        btn = tk.Button(
            frame,
            text=value,
            font=("Arial", 18),
            bg="#ff9500" if value in
            ["+", "-", "*", "/", "="]
            else "#dddddd",
            command=lambda v=value: click(v)
        )
        btn.pack(side="left", fill="both",
                 expand=True, padx=3, pady=3)

root.mainloop()