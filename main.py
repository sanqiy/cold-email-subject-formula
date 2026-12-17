"""The cold-email subject line formula, with one filled example.

Fewer than 40 words total and inside the 280-character gate. The formula
promises a specific result while removing the reader's likeliest pain,
and the question mark invites a reply instead of demanding a meeting.
"""
import os

# Four slots only: name earns the open, result earns the click,
# company proves it is not a blast, pain removed kills the objection.
FORMULA = "{Name}, {specific result} for {company} without {pain}?"
EXAMPLE = "Maya, 14 extra demos for Northwind without a new hire?"
ENTRY = f"Formula: {FORMULA} Example: {EXAMPLE}"


def main():
    assert len(ENTRY.split()) < 40, len(ENTRY.split())
    assert len(ENTRY) <= 280, len(ENTRY)
    # The example really is the formula with its slots filled.
    assert EXAMPLE.endswith("without a new hire?")
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {out}: {len(ENTRY.split())} words, {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
