# Mosh Python — Strings Section (Assigned Coursera Reading)

> **Source video:** [https://www.youtube.com/watch?v=_uQrJ0TkZlc](https://www.youtube.com/watch?v=_uQrJ0TkZlc)
> **Assigned span:** 29:31–48:33 (~19 min)
> **Why we have this:** Coursera Module 1, Lesson 1 (Python Fundamentals) tells students to watch this section. Captured for tutoring/quizzing reference.

---


## Strings — starts 29:31

[29:36] In this tutorial, you're going to learn more about Python strings. 
[29:40] So I've defined this course variable and set it to Python for beginners
[29:44] now earlier I told you you could use both single and double quotes
[29:48] to define a string, but there are times you have to use a specific form,
[29:52] otherwise you're going to run into issues. Here's an example. Imagine you wanted to
[29:56] change this string into Pythons course for Beginners. 
[30:00] So we want to add an apostrophe, like this, 
[30:04] Course for Beginners. You can immediately say this is going
[30:08] crazy, because our string starts here and then terminates here, 
[30:12] all these characters that we have here after the second apostrophe
[30:16] Python interpreter doesn't know what they are. So to solve this problem
[30:20] we need to use double quotes to define our string so we can have 
[30:24] a single quote in the middle of the string. So let's change this
[30:28] to double quotes, now you can see it adds another double quote to close it, 
[30:32] you have to manually remove this, and also one more time
[30:36] at the beginning of the string, we need to add another double quote. Now
[30:40] you can see error is gone, so if you print course 
[30:44] we see Python course for beginners. 
[30:48] Beautiful. Now let's say we don't want this apostrophe here, so we have
[30:52] Python for Beginners, but we want to put Beginners in
[30:56] double quotes. Once again, if you add a double quote here Python interpreter gets
[31:00] confused because it assumes the second double quote indicates that
[31:04] end of the string, so it doesn't know what these characters are, so to solve this
[31:08] we need to change our double quotes to single quotes 
[31:12] like this. And then we can add double quotes in the middle
[31:16] of the string. Now let's run this program, there you go. 
[31:20] So we get Python for Beginners. So these are the cases
[31:24] for using single or double quotes. Now in all the examples
[31:28] I've shown you so far we only deal with short strings, but what if you wanted to define 
[31:32] a string that is multiple lengths? For example, what if you wanted to define a string 
[31:36] for the message that we send in an email. In that case we need to use 
[31:40] triple quotes. So. We delete this. 
[31:44] Now we add three quotes, so 1, 2, 3, there you go, 
[31:48] So, we have three quotes to start our string and three 
[31:52] to terminate it. Again these quotes can be single or double quotes. 
[31:56] Okay? Now, with this we can define a string that spans 
[32:00] multiple lines. For example, we can say Hi Jon 
[32:04] here is our first email to you. Thank you, 
[32:08] The Support Team. Like that.
[32:12] Now, let's run this program and here's the
[32:16] result. So, we get this beautiful multi line
[32:20] string. Now let's change this back to something simple 
[32:24] so, we can look at other characteristics of strings and Python. 
[32:28] So I'm going to use single quotes and set the course name to Python
[32:32] for Beginners. Now here we're going to use square 
[32:36] brackets to get a character and a given index in this string. 
[32:40] Let me show you. So to get the first character we use square brackets 
[32:44] and type 0. So the index of the first character 
[32:48] in the string is 0. In other words, this is how Python
[32:52] strings are indexed. 0, 1, 2, 3, 4, etc. 
[32:56] So the index of the first character is 0, the second character is
[33:00] 1, and so on. So let me delete this and run this program
[33:04] we get p. We can also use a negative 
[33:08] index here. And this is one of the features that we don't have in other programming languages 
[33:12] as far as I know. So we have negative index we can get the characters
[33:16] started from the end. So if I pass negative 1 here, 
[33:20] Assuming that 0 is the index of the first character 
[33:24] negative 1 is the index of the last character. So when we run 
[33:28] this program we should see s. Let's run it, there you go,
[33:32] we get s, if we pass negative 2, this will return
[33:36] the second character from the end. Let's run it one more time, 
[33:40] now we get R because that is the second character from the end. 
[33:44] Okay? So place close attention to this square brackets syntax 
[33:48] because quite often it's the topic for online Python tests 
[33:52] or university exams, so if you're preparing for a python test, 
[33:56] make sure to watch this tutorial one more time and understand exactly how
[34:00] this square brackets syntax works, we can also use a similar 
[34:04] syntax to extract a few characters instead of 1 character. 
[34:08] For example, if we type 0, 
[34:12] colon 3, Python interpreter will return all the characters
[34:16] starting with this index all the way to this
[34:20] second index, but it does not return the character at this index. 
[34:24] In other words, back to these indexes 
[34:28] so you have 0, 1, 2, 3, and so on. When you run this program. 
[34:32] Python interpreter will return the characters starting from the
[34:36] index 0 all the way to index 3, 
[34:40] but excludes the character and index 3, 
[34:44] so when we run this Python program we're going to see pint (?). Let me show you, so we're going to
[34:48] delete this line, run this program, there you go. 
[34:52] We get pint. Now here we also have default values for
[34:56] the start and end index. So if we don't supply 
[35:00] the end index, Python will return all the characters to the end of the string. 
[35:04] Let's take a look. So run this program, there you go,
[35:08] Python for Beginners. But if you change the start index to 1, 
[35:12] this will exclude the first character so when we
[35:16] run this program, we see ython so p is removed. 
[35:20] Okay? Now similarly we have a default value for the
[35:24] start index, so if we don't supply the start index 
[35:28] but add an end index like 5. Python interpreter will assume 
[35:32] 0 as the start index, so, let's run
[35:36] this program, there you go, we get pytho. 
[35:40] Now what if we leave both the start and end
[35:44] index? Well, I told you? Now in this case 0 will be assumed
[35:48] as the start index, and the length of the string will assume
[35:52] as the end index. So with this syntax, you can basically copy
[35:56] or clone a string. In other words, if I define
[36:00] another variable here, let's call it another and set it to course 
[36:04] square brackets with just a colon, now this expression will
[36:08] return all the characters in the course variable so
[36:12] variable will be copy of our first variable. Let's take a look, so, 
[36:16] let's print another, and load our
[36:20] program there you go, we get Python for beginners. So once again
[36:24] the square bracket syntax is pretty important if you're preparing for online
[36:28] python tests, or college exams, make sure to watch this tutorial again. 
[36:32] Now here's a little exercise for you. I'm going to delete all this code 
[36:36] define a variable, called name, and set it to Jennifer. 
[36:40] Now when we print name 
[36:44] of 1: negative 1
[36:48] what do you think we're going to see on the terminal? I want you to use your knowledge 
[36:52] to tell what we're going to see on the terminal, we're now running this program. So
[36:56] pause the video, think about it for a few seconds, then come back and continue watching. 
[37:04] So this expression will return the characters starting from 
[37:08] index 1 which is the second character
[37:12] all the way to the first character from the end, but excluding
[37:16] the character at this index. In this case, the first character from the
[37:20] in is r, so r will be excluded, in other words we're going to see
[37:24] all the characters starting from e all the way 
[37:28] to the second e. Let's take a look. So I'm going to run this program 
[37:32] there you go. This is what we get, 

## Formatted Strings — starts 37:36

[37:36] I hope you guessed it right. 
[37:40] In this tutorial, we're going to look at 
[37:44] formatted strings in Python programming language. Formatted strings are
[37:48] particularly useful in situations where you dynamically generate some
[37:52] text with your variables. Let me show you. Let's say we have two variables 
[37:56] first name and last name. So first we set this to
[38:00] John, and last we set this to Smith. Now it's better
[38:04] to call these variables first name and last name, because they're more
[38:08] descriptive. But here I'm using shorter names because I want you to see the entire code on display 
[38:12] screen. So let's say with these two variables, we want to generate
[38:16] some text like this. Jon, in square brackets 
[38:20] Smith is a coder. Let's say we want to print this on
[38:24] the terminal. How do we do this? Well, we define another variable 
[38:28] like message, now here we add the first name, 
[38:32] now we need to concatenate this, with a string that contains a space 
[38:36] and a square bracket next we need to add a last name, 
[38:40] then we need to add a string that contains
[38:44] the closing square brackets followed by is a coder
[38:48] okay? So, then, 
[38:52] if you print message and run this program 
[38:56] to see John Smith is a coder, right? Now, 
[39:00] while this approach perfectly works, it's not ideal 
[39:04] because as our text gets more complicated it becomes harder to
[39:08] visualize the output. So someone else reading this code, they have to 
[39:12] visualize all the string concatenations in their head. This is where we use
[39:16] formatted strings, they make it easier for us to visualize the output. So, 
[39:20] I'm going to define another variable, let's say
[39:24] msg short for message, and set this to a formatted string. A formatted
[39:28] string is one that is prefixed with an f. So f, 
[39:32] quotes. Now in between the quotes, first we want to add
[39:36] the value of the first name variable, so, 
[39:40] we add curly braces and here we type first.
[39:44] Next we add a space, we add our square brackets, in between the square 
[39:48] brackets, we want to display the last name so once again we add curly
[39:52] braces, and type last, and finally here we type 
[39:56] is a coder. So this is what we call the formatted
[40:00] string. With these curly braces, we're defining place holders
[40:04] or holes in our string, and when we run our program these holes 
[40:08] will be filled with the value of our variables. So here we have two place holders
[40:12] or two holes in our string. One is for the value of our first name 
[40:16] variable and the other is for the value of the last name variable. 
[40:20] But compare this formatted string with string 
[40:24] concatenation. With this formatted string we can easily visualize 
[40:28] what the output looks like, right? Now let's print this other
[40:32] terminal to make sure we get the same exact output. So, let's print message
[40:36] there you go. So Jon
[40:40] Smith is a coder. So to define formatted strings, 
[40:44] prefix your strings with an F and then use curly braces 
[40:48] to dynamically insert values into your strings. 

## String Methods — starts 40:50

[40:56] In this Python tutorial, I'm going to show you some really cool things you can do with Python
[41:00] strings. So let's start by defining a variable, 
[41:04] course and we set that to Python for
[41:08] beginners. Now to calculate the number
[41:12] of characters in this string, you can use a built in function called len.
[41:16] So len we give it this course variable, and then, 
[41:20] we can print the result. Let's run this program, 
[41:24] so as you can see we have 20 characters in this string, this is 
[41:28] particularly useful when you receive input from the user. For example you have
[41:32] noticed that when you fill out a form online, each input field 
[41:36] often has a limit. For example, you might have 50 characters for your name, 
[41:40] so using this len function we can enforce a limit on the number of characters 
[41:44] in an input field. If the user types in more characters than we allow, 
[41:48] we can display an error, now, this, 
[41:52] len function is another function built into Python, it's 
[41:56] a general purpose function, so it's not limited to counting the number of characters in a 
[42:00] string, in the future when we look at lists, I want to show you that we can use this
[42:04] function to count the number of items in a list. So it's a general purpose
[42:08] function. Now we also have functions specifically for strings 
[42:12] for example we have functions for converting all these characters to upper case
[42:16] or lower case. To access these functions we use the dot operator. 
[42:20] let me show you. So first we type course, 
[42:24] then dot look these are all the functions 
[42:28] that are specific to strings. Now in more accurate terms, 
[42:32] you refer to these function as methods, this is a term 
[42:36] in object oriented programming that we want to look at in the future, but for now, what I want you to take away,
[42:40] is that when a function belongs to something else, or is specific 
[42:44] to some kind of object, we refer to that function as a method. 
[42:48] For example, here we have this function, upper, for converting the string 
[42:52] into upper case, now more accurately because this function
[42:56] is specific to a string, we refer to this as a method. In contrast
[43:00] len and print are general purpose functions, they don't belong 
[43:04] to strings or numbers or other kinds of objects. 
[43:08] So this is the difference between functions and methods. Now let's take  look at this
[43:12] upper method. So, let's print the results
[43:16] and we run our program, there you go, 
[43:20] you get all these characters displayed in uppercase. Now note this method 
[43:24] does not change or modify our original string, in fact 
[43:28] it creates a new string and returns it. So, 
[43:32] if we print our course variable right after we
[43:36] call the upper method, we can see that our course variable still 
[43:40] has it's original form, so let's run this program one more time, there you 
[43:44] go. Look, here is our original course variable, it's not modified. 
[43:48] Now similar to the upper method we have another method
[43:52] for converting a string into lower case. So let me show you. 
[43:56] Print, course.lower. 
[44:00] Now, let's run the program, so on the second line you can see, 
[44:04] all characters are in lower case. Now there are times
[44:08] that you want to find a character or a sequence of characters in a string. 
[44:12] In those situations you can use the find method. So let me delete
[44:16] these few lines. Call course.
[44:20] find here we pass a character, let's say 
[44:24] p, and this will return the index of the first occurrence 
[44:28] of that character, let me show you. So let's print the result
[44:32] we get 0, because the 
[44:36] index of the first capital p in the string is 0. 
[44:40] As another example, if we pass a lower case o here, 
[44:44] let's see what we get, we get 4 because 
[44:48] the index of this o here is 4. Now note that the
[44:52] find method is case sensitive, so it's sensitive to 
[44:56] lower case and and upper case characters. As an example if you pass an upper case 
[45:00] here and run this program, we get negative 1 because
[45:04] we don't have an upper case o anywhere in this string, okay?
[45:08] We can also pass a sequence of characters, for example, we can pass
[45:12] beginners with a capital B
[45:16] let's run this program, we get 11 because 
[45:20] beginners starts with index 11, now we
[45:24] also have method for replacing a character or a sequence of characters
[45:28] and that is called replace. So let's change find 
[45:32] to replace let's say we want to replace beginners with
[45:36] absolute beginners, so we add a comma to pass a second value
[45:40] to this function, or more accurately this method. We add a string, 
[45:44] here I'm going to pass absolute beginners. 
[45:48] Okay, now let's run this program,
[45:52] so, we get python for absolute beginners. 
[45:56] Again, this method like the find method is case sensitive so 
[46:00] if you pass beginners all in lowercase, this method is
[46:04] not going to find this exact word in our string, so it's not going to
[46:08] place it with absolute beginners. Let's take a look. So I'm going to run the program
[46:12] One more time, look, we still get python for beginners. 
[46:16] We can also replace a single character, for example we can replace
[46:20] capital p with let's say capital 
[46:24] j. Now when we run this program we get
[46:28] jython for beginners. So these are the find and replace methods
[46:32] and one last things I want to show you in this tutorial. There are
[46:36] times that you want to check the existence of a character or sequence of characters in your 
[46:40] string. In those situations you use the in operator, 
[46:44] so let's say you want to know if this string contains the word python. 
[46:48] We can write an expression like this. String
[46:52] python space in space course. 
[46:56] So we're checking to see if python is in
[47:00] course variable. And this is an expression that produces a boolean
[47:04] value, and I get true or false, so we refer to this expression
[47:08] as a boolean expression, now if we print this on the terminal, 
[47:12] we should get true, and by the way 
[47:16] I'm going to delete the second line, we don't need it anymore, so run the program 
[47:20] we get true, but if I change this capitol p to a lower case
[47:24] p and run the program we get false because we don't have
[47:28] is exact sequence of characters in our strings. 
[47:32] Now note that the difference between the in operator and the find method
[47:36] is that our find method returns the index of 
[47:40] character or sequence of characters but the in operator 
[47:44] produces a boolean value. Do we have this or not? 
[47:48] So that's the difference. Now let's recap all the cool things you learned
[47:52] to do with strings in this tutorial. We can use the len function
[47:56] to count the number of characters in a string, this is the general
[48:00] purpose function built into python, we also have specific functions 
[48:04] for strings which we refer to as methods, these include 
[48:08] upper for converting a string into uppercase
[48:12] you also have lower and title methods, 
[48:16] you learn about the find method which returns the index 
[48:20] of a character or sequence of characters, we have 
[48:24] the replace method for replacing characters and words in a string and finally 
[48:28] you learned about the in operator. So some characters 
[48:32] in a string. 