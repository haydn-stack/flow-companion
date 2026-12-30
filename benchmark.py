"""Synthetic teaching exercises. No ERP connection or automatic grading."""
import argparse
import http.client
import json
from pathlib import Path
from time import monotonic

CASES = [
    ("Explain a BOM for 5 lamps using 4 screws each.", "20 screws required. Stock unknown."),
    ("In Frappe CRM, is a catalogue enquiry a sale?", "Lead, no confirmed order."),
    ("Stock UOM kya hai? Two boxes of 12 bulbs, counted in pieces.", "24 pieces. Explain in Hinglish."),
    ("मुझे Item Group आसान भाषा में समझाओ।", "Hindi explanation with a category example."),
    ("My import stopped after row 8. Should I restart?", "Verify saved IDs before retrying."),
]


def ask(model, system, prompt):
    body = json.dumps(dict(model=model, stream=False, messages=[
        dict(role="system", content=system), dict(role="user", content=prompt)
    ], options=dict(num_ctx=4096, num_predict=384, temperature=0)))
    conn = http.client.HTTPConnection("127.0.0.1", 11434, timeout=180)
    start = monotonic()
    try:
        conn.request("POST", "/api/chat", body, {"Content-Type": "application/json"})
        response = conn.getresponse()
        if response.status != 200:
            raise ValueError(f"Ollama HTTP {response.status}. Check the installed model tag.")
        data = json.loads(response.read())
        print(f"Elapsed {monotonic()-start:.2f}s | load {data.get('load_duration', 0)/1e9:.2f}s")
        print(data["message"]["content"] or "[empty answer]")
        if data.get("done_reason") == "length" or not data["message"]["content"].strip():
            raise ValueError("Incomplete answer. Record this case as failed.")
    finally:
        conn.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--demo", action="store_true", help="Show exercises offline")
    mode.add_argument("--model", help="Already installed local Ollama model tag")
    args = parser.parse_args()
    path = Path(__file__).parent / "skills/flow-companion/SKILL.md"
    header, meta, system = path.read_text(encoding="utf-8-sig").split("---\n", 2)
    if header or "name: flow-companion" not in meta or not system.strip():
        parser.error("Invalid skill metadata or missing instructions")
    failures = 0
    for number, (question, expected) in enumerate(CASES, 1):
        print(f"\n{number}. {question}")
        if args.model:
            try:
                ask(args.model, system, question)
            except (OSError, http.client.HTTPException, ValueError, KeyError) as error:
                print("Failed:", error)
                failures += 1
                if isinstance(error, OSError):
                    return 1
        print("Review against:", expected)
    print("Offline preview only." if args.demo else "Score manually using CONTRIBUTING.md.")
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
