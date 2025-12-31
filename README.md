# Chatbot (LangChain + Ollama + Mistral)

A small, local chatbot example built with LangChain and running a Mistral model via Ollama.  
This repository demonstrates a simple setup to run a local LLM-powered chatbot using Ollama as the local model host and Mistral as the model, with LangChain providing the orchestration.

> Quick summary: run a local Ollama instance with a Mistral model available, install Python dependencies, and start the chatbot script (CLI or web endpoint depending on the project files).


## Screenshots / App Images

![](photo1.jpeg)

![](photo2.jpeg)

![](photo3.jpeg)

![](photo4.jpeg)

## Features
- Uses LangChain to manage prompts and conversation flow
- Runs locally with Ollama (no cloud API keys required)
- Uses a Mistral LLM (local model served by Ollama)
- Minimal and easy-to-run example intended for local experimentation

## Prerequisites
- Python 3.10+ (3.11 recommended)
- pip
- Ollama: installed and running on your machine (see Ollama docs)
- Mistral model available in your local Ollama instance (or another model you prefer)

## Install Ollama & Mistral (high level)
1. Install Ollama: follow instructions at https://ollama.com
2. Make sure Ollama is running on your machine (Ollama usually listens on localhost).
3. Make the Mistral model available to Ollama (follow Ollama model install/pull instructions). For example, consult Ollama docs for commands to install/pull models.

Notes:
- Ollama often listens on port 11434 by default (http://localhost:11434). Confirm with your local Ollama installation.
- Exact Ollama commands change over time — use the official Ollama documentation for the correct pull/start commands.


## Contributing
Contributions, bug reports and enhancements are welcome. Open an issue or a pull request describing your change.


## Acknowledgements
- LangChain — orchestration and chains
- Ollama — local model hosting
- Mistral — model used for generation
