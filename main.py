"""The Printer Finally Answers.

One line, 117 characters, in the printer's own voice — a ledger, then
a policy, then the consequence:

    Thumps logged: 14. Apologies received: 0. New policy: one page deducted per thump. Your report now ends mid-sentence.

The printer counted the thumps, counted the apologies (zero), and
answers with a rule it can enforce: every thump costs the report a
page, and the report ends mid-sentence. The joke is the policy, and
the last clause enacts it — the sentence itself is cut short.

Writes the exact line to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt). No network, no randomness — two runs produce
byte-identical output.
"""

import os

ENTRY = "Thumps logged: 14. Apologies received: 0. New policy: one page deducted per thump. Your report now ends mid-sentence."


def main() -> None:
    # The sealed gate requires 1 to 240 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 characters"
    assert ENTRY.strip(), "entry must not be whitespace-only"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
