from pathlib import Path
import requests
from fastapi import FastAPI
from fastapi.responses import FileResponse

app = FastAPI()
KEY_PATH = Path(__file__).parent / "key.txt"
HTML_PATH = Path(__file__).parent / "index.html"


@app.get("/")
def home():
    return FileResponse(HTML_PATH)


@app.get("/hello")
def hello(name: str = "小A"):
    return {"message": f"你好, {name}"}


@app.get("/ai")
def ai(question: str = "今天学什么"):
    api_key = KEY_PATH.read_text(encoding="utf-8").strip()
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": "deepseek-chat",
        "messages": [{"role": "user", "content": question}],
    }
    resp = requests.post(
        "https://api.deepseek.com/chat/completions",
        headers=headers,
        json=payload,
        timeout=30,
    )
    data = resp.json()
    if resp.status_code != 200:
        return {"error": data}
    return {"reply": data["choices"][0]["message"]["content"]}