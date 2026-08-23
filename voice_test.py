import subprocess
import sounddevice as sd
from scipy.io.wavfile import write
from faster_whisper import WhisperModel
from ollama import chat

SAMPLE_RATE = 16000
DURATION = 5

# Load Whisper once
whisper = WhisperModel(
    "base",
    device="cpu",
    compute_type="int8",
)

# Conversation memory
messages = [
    {
        "role": "system",
        "content": """
You are a friendly and professional hotel receptionist for Revaas.

IMPORTANT:
Always respond in English.

Keep your answers short and conversational.

You are having a voice conversation with a hotel guest.

Do not make up specific hotel information.
If you don't know something, say you don't know.

Always respond naturally as a receptionist.
""",
    }
]

print("🤖 Revaas receptionist is ready!")
print("Say 'goodbye' when you want to end the conversation.")
print()


while True:

    # -----------------------------
    # 1. LISTEN
    # -----------------------------

    print("🎙️ Listening...")

    audio = sd.rec(
        int(DURATION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="int16",
    )

    sd.wait()

    write("recording.wav", SAMPLE_RATE, audio)

    # -----------------------------
    # 2. SPEECH → TEXT
    # -----------------------------

    print("🧠 Transcribing...")

    segments, info = whisper.transcribe("recording.wav")

    text = " ".join(
        segment.text for segment in segments
    ).strip()

    if not text:
        print("❌ Didn't hear anything.")
        print()
        continue

    print()
    print("👤 You:")
    print(text)

    # -----------------------------
    # 3. EXIT
    # -----------------------------

    if text.lower() in ["goodbye", "bye", "exit", "quit"]:
        print("🤖 Revaas: Goodbye! Have a wonderful day.")
        subprocess.run([
            "say",
            "Goodbye! Have a wonderful day."
        ])
        break

    # -----------------------------
    # 4. SEND TO LLAMA
    # -----------------------------

    messages.append({
        "role": "user",
        "content": text,
    })

    print()
    print("🤖 Thinking...")

    response = chat(
        model="llama3.2:3b",
        messages=messages,
    )

    answer = response["message"]["content"]

    # Save AI response to conversation history
    messages.append({
        "role": "assistant",
        "content": answer,
    })

    # -----------------------------
    # 5. AI RESPONSE
    # -----------------------------

    print()
    print("🤖 Revaas:")
    print(answer)

    # -----------------------------
    # 6. TEXT → SPEECH
    # -----------------------------

    print()
    print("🔊 Revaas is speaking...")

    subprocess.run([
        "say",
        answer,
    ])

    print()