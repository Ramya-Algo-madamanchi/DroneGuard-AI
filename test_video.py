import json
from src.video_processor import process_video

observations = process_video("data/sample.mp4")

with open("data/video_observations.json", "w") as file:
    json.dump(observations, file, indent=4)

print(f"\nTotal indexed observations: {len(observations)}")
print("Video observations saved successfully.")