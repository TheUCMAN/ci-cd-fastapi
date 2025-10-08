import asyncio
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/hello/{name}")
def hello(name: str):
    return {"message": f"Hi {name}, welcome to CI/CD FastAPI!"}

@app.get("/async-demo")
async def async_demo():
    await asyncio.sleep(1)
    return {"message": "This was async!"}
