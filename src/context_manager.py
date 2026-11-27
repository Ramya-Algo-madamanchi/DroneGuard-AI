
from datetime import datetime


class ContextManager:

    def __init__(self, time_threshold=60):
        self.time_threshold = time_threshold
        self.events = []
        self.active_events = {}

    def process_frame(self, frame):
        """Convert observations into distinct events."""

        if frame["object_type"] in ("none", "unknown"):
            return None

        key = (
            frame["object_type"],
            frame["color"],
            frame["model"],
            frame["location"],
            frame["activity"]
        )

        current_time = datetime.fromisoformat(
            frame["timestamp"]
        )

        previous_event = self.active_events.get(key)

        if previous_event:

            previous_time = datetime.fromisoformat(
                previous_event["last_seen"]
            )

            difference = (
                current_time - previous_time
            ).total_seconds()

            if 0 <= difference <= self.time_threshold:

                previous_event["last_seen"] = frame["timestamp"]

                previous_event["frame_ids"].append(
                    frame["frame_id"]
                )

                return previous_event

        # Create a new event
        event = {
            "event_id": len(self.events) + 1,
            "object_type": frame["object_type"],
            "color": frame["color"],
            "model": frame["model"],
            "location": frame["location"],
            "activity": frame["activity"],
            "first_seen": frame["timestamp"],
            "last_seen": frame["timestamp"],
            "frame_ids": [frame["frame_id"]]
        }

        self.events.append(event)
        self.active_events[key] = event

        return event

    def get_events(self):
        return self.events
