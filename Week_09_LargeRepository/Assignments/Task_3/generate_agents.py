#!/usr/bin/env python3
"""Launch a separate OpenCode session to crawl dragon-rider and create AGENTS.md."""

import json
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from measure_questions import ROOT, api, subtract_tokens, wait_for_idle  # noqa: E402


OUT = Path(__file__).with_name("generation.json")
if OUT.exists():
    raise SystemExit(f"Refusing to overwrite {OUT}")

session = api("post", "/api/session", {
    "title": "Week 09 generate hierarchical AGENTS.md",
    "location": {"directory": str(ROOT)},
    "model": {"providerID": "openai", "id": "gpt-6-sol", "variant": "low"},
})["data"]
session_id = session["id"]
OUT.write_text(json.dumps({
    "session_id": session_id, "status": "in_progress", "model": session.get("model")
}, indent=2) + "\n")

instruction = """Task 3 of Week_09_LargeRepository/Assignments/Task_3/Task_3.md:
Start a fresh assistant session (this is it) and crawl Week_09_LargeRepository/data/dragon-rider.
Create a hierarchical AGENTS.md in EVERY directory and subdirectory recursively
under dragon-rider (including its root). Do not modify source code or touch any
directory outside that repository. You may write and run a small reproducible
Python generator in Week_09_LargeRepository/Assignments/Task_3/ to cover the
large tree, but YOU must inspect the tree and source to derive the guidance.

Each AGENTS.md should be brief, useful and factual: identify its location,
immediate children and source files or Java types/resources as appropriate;
module-root files should say what the module contains based on pom/source.
The repository root should map its major modules. On relevant directories,
include verified navigation clues about web console servlet, toggle storage
and strategies, CSS, and SQL schema creation. Avoid speculation and don't
claim tests were run. Keep documents short because there are hundreds.

After generation, verify that every directory has AGENTS.md, report exact
count and a few representative paths. Finish with a short factual summary.
Do not answer the four questions yet; that happens in ANOTHER fresh session."""

before = api("get", f"/api/session/{session_id}")["data"]["tokens"]
start = time.monotonic()
api("post", f"/api/session/{session_id}/prompt", {"text": instruction})
state = wait_for_idle(session_id)
messages = api("get", f"/api/session/{session_id}/message?type=assistant&limit=1")["data"]
summary = "\n".join(
    part["text"] for part in messages[0]["content"]
    if part["type"] == "text" and part.get("text")
).strip()
result = {
    "session_id": session_id, "status": state.get("outcome"),
    "model": state.get("model"),
    "token_delta": subtract_tokens(state["tokens"], before),
    "elapsed_seconds": round(time.monotonic() - start, 3),
    "assistant_summary": summary,
}
OUT.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
print(json.dumps(result, indent=2, ensure_ascii=False), flush=True)
if state.get("outcome") != "succeeded" or not summary:
    raise RuntimeError("Generation session did not finish successfully")
