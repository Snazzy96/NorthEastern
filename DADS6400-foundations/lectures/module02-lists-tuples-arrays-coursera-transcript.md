# Module 2 — Lesson 1: List, Tuples, and Arrays (Coursera transcript)

**Source:** https://www.coursera.org/learn/foundations-for-data-analytics-part-1/lecture/Ms79k/list-tuples-and-arrays
**Duration:** 7 min 54 sec
**Captured:** 2026-05-17

---

Python provides a rich set of built in data structures, making it powerful and flexible programming language.

Lists are one of the most versatile data structures in Python. They are at their core ordered collections, meaning the order in which you add the elements is preserved. But what's even more powerful about lists is their mutability. You can modify them after they have been created.

Let's look at an example. Here we have a list named my-list that contains mix of integers, strings, and a floating point number. With the append method, we are adding the string "world" to our list. When we print it, the output clearly shows the newly added element, illustrating both the ordered nature of the list and its mutable characteristic.

Lists in Python come with a plethora of built-in operations that allow for efficient manipulation and querying of data.

- **Append:** this operation lets you add an element to the end of the list.
- **Remove:** as the name suggests, this operation removes a specified element from the list.
- **Insert:** this allows you to insert an element in a particular position in the list.
- **Index:** this operation fetches the index of the first occurrence of the specified element. When we look for "cherry", it returns the index two.
- **Sort:** this operation arranges the elements of the list in ascending order by default, giving us a neatly sorted list of fruits.

Understanding indexing and slicing is fundamental when you're working with lists in Python. Let's break them down.

**Indexing:** this is the process of accessing a single element from the list. By using square brackets, we can retrieve any element based on its position. For instance, numbers[0] gives us the first element. But here is a neat trick — Python supports negative indexing, meaning numbers[-1] fetches the last element.

**Slicing:** this is where the magic happens. Slicing allows you to carve out a portion or slice of the list. The format is start, stop, and step. Remember, while the start index is inclusive, the stop index is exclusive. For example, numbers[0:3] gives us the first three elements. But slicing can do more — with the step parameter we can say "get every second element", as seen with numbers[::2], which gives us all even-indexed elements. And the fun trick: using a negative step like numbers[::-1] reverses the list.

---

Tuples are an integral data structure in Python, often likened to lists, but with a twist. Tuples are ordered collections, just like lists — the sequence in which you place the elements is retained. However, the defining trait of tuples is their immutability. Once you define a tuple, it remains unchanged, ensuring your data stability and integrity.

Defining tuples is straightforward. You use parentheses. For instance, we have a tuple named planets containing names of some celestial bodies.

Tuples, though immutable, come with a range of operations, allowing for effective data interaction.

- **Indexing:** just like lists, tuples support indexing to fetch individual elements. In our example, colors[0] gives us the color red.
- **Slicing:** carving out portions of a tuple is done seamlessly with slicing. For instance, colors[:2] provides the first two colors considered primary in our example.
- **Count:** the count operation is handy when you want to know the occurrence of a specific element. With colors.count("red"), we find out that red appears twice in our tuple.
- **Length:** a simple yet indispensable operation. The len() function gives the total number of elements in a tuple. Using len(colors), we assert that our tuple has five colors.

While tuples are static in nature, these operations ensure that you can efficiently interact with and gather insights from them.

---

Arrays, while similar to lists in many respects, have their own unique set of characteristics in Python. Unlike lists that can house a mix of data types, arrays are collections of homogeneous elements. This means every element in an array must be of the same type. This can be advantageous in scenarios where you need strict type enforcement and memory efficiency.

To utilize arrays in Python, we need to import the array module. An array is then defined with a typecode which dictates the type of elements it can store. In our example, we use typecode 'i' for integers to create an integer array.

Arrays, being similar to sequences, support operations like indexing, slicing, and so on. As shown in the example, we can easily access and modify the third element of our integer array.

Arrays in Python, while primarily used for homogeneous collections, come equipped with a set of operations akin to lists.

- **Append:** this operation lets you add an element to the end of the array. In our example, we are appending the number six to our numbers array.
- **Extend:** with this you can add multiple elements at once. We are extending our array with numbers 7 and 8.
- **Pop:** this operation removes and returns the last item unless the index is specified. We use it to remove the last number from our array.
- **Index:** this fetches the index of the first occurrence of the specified element. In our case, searching for the number 4 returns its position.
- **Count:** the count operation tells how many times a specific element appears in the array. We are counting the occurrences of the number 3 in our example.
- **Reverse:** as the name suggests, this operation reverses the array in place.

While arrays in Python are less flexible than lists, their operations ensure efficient handling of data when type consistency and memory efficiency are paramount.

---

## Tutor's quick note for Alex

The "arrays" this lecture is talking about are Python's built-in `array.array` module — NOT NumPy arrays. The course mostly conflates them in casual usage, but they're different:

- `array.array` — Python stdlib, rarely used in real DA work.
- `numpy.ndarray` — what literally everyone in data analytics actually uses. This is what McKinney Chapter 4 covers.

In practice, when anyone says "array" in DA, they mean NumPy. We'll cover NumPy in detail separately.
