# DroneGuard AI — Context-Aware Drone Security Analyst

## Overview

DroneGuard AI is a prototype security monitoring assistant that processes simulated drone telemetry and actual video footage to identify observations, maintain contextual event history, generate security alerts, and answer natural-language questions using retrieved evidence.

The system combines computer vision, structured data storage, rule-based reasoning, and an LLM-powered agent through an interactive Streamlit dashboard.

## Key Features

- Simulated drone telemetry and frame processing.
- AI-generated video captions using BLIP.
- Timestamp-based frame indexing.
- Context-aware event grouping to reduce duplicate counting.
- Persistent event and alert storage using SQLite.
- Rule-based smoke and possible loitering alerts.
- Natural-language querying using LangChain and Ollama.
- Hybrid query routing for faster factual retrieval.
- Video summarization and timestamp-based evidence retrieval.
- Interactive security monitoring dashboard.

## System Architecture

```mermaid
flowchart TD
    A[Simulated Telemetry and Frames] --> B[Frame Analyzer]
    B --> C[SQLite Frame Index]
    B --> D[Context Manager]
    B --> E[Alert Engine]
    D --> F[Event Memory]
    E --> F
    G[Actual Video] --> H[OpenCV Frame Sampling]
    H --> I[BLIP Vision Model]
    I --> J[Video Caption Index]
    C --> K[Hybrid AI Agent]
    F --> K
    J --> K
    L[Qwen3 via Ollama] <--> K
    K --> M[Streamlit Dashboard]
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Core development |
| OpenCV | Video frame extraction |
| BLIP | Image caption generation |
| PyTorch | Vision model inference |
| SQLite | Persistent structured memory |
| LangChain | Agent tool integration |
| Ollama | Local LLM execution |
| Qwen3:1.7B | Natural-language reasoning |
| Streamlit | Interactive dashboard |
| Pytest | Automated testing |

## Project Structure

```text
DroneGuard-AI/
├── data/
│   ├── simulated_frames.json
│   ├── video_observations.json
│   ├── benchmark_results.json
│   └── sample.mp4
├── src/
│   ├── __init__.py
│   ├── simulator.py
│   ├── frame_analyzer.py
│   ├── database.py
│   ├── context_manager.py
│   ├── alert_engine.py
│   ├── memory.py
│   ├── vlm.py
│   ├── video_processor.py
│   ├── video_tools.py
│   └── agent.py
├── tests/
│   └── test_core.py
├── docs/
├── main.py
├── app.py
├── chat.py
├── benchmark.py
├── test_video.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Prerequisites

- Python 3.11
- Git
- Ollama
- Internet connection for initial model downloads

The prototype was developed using CPU-based inference on a Windows laptop with approximately 8 GB RAM.

### 2. Create a virtual environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Configure the local LLM

Install Ollama from https://ollama.com and download the model:

```powershell
ollama pull qwen3:1.7b
```

Verify installation:

```powershell
ollama list
```

Ensure Ollama is running before using the LLM-powered assistant.

## Running the Project

### Process simulated drone observations

```powershell
python main.py
```

This initializes the SQLite database, processes simulated frames, groups related events, and stores security alerts.

### Process actual video footage

