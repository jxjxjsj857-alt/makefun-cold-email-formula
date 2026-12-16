"""Write the reusable cold email formula (gate: 1-1000 characters).

Four distinct subject lines (idea, pain, trigger, proof), a two-sentence
personalized opener with bracket placeholders a rep fills in seconds, one
low-friction call to action (reply "send"), and a day-3 follow-up that
offers an easy "later" exit. Works for any product: only the bracketed
blanks change.
"""

import os

FORMULA = """Fill only the [brackets], then send. Works for any product.

SUBJECT (pick one)
1. [FirstName], quick idea for [Company]
2. Cutting [pain] at [Company]?
3. Saw [trigger] — worth a look?
4. [SimilarCompany] cut [metric] 32% — how?

EMAIL
Hi [FirstName],

Saw [Company] just [trigger: launched X / hired for Y / opened Z] — congrats. Teams at that stage usually tell us [pain] quietly eats [hours or $] every week. True on your side too?

We help [similar teams] [outcome] with [Product], without [the big switch they fear]. [SimilarCompany] [result: cut metric by 32% in 6 weeks] — same setup you'd use.

Worth a look? Reply "send" and I'll share a 2-minute demo plus pricing sized for [Company]. No call, no deck; if it's not a fit, a one-word "no" closes it.

— [YourName], [Title] at [Product]

FOLLOW-UP (day 3, same thread)
[FirstName], floating this up in case it got buried. If [pain] isn't a priority this quarter, reply "later" and I'll close the loop. If it is, want that 2-minute demo?"""


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
    if not 1 <= len(FORMULA) <= 1000:
        raise ValueError(f"formula is {len(FORMULA)} characters, gate is 1-1000")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(FORMULA)


if __name__ == "__main__":
    main()
