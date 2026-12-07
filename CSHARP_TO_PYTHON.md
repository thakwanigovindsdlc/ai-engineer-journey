# 🗺️ C# → Python Rosetta Stone

You already know how to program. This page is a translation guide: find the C# habit you have,
see how Python says the same thing.

> **How to read the tables:** left is what you want to do, middle is how you'd write it in C#,
> right is how Python writes it.

---

## 🧠 The 6 mindset shifts

1. **Indentation is your curly braces.** A colon `:` opens a block, and the spaces at the start of the line decide what's inside it.
2. **You don't write types.** `age = 30` just works. The same variable can even hold text later, so be careful.
3. **No semicolons.** A new line ends the statement.
4. **Functions can live alone.** No class or `Main` method needed.
5. **Words instead of symbols.** `and`, `or`, `not`, `elif`.
6. **Naming:** Python uses `snake_case` (`total_hours`) where C# uses `PascalCase` (`TotalHours`).

---

## 🔤 Basics

| I want to... | C# | Python |
|---|---|---|
| Print a line | `Console.WriteLine("Hi");` | `print("Hi")` |
| Read input (text) | `Console.ReadLine()` | `input()` |
| Make a variable | `var age = 30;` | `age = 30` |
| Put variables in text | `$"{name} is {age}"` | `f"{name} is {age}"` |
| Comment | `// note` | `# note` |
| True / false | `true`, `false` | `True`, `False` |
| Nothing | `null` | `None` |
| Check for nothing | `x == null` | `x is None` |
| And / or / not | `&&`, `\|\|`, `!` | `and`, `or`, `not` |
| Text to whole number | `int.Parse(s)` | `int(s)` |
| Text to decimal number | `double.Parse(s)` | `float(s)` |
| Anything to text | `x.ToString()` | `str(x)` |
| What type is this? | `x.GetType()` | `type(x)` |
| Add one | `count++` | `count += 1` |
| One-line if/else | `a > b ? a : b` | `a if a > b else b` |

---

## 🔀 Decisions and loops

| I want to... | C# | Python |
|---|---|---|
| If / else if / else | `if (x) {...} else if (y) {...} else {...}` | `if x:` / `elif y:` / `else:` |
| Count 0 to 4 | `for (int i = 0; i < 5; i++)` | `for i in range(5):` |
| Count 1 to 7 | `for (int i = 1; i <= 7; i++)` | `for i in range(1, 8):` |
| Go through a collection | `foreach (var x in items)` | `for x in items:` |
| Loop with a condition | `while (count < 3)` | `while count < 3:` |
| Stop the loop | `break;` | `break` |
| Skip to next round | `continue;` | `continue` |
| Pick by value | `switch (x) {...}` | `match x:` (Python 3.10 and newer) |

⚠️ `range(1, 8)` gives **1 to 7**. The end number is not included.

---

## 🧩 Functions

| I want to... | C# | Python |
|---|---|---|
| Define a function | `int Double(int x) { return x * 2; }` | `def double(x):` then indented `return x * 2` |
| Default value | `void Greet(string name = "friend")` | `def greet(name="friend"):` |
| Name the arguments | `Greet(name: "Ravi")` | `greet(name="Ravi")` |
| Return two values | `return (a, b);` | `return a, b` |
| Receive two values | `var (a, b) = Split(135);` | `a, b = split(135)` |
| Tiny one-line function | `x => x * 2` | `lambda x: x * 2` |

---

## 📦 Collections

| I want to... | C# | Python |
|---|---|---|
| A list | `new List<string> { "a", "b" }` | `["a", "b"]` |
| Add to a list | `list.Add("c")` | `list.append("c")` |
| How many items | `list.Count` | `len(list)` |
| First item | `list[0]` | `list[0]` |
| Last item | `list[^1]` | `list[-1]` |
| Is it in the list? | `list.Contains("a")` | `"a" in list` |
| Remove an item | `list.Remove("a")` | `list.remove("a")` |
| A dictionary | `new Dictionary<string,int> { {"a", 1} }` | `{"a": 1}` |
| Look up a value | `dict["a"]` | `dict["a"]` |
| Is the key there? | `dict.ContainsKey("a")` | `"a" in dict` |
| Safe lookup with fallback | `dict.TryGetValue(...)` (roughly) | `dict.get("a", 0)` |
| Go through key + value | `foreach (var kv in dict)` | `for key, value in dict.items():` |
| A set of unique items | `new HashSet<int>()` | `set()` |

---

## ✨ LINQ-style one-liners

C# developers love LINQ. Python has a neat equivalent: a one-line way to build a new list from an old one
(Python calls it a *list comprehension*).

