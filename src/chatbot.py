import os
import json
from dotenv import load_dotenv
from openai import OpenAI
from tools import get_summary_by_title, book_summaries_dict
from profanity_filter import is_offensive
from text_to_speech import tts_to_file, play_audio
from speech_to_text import get_voice_input

load_dotenv(dotenv_path="config.env", override=True)
api_key = os.getenv("OPENAI_API_KEY")
if not api_key or not api_key.startswith("sk-"):
    raise RuntimeError("OPENAI_API_KEY missing or invalid in config.env")

client = OpenAI()

tool_definition = [
    {
        "type": "function",
        "function": {
            "name": "get_summary_by_title",
            "description": "Returns the full summary for a book, based on its exact title.",
            "parameters": {
                "type": "object",
                "properties": {
                    "title": {
                        "type": "string",
                        "description": "Exact book title (example: '1984', 'The Hobbit')"
                    }
                },
                "required": ["title"]
            }
        }
    }
]

ALLOWED_TITLES = list(book_summaries_dict.keys())
ALLOWED_TITLES_STR = ", ".join(f"'{t}'" for t in ALLOWED_TITLES)

SYSTEM_INSTRUCTIONS = (
    "You are a helpful librarian assistant.\n"
    "You MUST recommend exactly ONE book strictly from the provided catalog, "
    "then CALL the function tool get_summary_by_title with that exact title.\n"
    f"Catalog titles: {ALLOWED_TITLES_STR}\n"
    "Never recommend books outside this catalog. If the user asks for something broader, "
    "map their request to the closest title in the catalog, then call the tool."
)


def try_fallback_extract_title(text: str):
    """If the model didn’t call the tool, try to match any allowed title in its text."""
    if not text:
        return None
    text_low = text.lower()
    for t in ALLOWED_TITLES:
        if t.lower() in text_low:
            return t
    return None


def run_chat_with_tools():
    print("Smart Librarian is running. Ask about a book or a topic (example: 'I want a book about war and magic'):")
    mode = input("Choose mode (text/voice): ").strip().lower()
    if mode == "voice":
        user_query = get_voice_input()
        print("You said:", user_query)
    else:
        user_query = input("> ").strip()

    if is_offensive(user_query):
        print("\nPlease keep it respectful. I can recommend books when the request is polite.")
        return

    messages = [
        {"role": "system", "content": SYSTEM_INSTRUCTIONS},
        {"role": "user", "content": user_query},
    ]

    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        tools=tool_definition,
        tool_choice="auto",
        temperature=0.3,
    )
    msg = resp.choices[0].message

    if msg.tool_calls:
        for tc in msg.tool_calls:
            if tc.type == "function" and tc.function.name == "get_summary_by_title":
                try:
                    args = json.loads(tc.function.arguments or "{}")
                except json.JSONDecodeError:
                    args = {}
                title = args.get("title")
                if not title:
                    break
                summary = get_summary_by_title(title)
                if msg.content:
                    print("\nRecommendation:\n" + msg.content.strip())
                print(f"\n{title} – Detailed summary:\n{summary}")

                want_audio = input("\nSave audio for recommendation + summary? (y/N): ").strip().lower()
                if want_audio == "y":
                    spoken = f"Recommendation: {(msg.content or '').strip()}\nSummary of {title}: {summary}"
                    safe_title = title.replace(" ", "_")
                    out_path = tts_to_file(spoken, filepath=f"output/{safe_title}.mp3", voice="alloy")
                    print(f"Saved: {out_path}")
                    if input("Play now? (y/N): ").strip().lower() == "y":
                        play_audio(out_path)
                return

    messages.append(
        {"role": "assistant", "content": (msg.content or "").strip(), "tool_calls": msg.tool_calls}
    )
    messages.append(
        {"role": "system", "content": "Reminder: pick EXACTLY one title from the catalog and CALL the tool."}
    )
    resp2 = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        tools=tool_definition,
        tool_choice="auto",
        temperature=0.2,
    )
    msg2 = resp2.choices[0].message

    if msg2.tool_calls:
        for tc in msg2.tool_calls:
            if tc.type == "function" and tc.function.name == "get_summary_by_title":
                try:
                    args = json.loads(tc.function.arguments or "{}")
                except json.JSONDecodeError:
                    args = {}
                title = args.get("title")
                if title:
                    summary = get_summary_by_title(title)
                    if msg2.content:
                        print("\nRecommendation:\n" + msg2.content.strip())
                    print(f"\n{title} – Detailed summary:\n{summary}")

                    want_audio = input("\nSave audio for recommendation + summary? (y/N): ").strip().lower()
                    if want_audio == "y":
                        spoken = f"Recommendation: {(msg2.content or msg.content or '').strip()}\nSummary of {title}: {summary}"
                        safe_title = title.replace(" ", "_")
                        out_path = tts_to_file(spoken, filepath=f"output/{safe_title}.mp3", voice="alloy")
                        print(f"Saved: {out_path}")
                        if input("Play now? (y/N): ").strip().lower() == "y":
                            play_audio(out_path)
                    return

    picked = try_fallback_extract_title((msg2.content or "") + "\n" + (msg.content or ""))
    if picked:
        summary = get_summary_by_title(picked)
        print("\nRecommendation:\n" + (msg2.content or msg.content or ""))
        print(f"\n{picked} – Detailed summary:\n{summary}")
    else:
        print("\nRecommendation:\n" + (msg2.content or msg.content or "").strip())


if __name__ == "__main__":
    run_chat_with_tools()
