# FactChecker AI - Multi-Agent Fact Verification System

A multi-agent AI system built with **LangGraph** that verifies scientific and factual statements by analyzing both supporting and contradicting evidence from credible sources.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![LangGraph](https://img.shields.io/badge/LangGraph-1.0+-green.svg)
![Flask](https://img.shields.io/badge/Flask-3.0-red.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Overview

FactChecker uses three specialized AI agents working together:
- **Agree Agent**: Finds supporting scientific evidence
- **Opposite Agent**: Finds contradicting evidence
- **Judge Agent**: Synthesizes both perspectives and delivers verdict

The system includes real-time web search capabilities (DuckDuckGo, Wikipedia) to ensure up-to-date information.

## Features

- Multi-agent architecture using LangGraph
- Real-time web search integration
- REST API with multiple endpoints
- Modern web interface
- Local JSON storage
- Memory system (5-message context per agent)
- Source citations for all claims

## Quick Start

### 1. Installation

```bash
git clone https://github.com/yourusername/factchecker-ai.git
cd factchecker-ai

pip install -r requirements.txt
```

### 2. Configuration

Copy `.env.example` to `.env` and add your API credentials:

```bash
cp .env.example .env
```

Edit `.env`:
```env
LIARA_API_BASE_URL=https://your-api-endpoint/v1
LIARA_MODEL_ID=openai/gpt-4o-mini
LIARA_API_KEY=your_api_key_here
```

### 3. Run

```bash
python app.py
```

Open your browser to: `http://localhost:5000`

## Usage

### Web Interface

1. Navigate to `http://localhost:5000`
2. Enter a factual statement (e.g., "Do tomatoes contain antioxidants?")
3. Click "Check the Fact!"
4. Review results from all three agents

### Python API

```python
from langgraph_workflow import check_fact

result = check_fact("Water boils at 100 degrees Celsius")
print(result['judge_result']['decision'])
```

### REST API

```bash
curl -X POST http://localhost:5000/api/check-fact \
  -H "Content-Type: application/json" \
  -d '{"query": "your statement here"}'
```

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/check-fact` | POST | Verify a factual statement |
| `/api/history` | GET | Retrieve fact check history |
| `/api/clear-memory` | POST | Clear agent memory |
| `/api/health` | GET | Health check |

## Architecture

```
User Input → Flask API → LangGraph Workflow
                              ↓
            ┌─────────────────┼─────────────────┐
            ↓                 ↓                 ↓
      Agree Agent      Opposite Agent      Judge Agent
            ↓                 ↓                 ↓
         Web Search    →   LLM API    →   JSON Storage
```

## Project Structure

```
factchecker-ai/
├── app.py                    # Flask server
├── agents.py                 # Three AI agents
├── base_agent.py            # Base agent class
├── langgraph_workflow.py    # LangGraph orchestration
├── storage.py               # JSON storage manager
├── web_search.py            # Web search tools
├── templates/index.html     # Web interface
├── requirements.txt         # Dependencies
└── .env.example            # Configuration template
```

## Example Queries

- "Do tomatoes contain antioxidants?"
- "Can vitamin C prevent the common cold?"
- "Is the Earth's core made of iron?"
- "Does coffee consumption increase heart disease risk?"
- "Water boils at 100 degrees Celsius at sea level"

## Technologies

- **LangGraph**: Multi-agent workflow orchestration
- **Flask**: Web framework
- **Python 3.8+**: Core language
- **DuckDuckGo/Wikipedia**: Web search
- **LangChain**: LLM framework
- **TailwindCSS**: Frontend styling

## Configuration

All configuration is in `.env`:

```env
LIARA_API_BASE_URL=https://your-api-endpoint/v1
LIARA_MODEL_ID=openai/gpt-4o-mini
LIARA_API_KEY=your_api_key_here
FLASK_PORT=5000
FLASK_DEBUG=True
```

## Development

### Running Tests

```bash
python test_factchecker.py
```

### Project Documentation

- [Quick Start Guide](QUICKSTART.md)
- [Installation Guide](INSTALLATION.md)
- [Project Structure](PROJECT_STRUCTURE.md)
- [فارسی - Persian Guide](README_FA.md)

## Limitations

- DuckDuckGo and Wikipedia have limited real-time data
- LLM training data cutoff may affect time-sensitive queries
- Free search APIs have rate limits

## Future Enhancements

- [ ] Google Custom Search API integration
- [ ] NewsAPI for breaking news
- [ ] Multi-language support
- [ ] Enhanced visualization (charts, networks)
- [ ] Database backend (PostgreSQL/MongoDB)
- [ ] Docker containerization
- [ ] CI/CD pipeline

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Built with [LangGraph](https://github.com/langchain-ai/langgraph)
- Powered by [LangChain](https://github.com/langchain-ai/langchain)
- Web search via DuckDuckGo and Wikipedia APIs

## Contact

For questions or feedback, please open an issue on GitHub.

---

**Made with ❤️ using LangGraph and Flask**
