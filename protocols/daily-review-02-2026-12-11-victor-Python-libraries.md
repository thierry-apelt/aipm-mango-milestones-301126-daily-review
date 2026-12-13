# Day 10, 11.12.2026

This is the daily review protocol on Python: Tic-Tac_Toe Game exercise.

---

Recap of Thursday's (10.12.2026) lesson with Mehdi
by Victor Djan · 10 December 2026

```python practice
print("Recap of Thursday’s (10.12.2026) Lesson with Mehdi")
print("Python Exercise - Tic_Tac_Toe")
print("by Victor Djan · 10 December 2026")
```

---

## __Basic Overview__

* more practice with python
* building tic_tac_toe game
* worked partially in groups and individually

---

## __Schedule__

|Time|Content|
|---|---|
|09:00 - 10:00|Daily review|
|10:00 - 11:30|Theoretical inputs for: Tic_Tac_Toe|
|11:30 - 13:00|Practice with python|
|13:00 - 14:00|Lunch break|
|14:00 - 17:45|Practical exercises: tic_tac_toe|
|17:45 - 18:30|Sync Q&A and ending|

---

## __First Content Notes__

# Practice Python concepts
![Python Concepts Used](Images_Review-02/image-1.png)

# Apply them in Tic-Tac-Toe game creation

1. Apply how to clone the assignment repository in Github for use in Visual Code: create a template, clone it using SSH, and work on individual/group repositories. [Neuefische Github](https://github.com/neuefische)

2. *Requirements design*: Checklist

# My steps to build it:

* Create and Show a board
* Display the current state of the board
* Decide on the players and which player starts
* Validate the Inputs of the Players
* Checking if a Square is Taken or free to accept the input
* Check for a Winner or a Draw: 
  * What are the winning Combinations?
  * How do I detect this?
* Create the main game loop
  * Play a complete game
check for errors
  * Fix the errors



3. *Pseudo-coding*: Steps in plain Words

![Pseuodocode](Images_Review-02/image-2.png)

4. *Skeleton code*: Empty functions – 1 per task

![Functions](Images_Review-02/image-3.png)

*Explanation:*
* The game is divided into small functions. Each function has one specific job.


5. *Python code*: build and test
Using the given Game Template & testing and debugging to fix problems

6. Using *Claude as a Tutor* by running the rules in the same repository for the assignment.

![Claude as Tutor](Images_Review-02/image.png)


# What does the program do?
*Goal*  

Build a Tic-Tac-Toe game where:
* Two players take turns
* Player X and Player O place symbols on the board
* The game checks for a winner
* The game detects a draw
* Players can play again without restarting Python

### Examples of codes for the Tic_Tac_Toe Game:

# Display the current board
\`def display_board(board):
    print()
    print(f" {board[0]} | {board[1]} | {board[2]}")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]}")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]}")
    print() 
\` 

1. ![Main_Game_Loop and Play_Again](Images_Review-02/image-4.png)

2. ![Create Board ](Images_Review-02/image-5.png)
It creates and store board in memory. Python stores positions from 0 to 8. (Index) ![created list for baoard](Images_Review-02/image-6.png)

3. ![Displays_board](Images_Review-02/image-7.png)
It displays the current state of the game board.        A board is a list containing 9 positions.   ![Current_state_of_board](Images_Review-02/image-8.png)


The actual codes for the functioning game is displayed in VS Code for all to see.

Thanks 















---

## __Markdown Formatting__

* you make a heading with #, one for a level 1 heading, which is the largest - you can go down to level 6
* starting a new line: use a double space
* use single asterisks or underscores to make words italic (\*words* makes *words*)
* use double asterisks or underscores to make words bold (\*\*this** makes __this__)
* use three asterisks or underscores to do both at the same time (\_\_\_ x ___ makes ___x___)
* you make a divider with three hyphens (---)
* you can make unordered lists with an asterisk (*) and ordered list with any number, a period and a space (1. )  
(__super useful__: it doesn't matter which number you choose, it will be displayed as 1, 2, etc.)
* you can set the color of the text using `span` brackets (for example: <span style="color:red">example</span>)  
(__note__: font colors may not be displayed on all Markdown renderers, including GitHub)

---

## __Links, Quotes, Pictures and GIFs__

* you can use links in your notes by using this formatting:  
[link title](link URL) becomes [Neuefische website](https://www.neuefische.de/)
* you can also use pictures in your notes by using this formatting:
![image text](image URL) becomes ![neuefische logo](images/logo.png)
* block quotes: you can highlight a quote from someone by using an angle bracket (>), for example:
  > I think there is a world market for maybe five computers. - Thomas J. Watson Sr.
* use GIFs with the same formatting as links and pictures. The URL you use must end with .gif and if it expires, your GIF will not be seen anymore  
  Example:  
  ![Fish Gif](https://media.giphy.com/media/KAI3j7HLC93Lq/giphy.gif)

---

## __Taking Good Notes__

* stick to one style, e.g. links are in italic, keywords are in bold, dividers inbetween topics, etc.  
* don't vary your text style too much, keep it simple
* use bold and italic words rarely so they stand out more

---

## __Code Inside Notes__

You can insert blocks of code into your notes with markdown by wrapping the code in backticks (\`), so \`from x import y\` becomes `from x import y`

---

## __Helpful References__

* [Markdown Cheatsheet on Github](https://github.com/adam-p/markdown-here/wiki/Markdown-Cheatsheet)
* [Guide to Markdown for Documentation Writers](https://document360.com/blog/introductory-guide-to-markdown-for-documentation-writers/#p8)
* [Markdown Crash Course by Traversy Media](https://www.youtube.com/watch?v=HUBNt18RFbo)
* [Basic Markdown Introduction and Syntax by Mike Dane](https://www.youtube.com/watch?v=2JE66WFpaII)
