import os
import sys
import tkinter as tk
from gui import MinPolGUI

if __name__ == "__main__":
    # Forzar el working directory al directorio raíz del proyecto
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.chdir(base_dir)

    root = tk.Tk()
    app = MinPolGUI(root)
    root.mainloop()