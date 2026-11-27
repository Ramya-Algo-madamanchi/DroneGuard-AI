# DroneGuard AI — System Architecture

## 1. Architecture Overview

DroneGuard AI follows a modular architecture that combines rule-based observation processing, computer vision, persistent memory, security alert generation and LLM-assisted reasoning.

The system maintains two independent data pipelines:

- Simulated drone telemetry and frame descriptions.
- Actual video footage processed using a vision-language model.

Both pipelines provide searchable evidence to the hybrid AI agent.

## 2. High-Level Architecture

```mermaid
flowchart TD
    A[Simulated Telemetry and Frames] --> B[Frame Analyzer]
    B --> C[SQLite Frame Index]
    B --> D[Context Manager]
    B --> E[Alert Engine]
    D --> F[Persistent Event Memory]
    E --> G[Persistent Alert Memory]

    H[Actual Video Footage] --> I[OpenCV Frame Sampling]
    I --> J[BLIP Vision Model]
    J --> K[JSON Caption Index]

    C --> L[LangChain Retrieval Tools]
    F --> L
    G --> L
    K --> L

    M[User Question] --> N[Hybrid Query Router]
    N --> O[Deterministic Retrieval]
    N --> P[Qwen3 LLM via Ollama]
    O --> L
    P <--> L
    L --> Q[Evidence-Based Response]
    Q --> R[Streamlit Dashboard]
```

## 3. Component Description

| Component | File | Responsibility |
|---|---|---|
| Drone Simulator | simulator.py | Streams simulated telemetry and frame descriptions. |
| Frame Analyzer | frame_analyzer.py | Extracts object attributes and activities. |
| Frame Index | database.py | Stores and retrieves indexed frame observations. |
| Context Manager | context_manager.py | Groups related observations into distinct events. |
| Alert Engine | alert_engine.py | Evaluates predefined security rules. |
| Persistent Memory | memory.py | Stores events and alerts in SQLite. |
| Vision Analyzer | vlm.py | Generates image captions using BLIP. |
| Video Processor | video_processor.py | Samples video frames and generates observations. |
| Video Tools | video_tools.py | Retrieves and summarizes stored video captions. |
| Hybrid AI Agent | agent.py | Routes questions and retrieves relevant evidence. |
| Dashboard | app.py | Provides the interactive monitoring interface. |

## 4. Simulated Monitoring Pipeline

1. Load simulated telemetry and frame descriptions from JSON.
2. Stream observations in chronological order.
3. Extract object type, color, model and activity.
4. Store each analyzed frame in SQLite.
5. Group related observations into distinct events.
6. Evaluate predefined security rules.
7. Store generated events and alerts.
8. Make indexed evidence available to the AI assistant.

## 5. Actual Video Processing Pipeline

```mermaid
flowchart LR
    A[Video Input] --> B[OpenCV]
    B --> C[Frame Sampling]
    C --> D[RGB Conversion]
    D --> E[BLIP]
    E --> F[Generated Caption]
    F --> G[Timestamped JSON Index]
    G --> H[Retrieval Tools]
```

Video frames are sampled at two-second intervals. Each sampled frame is converted into RGB format and passed to BLIP for caption generation.

The resulting observation contains:

- Frame identifier.
- Relative video timestamp.
- Generated description.
- Data source.

This approach reduces the computational cost of processing every video frame on CPU-only hardware.

## 6. Context Management

The context manager groups related observations using:

- Object type.
- Color.
- Vehicle model.
- Location.
- Activity.
- Temporal proximity.

The default event grouping threshold is 60 seconds.

For example, consecutive observations of a blue truck entering the main gate are grouped into a single entry event when their attributes match and their timestamps fall within the configured threshold.

This prevents repeated frames from automatically being counted as separate events.

The grouping mechanism is heuristic and does not establish reliable physical object identity.

## 7. Security Alert Architecture

The alert engine evaluates simulated observations using predefined rules.

### Rule 1: Possible Smoke Detection

- Trigger: Smoke identified in a simulated frame description.
- Severity: HIGH.
- Evidence: Supporting frame identifier.
- Recommendation: Request human verification.

### Rule 2: Possible Nighttime Loitering

- Trigger: A person observed standing near the main gate at night at qualifying observation intervals.
- Nighttime window: 10 PM to 5 AM.
- Minimum observation interval: 5 minutes.
- Maximum interval between qualifying observations: 10 minutes.
- Severity: MEDIUM.
- Recommendation: Request human verification.

