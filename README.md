```
bash
uv venv .venv 
. ./.venv/bin/activate
uv pip install -r requirements.txt

export LANGSMITH_TRACING="true"
export LANGSMITH_API_KEY="..."
export GROQ_API_KEY="..."

uvicorn main:app --reload
open http://127.0.0.1:8000/? on browser
```


```
lsof -i :8000  
kill -9 [PID]
```