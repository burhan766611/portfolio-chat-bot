from pydantic import BaseModel

class ChatRequest(BaseModel):
    message: str

class ResumeUpload(BaseModel):
    resume_text: str


