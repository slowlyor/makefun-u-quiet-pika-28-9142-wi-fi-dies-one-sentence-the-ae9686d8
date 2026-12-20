"""Write one funny sentence: the backup plan for a total Wi-Fi outage."""

import os

# The gate allows 1-240 characters in /output/entry.txt, and the
# brief wants exactly one sentence with no links, account names,
# personal details, or file references. One plan, one twist: the
# sacred router ritual, then meeting the household as strangers.
SENTENCE = (
    "When the Wi-Fi dies completely, I unplug the router for ten "
    "sacred seconds, then emerge blinking into the living room to "
    "introduce myself to the strangers who apparently share my rent."
)


def main() -> None:
    # Self-check against the gate before writing anything out.
    assert 1 <= len(SENTENCE) <= 240
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1
    assert "http" not in SENTENCE and "@" not in SENTENCE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
