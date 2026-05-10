# Mosh Python — If Statements (Assigned Coursera Reading)

> **Source video:** [https://www.youtube.com/watch?v=_uQrJ0TkZlc](https://www.youtube.com/watch?v=_uQrJ0TkZlc)
> **Assigned span:** 58:17–66:32 (~8 min)
> **Why we have this:** Coursera Module 1, Lesson 2 (Control Structures Pt 1) tells students to watch this section. Captured for tutoring/quizzing reference.

---


## If Statements — starts 58:17

[58:24] In this tutorial, I'm going to talk to you about if statements in Python 
[58:28] if statements are extremely important in programming and they
[58:32] allow us to build programs that can make decisions based on some condition. 
[58:36] So if some conditions are true we're going to do certain things, otherwise we're going to do other
[58:40] things. Here's an example. Over here I've got this text file with
[58:44] a bunch of rules for our program. If it's a hot day, perhaps we want to
[58:48] tell the user it's a hot day, so make sure to drink plenty of water. 
[58:52] Otherwise, if it's cold, so here's another condition
[58:56] if this condition is true we're going to tell the user it's a cold day 
[59:00] so where warm clothes. And otherwise if it's
[59:04] either hot or cold, we want to tell the user it's a lovely day. 
[59:08] So let me show you how to write a program that simulates these rules. So, 
[59:12] back to our program here, we start by defining a boolean variable 
[59:16] is underline hot. We set this to true. 
[59:20] Next, we add an if statement, so if, here
[59:24] we need to add a condition, in this case we're going to use our boolean variable. So, 
[59:28] is underline hot. So if this values to true. 
[59:32] Then we're going to do certain things. In this case, we want to tell the user
[59:36] hey it's a hot day, drink plenty of water. So, back to our program 
[59:40] after our condition we add a colon, now, 
[59:44] note that when I press enter pycharm automatically indents 
[59:48] our cursor. Now any code that we write here will be executed 
[59:52] if this condition is true, otherwise it will be ignored. Here
[59:56] is an example. Let's write a print statement, here I'm going to use
[60:00] double quotes because I want to use an apostrophe in our string. So, 
[60:04] it's a hot day. Now let's press enter
[60:08] you can see the cursor is still indented, that means we can write more code 
[60:12] that we executed if this condition is true, in this case let's say we don't want to
[60:16] write any extra code, so to terminate this block 
[60:20] we need to press shift and tab, now the cursor is at the beginning of the line
[60:24] so lets write a print statement with a message like
[60:28] enjoy your day. Now when we run this program, because
[60:32] this condition is true, you're doing to say this message followed by
[60:36] this second message, take a look, so run, there you go, it's a hot day
[60:40] enjoy your day. But if I go over here and 
[60:44] change this boolean value to false and run the program again, our
[60:48] first message disappears and we only see the second message, enjoy 
[60:52] your day. So this is how if statements work. Now back
[60:56] here we can add another print statement let's say
[61:00] drink plenty of water. 
[61:04] Now because this spirant statement is also indented it will be
[61:08] executed if this condition is true. So I'm going to revert is hot to true 
[61:12] and run the program one more time. There you go, so 
[61:16] it's a hot day, drink plenty of water, and enjoy your
[61:20] day. Alright now let's add a second rule here, if
[61:24] it's hot we're going to execute these two lines, otherwise if it's not hot
[61:28] we want to print a different message. So here 
[61:32] we are moving an indentation and typing els 
[61:36] colon. Now when we press enter once again our cursor 
[61:40] indented so the code that we write here will be executed if this
[61:44] condition is not true. So here we can print 
[61:48] it's a cold day, print, 
[61:52] where warm clothes. 
[61:56] Now let's run our program one more time. So we get the message 
[62:00] about a hot day followed by enjoy your day. You don't see any message
[62:04] about a cold day. Now if we go back here on the top. 
[62:08] And change this boolean value to false and run our program 
[62:12] we see different set of messages. It's a cold day
[62:16] wear warm clothes and enjoy your day. But there's a problem with 
[62:20] our program. If it's not hot it doesn't necessarily mean that it's cold, it means
[62:24] it's a lovely day. So the absence of heat doesn't mean its cold. 
[62:28] Back to our conditions, here on line 4 we have this rule that says 
[62:32] if it's a cold day, then print these messages
[62:36] otherwise if it's neither hot or cold say it's a lovely day. 
[62:40] So, to implement this rule we need to go back and put 
[62:44] py and define another variable. So let' say 
[62:48] is underline cold we set this to
[62:52] true. Now here we need to add a second condition. So after
[62:56] our first if statement, we can use an el if statement 
[63:00] to define a second condition. So here's how it works. So, 
[63:04] el if which is short for els if or
[63:08] otherwise if, now here we add another condition, so, 
[63:12] is cold So if t's cold you want to
[63:16] execute these few lines. So let's cut these
[63:20] from here, and move them under our second condition 
[63:24] and finally if none of these conditions are true, 
[63:28] you want to print a different message. It's a lovely 
[63:32] day. So, right now, 
[63:36] is hot is false, is cold is true, 
[63:40] so when we run this program, python interpreter is going to execute the first 
[63:44] if statement, in this case because our condition is false, these two
[63:48] lines will be ignored, then Python interpreter will look at 
[63:52] line 7, it will evaluate this condition, in this case is
[63:56] cold is true so we're going to see these two messages on the terminal. 
[64:00] Now, in this case, because one of these conditions was true, this els statement
[64:04] will be ignored, so we are not going to see this message, and finally 
[64:08] as before, we are always going too see this message. So let's run our
[64:12] program, there you go. it's a cold day, 
[64:16] where warm clothes and and enjoy your day. Now, 
[64:20] back to the top, if we change is cold 
[64:24] to false it's neither hot nor cold so it's going to be a lovely day.
[64:28] Let's run the program, and here you go, it's a lovely day
[64:32] enjoy your day. So these are the basics of using if 
[64:36] statements. As you can see they are very useful in programming and with these
[64:40] we can build all kinds of rules into our programs. Okay here's an
[64:44] exercise or you. Imagine the price of a house is 1 million dollars. 
[64:48] Now if the buyer has good credit, they will need to put down 10 percent 
[64:52] of the price of this property otherwise they need to put down 20 percent 
[64:56] write a program with these rules an display the down payment 
[65:00] card for a buyer with good credit. You will see my solution 
[65:04] next. 
[65:08] Alright let's define a variable for the price of this house so price 
[65:12] we set this to 1 million so 1 with 6 0s. 
[65:16] Next we need a variable to tell if this buyer has good credit 
[65:20] so has good credit, 
[65:24] and we set this to true, now we need an if statement 
[65:28] so if has good credit has true 
[65:32] colon, here we need to calculate a down payment so
[65:36] the down_payment should be equal to
[65:40] 0.1 x the price. That is 10 percent of the price of this
[65:44] property. Otherwise colon
[65:48] the down payment should be 0.2 
[65:52] times price. Now finally we remove the
[65:56] indentation and print here we can use a form 
[66:00] of valid string, first we add a label, down payment 
[66:04] colon and right after that we add a placeholder 
[66:08] or a hole for our down payment variable. So curly braces 
[66:12] down payment. Let's run this
[66:16] program, so down payment for a buyer with good credit 
[66:20] is 100,000 dollars. Now let's improve this by adding a 
[66:24] dollar sign before this number. So back to our formatted string,
[66:28] just before the curly brace I'm going to add a dollar sign let's