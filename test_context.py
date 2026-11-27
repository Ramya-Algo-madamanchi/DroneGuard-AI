
from src.database import get_all_frames
from src.context_manager import ContextManager


context = ContextManager()

frames = get_all_frames()

for frame in frames:
    context.process_frame(frame)

events = context.get_events()

print("Total frames:", len(frames))
print("Distinct events:", len(events))

print("\nTruck Entry Events:")

entries = [
    event for event in events
    if event["object_type"] == "truck"
    and event["activity"] == "entering"
]

for event in entries:
    print(
        f"Event {event['event_id']} | "
        f"Time: {event['first_seen']} | "
        f"Evidence: {event['frame_ids']}"
    )

print("\nTotal truck entries:", len(entries))
