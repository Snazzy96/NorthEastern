# DADS6600 Module 4 — Basics of Python (due Mon Oct 5 12:59 KST)

Captured 2026-10-02 from Coursera Part 1 Module 4 (2 videos, NumPy + Pandas readings, slide PDF `COE_IE6600_M04_Intro to Python_V1_Slide` linked in "Resources", not downloaded) and Canvas M4 pages. Deliverables: **Lab 4 Python Proficiency (100)** + Coursera Module 4 Assess Your Learning (Alex's).

## Video 1: Variables and data types
- No declare command, a variable exists once you assign it. **Names are case sensitive.** Multiple assignment in one line works (`a, b = 1, 2`).
- Numbers: **int** (1, 20, -10), **float** (3.62, -0.5), **complex** (`2+3j`, j = sqrt(-1)).
- **str**: single or double quotes.
- **list** `[ ]`: ordered, **mutable**, mixed types OK.
- **NumPy array**: like a list but built for math on big data, multidimensional (third-party library).
- **tuple** `( )`: like a list but **immutable**, for data that shouldn't change.
- **bool**: True / False.
- **dict** `{k: v}` or `dict()`: key-value pairs, **ordered, changeable, no duplicate keys**, fast lookup by key with `d[key]`.
- **set** `{ }` or `set()`: **unordered, unique** elements; dedupe + union/intersection. (Trap: `{}` alone makes an empty dict, not a set.)
- `type(x)` tells you the data type.

## Video 2: Conditionals, loops, functions
- **if/else** runs one block or the other. One-line version `x if cond else y` = **ternary operator / conditional expression** (three parts: true output, condition, false output).
- **for** loops iterate over any iterable (list, tuple, string, dict, set), works like an iterator, not a C-style counter.
- **while** runs while a condition is true. Make sure it becomes false (increment `i`) or you get an infinite loop.
- **def** defines a function, call with `name()`. Arguments go in the parentheses, comma separated.
- `pass` = placeholder so an empty function body doesn't error.
- `return` sends a value back.

## Readings
- **NumPy**: core library for numerical data; `ndarray` = homogeneous n-dimensional array; under pandas, SciPy, matplotlib, scikit-learn.
- **Pandas**: built on NumPy; **Series (1-D)** and **DataFrame (2-D)**; strengths: missing data as NaN, add/drop columns, data alignment, group by (split-apply-combine), label slicing, merge/join, reshape/pivot, IO (CSV, Excel, DBs, HDF5), time-series tools.

## Lab 4 rubric (new for 6600, differs from 6400!)
Correctness 60 · **Testcase compliance 15** (exact signatures, output labels, types) · **Robustness 10** (edge inputs: whitespace, empty, unusual values) · Code quality 10 · **Documentation & output hygiene 5 ("only required outputs shown")**. So no extra demo prints/examples in graded cells, unlike the 6400 "3 extra examples" formula.
