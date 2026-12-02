"""Late Line, Big Laugh — one-line late-to-work excuse.

Running this script writes the entry line to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).
The line is a single line of plain text, no trailing newline.
"""

import os
from pathlib import Path

ENTRY = "Sorry I'm late \u2014 my cat hid my car keys in the sofa and sat on the evidence."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY
    assert 1 <= len(text) <= 140, f"entry must be 1-140 characters, got {len(text)}"
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"
    target = output_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {target}")


if __name__ == "__main__":
    main()
