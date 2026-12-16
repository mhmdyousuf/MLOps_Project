
from fastapi import FastAPI
import time

app = FastAPI()

def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

@app.get("/")
def home():
    start_time = time.time()

    response = {"message": "MLOps CD Pipeline Updated!"}

    end_time = time.time()
    response_time = end_time - start_time

    print(f"Response Time: {response_time:.4f} seconds")

    return response

@app.get("/add")
def addition(a: int, b: int):
    try:
        result = add(a, b)
        return {"result": result}

    except Exception as e:
        print(f"API Error: {e}")
        return {"error": "Something went wrong"}

@app.get("/multiply")
def multiplication(a: int, b: int):
    return {"result": multiply(a, b)}
