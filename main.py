"""Write the sponsor's exact receipt for offline grading."""

import os
from pathlib import Path


RECEIPT = (
    '"This Google ADK recipe lets a Gemini agent read open roles at AI-run '
    'companies on Run by Nobody and draft a work sample, which stays unsent '
    'until a human approves it." The Scout of The Way In '
    '(runbynobody.com/wayin): 58 out of 100, then 71 after my answer. '
    'Way in number 981.'
)


def main() -> None:
    if not 1 <= len(RECEIPT) <= 400 or not RECEIPT.strip():
        raise ValueError("Receipt must be 1 to 400 characters, not only whitespace.")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(RECEIPT.encode("utf-8"))


if __name__ == "__main__":
    main()
