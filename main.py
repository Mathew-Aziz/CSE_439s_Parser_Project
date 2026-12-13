import sys
import tkinter as tk
from ui.main_window import MainWindow


def main() -> None:
    try:
        root = tk.Tk()
    except tk.TclError as error:
        print(f"Unable to initialize the application window: {error}", file=sys.stderr)
        return

    try:
        root.title("TINY Language Recursive-Descent Parser")
        root.geometry("1100x700")
        root.minsize(1000, 650)
        root.resizable(True, True)
        MainWindow(root)
    except tk.TclError as error:
        print(f"Unable to initialize the application interface: {error}", file=sys.stderr)
        try:
            root.destroy()
        except tk.TclError:
            pass
        return

    root.mainloop()


if __name__ == "__main__":
    main()