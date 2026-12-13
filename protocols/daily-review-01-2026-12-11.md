# 11.12.2026

Pandas and NumPy – Summary

---

## __Basic Overview__

* Part 1: Pandas
* Part 2: NumPy
* Practice: red wine quality

---

## __Schedule__

|Time|Content|
|---|---|
|09:00 - 10:00|Daily review|
|10:00 - 11:30|First theoretical inputs|
|11:30 - 12:30|Other theoretical inputs|
|12:30 - 13:30|Lunch break|
|13:30 - 16:00|Practical exercises|
|16:00 - 16:30|(Optional) Sync Q&A|
|16:30 - 18:30|Exercises and ending|

---

## __First Content Notes__

**Date:** 2026-12-11

---

### Part 1: Pandas

Pandas works with tables (called **DataFrames**), similar to a spreadsheet.

#### Example table

```python
import pandas as pd

df = pd.DataFrame({"drink": ["Latte", "Tea", "Latte", "Mocha"],
                   "size":  ["L", "S", "S", "L"],
                   "price": [4.5, 2.0, 3.5, 5.0]})
```

Real data usually comes from a file: `pd.read_csv("file.csv")`.

#### Look at the data

```python
df.head(2)            # first two rows
df.shape              # (4, 3): 4 rows, 3 columns
df["price"].mean()    # 3.75
```

Also useful: `.tail()`, `.columns`, `.info()`, `.describe()`

#### Select and filter

```python
df["drink"]                           # one column, called a Series
df.loc[0:1, ["drink", "price"]]       # by name: rows 0 AND 1
df.iloc[0:1, [0, 2]]                  # by position: only row 0
df[df["price"] > 3]                   # Latte (L), Latte (S), Mocha
df.query('size == "L" and price > 4.5')  # Mocha
```

A **Series** is one single column (values with row numbers). A **DataFrame** is a table with several columns.

When combining filters without `.query()`, use `&` / `|` and put each condition in parentheses.

#### Group, sort and change

```python
# group the rows by drink, then average the price of each group
df.groupby("drink")["price"].mean()         # Latte (4.5 + 3.5) / 2 = 4.0, Mocha 5.0, Tea 2.0
df.sort_values("price", ascending=False)    # most expensive first
df.eval("total = price * 1.1")              # new column, 10 % tip included
pd.pivot_table(df, values="price", index="drink", columns="size")  # average per drink and size
```

Also useful: `.rename()`, `.drop()`, and `pd.cut()` to turn numbers into ranges.

#### Missing values

A missing value shows up as `NaN`.

```python
tips = pd.Series([1.0, None, 0.5])
tips.fillna(0)    # 1.0, 0.0, 0.5
tips.dropna()     # 1.0, 0.5
```

#### Practice: red wine quality

Dataset: `winequality-red.csv` (1,599 rows, 12 columns, `;` as separator). The challenges practise exploring, selecting and filtering, and summarising.

---

### Part 2: NumPy

NumPy works with fast grids of numbers (called **arrays**).

#### Create arrays

```python
import numpy as np

cups = np.array([[3, 5, 4],    # shop 1: three days
                 [2, 8, 6]])   # shop 2: three days
np.zeros((2, 3))       # grid of zeros
np.arange(0, 6)                # 0, 1, 2, 3, 4, 5 (stops before 6)
np.arange(0, 6).reshape(2, 3)  # [[0, 1, 2], [3, 4, 5]]: 2 rows, 3 columns
```

Also useful: `np.ones()`, `np.identity()`, `np.random.rand()`, `.shape`, `.dtype`

#### Calculate without loops

```python
cups * 2            # [[6, 10, 8], [4, 16, 12]]
cups - [1, 2, 3]    # [[2, 3, 1], [1, 6, 3]]
```

Stretching a single value or a smaller array to fit is called **broadcasting**.

#### Select with `[rows, columns]`

```python
cups[0, :]      # first shop, all days: [3, 5, 4]
cups[:, 1]      # all shops, second day: [5, 8]
```

Counting starts at 0. A colon alone means "all".

#### Summarise and find

```python
cups.sum()          # 28
cups.sum(axis=0)    # per day:  [5, 13, 10]
cups.sum(axis=1)    # per shop: [12, 16]
cups.argmax()       # 4: the position of the highest value (8), counted row by row from 0
np.where(cups > 4)  # (array([0, 1, 1]), array([1, 1, 2]))
```

`np.where()` returns two lists: row numbers and column numbers. Read them in pairs: (0, 1), (1, 1), (1, 2) are the places with more than 4 cups.

Same pattern: `.mean()`, `.std()`, `.min()`, `.max()`, `.argmin()`

#### Remember

- **Why it is fast:** all values have the same type and sit next to each other in memory.
- **One type per array:** mixing text and numbers turns everything into text.
