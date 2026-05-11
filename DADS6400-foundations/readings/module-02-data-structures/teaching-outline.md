# Module 2 — Teaching Outline (McKinney Ch 3 & 4)

> Rebuilt 2026-05-11 from actual chapter structure of McKinney 3rd ed (local at `.source-materials/textbooks/mckinney-3rd-ed/python-builtin.html` and `numpy-basics.html`). Syllabus references 2nd ed Ch 3 & 4 — same content with minor reorganization in 3rd ed (noted where relevant).
>
> Every topic below should be covered before Alex calls Module 2 done.

---

## Chapter 3 — Built-in Data Structures, Functions, and Files

### Tuple
- What a tuple is (ordered, immutable, parens or just commas separate items)
- Creating tuples — `(1, 2, 3)` vs `1, 2, 3`
- Accessing elements (indexing same as lists)
- **Unpacking tuples** — `a, b = (1, 2)` and the extended form `a, b, *rest = (1, 2, 3, 4)`
- Unpacking in for loops — `for x, y in pairs:`
- **Tuple methods** — only `count` and `index` (because immutable)
- When to use tuple vs list (group of values that belong together and shouldn't change)

### List
- Creating — literals, from iterables, `list()`
- **Adding and removing elements** — `append`, `insert`, `extend`, `pop`, `remove`, `del`
- **Concatenating and combining lists** — `+` vs `extend` (in-place mutation difference)
- **Sorting** — `sort()` (mutates in place) vs `sorted()` (returns new list) — immutability mental model from Module 1 applies in reverse
- Sorting with `key` argument — `sorted(words, key=len)`
- **Slicing** — `lst[start:stop:step]`, negative step for reverse, slice assignment
- Slices are copies for lists (different from NumPy arrays — flag this for Ch 4)
- Copying a list — `lst[:]`, `list(lst)`, `.copy()`

### Dictionary
- Creating — `{}` literal, `dict()`, `dict(zip(keys, values))`
- Accessing values — `d[key]` (KeyError if missing) vs `d.get(key, default)` (safe)
- Adding / updating — `d[key] = value`, `d.update(other_dict)`
- Removing — `del d[key]`, `d.pop(key)`
- Iterating — `for k in d:`, `d.keys()`, `d.values()`, `d.items()`
- **Default values** — `setdefault` pattern (get-or-insert), and `collections.defaultdict`
- **Creating dictionaries from sequences** — `dict(zip(...))` pattern
- **Valid dictionary key types** — keys must be hashable; strings/numbers/tuples ok, lists/dicts NOT
- Common bug: trying to use a list as a key

### Set
- Creating — `{1, 2, 3}`, `set()`, `set([1, 2, 2, 3])` for dedup
- Set operations — `|` union, `&` intersection, `-` difference, `^` symmetric difference (also `.union()`, `.intersection()`, etc.)
- Adding/removing — `add`, `remove`, `discard`
- When to use set vs list (uniqueness + fast membership)
- `frozenset` — immutable set, usable as dict key

### Built-In Sequence Functions
These work on any sequence (list, tuple, string, etc.) and you'll see them constantly:
- **`enumerate`** — pairs index + value, used in `for i, val in enumerate(lst):`
- **`sorted`** — returns new sorted list, doesn't mutate input
- **`zip`** — pairs elements from multiple sequences; truncates to shortest
- **`reversed`** — iterates backward
- All return iterators in Python 3 (lazy) — wrap in `list()` if you want a real list

### List, Set, and Dictionary Comprehensions ← Important
- **List comprehension** — `[expr for item in iterable if condition]`
- **Set comprehension** — `{expr for item in iterable}`
- **Dict comprehension** — `{key_expr: val_expr for item in iterable}`
- **Nested list comprehensions** — when they help and when they hurt readability
- When to use a comprehension vs a regular for loop (rule of thumb: if you're building a list with `.append()` in a loop, that's a comprehension waiting to happen)
- Why this is Pythonic and shows up in every pandas tutorial ever

### Functions (covered as sub-sections in Ch 3)
- Defining a function — `def name(params): return value`
- **Namespaces, Scope, and Local Functions** — variables defined in a function are local; `global` keyword if you really need to modify outer scope (and why you usually shouldn't)
- **Returning Multiple Values** — actually returns a tuple, so `a, b = func()` is unpacking
- Default argument values — `def greet(name="World"):`
- **Functions Are Objects** — assign to variable, pass as argument, store in lists; foundation for `.apply()` patterns in pandas
- **Anonymous (Lambda) Functions** — `lambda x: x * 2`; one-line throwaway functions, used with `sorted`, `map`, `filter`, `.apply()`
- **Generators** — function uses `yield` instead of `return`; lazy iteration, memory-efficient for large datasets
- **Generator expressions** — `(expr for x in iterable)` with parens instead of brackets
- **`itertools` module** — `groupby`, `chain`, `combinations`, `permutations`; survey only, don't memorize

### Topics that 2nd ed has in Ch 3 but 3rd ed dropped
*(Syllabus references 2nd ed, so cover these in case lab/quiz uses them)*
- **`bisect` module** — `bisect.insort(lst, value)` for maintaining a sorted list; `bisect.bisect(lst, value)` for binary search position. Useful when you need an always-sorted collection.
- **Currying / partial argument application** — `functools.partial(func, arg1)` returns a new function with `arg1` pre-applied. Lets you build specialized versions of generic functions. Mentioned in the 2nd ed Functions section.

### Errors and Exception Handling
- `try` / `except` / `finally` pattern
- Catching specific exception types (`ValueError`, `KeyError`, `TypeError`, etc.)
- Why blanket `except:` is bad (swallows everything including your own bugs)
- Raising your own exceptions — `raise ValueError("message")`
- `else` clause on try/except (runs only if no exception)
- **Exceptions in IPython** — `%xmode` to control how much traceback shows

### Files (Bytes and Unicode with Files)
- Opening files — `open(path, mode)`; modes are `'r'` (read), `'w'` (write), `'a'` (append), `'b'` (binary)
- **The `with` context manager** — `with open(path) as f:` auto-closes; always use this
- Reading — `f.read()` (whole file), `f.readlines()` (list of lines), `for line in f:` (line-by-line, memory efficient)
- Writing — `f.write(str)`, `f.writelines(list)`
- Text mode vs binary mode
- Encoding (utf-8 etc.) — relevant when loading real-world CSVs with non-ASCII characters

---

## Chapter 4 — NumPy Basics: Arrays and Vectorized Computation

### Why NumPy exists (frame this before any code)
- Python lists are slow for numerical work — each element is a full Python object with overhead
- NumPy arrays store homogeneous numbers tightly packed → way faster
- **Vectorization** — operations apply to the whole array at once, no Python-level loops
- This is the single most important conceptual leap in Module 2

### Creating ndarrays
- `np.array([1, 2, 3])` — from a list
- `np.array([[1, 2], [3, 4]])` — 2D from nested list
- `np.zeros(shape)`, `np.ones(shape)` — pre-filled arrays
- `np.empty(shape)` — uninitialized memory (faster but garbage values)
- `np.arange(start, stop, step)` — like Python's `range` but returns ndarray
- `np.linspace(start, stop, num)` — `num` evenly-spaced values
- `np.full(shape, value)` — fill with specific value
- `np.eye(n)` — identity matrix
- Array attributes: `.shape` (tuple of dimensions), `.ndim` (number of dims), `.size` (total elements), `.dtype`

### Data Types for ndarrays
- Common dtypes: `int8/16/32/64`, `float32/64`, `bool`, `complex128`, `object`, `string_`
- Why dtype matters — speed, memory, precision
- Casting between dtypes — `arr.astype(np.float64)`
- Type promotion when mixing — int + float promotes to float

### Arithmetic with NumPy Arrays
- Element-wise operations: `arr + arr`, `arr * 2`, `arr ** 2`
- All standard arithmetic works element-wise (this IS vectorization)
- Comparison operators return boolean arrays — `arr > 5` gives an array of True/False
- **Broadcasting** basics — when arrays of different shapes can be combined (full rules later, but introduce the concept here)

### Basic Indexing and Slicing
- 1D arrays: same as Python lists — `arr[0]`, `arr[1:4]`, `arr[-1]`
- 2D arrays: `arr[0]` is a row, `arr[0, 1]` is single element, `arr[:, 1]` is a column
- 3D+ arrays: extend the same pattern
- **Critical gotcha:** slices are VIEWS, not copies — modifying a slice modifies the original. Different from Python lists.
- Use `.copy()` when you need true separation
- Slice assignment broadcasts a value — `arr[5:8] = 0` sets all of those to 0

### Boolean Indexing ← Important for DA work
- `arr[arr > 5]` returns elements where the condition is True
- Combine conditions: `arr[(arr > 5) & (arr < 10)]`
- **Must use `&` and `|`, NOT `and` and `or`** (Python's `and`/`or` short-circuit, which doesn't work for arrays)
- Returns a copy (unlike basic slicing)
- This is how filtering works in pandas too

### Fancy Indexing
- Indexing with a list/array of integer indices — `arr[[0, 3, 5]]`
- Returns a copy (unlike basic slicing)
- For 2D: `arr[[0, 2], [1, 3]]` gives elements at (0,1) and (2,3) — NOT the submatrix; use `arr[[0, 2]][:, [1, 3]]` for submatrix

### Transposing Arrays and Swapping Axes
- `arr.T` — transpose (rows ↔ columns)
- `arr.swapaxes(0, 1)` — swap any two axes
- `arr.transpose(...)` — for higher-dim

### Expressing Conditional Logic as Array Operations
- **`np.where(condition, value_if_true, value_if_false)`** — vectorized if/else
- Much faster than a Python loop with if/else
- Common pattern in DA — used constantly to create new columns based on a condition

### Mathematical and Statistical Methods
- `arr.sum()`, `arr.mean()`, `arr.std()`, `arr.var()`, `arr.median()`
- `arr.min()`, `arr.max()`
- `arr.argmin()`, `arr.argmax()` — index of min / max
- `arr.cumsum()`, `arr.cumprod()` — running totals / products
- Apply along an axis: `arr.sum(axis=0)` (down columns), `arr.sum(axis=1)` (across rows)

### Methods for Boolean Arrays
- `arr.any()` — True if any element is True
- `arr.all()` — True if all elements are True
- `arr.sum()` on a boolean array counts how many Trues (since True == 1)

### Sorting
- `arr.sort()` — mutates in place
- `np.sort(arr)` — returns sorted copy
- Sort along axis for 2D
- `argsort` — returns indices that would sort the array

### Unique and Other Set Logic
- `np.unique(arr)` — sorted unique values
- `np.in1d(arr, values)` — boolean mask of which elements are in values
- `np.intersect1d`, `np.union1d`, `np.setdiff1d` — set operations on arrays

### Simulating Many Random Walks at Once (closing example)
- Putting it all together: cumsum + random + boolean masks to simulate
- Worth walking through as a practical exercise — demonstrates why vectorization is fast vs Python loops

### Topics that 3rd ed moved to "Advanced NumPy" appendix but 2nd ed has in Ch 4
*(Flag these — Alex's syllabus uses 2nd ed, so these might still show up in the Hands-On Lab or Quiz)*
- **Universal functions (ufuncs)** — `np.sqrt`, `np.abs`, `np.exp`, `np.log`, `np.sin`, etc.; all element-wise, all fast
- **File I/O with arrays** — `np.save`, `np.load`, `np.savez`
- **Linear algebra** — `np.dot`, `@` operator, `np.linalg.inv`, `.det`, `.solve`, `.eig`
- **Pseudorandom number generation** — `np.random.rand/randn/randint/normal`; **`np.random.seed(42)`** for reproducibility (critical concept for ML/DA work)

---

## What I'll prioritize when teaching

**Highest priority (definitely on quiz / Hands-On Lab):**
1. Dict creation, lookup, common methods, `.get` with default
2. Set basics (uniqueness, basic set operations)
3. List methods (append, extend, insert, remove, pop, sort vs sorted)
4. **List comprehensions** — most Pythonic shortcut, will absolutely show up
5. NumPy array creation and basic attributes (shape, dtype)
6. **NumPy boolean indexing** — the filtering pattern
7. **Vectorized operations vs Python loops** (performance + cleanliness)
8. **`np.where`** for vectorized if/else

**Medium priority (cover well but less likely on quiz):**
- Tuple unpacking, `*rest` unpacking
- `enumerate`, `zip`, `sorted` — built-in sequence functions
- Functions: `def`, return, default args, returning multiple values
- Lambda functions
- File I/O with `with open()` context manager
- NumPy ufuncs (element-wise math functions)
- NumPy fancy indexing
- `np.random.seed()` for reproducibility

**Lower priority (mention briefly, file away for later):**
- Generators and generator expressions
- `itertools` module
- Linear algebra functions
- NumPy file I/O (`np.save`/`np.load`)
- `frozenset`

## Carryover from Module 1 — Topics to Revisit (mix into quizzes per cumulative preference)
- **`range(N)` exclusivity** — produces 0 through N-1 (he got this wrong on Canvas Quiz 1)
- **`5 = x` syntax error pattern** — left side of `=` must be a name (also missed on Quiz 1)
- **String immutability** — `.upper()` returns new, doesn't mutate
- **`=` vs `==`** — assignment vs equality
- **Slice exclusivity** — `s[0:3]` returns indices 0, 1, 2
- **Aliasing trap** — `b = a` on a mutable thing shares the reference; modifying one modifies the other (extra relevant for Module 2 since NumPy slices are also views!)
- **`break` vs `continue`** — break exits; continue skips one iteration
- **Floor division `//`** — int result; `/` always returns float in Python 3
- **Escape characters** — `\\`, `\'`, `\"`, `\n`

## How I'll handle teaching sessions for Module 2
1. Start each session by reading the relevant subsection from `.source-materials/textbooks/mckinney-3rd-ed/python-builtin.html` or `numpy-basics.html`
2. Synthesize plain-English version (per Alex's stated preference — no jargon dumps)
3. Concept → question → his answer → my feedback (the format that worked in Module 1)
4. Mix in ~30% review questions on Module 1 Topics to Revisit
5. After each major section, check if anything from the Hands-On Lab content might apply, and surface it early
