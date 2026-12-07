# Day 2 - Making decisions and repeating things
# Run:  python day2.py

# ---------- Making decisions ----------
# No curly braces: a colon opens a block, and the INDENTATION decides what is inside it.
# It is 'elif', not 'else if'. No brackets around the condition.
hours = float(input("Hours you studied today? "))

if hours >= 4:
    print("Great session!")
elif hours >= 2:
    print("Decent, keep going")
else:
    print("Try to do a bit more tomorrow")

# 'and', 'or', 'not' are written as words (C#: &&, ||, !)
if hours >= 2 and hours < 4:
    print("You are in the middle range")

# ---------- Repeating things ----------
# for: goes through a series of values.
# range(1, 8) gives 1 to 7 and stops BEFORE 8.
for day in range(1, 8):
    print("Day", day)

# while: repeats as long as the condition is true (same idea as C#)
count = 0
while count < 3:
    print("count is", count)
    count = count + 1


# ---------- YOUR EXERCISES ----------
# 1. Run the first example with 5, 3 and 1 hours. Each should give a different message.
# 2. Break it on purpose: remove the spaces before one print line and read the error.
#    You will see this error many times in your life.
# 3. Use a for loop to print a 7-day plan:
#      Day 1: study 3 hours
#      Day 2: study 3 hours
#      ... up to Day 7
# 4. Challenge - number guessing game:
#      - The secret number is 7 (written in the code).
#      - Keep asking "Guess the number:" until the guess is right.
#      - Print "Too high" or "Too low" for wrong guesses.
#      - Print "Correct!" and stop the loop when the guess is right.
#    Hint: you need while, input, int and if. Look up 'break' to stop a loop.
#
# (Write your own solutions below this line)
