"""Print compact forecast rows matching a regex (question or id).

Usage: python3 strategy/tools/fshow.py <regex> [--note N]
Retro helper: one line per forecasts.jsonl row with id, ts, outcome,
est/market prob, skip reason, status and the first N note chars.
"""
import json
import re
import sys


def main():
    pat = re.compile(sys.argv[1], re.I)
    n = 200
    if "--note" in sys.argv:
        n = int(sys.argv[sys.argv.index("--note") + 1])
    with open("journal/forecasts.jsonl") as f:
        for line in f:
            r = json.loads(line)
            if not (pat.search(r.get("question", "")) or pat.search(r.get("id", ""))):
                continue
            print(r.get("id"), r.get("ts"), r.get("market_id"), "|", r.get("question", "")[:70],
                  "|", r.get("outcome"), "est", r.get("est_prob"), "mkt",
                  r.get("market_prob_at_record"), r.get("skip_reason"), r.get("status"),
                  "|", (r.get("note") or "")[:n])


if __name__ == "__main__":
    main()
