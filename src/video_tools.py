import json
from pathlib import Path
from langchain_core.tools import tool


VIDEO_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "video_observations.json"
)


def load_video_observations():

    if not VIDEO_PATH.exists():
        return []

    with open(VIDEO_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


@tool
def search_video_observations(keyword: str = "") -> str:
    """Search actual video captions by keyword.
    Examples: car, person, bike, sign.
    Returns matching frame IDs and video timestamps.
    """

    observations = load_video_observations()

    keyword = keyword.strip().lower()

    if keyword:
        observations = [
            obs for obs in observations
            if keyword in obs["description"].lower()
        ]

    return json.dumps({
        "source": "actual_video",
        "total_matches": len(observations),
        "observations": observations
    })


@tool
def summarize_video() -> str:
    """Retrieve chronological video observations
    for generating a video summary.
    """

    observations = load_video_observations()

    return json.dumps({
        "source": "actual_video",
        "total_observations": len(observations),
        "observations": observations,
        "note": "Captions are AI-generated and unverified."
    })