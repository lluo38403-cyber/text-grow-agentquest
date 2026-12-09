"""Entry generator: One Sentence to Grow AgentQuest.

Writes the entry text to /output/entry.txt and prints it.
"""

import os

ENTRY = """Give every daily check-in a scratch card that reveals a badge fragment, and let three fragments mint a limited weekly badge that only streak holders can claim."""

LIMIT = 240


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"entry is {len(text)} chars, outside 1-{LIMIT}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    print(f"[{len(text)} chars]")


if __name__ == "__main__":
    main()
