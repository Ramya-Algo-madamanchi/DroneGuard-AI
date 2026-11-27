# DroneGuard AI — Testing and Evaluation

## 1. Testing Objectives

The testing process evaluates:

- Correctness of frame analysis.
- Context-aware event grouping.
- Security alert generation.
- Persistent evidence retrieval.
- Vision-language model integration.
- Natural-language query reliability.
- Scalability of the rule-based processing pipeline.

## 2. Testing Environment

| Component | Configuration |
|---|---|
| Operating system | Windows |
| Python | 3.11 |
| RAM | Approximately 8 GB |
| Inference device | CPU |
| Vision model | Salesforce BLIP Image Captioning Base |
| Final language model | Qwen3:1.7B |
| Testing framework | Pytest |
| Database | SQLite |

## 3. Automated Unit Testing

Automated tests were implemented using Pytest in `tests/test_core.py`.

### Execution Command

```powershell
python -m pytest tests/test_core.py -v
```

### Test Results

| ID | Test Scenario | Expected Result | Status |
|---|---|---|---|
| TC01 | Load simulated frames | 10 frames loaded | PASS |
| TC02 | Analyze blue truck observation | Correct object attributes and activity | PASS |
| TC03 | Group repeated truck observations | Frames 1 and 2 grouped | PASS |
| TC04 | Count distinct truck entries | 2 entry events | PASS |
| TC05 | Detect possible smoke | HIGH alert with frame 8 | PASS |
| TC06 | Detect possible loitering | Alert supported by frames 9 and 10 | PASS |
| TC07 | Search cars in video captions | 17 matching observations | PASS |
| TC08 | Search parking in video captions | 12 matching observations | PASS |
| TC09 | Search dog in video captions | Zero matching captions | PASS |
| TC10 | Retrieve video summary observations | 17 sampled observations | PASS |

### Automated Test Summary

- Total tests: 10
- Passed: 10
- Failed: 0
- Pass rate: 100%
- Execution time: 0.26 seconds

These tests evaluate core functionality using the demonstration dataset and stored video captions. They do not measure general-purpose vision or language model accuracy.

## 4. Simulated Monitoring Evaluation

The simulated dataset contains 10 timestamped drone observations representing vehicle movements, human activities, an empty area and possible smoke.

### Processing Results

| Metric | Result |
|---|---:|
| Input frames | 10 |
| Processed frames | 10 |
| Distinct events | 8 |
| Truck-related frames | 5 |
| Truck entry frames | 3 |
| Distinct truck entry events | 2 |
| Security alerts | 2 |

### Context Management Validation

Frames 1 and 2 describe consecutive observations of a blue truck entering the main gate.

The context manager groups these frames into a single event.

Frame 7 represents a separate entry later in the day.

The resulting count is two distinct entry events rather than three individual entry frames.

## 5. Security and Emergency Scenario Testing

### Scenario A: Possible Smoke Detection

- Input: Frame 8.
- Location: Garage.
- Timestamp: 2026-11-26 18:00:00.
- Expected severity: HIGH.
- Actual severity: HIGH.
- Recommendation: Request human verification.
- Result: PASS.

### Scenario B: Possible Nighttime Loitering

- Input: Frames 9 and 10.
- Location: Main Gate.
- First observation: 00:01.
- Second observation: 00:06.
- Observation interval: 5 minutes.
- Expected severity: MEDIUM.
- Actual severity: MEDIUM.
- Recommendation: Request human verification.
- Result: PASS.

### Scenario C: Normal Observations

Normal vehicle movements and ordinary daytime walking observations do not generate alerts under the configured security rules.

### Safety Considerations

Alerts represent possible incidents rather than confirmed threats. The prototype does not automatically initiate emergency responses or physical interventions.

## 6. Database and Retrieval Testing

