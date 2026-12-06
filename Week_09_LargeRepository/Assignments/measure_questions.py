#!/usr/bin/env python3
"""Record four OpenCode answers with per-turn session token and wall-time measurements.

Run from the repository root. This uses the local OpenCode CLI's authenticated API;
it does not read or export any global configuration or credentials.
"""

import argparse
import csv
import html
from html.parser import HTMLParser
import json
from pathlib import Path
import subprocess
import time


ROOT = Path(__file__).resolve().parents[2]
WEEK = ROOT / "Week_09_LargeRepository"
QUESTIONS = WEEK / "data/questions.csv"


class PlainText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.chunks = []

    def handle_data(self, data):
        self.chunks.append(data)


def api(method, route, payload=None):
    cmd = ["opencode", "api", method, route]
    if payload is not None:
        cmd += ["--data", json.dumps(payload)]
    result = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, check=True)
    return json.loads(result.stdout) if result.stdout.strip() else None


def load_questions():
    with QUESTIONS.open(newline="", encoding="utf-8") as source:
        rows = list(csv.reader(source))
    if len(rows) != 5:
        raise ValueError(f"Expected a header and four questions, got {len(rows)} rows")
    questions = []
    for row in rows[1:]:
        parser = PlainText()
        # Decode entities AFTER parsing: before parsing, escaped XML samples
        # become tags and the HTML parser silently discards them.
        parser.feed(row[0])
        questions.append(html.unescape(" ".join(parser.chunks)).strip())
    return questions


def subtract_tokens(after, before):
    return {
        "input": after["input"] - before["input"],
        "output": after["output"] - before["output"],
        "reasoning": after["reasoning"] - before["reasoning"],
        "cache_read": after["cache"]["read"] - before["cache"]["read"],
        "cache_write": after["cache"]["write"] - before["cache"]["write"],
    }


