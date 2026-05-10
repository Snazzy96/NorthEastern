# Mosh Python — Loops & Nested Loops (Assigned Coursera Reading)

> **Source video:** [https://www.youtube.com/watch?v=_uQrJ0TkZlc](https://www.youtube.com/watch?v=_uQrJ0TkZlc)
> **Assigned span:** 101:48–115:50 (~14 min)
> **Why we have this:** Coursera Module 1, Lesson 3 (Control Structures Pt 2) tells students to watch this section. Captured for tutoring/quizzing reference.

---


## For Loops — starts 101:48

[101:48] it says the car is stopped, let's stop it one more time, we get this message 
[101:52] again. 
[101:56] In this tutorial, I'm going to talk to you guys about 
[102:00] for loops in python. In the last tutorial, you learned about while loops 
[102:04] you learned that we use while loops to execute a block of code multiple times. 
[102:08] In python we have another kind of loop, that is a for loop, and we use that
[102:12] and we use that to iterate over items of a collection, such as a string. 
[102:16] Because a string is a sequence of characters, so it looks like a collection 
[102:20] so we can use a for loop to iterate over each character in a 
[102:24] string and then do something with it. Here's an example. We type out
[102:28] for then we define a variable, this is what we call a loop
[102:32] variable. In each iteration, this variable will hold
[102:36] one item. So, let's call it item, in 
[102:40] here we type out a string like Python, and then 
[102:44] colon. So with this for loop we can iterate over a string and in each
[102:48] iteration this item variable will hold one character at a time
[102:52] in the first iteration it will be set to p then 
[102:56] in the second iteration it will be set to y, and in the third iteration it will be set to
[103:00] t and so on. So here we are inside our for block,
[103:04] because of the indentation here, so whatever we type here will be executed in
[103:08] each iteration, for now we can simply print this item 
[103:12] now let's run this program and see what happens.
[103:16] So you can see each character in this string is printed on 
[103:20] a new line. Let's look at another example. In Python we can
[103:24] define lists using square brackets, so let me remove this string from
[103:28] here, and define a list using square brackets, 
[103:32] a list is simply a list of items, a list of numbers, a list of 
[103:36] customers, a list of emails, products, blog posts, whatever. 
[103:40] So here we can define a list of names like Mosh, 
[103:44] Jon, Sarah, and then go ahead 
[103:48] and run our program so we can see in each iteration we get one name 
[103:52] and print it on a new line. We can also
[103:56] loop over a list of numbers, for example, 
[104:00] 1, 2, 3, 4, let's run it, again
[104:04] we see each number on a new line, but what if we want
[104:08] a list of numbers? We don't to explicitly type out a list
[104:12] with let's say 100 or 1000 numbers, we don't want to type, 5, 6
[104:16] 7 all the way to 100. That is when we use the range function. 
[104:20] So, let me delete this, 
[104:24] In Python we have a built in function called range, for creating
[104:28] range of numbers. So, we give it a number, let's say 10, 
[104:32] let's run this program, now we can see
[104:36] here on the terminal we have 0 all the way
[104:40] to 9. So 10 is not included. 
[104:44] So basically when we call the range function, this range creates
[104:48] an object, it's not a list, it's a special kind of object we can 
[104:52] iterate over, in each iteration this object will spit out a new number.
[104:56] We can also work with a  range of numbers here, let's say you want to start 
[105:00] from 5, and go all the way to 10. 
[105:04] So, let's run our program, now we have the numbers 
[105:08] 5, 6, 7, and 9. Also, this range
[105:12] function can optionally take a step, so we can pass
[105:16] two asa step to this function, 
[105:20] and when we run our program, we can see our first number
[105:24] is 5, now we go two steps forward to get 7, 
[105:28] once again we go to two steps forward we get 9 and that is
[105:32] the end of our range. So this is the basics of using for loops in python. 
[105:36] Now here's an exercise for you. I want you to write a program 
[105:40] to calculate the total cost of all the items in a shopping cart. 
[105:44] So let's say we have a list of prices like 10, 
[105:48] 20, and 30, I want you to use a for loop, 
[105:52] to calculate the total cost of all the items in our imaginary shopping cart, 
[105:56] so calculate that, and then print it on the terminal. That's pretty
[106:00] easy. And you should do it in a couple minutes. 
[106:04] So as you learned we use for 
[106:08] loops to iterate over all the items in a  collection, 
[106:12] a collection can be a string, it can be a list, it can be a range object that is
[106:16] returned from the range function. Anything, any kind of object that has multiple
[106:20] items. So in this example we're going to use a for loop to iterate over
[106:24] the list of prices. So for item in 
[106:28] prices, colon, and by the way this loop variable
[106:32] we don't have to call this item, can call this anything. For example, in this case
[106:36] we can rename it to price. So for price, 
[106:40] in prices. Now in each iteration this
[106:44] price will hold one value. In the first iteration it's going to hold 10, then it's
[106:48] gooing to be 20, and then it's going to be 30. So we need to define 
[106:52] another variable to calculate the total so
[106:56] we define that outside of our for loop, let's call it total
[107:00] and initially we set it to 0. Now in each
[107:04] iteration we get the current price and add it to the total so
[107:08] we write total equals total plus price 
[107:12] or as you learned earlier we can use the augmented 
[107:16] assignment operator to simplify this code. 
[107:20] So, after our for loop. This total variable has 
[107:24] a total of all the prices we can simply print it here, 
[107:28] or we can use a formatted string, so a string 
[107:32] prefix with f, the other label, like total, 
[107:36] curly braces to dynamically include some value in our string, 
[107:40] in this case our total variable. So let's go ahead 
[107:44] and run this program, there you go, so the total cost of

## Nested Loops — starts 107:46

[107:48] all the items in our imaginary shopping cart is 60. 
[107:56] In this tutorial I'm going to talk to you guys about nested loops
[108:00] in python. Using a nested loop basically means adding one loop
[108:04] inside of another loop, and with this technique we can do some amazing things
[108:08] for example we can easily generate a list of coordinates. So, a
[108:12] acquired (?) as you know is a combination of x and y 
[108:16] value. Let's say 0 and 0. Now let's say you wan to generate
[108:20] a list of coordinates like this. So we have 0 and 0, 
[108:24] then we'll have 0 and 1, then 0 and 2, next
[108:28] we're going to change x, so we're going to use 1 for x, 
[108:32] and once again we're going to use these 3 values for the y coordinates
[108:36] so 1 and 0 then 1 and 1 
[108:40] and 1 and 2, you got the point. We can
[108:44] easily generate these coordinates using nested loops. Let me show you. 
[108:48] So, we start with one loop, let's say for x in
[108:52] range 4. With this loop, we can generate value 
[108:56] for the x coordinate. Let's print this on the terminal,
[109:00] Okay, so, we get the values, 0 
[109:04] to 3. Now for each x, like 0, we 
[109:08] should generate a few y values. So that is where we use
[109:12] a nested loop. So inside of this loop we're going to add
[109:16] another loop, so instead of just printing x first we want to add 
[109:20] another loop, for y in range 
[109:24] let's say 3, now we can print x and y together 
[109:28] so, print, here, we use a formatted string. 
[109:32] to display coordinates like this. So we add parenthesis 
[109:36] inside of this parenthesis first we need to add x so curly braces
[109:40] x then a comma followed by 
[109:44] another set of curly braces, and y, 
[109:48] let's run this program and see what we get. 
[109:52] There you go. So, we have these coordinates 
[109:56] 0 and 0, 0 and 1, 0 and 2, then you have
[110:00] 1 and 0 1 and 1 1 and 2 and so on. So let me explain exactly 
[110:04] how this program gets executed. So in the first iteration, 
[110:08] of our outer loop, x is 0. Now we are
[110:12] on line 2, here we have a new loop which we call an
[110:16] inner loop. In this inner loop, in the first iteration y 
[110:20] is going to be 0, so we print 0 and 0 on the
[110:24] terminal. Now the control goes back to line 2 or our
[110:28] inner loop. In this second iteration y will be set to 1, but
[110:32] we are still in the first iteration of our outer loop. So 
[110:36] x is still 0, but now y is incremented to 1. 
[110:40] So that is why we see 0 and 1 on the terminal. 
[110:44] Once again, the control goes back to line 2, we are in the third 
[110:48] iteration of our inner loop, so this will continue until our inner loop
[110:52] completes. That is when y reaches 2 because 
[110:56] this range function generates number 0 to 3 but not including 
[111:00] 3. So we'll have 0 1 and 2. After this inner loop completes, 
[111:04] then the control goes back to line 1, and at this point we're going to
[111:08] be in the second iteration of our outer loop. So x will be 
[111:12] 1, then the control will be moved to line 2, or our inner 
[111:16] loop, at this point, this range function is going to generate the numbers 0
[111:20] to 3 one more time. So this inner loop will be executed 3 times.
[111:24] And then we'll go back to our outer loop. So this is how
[111:28] nested loops get executed. 
[111:32] Okay, here's an exercise for you, but this one is a little bit 
[111:36] more challenging then the exercises you have done so far. So I really don't 
[111:40] expect you to do it, but if you do it, wow, I will be so proud of you, 
[111:44] so see what I've done here? Using nested loops, 
[111:48] I've written some code to draw this f shape, can you see that? So I
[111:52] let me give you a hint, first of all we have this
[111:56] list, called numbers, in this list we have these values, 
[112:00] 5, 2, 5, 2, 5, 2. These values determine
[112:04] the number of x's we have in each line. So, 
[112:08] for example, the first item in this list, this tells us that we should have 
[112:12] 5 x's on the first line. There you go, so 1, 2, 3, 
[112:16] 4, 5, on the second line we're going to have 2 x's, 
[112:20] on the third line we're going to have 5 x's like this. 
[112:24] So I've written code to convert a simple list of numbers
[112:28] into a shape like this. Now here's a tip for you. 
[112:32] Using your for loop you need to iterate over this list. In
[112:36] each iteration you get one number, this determines the number of x's
[112:40] to be displayed on that particular line. So if you want to cheat, 
[112:44] you can get this number and multiply by a string that contains x, 
[112:48] so if you multiply x by 5, we'll get 5 x's, that's not what 
[112:52] I want you to do. I want you to use an inner loop here to 
[112:56] generate a string that contains 5 x's. So imagine 
[113:00] in Python we cannot multiply a string by a number
[113:04] so to solve this problem we need a nested loop. So go ahead and spend 
[113:08] five minutes on this exercise. And by the way, do your best to solve this. It is
[113:12] a little bit challenging, but it's not extremely difficult. It just requires
[113:16] a little bit of focus. You'll see my solution next. 
[113:20] Alright so first we need to iterate over
[113:24] all the items in this list. So for item 
[113:28] in numbers, or, you could rename this variable 
[113:32] to x_count. That is the number of x's
[113:36] on each line. Okay? Now I told you that if you want to cheat you can write code 
[113:40] like this. Print x times 
[113:44] x underline count. If you run this program we get the same 
[113:48] output. So this is the beauty of Python, with Python
[113:52] we can write expressions like this, we can multiply a string by a number to
[113:56] repeat it. A lot of other programming languages don't support this feature. But
[114:00] for this exercise, I wanted you to imagine that we don't have this feature in Python 
[114:04] so you will have to use an inner loop to solve this problem. Here's how
[114:08] it works. In the first iteration, x count is going to be 5.
[114:12] So we need to generate 5 x's. How can we do that?
[114:16] Well, let's say we define a variable called output and initially set it to
[114:20] an empty string. Now we need to add 5 x's to this string. So, 
[114:24] we can use another loop for count in range, 
[114:28] of x underline count. So we're using the range function
[114:32] to generate a sequence of numbers from 0 up to
[114:36] x count. So in our first iteration x count is going to be 5, so
[114:40] range of 5 would generate the numbers 1, 2, 3, 4. 
[114:44] So this inner loop will be executed 5 times. 
[114:48] That is exactly what this count represents. 
[114:52] So now in each iteration we simply need to
[114:56] append an x to our output variable. So we set
[115:00] output, plus, equals x, 
[115:04] and then after this inner loop we simply print 
[115:08] the output. With his we'll print 5 x's on 
[115:12] the first row. Then we go to the second iteration of our outer loop. 
[115:16] At this point x count is going to be 2, now
[115:20] on line 3, we're going to reset our output variable to an
[115:24] empty string. So we start over. Then we go to our inner loop, 
[115:28] this loop will be executed 2 times, so we'll append to x's 
[115:32] to the output variable and then print it, as simple as that. 
[115:36] So see, it wasn't really that difficult, but it was slightly more difficult then the
[115:40] previous exercises. So let's run this program, there you go. 
[115:44] Now if you're adventurous, I want you to modify the values that we have
[115:48] in our numbers list,