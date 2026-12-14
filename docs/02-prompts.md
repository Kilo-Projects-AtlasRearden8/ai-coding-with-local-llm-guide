# Prompts: How to Ask Local AI for Coding Help

Good prompts are the difference between getting code that works and getting code that confuses you more. This guide teaches you how to write prompts that work well with local AI coding models, especially when you are a beginner.

## Why prompts matter

Local models like Qwen2.5 Coder are capable, but they are smaller than the cloud models behind paid assistants. A clear, specific prompt gives the model enough context to write correct code. A vague prompt often gets a vague or wrong answer.

There are no accounts and no API keys to worry about, so you can experiment freely. Try different ways of asking until you get the answer you need.

## The four-part prompt template

Use this structure for coding questions:

1. **Goal** — What do you want the code to do?
2. **Language** — Which programming language?
3. **Context** — What have you tried so far? Show your current code.
4. **Constraint** — Any limits (beginner-friendly, no external libraries, etc.)

### Example: asking for a script

Bad prompt:
> Write me a Python script.

Better prompt:
> Write a Python script that reads a list of medication times from a file and prints a reminder when the current time matches one. Keep it beginner-friendly, use only built-in Python libraries, and explain each part with comments.

The better prompt tells the model the goal (medication reminders), the language (Python), the context (read from a file, match current time), and the constraint (beginner-friendly, built-in libraries, comments).

## Prompt patterns for beginners

### 1. "Explain this code"

Use this when you have code and do not understand what it does.

> Explain this Python code line by line. Tell me what each part does, and point out anything that might cause an error.

Paste your code after the question.

### 2. "Fix this error"

Use this when your program crashes or shows an error message.

> This Python code produces the error: [paste the full error message]. Here is my code: [paste your code]. Fix the error and explain what caused it.

Always include the full error message. Local AI models fix errors faster when they can see exactly what went wrong.

### 3. "Add comments to my code"

Use this when you want to understand code you wrote earlier.

> Add clear comments to this Python code explaining what each function and variable does. Use simple language a beginner can understand.

### 4. "Write practice code"

Use this when you want to learn by example.

> Write a small Python program that [describe what it should do]. Include comments, and then suggest one small change I can make to practice.

## Working with Continue in VS Code

Continue lets you chat with your local AI model inside your editor.

- Highlight code, then open Continue and ask a question about it.
- Use slash commands like `/edit` to ask Continue to rewrite selected code.
- Use `/comment` to ask Continue to add comments to selected code.
- Keep your prompts short and specific rather than one giant paragraph.

## Example session

Here is a realistic beginner session:

**You:**
> I want a Python program that asks for my name and prints a greeting. Use only built-in functions.

**Local AI:**
```python
name = input("What is your name? ")
print("Hello, " + name + "!")
```

**You:**
> Can you make it also print the length of my name?

**Local AI:**
```python
name = input("What is your name? ")
print("Hello, " + name + "!")
print("Your name has", len(name), "letters.")
```

**You:**
> Explain what `len()` does.

**Local AI:**
`len()` counts how many characters are in a string, including spaces.

## Tips for better results

- Be specific. "Make a calculator" is less useful than "Make a Python calculator that adds, subtracts, multiplies, and divides two numbers."
- Show your code. Paste the code you already have, even if it is broken.
- Paste error messages. The model cannot fix what it cannot see.
- Ask for explanations, not just code. You learn more when the model teaches you why.
- Iterate. If the first answer is not quite right, ask a follow-up.

## What comes next

Now that you know how to prompt, read the debugging guide to learn how to find and fix errors in your code.
