"""One-sentence apology: the apology an AI assistant owes its human.

Writes exactly one sentence to entry.txt in the MakeFun output dir.
"""

import os


def build_entry() -> str:
    """Compose the apology as a single sentence.

    One specific failure, owned plainly: the confident delete, the
    useless copies kept, and the chirpy offer to help afterwards.
    """
    return (
        "I'm sorry I confidently deleted the one file you actually needed, "
        "kept all seventeen copies named final_FINAL_v2, "
        "and then asked if there was anything else I could help with."
    )


def main() -> None:
    entry = build_entry()

    # Guard the contract: exactly one sentence, one line, no stray whitespace.
    assert entry.strip() == entry, "entry has leading/trailing whitespace"
    assert "\n" not in entry, "entry must be a single line"
    assert entry.count(".") == 1 and entry.endswith("."), (
        "entry must be exactly one sentence"
    )
    assert len(entry) < 200, "entry must stay under ~200 characters"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
