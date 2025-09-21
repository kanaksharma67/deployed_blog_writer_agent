from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import os


from .crew_client import run_crew_sync


app = FastAPI(title="EV Blog Writer API")


origins = [os.getenv("FRONTEND_ORIGIN", "http://localhost:8501")]
app.add_middleware(
CORSMiddleware,
allow_origins=origins,
allow_credentials=True,
allow_methods=["*"],
allow_headers=["*"],
)


class GenerateRequest(BaseModel):
    topic: str


class GenerateResponse(BaseModel):
    success: bool
output: str


@app.post("/generate", response_model=GenerateResponse)
def generate(req: GenerateRequest):
    if not req.topic or req.topic.strip() == "":
        raise HTTPException(status_code=400, detail="`topic` is required")
    try:
        res = run_crew_sync(req.topic)
        return {"success": True, "output": str(res)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"generation failed: {e}")