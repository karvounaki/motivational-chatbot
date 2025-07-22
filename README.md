```
bash
uv venv .venv 
. ./.venv/bin/activate
uv pip install -r requirements.txt

export LANGSMITH_TRACING="true"
export LANGSMITH_API_KEY="..."
export GROQ_API_KEY="..."
```