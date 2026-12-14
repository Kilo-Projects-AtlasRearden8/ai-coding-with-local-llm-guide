# AI Coding with Local LLMs — Beginner Manual

Free, local AI coding help for beginners. Setup, prompts, debugging, and practice projects — no accounts, no API keys, no subscriptions. Everything runs on your own computer, so your code stays private and works offline after the initial download.

Published by **Asdale Dynamics, LLC**.

## Who this is for

Anyone who wants to learn to code without paying for an AI coding assistant or creating accounts they forget. Written plain English, step by step, never condescending.

## Contents

- `docs/` — five beginner guides: setup, prompts, debugging, practice projects, FAQ
- `static/` — static HTML site version of the manual
- `tests/` — offline tests that verify the project structure

## Usage

### Read the guides online (local HTML)

Open the static site in your browser:

```bash
# From the project folder
open static/index.html
```

On Linux:

```bash
xdg-open static/index.html
```

Or just double-click `static/index.html` in your file browser.

### Read the markdown guides

Open any file in `docs/` with a text editor or Markdown viewer:

```bash
# Example: read the setup guide
cat docs/01-setup.md
```

### Run the tests

```bash
# From the project folder
python3 -m pytest tests/ -v
```

Or, if pytest is not available:

```bash
python3 tests/test_structure.py
```

### Set up local AI coding help

Follow the setup guide:

```bash
# Install Ollama (macOS/Linux)
curl -fsSL https://ollama.com/install.sh | sh

# Start Ollama
ollama serve

# Download a coding model (in another terminal)
ollama pull qwen2.5-coder:3b
```

Then install the Continue extension in VS Code and connect it to Ollama at `http://localhost:11434`. See `docs/01-setup.md` for full step-by-step instructions.

## No keys, no accounts

This manual teaches tools that run entirely on your computer. You will not be asked to create an account, enter an API key, or pay a subscription. After the initial download, you can work offline.

## Credits

Published by **Asdale Dynamics, LLC** — beginner-friendly AI education, books, and guides.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.
