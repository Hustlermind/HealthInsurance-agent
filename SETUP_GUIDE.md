# 🚀 RK Health Agent - Complete Setup Guide

## Project Overview

**Multi-Agent Healthcare Insurance Advisor** powered by LangGraph, FAISS RAG, and Groq LLM.

- **Location**: Hyderabad, India
- **UI**: Streamlit Chatbot
- **Usefulness**: 9.5/10 - Solves real medical emergency decision-making

---

## 📋 Step-by-Step Setup

### Step 1: Install Python Dependencies

Open terminal in `c:\Users\Saikr\OneDrive\Desktop\rk-health-agent`

```bash
pip install -r requirements.txt
```

This installs:
- `streamlit` - Web UI
- `langchain` + `langchain-groq` - LLM framework
- `langgraph` - Multi-agent orchestration
- `faiss-cpu` - Vector database
- `sentence-transformers` - Free embeddings
- `google-search-results` - SerpAPI integration
- `python-dotenv` - Environment variables

### Step 2: Get Free API Keys

#### A. Groq API Key (Free Llama3-8b)
1. Go to https://console.groq.com/keys
2. Sign up (free)
3. Copy your API key

#### B. SerpAPI Key (Free $50 credit)
1. Go to https://serpapi.com/users/sign_up
2. Sign up (free)
3. Copy your API key

### Step 3: Configure .env File

Open `.env` in the project root and fill in:

```env
GROQ_API_KEY=your_actual_groq_key_here
SERPAPI_KEY=your_actual_serpapi_key_here
DEFAULT_LOCATION=Hyderabad
INSURANCE_HELPLINE=1800-435-1234
POLICY_PAGE=180
MIN_COVERAGE_PCT=80
```

**DO NOT commit this file to Git!** (Already in .gitignore)

### Step 4: Run the Application

```bash
streamlit run app.py
```

**Expected output:**
```
  You can now view your Streamlit app in your browser.
  Local URL: http://localhost:8501
```

Open browser at: **http://localhost:8501**

---

## 🔧 Project Structure Verified

```
rk-health-agent/
├── app.py                          ✅ Main Streamlit app
├── requirements.txt                ✅ Dependencies
├── .env                            ✅ API keys (configured)
├── .env.example                    ✅ Template
├── README.md                       ✅ Documentation
│
├── config/
│   ├── __init__.py                ✅
│   └── settings.py                ✅ Loads .env variables
│
├── data/
│   ├── __init__.py                ✅
│   ├── rk_policy_docs.py          ✅ Dummy insurance policy
│   └── hospitals_db.py            ✅ Hyderabad hospital list
│
├── rag/
│   ├── __init__.py                ✅
│   ├── embedder.py                ✅ HuggingFace embeddings
│   └── vectorstore.py             ✅ FAISS index builder
│
├── agents/
│   ├── __init__.py                ✅
│   ├── state.py                   ✅ Agent state definition
│   ├── nodes.py                   ✅ 6 node functions
│   ├── tools.py                   ✅ Hospital search tools
│   └── graph.py                   ✅ LangGraph wiring
│
└── utils/
    ├── __init__.py                ✅
    └── formatter.py               ✅ Disclaimer formatting
```

---

## 🏥 System Flow Explained

### User Query Flow

```
User: "Best hospital for brain stroke?"
         ↓
    1️⃣ INTENT GUARD
       (Is this a health query?)
       YES ✅ → Continue
       NO ❌ → Reject (e.g., cricket questions)
         ↓
    2️⃣ QUERY PARSER  
       Extract: disease="brain stroke", location="Hyderabad"
       Uses Groq LLM
         ↓
    3️⃣ HOSPITAL SEARCH
       Returns: [Yashoda (4.8⭐), Apollo (4.7⭐), Continental (4.6⭐)]
         ↓
    4️⃣ INSURANCE CHECKER
       Queries FAISS RAG for policy coverage
       Yashoda → 87% coverage ✅
         ↓
    5️⃣ COVERAGE VALIDATOR
       Is 87% ≥ 80%? YES
       Decision: "FOUND_HOSPITAL"
         ↓
    6️⃣ RESPONSE FORMATTER
       Build: "Yashoda - 87% coverage [BOOK NOW]"
       Add disclaimer: "Page 180, RK Health Policy"
         ↓
    RESPONSE + BOOKING LINK + DISCLAIMER
```

---

## 📊 Sample Interactions

### Query 1: Valid Health Question
```
You: "Best hospital for kidney failure?"

Agent:
🏥 BEST HOSPITAL RECOMMENDED

Apollo Hospitals
- 💰 Coverage: 90%
- ✅ Meets 80% threshold
- 📍 Hyderabad
- ⭐ Rating: 4.8/5

[📅 BOOK APPOINTMENT](https://www.apollohospitals.com/book-appointment/)

---
ℹ️ Information from RK Health Insurance Policy, Page 180
📞 Call: 1800-435-1234
---
```

