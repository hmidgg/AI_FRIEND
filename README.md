# 🧠 Sentiments Analyser AI

This is a personal AI assistant built with **Streamlit** and **TinyLlama** that provides empathetic, kind, and logical sentiment analysis support.

## 🚀 Features
- **Local AI:** Runs completely locally using GGUF models.
- **Empathetic Core:** Custom system prompt to ensure supportive and kind responses.
- **Context-Aware:** Maintains chat history using Streamlit Session State.
- **Privacy-First:** Your data stays on your machine.

## 🛠️ Tech Stack
- **Python**
- **Streamlit** (UI Framework)
- **ctransformers** (Model Loading)
- **TinyLlama-1.1B** (The Brain)

## 💻 How to Run
1. **Clone this repo:**
   ```bash
   git clone hhttps://github.com/hmidgg/AI_FRIEND.git
   cd sentiments_analyser

    Install dependencies:
    Bash

    pip install -r requirements.txt

    Download the model:

        Download tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf

        Place the file directly in the project folder.

    Run the app:
    Bash

    streamlit run app.py