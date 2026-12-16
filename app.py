
from fastapi import FastAPI

app = FastAPI()

def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

@app.get("/")
def home():
    return {"message": "MLOps CD Pipeline Updated!"}

@app.get("/add")
def addition(a: int, b: int):
    return {"result": add(a, b)}

@app.get("/multiply")
def multiplication(a: int, b: int):
    return {"result": multiply(a, b)}
