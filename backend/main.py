from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os, sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from core.rag_engine import get_retrieved_context
from core.llm_client import generate_dawah_response
from pydantic import BaseModel

app = FastAPI(title="DawahBot AI API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    query: str
    mode: str = "seeker"

@app.post("/api/chat")
def chat_endpoint(request: ChatRequest):
    if not request.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty")
    
    context = get_retrieved_context(request.query)
    response_text = generate_dawah_response(request.query, context['context_text'], mode=request.mode)
    
    return {
        "query": request.query,
        "mode": request.mode,
        "response": response_text,
        "video_clips": context.get('video_clips', []),
        "context_text": context.get('context_text', '')
    }

@app.get("/api/health")
def health_check():
    return {"status": "ok", "model": "deepseek-r1:14b"}

# Serve Frontend static assets
frontend_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'frontend'))
if os.path.exists(frontend_dir):
    app.mount("/", StaticFiles(directory=frontend_dir, html=True), name="frontend")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
