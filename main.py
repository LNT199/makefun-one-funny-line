"""One Funny Line — a single one-liner entry for the make.fun bounty.

The joke is a non-tech dentist premise: a compliment that collapses
into a confession about flossing habits.
"""

import os

# The entry line: a dentist compliment with the punchline on the final detail.
ENTRY = "My dentist said I have a great smile — for someone who flosses twice a year, and both times were yesterday."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(ENTRY)
