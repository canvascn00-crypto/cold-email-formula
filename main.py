"""Write the cold-email formula entry to /output/entry.txt.

Deterministic, standard library only, no network.
"""

import os

ENTRY = """COLD EMAIL FORMULA - it works because the hook is a fact you can prove, not a compliment. Fill every [bracket] with a verifiable number, name, or date; if you can't, delete that line.
SUBJECTS (pick 1, each max 7 words):
1) [Company]'s [trigger: 12 reps in March]?
2) [Peer] cut [pain] [Metric]% - how
3) quick one, [first name]?
4) [Team] + [pain]: 2-min idea
OPENER: Hi [first name] - [trigger: you hired 12 reps in March] usually means [pain] starts [this month]. That's the moment I'd attack.
VALUE: [Peer company] went [before] -> [after] in [timeframe], no [cost]. Same [role]s, same [product] you sell.
CTA: Reply "send" and I'll forward the 2-min teardown today - no call. If it fits, we book 15 min.
FOLLOW-UP (day 3): [first name], [trigger] hasn't changed - still want the teardown, or who owns [pain]?
BREAKUP (day 9): Closing the loop. 1=send it, 2=right person, 3=next quarter.
- [Name], [Title]"""


def main() -> None:
    # Review revision round 1 applied; gate is 1-1000 characters.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip(), "entry must not be blank"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
