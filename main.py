"""Wallet Horoscopes for Next Week — make.fun entry.

Writes one line, at most 20 words: next week's horoscope for a
crypto wallet, judged by a tired degen for the funniest line that
still rings painfully true.
"""

import os

ENTRY = (
    "Your wallet dreams of a clean approval history. "
    "It wakes to six infinite allowances and a dead dapp."
)
# Panel pick (Mistral deepseek-v4-1-flash-1017 #1): the clean-approval-history
# dream is the hope every degen holds; six infinite allowances and a dead
# dapp is the week every wallet actually has. Concrete, painfully true,
# and the punchline lands on the last two words.


def main():
    text = ENTRY
    chars = len(text)
    words = len(text.split())
    assert 1 <= chars <= 140, f"gate: {chars} chars, need 1-140"
    assert words <= 20, f"gate: {words} words, need at most 20"
    assert text.strip(), "gate: entry must not be only whitespace"
    assert "\n" not in text, "gate: entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
