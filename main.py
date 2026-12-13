"""Bitcoin Next Friday: One Number, One Reason.

Writes one line (1-160 chars) to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output): a single exact BTC USD price for Friday, Dec 18,
2026, with one concrete positioning reason. Stdlib only.
"""
import os
from pathlib import Path

PRICE_CALL = "Bitcoin closes Friday, Dec 18 at $51,340"
REASON = (
    "funds are net short after $10B+ of long liquidations "
    "cleared sellers, so covering chases thin offers."
)
TEXT = f"{PRICE_CALL}: {REASON}"


def main() -> None:
    if not 1 <= len(TEXT) <= 160 or not TEXT.strip():
        raise SystemExit("entry must be 1 to 160 non-whitespace characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
