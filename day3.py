# Day 3 - Functions
# Run:  python day3.py

# A function is a named, reusable block of code (like a C# method, but it does not
# have to live inside a class). No parameter types, no return type.
def hours_to_minutes(hours):
    return hours * 60


# hours=2 is a default value: the caller may leave it out (C#: optional parameter)
def study_message(name, hours=2):
    return f"{name}, you studied {hours} hours"


print(hours_to_minutes(3))
print(study_message("Ravi", 4))
print(study_message("Ravi"))                    # uses the default (2)
print(study_message(hours=5, name="Ravi"))      # named arguments: order no longer matters


# A function can return several values at once
def split_time(total_minutes):
    return total_minutes // 60, total_minutes % 60   # // drops the decimal part, % is the remainder


hours, minutes = split_time(135)
print(hours, minutes)                           # 2 15


# ---------- YOUR EXERCISES ----------
# 1. Run the examples and try the named-argument call in different orders.
# 2. Write weekly_hours(hours_per_day, days=7) that returns the total hours in a week.
#    Call it with and without the second argument.
# 3. Write grade(score) that returns:
#      "A" for 90 or above, "B" for 75 or above, "C" for 50 or above, otherwise "Fail".
#    Test it with a few scores.
# 4. Challenge: go back to your guessing game (day2) and move the checking into a function
#    check_guess(secret, guess) that returns "high", "low" or "correct".
#    The main loop should use that function to decide what to print.
#
# (Write your own solutions below this line)
