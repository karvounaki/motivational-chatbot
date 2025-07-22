from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware
from typing import List

from app_logic import chat_with_goggins

app = FastAPI()
app.add_middleware(SessionMiddleware, secret_key="your-secret-key")
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Global in-memory chat log (shared for all users)
chat_log: List[dict] = [{
    "user": None,
    "bot": "Goggins: Hi, I'm David fucking Goggins. What's up?"
}]

@app.get("/", response_class=HTMLResponse)
async def get_chat(request: Request):
    # Clear session on refresh (start a new conversation)
    request.session["chat_log"] = [{
        "user": None,
        "bot": "Goggins: Hi, I'm David fucking Goggins. What's up?"
    }]
    return templates.TemplateResponse("index.html", {
        "request": request,
        "chat_log": request.session["chat_log"]
    })

@app.post("/", response_class=HTMLResponse)
async def post_chat(request: Request, user_input: str = Form(...)):
    # Retrieve or create chat history
    chat_log = request.session.get("chat_log", [])
    response = chat_with_goggins(user_input)
    chat_log.append({"user": user_input, "bot": response})
    request.session["chat_log"] = chat_log

    return templates.TemplateResponse("index.html", {
        "request": request,
        "chat_log": chat_log
    })