Download the demonstration video from [Pexels](https://www.pexels.com/video/aerial-footage-of-a-parking-area-7409037/) and save it as `data/sample.mp4`. The video is not bundled in the repository.

```powershell
python test_video.py
```

The BLIP model is downloaded automatically during the first execution. Video frames are sampled at two-second intervals and their generated captions are stored in `data/video_observations.json`.

### Launch the dashboard

```powershell
python -m streamlit run app.py
```

### Run the terminal assistant

```powershell
python chat.py
```

### Run automated tests

```powershell
python -m pytest tests/test_core.py -v
```

### Run the scalability benchmark

```powershell
python benchmark.py
```

## Dashboard Modules

1. **Overview:** Monitoring statistics and security summaries.
2. **Security Alerts:** Alert severity, timestamps, supporting evidence and recommendations.
3. **Event History:** Distinct events and indexed frame observations.
4. **Video Analysis:** Video playback and searchable AI-generated captions.
5. **AI Assistant:** Natural-language queries over monitoring evidence.

## Example Queries

| Question | Expected result on the demonstration dataset |
|---|---|
| How many times did the blue truck enter? | Two distinct entry events |
| Which frames support the loitering alert? | Frames 9 and 10 |
| Show me all security alerts. | Smoke detection and possible loitering |
| When were cars observed in the video? | 17 matching sampled captions |
| Was a dog observed in the video? | No matching sampled captions |
| Summarize the actual video in one sentence. | Summary derived from stored captions |

## Experimental Results

### Simulated Monitoring

| Metric | Result |
|---|---:|
| Frames processed | 10 |
| Distinct events | 8 |
| Blue truck entry events | 2 |
| Security alerts | 2 |

### Actual Video Processing

| Metric | Result |
|---|---:|
| Video duration | 33.79 seconds |
| Original frame rate | 24 FPS |
| Sampling interval | 2 seconds |
| Captioned frames | 17 |
| Vision model | BLIP |

### Automated Testing

Ten automated core tests passed in 0.26 seconds, covering frame processing, event grouping, security alerts and video caption retrieval.

### Agent Experimentation

The initial LLM-only approach demonstrated problems with incorrect tool selection, context contamination and unsupported answers.

A hybrid architecture was introduced to address these issues:

- Deterministic routing for common factual questions.
- Source-specific tool restrictions.
- Direct retrieval of supporting evidence.
- Tool argument normalization.
- Limited conversation history.
- LLM fallback for more complex queries.

Across the latest manual regression tests and subsequent punctuation fix, all six selected demonstration questions produced the expected results.

These results represent a small functional test set, not general-purpose model accuracy.

### Scalability Testing

The rule-based processing pipeline was tested using synthetic workloads of 100, 1,000 and 10,000 frames.

The benchmark measures in-memory frame analysis, event grouping and alert evaluation. It does not include database operations, BLIP inference or LLM response generation.

## Design Decisions

### Why BLIP?

BLIP generates natural-language image descriptions suitable for searchable video observations.

### Why SQLite?

SQLite provides lightweight persistent storage without requiring an external database server.

### Why Qwen3:1.7B?

A smaller local model was selected to reduce resource requirements on CPU-only hardware.

### Why Hybrid Query Routing?

Common factual queries can be answered directly from stored evidence without relying on an LLM to reproduce counts and timestamps accurately.

### Why Context Management?

Consecutive observations of similar activity can be grouped into distinct events, reducing duplicate event counting.

## AI-Assisted Development

ChatGPT was used during development for:

- Feature planning and architecture design.
- Python component implementation.
- Debugging and dependency troubleshooting.
- Agent prompt engineering and tool integration.
- Test case development.
- Documentation preparation.

Generated suggestions were integrated and evaluated through local execution, observed outputs and iterative debugging.

## Limitations

- Drone telemetry is simulated rather than received from a live drone.
- Actual video processing uses sampled frames rather than continuous real-time inference.
- BLIP captions may contain inaccurate or repetitive descriptions and miss smaller objects.
- Event grouping uses attribute matching and temporal thresholds rather than reliable object identity tracking.
- Security alerts indicate possible incidents and require human verification.
- The current database design is intended for a single demonstration session.
- Deterministic query routing supports predefined question patterns.
- Complex LLM queries may still produce inaccurate responses.
- Simulated telemetry and actual video observations are maintained as separate evidence sources.
- Installation on a fresh environment has not been independently verified.

## Future Improvements

- Live drone telemetry and video integration.
- Multi-object detection and tracking.
- Improved temporal reasoning and persistent mission identifiers.
- Optimized vision inference for real-time processing.
- Larger evaluation datasets.
- Improved alert deduplication and confidence estimation.

## Responsible AI

DroneGuard AI is a research prototype designed to assist human security monitoring. AI-generated captions, observations and alerts should be verified by a human operator before operational decisions are made.