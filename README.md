# 🚀 Gem AI – Multimodal AI Workspace

> A modern AI workspace built with **Streamlit**, **Google Gemini**, and **Hugging Face Qwen** that supports intelligent text conversations, image understanding, and automatic AI model fallback.

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Web_App-FF4B4B?logo=streamlit)
![Google Gemini](https://img.shields.io/badge/Google-Gemini-4285F4?logo=google)
![Hugging Face](https://img.shields.io/badge/Hugging_Face-Qwen-FFD21E?logo=huggingface)
![License](https://img.shields.io/badge/License-MIT-green)

---

# 📌 Overview

Gem AI is a multimodal AI application that allows users to interact with advanced AI models using both **text prompts** and **image inputs**.

The application uses **Google Gemini 2.5 Flash** as the primary AI model and automatically switches to **Hugging Face Qwen 2.5** whenever the primary model reaches usage limits or becomes unavailable.

Built using **Python** and **Streamlit**, Gem AI provides a clean interface, image understanding capabilities, session-based chat memory, and a seamless fallback mechanism.

---

# ✨ Features

- 💬 AI Chat Interface
- 🖼️ Image Upload & Analysis
- 🤖 Google Gemini 2.5 Flash Integration
- 🔄 Automatic Hugging Face Fallback
- 💾 Session Chat Memory
- ⚙️ Advanced Engineering Prompt Mode
- 🧹 Clear Chat History
- 🎨 Modern Streamlit User Interface
- 🔐 Secure API Key Management using `.env`

---

# 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend |
| Streamlit | Web Application |
| Google Gemini API | Primary AI Model |
| Hugging Face Qwen | Backup AI Model |
| Pillow | Image Processing |
| Python Dotenv | Environment Variables |

---

# 🏗️ Architecture

```text
                User
                  │
                  ▼
        Streamlit Web Interface
                  │
        ┌─────────┴─────────┐
        │                   │
        ▼                   ▼
 Text Prompt         Image Upload
        │                   │
        └─────────┬─────────┘
                  ▼
          Prompt Processing
                  │
                  ▼
     Google Gemini 2.5 Flash
                  │
      ┌───────────┴───────────┐
      │                       │
 Success                  API Limit/Error
      │                       │
      ▼                       ▼
Display Response      Hugging Face Qwen
                              │
                              ▼
                     Display Response
```

---

# 📂 Project Structure

```text
Gem-AI/
│
├── assets/
│   └── screenshots/
│
├── utils/
│   ├── __init__.py
│   ├── ai_clients.py
│   ├── chat.py
│   └── styles.py
│
├── app.py
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

---

# 📸 Screenshots

## 🏠 Home Page

![Home](assets/screenshots/home.png)

---

## 💬 AI Chat

![Chat](assets/screenshots/chat.png)

---

## 🖼️ Image Analysis

![Image Analysis](assets/screenshots/image-analysis.png)

---

## 👨‍💻 Advanced Engineering Mode

![Engineering Mode](assets/screenshots/engineering-mode.png)

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/karthikeya-69/gem-ai.git
```

```bash
cd gem-ai
```

## Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file.

```env
GEMINI_API_KEY=your_gemini_api_key
HF_TOKEN=your_huggingface_token
```

---

# ▶️ Run Application

```bash
streamlit run app.py
```

---

# 🧪 Sample Prompts

### Text Prompt

```text
Explain Artificial Intelligence in simple terms.
```

```text
Write a Python program to reverse a string.
```

```text
Explain the difference between SQL and NoSQL.
```

### Image Prompt

```text
Describe this image.
```

```text
Extract text from this image.
```

```text
Explain this architecture diagram.
```

---

# 🚀 Future Enhancements

- 🎙️ Voice Input
- 🌙 Dark Mode
- 📄 Export Chat History
- 🔍 OCR Integration
- 🤖 Multi-Model Selection
- 💾 Persistent Conversation Memory

---

# 👨‍💻 Author

**Karthikeya**

Internship Project
