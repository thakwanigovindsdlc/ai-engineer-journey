# Python for C# Developers: A Hands-On Learning Journey

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![VS Code](https://img.shields.io/badge/Editor-VS%20Code-007ACC?logo=visualstudiocode&logoColor=white)
![Background](https://img.shields.io/badge/Coming%20from-C%23-239120?logo=csharp&logoColor=white)
![Goal](https://img.shields.io/badge/Goal-AI%20Engineer-8A2BE2)
![Style](https://img.shields.io/badge/Learning%20style-Hands--on-orange)
![Status](https://img.shields.io/badge/Status-In%20progress-yellow)
![Last commit](https://img.shields.io/github/last-commit/thakwanigovindsdlc/ai-engineer-journey)

Practice code and notes from a C# developer learning Python on the way to becoming an AI engineer.

The approach: **no heavy theory**. Build small programs, break them on purpose, read the errors, and
learn each idea in plain words before using the official jargon. The goal is to reach real AI
proof-of-concept projects as fast as possible.

---

## ⚡ Quick links

| Link | What you'll find |
|---|---|
| 🗺️ **[C# → Python cheat sheet](CSHARP_TO_PYTHON.md)** | Side-by-side equivalents for every C# habit |
| 🛠️ [Setup from zero](#setup-from-zero-windows) | Python, VS Code, virtual environment |
| 🧯 [Common problems](#common-problems-and-fixes) | Fixes for the errors we hit along the way |
| 🚀 [Next: Project 1](#next-project-1-talking-to-an-ai-model-from-your-own-code) | Talking to an AI model from your own code |

---

## What's in this repo

| File | What it covers |
|---|---|
| `hello.py` | First program: printing a message |
| `day1.py` | Variables, printing, `input()`, converting text to numbers |
| `day2.py` | Decisions (`if` / `elif` / `else`) and loops (`for`, `while`) |
| `day3.py` | Functions, default values, named arguments, returning several values |
| `day4.py` | Lists, dictionaries, and a list of dictionaries (how AI chats are stored) |
| `day5.py` | Libraries, `try` / `except`, and calling a web address with `requests` |
| `CSHARP_TO_PYTHON.md` | Cheat sheet: every C# habit and its Python equivalent |
| `requirements.txt` | Libraries this project needs |

Each `day` file ends with an **exercises** section. Write your own solutions below it.

---

## Setup from zero (Windows)

### Step 1: Install Python

Python is the program that reads and runs your Python code, like the .NET runtime for C#.

1. Download Python from [python.org](https://www.python.org/downloads/) and run the installer.
2. On the first screen, **tick "Add Python to PATH"**. This lets you run Python from any folder.
3. Open a terminal (PowerShell) and check it worked:
   ```
   python --version
   ```
   You should see a version number. (This repo was written with Python 3.15.2.)

### Step 2: Install VS Code and the Python extension

1. Download VS Code from [code.visualstudio.com](https://code.visualstudio.com/) and install it.
2. Open it, press `Ctrl+Shift+X` to open Extensions, search for **Python** (by Microsoft), and click Install.

### Step 3: Get the project

Either clone this repo:

```
git clone <your-repo-url>
cd <your-repo-folder>
```

or create a folder (for example `python-learning`) and copy the files into it.
Then open the folder in VS Code: **File → Open Folder**.

### Step 4: Create a virtual environment

When you install a library, it goes somewhere on your computer. If every project shares one place,
projects can clash. A **virtual environment** gives each project its own private space for libraries,
like a separate set of NuGet packages per project.

In the VS Code terminal (**Terminal → New Terminal**), inside the project folder:

```
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

When it's active you'll see `(.venv)` at the start of the terminal line.

If PowerShell says scripts are disabled, run this once, then activate again:

```
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

### Step 5: Install the libraries

`pip` comes with Python and downloads libraries, like NuGet does for C#. With `(.venv)` showing:

```
pip install -r requirements.txt
```

**Check the library went into your project's private space:**

```
pip show requests
```

The `Location:` line should contain `.venv\Lib\site-packages`. If it points to a system-wide Python
folder instead (for example under `C:\Users\...\Programs\Python`), the environment was not active when
you installed. Activate it (Step 4) and install again.

### Step 6: Tell VS Code to use that environment

Press `Ctrl+Shift+P`, type **Python: Select Interpreter**, and choose the one with `.venv` in its path.
The bottom-right corner of VS Code should now show it.

### Step 7: Run your first programs

```
python hello.py
python day1.py
```

If you see your message printed, you're set up.

---

## Mac / Linux differences

| Step | Windows | Mac / Linux |
|---|---|---|
| Run Python | `python` | `python3` |
| Create environment | `python -m venv .venv` | `python3 -m venv .venv` |
| Activate environment | `.\.venv\Scripts\Activate.ps1` | `source .venv/bin/activate` |
| Set a key for this terminal | `$env:NAME = "value"` | `export NAME="value"` |

---

## Common problems and fixes

| Problem | Cause and fix |
|---|---|
| `pip install requests.requests` fails | Typo. The library is just called `requests`. |
| `pip show requests` points outside `.venv` | The environment wasn't active. Run the activate command, then install again. |
| `python` is not recognized | Python isn't on PATH. Reinstall and tick "Add Python to PATH", then open a new terminal. |
| PowerShell says running scripts is disabled | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once. |
| `IndentationError` | In Python the spaces at the start of a line are part of the code. Keep each block's indentation consistent. |
| Typing `3` gives `3333333` | `input()` always returns text. Wrap it in `int()` or `float()`. |
| `int()` crashes on `2.5` | `int()` only accepts whole numbers. Use `float()`. |

---

## Next: Project 1, talking to an AI model from your own code

Coming up: a small program that sends a list of messages to an AI model and prints the reply,
then grows into a chat with memory, a document Q&A bot, and an AI that can use tools.

What you'll need:

- An account with an AI provider and an **API key** (a secret text that identifies you and is how usage is billed).
- The provider's Python library installed with `pip` inside your `.venv`.
- The key stored in an **environment variable** (a named setting kept by your operating system, outside your code).

### Never commit your API key

- Never write the key inside a `.py` file.
- Never upload it to GitHub, paste it in screenshots, or share it in chats.
- Keep it in an environment variable, or in a `.env` file that is listed in `.gitignore`.
- If a key is ever exposed, delete it in the provider's console and create a new one.
