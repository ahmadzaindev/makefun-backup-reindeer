#!/usr/bin/env python3
"""Santa's Backup Reindeer: The One-Line Naming Contest — picks the best line."""
import os

MAX_LEN = 160

CANDIDATES = [
    "Santa's backup reindeer is Kevin, who keeps a packed suitcase by the door and has been waiting by the phone since 1974.",
    "Meet Blitzen's understudy, Greg, whose nose only glows when he is embarrassed, which is constantly.",
    "Santa's backup is Dave, a reindeer with a paper map, a thermos, and zero faith in Rudolph's GPS.",
    "Her name is Carol, she flies economy, and she has had her antlers packed since November.",
    "Santa's backup is Neil, who only got the job because his antlers double as a luggage rack.",
]

CONCRETE = ["kevin", "suitcase", "phone", "1974", "greg", "paper map",
            "thermos", "carol", "economy", "luggage rack"]
TWIST = ["since 1974", "constantly", "gps", "since november", "luggage rack"]
FILLER = ["really", "very", "just", "only"]


def score(line):
    s = 0.0
    low = line.lower()
    s += 3 * sum(w in low for w in CONCRETE)
    s += 2 * sum(ch.isdigit() for ch in line)
    tail = low[len(low) * 2 // 3:]
    s += 6 * sum(w in tail for w in TWIST)
    s -= 2 * sum(w in low.split() for w in FILLER)
    if "," in line:  # name, then the turn
        s += 4
    s += min(len(line), MAX_LEN) / 20.0
    if len(line) > MAX_LEN:
        s -= 100
    return s


def main():
    best = max(CANDIDATES, key=score)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(best + "\n")
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
                  "w", encoding="utf-8") as f:
            f.write(best + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
