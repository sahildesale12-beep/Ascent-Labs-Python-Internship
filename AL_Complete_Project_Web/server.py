"""Local website server for the Ascent Labs eight-task project collection.

Uses only Python's standard library. The Gemini key is read from .env or
GEMINI_API_KEY and is kept on the local server, not sent to browser JavaScript.
"""

import json
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
WEB_DIR = ROOT / "website"
HOST = "127.0.0.1"
PORT = int(os.environ.get("PORT", "8000"))
TIMEOUT = 45
MAX_BODY = 100_000
MAX_MESSAGES = 20


def load_env_file():
    env_file = ROOT / ".env"
    if not env_file.is_file():
        return
    for line in env_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and value and key not in os.environ:
            os.environ[key] = value


def send_json(handler, status, data):
    payload = json.dumps(data, ensure_ascii=False).encode("utf-8")
    handler.send_response(status)
    handler.send_header("Content-Type", "application/json; charset=utf-8")
    handler.send_header("Content-Length", str(len(payload)))
    handler.send_header("Cache-Control", "no-store")
    handler.end_headers()
    handler.wfile.write(payload)


def clean_history(history):
    if not isinstance(history, list):
        raise ValueError("Chat history must be a list of messages.")
    contents = []
    for item in history[-MAX_MESSAGES:]:
        if not isinstance(item, dict):
            continue
        role = item.get("role")
        text = item.get("text")
        if role not in {"user", "model"} or not isinstance(text, str):
            continue
        text = text.strip()
        if text:
            contents.append({"role": role, "parts": [{"text": text[:8000]}]})
    if not contents or contents[-1]["role"] != "user":
        raise ValueError("Send a user message before requesting a reply.")
    return contents


def ask_gemini(history):
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not configured. Add it to the project's .env file and restart the server.")

    model = os.environ.get("GEMINI_MODEL", "gemini-flash-latest").strip()
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    body = {
        "contents": clean_history(history),
        "generationConfig": {"temperature": 0.7, "maxOutputTokens": 900},
    }
    request = Request(
        url,
        data=json.dumps(body).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": api_key,
            "User-Agent": "AscentLabsLocalWebsite/1.0",
        },
        method="POST",
    )

    try:
        with urlopen(request, timeout=TIMEOUT) as response:
            result = json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        try:
            details = json.loads(error.read().decode("utf-8", errors="replace"))
            message = details.get("error", {}).get("message", "The AI provider rejected the request.")
        except (json.JSONDecodeError, AttributeError):
            message = "The AI provider rejected the request. Check your model and API key."
        raise RuntimeError(f"Gemini API error ({error.code}): {message}") from None
    except URLError as error:
        raise RuntimeError(f"Could not connect to Gemini: {error.reason}") from None
    except TimeoutError:
        raise RuntimeError("The Gemini request timed out. Please try again.") from None
    except json.JSONDecodeError:
        raise RuntimeError("The AI provider returned invalid JSON.") from None

    candidates = result.get("candidates") or []
    if not candidates:
        reason = result.get("promptFeedback", {}).get("blockReason")
        if reason:
            raise RuntimeError(f"The request was blocked by the AI safety system ({reason}).")
        raise RuntimeError("No answer came back from the AI provider.")
    parts = candidates[0].get("content", {}).get("parts", [])
    answer = "\n".join(part.get("text", "") for part in parts if part.get("text"))
    if not answer.strip():
        raise RuntimeError("The AI provider returned an empty answer.")
    return answer.strip()


class AppHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB_DIR), **kwargs)

    def log_message(self, format_string, *args):
        # Keep normal requests readable without logging request bodies or keys.
        print(f"[{self.log_date_time_string()}] {format_string % args}")

    def do_GET(self):
        if self.path.split("?", 1)[0] == "/api/status":
            send_json(self, 200, {"configured": bool(os.environ.get("GEMINI_API_KEY", "").strip())})
            return
        if self.path == "/":
            self.path = "/index.html"
        super().do_GET()

    def do_POST(self):
        if self.path != "/api/chat":
            send_json(self, 404, {"error": "Endpoint not found."})
            return
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if size <= 0 or size > MAX_BODY:
                send_json(self, 413, {"error": "The chat request is empty or too large."})
                return
            body = json.loads(self.rfile.read(size).decode("utf-8"))
            reply = ask_gemini(body.get("history"))
            send_json(self, 200, {"reply": reply})
        except (ValueError, json.JSONDecodeError) as error:
            send_json(self, 400, {"error": str(error) or "Invalid request."})
        except RuntimeError as error:
            send_json(self, 502 if "Gemini API" in str(error) or "connect" in str(error).lower() else 503, {"error": str(error)})
        except Exception:
            send_json(self, 500, {"error": "The local server hit an unexpected error. Check the PowerShell window."})


def main():
    load_env_file()
    server = ThreadingHTTPServer((HOST, PORT), AppHandler)
    print("=" * 62)
    print("       ASCENT LABS - PYTHON INTERNSHIP PROJECTS")
    print("=" * 62)
    print(f"Website: http://{HOST}:{PORT}")
    if os.environ.get("GEMINI_API_KEY", "").strip():
        print("AI chatbot: Gemini API key found.")
    else:
        print("AI chatbot: not connected yet (the other seven tools are ready).")
        print("Add GEMINI_API_KEY to .env and restart to enable it.")
    print("Press Ctrl+C in this window to stop the website.\n")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nWebsite server stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
