# Revaas AI — AI-Powered Hotel Receptionist

Revaas AI is an experimental AI-powered hotel receptionist designed to help guests get information about a hotel through natural language conversations.

The project combines a local large language model, hotel-specific knowledge, a Python backend, and a Next.js frontend to explore how AI can improve hotel guest experiences.

## Features

- **AI Hotel Receptionist:** Answers guest questions about hotel facilities, rooms, dining, activities, and policies.
- **Hotel Knowledge Base:** Uses hotel-specific Markdown files as its information source.
- **Local LLM:** Runs locally using Ollama and Llama 3.2.
- **FastAPI Backend:** Exposes an API for sending messages to the AI assistant.
- **Video Generation:** Experimental module for generating hotel promotional videos.
- **Web Interface:** Next.js-based frontend.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | AI assistant and backend logic |
| Ollama | Local LLM runtime |
| Llama 3.2 (3B) | Language model |
| FastAPI | Backend API |
| Next.js | Frontend |
| TypeScript | Frontend development |
| Faster-Whisper | Speech recognition experiments |

## Project Structure

```text
revaas-ai/
├── ai/
│   ├── knowledge/       # Hotel knowledge files
│   ├── chat.py          # Terminal-based AI receptionist
│   ├── api.py           # FastAPI chat backend
│   ├── video_api.py     # Video generation API
│   └── video/
│       ├── generator.py
│       ├── renderer.py
│       ├── scenes.py
│       ├── script.py
│       ├── voice.py
│       └── output/
├── media/
│   └── revaas/          # Hotel media assets
├── src/
│   └── app/             # Next.js application
├── voice_test.py        # Voice and microphone experiments
├── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites

Install the following:

- Python 3.12+
- Node.js and npm
- Ollama
- Git

### 1. Clone the repository

```bash
git clone https://github.com/Cubical0/revaas-ai.git
cd revaas-ai
```

### 2. Set up Python

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Set up Ollama

Install Ollama from [ollama.com](https://ollama.com).

Download the model:

```bash
ollama pull llama3.2:3b
```

Ollama should be running locally before starting the assistant.

### 4. Run the AI receptionist

```bash
python ai/chat.py
```

### 5. Run the FastAPI backend

```bash
uvicorn ai.api:app --reload --host 127.0.0.1 --port 8000
```

Open the interactive API documentation:

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

### 6. Run the Next.js frontend

Install frontend dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Open [http://localhost:3000](http://localhost:3000).

## How It Works

1. A guest sends a question through the chat interface.
2. The Python backend loads the hotel's knowledge base.
3. The question and hotel context are sent to the locally running Llama 3.2 model through Ollama.
4. The model generates a response based on the available hotel information.
5. The response is returned to the frontend.

The assistant is designed to avoid inventing hotel details when the required information is not available in its knowledge base.

## Current Status

This project is under active development. It is currently an experimental local prototype, with ongoing work on conversational AI, voice interaction, and hotel-specific automation.

## Future Improvements

- Real-time voice conversations
- Speech-to-text and text-to-speech integration
- Multilingual guest support
- Hotel booking and reservation integration
- Persistent conversation history
- Improved guest-facing interface

## Author

**Cubical0**

GitHub: [github.com/Cubical0](https://github.com/Cubical0)

---

*Built to explore practical applications of AI in the hospitality industry.*