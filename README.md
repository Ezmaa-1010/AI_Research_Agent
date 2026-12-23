# AI Research Agent

A single CrewAI agent that searches the web with DuckDuckGo (`ddgs`) and writes a
report, using `openai/gpt-oss-120b` on Groq and a Streamlit web page.

## Files

| File | What it does |
| --- | --- |
| `app.py` | The web page |
| `agent.py` | The CrewAI agent, task and crew |
| `search_tool.py` | Free web search |
| `requirements.txt` | Libraries Streamlit Cloud installs |

## Deploy

1. Get an API key at https://console.groq.com/keys
2. Upload these files to a GitHub repository.
3. At https://share.streamlit.io choose **Create app**, pick the repository and `app.py`.
4. In **Advanced settings** choose Python 3.12 and add this secret:

       GROQ_API_KEY = "your_key_here"

5. Click **Deploy**.

Never put your real API key in a file on GitHub.
