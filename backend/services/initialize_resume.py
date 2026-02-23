from config.db import SessionLocal
from models.resume import ResumeChunk, ResumeSection
from resume import RESUME_DATA
from services.rag import chunk_text
from services.openrouter import get_embedding



def initialize_resume():
    db = SessionLocal()

    # Prevent duplicate insertion
    existing = db.query(ResumeSection).first()
    if existing:
        print("Resume already initialized.")
        db.close()
        return

    print("Initializing resume...")

    for section_name, content in RESUME_DATA.items():
        # Insert section
        section = ResumeSection(
            section_name=section_name,
            content=content
        )
        db.add(section)
        db.commit()
        db.refresh(section)

        # Chunk the section
        chunks = chunk_text(content)

        # Store chunks with embeddings
        for chunk in chunks:
            embedding = get_embedding(chunk)

            resume_chunk = ResumeChunk(
                section_id=section.id,
                content=chunk,
                embedding=embedding
            )

            db.add(resume_chunk)

        db.commit()

    db.close()
    print("Resume initialized successfully.")