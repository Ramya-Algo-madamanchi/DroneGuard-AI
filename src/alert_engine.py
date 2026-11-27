
from datetime import datetime


class AlertEngine:

    def __init__(self):
        self.alerts = []
        self.person_observations = {}
        self.generated_alerts = set()

    def create_alert(
        self, frame, alert_type,
        severity, message, evidence
    ):

        alert = {
            "alert_id": len(self.alerts) + 1,
            "timestamp": frame["timestamp"],
            "location": frame["location"],
            "alert_type": alert_type,
            "severity": severity,
            "message": message,
            "frame_ids": evidence,
            "recommendation": "Request human verification"
        }

        self.alerts.append(alert)

        return alert

    def evaluate_frame(self, frame):

        current_time = datetime.fromisoformat(
            frame["timestamp"]
        )

        location = frame["location"]

        # Rule 1: Smoke detection
        if frame["object_type"] == "smoke":

            key = ("smoke", frame["frame_id"])

            if key not in self.generated_alerts:

                self.generated_alerts.add(key)

                return self.create_alert(
                    frame,
                    "smoke_detection",
                    "HIGH",
                    f"Possible smoke detected at {location}",
                    [frame["frame_id"]]
                )

        # Rule 2: Possible nighttime loitering
        is_night = (
            current_time.hour >= 22
            or current_time.hour < 5
        )

        if (
            frame["object_type"] == "person"
            and frame["activity"] == "standing"
            and location.lower() == "main gate"
            and is_night
        ):

            previous = self.person_observations.get(
                location
            )

            if previous is None:
                self.person_observations[location] = frame
                return None

            previous_time = datetime.fromisoformat(
                previous["timestamp"]
            )

            duration = (
                current_time - previous_time
            ).total_seconds()

            # Reset after a long observation gap
            if duration > 600 or duration < 0:
                self.person_observations[location] = frame
                return None

            key = (
                "loitering",
                previous["frame_id"]
            )

            if (
                duration >= 300
                and key not in self.generated_alerts
            ):

                self.generated_alerts.add(key)

                return self.create_alert(
                    frame,
                    "possible_loitering",
                    "MEDIUM",
                    f"Person observed near {location} "
                    f"at night, {duration / 60:.1f} "
                    "minutes apart",
                    [
                        previous["frame_id"],
                        frame["frame_id"]
                    ]
                )

        elif location in self.person_observations:
            self.person_observations.pop(location)

        return None

    def get_alerts(self):
        return self.alerts
