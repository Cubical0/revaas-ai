from pathlib import Path
from ollama import chat




# --------------------------------
# LOAD HOTEL KNOWLEDGE
# --------------------------------

KNOWLEDGE_DIR = Path(__file__).parent / "knowledge"

hotel_context = ""

for file in KNOWLEDGE_DIR.glob("*.md"):
    hotel_context += f"\n\n--- {file.name} ---\n"
    hotel_context += file.read_text(encoding="utf-8")


# --------------------------------
# CONVERSATION
# --------------------------------

messages = [
    {
        "role": "system",
        "content": f"""
You are a friendly and professional AI receptionist for Revaas.

You are having a conversation with a hotel guest.

Your responsibilities include helping guests with:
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
    }
]

# --------------------------------
# START CHAT
# --------------------------------

print()
print("🤖 Revaas AI Receptionist")
print("--------------------------------")
print("Type 'exit' or 'quit' to end the conversation.")
print()


while True:

    # --------------------------------
    # GET USER INPUT
    # --------------------------------

    user_input = input("👤 You: ").strip()

    if not user_input:
        continue


    # --------------------------------
    # EXIT
    # --------------------------------

    if user_input.lower() in [
        "exit",
        "quit",
        "bye",
        "goodbye",
    ]:
        print()
        print("🤖 Revaas: Goodbye! Have a wonderful day.")
        break


    # --------------------------------
    # ADD USER MESSAGE
    # --------------------------------

    messages.append({
        "role": "user",
        "content": user_input,
    })


    # --------------------------------
    # ASK LLAMA
    # --------------------------------

    print()
    print("🤖 Thinking...")

    response = chat(
        model="llama3.2:3b",
        messages=messages,
    )


    # --------------------------------
    # GET AI RESPONSE
    # --------------------------------

    answer = response["message"]["content"]


    # --------------------------------
    # SAVE AI RESPONSE
    # --------------------------------

    messages.append({
        "role": "assistant",
        "content": answer,
    })


    # --------------------------------
    # DISPLAY RESPONSE
    # --------------------------------

    print()
    print("🤖 Revaas:")
    print(answer)
    print()