import tkinter as tk
from tkinter import messagebox
from gauss_logic import GaussSolver


class GaussUI:
    def __init__(self, parent):
        self.frame = tk.Frame(parent)
        self.frame.pack(fill="both", expand=True)

        self.entries = []

        self.build_ui()

    # ================= UI =================
    def build_ui(self):
        main = tk.Frame(self.frame)
        main.pack(fill="both", expand=True, padx=10, pady=10)

        # ===== LEFT: INPUT =====
        left_frame = tk.Frame(main)
        left_frame.pack(side="left", fill="y", padx=10)

        input_frame = tk.LabelFrame(left_frame, text="Input Matrix (3x4)")
        input_frame.pack()

        # create matrix once (IMPORTANT FIX)
        for i in range(3):
            row_entries = []
            for j in range(4):
                e = tk.Entry(input_frame, width=8, justify="center")
                e.grid(row=i, column=j, padx=5, pady=5)
                row_entries.append(e)
            self.entries.append(row_entries)

        # ===== BUTTONS =====
        btn_frame = tk.Frame(left_frame)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Gauss", width=12, command=self.solve_gauss).pack(pady=2)
        tk.Button(btn_frame, text="LU", width=12, command=self.solve_lu).pack(pady=2)
        tk.Button(btn_frame, text="Cramer", width=12, command=self.solve_cramer).pack(pady=2)

        # ===== RIGHT: OUTPUT =====
        right_frame = tk.Frame(main)
        right_frame.pack(side="right", fill="both", expand=True, padx=10)

        self.result_label = tk.Label(
            right_frame,
            text="Result:",
            font=("Arial", 14, "bold")
        )
        self.result_label.pack(pady=5)

        steps_frame = tk.LabelFrame(right_frame, text="Steps")
        steps_frame.pack(fill="both", expand=True)

        self.text = tk.Text(steps_frame, wrap="word")
        self.text.pack(side="left", fill="both", expand=True)

        scrollbar = tk.Scrollbar(steps_frame, command=self.text.yview)
        scrollbar.pack(side="right", fill="y")

        self.text.config(yscrollcommand=scrollbar.set)

    # ================= LOGIC =================
    def get_matrix(self):
        try:
            matrix = []
            for i in range(3):
                row = []
                for j in range(4):
                    val = self.entries[i][j].get().strip()
                    row.append(float(val))
                matrix.append(row)
            return matrix

        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers")
            return None

    def show_result(self, result):
        self.text.delete("1.0", tk.END)

        if result.error:
            self.result_label.config(text=f"Error: {result.error}")
            self.text.insert(tk.END, result.error)
            return

        self.result_label.config(
            text=f"Solution → x1={result.x1:.4f}, x2={result.x2:.4f}, x3={result.x3:.4f}"
        )

        for step in result.steps:
            self.text.insert(tk.END, step + "\n\n")

    # ================= ACTIONS =================
    def solve_gauss(self):
        matrix = self.get_matrix()
        if matrix:
            result = GaussSolver.solve(matrix)
            self.show_result(result)

    def solve_lu(self):
        matrix = self.get_matrix()
        if matrix:
            result = GaussSolver.solve_lu(matrix)
            self.show_result(result)

    def solve_cramer(self):
        matrix = self.get_matrix()
        if matrix:
            result = GaussSolver.solve_cramer(matrix)
            self.show_result(result)