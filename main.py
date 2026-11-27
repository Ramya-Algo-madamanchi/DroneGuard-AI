
from src.simulator import stream_frames
from src.frame_analyzer import analyze_frame
from src.database import initialize_database, save_frame
from src.context_manager import ContextManager
from src.alert_engine import AlertEngine

from src.memory import (
    initialize_memory,
    save_event,
    save_alert,
    get_events,
    get_alerts
)


def main():

    initialize_database()
    initialize_memory()

    context = ContextManager()
    engine = AlertEngine()

    frame_count = 0

    print("=" * 55)
    print("DRONEGUARD AI - LIVE SECURITY MONITORING")
    print("=" * 55)

    for frame in stream_frames():

        result = analyze_frame(frame)

        save_frame(result)

        frame_count += 1

        # Process and permanently store event
        event = context.process_frame(result)

        if event:
            save_event(event)

        print(
            f"[FRAME {result['frame_id']}] "
            f"{result['timestamp']} | "
            f"{result['location']} | "
            f"{result['object_type']} | "
            f"{result['activity']}"
        )

        # Generate and permanently store alert
        alert = engine.evaluate_frame(result)

        if alert:

            save_alert(alert)

            print("\n" + "!" * 50)
            print(f"ALERT: {alert['alert_type']}")
            print(f"Severity: {alert['severity']}")
            print(f"Message: {alert['message']}")
            print(f"Evidence: {alert['frame_ids']}")
            print(f"Action: {alert['recommendation']}")
            print("!" * 50 + "\n")

    events = get_events()
    alerts = get_alerts()

    truck_entries = [
        event for event in events
        if event["object_type"] == "truck"
        and event["activity"] == "entering"
    ]

    print("\n" + "=" * 55)
    print("MONITORING SUMMARY")
    print("=" * 55)

    print(f"Frames processed: {frame_count}")
    print(f"Stored events: {len(events)}")
    print(f"Truck entries: {len(truck_entries)}")
    print(f"Stored alerts: {len(alerts)}")

    print("\nMonitoring completed.")


if __name__ == "__main__":
    main()
