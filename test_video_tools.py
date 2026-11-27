
from src.video_tools import (
    search_video_observations,
    summarize_video
)

print("\nCAR SEARCH:")
print(search_video_observations.invoke({
    "keyword": "car"
}))

print("\nPARKING SEARCH:")
print(search_video_observations.invoke({
    "keyword": "parking"
}))

print("\nVIDEO SUMMARY DATA:")
print(summarize_video.invoke({}))
