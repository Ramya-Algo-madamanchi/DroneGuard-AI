
from src.simulator import load_frames
from src.frame_analyzer import analyze_frame
from src.context_manager import ContextManager
from src.alert_engine import AlertEngine
from src.video_tools import (
    search_video_observations,
    summarize_video
)

import json


def test_frame_loading():

    frames = load_frames()

    assert len(frames) == 10


def test_truck_recognition():

    frame = load_frames()[0]

    result = analyze_frame(frame)

    assert result["object_type"] == "truck"
    assert result["color"] == "blue"
    assert result["model"] == "Ford F150"
    assert result["activity"] == "entering"


def test_duplicate_event_handling():

    context = ContextManager()

    for frame in load_frames()[:2]:
        context.process_frame(analyze_frame(frame))

    events = context.get_events()

    assert len(events) == 1
    assert events[0]["frame_ids"] == [1, 2]


def test_truck_entry_count():

    context = ContextManager()

    for frame in load_frames():
        context.process_frame(analyze_frame(frame))

    entries = [
        event for event in context.get_events()
        if event["object_type"] == "truck"
        and event["activity"] == "entering"
    ]

    assert len(entries) == 2


def test_smoke_alert():

    engine = AlertEngine()

    for frame in load_frames():
        engine.evaluate_frame(analyze_frame(frame))

    alerts = engine.get_alerts()

    smoke = [
        alert for alert in alerts
        if alert["alert_type"] == "smoke_detection"
    ]

    assert len(smoke) == 1
    assert smoke[0]["severity"] == "HIGH"
    assert smoke[0]["frame_ids"] == [8]


def test_loitering_alert():

    engine = AlertEngine()

    for frame in load_frames():
        engine.evaluate_frame(analyze_frame(frame))

    alerts = engine.get_alerts()

    loitering = [
        alert for alert in alerts
        if alert["alert_type"] == "possible_loitering"
    ]

    assert len(loitering) == 1
    assert loitering[0]["frame_ids"] == [9, 10]


def test_video_car_search():

    result = json.loads(
        search_video_observations.invoke({
            "keyword": "car"
        })
    )

    assert result["total_matches"] == 17
    assert result["observations"][0]["timestamp_seconds"] == 0.0
    assert result["observations"][-1]["timestamp_seconds"] == 32.0


def test_video_parking_search():

    result = json.loads(
        search_video_observations.invoke({
            "keyword": "parking"
        })
    )

    assert result["total_matches"] == 12


def test_unknown_object():

    result = json.loads(
        search_video_observations.invoke({
            "keyword": "dog"
        })
    )

    assert result["total_matches"] == 0


def test_video_summary():

    result = json.loads(
        summarize_video.invoke({})
    )

    assert result["total_observations"] == 17
