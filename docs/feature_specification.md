# DroneGuard AI — Feature Specification

## 1. Product Overview

**Product Name:** DroneGuard AI

**Product Type:** Context-Aware Drone Security Analyst Agent

DroneGuard AI is a prototype designed to assist property owners and security operators in monitoring property through drone observations. It transforms simulated telemetry and video footage into searchable observations, contextual events and actionable security alerts.

## 2. Problem Statement

Traditional surveillance systems generate large amounts of footage that require manual monitoring and review. Security operators may struggle to identify suspicious activities, retrieve historical observations and distinguish repeated observations from separate events.

DroneGuard AI addresses these challenges through automated frame analysis, contextual memory, security alert generation and evidence-based natural-language querying.

## 3. Target Users

- Property owners
- Security personnel
- Facility managers
- Drone monitoring operators

## 4. Value Proposition

DroneGuard AI helps users:

- Reduce manual surveillance footage review.
- Retrieve historical observations using natural-language questions.
- Identify possible security and safety incidents.
- Reduce duplicate event counting.
- Access timestamped evidence for human verification.

## 5. Key Functional Requirements

### FR-01: Observation Processing and Frame Indexing

The system shall:

- Process simulated drone telemetry and frame descriptions.
- Extract object type, activity, location and available attributes.
- Generate captions from sampled actual video frames using BLIP.
- Associate observations with timestamps and frame identifiers.
- Support searchable observation retrieval.

**Acceptance criteria:** Users can retrieve relevant observations with corresponding timestamps and frame identifiers.

### FR-02: Context Management and Security Alerts

The system shall:

- Group related simulated observations using object attributes, location, activity and temporal proximity.
- Maintain persistent event and alert history.
- Generate high-severity alerts for possible smoke observations.
- Generate medium-severity alerts for possible nighttime loitering.
- Include supporting evidence and human verification recommendations.

**Acceptance criteria:** Repeated observations of the same simulated truck entry are grouped into one event, and predefined security scenarios generate the expected alerts.

### FR-03: Intelligent Querying and User Interface

The system shall:

- Accept natural-language questions through a Streamlit dashboard.
- Retrieve relevant observations, events and alerts.
- Use deterministic routing for common factual questions.
- Use an LLM-powered tool-calling agent for complex queries.
- Generate summaries from stored video captions.
- Distinguish simulated observations from actual video evidence.

**Acceptance criteria:** Users can retrieve event counts, security alerts, video timestamps and caption-based summaries through the assistant.

## 6. Non-Functional Requirements

| Requirement | Description |
|---|---|
| Usability | Provide a simple interactive monitoring dashboard. |
| Traceability | Associate observations and alerts with supporting evidence. |
| Reliability | Reduce unsupported answers through structured retrieval. |
| Efficiency | Avoid unnecessary LLM calls for common factual queries. |
| Portability | Support local execution using Python and Ollama. |
| Safety | Require human verification of possible security incidents. |
| Maintainability | Organize functionality into independent Python modules. |

## 7. Example User Scenarios

### Scenario 1: Vehicle Entry Tracking

A property owner asks how many times a blue truck entered the property.

The system retrieves distinct entry events rather than counting individual frames and provides supporting timestamps and frame identifiers.

### Scenario 2: Nighttime Security Monitoring

A person is observed near the main gate at night at two timestamps five minutes apart.

The system generates a possible loitering alert and recommends human verification.

### Scenario 3: Safety Incident Detection

A simulated frame description contains smoke near the garage.

The system generates a high-severity possible smoke alert with supporting evidence.

### Scenario 4: Video Evidence Retrieval

A security operator asks when a person appeared in the recorded video.

The system searches AI-generated captions and returns matching sampled frame timestamps.

## 8. Prototype Scope

The current prototype supports simulated telemetry, rule-based event analysis, sampled video captioning, structured memory, security alerts and natural-language querying.

Live drone integration, continuous real-time vision inference, reliable object identity tracking and production-scale deployment are outside the current implementation scope.

## 9. Success Criteria

- Correct processing of simulated frame observations.
- Correct grouping of repeated truck entry observations.
- Generation of expected security alerts.
- Retrieval of timestamped video observations.
- Evidence-based responses to selected demonstration questions.
- Successful execution of automated core tests.
- Accessible monitoring dashboard.

## 10. Responsible Use

DroneGuard AI is an assistive research prototype. Generated captions and security alerts are not definitive proof of an incident. Human operators must verify supporting evidence before taking action.