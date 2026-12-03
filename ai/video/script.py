from pathlib import Path
from ollama import chat
import json


# --------------------------------
# PATHS
# --------------------------------

BASE_DIR = Path(__file__).resolve().parents[2]

KNOWLEDGE_DIR = BASE_DIR / "ai" / "knowledge"
MEDIA_DIR = BASE_DIR / "media" / "revaas"


# --------------------------------
# CONFIG
# --------------------------------

VIDEO_DURATION = 30
SCENE_COUNT = 4


# --------------------------------
# LOAD HOTEL KNOWLEDGE
# --------------------------------

def load_hotel_knowledge():

    hotel_context = ""

    for file in sorted(KNOWLEDGE_DIR.glob("*.md")):

        hotel_context += f"\n\n--- {file.name} ---\n"

        hotel_context += file.read_text(
            encoding="utf-8"
        )

    return hotel_context


# --------------------------------
# LOAD MEDIA
# --------------------------------

def load_media():

    supported_extensions = {
        ".png",
        ".jpg",
        ".jpeg",
        ".webp",
    }

    files = []

    for file in sorted(MEDIA_DIR.iterdir()):

        if (
            file.is_file()
            and file.suffix.lower() in supported_extensions
        ):
            files.append(file)

    return files


# --------------------------------
# GENERATE NARRATION
# --------------------------------

def generate_narration(hotel_knowledge, media_files):

    media_names = [
        file.name
        for file in media_files
    ]

    media_list = "\n".join(
        f"- {name}"
        for name in media_names
    )

    prompt = f"""
You are writing narration for a short promotional
video for Revaas Lake View Boutique Hotel in Udaipur.

The video contains exactly 4 scenes.

The available images are:

{media_list}

Write one short narration and one short
on-screen text for each image.

IMPORTANT:

Use ONLY information from HOTEL KNOWLEDGE.

Never invent hotel information.

Do not invent image filenames.

Do not create additional scenes.

Do not create audio filenames.

Do not create image filenames.

Do not include duration.

Do not include titles.

Return ONLY this JSON structure:

{{
    "scenes": [
        {{
            "narration": "short narration",
            "on_screen_text": "short text"
        }},
        {{
            "narration": "short narration",
            "on_screen_text": "short text"
        }},
        {{
            "narration": "short narration",
            "on_screen_text": "short text"
        }},
        {{
            "narration": "short narration",
            "on_screen_text": "short text"
        }}
    ]
}}

HOTEL KNOWLEDGE:

{hotel_knowledge}
"""

    response = chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    answer = response["message"]["content"].strip()

    # Remove markdown fences if model adds them
    if answer.startswith("```"):

        answer = answer.replace(
            "```json",
            "",
        )

        answer = answer.replace(
            "```",
            "",
        )

        answer = answer.strip()

    try:

        result = json.loads(answer)

    except json.JSONDecodeError:

        print()
        print("❌ Invalid JSON returned by Llama:")
        print(answer)

        raise

    scenes = result.get("scenes")

    if not scenes:

        raise ValueError(
            "Llama did not return scenes."
        )

    if len(scenes) != SCENE_COUNT:

        raise ValueError(
            f"Expected {SCENE_COUNT} scenes, "
            f"got {len(scenes)}"
        )

    return scenes


# --------------------------------
# BUILD FINAL SCRIPT
# --------------------------------

def generate_script():

    print()
    print("📸 Loading Revaas media...")

    media_files = load_media()

    if len(media_files) < SCENE_COUNT:

        raise ValueError(
            f"Need at least {SCENE_COUNT} images. "
            f"Found {len(media_files)}."
        )

    # Take exactly 4 images
    media_files = media_files[:SCENE_COUNT]

    for file in media_files:

        print(f"   • {file.name}")

    # --------------------------------
    # LOAD KNOWLEDGE
    # --------------------------------

    hotel_knowledge = load_hotel_knowledge()

    # --------------------------------
    # ASK LLAMA
    # --------------------------------

    print()
    print("🧠 Generating narration...")

    narration_scenes = generate_narration(
        hotel_knowledge,
        media_files,
    )

    # --------------------------------
    # CREATE SCENE DURATIONS
    # --------------------------------

    scene_duration = VIDEO_DURATION / SCENE_COUNT

    scenes = []

    for index, media_file in enumerate(media_files):

        ai_scene = narration_scenes[index]

        scenes.append({

            "asset": media_file.name,

            "duration": scene_duration,

            "narration": ai_scene.get(
                "narration",
                "",
            ),

            "on_screen_text": ai_scene.get(
                "on_screen_text",
                "",
            ),
        })

    # --------------------------------
    # FINAL SCRIPT
    # --------------------------------

    script = {

        "title": "Experience Revaas",

        "duration": VIDEO_DURATION,

        "scenes": scenes,
    }

    return script


# --------------------------------
# RUN
# --------------------------------

if __name__ == "__main__":

    print()
    print("🎬 Revaas Video Script Generator")
    print("--------------------------------")

    script = generate_script()

    print()
    print("✅ Script generated")

    print()

    print(
        json.dumps(
            script,
            indent=2,
            ensure_ascii=False,
        )
    )

    print()

    print(
        f"🎥 Total duration: "
        f"{script['duration']} seconds"
    )

    print(
        f"🎬 Scenes: "
        f"{len(script['scenes'])}"
    )