import tkinter as tk
from main_app import MainApp  

def main():
    root = tk.Tk()
    root.geometry("900x500")  
    app = MainApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()