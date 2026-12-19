"""Ascent Labs - Task 8 (Bonus): AI chatbot with conversation history.

Set GEMINI_API_KEY in your environment or in the project's .env file.
The API key stays on your computer and is never printed by this program.
"""

import json
import os
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

TIMEOUT = 45
MAX_HISTORY_MESSAGES = 20


def load_local_env():
    """Read simple KEY=VALUE lines from a nearby .env file if present."""
    candidates = [Path(__file__).resolve().parent / ".env", Path(__file__).resolve().parent.parent / ".env"]
    for env_file in candidates:
        if not env_file.is_file():
            continue
        for line in env_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            if key and value and key not in os.environ:
                os.environ[key] = value


def build_contents(history):
    """Convert chat history into the Gemini generateContent request format."""
    contents = []
    for message in history[-MAX_HISTORY_MESSAGES:]:
        role = message.get("role")
        text = message.get("text")
        if role in {"user", "model"} and isinstance(text, str) and text.strip():
            contents.append({"role": role, "parts": [{"text": text.strip()}]})
    return contents


def request_gemini(history, api_key=None):
    """Send conversation history and return the model's reply text."""
    key = api_key or os.environ.get("GEMINI_API_KEY", "").strip()
    if not key:
        raise RuntimeError(
            "GEMINI_API_KEY is not set. Add your key to the project's .env file "
            "or set it in PowerShell before running this program."
        )

    contents = build_contents(history)
    if not contents or contents[-1]["role"] != "user":
        raise ValueError("Add a user message before requesting a reply.")

    payload = {
        "contents": contents,
        "generationConfig": {"temperature": 0.7, "maxOutputTokens": 900},
    }
    model = os.environ.get("GEMINI_MODEL", "gemini-flash-latest").strip()
    api_url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    request = Request(
        api_url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": key,
            "User-Agent": "AscentLabsTask8/1.0",
        },
        method="POST",
    )

    try:
        with urlopen(request, timeout=TIMEOUT) as response:
            data = json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        details = error.read().decode("utf-8", errors="replace")
        try:
            message = json.loads(details).get("error", {}).get("message", "API request failed")
        except json.JSONDecodeError:
            message = f"HTTP {error.code}: API request failed"
        raise RuntimeError(f"Gemini API error ({error.code}): {message}") from None
    except URLError as error:
        raise RuntimeError(f"Could not connect to Gemini: {error.reason}") from None
    except TimeoutError:
        raise RuntimeError("The request timed out. Please try again.") from None
    except json.JSONDecodeError:
        raise RuntimeError("The AI service returned an unreadable response.") from None

    candidates = data.get("candidates") or []
    if not candidates:
        feedback = data.get("promptFeedback", {}).get("blockReason")
        if feedback:
            raise RuntimeError(f"The request was blocked by the AI safety system ({feedback}).")
        raise RuntimeError("The AI service did not return a response. Try a different question.")

    parts = candidates[0].get("content", {}).get("parts", [])
    answer = "\n".join(part.get("text", "") for part in parts if part.get("text"))
    if not answer.strip():
        raise RuntimeError("The AI service returned an empty answer. Please try again.")
    return answer.strip()


def main():
    load_local_env()
    if not os.environ.get("GEMINI_API_KEY", "").strip():
        print("AI CHATBOT - Ascent Labs Task 8")
        print("\nNo API key found. To enable real AI replies:")
        print("1. Create a Gemini API key in Google AI Studio.")
        print("2. Add GEMINI_API_KEY=your_key to the project .env file.")
        print("3. Run this program again.")
        print("\nThe API key may be subject to provider usage limits or charges.")
        return

    history = []
    print("=" * 52)
    print("             YOUR FIRST AI BOT")
    print("=" * 52)
    print("Chat with Gemini. Type /clear to clear the conversation,")
    print("/help for commands, or exit to close the chatbot.\n")

    while True:
        prompt = input("You: ").strip()
        if not prompt:
            continue
        command = prompt.casefold()

        if command in {"exit", "quit"}:
            print("Bot: See you next time!")
            break
        if command == "/help":
            print("Bot: Keep chatting to build context. Use /clear to start fresh, or exit to close.\n")
            continue
        if command == "/clear":
            history.clear()
            print("Bot: Conversation cleared. What would you like to talk about?\n")
            continue

        history.append({"role": "user", "text": prompt})
        try:
            answer = request_gemini(history)
            history.append({"role": "model", "text": answer})
            if len(history) > MAX_HISTORY_MESSAGES:
                history[:] = history[-MAX_HISTORY_MESSAGES:]
            print(f"\nBot: {answer}\n")
        except (RuntimeError, ValueError) as error:
            history.pop()
            print(f"\nBot: {error}\n")


if __name__ == "__main__":
    main()
