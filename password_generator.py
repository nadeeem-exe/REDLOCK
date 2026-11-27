import math
import tkinter as tk
from tkinter import messagebox, ttk

import pyperclip

from password_core import CHARACTER_ALPHABET, MAX_LENGTH, MIN_LENGTH, generate_password


class PasswordGeneratorApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Secure Password Generator")
        self.root.resizable(False, False)

        self.length = tk.IntVar(value=16)
        self.password = tk.StringVar()
        self.strength = tk.StringVar(value="Generate a password to see its estimated strength.")

        frame = ttk.Frame(root, padding=20)
        frame.grid()

        ttk.Label(frame, text="Password length (8–64):").grid(row=0, column=0, sticky="w")
        ttk.Spinbox(
            frame,
            from_=MIN_LENGTH,
            to=MAX_LENGTH,
            textvariable=self.length,
            width=6,
        ).grid(row=0, column=1, padx=(8, 0), sticky="w")

        self.password_entry = ttk.Entry(
            frame,
            textvariable=self.password,
            width=42,
            state="readonly",
            font=("Consolas", 11),
        )
        self.password_entry.grid(row=1, column=0, columnspan=2, pady=(16, 8))

        ttk.Label(frame, textvariable=self.strength, wraplength=320).grid(
            row=2, column=0, columnspan=2, sticky="w", pady=(0, 12)
        )

        buttons = ttk.Frame(frame)
        buttons.grid(row=3, column=0, columnspan=2, sticky="ew")
        ttk.Button(buttons, text="Generate", command=self.on_generate).grid(row=0, column=0)
        ttk.Button(buttons, text="Copy", command=self.on_copy).grid(row=0, column=1, padx=(8, 0))

    def on_generate(self) -> None:
        try:
            password = generate_password(self.length.get())
        except (ValueError, tk.TclError) as error:
            messagebox.showerror("Invalid length", str(error), parent=self.root)
            return

        self.password.set(password)
        estimated_bits = math.floor(len(password) * math.log2(len(CHARACTER_ALPHABET)))
        if estimated_bits < 60:
            rating = "Fair"
        elif estimated_bits < 80:
            rating = "Good"
        else:
            rating = "Strong"
        self.strength.set(f"Estimated strength: {rating} ({estimated_bits} bits of entropy)")

    def on_copy(self) -> None:
        password = self.password.get()
        if not password:
            messagebox.showinfo("Nothing to copy", "Generate a password first.", parent=self.root)
            return
        try:
            pyperclip.copy(password)
        except pyperclip.PyperclipException as error:
            messagebox.showerror("Clipboard error", str(error), parent=self.root)
            return
        self.strength.set("Password copied to clipboard.")


def main() -> None:
    root = tk.Tk()
    PasswordGeneratorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
