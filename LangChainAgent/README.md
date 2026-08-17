# LangChain Agent

A simple LangChain agent that can search the web and retrieve weather information.

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Add your OpenAI, Tavily, and Weatherstack API keys to `.env`.

## Run

```powershell
streamlit run app.py
```

To run the command-line version:

```powershell
python main.py
```