def wait_for_idle(session_id):
    """Wait for the prompt to finish; CLI connections may expire mid-turn."""
    for attempt in range(6):
        try:
            api("post", f"/api/experimental/session/{session_id}/wait")
        except subprocess.CalledProcessError:
            state = api("get", f"/api/session/{session_id}")["data"]
            if state["time"].get("busy", 0) >= state["time"].get("idle", 0):
                if attempt < 5:
                    continue
                raise RuntimeError(f"OpenCode wait connection failed while {session_id} was busy")
        state = api("get", f"/api/session/{session_id}")["data"]
        if state["time"].get("idle", 0) > state["time"].get("busy", 0):
            return state
    raise RuntimeError(f"{session_id} did not become idle")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=["basic", "rude", "agents", "grep"], required=True)
    parser.add_argument("--session", help="Continue an existing session (required for rude)")
    parser.add_argument("--feedback", help="Verbatim human feedback for the rude run")
    parser.add_argument(
        "--resume-first",
        action="store_true",
        help="Recover question 1 of a basic run after the recorder lost its API wait",
    )
    args = parser.parse_args()
    if args.mode == "rude" and (not args.session or not args.feedback):
        parser.error("rude requires --session from basic and --feedback from the student")
    if args.mode != "rude" and args.feedback:
        parser.error("--feedback is only used for rude")
    if args.resume_first and (args.mode != "basic" or not args.session):
        parser.error("--resume-first requires --mode basic and --session")
    output = WEEK / "Assignments" / f"Task_{dict(basic=1, rude=2, agents=3, grep=4)[args.mode]}" / "results.json"
    if output.exists():
        parser.error(f"{output} already exists; refusing to overwrite an experiment")

    if args.session:
        session_id = args.session
        session = api("get", f"/api/session/{session_id}")["data"]
        if session["location"]["directory"] != str(ROOT):
            parser.error(f"Session is not in this repository: {session['location']}")
    else:
        session = api("post", "/api/session", {
            "title": f"Week 09 {args.mode} answers",
            "location": {"directory": str(ROOT)},
            "model": {"providerID": "openai", "id": "gpt-6-sol", "variant": "low"},
        })["data"]
        session_id = session["id"]

    data = {
        "setup": args.mode,
        "session_id": session_id,
        "model": session.get("model"),
        "repository": "Week_09_LargeRepository/data/dragon-rider",
        "measurement": {
            "tokens": "Difference in OpenCode session token counters before and after each question",
            "inference_seconds": "Elapsed monotonic wall time from prompt submission to session idle; includes tool use",
        },
        "questions": [],
    }
    if args.feedback:
        data["human_feedback"] = args.feedback
        # Send the real student's feedback in the SAME session after the basic run.
        before = api("get", f"/api/session/{session_id}")["data"]["tokens"]
        start = time.monotonic()
        api("post", f"/api/session/{session_id}/prompt", {"text": args.feedback})
        after = wait_for_idle(session_id)["tokens"]
        data["feedback_turn"] = {
            "tokens": subtract_tokens(after, before),
            "inference_seconds": round(time.monotonic() - start, 3),
        }

    questions = load_questions()
    if args.resume_first:
        # This is only valid for a fresh basic session with exactly one prompt.
        state = api("get", f"/api/session/{session_id}")["data"]
        user_messages = api(
            "get", f"/api/session/{session_id}/message?type=user&limit=2"
        )["data"]
        assistant_messages = api(
            "get", f"/api/session/{session_id}/message?type=assistant&limit=1"
        )["data"]
        if (
            len(user_messages) != 1
            or "question 1/4" not in user_messages[0].get("text", "")
            or state.get("outcome") != "succeeded"
            or not state["time"].get("idle")
        ):
            raise RuntimeError("The first turn is not complete or is not the expected question")
        first_answer = "\n".join(
            part["text"] for part in assistant_messages[0]["content"]
            if part["type"] == "text" and part.get("text")
        ).strip()
        if not first_answer:
            raise RuntimeError("The completed first turn has no answer")
        data["questions"].append({
            "number": 1,
            "question": questions[0],
            "answer": first_answer,
            "tokens": subtract_tokens(state["tokens"], {
                "input": 0, "output": 0, "reasoning": 0,
                "cache": {"read": 0, "write": 0},
            }),
            "inference_seconds": round(
                (state["time"]["idle"] - user_messages[0]["time"]["created"]) / 1000, 3
            ),
            "measurement_note": "Recovered from OpenCode prompt-created and session-idle timestamps",
        })
        output.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Recovered question 1/4 from {session_id}", flush=True)

    for number, question in enumerate(questions, start=1):
        if args.resume_first and number == 1:
            continue
        prompt = (
            f"Week 09 {args.mode} run, question {number}/4. Answer this question about the "
            "repository at Week_09_LargeRepository/data/dragon-rider. "
            "Use repository evidence and cite source paths. Do not edit any files. "
            "Keep the answer under 300 words; use no more than 10 repository lookups. "
            "Do not search the web. If repository evidence is insufficient, state the uncertainty. "
        )
        if args.mode == "grep":
            prompt += (
                "Explicitly form and run grep (or rg) commands to obtain the information "
                "you need; rely on AGENTS.md files and relevant source rather than "
                "browsing directories manually. "
            )
        prompt += f"\n\n{question}"
        before = api("get", f"/api/session/{session_id}")["data"]["tokens"]
        start = time.monotonic()
        api("post", f"/api/session/{session_id}/prompt", {"text": prompt})
        session = wait_for_idle(session_id)
        elapsed = round(time.monotonic() - start, 3)
        messages = api("get", f"/api/session/{session_id}/message?type=assistant&limit=1")["data"]
        answer = "\n".join(
            part["text"] for part in messages[0]["content"]
            if part["type"] == "text" and part.get("text")
        ).strip()
        if not answer or session.get("outcome") != "succeeded":
            raise RuntimeError(f"Question {number} did not finish successfully in {session_id}")
        data["questions"].append({
            "number": number,
            "question": question,
            "answer": answer,
            "tokens": subtract_tokens(session["tokens"], before),
            "inference_seconds": elapsed,
        })
        output.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Recorded question {number}/4 in {output} (session {session_id})", flush=True)


if __name__ == "__main__":
    main()
