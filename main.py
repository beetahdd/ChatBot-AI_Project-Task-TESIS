from fastapi import FastAPI
from schemas import ChatRequest, ChatResponse
import service

app = FastAPI(title="Chatbot LLM")

@app.post("/ingest")
async def ingest():
    return service.ingest_data()
    

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    jawaban = service.proses_chat(request.session_id, request.pertanyaan)
    return ChatResponse(jawaban=jawaban)
