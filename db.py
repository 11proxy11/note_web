from datetime import datetime

from sqlalchemy import create_engine, Column, Integer, String, Boolean, DateTime, or_
from sqlalchemy.orm import sessionmaker, declarative_base

Base = declarative_base()

engine = create_engine("sqlite:///note.db")
Session = sessionmaker(bind=engine)
session = Session()


class Note(Base):
    __tablename__ = "notes"
    id = Column(Integer, primary_key=True)
    title = Column(String)
    content = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow,onupdate=datetime.utcnow)
    is_archived = Column(Boolean, default=False)


def create_note(title, content):
    note = Note()
    note.title = title
    note.content = content
    session.add(note)
    session.commit()
    return True


def get_note():
    note = session.query(Note).all()
    return note


def get_note_id(id):
    note = session.query(Note).filter_by(id=id).first()
    if note is None:
        return False
    return note

def delete_note(id):
    note = session.query(Note).filter_by(id = id).first()
    if note is None:
        return False
    session.delete(note)
    session.commit()
    return True

def update_note(id, title, content):
    note = session.query(Note).filter_by(id = id).first()
    if note is None:
        return False
    note.title = title
    note.content = content
    session.commit()
    return True


def get_note_word(word):
    note = session.query(Note).filter(
        or_(
        Note.title.ilike(f"%{word}%"),
        Note.content.ilike(f"%{word}%"),
        )
    ).all()
    if note is None:
        return False
    return note

Base.metadata.create_all(engine)