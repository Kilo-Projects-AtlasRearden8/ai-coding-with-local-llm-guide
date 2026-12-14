Status: Complete

What was built
--------------
A beginner manual for learning to code with free local AI coding help
(no accounts, no API keys, offline after initial download), published by
Asdale Dynamics, LLC.

Files created:
- idea.md — project idea with VERDICT: BUILD
- docs/01-setup.md — install Ollama, download qwen2.5-coder:3b, connect VS Code/Continue
- docs/02-prompts.md — four-part prompt template and example prompts
- docs/03-debugging.md — syntax/runtime/logic errors, debugging workflow, examples
- docs/04-practice-projects.md — 5 beginner projects with practice changes
- docs/05-faq.md — common questions and troubleshooting
- static/index.html — HTML landing page with working local links
- static/setup.html, prompts.html, debugging.html, practice-projects.html, faq.html
- static/style.css — shared stylesheet
- README.md — Usage section with copy-paste commands, credits Asdale Dynamics, LLC
- LICENSE — MIT, exact copyright line: Copyright (c) 2026 Asdale Dynamics, LLC
- tests/test_structure.py — 13 offline pytest checks
- STATUS.md — this file

How to run it
-------------
Read the markdown guides:
  cat docs/01-setup.md

Open the HTML site:
  open static/index.html   (macOS)
  xdg-open static/index.html  (Linux)

Run the tests:
  python3 -m pytest tests/ -v

Verification results
--------------------
pytest: 13 passed, 0 failed
- docs: 5 markdown files, 3376 words (>=3000), 0 stub/TODO/placeholder markers
- static: 6 HTML files, all internal links resolve locally
- README: has Usage section, credits Asdale Dynamics, LLC
- LICENSE: exact copyright line present
- idea.md: VERDICT: BUILD

Known gaps
----------
- Ollama/Continue setup requires a one-time internet download; offline use
  works only after that download completes.
- No automated test verifies the actual Ollama/Continue integration (requires
  running software and network for the initial model pull).
