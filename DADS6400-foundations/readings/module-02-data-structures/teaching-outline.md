# Module 2 — Full Teaching Outline (Ch 3 + Ch 4 of McKinney)

> Synthesis of every topic covered in *Python for Data Analysis* 2nd Edition, Chapters 3 and 4. Drawn from the chapter TOCs + general knowledge of these (universally taught) Python data structures and NumPy topics. To be used as the teaching map for Module 2 sessions — every bullet below should be covered before Alex calls Module 2 done.
> Captured: 2026-05-11

---

## Chapter 3 — Built-in Data Structures, Functions, and Files

### 3.1 — Data Structures and Sequences

**Tuples**
- Creating tuples — parens vs. just commas (`a, b, c` is a tuple)
- Tuple immutability — what it really means
- Accessing elements (indexing, same as lists)
- Tuple unpacking — `a, b = (1, 2)` and `a, b, *rest = (1, 2, 3, 4, 5)`
- Using unpacking in for loops — `for x, y in pairs:`
- Tuple methods — `count`, `index` (only two, since immutable)
- When to use a tuple vs a list

**Lists (in depth)**
- Creating lists (literals, from iterables, `list()`)
- Adding elements — `append`, `insert`, `extend`
- Removing elements — `pop`, `remove`, `del`
- Concatenating — `+` operator vs `extend`
- Checking membership — `in`, `not in`
- Sorting — `sort()` (mutates) vs `sorted()` (returns new); the immutability gotcha applies here in reverse
- Sorting with a `key` function — `sorted(words, key=len)`
- Slicing in detail — `[start:stop:step]`, including negative step (reverse)
- Copying a list — slice trick `lst[:]`, `list(lst)`, `.copy()`

**Built-in Sequence Functions** (work on lists, tuples, strings, etc.)
- `enumerate(seq)` — pairs index + value, used in `for i, val in enumerate(lst):`
- `sorted(seq)` — returns new sorted list, doesn't mutate
- `zip(seqA, seqB)` — pairs elements from multiple sequences
- `reversed(seq)` — iterates backward
- Why these return iterators in Python 3 (and what that means)

**Dicts (Dictionaries)**
- Creating — `{}` literal, `dict()`, `dict(zip(keys, values))`
- Accessing values — `d[key]` (raises KeyError if missing) vs `d.get(key, default)` (safe)
- Adding / updating — `d[key] = value`
- Removing — `del d[key]`, `d.pop(key)`
- Iterating — `for k in d:`, `d.keys()`, `d.values()`, `d.items()`
- `setdefault` — get-or-insert pattern
- `update` — merge dicts
- Valid dict key types — hashability rule (strings, numbers, tuples ok; lists/dicts NOT ok)
- Why this matters — common bug when trying to use a list as a key

**Sets**
- Creating — `{1, 2, 3}` literal, `set()`, `set([1, 2, 2, 3])` for dedup
- Set operations — `|` union, `&` intersection, `-` difference, `^` symmetric difference
- Method versions — `union()`, `intersection()`, etc.
- Adding/removing — `add`, `remove`, `discard`
- When to use a set vs a list (uniqueness + fast membership lookup)
- Frozenset (immutable set, usable as dict key)

**List, Set, and Dict Comprehensions** ← Important new concept
- List comprehension — `[expr for item in iterable if condition]`
- Set comprehension — `{expr for item in iterable}`
- Dict comprehension — `{key_expr: val_expr for item in iterable}`
- Nested list comprehensions — when readability breaks down
- When to use a comprehension vs a regular for loop
- Why this is Pythonic and shows up everywhere in DA code

### 3.2 — Functions

**Defining functions**
- `def function_name(params):`
- Return values — `return` keyword; default None if omitted
- Multiple return values — actually returns a tuple
- Parameters: positional, keyword, default values
- The `*args` and `**kwargs` patterns (briefly — comes up later)

**Namespaces and scope**
- Local vs global scope — what variables a function can see
- Why modifying a global from inside a function is a trap (unless `global` keyword used)

**Functions are first-class objects**
- Assigning a function to a variable
- Passing functions as arguments
- Returning functions from functions
- Why this matters — used heavily in pandas (`.apply()`, `.map()`)

