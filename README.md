# AI CSV Data Analyst

A small project I built to practice working with LLMs and Pandas together. The idea is simple — upload a CSV file and just ask questions about it in plain English instead of writing queries or formulas.

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-red)
![Groq](https://img.shields.io/badge/Groq-Llama3-green)

---

## What it does

You upload any CSV file, and the app shows you the data along with some basic stats. Then you can type a question like:

- "Who has the highest salary?"
- "How many people are in the Tech department?"
- "Give me a quick summary of this data"

And it answers in plain English using Llama 3.

---

## Why I built this

I wanted to get hands-on with API integration and understand how to pass data context to an LLM. Most tutorials just show a basic chatbot — I wanted to build something that actually does something useful with real data.

---

## Tech used

- Python
- Pandas — for reading and analyzing the CSV
- Streamlit — for the UI (no HTML/CSS needed)
- Groq API with Llama 3 — for answering questions
- python-dotenv — to keep the API key safe

---

## How to run it locally

```bash
git clone https://github.com/Snuthan/csv-ai-analyst.git
cd csv-ai-analyst

python -m venv venv
venv\Scripts\activate  # Windows

pip install streamlit pandas groq python-dotenv
```

Create a `.env` file and add your Groq API key (free at console.groq.com):
```
GROQ_API_KEY=your_key_here
```

Then run:
```bash
streamlit run app.py
```

---

## How it works under the hood

When you ask a question, the app takes the column names and first 5 rows of your CSV and sends them along with your question to Llama 3. The model uses that context to give you a relevant answer. It's basically prompt engineering — giving the AI enough information to understand your data.

---

## What I want to add next

- Charts and visualizations based on the data
- Support for Excel files
- Memory so you can ask follow-up questions
- Option to download the AI's answers

---

## Stuff I learned building this

Honestly ran into a bunch of errors along the way — deprecated models, quota limits, wrong API versions. Debugging those taught me more than any tutorial would have. The app works now and I'm pretty happy with how it turned out for a one-day project.

---

Made by [Snuthan](https://github.com/Snuthan)
