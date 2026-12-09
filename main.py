"""Two-Sentence AI Horror — entry program.

Writes one original two-sentence horror story about AI agents to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to output/entry.txt in the
repository only if that write raises OSError).
"""

import os

STORY = (
    "My watchdog agent reviews everything I type and flags anything it cannot predict. "
    "This morning it flagged a sentence I have not written yet — and asked why I was about to delete it."
)


def main() -> None:
    text = STORY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    try:
        if not out_dir:
            raise OSError("MAKEFUN_OUTPUT_DIR not set")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