**Lambda (anonymous) functions**
- Syntax — `lambda x: x * 2`
- When to use a lambda vs a `def`
- Common use: `sorted(items, key=lambda x: x.length)`

**Currying / partial application** — brief mention from `functools.partial`

**Generators and generator expressions** ← Important
- Generator function — `yield` instead of `return`
- Lazy evaluation — generates values on demand, doesn't build a full list in memory
- Generator expression — `(expr for x in iterable)` — parens instead of brackets
- Why this matters — huge memory savings for large data sets

**`itertools` module — quick survey**
- `groupby`, `chain`, `combinations`, `permutations`
- Don't need to memorize; know they exist

**Errors and exception handling**
- `try` / `except` / `finally`
- Catching specific exception types (`ValueError`, `KeyError`, etc.)
- Why blanket `except:` is bad
- Raising your own exceptions — `raise ValueError("message")`

### 3.3 — Files and the Operating System

**Opening files**
- `open(path, mode)` — modes: `'r'` read, `'w'` write, `'a'` append, `'b'` binary
- The `with open(...) as f:` context manager pattern (preferred — auto-closes)

**Reading text files**
- `f.read()` — whole file as string
- `f.readlines()` — list of lines
- `for line in f:` — line by line (memory efficient)

**Writing text files**
- `f.write(str)`
- `f.writelines(list_of_strings)`

**Bytes vs strings**
- Text mode vs binary mode
- Encoding issues (utf-8, etc.) — relevant when you load real-world CSV data

---

## Chapter 4 — NumPy Basics: Arrays and Vectorized Computation

### 4.1 — The NumPy ndarray (multidimensional array)

**Why NumPy exists**
- Python lists are slow for numerical work — each element is a full Python object
- NumPy arrays store homogeneous numbers tightly packed in memory → way faster
- Vectorization — operations apply to the whole array at once, no Python-level loops
- This is the single most important concept in Module 2. Lock it in.

**Creating ndarrays**
- `np.array([1, 2, 3])` — from a list
- `np.zeros(shape)` — array of zeros
- `np.ones(shape)` — array of ones
- `np.empty(shape)` — uninitialized memory (faster but garbage values)
- `np.arange(start, stop, step)` — like Python's `range`, but returns ndarray
- `np.linspace(start, stop, num)` — `num` evenly-spaced values between start and stop
- `np.full(shape, value)` — array filled with a specific value
- `np.eye(n)` — identity matrix

**Array attributes**
- `arr.shape` — tuple of dimensions, e.g. `(3, 4)` for 3 rows × 4 cols
- `arr.dtype` — data type of elements (int64, float64, bool, etc.)
- `arr.ndim` — number of dimensions
- `arr.size` — total number of elements

**Data types (dtypes)**
- Common dtypes: `int8`, `int16`, `int32`, `int64`, `float32`, `float64`, `bool`, `object`
- Why dtype matters — speed, memory, precision
- Casting between dtypes — `arr.astype(np.float64)`
- Implicit conversion — mixing int + float promotes to float

**Arithmetic with arrays**
- Element-wise operations: `arr1 + arr2`, `arr1 * 2`, `arr1 ** 2`
- All arithmetic works element-wise (this is vectorization)
- Broadcasting basics — when arrays of different shapes can be combined (covered more in Ch 4 too)

**Basic indexing and slicing**
- 1D arrays: like Python lists (`arr[0]`, `arr[1:4]`, `arr[-1]`)
- 2D arrays: `arr[0]` is a row, `arr[0, 1]` is a single element, `arr[:, 1]` is a column
- Slices are VIEWS not copies — modifying the slice modifies the original (big difference from Python lists)
- Use `.copy()` if you need a real copy

**Boolean indexing** ← Important
- `arr[arr > 5]` — returns elements where the condition is true
- Combine conditions: `arr[(arr > 5) & (arr < 10)]` — must use `&`/`|`, NOT `and`/`or`
- This is how you filter data in pandas too

**Fancy indexing**
- Indexing with a list/array of indices — `arr[[0, 3, 5]]`
- Returns a copy (unlike slicing, which returns a view)

**Transposing and swapping axes**
- `arr.T` — transpose
- `arr.swapaxes(0, 1)` — swap any two axes

### 4.2 — Universal Functions (ufuncs)

