# FAQ and Troubleshooting

Common questions and answers for beginners using free local AI coding help, published by Asdale Dynamics, LLC.

## Do I need to create an account?

No. Ollama, Continue, and the models you download run entirely on your computer. No email, no password, no account, and no credit card are required at any point.

## Do I need an API key?

No. Because the AI model runs locally on your machine, there is no remote server to authenticate against. You will never need to enter an API key.

## Do I need to stay connected to the internet?

Only for the first download of Ollama and the AI model. After that, you can turn off Wi-Fi and everything still works. Your code never leaves your computer.

## Will my code be sent to any company?

No. Your code stays on your computer. The local model processes it on your own hardware. Nothing is uploaded.

## Which model should I use?

We recommend `qwen2.5-coder:3b` for beginners. It is small enough for most laptops and good at writing and explaining code. If your computer has limited memory, try `qwen2.5-coder:1.5b`. If you have a powerful computer, you can try larger models like `qwen2.5-coder:7b` or `codellama:7b`.

To download a different model, run:

```bash
ollama pull <model-name>
```

Replace `<model-name>` with the model you want.

## I am not a coder at all. Is this guide for me?

Yes. This guide assumes no prior programming experience. It walks you through setup, writing your first code, asking the AI for help, debugging errors, and building small practice projects.

## What if I get stuck?

That is normal. Every beginner gets stuck. Use the debugging guide, paste your error message into your local AI chat, and ask for an explanation. Take breaks when you need them. Learning to code is a marathon, not a sprint.

## Can I use this on an older computer?

Yes, but choose a smaller model. `qwen2.5-coder:1.5b` runs well on machines with 8 GB of RAM. Avoid the largest models if your computer feels slow.

## Is Continue the only editor extension I can use?

Continue is recommended because it is free, open-source, and works well with Ollama. You can also explore other local AI extensions, but they may require more configuration. This guide focuses on Continue.

## How do I update Ollama or the model?

Download the latest Ollama installer from https://ollama.com/download and run it. To update a model, run `ollama pull <model-name>` again — it will download the newest version.

## Where can I learn more?

Continue with the practice projects in this manual. When you are ready, explore more Python tutorials, try other programming languages, or build your own small tools. This manual is published by Asdale Dynamics, LLC, and is part of our beginner-friendly AI education line.
