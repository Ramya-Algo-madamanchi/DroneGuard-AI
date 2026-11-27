
def analyze_frame(frame):
    """Extract structured information from a frame."""

    description = frame["description"].lower()

    object_type = "unknown"
    color = None
    model = None
    activity = "unknown"

    # Identify object
    if "truck" in description:
        object_type = "truck"
    elif "person" in description:
        object_type = "person"
    elif "smoke" in description:
        object_type = "smoke"
    elif "empty" in description:
        object_type = "none"

    # Identify color
    for c in ["blue", "red", "white", "black", "green"]:
        if c in description.split():
            color = c
            break

    # Identify vehicle model
    if "ford f150" in description:
        model = "Ford F150"

    # Identify activity
    if "entering" in description:
        activity = "entering"
    elif "exiting" in description:
        activity = "exiting"
    elif "parked" in description:
        activity = "parked"
    elif "walking" in description:
        activity = "walking"
    elif "standing" in description:
        activity = "standing"
    elif "smoke" in description:
        activity = "smoke_detected"
    elif "empty" in description:
        activity = "no_activity"

    return {
        **frame,
        "object_type": object_type,
        "color": color,
        "model": model,
        "activity": activity
    }
