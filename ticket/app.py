import tkinter as tk
from PIL import ImageGrab
import os
import platform
import tempfile


def print_window(window):
    # Make sure geometry is updated
    window.update_idletasks()

    # Get window position and size
    x = window.winfo_rootx()
    y = window.winfo_rooty()
    w = window.winfo_width()
    h = window.winfo_height()

    # Capture the window area
    img = ImageGrab.grab(bbox=(x, y, x + w, y + h))

    # Save temporarily
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".png")
    img.save(temp_file.name)
    temp_file.close()

    system = platform.system()

    if system == "Windows":
        os.startfile(temp_file.name, "print")

    elif system == "Darwin":  # macOS
        os.system(f"lpr '{temp_file.name}'")

    else:  # Linux
        os.system(f"lpr '{temp_file.name}'")


root = tk.Tk()
root.title("Printable Tkinter Window")
root.geometry("400x300")

tk.Label(root, text="Invoice", font=("Arial", 22, "bold")).pack(pady=10)
tk.Label(root, text="Customer: John Smith").pack()
tk.Label(root, text="Amount: $250.00").pack()
tk.Label(root, text="Status: Paid").pack()

tk.Button(root, text="Print Window", command=lambda: print_window(root)).pack(pady=30)

root.mainloop()