# Python Basics

Recap of Tuesday's (08.12.2026) lesson with Mehdi
by Thierry Apelt · 8 December 2026

```python
print("Recap of Tuesday’s (08.12.2026) Lesson with Mehdi")
print("Python Basics")
print("by Thierry Apelt · 8 December 2026")
```

## What we learned

1. **Loops**: repeat code without writing it twice
2. **Lists & tuples**: store several values in order
3. **Dictionaries & sets**: look things up, or keep only unique items
4. **Comprehensions**: build a list in one line
5. **Functions**: write once, use as often as you like

---

## 1. Loops

### for: do this for each item

```python
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

for i in range(5):    # 0, 1, 2, 3, 4
    print("Hello", i)
```

Output:

```text
apple
banana
cherry
Hello 0
Hello 1
Hello 2
Hello 3
Hello 4
```

- Indented lines belong to the loop.
- `range(5)` starts at **0** and stops **before** 5: five rounds.

### while: keep going as long as…

```python
count = 1
while count <= 3:
    print("Count is", count)
    count += 1   # don't forget!
```

Output:

```text
Count is 1
Count is 2
Count is 3
```

At 4, `count <= 3` is false, so the loop stops.

- `count = 1` comes before the loop and runs **once**. It sets the starting value.
- `count += 1` is inside the loop and runs **every round**. It moves the count forward by 1.
- Forgot `count += 1`? `count` stays 1, so `count <= 3` is always true. The loop never stops: an **infinite loop**.
- Rule: something inside the loop must change. Emergency stop: **Ctrl + C**.

### Two extras: break and continue

`break` leaves the loop right now:

```python
for n in range(1, 6):
    if n == 3:
        break      # stop!
    print(n)
```

```text
1
2
```

At 3 the loop ends, so 4 and 5 never come.

`continue` skips this round and goes on with the next:

```python
for n in range(1, 6):
    if n == 3:
        continue   # skip!
    print(n)
```

```text
1
2
4
5
```

Only 3 is skipped.

> `n == 3` asks: "is n equal to 3?" One `=` sets a value, two `==` compare.

---

## 2. Storing data

### Lists can change. Tuples can't.

**List `[ ]`**: for things that grow or shrink

```python
fruits = ["apple", "banana"]
fruits[0]               # "apple"
fruits.append("kiwi")   # add
fruits[1] = "mango"     # banana → mango
print(fruits)           # ['apple', 'mango', 'kiwi']
```

"mango" replaced "banana" at position 1. Positions start at **0**: `fruits[0]` is the first item. The same goes for tuples.

**Tuple `( )`**: for things that stay fixed

```python
point = (3, 5)
point[0]         # 3
x, y = point     # unpacking: x is 3, y is 5
point[0] = 10    # Error!
```

`point[0] = 10` fails with a `TypeError`, because a tuple **can't be changed**.

### Dictionaries look up. Sets stay unique.

**Dictionary `{key: value}`**

```python
person = {"name": "Anna", "age": 21}
print(person["name"])
person["city"] = "Berlin"   # new pair
print(person)
```

```text
Anna
{'name': 'Anna', 'age': 21, 'city': 'Berlin'}
```

Find a value by its **key**, like a phone book. A new key adds a new pair.

**Set `{ }`**

```python
nums = {1, 2, 2, 3}
print(nums)
print(2 in nums)
```

```text
{1, 2, 3}
True
```

The second 2 disappears: **no duplicates**.
Careful: `{}` is an empty dictionary; `set()` is an empty set.

### Which one do I need?

| Type | Looks like | Can change? | Use it when… |
|---|---|---|---|
| List | `[1, 2, 3]` | Yes | things in order that will change |
| Tuple | `(3, 5)` | No | a fixed group of values |
| Dictionary | `{"name": "Anna"}` | Yes | you look something up by name |
| Set | `{"red", "blue"}` | Yes | you only want unique items |

Brackets are the hint: `[ ]` list · `( )` tuple · `{ : }` dictionary · `{ }` set

---

## 3. Comprehensions: a list-building loop, in one line

Normal loop (3 lines):

```python
squares = []
for n in range(1, 6):
    squares.append(n * n)
```

Same thing (1 line):

```python
squares = [n * n for n in range(1, 6)]
```

- `[ ]`: make a new list
- `n * n`: what goes in (moves to the front)
- `for n in range(1, 6)`: for each n from 1 to 5 (comes after it)

| n | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| n * n | 1 | 4 | 9 | 16 | 25 |

Both give `[1, 4, 9, 16, 25]`. Same three pieces, new order. Stuck? The normal loop is always fine.

---

## 4. Functions

### Write it once, use it often

```python
def add(a, b):
    return a + b

result = add(3, 5)
print(result)     # 8
```

`def` only saves the recipe. Nothing runs until you **call** it: `add(3, 5)`.

The parts:

- `def` → "I'm defining a function"
- `(a, b)` → inputs (parameters)
- `return` → the result it gives back
- `add(3, 5)` → run it with 3 and 5

You already know some:

- `print("Hi")` → shows Hi on the screen
- `len([4, 8, 15])` → 3, counts the items
- `sum([4, 8, 15])` → 27, adds them up

### print shows it. return hands it back.

```python
def show(a, b):
    print(a + b)

x = show(2, 3)
print(x)
```

```text
5
None
```

```python
def give(a, b):
    return a + b

y = give(2, 3)
print(y * 10)
```

```text
50
```

Need the result later? Use `return`.

Think of a vending machine:

- `give(2, 3)` → press the button
- `return a + b` → the snack (5) comes out
- `y = …` → catch it in a box called y
- `y * 10` → use what's in the box → 50

---

## Quick quiz

1. What does `range(3)` give you?
2. A date (day, month, year): list or tuple?
3. What is `[x * 2 for x in [1, 2, 3]]`?
4. A function only uses `print`. What do you get back?

<details>
<summary>Answers</summary>

1. 0, 1, 2 (it starts at 0, stops before 3)
2. Tuple, because it won't change
3. `[2, 4, 6]`
4. `None`, nothing to keep

</details>

---

## 5 things to remember

1. `for` goes through each item. `while` repeats until something changes.
2. Python counts from **0**.
3. `[ ]` list changes · `( )` tuple is fixed · `{key: value}` looks up · `{ }` keeps items unique
4. A comprehension is a loop + append, in one line.
5. `return` gives the result back. `print` only shows it.

---

## Bonus: how the cover reads its own date

```python
recap = "Recap of Tuesday’s (08.12.2026) Lesson with Mehdi"
# 1 · find the date
start = recap.index("(") + 1
end = recap.index(")")
date = recap[start:end]
# 2 · split it
day, month, year = date.split(".")
# 3 · name the month
months = ["January", "February", "March", "April",
          "May", "June", "July", "August", "September",
          "October", "November", "December"]
print("by Thierry Apelt ·", int(day),
      months[int(month) - 1], year)
```

```text
by Thierry Apelt · 8 December 2026
```

1. **Find the date**: cut out what's between `(` and `)` → `"08.12.2026"`
2. **Split it**: cut at the dots, unpack → `"08"`, `"12"`, `"2026"`
3. **Name the month**: `int("12")` turns text into the number 12. Lists count from 0, so → `months[11]` → `"December"`
