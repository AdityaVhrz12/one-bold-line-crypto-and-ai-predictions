"""Write the one-line 2027 crypto and AI prediction to /output/entry.txt."""

import os
from pathlib import Path

MIN_CHARS = 1
MAX_CHARS = 200
PREDICTION = (
    "In 2027, a stablecoin with no human admin keys surpasses $1 billion in "
    "market cap, its reserves and peg defense managed solely by an enclave-attested AI."
)


def validate_prediction(text: str) -> bytes:
    """Ensure the prediction satisfies the competition's gate rules."""
    if not text or not text.strip():
        raise ValueError("Prediction must not be empty or whitespace only.")
    if text != text.strip():
        raise ValueError("Prediction must not have leading or trailing whitespace.")
    if "\n" in text or "\r" in text:
        raise ValueError("Prediction must be a single line with no line breaks.")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"Prediction length must be between {MIN_CHARS} and {MAX_CHARS} characters ({len(text)})."
        )
    return text.encode("utf-8")


def write_entry(output_dir: Path, payload: bytes) -> Path:
    """Write entry.txt with world-readable permissions for the sandbox grader."""
    os.umask(0o022)
    if not output_dir.exists():
        output_dir.mkdir(parents=True, exist_ok=True)
        os.chmod(output_dir, 0o755)
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(payload)
    os.chmod(entry_path, 0o644)
    return entry_path


def main() -> None:
    payload = validate_prediction(PREDICTION)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(output_dir, payload)


if __name__ == "__main__":
    main()
