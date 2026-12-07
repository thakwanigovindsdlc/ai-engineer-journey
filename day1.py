# Day 1 - Variables, printing, and input
# Run:  python day1.py

# ---------- Variables ----------
# No type is written. Python works it out (like 'var' in C#, without writing 'var').
# No semicolons. Comments start with #
name = "Ravi"
age = 30
price = 99.5
is_learning = True

print("Name:", name)
print(f"{name} is {age} years old")   # f-string: same idea as $"..." in C#
print(type(age))                       # <class 'int'>
print(type(price))                     # <class 'float'>

# A variable can change its type later (C# would not allow this)
age = "thirty"
print(type(age))                       # <class 'str'>

# ---------- input() always gives back TEXT ----------
# The surprise: text * 7 repeats the text 7 times.
# Uncomment the next two lines, run, and type 3 to see "3333333":
# hours = input("How many hours do you study per day? ")
# print("Hours per week:", hours * 7)

# The fix: convert the text into a number first (like int.Parse in C#)
hours = int(input("How many hours do you study per day? "))
print("Hours per week:", hours * 7)

# int() crashes on 2.5. Use float() for numbers with decimals.
hours = float(input("Hours again (try 2.5): "))
print("Hours per week:", hours * 7)


# ---------- YOUR EXERCISES ----------
# 1. Change the variable values at the top and run again.
# 2. Change a type: after age = 30, set age = "thirty" and print type(age).
# 3. Study planner challenge. Ask for:
#      - your name
#      - hours per day
#      - days per week
#    Then print something like:
#      Ravi, you will study 21 hours this week, which is 1260 minutes.
#    Try typing 2.5 for hours with int() and read the error. Then switch to float().
#
# (Write your own solution below this line)
