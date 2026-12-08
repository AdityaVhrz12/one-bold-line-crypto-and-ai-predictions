"""Generate the one-line 2027 crypto and AI prediction entry."""

import os
from pathlib import Path

MAX_CHARS = 200
PREDICTION = (
    "In 2027, over 10% of the top million websites replace bot-blocking CAPTCHAs "
    "with HTTP 402 stablecoin tolls, forcing AI agents to pay on-chain per request."
)


def validate_prediction(text: str) -> bytes:
    """Validate that the prediction satisfies the competition gate rules."""
    if not text or not text.strip():
        raise ValueError("Prediction must not be empty or whitespace only.")
    if "\n" in text or "\r" in text:
        raise ValueError("Prediction must be a single line without line breaks.")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Prediction exceeds {MAX_CHARS} characters ({len(text)}).")
    return text.encode("utf-8")


def write_entry(output_dir: Path, payload: bytes) -> Path:
    """Write entry.txt with world-readable permissions for the grader."""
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
