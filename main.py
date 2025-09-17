from fastapi import FastAPI
from ai import core

app = FastAPI()


@app.get("/ping")
def read_root():
    return {"status": "ok"}

@app.get("/test")
def test():
    core.run_weather_agent()
    return {"status": "ok"}
