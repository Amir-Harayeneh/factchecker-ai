# FactChecker - Complete Installation & Usage Guide

## 📋 Prerequisites

Before you begin, ensure you have:

- **Python 3.8 or higher** installed
  - Check: `python --version`
  - Download: https://www.python.org/downloads/

- **pip** (Python package manager) installed
  - Usually comes with Python
  - Check: `pip --version`

- **Internet connection** (for API calls)

---

## 🚀 Installation Steps

### Step 1: Navigate to Project Directory

```bash
cd c:\Users\AzarTahlil\Desktop\sharif-agent\agents-mine\facts-checker
```

### Step 2: Create Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- Flask (web framework)
- LangChain & LangGraph (agent framework)
- Python-dotenv (environment management)
- Requests (HTTP client)
- And other dependencies

**Expected output:**
```
Successfully installed flask-3.0.0 langchain-0.1.0 langgraph-0.0.20 ...
```

### Step 4: Verify Installation

```bash
python test_factchecker.py
```

**Expected output:**
```
================================================================================
FACTCHECKER SYSTEM TESTS
================================================================================

Running: Storage System
✅ PASSED - Storage System

Running: API Connection
✅ PASSED - API Connection

Running: Complete Workflow
✅ PASSED - Complete Workflow

Total: 3/3 tests passed

🎉 All tests passed! System is ready to use.
```

---

## ▶️ Running the Application

### Method 1: Using Python Directly

```bash
python app.py
```

### Method 2: Using the Batch Script (Windows)

Double-click `run.bat` or run:
```bash
run.bat
```

### Expected Startup Output

```
================================================================================
FactChecker AI Agent - Starting Server
================================================================================
Server running at: http://localhost:5000
Debug mode: True
================================================================================
 * Serving Flask app 'app'
 * Debug mode: on
WARNING: This is a development server. Do not use it in a production deployment.
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
 * Running on http://192.168.1.100:5000
Press CTRL+C to quit
```

---

## 🌐 Accessing the Web Interface

1. Open your web browser
2. Navigate to: **http://localhost:5000**
3. You should see the FactChecker interface

---

## 📝 First Test Run

### Example 1: Simple Scientific Fact

1. Enter: "Do tomatoes contain antioxidants?"
2. Click "Check the Fact!"
3. Wait 5-10 seconds
4. Review results in three columns

**Console output you'll see:**
```
[Workflow] Starting fact check for: 'Do tomatoes contain antioxidants?'
[Workflow] Running Agree Agent
[Workflow] Agree Agent completed: 3 sources found
[Workflow] Running Opposite Agent
[Workflow] Opposite Agent completed: 1 sources found
[Workflow] Running Judge Agent
[Workflow] Judge Agent decision: TRUE (confidence: 0.88)
[Workflow] Saving results to storage
[Workflow] Results saved successfully
[Workflow] Fact check completed
```

### Example 2: More Complex Query

Try: "Can vitamin C prevent the common cold?"

This will show:
- **Agree Agent**: Studies showing vitamin C benefits
- **Opposite Agent**: Studies showing limited or no effect
- **Judge**: Likely "INCONCLUSIVE" due to mixed evidence

---

## 🔍 Understanding Results

### Result Structure

```
┌─────────────────────────────────────────────────────────┐
│ Statement Being Verified                                │
│ "Do tomatoes contain antioxidants?"                     │
└─────────────────────────────────────────────────────────┘

┌──────────────────┬──────────────────┬──────────────────┐
│ ✅ Supporting    │ ❌ Contradicting │ ⚖️ Final Verdict │
│                  │                  │                  │
│ Summary          │ Summary          │ Decision: TRUE   │
│ Evidence Points  │ Evidence Points  │ Confidence: 88%  │
│ Sources (3)      │ Sources (1)      │ Reasoning        │
│ [DOI links]      │ [DOI links]      │ Summary          │
└──────────────────┴──────────────────┴──────────────────┘
```

### Verdict Types

| Verdict | Meaning | Confidence |
|---------|---------|------------|
| ✅ TRUE | Strong supporting evidence | 70-100% |
| ❌ FALSE | Strong contradicting evidence | 70-100% |
| ⚪ INCONCLUSIVE | Mixed or insufficient evidence | 30-69% |

