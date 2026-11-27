<h1><img src="red-lock-icon.png" alt="" width="48" height="48" /> RED//LOCK</h1>

Forge unbreakable digital armor in one click.

No more weak passwords. Only pure chaos and strength. 🔥💻

A beginner-friendly password generator with desktop, CLI, and web interfaces. It uses Python's `secrets` module to generate passwords with lowercase and uppercase letters, numbers, and special characters.

## Live Demo

Try the [RED//LOCK Password Generator](https://nadeeem-exe.github.io/REDLOCK/), hosted on GitHub Pages. Passwords are generated locally in your browser and are not sent to a server.

Source: [single-file HTML app](docs/index.html).

## Features

- Password lengths from 8 to 64 characters
- At least one character from each supported character group
- Estimated strength indicator
- One-click clipboard copying
- Cryptographically secure random choices

## Requirements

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

## BANNER

Open the [Animated Logo Studio](https://nadeeem-exe.github.io/REDLOCK/banner.html) to preview and customize the REDLOCK banner. See the [studio source](REDLOCK_Animated_Logo_Studio.html).
