# Debugging: Find and Fix Errors with Local AI

Every programmer encounters errors. Debugging is the skill of finding what went wrong and fixing it. This guide shows you how to debug your code using local AI coding help, with no accounts and no API keys.

## Types of errors you will see

### Syntax errors

A syntax error means Python (or another language) cannot read your code because of a typo or missing character. Examples:

- Missing colon at the end of an `if` statement.
- Missing closing parenthesis or quote.
- Misspelled keyword like `prnt` instead of `print`.

Python will show a `SyntaxError` and point to the line where it got confused.

### Runtime errors

A runtime error happens while your program is running. Examples:

- `NameError`: you used a variable before defining it.
- `TypeError`: you tried to do math with text.
- `IndexError`: you tried to access a list item that does not exist.

### Logic errors

A logic error means your program runs without crashing, but produces the wrong result. These are the hardest to find because there is no error message.

## The debugging workflow

Follow these steps when your code does not work:

1. **Read the error message.** The first line usually tells you what kind of error it is.
2. **Find the line number.** The error message often points to a specific line.
3. **Look at that line and the lines around it.** Check for typos, missing punctuation, or wrong variable names.
4. **Ask your local AI for help.** Paste the error message and your code.
5. **Apply the fix and test again.** Run your program to see if the error is gone.

## Using local AI to debug

### Asking about an error message

> This Python code produces the error: [paste the full error message]. Here is my code: [paste your code]. Fix the error and explain what caused it.

Include the complete error message, not just the last line. The full traceback shows where the problem started.

### Asking why output is wrong

If your program runs but gives the wrong answer:

> This Python program is supposed to [describe expected behavior], but it actually [describe what happens]. Here is my code: [paste your code]. Help me find the logic error.

### Adding print statements

Before asking AI, try adding `print()` statements to see what your variables contain:

```python
name = input("What is your name? ")
print("DEBUG: name =", name)  # temporary debug line
print("Hello, " + name)
```

Remove the debug lines once the program works.

## Example debugging session

**Broken code:**
```python
age = input("How old are you? ")
next_year = age + 1
print("Next year you will be", next_year)
```

**Error:** `TypeError: can only concatenate str (not "int") to str`

**You ask local AI:**
> This Python code produces the error: TypeError: can only concatenate str (not "int") to str. Here is my code: [paste code]. Fix the error and explain what caused it.

**Local AI explains:**
`input()` always returns text (a string). You cannot add 1 to text. Convert the text to a number first with `int()`.

**Fixed code:**
```python
age = input("How old are you? ")
next_year = int(age) + 1
print("Next year you will be", next_year)
```

## Common beginner mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| `print("Hello)` | Missing closing quote | Add the closing quote |
| `if x = 5:` | Using `=` instead of `==` | Use `==` for comparison |
| `print(age)` before `age = ...` | `NameError` | Define the variable first |
| `my_list[5]` on a 3-item list | `IndexError` | Check the list length first |

## When to take a break

If you have been staring at an error for more than 20 minutes, step away. Come back later, or explain the problem out loud to yourself. Often the mistake becomes obvious when you slow down.

## What comes next

Now that you can debug, read the practice projects guide to build small programs and apply what you have learned.
