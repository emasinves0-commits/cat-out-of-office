"""Write the cat's out-of-office auto-reply to entry.txt.

The bounty gate accepts UTF-8 text of 1 to 200 characters; the entry
below is validated against that cap before anything is written, so a
future edit that breaks the gate fails loudly here instead of
silently on the server.
"""

import os

MAX_CHARS = 200

ENTRY = (
    "Out of office: he's on vacation. The landlord emailed to ask if "
    "he's still alive; I replied no. Rent talks are going "
    "surprisingly well. — his cat"
)


def validate_entry(text: str) -> str:
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry is only white space")
    return text


def main() -> None:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
