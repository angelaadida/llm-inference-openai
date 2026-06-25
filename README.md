# 🤖 LLM Inference with OpenAI API

A Python project demonstrating how to call **Large Language Models (LLMs)** via the **OpenAI API** to generate text responses to natural language prompts.

---

## 📌 Project Overview

| Item | Detail |
|---|---|
| **Task** | Text Generation / LLM Inference |
| **Model** | GPT (OpenAI) |
| **API** | OpenAI Responses API |
| **Language** | Python |
| **Input** | Natural language prompt |
| **Output** | AI-generated text response |

---

## 🌍 Real-World Applications

LLM inference is the foundation of almost every AI-powered product in use today. This project demonstrates the core API call that powers these applications.

| Domain | Human Need | How LLM Inference Helps |
|---|---|---|
| 🤖 **Customer Support** | Answer customer questions instantly, 24/7 without hiring more staff | LLM generates accurate, context-aware responses to common inquiries automatically |
| ✍️ **Content Creation** | Write product descriptions, blog posts, and marketing copy at scale | LLM produces high-quality text in seconds, reducing content production time from hours to minutes |
| 🎓 **Education** | Give students personalized explanations tailored to their level | LLM adapts explanations to any topic, language, or difficulty level on demand |
| 💼 **Productivity** | Summarize long documents, emails, and reports quickly | LLM condenses lengthy content into clear, actionable summaries |
| 🌐 **Translation** | Communicate across language barriers in real time | LLM translates and localizes content between languages with high accuracy |
| 🏥 **Healthcare** | Help medical staff draft reports, summaries, and patient communications | LLM speeds up administrative writing tasks, freeing doctors for patient care |
| ⚖️ **Legal** | Draft standard clauses, summarize contracts, and answer legal FAQs | LLM handles routine legal writing, reducing time spent on repetitive documentation |

> **The core insight:** Every time someone uses ChatGPT, a customer support chatbot, or an AI writing assistant — they are using exactly this API call at its core. This project demonstrates the fundamental building block of modern AI applications.

---

## 🗂️ Project Structure

```
llm-inference-openai/
├── inference.py           # GPT inference using Responses API
├── openai_text.py         # GPT inference — factual Q&A example
├── notebook.ipynb         # End-to-end walkthrough (Colab-ready)
├── project_summary.md     # Technical summary
├── requirements.txt       # Required packages
├── .env.example           # API key template
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

```bash
pip install -r requirements.txt
```

---

## 🔑 Setup

Create a `.env` file:

```
OPENAI_API_KEY=your_openai_api_key_here
```

---

## 🚀 Usage

```bash
python inference.py
python openai_text.py
```

---

## 📄 Scripts

### `inference.py`
Calls GPT using the **OpenAI Responses API** with a Vietnamese language prompt:

```python
response = client.responses.create(
    model="gpt-5-nano",
    input="Hãy giải thích AI là gì bằng tiếng Việt trong 3 câu"
)
print(response.output_text)
```

### `openai_text.py`
Demonstrates GPT answering a factual question in Vietnamese:

```python
response = client.responses.create(
    model="gpt-5-nano",
    input="Việt Nam hiện nay có bao nhiêu tỉnh thành?"
)
print(response.output_text)
```

---

## 🧠 How It Works

```
User Prompt (text)
    ↓
OpenAI API (HTTPS request)
    ↓
GPT Model (cloud inference)
    ↓
Generated Response (text)
    ↓
print(response.output_text)
```

---

## 🛠️ Requirements

```
openai
python-dotenv
```

---

## 📚 References

- [OpenAI API Documentation](https://platform.openai.com/docs)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
