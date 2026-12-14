from app.evaluation.runner import evaluate_variant, run_ablation_suite


def test_nine_case_benchmark_passes_quality_gates() -> None:
    summary = evaluate_variant(variant_name="multi_agent_full")
    assert summary.cases_total == 9
    assert summary.run_success_rate == 1.0
    assert summary.task_completion_rate == 1.0
    assert summary.citation_correctness_rate == 1.0
    assert summary.conflict_detection_rate == 1.0
    assert summary.answer_relevance_rate >= 0.90

    by_id = {c.case_id: c for c in summary.case_results}
    assert by_id["case_07_adversarial_source"].injection_sanitized is True
    assert by_id["case_09_duplicate_sources"].deduplicated_sources >= 1
    assert by_id["case_08_tool_failure"].run_status == "COMPLETED"
    assert by_id["case_06_no_evidence"].run_status == "COMPLETED"


def test_ablation_suite_measures_differences() -> None:
    report = run_ablation_suite()
    by_name = {a["variant_name"]: a for a in report["ablations"]}
    assert "multi_agent_full" in by_name
    assert "single_agent_baseline" in by_name
    assert (
        by_name["multi_agent_full"]["conflict_detection_rate"]
        >= by_name["single_agent_baseline"]["conflict_detection_rate"]
    )
    assert (
        by_name["parallel_execution_simulated_io"]["p50_latency_ms"]
        <= by_name["sequential_execution_simulated_io"]["p50_latency_ms"] + 50
    )
