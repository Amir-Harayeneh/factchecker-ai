# FactChecker Project Structure

## 📁 Complete File Overview

```
facts-checker/
│
├── 📄 app.py                      # Flask web server & API endpoints
├── 📄 agents.py                   # Three AI agents (Agree, Opposite, Judge)
├── 📄 base_agent.py              # Base agent class with Liara API integration
├── 📄 langgraph_workflow.py      # LangGraph workflow orchestration
├── 📄 storage.py                 # JSON storage manager for facts & memory
├── 📄 test_factchecker.py        # System test suite
│
├── 📄 requirements.txt           # Python dependencies
├── 📄 .env                       # Environment variables & API credentials
├── 📄 .gitignore                 # Git ignore rules
│
├── 📄 README.md                  # Complete documentation
├── 📄 QUICKSTART.md              # Quick start guide
├── 📄 PROJECT_STRUCTURE.md       # This file
├── 📄 run.bat                    # Windows startup script
│
├── 📁 templates/
│   └── 📄 index.html             # Web interface (HTML/CSS/JS)
│
├── 📁 static/                    # (Empty - for future static assets)
│
├── 📁 memory/
│   └── 📄 fact_history.json      # Agent memory (auto-generated)
│
└── 📄 fact_storage.json          # Fact check results (auto-generated)
```

---

## 🔧 Core Components

### 1. **app.py** - Flask Server
- Main entry point
- REST API endpoints:
  - `POST /api/check-fact` - Submit fact for verification
  - `GET /api/history` - Retrieve past checks
  - `POST /api/clear-memory` - Clear agent memory
  - `GET /api/health` - Health check
- Serves web interface at `/`

### 2. **agents.py** - AI Agents
Three specialized agents:

**AgreeAgent**
- Finds supporting scientific evidence
- Prioritizes peer-reviewed sources
- Returns: summary, evidence list, sources, images

**OppositeAgent**
- Finds contradicting evidence
- Searches for critical studies
- Returns: counter-evidence, sources

**JudgeAgent**
- Evaluates both perspectives
- Makes final verdict: TRUE/FALSE/INCONCLUSIVE
- Returns: decision, confidence, reasoning

### 3. **base_agent.py** - Base Class
- Common functionality for all agents
- Liara API integration
- Message building with memory context
- JSON response parsing
- Error handling

### 4. **langgraph_workflow.py** - Workflow
- LangGraph state management
- Orchestrates agent execution:
  1. Agree Agent (finds support)
  2. Opposite Agent (finds contradiction)
  3. Judge Agent (makes verdict)
  4. Save results
- Handles errors gracefully

### 5. **storage.py** - Persistence
- JSON file management
- Functions:
  - `save_fact_check()` - Save complete session
  - `get_all_facts()` - Retrieve history
  - `add_agent_memory()` - Store agent messages
  - `get_agent_memory()` - Retrieve last 5 messages
  - `clear_agent_memory()` - Clear specific agent
  - `clear_all_memory()` - Clear all agents

---

## 🎨 Frontend

### **templates/index.html**
Single-page application with:
- Input form for fact submission
- Loading indicator
- Three-column results display:
  - Supporting evidence (green)
  - Contradicting evidence (red)
  - Final verdict (blue)
- Source citations with clickable links
- Responsive design (TailwindCSS)
- Real-time updates via AJAX

---

## 🗄️ Data Storage

### **fact_storage.json**
Stores all completed fact checks:
```json
{
  "facts": [
    {
      "timestamp": "2025-11-07T10:30:00Z",
      "query": "Do tomatoes contain antioxidants?",
      "agree_result": {...},
      "opposite_result": {...},
      "judge_result": {...}
    }
  ]
}
```

### **memory/fact_history.json**
Agent conversation history (rolling 5-message window):
```json
{
  "Agree": ["msg1", "msg2", "msg3", "msg4", "msg5"],
  "Opposite": ["msg1", "msg2", "msg3", "msg4", "msg5"],
  "Judge": ["msg1", "msg2", "msg3", "msg4", "msg5"]
}
```

---

## ⚙️ Configuration

### **.env**
```bash
# API Configuration
LIARA_API_BASE_URL=https://ai.liara.ir/api/.../v1
LIARA_MODEL_ID=openai/gpt-4o-mini
LIARA_API_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...

# Server Configuration
FLASK_PORT=5000
FLASK_DEBUG=True

# Storage Paths
FACT_STORAGE_PATH=fact_storage.json
MEMORY_STORAGE_PATH=memory/fact_history.json
```

---

## 🧪 Testing

### **test_factchecker.py**
Three test suites:
1. **Storage Test** - Verify JSON persistence
2. **API Connection Test** - Check Liara API
3. **Workflow Test** - End-to-end fact checking

Run with: `python test_factchecker.py`

---

## 🔄 Data Flow

```
User Browser
    ↓
[HTTP POST] → Flask (app.py)
    ↓
langgraph_workflow.py
    ↓
    ├─→ AgreeAgent → Liara API → Returns supporting evidence
    │
    ├─→ OppositeAgent → Liara API → Returns contradicting evidence
    │
    └─→ JudgeAgent → Liara API → Returns verdict
    ↓
storage.py (saves to JSON)
    ↓
[HTTP Response] → User Browser
```

---

## 📦 Dependencies

From **requirements.txt**:
- `flask` - Web server
- `flask-cors` - CORS support
- `langchain` - LLM framework
- `langchain-openai` - OpenAI integration
- `langgraph` - Agent workflow
- `python-dotenv` - Environment variables
- `requests` - HTTP client
- `pydantic` - Data validation

---

## 🚀 Startup Sequence

1. **Load environment** (.env → base_agent.py)
2. **Initialize storage** (storage.py creates JSON files)
3. **Create agents** (AgreeAgent, OppositeAgent, JudgeAgent)
4. **Build LangGraph** (workflow.py compiles graph)
5. **Start Flask** (app.py launches server on port 5000)
6. **Serve frontend** (templates/index.html)
7. **Ready for requests** ✅

---

## 🛠️ Customization Points

### Change Agent Behavior
Edit system prompts in `agents.py`:
- `AgreeAgent.__init__()` - Line ~12
- `OppositeAgent.__init__()` - Line ~80
- `JudgeAgent.__init__()` - Line ~148

### Modify Workflow
Edit `langgraph_workflow.py`:
- `_build_graph()` - Line ~116 (change node connections)

### Update UI
Edit `templates/index.html`:
- Styling - TailwindCSS classes
- Layout - Grid structure (line ~87)
- JavaScript - API calls (line ~186)

### Add API Endpoints
Edit `app.py`:
- Add new route functions
- Follow existing pattern

---

## 📊 Performance Considerations

- **Response Time**: 5-15 seconds per fact check
- **API Calls**: 3 per fact check (one per agent)
- **Memory Usage**: Minimal (JSON storage)
- **Concurrency**: Single-threaded (Flask default)
- **Storage Growth**: ~2-5 KB per fact check

---

## 🔐 Security Notes

- API key in `.env` (not version controlled)
- CORS enabled for local development
- No external database (all local)
- Input validation in Flask routes
- Error messages sanitized

---

## 📈 Scaling Options

For production deployment:
1. Use **Gunicorn** or **uWSGI** (multi-worker)
2. Add **Redis** for session management
3. Implement **rate limiting**
4. Add **PostgreSQL** for large-scale storage
5. Use **Docker** for containerization
6. Deploy to **cloud platform** (Heroku, AWS, etc.)

---

**Last Updated**: 2025-11-07
**Version**: 1.0.0
