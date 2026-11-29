#!/usr/bin/env python3
"""Adapter: z-ai CLI (z-ai-web-dev-sdk environment).

Bridges the harness protocol (JSON on stdin -> JSON on stdout) to the
`z-ai` command-line client. The CLI reports the concrete model name in its
response (e.g. "glm-4-plus"); the harness records it verbatim.

LIMITATIONS (disclosed honestly):
  - The z-ai CLI does not expose temperature or max_tokens controls, so the
    requested values are recorded but NOT applied ("temperature_applied":
    false). Use the openai_compat adapter when you need those controls.

Protocol in : {"system": str, "user": str, "temperature": float,
               "max_tokens": int}
Protocol out: {"text": str, "model": str|null,
               "temperature_applied": bool, "usage": object|null,
               "error": str|null}
"""

import json
import os
import subprocess
import sys
import tempfile


def main() -> int:
    payload = json.load(sys.stdin)
    system = payload.get("system", "")
    user = payload.get("user", "")
    temperature_requested = payload.get("temperature")
    result = {"text": "", "model": None, "temperature_applied": False,
              "temperature_requested": temperature_requested,
              "usage": None, "error": None}

    tmp = tempfile.NamedTemporaryFile(suffix=".json", delete=False)
    tmp.close()
    outpath = tmp.name
    try:
        cmd = ["z-ai", "chat", "-p", user, "-o", outpath]
        if system:
            cmd += ["-s", system]
        try:
            proc = subprocess.run(cmd, capture_output=True, timeout=300)
        except subprocess.TimeoutExpired:
            result["error"] = "z-ai CLI timed out after 300s"
            json.dump(result, sys.stdout)
            return 1
        if proc.returncode != 0:
            result["error"] = (proc.stderr or proc.stdout or b"") \
                .decode("utf-8", "replace")[-800:]
            json.dump(result, sys.stdout)
            return 1
        with open(outpath, encoding="utf-8") as fh:
            response = json.load(fh)
        choice = (response.get("choices") or [{}])[0]
        text = (choice.get("message") or {}).get("content", "")
        if not text or not text.strip():
            result["error"] = "empty completion text"
            json.dump(result, sys.stdout)
            return 1
        result["text"] = text
        result["model"] = response.get("model")
        result["usage"] = response.get("usage")
        json.dump(result, sys.stdout)
        return 0
    except Exception as exc:  # noqa: BLE001 - adapter boundary
        result["error"] = str(exc)[:800]
        json.dump(result, sys.stdout)
        return 1
    finally:
        try:
            os.unlink(outpath)
        except OSError:
            pass


if __name__ == "__main__":
    sys.exit(main())
