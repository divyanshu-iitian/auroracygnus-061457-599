# main.py
from fastapi import FastAPI
from core.engine import ThreatEngine

app = FastAPI()
engine = ThreatEngine()

@app.post("/analyze/")
async def analyze_threats():
    try:
        result = engine.analyze_threats()
        return {"result": result}
    except Exception as e:
        return {"error": str(e)}, 500