
from src.database import search_frames


print("\nTEST 1: All trucks")
results = search_frames(object_type="truck")
print("Total:", len(results))


print("\nTEST 2: Main Gate observations")
results = search_frames(location="Main Gate")
print("Total:", len(results))


print("\nTEST 3: Truck entering Main Gate")
results = search_frames(
    object_type="truck",
    location="Main Gate",
    activity="entering"
)

for frame in results:
    print(
        frame["frame_id"],
        frame["timestamp"],
        frame["description"]
    )

print("Total:", len(results))


print("\nTEST 4: Midnight observations")
results = search_frames(
    start_time="2026-11-27T00:00:00",
    end_time="2026-11-27T01:00:00"
)

print("Total:", len(results))


print("\nTEST 5: Nonexistent object")
results = search_frames(object_type="elephant")
print("Total:", len(results))
