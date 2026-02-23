from sqlalchemy import Text, Integer, Column, String, ForeignKey
from sqlalchemy.dialects.sqlite import JSON
from config.db import Base

class ResumeSection(Base):
    __tablename__ = "resume_sections"

    id = Column(Integer, primary_key=True, index=True)
    section_name = Column(String, unique=True, index=True)
    content = Column(Text)

class ResumeChunk(Base):
    __tablename__ = "resume_chuncks"

    id = Column(Integer, primary_key=True, index=True)
    section_id = Column(Integer, ForeignKey('resume_sections.id'))
    content = Column(Text)
    embedding = Column(JSON)