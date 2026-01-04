# main.py
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello World! Welcome to TouristBusHub"}
@app.get("/admin")
def hello_admin():
    return {"messageHello, it's admin page"}
