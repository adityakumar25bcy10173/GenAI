# Mood-Based AI Chatbot

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0F172A,35:1D4ED8,70:7C3AED,100:DB2777&height=190&section=header&text=Mood-Based+AI+Chatbot&fontSize=34&fontColor=FFFFFF&fontAlignY=38&animation=fadeIn" alt="Mood-Based AI Chatbot banner" width="100%">
</p>

<p align="center">
  <a href="https://github.com/adityakumar25bcy10173/GenAI"><img src="https://img.shields.io/github/stars/adityakumar25bcy10173/GenAI?style=for-the-badge&logo=github&label=STARS&color=F59E0B" alt="GitHub stars"></a>
  <a href="https://github.com/adityakumar25bcy10173/GenAI/fork"><img src="https://img.shields.io/github/forks/adityakumar25bcy10173/GenAI?style=for-the-badge&logo=github&color=0EA5E9" alt="GitHub forks"></a>
  <a href="https://github.com/adityakumar25bcy10173/GenAI/issues"><img src="https://img.shields.io/github/issues/adityakumar25bcy10173/GenAI?style=for-the-badge&color=8B5CF6" alt="Open issues"></a>
</p>


A Python chatbot prototype with three selectable response styles—Angry, Funny, and Sad—and two ways to interact: a Streamlit chat interface and a terminal CLI. The application uses LangChain message abstractions and supports Mistral or OpenAI chat models through environment-based API configuration.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/LangChain-orchestration-1C3C3C?logo=chainlink&logoColor=white" alt="LangChain">
  <img src="https://img.shields.io/badge/Streamlit-web%20UI-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/Providers-OpenAI%20%7C%20Mistral-6B5B95" alt="Model providers">
</p>

## Features

- **Three conversation styles:** choose Angry, Funny, or Sad.
- **Provider selection:** initializes Mistral when `MISTRAL_API_KEY` is configured, otherwise uses OpenAI when `OPENAI_API_KEY` is available.
- **Web interface:** Streamlit chat UI with session history and a reset button.
- **Terminal interface:** lightweight interactive command-line chat loop.
- **Conversation context:** prior messages are passed to the chat model during a session.
- **Configuration through environment variables:** API keys are not meant to be stored in source code.

## How it works

```mermaid
flowchart TD
    A[Start] --> B{Choose interface}
    B -->|Browser| C[Ulchatbot.py / Streamlit]
    B -->|Terminal| D[chatbot.py / CLI]
    C --> E[Load environment variables]
    D --> E
    E --> F{Available API key?}
    F -->|Mistral| G[ChatMistralAI]
    F -->|OpenAI| H[ChatOpenAI]
    F -->|Neither| I[Show configuration error]
    G --> J[Select personality prompt]
    H --> J
    J --> K[Send conversation messages]
    K --> L[Display model response]
    L --> K
```

## Project structure

```text
.
├── Ulchatbot.py     # Streamlit web chat application
├── chatbot.py       # Terminal chat application
├── requirements.txt # Python dependencies
├── huggingface.py   # Hugging Face experiment / integration
├── locolmodal.py    # Local model experiment
├── test.py          # Dependency / API experiment
└── README.md
```

## Getting started

### Prerequisites

- Python 3.9 or newer
- An API key for at least one supported provider
- Internet access for hosted model APIs

### Install

```bash
git clone https://github.com/adityakumar25bcy10173/GenAI.git
cd GenAI
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Configure API credentials

Create a local `.env` file in the project root:

```env
MISTRAL_API_KEY=your_mistral_api_key
OPENAI_API_KEY=your_openai_api_key
```

Only configure the provider you intend to use. Never commit `.env`, paste credentials into issues, or expose API keys in screenshots.

### Run the web application

```bash
streamlit run Ulchatbot.py
```

### Run the terminal application

```bash
python chatbot.py
```

## Implementation notes

- The Streamlit interface stores the active conversation in `st.session_state`.
- Changing the selected personality resets the current conversation to a new system prompt.
- The CLI accepts `0` to exit.
- The provider initialization logic is implemented separately in the web and CLI entry points; keep their configuration behavior aligned when making changes.

## Current scope

This repository is a prototype demonstrating prompt-driven response styles and hosted chat-model integration. It is not a fine-tuned emotion model and does not infer a user's actual emotional or mental-health state.

## Troubleshooting

| Symptom | Check |
|---|---|
| No API key found | Confirm the relevant key is present in the root `.env` file |
| Provider import error | Reinstall dependencies with `pip install -r requirements.txt` |
| API authentication error | Verify the key with the provider and check account access |
| Streamlit command not found | Activate the virtual environment and reinstall requirements |

## License

No license file was identified during this README refresh. Unless a license is added, standard copyright restrictions apply.