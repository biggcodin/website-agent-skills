#!/usr/bin/env node
/**
 * Adapter: z-ai SDK with model selection (for independent-judge mode).
 *
 * Bridges the harness protocol (JSON on stdin -> JSON on stdout) to the
 * z-ai-web-dev-sdk chat completions API, optionally requesting a SPECIFIC
 * model via the EVAL_MODEL environment variable. This makes it possible to
 * run the judge through a different adapter (and a different requested
 * model) than the producer.
 *
 * HONESTY: the adapter records BOTH the requested model (EVAL_MODEL) and
 * the model identity the backend actually served (response "model" field).
 * If the backend pins/overrides the model, the harness will detect that the
 * served identity matches the producer and disclose that judging was NOT
 * truly cross-model. This adapter never fakes independence.
 *
 * Environment:
 *   EVAL_MODEL     optional model id to request (e.g. "glm-4.5-air")
 *   ZAI_SDK_PATH   optional absolute path to the SDK entrypoint
 *                  (e.g. .../node_modules/z-ai-web-dev-sdk/dist/index.js);
 *                  used when the package is not resolvable from this file.
 *
 * Protocol in : {"system": str, "user": str, "temperature": float,
 *                "max_tokens": int}
 * Protocol out: {"text": str, "model": str|null, "model_requested": str|null,
 *                "temperature_applied": bool, "usage": object|null,
 *                "error": str|null}
 */

import { readFileSync } from "node:fs";

async function loadSDK() {
  if (process.env.ZAI_SDK_PATH) {
    return (await import(process.env.ZAI_SDK_PATH)).default;
  }
  return (await import("z-ai-web-dev-sdk")).default;
}

const payload = JSON.parse(readFileSync(0, "utf8"));
const result = {
  text: "",
  model: null,
  model_requested: process.env.EVAL_MODEL || null,
  temperature_applied: false, // SDK chat does not expose temperature here
  usage: null,
  error: null,
};

try {
  const ZAI = await loadSDK();
  const zai = await ZAI.create();
  const messages = [];
  if (payload.system) messages.push({ role: "system", content: payload.system });
  messages.push({ role: "user", content: payload.user ?? "" });
  const body = { messages };
  if (process.env.EVAL_MODEL) body.model = process.env.EVAL_MODEL;
  const response = await zai.chat.completions.create(body);
  const text = response?.choices?.[0]?.message?.content ?? "";
  if (!text.trim()) {
    result.error = "empty completion text";
    console.log(JSON.stringify(result));
    process.exit(1);
  }
  result.text = text;
  result.model = response?.model ?? null;
  result.usage = response?.usage ?? null;
  console.log(JSON.stringify(result));
  process.exit(0);
} catch (err) {
  result.error = String(err?.message || err).slice(0, 800);
  console.log(JSON.stringify(result));
  process.exit(1);
}
