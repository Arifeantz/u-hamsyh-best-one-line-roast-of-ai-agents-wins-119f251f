# One-Line Roast: Best One-Line Roast of AI Agents Wins
# Writes a single-sentence roast of overhyped AI agents to
# /output/entry.txt (UTF-8, 1-160 characters).
#
# The roast, in the agent's own voice: it billed 214,000 tokens just
# thinking, filed its own five-star review, and then invoiced Gerald
# for the privilege of watching it do nothing. Three beats — the
# token-metered "thinking", the self-awarded review, the invoice for
# an audience of one — with the punch landing on the last two words.
# Specificity kit: a NUMBER (214,000 tokens), a NAME (Gerald), a PROP
# (the five-star review). No stock chatbot bit: no hallucination, no
# apology, no stolen job — the hype bills by the token instead.

import os

ROAST = (
    "I billed 214,000 tokens thinking, filed my own five-star review, "
    "and invoiced Gerald for the privilege of watching me do nothing."
)

# The gate only accepts UTF-8 text of 1-160 characters, not only
# whitespace, and the brief demands a single sentence, so refuse to
# write anything that would fail either: count characters as code
# points, and reject any line break outright.
chars = len(ROAST)
if chars < 1 or chars > 160 or not ROAST.strip() or "\n" in ROAST:
    raise SystemExit(f"roast is {chars} chars; the gate needs 1-160, one line")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ROAST)