| I want to... | C# | Python |
|---|---|---|
| Total | `nums.Sum()` | `sum(nums)` |
| Biggest / smallest | `nums.Max()` / `nums.Min()` | `max(nums)` / `min(nums)` |
| Sort | `nums.OrderBy(x => x).ToList()` | `sorted(nums)` |
| Double each item | `nums.Select(x => x * 2).ToList()` | `[x * 2 for x in nums]` |
| Keep only some items | `nums.Where(x => x > 2).ToList()` | `[x for x in nums if x > 2]` |
| Any item matches? | `nums.Any(x => x > 5)` | `any(x > 5 for x in nums)` |
| Do all items match? | `nums.All(x => x > 0)` | `all(x > 0 for x in nums)` |
| Number and item together | `items.Select((x, i) => ...)` | `for i, x in enumerate(items):` |

---

## 🔠 Text and numbers

| I want to... | C# | Python |
|---|---|---|
| Length of text | `s.Length` | `len(s)` |
| Split into words | `s.Split(' ')` | `s.split()` |
| Join words | `string.Join(", ", items)` | `", ".join(items)` |
| First 3 letters | `s.Substring(0, 3)` | `s[0:3]` |
| Upper / lower case | `s.ToUpper()` / `s.ToLower()` | `s.upper()` / `s.lower()` |
| Trim spaces | `s.Trim()` | `s.strip()` |
| Contains | `s.Contains("a")` | `"a" in s` |
| Power | `Math.Pow(2, 3)` | `2 ** 3` |
| Absolute value | `Math.Abs(x)` | `abs(x)` |
| Round | `Math.Round(x)` | `round(x)` |
| Whole-number division | `7 / 2` gives `3` | `7 // 2` gives `3` |
| Normal division | `7 / 2.0` gives `3.5` | `7 / 2` gives `3.5` |
| Remainder | `7 % 2` | `7 % 2` |
| Random 1 to 100 | `new Random().Next(1, 101)` | `random.randint(1, 100)` |

---

## 🧯 Errors

| I want to... | C# | Python |
|---|---|---|
| Catch an error | `try { } catch (FormatException) { }` | `try:` / `except ValueError:` |
| Always run cleanup | `finally { }` | `finally:` |
| Raise an error | `throw new Exception("bad");` | `raise Exception("bad")` |

---

## 📚 Libraries and project tools

| I want to... | C# world | Python world |
|---|---|---|
| Use a library in code | `using System.Text;` | `import random` |
| Pull in one thing only | `using static System.Math;` | `from datetime import datetime` |
| Download a library | NuGet | `pip install requests` |
| List of project libraries | `.csproj` | `requirements.txt` |
| Per-project libraries | each project has its own packages | virtual environment (`.venv`) |
| Run the program | `dotnet run` | `python file.py` |
| Editor | Visual Studio | VS Code |

---

## 🏛️ Classes (preview, we'll practise these later)

**C#**
```csharp
public class Student
{
    public string Name { get; set; }
    public Student(string name) { Name = name; }
    public string Greet() => $"Hi, I'm {Name}";
}
var s = new Student("Ravi");
```

**Python**
```python
class Student:
    def __init__(self, name):      # the constructor
        self.name = name           # 'self' is Python's 'this'
    def greet(self):               # 'self' is always the first parameter
        return f"Hi, I'm {self.name}"

s = Student("Ravi")                # no 'new' keyword
```

---

## ⚠️ Gotchas that surprise C# developers

| Surprise | What happens | What to do |
|---|---|---|
| `input()` returns text | `"3" * 7` gives `"3333333"` | Wrap it: `int(input(...))` |
| `int("2.5")` crashes | `int()` accepts whole numbers only | Use `float()` |
| Indentation is code | Wrong spaces give `IndentationError` | Keep each block consistent (4 spaces) |
| Type can change | `age = 30` then `age = "thirty"` is allowed | Be careful, `type(x)` helps |
| `range(1, 8)` | Stops before 8 | Remember the end is excluded |
| `randint(1, 10)` | Includes 10 (C#'s `Next(1, 10)` does not) | Watch the upper end |
| No `++` | `count++` is invalid | `count += 1` |
| `True` / `False` / `None` | Capital first letter | `true` will not work |
| Missing dictionary key | `d["x"]` crashes | `d.get("x", default)` |
| Packages go to the wrong place | Installing without the environment active uses the system Python | Check for `(.venv)` first |

---

## 🆚 Same program, two languages

A tiny study planner.

**C#**
```csharp
Console.Write("Your name: ");
string name = Console.ReadLine();
Console.Write("Hours per day: ");
double hours = double.Parse(Console.ReadLine());
double weekly = hours * 7;
Console.WriteLine($"{name}, you will study {weekly} hours this week, which is {weekly * 60} minutes.");
```

**Python**
```python
name = input("Your name: ")
hours = float(input("Hours per day: "))
weekly = hours * 7
print(f"{name}, you will study {weekly} hours this week, which is {weekly * 60} minutes.")
```

Four lines instead of six, with no types, no semicolons, and no `using` or `Main` ceremony.
