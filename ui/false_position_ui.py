import tkinter as tk
from tkinter import ttk, messagebox
from false_position import false_position, f

class FalsePositionUI:
    def __init__(self, parent):

        self.frame = tk.Frame(parent)
        self.frame.pack(fill="both", expand=True)

        tk.Label(self.frame, text="False Position Method", font=("Arial", 14)).pack(pady=5)

        tk.Label(self.frame, text="Function:").pack()
        self.function_entry = tk.Entry(self.frame, width=40)
        self.function_entry.pack()

        tk.Label(self.frame, text="xl:").pack()
        self.xl_entry = tk.Entry(self.frame)
        self.xl_entry.pack()

        tk.Label(self.frame, text="xu:").pack()
        self.xu_entry = tk.Entry(self.frame)
        self.xu_entry.pack()

        tk.Label(self.frame, text="Error (%):").pack()
        self.error_entry = tk.Entry(self.frame)
        self.error_entry.pack()

        tk.Button(self.frame, text="Solve", command=self.solve).pack(pady=10)

        columns = ("iter", "xl", "f(xl)", "xu", "f(xu)", "xr", "f(xr)", "error")
        self.tree = ttk.Treeview(self.frame, columns=columns, show="headings")

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=90, anchor="center")

        self.tree.pack(fill="both", expand=True)

    def clear_table(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

    def solve(self):
        try:
            func_str = self.function_entry.get()
            xl = float(self.xl_entry.get())
            xu = float(self.xu_entry.get())
            eps = float(self.error_entry.get())

            if f(xl, func_str) * f(xu, func_str) < 0:
                root_value, data = false_position(func_str, xl, xu, eps)

                self.clear_table()

                for row in data:
                    self.tree.insert("", "end", values=(
                        row["iter"],
                        round(row["xl"], 4),
                        round(row["f_xl"], 4),
                        round(row["xu"], 4),
                        round(row["f_xu"], 4),
                        round(row["xr"], 4),
                        round(row["f_xr"], 4),
                        round(row["error"], 4)
                    ))

                messagebox.showinfo("Result", f"Root = {round(root_value, 6)}")
            else:
                messagebox.showerror("Error", "Invalid xl and xu")

        except Exception as e:
            messagebox.showerror("Error", str(e))