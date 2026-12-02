# Buildathon AI Agent
Backend AI agent: Gemini (LLM) + Tavily (web search) + ChromaDB (RAG).
Loop: plan -> act -> observe -> evaluate -> answer.
## Setup
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env   # then add your API keys
## Run
python main.py "your question"
## Files
- llm.py: Gemini wrapper
- tools.py: Tavily web search
- rag.py: ChromaDB + local embeddings
- agent.py: agent loop with self-evaluation
- main.py: terminal runner
