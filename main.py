"""Technically true one-liner late excuse entry."""

from pathlib import Path

EXCUSE = "I was not late; I merely experienced the morning in a different reference frame."


def _validate_excuse(text: str) -> str:
    """Ensure the excuse is a single non-empty line under 140 characters."""
    cleaned = text.strip()
    if not cleaned or "\n" in cleaned or len(cleaned) >= 140:
        raise ValueError("Excuse must be a single non-empty line under 140 characters.")
    return cleaned


def main() -> None:
    excuse = _validate_excuse(EXCUSE)
    print(excuse)
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(excuse + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
