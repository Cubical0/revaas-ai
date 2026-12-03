from pathlib import Path
import json
import subprocess
import tempfile
import shutil

from ai.video.script import generate_script

# --------------------------------
# PATHS
# --------------------------------

BASE_DIR = Path(__file__).resolve().parents[2]

MEDIA_DIR = BASE_DIR / "media" / "revaas"
OUTPUT_DIR = BASE_DIR / "ai" / "video" / "output"

OUTPUT_FILE = OUTPUT_DIR / "revaas.mp4"


# --------------------------------
# CONFIG
# --------------------------------

WIDTH = 1920
HEIGHT = 1080
FPS = 30


# --------------------------------
# CHECK FFMPEG
# --------------------------------

def check_ffmpeg():

    result = subprocess.run(
        ["ffmpeg", "-version"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    if result.returncode != 0:

        raise RuntimeError(
            "FFmpeg is not installed or not available."
        )


# --------------------------------
# CREATE SCENE
# --------------------------------

def create_scene(
    image_path,
    duration,
    output_path,
):
    """
    Create a single animated scene.

    The image slowly zooms in while
    moving slightly horizontally.
    """

    duration = float(duration)

    frames = int(duration * FPS)

    # --------------------------------
    # ZOOM / PAN
    # --------------------------------

    filter_complex = (
        f"scale={WIDTH}:{HEIGHT}:"
        f"force_original_aspect_ratio=increase,"
        f"crop={WIDTH}:{HEIGHT},"
        f"zoompan="
        f"z='min(zoom+0.0008,1.12)':"
        f"x='iw/2-(iw/zoom/2)':"
        f"y='ih/2-(ih/zoom/2)':"
        f"d={frames}:"
        f"s={WIDTH}x{HEIGHT}:"
        f"fps={FPS},"
        f"format=yuv420p"
    )

    command = [
        "ffmpeg",

        "-y",

        "-loop",
        "1",

        "-i",
        str(image_path),

        "-vf",
        filter_complex,

        "-t",
        str(duration),

        "-r",
        str(FPS),

        "-pix_fmt",
        "yuv420p",

        str(output_path),
    ]

    subprocess.run(
        command,
        check=True,
    )


# --------------------------------
# CREATE VIDEO
# --------------------------------

def render_video(script):

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    # --------------------------------
    # TEMP DIRECTORY
    # --------------------------------

    temp_dir = Path(
        tempfile.mkdtemp(
            prefix="revaas_video_"
        )
    )

    try:

        scene_files = []

        scenes = script["scenes"]

        print()
        print("🎬 Rendering scenes...")
        print()

        # --------------------------------
        # CREATE EACH SCENE
        # --------------------------------

        for index, scene in enumerate(scenes):

            asset = scene["asset"]

            duration = scene["duration"]

            image_path = MEDIA_DIR / asset

            if not image_path.exists():

                raise FileNotFoundError(
                    f"Media file not found: {image_path}"
                )

            scene_output = (
                temp_dir
                / f"scene_{index + 1}.mp4"
            )

            print(
                f"🎞️ Scene {index + 1}/{len(scenes)}"
            )

            print(
                f"   Asset: {asset}"
            )

            print(
                f"   Duration: {duration}s"
            )

            create_scene(
                image_path=image_path,
                duration=duration,
                output_path=scene_output,
            )

            scene_files.append(
                scene_output
            )

        # --------------------------------
        # CREATE CONCAT FILE
        # --------------------------------

        concat_file = (
            temp_dir / "concat.txt"
        )

        with concat_file.open(
            "w",
            encoding="utf-8",
        ) as file:

            for scene_file in scene_files:

                file.write(
                    f"file '{scene_file}'\n"
                )

        # --------------------------------
        # CONCAT SCENES
        # --------------------------------

        print()
        print("🔗 Combining scenes...")

        command = [
            "ffmpeg",

            "-y",

            "-f",
            "concat",

            "-safe",
            "0",

            "-i",
            str(concat_file),

            "-c",
            "copy",

            "-movflags",
            "+faststart",

            str(OUTPUT_FILE),
        ]

        subprocess.run(
            command,
            check=True,
        )

        # --------------------------------
        # SUCCESS
        # --------------------------------

        print()
        print("✅ Video generated!")
        print()

        print(
            f"📁 {OUTPUT_FILE}"
        )

        return OUTPUT_FILE

    finally:

        # --------------------------------
        # CLEAN TEMP FILES
        # --------------------------------

        shutil.rmtree(
            temp_dir,
            ignore_errors=True,
        )


# --------------------------------
# MAIN
# --------------------------------

if __name__ == "__main__":

    print()
    print("🎬 Revaas Video Renderer")
    print("--------------------------------")

    check_ffmpeg()

    # --------------------------------
    # GENERATE SCRIPT
    # --------------------------------

    print()
    print("🧠 Generating video script...")

    script = generate_script()

    # --------------------------------
    # SAVE SCRIPT
    # --------------------------------

    script_file = (
        OUTPUT_DIR / "script.json"
    )

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    with script_file.open(
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            script,
            file,
            indent=2,
            ensure_ascii=False,
        )

    print(
        f"📝 Script saved to {script_file}"
    )

    # --------------------------------
    # RENDER
    # --------------------------------

    render_video(script)