### Query 2: Off-Topic Question
```
You: "What is cricket score?"

Agent:
🤖 I only help with RK Health Insurance & hospital recommendations 
for critical illnesses (brain stroke, kidney failure, brain tumor). 
Ask me about that! 🏥
```

### Query 3: Greeting
```
You: "Hi"

Agent:
🤖 I only help with RK Health Insurance & hospital recommendations 
for critical illnesses (brain stroke, kidney failure, brain tumor). 
Ask me about that! 🏥
```

---

## 📱 Hospital Database

### Brain Stroke (85% base coverage)
| Hospital | Coverage | Rating | URL |
|----------|----------|--------|-----|
| Yashoda Hospitals | 87% | 4.8⭐ | ✔️ |
| Apollo Hospitals | 85% | 4.7⭐ | ✔️ |
| Continental Hospitals | 83% | 4.6⭐ | ✔️ |
| KIMS Hospitals | 82% | 4.5⭐ | ✔️ |

### Kidney Failure (90% base coverage)
| Hospital | Coverage | Rating | URL |
|----------|----------|--------|-----|
| Yashoda Hospitals | 92% | 4.8⭐ | ✔️ |
| Apollo Hospitals | 90% | 4.7⭐ | ✔️ |
| Care Hospitals | 85% | 4.6⭐ | ✔️ |

### Brain Tumor (80% base coverage)
| Hospital | Coverage | Rating | URL |
|----------|----------|--------|-----|
| Yashoda Hospitals | 82% | 4.8⭐ | ✔️ |
| Continental Hospitals | 79% | 4.7⭐ | ⚠️ Below 80% |
| Apollo Hospitals | 80% | 4.6⭐ | ✔️ |

---

## 🔍 How RAG Works

### Vector Database (FAISS)

1. **Indexing** (on startup):
   ```
   Policy Document → Split into chunks
   Each chunk → Embed with SentenceTransformer
   All vectors → Load into FAISS index
   ```

2. **Retrieval** (on query):
   ```
   Query: "Apollo Hospitals brain stroke coverage"
   → Query embedding vector
   → FAISS similarity search (top 3 chunks)
   → Extract coverage percentage
   ```

3. **Augment** (with LLM):
   ```
   Retrieved chunks + prompt
   → Groq LLM
   → "Apollo Hospitals: 85% coverage"
   ```

---

## 🐛 Troubleshooting

### Issue: "ImportError: No module named streamlit"
```bash
# Fix:
pip install -r requirements.txt
```

### Issue: "GROQ_API_KEY not found"
```bash
# Fix: Check .env file exists and is filled in
cat .env
# Should show: GROQ_API_KEY=your_actual_key
```

### Issue: "ModuleNotFoundError: No module named faiss"
```bash
# Install FAISS:
pip install faiss-cpu
```

### Issue: "Connection refused" on Streamlit
```bash
# Ensure Groq API key is valid
# Test by running:
python -c "from config.settings import settings; print(settings.GROQ_API_KEY)"
```

### Issue: "No hospitals found"
```bash
# Check disease name is spelled correctly:
# Valid: "brain stroke", "kidney failure", "brain tumor"
# Invalid: "brain", "stroke", "kidney"
```

---

## 🎓 Learning Points

This project teaches:
- ✅ **Multi-agent systems** with LangGraph state machines
- ✅ **RAG architecture** with FAISS vector databases
- ✅ **LLM integration** with Groq (free API)
- ✅ **Conditional routing** in agent graphs
- ✅ **Streamlit** chatbot development
- ✅ **Document embeddings** with HuggingFace
- ✅ **Environment configuration** with dotenv

---

## 🚀 Next Steps

### Run the App
```bash
streamlit run app.py
```

### Try These Queries
1. "Best hospital for brain stroke?" ✅
2. "Kidney failure treatment Hyderabad" ✅
3. "Brain tumor specialists" ✅
4. "Hi" ✅
5. "Cricket score" ❌ (Properly rejected)

### Extend the Project
- Add SMS notifications
- Deploy to Streamlit Cloud
- Add real hospital data from APIs
- Integrate actual insurance data
- Add PDF policy parsing
- Multi-language support

---

## 📞 API Keys Reference

### Groq Console
- Website: https://console.groq.com/keys
- Free Tier: Unlimited (with rate limits)
- Model: llama3-8b-8192 (70 tokens/sec)

### SerpAPI
- Website: https://serpapi.com/users/sign_up
- Free Tier: $50 credit (~2000 searches)
- No credit card required (initially)

---

## ✅ Verification Checklist

- [ ] Python 3.9+ installed
- [ ] requirements.txt installed
- [ ] .env file filled with API keys
- [ ] Groq API key tested
- [ ] SerpAPI key ready
- [ ] `streamlit run app.py` starts without errors
- [ ] Browser opens at http://localhost:8501
- [ ] Query "brain stroke" returns hospital recommendations
- [ ] Booking link is clickable

---

**Ready to launch!** 🚀🏥
