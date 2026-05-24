import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from db import get_note, get_note_id, create_note, delete_note, update_note, get_note_word

app = FastAPI()


class Tasks_create(BaseModel):
    title: str
    description: str

class Tasks_read(BaseModel):
    id: int
    title: str
    description: str
    created_at: str
    updated_at: str
    is_archived: bool

    class Config:
        from_attributes = True



@app.post("/notes")
def create_note_api(note: Tasks_create):
    create_note(note.title, note.description)
    return { "id": "norm" }

@app.get("/notes")
def read_notes_api():
    result = get_note()
    return result

@app.get("/notes/{id}")
def read_note_api(id: int):
    result = get_note_id(id)
    if result is None:
        raise HTTPException(status_code=404, detail="Note not found")
    return result


@app.get("/notes/by-word/{word}")
def read_note_word(word: str):
    note = get_note_word(word)
    return note


@app.put("/notes/{id}")
def update_note_api(id: int, note: Tasks_create):
    bol = update_note(id, note.title, note.description)
    if bol is False:
        raise HTTPException(status_code=404, detail="Note not found")
    return {"update_task": get_note_id(id)}


@app.delete("/notes/{id}")
def delete_note_api(id: int):
    bol = delete_note(id)
    if bol is False:
        raise HTTPException(status_code=404, detail="Note not found")
    return {"delete_task": get_note_id(id)}



if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)