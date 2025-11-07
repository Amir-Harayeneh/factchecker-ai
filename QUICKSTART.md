# FactChecker - Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Test the System (Optional but Recommended)

```bash
python test_factchecker.py
```

This will verify:
- ✅ Storage system is working
- ✅ API connection to Liara is successful
- ✅ Complete workflow runs end-to-end

### Step 3: Start the Server

```bash
python app.py
```

You should see:
```
================================================================================
FactChecker AI Agent - Starting Server
================================================================================
Server running at: http://localhost:5000
Debug mode: True
================================================================================
```

### Step 4: Use the Web Interface

1. Open your browser
2. Go to: **http://localhost:5000**
3. Enter a fact like: "Do tomatoes contain antioxidants?"
4. Click "Check the Fact!"
5. Wait 5-10 seconds for results

---

## 📝 Example Queries to Try

| Category | Query Example |
|----------|---------------|
| **Nutrition** | "Do tomatoes contain antioxidants?" |
| **Health** | "Does vitamin C prevent colds?" |
| **Science** | "Is the Earth's core made of iron?" |
| **Medicine** | "Can aspirin reduce heart attack risk?" |
| **Physics** | "Does light travel faster than sound?" |

---

## 🔍 Understanding the Results

### Three Columns:

1. **Supporting Evidence (Green)** - What confirms the statement
2. **Contradicting Evidence (Red)** - What challenges the statement
3. **Final Verdict (Blue)** - Judge's decision with confidence score

### Verdict Types:

- ✅ **TRUE** - Strong supporting evidence
- ❌ **FALSE** - Strong contradicting evidence
- ⚪ **INCONCLUSIVE** - Mixed or insufficient evidence

---

## ⚠️ Troubleshooting

### "Module not found" error
```bash
pip install -r requirements.txt
```

### "API connection failed"
- Check your internet connection
- Verify `.env` file exists with correct API key

### Port 5000 already in use
Edit `.env` and change:
```
FLASK_PORT=5001
```

### Slow responses
- First query takes longer (cold start)
- Complex queries may take 8-15 seconds
- Check console for progress logs

---

## 📊 Monitoring the Process

Watch the console output to see:
```
[Workflow] Starting fact check for: 'Do tomatoes contain antioxidants?'
[Workflow] Running Agree Agent for: Do tomatoes contain antioxidants?
[Workflow] Agree Agent completed: 3 sources found
[Workflow] Running Opposite Agent for: Do tomatoes contain antioxidants?
[Workflow] Opposite Agent completed: 1 sources found
[Workflow] Running Judge Agent
[Workflow] Judge Agent decision: TRUE (confidence: 0.88)
[Workflow] Saving results to storage
[Workflow] Results saved successfully
```

---

## 📁 Where Data is Stored

- **fact_storage.json** - All completed fact checks
- **memory/fact_history.json** - Agent conversation history (last 5 messages)

You can view these files to see raw data!

---

## 🛑 Stopping the Server

Press `Ctrl + C` in the terminal where the server is running.

---

## 🎯 Next Steps

- Try different types of facts
- Review stored results in `fact_storage.json`
- Check agent memory in `memory/fact_history.json`
- Modify agent prompts in `agents.py` for different behavior

---

## 💡 Tips

1. **Be Specific**: "Tomatoes contain lycopene" works better than "Are tomatoes good?"
2. **Scientific Facts Work Best**: The system is optimized for scientific claims
3. **Wait for Completion**: Don't refresh during processing
4. **Check Console**: Detailed logs help understand what's happening

---

**Need Help?** Check [README.md](README.md) for detailed documentation.

**Happy Fact-Checking! 🔬**
