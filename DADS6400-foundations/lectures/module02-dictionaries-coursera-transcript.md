# Module 2 — Lesson 2: Dictionaries (Coursera transcript)

**Source:** https://www.coursera.org/learn/foundations-for-data-analytics-part-1/lecture/uWxp8/dictionaries
**Duration:** 4 min
**Captured:** 2026-05-17

> Note: video title is "Dictionaries" but the content also covers **Sets**. Slide header reads "Dictionaries & Sets."

---

Dictionaries are a cornerstone of Python's data structure, offering both flexibility and efficiency. At their core, dictionaries are unordered collections of key-value pairs. This means they do not maintain a sequence like lists or arrays. Instead, data is fetched using unique keys.

Creating a dictionary is intuitive. You use curly braces with key-value pairs separated by colons. In our example, we have defined a dictionary named "person" with keys like name, age, and student, each associated with specific values.

Accessing values is a breeze. Simply use the key within square brackets. For instance, `person["name"]` gives us the name of the person from our dictionary.

Dictionaries are indispensable when you need a structure that allows for swift data retrieval through unique keys, especially when dealing with large amounts of data.

Dictionaries in Python come packed with a myriad of operations to facilitate efficient data handling. Let's explore these.

- **Add / update entry:** adding or updating a key-value pair is straightforward. Just reference the key and assign it a value. In our example, we're adding "publisher" and updating the year of our book.
- **Remove entry:** using the `del` statement, we can swiftly remove a key-value pair. Here, we're removing the year entry from our book.
- **Get value:** the `get` method allows for safe value retrieval, returning `None` if the key doesn't exist. We use it to fetch the book's author.
- **List keys and values:** the `keys()` and `values()` methods return lists of all keys and values respectively. This is beneficial when you want a comprehensive view of the dictionary structure.
- **Check key existence:** a simple yet powerful feature is checking for a key's presence using the `in` keyword. We are checking if our book has a title key.

---

## Sets (covered in the same video)

Sets are essentially unordered collections of unique elements. Think of them as bags where you can only store one of each item, and the order doesn't matter. They are similar to lists or tuples but with the guarantee that each item is unique.

Creating a set is easy. You can either use curly braces, like with dictionaries but without the key-value pairs, or you can use the `set()` constructor.

Sets, as you might recall, are unordered collections of unique elements. This uniqueness property offers a rich set of operations that are both intuitive and highly useful.

Starting with the basics:
- You can **add** an element to a set using the `add` method.
- You can **remove** an element using the `remove` method.

One of the most fundamental set operations is the **union**, represented by the vertical bar or pipe symbol (`|`). It combines two sets while keeping each element unique.

Conversely, the **intersection** operation, represented by ampersand (`&`), retrieves items that are common to both sets.

The **difference** operation, symbolized by the minus sign (`-`), returns elements that are in the first set but not in the second.

Moving on, the **symmetric difference** operation (`^`) returns elements that are unique to each set. It's a way to find out what's different between two sets.

Lastly, the `issubset` and `issuperset` methods can be used to check if a set is a subset or superset of another set, respectively.

As we look at this comparison table, we see the distinct characteristics of each data structure in Python. This table gives a quick overview, allowing you to pick the right structure for your specific needs.