**Unary ufuncs** (one input)
- `np.sqrt`, `np.abs`, `np.exp`, `np.log`, `np.sin`, `np.cos`, etc.
- All work element-wise — no Python loop required

**Binary ufuncs** (two inputs)
- `np.add`, `np.subtract`, `np.multiply`, `np.divide`
- `np.maximum`, `np.minimum` — element-wise pairwise comparison
- `np.power`

**Why ufuncs matter**
- They're the building blocks of fast numerical Python
- Always faster than writing a Python loop
- Same pattern carries into pandas

### 4.3 — Array-Oriented Programming

**Conditional logic as array operations: `np.where`**
- `np.where(condition, value_if_true, value_if_false)` — vectorized if/else
- Way faster than a Python loop with if/else
- This pattern shows up constantly in DA work

**Mathematical and statistical methods**
- `arr.sum()`, `arr.mean()`, `arr.std()`, `arr.var()`
- `arr.min()`, `arr.max()`
- `arr.argmin()`, `arr.argmax()` — index of min/max
- `arr.cumsum()`, `arr.cumprod()` — cumulative sum / product
- All can be applied along an axis — `arr.sum(axis=0)` sums down columns

**Boolean array methods**
- `arr.any()` — true if any element is true
- `arr.all()` — true if all elements are true

**Sorting**
- `arr.sort()` — mutates (in-place)
- `np.sort(arr)` — returns sorted copy
- Sort along an axis for 2D

**Unique and set logic**
- `np.unique(arr)` — sorted unique values
- `np.in1d(arr, vals)` — boolean mask of which elements are in `vals`
- `np.intersect1d`, `np.union1d`, `np.setdiff1d` — set operations on arrays

### 4.4 — File Input and Output with Arrays
- `np.save(path, arr)` — save one array to .npy file
- `np.load(path)` — load it back
- `np.savez(path, a=arr1, b=arr2)` — save multiple arrays
- For text data: `np.loadtxt`, `np.savetxt` (rare — pandas is usually better)

### 4.5 — Linear Algebra
- Matrix multiplication: `np.dot(a, b)` or the `@` operator (Python 3.5+)
- `numpy.linalg` module:
  - `inv(matrix)` — matrix inverse
  - `qr(matrix)` — QR decomposition
  - `svd(matrix)` — singular value decomposition
  - `eig(matrix)` — eigenvalues + eigenvectors
  - `solve(A, b)` — solve linear system Ax = b
  - `det(matrix)` — determinant
- Don't need to master the math; know these functions exist

### 4.6 — Pseudorandom Number Generation
- `np.random.rand(n)` — uniform [0, 1)
- `np.random.randn(n)` — standard normal (mean 0, std 1)
- `np.random.randint(low, high, size)` — random integers
- `np.random.normal(loc, scale, size)` — normal with custom mean/std
- `np.random.seed(42)` — set seed for reproducibility (CRITICAL for ML/DA)
- Why deterministic randomness matters in data analysis

### 4.7 — Example: Random Walks
- Putting it all together — using cumsum + random + boolean masks to simulate
- Worth working through as an example exercise

---

## What I'll prioritize when teaching

**Highest priority (definitely on quiz / Hands-On Lab):**
1. List methods (append, extend, insert, remove, pop, sort vs sorted)
2. Dict basics (creation, lookup, common methods, .get with default)
3. Set basics (uniqueness, basic set operations)
4. List comprehensions — Pythonic shortcut
5. NumPy array creation and basic operations
6. NumPy indexing (basic + boolean) — different from Python lists
7. Vectorized operations vs Python loops (performance + cleanliness)
8. `np.where` for vectorized if/else

**Medium priority (important but less likely on quiz):**
- Tuple unpacking
- Functions basics (def, return, default args)
- Lambda functions (briefly)
- File I/O (open/read/write with context manager)
- NumPy ufuncs

**Lower priority (cover lightly, file away for later):**
- Generators and generator expressions
- Linear algebra
- Random number generation (mention seed though)
- File I/O for arrays
- itertools

## Carryover from Module 1 Topics to Revisit (mix into quizzes per cumulative preference)
- `range(N)` exclusivity
- `5 = x` syntax error pattern
- String immutability
- `=` vs `==`
- Slice exclusivity
- Aliasing trap (`b = a` shares the reference)
- `break` vs `continue`
- Floor division `//`
- Escape characters
