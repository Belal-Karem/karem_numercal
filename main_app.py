import tkinter as tk

class MainApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Numerical Methods")

        self.menu_frame = tk.Frame(root, width=200, bg="#003468")
        self.menu_frame.pack(side="left", fill="y")

        self.content_frame = tk.Frame(root)
        self.content_frame.pack(side="right", expand=True, fill="both")

        tk.Button(self.menu_frame, text="Bisection",
                  command=self.show_bisection).pack(fill="x")

        tk.Button(self.menu_frame, text="False Position",
                  command=self.show_false_position).pack(fill="x")

        tk.Button(self.menu_frame, text="Fixed Point",
                  command=self.show_fixed_point).pack(fill="x")

        tk.Button(self.menu_frame, text="Newton",
                  command=self.show_newton).pack(fill="x")

        tk.Button(self.menu_frame, text="Secant",
                  command=self.show_secant).pack(fill="x")
        
        tk.Button(self.menu_frame, text="Gauss",
                  command=self.show_gauss).pack(fill="x")
        


        self.current_frame = None

    def clear_content(self):
        if self.current_frame:
            self.current_frame.destroy()

    def show_bisection(self):
        self.clear_content()
        from ui.bisection_ui import BisectionUI
        self.current_frame = BisectionUI(self.content_frame).frame

    def show_false_position(self):
        self.clear_content()
        from ui.false_position_ui import FalsePositionUI
        self.current_frame = FalsePositionUI(self.content_frame).frame

    def show_fixed_point(self):
        self.clear_content()
        from ui.fixed_point_ui import FixedPointUI
        self.current_frame = FixedPointUI(self.content_frame).frame

    def show_newton(self):
        self.clear_content()
        from ui.newton_ui import NewtonUI
        self.current_frame = NewtonUI(self.content_frame).frame

    def show_secant(self):
        self.clear_content()
        from ui.secant_ui import SecantUI
        self.current_frame = SecantUI(self.content_frame).frame

    def show_gauss(self):
        self.clear_content()
        from ui.Gauss_ui import GaussUI
        self.current_frame = GaussUI(self.content_frame).frame

