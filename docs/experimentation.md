# DroneGuard AI — Experimentation Results

## 1. Objective

Evaluate agent reliability, context management, vision-language processing and scalability through iterative experimentation.

## 2. LLM and Agent Experiments

| Configuration | Correct Responses | Pass Rate |
|---|---:|---:|
| Llama 3.2:3B baseline | 2/6 | 33.3% |
| Improved Qwen3:4B | 6/6 | 100% |
| Qwen3:1.7B two-stage agent | 2/5 | 40% |
| Hybrid agent before punctuation fix | 5/6 | 83.3% |
| Hybrid agent including punctuation retest | 6/6 | 100% |

### Key Findings

- Llama produced incorrect tool arguments and missing filters.
- Qwen3:4B with improved prompts and validation performed better but experienced significant response delays.
- Qwen3:1.7B reduced model resource requirements but introduced context contamination and tool-calling issues.
- Hybrid routing improved reliability through deterministic retrieval, argument normalization and source separation.

## 3. Context Management Experiment

| Metric | Result |
|---|---:|
| Input frames | 10 |
| Distinct events | 8 |
| Truck entry observations | 3 |
| Distinct truck entries | 2 |
| Security alerts | 2 |

Temporal event grouping prevented duplicate truck entry counting.

## 4. Vision-Language Model Experiment

**Model:** Salesforce BLIP Image Captioning Base

| Metric | Result |
|---|---:|
| Sample image inference time | 4.24 seconds |
| Video duration | 33.79 seconds |
| Original frame rate | 24 FPS |
| Sampling interval | 2 seconds |
| Indexed observations | 17 |
| Captions mentioning cars | 17 |
| Captions mentioning parking | 12 |

BLIP successfully generated searchable captions. However, caption accuracy was not independently validated against annotated ground truth.

## 5. Scalability Experiment

| Input Frames | Processing Time | Throughput (frames/sec) |
|---:|---:|---:|
| 100 | 0.0011 s | 89,086.86 |
| 1,000 | 0.0036 s | 278,512.74 |
| 10,000 | 0.0488 s | 204,785.43 |

This synthetic benchmark measures in-memory rule-based analysis, context grouping and alert evaluation. It excludes database operations, video decoding, VLM inference and LLM inference.

## 6. Final Evaluation

- Automated tests: 10/10 passed.
- Automated test execution time: 0.26 seconds.
- Final manual agent regression: 5/6 fully passed and 1/6 partially passed.
- Partial failure: Correct car observations were retrieved, but the response provided frame IDs instead of timestamps.

## 7. Innovative Improvements

- Hybrid deterministic and LLM-based query routing.
- Context-aware event deduplication.
- Evidence-linked security alerts.
- Separation of simulated observations and actual video captions.
- Extractive video summarization.
- Uncertainty-aware responses and human verification recommendations.

## 8. Limitations

The experiments use small functional test sets and are not controlled model comparisons. No statistically representative accuracy or end-to-end real-time performance claims are made.

## 9. Conclusion

The final hybrid architecture balances local resource constraints, evidence-based retrieval and functional reliability.

For detailed test cases and evaluation methodology, refer to [Testing and Evaluation](testing.md).