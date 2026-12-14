
import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(
    title="VidoMagic AI Backend",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://waqad9075.github.io"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "Authorization"],
)

class SceneRequest(BaseModel):
    project_name: str = Field(min_length=1, max_length=150)
    scene_prompt: str = Field(min_length=5, max_length=10000)
    quality: str = "4K"
    aspect_ratio: str = "16:9"

@app.get("/")
def home():
    return {
        "app": "VidoMagic AI",
        "status": "Backend online",
        "version": "1.0.0"
    }

@app.get("/api/config")
def config():
    connected = bool(os.getenv("VIDEO_API_KEY"))
    return {
        "video_quality": "4K",
        "aspect_ratio": "16:9",
        "generation_mode": "scene_by_scene",
        "provider_connected": connected,
        "status": "provider_ready" if connected else "provider_not_connected"
    }

@app.post("/api/video/jobs")
def create_video_job(request: SceneRequest):
    if request.quality != "4K":
        raise HTTPException(status_code=400, detail="Only 4K is configured.")

    if request.aspect_ratio != "16:9":
        raise HTTPException(status_code=400, detail="Only 16:9 is configured.")

    if not os.getenv("VIDEO_API_KEY"):
        raise HTTPException(
            status_code=503,
            detail="Video provider is not connected yet."
        )

    raise HTTPException(
        status_code=501,
        detail="Provider adapter is not implemented yet."
    )
  
