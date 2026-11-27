import time
import json
from datetime import datetime, timedelta

from src.simulator import load_frames
from src.frame_analyzer import analyze_frame
from src.context_manager import ContextManager
from src.alert_engine import AlertEngine


def generate_frames(count):

    original_frames = load_frames()

    start_time = datetime(2026, 11, 26, 0, 0, 0)

    for i in range(count):

        frame = original_frames[
            i % len(original_frames)
        ].copy()

        frame["frame_id"] = i + 1

        frame["timestamp"] = (
            start_time + timedelta(seconds=i * 5)
        ).isoformat()

        yield frame


def benchmark(count):

    context = ContextManager()
    engine = AlertEngine()

    start = time.perf_counter()

    for frame in generate_frames(count):

        result = analyze_frame(frame)

        context.process_frame(result)

        engine.evaluate_frame(result)

    elapsed = time.perf_counter() - start

    return {
        "frames": count,
        "execution_time_seconds": round(elapsed, 4),
        "frames_per_second": round(count / elapsed, 2),
        "events": len(context.get_events()),
        "alerts": len(engine.get_alerts())
    }


def main():

    results = []

    print("=" * 55)
    print("DRONEGUARD AI - SCALABILITY BENCHMARK")
    print("=" * 55)

    for count in [100, 1000, 10000]:

        result = benchmark(count)

        results.append(result)

        print(f"\nFrames: {result['frames']}")
        print(f"Time: {result['execution_time_seconds']} seconds")
        print(f"Throughput: {result['frames_per_second']} frames/sec")
        print(f"Events: {result['events']}")
        print(f"Alerts: {result['alerts']}")

    with open("data/benchmark_results.json", "w") as file:
        json.dump(results, file, indent=4)

    print("\nBenchmark results saved successfully.")


if __name__ == "__main__":
    main()