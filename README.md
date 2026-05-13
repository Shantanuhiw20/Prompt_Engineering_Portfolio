## Overview

This repository explores GenAI prompt engineering and LangChain integration across multiple model backends.
The project demonstrates common NLP tasks using three notebooks:

- `notebooks/gemini.ipynb` — Google Gemini via `langchain_google_genai`
- `notebooks/Groq.ipynb` — Groq via `langchain_groq`
- `notebooks/llama.ipynb` — Local LLaMA variant via `langchain_ollama`

Each notebook covers the same task types:
- Classification
- Summarization
- Data extraction
- Code generation

The notebooks also share a common input file: `notebooks/inputs.py`, which centralizes sample text and problem inputs.

The `prompts/` folder contains reusable prompt templates and instruction sets for these tasks.

## Repository Structure

```
Week_1/
├── README.md
├── Requirements.txt
├── notebooks/
│   ├── .env
│   ├── gemini.ipynb
│   ├── Groq.ipynb
│   ├── inputs.py
│   └── llama.ipynb
└── prompts/
    ├── classification_prompts.py
    ├── codegeneration_prompts.py
    ├── extraction_prompts.py
    └── summarization_prompts.py
```

## Notebooks

### `notebooks/gemini.ipynb`

- Uses `langchain_google_genai.ChatGoogleGenerativeAI`
- Target model: `gemini-2.0-flash`
- Core imports:
  - `dotenv`
  - `os`
  - `sys`
  - `langchain_google_genai.ChatGoogleGenerativeAI`
  - `langchain_core.prompts.ChatPromptTemplate`
- Tasks:
  - Classification using `prompts.classification_prompts`
  - Summarization using `prompts.summarization_prompts`
  - Data extraction using `prompts.extraction_prompts`
  - Code generation using `prompts.codegeneration_prompts`

### `notebooks/Groq.ipynb`

- Uses `langchain_groq.ChatGroq`
- Target model: `llama-3.3-70b-versatile`
- Core imports:
  - `langchain_groq.ChatGroq`
  - `langchain_core.prompts.ChatPromptTemplate`
  - `dotenv`
  - `os`
  - `sys`
- Tasks:
  - Classification using `prompts.classification_prompts`
  - Summarization using `prompts.summarization_prompts`
  - Data extraction using `prompts.extraction_prompts`
  - Code generation using `prompts.codegeneration_prompts`

### `notebooks/llama.ipynb`

- Uses `langchain_ollama.ChatOllama`
- Target model: `llama3.2:1b`
- Core imports:
  - `langchain_ollama.ChatOllama`
  - `langchain_core.messages.HumanMessage`
  - `langchain_core.prompts.ChatPromptTemplate`
  - `os`
  - `sys`
- Tasks:
  - Classification using `prompts.classification_prompts`
  - Summarization using `prompts.summarization_prompts`
  - Data extraction using `prompts.extraction_prompts`
  - Code generation using `prompts.codegeneration_prompts`

## Prompt Files

### `prompts/classification_prompts.py`

Includes classification instructions for:
- `zero_shot`
- `few_shot`
- `chain_of_thought`
- `self_consistency`
- `active_prompt`
- `directional_stimulus`

### `prompts/summarization_prompts.py`

Includes summarization instructions for:
- `Zero-Shot Prompting`
- `Few-Shot Prompting`
- `Chain-of-Thought Prompting`
- `Meta Prompting`
- `Self-Consistency`
- `Prompt Chaining`
- `Tree of Thoughts`
- `Active-Prompt`
- `Directional Stimulus Prompting`
- `Reflexion`

### `prompts/codegeneration_prompts.py`

Includes code generation instructions for:
- `Zero-Shot Prompting`
- `Few-Shot Prompting`
- `Chain-of-Thought Prompting`
- `Meta Prompting`
- `Self-Consistency`
- `Prompt Chaining`
- `Tree of Thoughts`
- `Active-Prompt`
- `Directional Stimulus Prompting`
- `ReAct`
- `Reflexion`

### `prompts/extraction_prompts.py`

Includes extraction instructions for:
- `Zero-Shot Prompting`
- `Few-Shot Prompting`
- `Meta Prompting`
- `Prompt Chaining`
- `Active-Prompt`
- `Directional Stimulus Prompting`
- `ReAct`
- `Reflexion`

## Environment and Secrets

The repository contains a notebook-level `.env` file at `notebooks/.env`.
It defines API key environment variables for:

- `GOOGLE_API_KEY`
- `ANTHROPIC_API_KEY`
- `GROQ_API_KEY`

> Do not commit real secret values to source control in shared repositories.

## Installation

Install the required Python packages with:

```bash
pip install -U python-dotenv langchain langchain_core langchain_google_genai langchain_groq langchain_ollama
```

If you only need the prompt engine and environment support, also install:

```bash
pip install -U python-dotenv
```

## Usage

1. Activate your Python environment.
2. Copy or create a `.env` file with API keys in `notebooks/` and review the shared sample inputs in `notebooks/inputs.py`.
3. Open the desired notebook in `notebooks/`.
4. Execute the notebook cells top-to-bottom.

Each notebook uses `ChatPromptTemplate` and a prompt set from `prompts/` to build a chain for the selected model backend.

## Notes

- The notebooks share the same prompt-driven workflow across different model providers.
- `gemini.ipynb` is focused on Google Gemini API access.
- `Groq.ipynb` targets the Groq model interface.
- `llama.ipynb` targets a local LLaMA-style model.
- The prompt files are reusable across tasks and model backends.
