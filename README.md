# 🧠 Empathy AI Friend

This is a personal AI assistant built with **Streamlit** and **TinyLlama** that provides empathetic, kind, and logical support.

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
1. Clone this repo: `git clone https://github.com/hmidgg/AI_FRIEND.git`
2. Install dependencies: `pip install -r requirements.txt`
3. Download the model `tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf` and place it in the project folder.
4. Run the app: `streamlit run app.py`