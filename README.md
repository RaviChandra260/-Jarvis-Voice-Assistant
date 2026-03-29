# 🤖 Jarvis Voice Assistant

A local AI-powered voice assistant for Windows, built with Python. Jarvis listens to your voice, thinks using a local LLM (Phi-3 via Ollama), and executes real actions on your PC — all offline.

---

## ✨ Features

- 🎤 **Voice Recognition** — Listens and understands natural speech
- 🧠 **Local AI Brain** — Powered by Phi-3 model via Ollama (runs 100% offline)
- 🔊 **Text-to-Speech** — Responds using Windows SAPI5 voice engine
- 💬 **WhatsApp Messaging** — Send WhatsApp messages by voice
- 🖥️ **App Control** — Open and close apps using voice commands
- 🎵 **Play Music** — Play any song on YouTube by voice
- 📋 **Smart Copy/Paste** — Copy and paste using voice
- 🌐 **Animated UI** — Beautiful rotating 3D sphere that reacts to assistant state

---

## 🗂️ Project Structure

```
Jarvis-Voice-Assistant/
│
├── main.py        # Entry point — starts Ollama, verifies model, launches UI & assistant
├── brain.py       # AI layer — sends voice commands to Phi-3 and parses tool calls
├── action.py      # Action layer — executes open/close apps, WhatsApp, music, etc.
├── ui.py          # Tkinter animated 3D sphere UI
└── requirements.txt
```

---

## 🛠️ Requirements

- Windows 10/11
- Python 3.10+
- [Ollama](https://ollama.com) installed with Phi-3 model

---

## 📦 Installation

**1. Clone the repository**
```bash
git clone https://github.com/RaviChandra260/-Jarvis-Voice-Assistant.git
cd Jarvis-Voice-Assistant
```

**2. Install Python dependencies**
```bash
pip install -r requirements.txt
```

**3. Install Ollama & pull Phi-3**
```bash
# Download Ollama from https://ollama.com then run:
ollama pull phi3
```

**4. Run Jarvis**
```bash
python main.py
```

---

## 📋 Requirements.txt

```
pyttsx3
speechrecognition
pyautogui
pywhatkit
ollama
requests
pywin32
```

---

## 🎙️ Voice Commands

| Command | Action |
|---|---|
| "Open Chrome" | Opens Chrome browser |
| "Close this" | Closes current window |
| "Close everything" | Closes all open apps |
| "Send WhatsApp to Sai, I'm on my way" | Sends WhatsApp message |
| "Play Skyfall" | Plays song on YouTube |
| "Copy this" | Smart copy |
| "Paste" | Smart paste |
| "Goodbye / Exit" | Shuts down Jarvis |

---

## 🧠 How It Works

```
Your Voice
    ↓
SpeechRecognition (Google API)
    ↓
Phi-3 LLM via Ollama (brain.py)
    ↓
JSON Tool Call → { "function": "open_app", "args": ["chrome"] }
    ↓
Action Executor (action.py)
    ↓
Real PC Action 🎯
```

---

## 🖥️ UI States

| State | Color | Meaning |
|---|---|---|
| ⚫ Grey | IDLE | Waiting for command |
| 🔵 Cyan | LISTENING | Hearing your voice |
| 🟡 Amber | PROCESSING | AI is thinking |
| 🟢 Green | SPEAKING | Jarvis is responding |

---

## 👨‍💻 Author

**RaviChandra260**  
GitHub: [@RaviChandra260](https://github.com/RaviChandra260)

---

## 📄 License

MIT License — free to use, modify and distribute.
