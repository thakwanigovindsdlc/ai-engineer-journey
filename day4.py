# Day 4 - Lists and dictionaries
# Run:  python day4.py

# ---------- Lists (like List<T> in C#) ----------
topics = ["variables", "loops", "functions"]

topics.append("lists")
print(topics[0])       # first item
print(topics[-1])      # last item (counting from the end)
print(len(topics))     # how many items

for topic in topics:
    print("Learned:", topic)

# topics.remove("loops")   # removes an item - try it

# ---------- Dictionaries (like Dictionary<K,V> in C#) ----------
student = {"name": "Ravi", "hours": 3, "city": "Mumbai"}

print(student["name"])
student["hours"] = 4              # change a value
student["goal"] = "AI engineer"   # add a new one
print(student.get("age", "unknown"))   # safe lookup: returns "unknown" if the key is missing

for key, value in student.items():
    print(key, "->", value)

# ---------- A list of dictionaries ----------
# This is exactly how a chat with an AI model is represented in code (Project 1).
messages = [
    {"role": "user", "content": "Hello"},
    {"role": "assistant", "content": "Hi! How can I help?"},
]
messages.append({"role": "user", "content": "What is Python?"})

for m in messages:
    print(m["role"], ":", m["content"])


# ---------- YOUR EXERCISES ----------
# 1. Run the examples. Change, add and remove things.
# 2. Score list: make a list of 5 test scores. With a loop, print the highest, the lowest
#    and the average. Then try Python's built-in max(), min() and sum().
# 3. Word counter: count how often each word appears in
#      "the cat and the dog and the bird"
#    Use .split() to break the text into words and a dictionary to store the counts.
#    Expected: "the" appears 3 times.
# 4. Challenge - study tracker:
#      - Build a list of dictionaries, each with "subject" and "hours" (4 entries).
#      - Write total_hours(entries) that returns the sum of all hours.
#      - Use a loop to print the subject with the most hours.
#
# (Write your own solutions below this line)
