# LangChain Multi-Agent

A multi-agent research assistant with search, reader, writer, and critic stages.

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Add your OpenAI and Tavily API keys to `.env`.

## Run

```powershell
streamlit run app.py
```

To run the command-line version:

```powershell
python main.py
```
