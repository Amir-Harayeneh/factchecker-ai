# FactChecker AI Agent

A multi-agent system powered by **LangGraph** and **GPT-4o-mini** for scientific fact verification. The system uses three coordinated agents (Agree, Opposite, and Judge) to provide transparent, referenced, and balanced fact-checking through a local web interface.

## 🌟 Features

- **Multi-Agent Architecture**: Three specialized AI agents work together
  - **Agree Agent**: Finds supporting scientific evidence
  - **Opposite Agent**: Finds contradicting evidence
  - **Judge Agent**: Synthesizes both perspectives and delivers verdict

- **LangGraph Workflow**: Orchestrated agent execution with state management
- **Local Storage**: JSON-based persistence for facts and agent memory
- **Web Interface**: Clean, responsive UI with real-time results
- **Memory System**: Each agent maintains context of last 5 interactions
- **Source Citations**: All claims backed by academic sources

## 📋 Requirements

- Python 3.8+
- Active internet connection (for Liara AI API)

## 🚀 Installation

1. **Clone or download the project**

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Verify environment variables**:
The `.env` file is already configured with your Liara API credentials:
```
LIARA_API_BASE_URL=https://ai.liara.ir/api/689a59969e61e368e518d1ee/v1
LIARA_MODEL_ID=openai/gpt-4o-mini
LIARA_API_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

## 🎯 Usage

### Start the Server

```bash
python app.py
```

The server will start at `http://localhost:5000`

### Using the Web Interface

1. Open your browser and navigate to `http://localhost:5000`
2. Enter a factual statement (e.g., "Do tomatoes contain antioxidants?")
3. Click "Check the Fact!"
4. Wait for the three agents to analyze the statement
5. Review the results:
   - **Left column**: Supporting evidence (Agree Agent)
   - **Middle column**: Contradicting evidence (Opposite Agent)
   - **Right column**: Final verdict (Judge Agent)

### Example Queries

- "Do tomatoes contain antioxidants?"
- "Is coffee consumption linked to heart disease?"
- "Can vitamin C prevent the common cold?"
- "Does chocolate improve cognitive function?"

## 🏗️ Architecture

### System Flow

```
User Input → Agree Agent (parallel)
          → Opposite Agent (parallel)
          → Judge Agent
          → Storage
          → Web Display
```

### File Structure

```
facts-checker/
├── app.py                      # Flask backend server
├── agents.py                   # Agree, Opposite, Judge agents
├── base_agent.py              # Base agent class with API integration
├── langgraph_workflow.py      # LangGraph workflow orchestration
├── storage.py                 # JSON storage manager
├── requirements.txt           # Python dependencies
├── .env                       # Environment configuration
├── fact_storage.json         # Persistent fact check results
├── memory/
│   └── fact_history.json     # Agent memory (last 5 messages)
├── templates/
│   └── index.html            # Web interface
└── static/                    # (optional) Static assets
```

## 🔌 API Endpoints

### POST `/api/check-fact`
Check a factual statement

**Request:**
```json
{
  "query": "Do tomatoes contain antioxidants?"
}
```

**Response:**
```json
{
  "success": true,
  "query": "Do tomatoes contain antioxidants?",
  "agree_result": {
    "summary": "...",
    "evidence_list": [...],
    "sources": [...],
    "images": [...]
  },
  "opposite_result": {
    "summary": "...",
    "evidence_list": [...],
    "sources": [...]
  },
  "judge_result": {
    "decision": "TRUE",
    "confidence": 0.89,
    "reasoning": "...",
    "final_summary": "..."
  }
}
```

### GET `/api/history`
Retrieve fact check history

**Query Parameters:**
- `limit` (optional): Number of recent facts (default: 10)

### POST `/api/clear-memory`
Clear agent memory

**Request:**
```json
{
  "agent": "Agree" | "Opposite" | "Judge" | "all"
}
```

### GET `/api/health`
Health check endpoint

## 💾 Data Storage

### fact_storage.json
Stores all completed fact checks:
```json
{
  "facts": [
    {
      "timestamp": "2025-11-07T10:30:00Z",
      "query": "...",
      "agree_result": {...},
      "opposite_result": {...},
      "judge_result": {...}
    }
  ]
}
```

### memory/fact_history.json
Maintains last 5 messages for each agent:
```json
{
  "Agree": ["msg1", "msg2", "msg3", "msg4", "msg5"],
  "Opposite": ["msg1", "msg2", "msg3", "msg4", "msg5"],
  "Judge": ["msg1", "msg2", "msg3", "msg4", "msg5"]
}
```

## 🔧 Configuration

All configuration is in `.env`:

```bash
# API Configuration
LIARA_API_BASE_URL=https://ai.liara.ir/api/689a59969e61e368e518d1ee/v1
LIARA_MODEL_ID=openai/gpt-4o-mini
LIARA_API_KEY=your_api_key_here

# Server Configuration
FLASK_PORT=5000
FLASK_DEBUG=True

# Storage Paths
FACT_STORAGE_PATH=fact_storage.json
MEMORY_STORAGE_PATH=memory/fact_history.json
```

## 📊 Evaluation Metrics

| Metric | Target |
|--------|--------|
| Source Authenticity | ≥ 90% academic sources |
| Decision Accuracy | ≥ 85% alignment |
| Response Time | ≤ 8 seconds |
| Confidence Calibration | ±0.1 tolerance |
| User Transparency | 100% visible references |

## 🛠️ Troubleshooting

### API Connection Issues
- Verify internet connection
- Check API key validity in `.env`
- Ensure Liara API endpoint is accessible

### Import Errors
```bash
pip install -r requirements.txt --upgrade
```

### Port Already in Use
Change `FLASK_PORT` in `.env` to another port (e.g., 5001)

### Empty Results
- Check console logs for API errors
- Verify agent system prompts are properly formatted
- Ensure storage directories exist

## 🔒 Security Notes

- API key is stored in `.env` (add to `.gitignore` if using version control)
- All data stored locally (no cloud transmission)
- CORS enabled for local development
- Use HTTPS when deploying to production

## 🚀 Future Enhancements

- [ ] Integration with Google Fact Check API
- [ ] Multi-language support (Persian, German, French)
- [ ] Visualization: confidence charts, citation networks
- [ ] History panel with search functionality
- [ ] SQLite database option for scalability
- [ ] Docker containerization
- [ ] Real-time streaming results via WebSockets
- [ ] MCP (Model Context Protocol) integration for enhanced search

## 📝 License

This project is provided as-is for educational and research purposes.

## 👥 Contributors

Developed as part of Sharif University AI Agent coursework.

## 📧 Support

For issues or questions:
1. Check the troubleshooting section
2. Review console logs for error messages
3. Verify all dependencies are installed correctly

---

**FactChecker AI** - Transparent, Multi-Agent Fact Verification System
Powered by LangGraph & GPT-4o-mini via Liara AI
