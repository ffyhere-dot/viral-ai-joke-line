#!/usr/bin/env python3
"""Viral AI One-Line Jokes - make.fun entry.

Candidates (different premises):
1. Hallucinated citations: AI inventing sources is the most human thing it does.
2. Sycophancy: "Great question!" before booking a meeting about my feelings.
3. Job replacement: AI automated the meeting about replacing my job.
4. Autonomy/scale: an agent making my mistakes at undreamed-of scale.
5. Prompting: I don't argue with people anymore, I just rephrase until they agree.
Winner: #4 sharpened with the sleep/dream wordplay. Agents working while you
sleep is the live 2026 premise, the observation is true, and "dream" lands
twice — once as sleep, once as ambition — in a single clean punchline.
No "as an AI" crutch; the speaker is the human who handed over the keys.
"""
import os

ENTRY = (
    "I gave my AI agent full autonomy so it could work while I sleep; now it "
    "makes my mistakes at a scale I could only dream of."
)


def main():
    out_dir = "/output" if os.path.isdir("/output") and os.access("/output", os.W_OK) else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
