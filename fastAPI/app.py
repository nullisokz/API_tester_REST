from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Person(BaseModel):
    name: str
    age: int

@app.get("/ping")
async def ping():
    return {"message": "pong"}

@app.post("/greet")
async def greet(person: Person):
    return {"greeting": f"Hej {person.name}, du är {person.age} år gammal"}