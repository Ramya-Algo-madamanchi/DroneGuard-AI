from src.video_tools import (
    search_video_observations,
    summarize_video
)

print("\nPERSON SEARCH:")
print(search_video_observations.invoke({
    "keyword": "person"
}))

print("\nBIKE SEARCH:")
print(search_video_observations.invoke({
    "keyword": "bike"
}))

print("\nVIDEO SUMMARY DATA:")
print(summarize_video.invoke({}))