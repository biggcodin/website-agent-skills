#!/usr/bin/env python3
"""Adapter: any OpenAI-compatible /chat/completions endpoint (stdlib only).

Use this adapter to run the behavioral evaluations with your own model
(OpenAI, Azure, local vLLM/Ollama with OpenAI-compatible API, etc.).

Required environment:
  EVAL_MODEL       model identifier sent as "model", e.g. "gpt-4o-mini"
  OPENAI_API_KEY   bearer token for the endpoint
Optional environment:
  OPENAI_BASE_URL  default: https://api.openai.com/v1

Temperature and max_tokens ARE applied by this adapter
("temperature_applied": true is reported in the response).

Protocol in : {"system": str, "user": str, "temperature": float,
               "max_tokens": int}
Protocol out: {"text": str, "model": str|null,
               "temperature_applied": bool, "usage": object|null,
               "error": str|null}
"""

import json
import os
import sys
import urllib.error
import urllib.request


def main() -> int:
    payload = json.load(sys.stdin)
    model = os.environ.get("EVAL_MODEL", "")
    api_key = os.environ.get("OPENAI_API_KEY", "")
    base = os.environ.get("OPENAI_BASE_URL",
                          "https://api.openai.com/v1").rstrip("/")
    result = {"text": "", "model": None, "temperature_applied": True,
              "usage": None, "error": None}

    if not model:
        result["error"] = "EVAL_MODEL environment variable is not set"
        json.dump(result, sys.stdout)
        return 1
    if not api_key:
        result["error"] = "OPENAI_API_KEY environment variable is not set"
        json.dump(result, sys.stdout)
        return 1

    messages = []
    if payload.get("system"):
        messages.append({"role": "system", "content": payload["system"]})
    messages.append({"role": "user", "content": payload.get("user", "")})

    body = {
        "model": model,
        "messages": messages,
        "temperature": float(payload.get("temperature", 0.2)),
        "max_tokens": int(payload.get("max_tokens", 2000)),
    }
    request = urllib.request.Request(
        base + "/chat/completions",
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json",
                 "Authorization": f"Bearer {api_key}"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=300) as response:
            data = json.load(response)
        text = (data.get("choices") or [{}])[0].get("message", {}).get("content", "")
        if not text or not text.strip():
            result["error"] = "empty completion text"
            json.dump(result, sys.stdout)
            return 1
        result["text"] = text
        result["model"] = data.get("model")
        result["usage"] = data.get("usage")
        json.dump(result, sys.stdout)
        return 0
    except urllib.error.HTTPError as exc:
        detail = ""
        try:
            detail = exc.read().decode("utf-8", "replace")[:400]
        except Exception:  # noqa: BLE001
            pass
        result["error"] = f"HTTP {exc.code}: {detail}"
        json.dump(result, sys.stdout)
        return 1
    except Exception as exc:  # noqa: BLE001 - adapter boundary
        result["error"] = str(exc)[:800]
        json.dump(result, sys.stdout)
        return 1


if __name__ == "__main__":
    sys.exit(main())
