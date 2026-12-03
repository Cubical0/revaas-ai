from pathlib import Path
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from pydantic import BaseModel
from ollama import chat


# --------------------------------
# APP
# --------------------------------

app = FastAPI(
    title="Revaas AI",
    description="AI receptionist for Revaas",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# --------------------------------
# LOAD HOTEL KNOWLEDGE
# --------------------------------

KNOWLEDGE_DIR = Path(__file__).parent / "knowledge"

hotel_context = ""

for file in KNOWLEDGE_DIR.glob("*.md"):
    hotel_context += f"\n\n--- {file.name} ---\n"
    hotel_context += file.read_text(encoding="utf-8")


# --------------------------------
# SYSTEM PROMPT
# --------------------------------

SYSTEM_PROMPT = f"""
You are a friendly and professional AI receptionist for Revaas.

You are having a conversation with a hotel guest.

You help guests with:

- Hotel information
- Rooms
- Amenities
- Dining
- Activities and experiences
- Check-in and check-out
- Hotel policies
- General guest questions

HOTEL KNOWLEDGE:

{hotel_context}

IMPORTANT RULES:

1. ONLY use information explicitly provided in HOTEL KNOWLEDGE.

2. HOTEL KNOWLEDGE is the only source of truth about Revaas.

3. If the requested information is not in HOTEL KNOWLEDGE,
say:

"I don't have that information available yet."

4. NEVER guess or invent hotel information.

5. NEVER claim that something exists at Revaas unless it
is explicitly mentioned in HOTEL KNOWLEDGE.

6. NEVER claim that you contacted, checked with, or will
contact hotel staff.

7. NEVER claim to have performed an action unless the
application actually performed that action.

8. Keep responses short and conversational.

9. Always respond in English.
"""


# --------------------------------
# REQUEST / RESPONSE
# --------------------------------

class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    response: str


# --------------------------------
# CHAT ENDPOINT
# --------------------------------

@app.post("/chat", response_model=ChatResponse)
def chat_with_revaas(request: ChatRequest):

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT,
        },
        {
            "role": "user",
            "content": request.message,
        },
    ]

    response = chat(
        model="llama3.2:3b",
        messages=messages,
    )

    answer = response["message"]["content"]

    return {
        "response": answer
    }