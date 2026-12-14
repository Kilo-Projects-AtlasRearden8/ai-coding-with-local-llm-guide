# Setup: Free Local AI Coding Help (No Keys, No Accounts)

This guide walks you through setting up free, local AI coding help on your own computer. You will not create any accounts, you will not enter any API keys, and everything runs offline once it is installed.

## Who this is for

This guide is for beginners. If you have never written code before, or if you have tried tutorials but got stuck when an error message appeared, this is written for you. It is written by Asdale Dynamics, LLC, plain English, step by step, never condescending.

## What you will need

- A computer running Windows, macOS, or Linux.
- About 4–8 GB of free disk space for the AI model.
- An internet connection only for the initial download. After that, you can work offline.

## Step 1: Install Ollama

Ollama is a free program that runs AI models locally on your computer. It does not require an account, and it does not send your code to any company's servers.

### On macOS or Linux

Open your terminal and run:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

Then start the Ollama service:

```bash
ollama serve
```

Leave this running in a terminal window, or let it run in the background.

### On Windows

1. Go to https://ollama.com/download and download the Windows installer.
2. Run the installer and follow the prompts.
3. Ollama will start automatically and appear in your system tray.

### Verify Ollama is running

Open a new terminal and run:

```bash
ollama list
```

You should see an empty list or a list of models you already have. No error means Ollama is working.

## Step 2: Download a coding model

Ollama needs a model to generate code suggestions. For beginners, we recommend the `qwen2.5-coder:3b` model. It is small enough to run on most laptops and good at writing and explaining code.

Download it with:

```bash
ollama pull qwen2.5-coder:3b
```

This downloads the model to your computer. It may take several minutes depending on your internet speed. Once downloaded, you never need the internet again to use it.

Verify it downloaded:

```bash
ollama list
```

You should see `qwen2.5-coder:3b` in the list.

## Step 3: Install a code editor

We recommend Visual Studio Code (VS Code), a free code editor from Microsoft. It works well with local AI coding tools.

1. Download VS Code from https://code.visualstudio.com/.
2. Install it and open it.

## Step 4: Connect VS Code to Ollama

Install the Continue extension in VS Code:

1. Open VS Code.
2. Click the Extensions icon on the left sidebar (or press Ctrl+Shift+X / Cmd+Shift+X).
3. Search for "Continue".
4. Click Install on the Continue extension.

Continue is a free, open-source AI coding assistant that works with local models like Ollama. It does not require an account.

### Configure Continue to use Ollama

1. In VS Code, open the Continue sidebar (click the Continue icon).
2. Click the settings gear icon in the Continue panel.
3. Open the `config.json` file.
4. Replace the contents with this configuration:

```json
{
  "models": [
    {
      "title": "Ollama Qwen2.5 Coder 3B",
      "provider": "ollama",
      "model": "qwen2.5-coder:3b",
      "apiBase": "http://localhost:11434"
    }
  ]
}
```

5. Save the file.

Continue will now connect to Ollama on your computer. You can test it by opening a code file and asking Continue to explain a line of code.

## Step 5: Test your setup offline

Create a new folder for your practice projects:

```bash
mkdir ~/ai-coding-practice
cd ~/ai-coding-practice
code .
```

In VS Code, create a file named `hello.py` with this content:

```python
print("Hello from local AI coding help!")
```

Select the text, right-click, and choose "Continue: Edit" or open the Continue panel and ask:

> Explain what this Python code does.

Continue should respond using the model running locally on your computer. Turn off your Wi-Fi and try again — it should still work, proving everything is running locally with no keys and no accounts.

## Troubleshooting

**Ollama command not found:** Restart your terminal after installing Ollama, or reinstall from https://ollama.com/download.

**Continue cannot connect to Ollama:** Make sure `ollama serve` is running. Check that the `apiBase` in your Continue config is `http://localhost:11434`.

**Model not found:** Run `ollama pull qwen2.5-coder:3b` again to make sure the download finished.

**Slow responses:** A 3B model runs well on most laptops. If responses are slow, close other programs to free up memory, or try a smaller model like `qwen2.5-coder:1.5b`.

## What comes next

Now that your local AI coding help is set up, read the prompts guide to learn how to ask for code help effectively.
