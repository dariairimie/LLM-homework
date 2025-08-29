# Features

- Semantic search with OpenAI embeddings stored in ChromaDB
- Chatbot (CLI) using GPT (gpt-4o-mini)
- Tool get_summary_by_title to fetch detailed book summaries from a local dictionary
- Catalog of 12 books in data/book_summaries.md
- Profanity filter: detects offensive language and blocks the request politely
- Text-to-Speech: after showing a recommendation and detailed summary, the chatbot can save the text as an MP3 file and optionally play it
- Speech-to-Text: you can choose to speak your question by holding the Space bar. When you release it, the audio is transcribed into text and sent to the chatbot

# Setup

(PowerShell)
py -m venv .venv
.\.venv\Scripts\Activate.ps1   
py -m pip install -r requirements.txt

Extra dependencies for voice mode:
py -m pip install sounddevice numpy keyboard

Add API key in config.env

# Run

Build the index: 
py src/chroma_openai.py

Start the chatbot:
py src/chatbot.py

When prompted: "Ask about a book or a topic (example: I want a book about history)"
Choose mode (text/voice): 
- Choose text to type your query
- Choose voice to speak your query (hold Space to record, release to stop)

After the summary, you can choose:
y → save audio as an MP3 (in output/)
y again → play the file with your default player