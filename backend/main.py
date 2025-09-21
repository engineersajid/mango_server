from fastapi import FastAPI

app = FastAPI()

notes = []

@app.get("/")
def home():
    return {"message": "Hello, API is working!"}

@app.get("/notes")
def get_notes():
    return {"all_notes": notes}

@app.post("/notes")
def add_note(note: dict):
    notes.append(note)
    return {"msg": "Note added!", "notes": notes}
