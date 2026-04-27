import tkinter as tk
from tkinter import ttk, messagebox
from secant import secant, f

class SecantUI:
    def __init__(self, parent):

        self.frame = tk.Frame(parent)
        self.frame.pack(fill="both", expand=True)

        tk.Label(self.frame, text="Secant Method", font=("Arial", 14)).pack(pady=5)

        tk.Label(self.frame, text="Function:").pack()
        self.function_entry = tk.Entry(self.frame, width=40)
        self.function_entry.pack()

        tk.Label(self.frame, text="x(i-1):").pack()
        self.xi_1_entry = tk.Entry(self.frame)
        self.xi_1_entry.pack()

        tk.Label(self.frame, text="x(i):").pack()
        self.xi_entry = tk.Entry(self.frame)
        self.xi_entry.pack()

        tk.Label(self.frame, text="Error (%):").pack()
        self.error_entry = tk.Entry(self.frame)
        self.error_entry.pack()

        tk.Button(self.frame, text="Solve", command=self.solve).pack(pady=10)

        columns = ("iter", "xi-1", "xi", "f(xi)", "xi+1", "error")
        self.tree = ttk.Treeview(self.frame, columns=columns, show="headings")

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100, anchor="center")

        self.tree.pack(fill="both", expand=True)

    def clear_table(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

    def solve(self):
        try:
            func_str = self.function_entry.get()
            xi_1 = float(self.xi_1_entry.get())
            xi = float(self.xi_entry.get())
            eps = float(self.error_entry.get())

            root_value, data = secant(func_str, xi_1, xi, eps)

            self.clear_table()

            for row in data:
                self.tree.insert("", "end", values=(
                    row["iter"],
                    round(row["xi-1"], 4),
                    round(row["xi"], 4),
                    round(row["f_xi"], 4),
                    round(row["xi+1"], 4),
                    round(row["error"], 4)
                ))

            messagebox.showinfo("Result", f"Root = {round(root_value, 6)}")

        except Exception as e:
            messagebox.showerror("Error", str(e))