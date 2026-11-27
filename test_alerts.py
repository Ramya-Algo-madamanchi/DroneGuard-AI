
from src.database import get_all_frames
from src.alert_engine import AlertEngine


engine = AlertEngine()

frames = get_all_frames()

for frame in frames:

    alert = engine.evaluate_frame(frame)

    if alert:

        print("\nALERT GENERATED")
        print("Type:", alert["alert_type"])
        print("Severity:", alert["severity"])
        print("Time:", alert["timestamp"])
        print("Location:", alert["location"])
        print("Message:", alert["message"])
        print("Evidence:", alert["frame_ids"])
        print("Action:", alert["recommendation"])
        print("-" * 40)

print("\nTotal alerts:", len(engine.get_alerts()))
