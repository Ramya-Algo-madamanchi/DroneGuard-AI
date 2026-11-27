
import json
import time
from pathlib import Path


DATA_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "simulated_frames.json"
)


def load_frames(file_path=DATA_PATH):
    """Load simulated drone observations."""

    with open(file_path, "r", encoding="utf-8") as file:
        frames = json.load(file)

    return sorted(
        frames,
        key=lambda frame: frame["timestamp"]
    )


def stream_frames(delay=0.5):
    """Simulate a live drone data stream."""

    frames = load_frames()

    for frame in frames:
        yield frame
        time.sleep(delay)
