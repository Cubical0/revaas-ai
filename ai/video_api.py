from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

from ai.video.renderer import render_video
from ai.video.script import generate_script

# --------------------------------
# APP
# --------------------------------

app = FastAPI(
    title="Revaas AI API"
)


# --------------------------------
# CORS
# --------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------
# PATHS
# --------------------------------

BASE_DIR = Path(__file__).resolve().parents[1]

OUTPUT_FILE = (
    BASE_DIR
    / "ai"
    / "video"
    / "output"
    / "revaas.mp4"
)


# --------------------------------
# HEALTH CHECK
# --------------------------------

@app.get("/")
def root():

    return {
        "message": "Revaas AI API is running"
    }


# --------------------------------
# GET VIDEO
# --------------------------------

@app.get("/video")
def get_video():

    if not OUTPUT_FILE.exists():

        return {
            "error": "Video has not been generated yet."
        }

    return FileResponse(
        OUTPUT_FILE,
        media_type="video/mp4",
        filename="revaas.mp4",
    )


# --------------------------------
# GENERATE VIDEO
# --------------------------------

@app.post("/video/generate")
def generate_video():

    print()
    print("🎬 Starting Revaas video generation...")

    script = generate_script()

    output_file = render_video(script)

    return {
        "success": True,
        "message": "Video generated successfully",
        "video_url": "/video",
        "file": str(output_file),
    }