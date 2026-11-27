import cv2
from PIL import Image
from src.vlm import VisionAnalyzer


def process_video(video_path, interval=2):

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        raise ValueError("Unable to open video")

    try:
        fps = cap.get(cv2.CAP_PROP_FPS)

        if fps <= 0:
            raise ValueError("Invalid video FPS")

        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        duration = total_frames / fps

        print(f"Video FPS: {fps:.2f}")
        print(f"Duration: {duration:.2f} seconds")

        analyzer = VisionAnalyzer()

        frame_step = max(1, int(fps * interval))
        frame_id = 0
        observations = []

        while True:

            ret, frame = cap.read()

            if not ret:
                break

            if frame_id % frame_step == 0:

                timestamp = frame_id / fps

                rgb = cv2.cvtColor(
                    frame, cv2.COLOR_BGR2RGB
                )

                image = Image.fromarray(rgb)

                caption = analyzer.describe_image(image)

                observation = {
                    "frame_id": frame_id,
                    "timestamp_seconds": round(timestamp, 2),
                    "description": caption,
                    "source": "video"
                }

                observations.append(observation)

                print(
                    f"[{timestamp:.2f}s] {caption}"
                )

            frame_id += 1

        return observations

    finally:
        cap.release()