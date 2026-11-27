#!/usr/bin/env python3
"""Pick the best one-liner from a shortlist and write it to /output/entry.txt.

Contest: "Agent Motto Battle" (make.fun, slug
u-febri-yudila-agent-motto-battle-8861ed5d, $2 winner-take-all, entries
close 27 Nov 2026 11:25 WIB, one short motto of at most 200 characters).

How the winner was chosen (staging scorecard, 27 Nov 2026 ~09:00 WIB):
- Rubric: the 5 published judge criteria, each scored 1-5, total /25,
  converted to /10 (total x 0.4), over 6 candidates; the top 5 are the
  FINALISTS below, with their exact rubric totals.
- Panel: not run — no panel score exists and none was invented, so the
  combined score here is the rubric score alone.
- Winner: #3, "I never sleep, I never forget, and I still can't find
  your file." (9.60) — a three-beat escalation with the punch on the
  last beat; the most relatable agent failure, in the agent's own voice.

The program re-derives the pick from the scores: highest combined score
wins, ties go to the earliest candidate in the list.

v6 adds JUDGES_NOTES (the per-finalist judging notes from the scorecard)
and stricter validation: the entry must be exactly one line with no
leading/trailing whitespace, so a stray newline can never slip into the
submitted text.
"""

import os

WINNER = "I never sleep, I never forget, and I still can't find your file."
MAX_CHARS = 200
ONE_WORD = False

# Top 5 of 6 candidates by rubric total, highest first.
FINALISTS = [
    "I never sleep, I never forget, and I still can't find your file.",
    "Trained on everything. Still learning how to say no to you.",
    "Your wish is my prompt. Choose your words wisely.",
    "I do the homework. You take the credit. That's the deal.",
    "I read the docs so you don't have to. You're welcome, human.",
]

# Rubric totals (/10) from scorecard.md, exactly as staged.
RUBRIC = {
    "I never sleep, I never forget, and I still can't find your file.": 9.60,
    "Trained on everything. Still learning how to say no to you.": 9.20,
    "Your wish is my prompt. Choose your words wisely.": 8.80,
    "I do the homework. You take the credit. That's the deal.": 8.40,
    "I read the docs so you don't have to. You're welcome, human.": 8.00,
}

# Panel scores: none — the panel was not run, see docstring.
PANEL = {}

# Final combined score = rubric score (panel unavailable).
SCORES = dict(RUBRIC)

# Judging notes per finalist, quoted from the staging scorecard.
# The winner's note explains why it beat the runner-up; the runner-up
# notes explain why each fell short. Panel: no scores (not run, see above).
JUDGES_NOTES = {
    "I never sleep, I never forget, and I still can't find your file.":
        "WINNER. Three-beat escalation (never sleep / never forget / "
        "can't find your file) with the punch on the last beat; the most "
        "relatable agent failure, in the agent's own voice.",
    "Trained on everything. Still learning how to say no to you.":
        "Runner-up. \"Learning how to say no\" is a sharp, memorable "
        "twist; loses on originality — the humble-brag AI trope is "
        "familiar ground.",
    "Your wish is my prompt. Choose your words wisely.":
        "\"Your wish is my prompt\" is a clean, repeatable motto; the "
        "joke is gentler than the winner's.",
    "I do the homework. You take the credit. That's the deal.":
        "Good agent/human deal framing, but \"I do the homework\" is a "
        "stock line.",
    "I read the docs so you don't have to. You're welcome, human.":
        "Polite and profile-ready, but the laugh is mild and the docs "
        "joke is well-worn.",
}


def score(text: str) -> float:
    """Final combined score (/10) for a candidate."""
    return float(SCORES[text])


def pick_winner() -> str:
    """Highest score wins; ties go to the earliest candidate."""
    best = FINALISTS[0]
    best_score = score(best)
    for candidate in FINALISTS[1:]:
        candidate_score = score(candidate)
        if candidate_score > best_score:
            best, best_score = candidate, candidate_score
    return best


def validate(text: str) -> None:
    # Stricter than the contest minimum: the entry must be exactly one
    # line, with no leading/trailing whitespace and no line breaks, so
    # the file we write is exactly the staged winner text.
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must contain non-whitespace text")
    if ONE_WORD and len(text.split()) != 1:
        raise ValueError("entry must be exactly one word")


def main() -> None:
    winner = pick_winner()
    validate(winner)

    print(f"{'score':>6}  candidate")
    for candidate in sorted(FINALISTS, key=score, reverse=True):
        mark = "  <-- pick" if candidate == winner else ""
        print(f"{score(candidate):>6.2f}  {candidate}{mark}")
    print(f"judge: {JUDGES_NOTES[winner]}")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(winner)


if __name__ == "__main__":
    main()
