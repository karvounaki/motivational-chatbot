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

Build and Run the Docker Image
bash
Copy code
# Build image
docker build -t motivational-chatbot .

# Run container
docker run -p 8000:8000 motivational-chatbot

docker run -p 8000:8000 \
  -e GROQ_API_KEY=[API_KEY] \
  motivational-chatbot

Now visit: http://localhost:8000

🛑 Need to Stop It?

Copy code
docker ps         # get container ID
docker stop <ID>  # stop it