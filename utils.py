# 🤖 AI Intern – Task 13: Context-Aware AI Chatbot using NLP

## 📌 Objective
Build a **context-aware chatbot** that:
- Understands user queries via intent classification
- **Maintains conversation context** (memory) across turns
- Provides intelligent, relevant responses

> *Simulates real-world chatbots used in customer support, assistants, and AI products.*

---

## 🛠️ Tech Stack
| Tool | Purpose |
|---|---|
| **Python 3.8+** | Core language |
| **NLTK** | Tokenization & lemmatization |
| **scikit-learn** | TF-IDF + Logistic Regression |
| **joblib** | Model persistence |

---

## 📁 Folder Structure
```
AI_Chatbot/
├── intents.json        ← Intent dataset (patterns + responses)
├── utils.py            ← Text preprocessing (tokenize, lemmatize)
├── model.py            ← Train & save classifier; response selector
├── chatbot.py          ← Core chatbot logic + context memory
├── run_chatbot.py      ← Entry point (demo + interactive loop)
└── README.md
```

---

## ▶️ How to Run

### 1. Install dependencies
```bash
pip install nltk scikit-learn joblib
```

### 2. Start the chatbot
```bash
python run_chatbot.py
```

---

## 💡 How It Works

### NLP Pipeline
```
Raw Input → Lowercase → Remove Noise → Tokenize → Lemmatize → TF-IDF Vector → Intent
```

### Context Memory (Key Feature)
```python
context = {}   # Stores last intent per user

# Example context-aware logic:
# User says "weather"  → Bot asks "Please tell me your city."
# User says "Karachi"  → Context detects previous intent was weather
#                      → Bot replies with city-specific weather info
```

---

## 💬 Example Conversation

```
You: hi
Bot: Hello! How can I help you?

You: weather
Bot: Please tell me your city.

You: Karachi
Bot: Weather info for Karachi coming soon...

You: thanks
Bot: You're welcome!

You: bye
Bot: Goodbye! Have a nice day!
```

---

## ✅ Technical Requirements Met
- [x] NLP preprocessing (NLTK tokenization + lemmatization)
- [x] Intent classification (TF-IDF + Logistic Regression)
- [x] Context memory implemented (per-user intent tracking)
- [x] Clean, modular code (separate utils / model / chatbot)

---

## 🚀 Bonus Features Implemented
- [x] NLTK lemmatization (better than basic stemming)
- [x] Per-user context dictionary (scalable to multi-user)
- [x] Model saved as `.pkl` (no retraining on each run)
- [x] Demo conversation auto-runs on startup

---

*AI Intern – Task 13 | Context-Aware Chatbot using NLTK + TF-IDF + Sklearn*
