# Setting Up FactChecker for GitHub

## Pre-Upload Checklist

### 1. Remove Sensitive Data

✅ `.env` file removed (contains API keys)
✅ `.env.example` created (template without sensitive data)
✅ `.gitignore` configured to exclude:
   - `.env` files
   - API keys
   - Storage files (fact_storage.json)
   - Memory files
   - Test files
   - Cache directories

### 2. Files Ready for GitHub

**Core Application:**
- `app.py`
- `agents.py`
- `base_agent.py`
- `langgraph_workflow.py`
- `storage.py`
- `web_search.py`
- `templates/index.html`

**Configuration:**
- `.env.example` (template)
- `.gitignore`
- `requirements.txt`
- `LICENSE`

**Documentation:**
- `README_GITHUB.md` → rename to `README.md` for GitHub
- `README_FA.md` (Persian)
- `QUICKSTART.md`
- `INSTALLATION.md`
- `PROJECT_STRUCTURE.md`
- `START_HERE.md`
- `SUMMARY.md`

**Utilities:**
- `run.bat`
- `test_factchecker.py`

### 3. Upload Steps

```bash
# 1. Initialize Git (already done)
git init

# 2. Add all files
git add -A

# 3. Create first commit
git commit -m "Initial commit: FactChecker AI multi-agent system

- LangGraph-based multi-agent architecture
- Three specialized agents (Agree, Opposite, Judge)
- Real-time web search integration
- Flask REST API
- Modern web interface
- Complete documentation"

# 4. Rename README for GitHub
mv README_GITHUB.md README.md
git add README.md
git commit -m "Update README for GitHub"

# 5. Create GitHub repository
# Go to https://github.com/new

# 6. Add remote and push
git remote add origin https://github.com/yourusername/factchecker-ai.git
git branch -M main
git push -u origin main
```

### 4. After Upload - User Setup Instructions

Users cloning your repo will need to:

1. Clone the repository:
```bash
git clone https://github.com/yourusername/factchecker-ai.git
cd factchecker-ai
```

2. Create `.env` from template:
```bash
cp .env.example .env
```

3. Edit `.env` with their API credentials

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Run the application:
```bash
python app.py
```

### 5. Security Notes

✅ No API keys in repository
✅ No personal data in repository
✅ Sensitive files in `.gitignore`
✅ Environment template provided
✅ Clear setup instructions

### 6. Repository Description

**Short Description:**
Multi-agent AI system for scientific fact verification using LangGraph, with real-time web search and interactive UI.

**Topics/Tags:**
- langgraph
- langchain
- multi-agent-system
- fact-checking
- ai
- python
- flask
- machine-learning
- natural-language-processing
- web-search

### 7. GitHub README Badges

Add these to your README:

```markdown
![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![LangGraph](https://img.shields.io/badge/LangGraph-1.0+-green.svg)
![Flask](https://img.shields.io/badge/Flask-3.0-red.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)
```

### 8. Optional Enhancements

**Add Screenshots:**
1. Create `screenshots/` directory
2. Add screenshots of:
   - Main interface
   - Example results
   - Architecture diagram

**Add Demo:**
- Deploy to free hosting (Render, Railway, Fly.io)
- Add demo link to README

**CI/CD:**
- Add GitHub Actions for automated testing
- Create `.github/workflows/tests.yml`

### 9. Final Check

Before pushing:

```bash
# Check what will be committed
git status

# Verify .env is NOT in the list
# Should NOT see: .env

# Check gitignore is working
git check-ignore .env
# Should output: .env

# Review diff
git diff --cached

# If all good, push!
git push
```

### 10. Post-Upload Checklist

- [ ] Verify README displays correctly on GitHub
- [ ] Test clone and setup process
- [ ] Add topics/tags to repository
- [ ] Create releases/tags for versions
- [ ] Set up GitHub Issues
- [ ] Add CONTRIBUTING.md (optional)
- [ ] Enable GitHub Pages for docs (optional)

---

## Quick Upload Command

```bash
# One-line setup (after creating GitHub repo)
git init && \
git add -A && \
git commit -m "Initial commit: FactChecker AI" && \
git branch -M main && \
git remote add origin https://github.com/yourusername/factchecker-ai.git && \
git push -u origin main
```

---

**Your repository is now ready for GitHub! 🎉**
