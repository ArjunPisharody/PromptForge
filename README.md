# ⚡ PromptForge AI

**PromptForge AI** is a Prompt Evaluation & Optimization Platform designed to help users generate, test, evaluate, and rank prompt variations using Large Language Models (LLMs).

The platform automatically creates improved prompt variants, evaluates model responses, scores output quality, and identifies the best-performing prompt using an AI-powered scoring engine.

PromptForge demonstrates practical applications of:

* Prompt Engineering
* Prompt Optimization
* LLM Evaluation
* AI Benchmarking
* LLM-as-a-Judge
* Generative AI Workflows

---

# 🚀 Features

### ✨ Prompt Variant Generation

Automatically generates multiple improved prompt versions from a single user prompt.

Example:

Original Prompt:

```text id="lb7jtz"
Explain machine learning
```

Generated Variants:

```text id="pgy98v"
Variant 1:
Explain machine learning to a non-technical audience.

Variant 2:
Explain machine learning for software developers.

Variant 3:
Describe machine learning paradigms and real-world applications.
```

---

### 🤖 Response Evaluation

Each generated prompt is sent to an LLM to produce a response.

PromptForge captures and compares the quality of responses generated from different prompt formulations.

---

### 📊 AI-Powered Scoring

Responses are evaluated using an LLM-as-a-Judge framework across:

* Clarity
* Completeness
* Relevance
* Structure

Example:

```text id="6o5w5w"
Prompt 1 → 88/100
Prompt 2 → 91/100
Prompt 3 → 96/100
```

---

### 🏆 Best Prompt Selection

PromptForge automatically identifies the highest-performing prompt.

```text id="ql3tlj"
Best Prompt:
Variant 3

Score:
96/100
```

---

# 🏗️ System Architecture

```text id="kp1tgd"
User Prompt
      │
      ▼
Prompt Generator
      │
      ▼
Prompt Variants
      │
      ▼
LLM Response Generation
      │
      ▼
Prompt Evaluation Engine
      │
      ▼
Scoring System
      │
      ▼
Best Prompt Recommendation
```

---

# 🛠️ Tech Stack

### AI

* Google Gemini API
* LangChain

### Frontend

* Streamlit

### Backend

* Python

### Utilities

* Python Dotenv

---

# 📂 Project Structure

```text id="7v9xur"
PromptForge/
│
├── prompts/
│   ├── generator.py
│   ├── evaluator.py
│   └── scorer.py
│
├── results/
│
├── app.py
├── config.py
├── requirements.txt
└── .env
```

---

# ⚙️ Installation

### Clone Repository

```bash id="dbt95c"
git clone https://github.com/YOUR_USERNAME/promptforge-ai.git

cd promptforge-ai
```

### Create Virtual Environment

```bash id="7wfw9q"
python -m venv venv
```

### Activate Environment

Windows:

```bash id="k8tlj7"
venv\Scripts\activate
```

Linux / Mac:

```bash id="gpkbqb"
source venv/bin/activate
```

---

### Install Dependencies

```bash id="5a6v2r"
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file:

```env id="r53b1m"
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

---

# ▶️ Running PromptForge

### Streamlit Dashboard

```bash id="xg1lgo"
streamlit run app.py
```

Open:

```text id="3vb0lm"
http://localhost:8501
```

---

# 📸 Screenshots

### Prompt Input

Add screenshot here

### Generated Variants

Add screenshot here

### Evaluation Results

Add screenshot here

### Best Prompt Recommendation

Add screenshot here

---

# 🎯 Learning Outcomes

This project demonstrates hands-on experience with:

* Prompt Engineering
* Prompt Optimization
* LLM Evaluation
* Generative AI Applications
* AI Benchmarking
* Response Quality Assessment
* LangChain Integration
* Streamlit Development
* LLM-as-a-Judge Systems

---

# 💡 Example Workflow

### User Prompt

```text id="iqgtrc"
Explain machine learning
```

### Generated Variants

```text id="rfadmu"
Variant 1:
Beginner-focused explanation

Variant 2:
Developer-focused explanation

Variant 3:
Comprehensive educational explanation
```

### Evaluation

```text id="b12hl0"
Variant 1 → 88
Variant 2 → 91
Variant 3 → 96
```

### Recommendation

```text id="qafnuk"
🏆 Best Prompt:
Variant 3
```

---

# 🔮 Future Enhancements

* Multi-Model Comparison
* OpenAI Integration
* Groq Integration
* OpenRouter Support
* Prompt Versioning
* Cost Tracking
* Latency Tracking
* Export Reports as PDF
* Prompt Performance Dashboard
* Prompt History Management

---

# 👨‍💻 Author

Arjun Pisharody

Computer Science Engineering Student

Areas of Interest:

* Generative AI
* Prompt Engineering
* Agentic AI
* LLM Applications
* Machine Learning

---

# ⭐ Key Concepts Demonstrated

✅ Prompt Engineering

✅ Prompt Optimization

✅ Prompt Evaluation

✅ LLM-as-a-Judge

✅ AI Benchmarking

✅ LangChain

✅ Gemini API

✅ Streamlit

✅ Generative AI Development

---

## 📜 License

This project is intended for educational and portfolio purposes.