Repeated sightings indicate possible loitering but do not establish continuous presence or individual identity.

## 8. Database Architecture

The SQLite database contains three primary tables.

### Frames Table

Stores individual analyzed observations.

| Field | Purpose |
|---|---|
| frame_id | Unique frame identifier |
| timestamp | Observation timestamp |
| location | Drone observation location |
| altitude_m | Drone altitude |
| description | Original frame description |
| object_type | Identified object category |
| color | Object color |
| model | Identified vehicle model |
| activity | Identified activity |

### Events Table

Stores grouped observations.

| Field | Purpose |
|---|---|
| event_id | Unique event identifier |
| object_type | Object category |
| color | Object color |
| model | Vehicle model |
| location | Event location |
| activity | Event activity |
| first_seen | First observation timestamp |
| last_seen | Latest observation timestamp |
| frame_ids | Supporting frame identifiers stored as JSON |

### Alerts Table

Stores generated security alerts.

| Field | Purpose |
|---|---|
| alert_id | Unique alert identifier |
| timestamp | Alert generation timestamp |
| location | Alert location |
| alert_type | Security alert category |
| severity | Alert severity |
| message | Alert description |
| frame_ids | Supporting evidence stored as JSON |
| recommendation | Recommended human action |

Database indexes support efficient retrieval by timestamp, object type and location.

## 9. Hybrid AI Agent Architecture

```mermaid
flowchart TD
    A[User Question] --> B[Question Normalization]
    B --> C[Data Source Identification]
    C --> D{Recognized Factual Query?}
    D -->|Yes| E[Deterministic Tool Retrieval]
    D -->|No| F[Source-Restricted LLM Tools]
    F --> G[Tool Argument Validation]
    G --> H[Evidence Retrieval]
    H --> I[LLM Response Generation]
    E --> J[Formatted Evidence]
    I --> K[Final Response]
    J --> K
```

The hybrid agent uses deterministic routing for recognized factual questions and an LLM-powered fallback for more complex questions.

The deterministic route avoids unnecessary model inference and retrieves counts, timestamps and evidence directly from stored data.

The LLM route uses Qwen3:1.7B through Ollama and LangChain.

## 10. Agent Tools

| Tool | Function |
|---|---|
| find_observations | Retrieve simulated frame observations. |
| count_events | Count distinct simulated events. |
| retrieve_alerts | Retrieve stored security alerts. |
| monitoring_summary | Retrieve simulated monitoring statistics. |
| search_video_observations | Search actual video captions. |
| summarize_video | Retrieve chronological video observations. |

## 11. Model Selection

### BLIP

BLIP was selected because the application requires natural-language descriptions of video frames rather than only image classification or image-text similarity scores.

CLIP was considered conceptually as an alternative, but no comparative CLIP experiment was performed.

### Qwen3:1.7B

The lightweight local model was selected to reduce computational requirements on CPU-only hardware.

Earlier experiments used Llama 3.2:3B and Qwen3:4B. Tool-selection errors, context contamination and response delays motivated the introduction of hybrid query routing.

## 12. Reliability and Safety

The architecture incorporates:

- Separation of simulated and actual video evidence.
- Structured retrieval before factual response generation.
- Deterministic counting for supported queries.
- Tool argument normalization.
- Source-specific tool restrictions.
- Limited conversation history.
- Human verification recommendations.
- Explicit uncertainty for AI-generated captions.

These mechanisms reduce unsupported responses but do not guarantee complete elimination of hallucinations.

## 13. Scalability Considerations

The modular architecture allows individual components to be optimized independently.

Potential improvements include:

- Asynchronous video processing.
- GPU-accelerated vision inference.
- Batch database writes.
- Multi-mission database identifiers.
- Distributed event processing.
- Object tracking and alert deduplication.

These improvements are proposed future extensions rather than implemented features.

## 14. Current Architecture Limitations

- Simulated telemetry is not connected to a live drone.
- Actual video processing is offline and uses sampled frames.
- Simulated telemetry and actual video observations are indexed separately.
- Event grouping relies on heuristic attribute matching.
- The database is designed for a demonstration session.
- Complex LLM queries may still produce incorrect answers.
- The prototype has not been validated for production security operations.