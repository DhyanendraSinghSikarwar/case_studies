"""Talks to an AI model that runs on this computer through Ollama. Free, no account, no key.

Every answer is saved in saved_answers.jsonl, one per line. When the same question comes again, the saved answer is used,
so the project can be run and studied without installing the model.
Set AI_FRESH=1 to ignore the saved answers and ask the model again.
"""
import hashlib
import json
import os
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

URL = os.environ.get("AI_URL", "http://localhost:11434")
MODEL = os.environ.get("AI_MODEL", "qwen3:4b-instruct")
FRESH = os.environ.get("AI_FRESH") == "1"
SAVED = Path(__file__).resolve().parent.parent / "saved_answers.jsonl"
_answers = {}
_lock = threading.Lock()
if SAVED.exists():
    for line in SAVED.read_text(encoding="utf-8").splitlines():
        saved = json.loads(line)
        _answers[saved["key"]] = saved          # if a question was asked twice, the newest answer counts


def _post(path, body):
    request = urllib.request.Request(URL + path, json.dumps(body).encode(), {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=900) as reply:
            return json.load(reply)
    except urllib.error.URLError as problem:
        raise SystemExit(f"No saved answer for this question, and no model at {URL} ({problem}). "
                         f"Install Ollama, then run: ollama pull {MODEL}")


def ask(system, user, schema, max_tokens=200):
    """Ask one question. The answer always has the shape given in schema (a JSON schema)."""
    body = {
        "model": MODEL, "stream": False, "format": schema,
        "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
        "options": {"temperature": 0, "seed": 1, "num_predict": max_tokens, "num_ctx": 4096},
    }
    key = hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()[:20]
    if key in _answers and not FRESH:
        return _answers[key]

    start = time.time()
    reply = _post("/api/chat", body)
    text = reply["message"]["content"]
    try:
        answer = json.loads(text)
    except json.JSONDecodeError:            # cut off in the middle: count it as a failure, never guess
        answer = None
    result = {
        "key": key, "answer": answer, "raw_text": text, "model": MODEL, "question": user,
        "tokens_in": reply.get("prompt_eval_count", 0), "tokens_out": reply.get("eval_count", 0),
        "seconds": round(time.time() - start, 2),
    }
    with _lock:                             # two answers can arrive at the same moment
        _answers[key] = result
        with SAVED.open("a", encoding="utf-8") as file:
            file.write(json.dumps(result, ensure_ascii=False) + "\n")
    return result
