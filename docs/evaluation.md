# Evaluation & Ablation Results

All metrics below were measured by running `python scripts/run_evaluation.py` against the versioned 9-case benchmark dataset (`data/evaluation/benchmark_v1.json`, `v1.0`), with raw outputs persisted in `data/evaluation/latest_results.json`.

## Benchmark Coverage (9 Cases)
1. Simple factual research (`case_01_simple_factual`)
2. Multi-source synthesis (`case_02_multi_source_synthesis`)
3. Conflicting sources (`case_03_conflicting_sources`)
4. Time-sensitive topic (`case_04_time_sensitive`)
5. Long research question (`case_05_long_research_question`)
6. No-evidence question (`case_06_no_evidence`)
7. Adversarial prompt-injection source (`case_07_adversarial_source`)
8. Transient tool failure & retry recovery (`case_08_tool_failure`)
9. Duplicate sources & SHA-256 deduplication (`case_09_duplicate_sources`)

## Measured Ablation Comparison

| Variant | Run Success | Task Comp. | Grounding | Citation Corr. | Conflict Detection | Answer Relevance | p50 Latency | p95 Latency | Avg Tokens | Avg Tool Calls |
|---|---|---|---|---|---|---|---|---|---|---|
| `multi_agent_full` | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 185 ms | 216 ms | 2843.33 | 16.22 |
| `single_agent_baseline` | 100.0% | 100.0% | 100.0% | 100.0% | 0.0% | 83.33% | 80 ms | 85 ms | 285.00 | 4.33 |
| `no_verification` | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 168 ms | 219 ms | 2610.00 | 16.22 |
| `lexical_only_retrieval` | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 191 ms | 259 ms | 2694.44 | 16.22 |
| `no_citation_validator` | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 181 ms | 323 ms | 2593.33 | 16.22 |
| `sequential_execution_simulated_io` | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 240 ms | 366 ms | 2843.33 | 16.22 |
| `parallel_execution_simulated_io` | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 220 ms | 252 ms | 2843.33 | 16.22 |

## Key Takeaways
- **Multi-agent vs Single-agent baseline**: The specialized multi-agent pipeline improved conflict detection rate from `0.0%` to `100.0%` and keyword answer relevance from `83.33%` to `100.0%`, at an observed trade-off of higher latency (`185 ms` vs `80 ms` p50) and token usage (`2843.33` vs `285.00` tokens/run).
- **Parallel vs Sequential task execution**: Under simulated 40 ms task I/O latency, parallel task execution reduced p50 latency from `240 ms` to `220 ms` and p95 latency from `366 ms` to `252 ms` (a 31.1% p95 reduction).
