# Day 5 - Using libraries, handling errors, calling a web address
# Run:  python day5.py
#
# Before running the last section, activate your virtual environment and install requests:
#   .\.venv\Scripts\Activate.ps1
#   pip install -r requirements.txt

# ---------- Code that ships with Python (import = 'using' in C#) ----------
import random
from datetime import datetime

print(random.randint(1, 10))   # NOTE: both ends included (C# Next(1, 10) excludes 10)
print(datetime.now())

# ---------- Not crashing on bad input (try/except = try/catch in C#) ----------
try:
    hours = int(input("Hours? "))
    print("Weekly:", hours * 7)
except ValueError:
    print("Please type a whole number")

# ---------- Calling a web address with a library from pip (like NuGet) ----------
# An address that returns DATA (not a web page) is called an API.
# AI models are used the same way: you send text, you get text back.
import requests

response = requests.get("https://api.github.com/users/octocat")
print(response.status_code)    # 200 means success
data = response.json()         # becomes a dictionary, like the ones from Day 4
print(data["name"])


# ---------- YOUR EXERCISES ----------
# 1. Upgrade your guessing game: make the secret number random with random.randint(1, 100).
# 2. Create the virtual environment, install requests, and call the GitHub address above
#    for a different username. Print their name and number of public repos
#    (the field is called "public_repos").
# 3. Add try/except to the guessing game so typing text instead of a number shows a
#    friendly message and asks again.
# 4. Challenge: count the guesses and print "You got it in 6 guesses!" at the end.
#
# (Write your own solutions below this line)