| Query | Observed Result |
|---|---:|
| Retrieve all frames | 10 |
| Retrieve truck observations | 5 |
| Retrieve Main Gate observations | 6 |
| Retrieve entering observations | 3 |
| Retrieve midnight observations | 2 |
| Retrieve elephant observations | 0 |
| Retrieve stored events | 8 |
| Retrieve stored alerts | 2 |

Repeated execution of the same demonstration dataset preserved the frame count at 10 because duplicate frame identifiers were ignored.

This behavior was verified for the fixed demonstration dataset. Independent multi-mission persistence is not currently supported.

## 7. Vision-Language Model Evaluation

The BLIP model was evaluated using a sample image and a short video.

### Image Captioning Experiment

The model generated the following caption for a sample image:

> the toyota tacoma is parked in front of a warehouse

Observed CPU inference time: approximately 4.24 seconds.

The caption was not independently validated against annotated ground truth.

### Video Processing Experiment

| Metric | Result |
|---|---|
| Video duration | 33.79 seconds |
| Original frame rate | 24 FPS |
| Sampling interval | 2 seconds |
| Sampled observations | 17 |

### Video Source

[Aerial Footage of a Parking Area - Pexels](https://www.pexels.com/video/aerial-footage-of-a-parking-area-7409037/)

### Selected Generated Observations

| Timestamp | Frame ID | Generated Caption |
|---|---:|---|
| 0 seconds | 0 | a parking lot full of cars |
| 12 seconds | 288 | a lot of cars |
| 24 seconds | 576 | a parking lot full of cars |
| 32 seconds | 768 | a lot of cars |

All 17 sampled captions mention cars.
Twelve captions mention parking.
The captions are repetitive and do not identify pedestrians or bicycles.

Generated captions require human verification.

## 8. Agent Experimentation

### Experiment 1: Llama 3.2:3B

The initial LLM-based agent was evaluated using six factual monitoring questions.

- Correct responses: 2 out of 6.
- Observed pass rate: 33.3%.

Identified problems:

- Incorrect tool arguments.
- Missing activity filters.
- Incorrect handling of null values.
- Unsupported interpretations of event timestamps.

### Experiment 2: Qwen3:4B

The model was changed to Qwen3:4B alongside prompt improvements and tool argument validation.

- Correct responses: 6 out of 6 on the selected factual questions.
- Observed pass rate: 100%.

However, significant response delays were observed during interactive dashboard usage.

Because multiple changes were introduced simultaneously, the improvement cannot be attributed exclusively to the model change.

### Experiment 3: Qwen3:1.7B

A smaller model was introduced to reduce local inference resource requirements.

During subsequent testing, the agent produced incorrect video answers influenced by previous simulated security queries.

- Correct responses: 2 out of 5.
- Observed pass rate: 40%.

Identified problems:

- Context contamination.
- Incorrect data-source selection.
- Raw JSON tool-call responses.
- Unsupported video descriptions.

### Experiment 4: Hybrid Query Routing

The architecture was modified to include:

- Deterministic routing for common factual questions.
- Separate simulated and actual video retrieval paths.
- Source-specific LLM tool restrictions.
- Tool argument normalization.
- Extractive video summarization.
- JSON tool-call fallback.
- Limited conversation history.

The first hybrid regression test produced five correct responses out of six.

The remaining failure occurred because a trailing full stop prevented an exact query-pattern match, causing an unnecessary LLM call.

Question normalization was updated to remove trailing punctuation and normalize whitespace.

The previously failed security alert query subsequently returned both expected alerts.

## 9. Historical Manual Agent Regression Results

These results were recorded using the earlier video fixture. The replacement video requires a fresh manual agent regression test.

| Question | Expected Result | Observed Status |
|---|---|---|
| How many times did the blue truck enter? | 2 distinct entries | PASS |
| Which frames support the loitering alert? | Frames 9 and 10 | PASS |
| Summarize the actual video in one sentence. | Summary derived from stored captions | PASS |
| When was a person observed in the video? | 8 seconds, frame 480 | PASS |
| Was a dog observed in the video? | No matching sampled captions | PASS |
| Show me all security alerts. | Both stored alerts | PASS after fix |

All six selected questions produced the expected results across the latest hybrid regression test and subsequent punctuation correction.

A complete regression rerun on the final revision is recommended.

### Experiment Summary

| Configuration | Correct Responses | Observed Pass Rate |
|---|---:|---:|
| Initial Llama 3.2:3B agent | 2/6 | 33.3% |
| Improved Qwen3:4B agent | 6/6 | 100% |
| Qwen3:1.7B two-stage agent | 2/5 | 40% |
| Hybrid agent before punctuation fix | 5/6 | 83.3% |
| Hybrid agent including punctuation retest | 6/6 | 100% |

These experiments used small functional test sets and different configurations. They are not controlled model comparisons or statistically representative accuracy measurements.

## 10. Scalability Benchmark

Synthetic workloads were generated to evaluate the computational performance of the rule-based processing pipeline.

### Execution Command

```powershell
python benchmark.py
```

### Observed Results

| Frames | Processing Time | Throughput |
|---:|---:|---:|
| 100 | 0.0011 seconds | 89,086.86 frames/sec |
| 1,000 | 0.0036 seconds | 278,512.74 frames/sec |
| 10,000 | 0.0488 seconds | 204,785.43 frames/sec |

Processing times are rounded, while throughput values are taken from the recorded benchmark output.

### Benchmark Scope

The benchmark includes:

- Rule-based frame analysis.
- Context grouping.
- Security rule evaluation.

The benchmark excludes:

- Database read/write operations.
- Video decoding.
- BLIP inference.
- LLM inference.
- Network communication.
- Dashboard rendering.

These results represent a single synthetic in-memory benchmark and must not be interpreted as end-to-end video processing throughput.

## 11. Identified Issues and Resolutions

| Issue | Resolution |
|---|---|
| Duplicate event counting | Temporal event grouping |
| Incorrect LLM tool filters | Argument normalization |
| Slow large-model responses | Smaller model and deterministic routing |
| Context contamination | Separate data-source routing |
| Raw JSON tool responses | JSON tool-call fallback |
| Incorrect alert retrieval with punctuation | Question normalization |
| Pandas DLL loading failure | Dashboard redesigned using native Streamlit components |

## 12. AI-Assisted Testing and Development

ChatGPT assisted with:

- Designing test cases.
- Generating initial component implementations.
- Investigating incorrect outputs.
- Improving tool argument validation.
- Developing hybrid query routing.
- Resolving dashboard dependency issues.
- Preparing testing documentation.

The generated code was iteratively executed and evaluated in the local development environment.

## 13. Evaluation Limitations

- Small demonstration dataset.
- No annotated vision ground-truth dataset.
- No live drone integration testing.
- No controlled model comparison.
- No measured end-to-end latency benchmark.
- No comprehensive adversarial query evaluation.
- Limited coverage of unfamiliar question patterns.
- No independent fresh-environment installation test.

## 14. Conclusion

DroneGuard AI successfully demonstrates simulated observation processing, contextual event grouping, security alert generation, video caption retrieval and evidence-based querying.

The iterative testing process identified weaknesses in LLM-only reasoning and motivated the adoption of hybrid query routing.

The prototype demonstrates functional feasibility while maintaining explicit limitations and human verification requirements.
## 15. Final Agent Regression with Replacement Video

| Test | Result |
|---|---|
| Blue truck entry count | PASS - 2 distinct entries |
| Retrieve security alerts | PASS - 2 alerts |
| Loitering evidence | PASS - Frames 9 and 10 |
| Car observations | PARTIAL PASS - 17 matches retrieved, but response listed frame IDs instead of timestamps |
| Unknown object handling | PASS - No matching dog captions, with uncertainty |
| Video summarization | PASS - Grounded in sampled captions |

- Fully passed: 5/6
- Partially passed: 1/6
- Automated tests: 10/10 passed in 0.26 seconds.

The remaining limitation concerns LLM response formatting rather
than retrieval correctness.
