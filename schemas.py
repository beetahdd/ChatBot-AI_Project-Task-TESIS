from pydantic import BaseModel

class ChatRequest(BaseModel):
    session_id: str = "default_session"
    pertanyaan: str

class ChatResponse(BaseModel):
    jawaban: str
