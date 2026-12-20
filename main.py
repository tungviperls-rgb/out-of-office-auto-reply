"""Write the one-line out-of-office auto-reply entry to /output/entry.txt."""

import os

ENTRY = (
    "Out of office until Monday. The plants on my desk are in charge now; "
    "they've attended every meeting and said the least."
)


def main() -> None:
    # Gate guard: the entry must be 1-200 characters (see RULES.txt).
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry is {len(ENTRY)} characters, gate is 1-200")
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
