#!/usr/bin/env python3
"""Write the calendar-invite entry to /output/entry.txt (or argv[1] / ENTRY_OUTPUT)."""
import os
import sys

# Final after maturation: draft 1 (replacement + last day + performed
# surprise) lacked the company's official lie. The final adds HR
# announcing your 'voluntary' exit, so the title leaks the whole
# script: named stake (your job), concrete money flow ($40K cheaper),
# systemic beat (performed surprise at the all-hands). Beats the
# visible rival's pricing-exception title, which has no amount and
# no personal dread. See docs/kandidat.md for full critique.
ENTRY = "Training Your $40K-Cheaper Replacement (HR Announces Your 'Voluntary' Exit Friday — Act Surprised At The All-Hands)"


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
