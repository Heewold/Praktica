import os
import sys

_DIR = os.path.dirname(os.path.abspath(__file__))
if _DIR not in sys.path:
    sys.path.insert(0, _DIR)

import tkinter as tk
import database as db
from login_window import LoginWindow


def main():
    db.init_db()
    root = tk.Tk()
    LoginWindow(root)
    root.mainloop()


if __name__ == '__main__':
    main()