---

## 📊 Monitoring Activity

### Console Logs

Watch the terminal for real-time updates:
- Agent execution status
- Number of sources found
- Final decision and confidence
- Error messages (if any)

### Storage Files

**View fact check history:**
```bash
cat fact_storage.json
```

**View agent memory:**
```bash
cat memory/fact_history.json
```

---

## 🛑 Stopping the Server

Press `Ctrl + C` in the terminal where the server is running.

**You'll see:**
```
^C
KeyboardInterrupt
(deactivated)
```

---

## 🔧 Troubleshooting

### Problem: "Module not found" errors

**Solution:**
```bash
pip install -r requirements.txt --upgrade
```

### Problem: "Connection refused" or API errors

**Possible causes:**
1. No internet connection
2. API key expired
3. Liara service down

**Check:**
```bash
python test_factchecker.py
```

### Problem: Port 5000 already in use

**Solution 1:** Kill existing process
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:5000 | xargs kill -9
```

**Solution 2:** Change port in `.env`
```bash
FLASK_PORT=5001
```

### Problem: Slow responses

**Expected behavior:**
- First query: 10-15 seconds (cold start)
- Subsequent queries: 5-10 seconds

**If consistently slow:**
- Check internet speed
- Monitor console for errors
- Verify API service status

### Problem: Empty or error results

**Check:**
1. Console logs for error messages
2. API key validity in `.env`
3. Network connectivity

**Test API directly:**
```bash
python test_factchecker.py
```

---

## 🔐 Security Checklist

- ✅ API key stored in `.env` (not in code)
- ✅ `.env` in `.gitignore` (not committed)
- ✅ Local storage only (no cloud transmission)
- ✅ CORS configured for localhost
- ⚠️ Debug mode enabled (disable for production)

---

## 📈 Performance Tips

### Speed up responses:
1. Use simple, specific queries
2. Avoid very broad questions
3. Run on stable network connection

### Memory management:
- Clear agent memory periodically:
  ```bash
  curl -X POST http://localhost:5000/api/clear-memory \
    -H "Content-Type: application/json" \
    -d '{"agent": "all"}'
  ```

### Storage cleanup:
- Archive old facts by backing up and clearing `fact_storage.json`

---

## 🔄 Updating the System

### Update dependencies:
```bash
pip install -r requirements.txt --upgrade
```

### Reset storage:
```bash
del fact_storage.json
del memory\fact_history.json
python app.py
```
(Files will be recreated automatically)

---

## 🧪 Advanced Testing

### Test individual agents:

**Python interactive shell:**
```python
from agents import AgreeAgent, OppositeAgent, JudgeAgent

# Test Agree Agent
agree = AgreeAgent()
result = agree.process("Do tomatoes contain antioxidants?")
print(result)

# Test Opposite Agent
opposite = OppositeAgent()
result = opposite.process("Do tomatoes contain antioxidants?")
print(result)
```

### Test API endpoint:

**Using curl:**
```bash
curl -X POST http://localhost:5000/api/check-fact \
  -H "Content-Type: application/json" \
  -d "{\"query\": \"Water boils at 100 degrees Celsius\"}"
```

---

## 📚 Next Steps

After successful installation:

1. **Read the documentation:**
   - [README.md](README.md) - Complete overview
   - [QUICKSTART.md](QUICKSTART.md) - Quick reference
   - [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) - Code architecture

2. **Experiment with queries:**
   - Try different types of facts
   - Compare results across topics
   - Check stored data files

3. **Customize the system:**
   - Modify agent prompts in `agents.py`
   - Adjust UI in `templates/index.html`
   - Add new API endpoints in `app.py`

---

## 🆘 Getting Help

1. **Check logs:** Console output shows detailed errors
2. **Run tests:** `python test_factchecker.py`
3. **Verify config:** Check `.env` file settings
4. **Review docs:** See README.md for details

---

## ✅ Installation Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment created
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Tests passing (`python test_factchecker.py`)
- [ ] Server starts without errors
- [ ] Web interface accessible at http://localhost:5000
- [ ] Successfully completed at least one fact check

---

**Congratulations! Your FactChecker AI Agent is ready to use! 🎉**

For questions or issues, refer to the troubleshooting section above or check the full documentation.
