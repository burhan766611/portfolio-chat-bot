from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from config.db import Base, engine, SessionLocal
from models.resume import ResumeChunk
from schemas.resume import ChatRequest, ResumeUpload
from services.rag import chunk_text, retrieve_top_chunks
from services.openrouter import get_embedding, ask_llm
from services.initialize_resume import initialize_resume

Base.metadata.create_all(bind=engine)

app = FastAPI()

origins = [
    "http://localhost:3000",    # React default
    "http://localhost:5173",    # Vite default
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,            # Allow specific origins
    allow_credentials=True,
    allow_methods=["*"],              # Allow all methods (GET, POST, etc.)
    allow_headers=["*"],              # Allow all headers
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.on_event("startup")
def startup_event():
    initialize_resume()

@app.get("/")
def data():
    return {"message":"Hii"}


@app.post("/upload-resume")
def upload_resume(data: ResumeUpload, db: Session = Depends(get_db)):

    chunks = chunk_text(data.resume_text)

    for chunk in chunks:
        embedding = get_embedding(chunk)

        db_chunk = ResumeChunk(
            content=chunk,
            embedding=embedding
        )

        db.add(db_chunk)

    db.commit()

    return {"message": "Resume uploaded and processed successfully."}


@app.post("/chat")
def chat(data: ChatRequest, db: Session = Depends(get_db)):

    question_embedding = get_embedding(data.message)

    db_chunks = db.query(ResumeChunk).all()

    top_chunks = retrieve_top_chunks(question_embedding, db_chunks)

    context = "\n\n".join([chunk.content for chunk in top_chunks])

    answer = ask_llm(context, data.message)

    return {"response": answer}