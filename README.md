![Animated REDLOCK security header](redlock-header.svg)

<h1><img src="red-lock-icon.png" alt="" width="48" height="48" /> RED//LOCK</h1>

Generate strong passwords in one click and keep control of your security.

No more weak passwords. Only pure chaos and strength. 🔥💻

A privacy-focused password generator with desktop, CLI, and browser-based interfaces. The Python versions use Python's `secrets` module; the browser app uses `crypto.getRandomValues`. Choose the length and character types that fit your needs.

## Project Objectives

- Generate strong, random passwords with one click.
- Help users avoid weak or reused passwords.
- Let users choose password length and whether to include uppercase letters, lowercase letters, numbers, and symbols.
- Use cryptographically secure randomness instead of predictable generators.
- Keep browser-generated passwords on your device: they are not stored or sent to a server.

## Key Highlights

- ⚡ One-click generation with no sign-up.
- 🎛️ Adjustable password length and character sets.
- 🔐 Secure randomness using Python `secrets` or browser `crypto.getRandomValues`, depending on the interface.
- 🧠 Browser-generated passwords are not stored or transmitted by the app.
- 📋 Copy generated passwords to the clipboard.
- 🌑 Red-and-black cyberpunk interface.
- 🌐 Browser app hosted on GitHub Pages.

## 🔭 Project Vision

REDLOCK aims to make strong passwords the easy, privacy-conscious choice. A strength meter is already included to provide an estimate based on password length and character pool size; it is guidance, not a guarantee. Future ideas include passphrase generation and, only if it can be designed to protect user privacy, an optional breach-check feature.

## 🌐 Live Demo

Try the [RED//LOCK Password Generator](https://nadeeem-exe.github.io/REDLOCK/), hosted on GitHub Pages. Passwords are generated locally in your browser and are not sent to a server.

Source: [single-file HTML app](docs/index.html).

## 🛠️ Features

- Password lengths from 8 to 64 characters
- At least one character from each supported character group
- Estimated strength indicator
- One-click clipboard copying
- Cryptographically secure random choices

## Requirements

![Animated REDLOCK requirements banner](redlock-requirements.svg)

- Python 3.8 or newer
- Tkinter
- `pyperclip` (installed from `requirements.txt`)

## Run the GUI on Windows PowerShell

Install Python with Tkinter enabled, open PowerShell in the project folder, and run:

```powershell
py -m pip install -r requirements.txt
py password_generator.py
```

If the `py` command is unavailable, use `python` instead.

## Run the GUI on Kali Linux

Install Python, Tkinter, and a clipboard utility, then create a virtual environment:

```bash
sudo apt update
sudo apt install python3 python3-tk python3-venv xclip
cd /path/to/password-generator
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python password_generator.py
```

Run it from a graphical desktop session; Tkinter needs a display, and clipboard copying uses `xclip`.

## Run from a terminal

The command-line version uses the same secure generator and works in Kali/Linux terminals and Windows PowerShell. It prints a 20-character password by default. Choose a length from 8 to 64:

**Kali Linux:**

```bash
python3 password_cli.py
python3 password_cli.py --length 24
```

**Windows PowerShell:**

```powershell
py password_cli.py
py password_cli.py --length 24
```

The CLI only needs Python; it does not require Tkinter or `pyperclip`.

## Run in a browser on localhost

Install the requirements, then start the local web UI:

**Windows PowerShell:**

```powershell
py -m pip install -r requirements.txt
py password_web.py
```

**Kali Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python password_web.py
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser. The server listens only on your own computer and stops when you press Ctrl+C in the terminal.

The strength indicator is an estimate based on password length and the character pool size; it is not a guarantee of how quickly a password can be guessed.

![Animated REDLOCK technologies-used banner](redlock-technologies.svg)
