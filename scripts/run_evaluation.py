import json
from pathlib import Path

from app.evaluation.runner import run_ablation_suite


def main() -> None:
    report = run_ablation_suite()
    out_path = Path("data/evaluation/latest_results.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print("Variant Summary:")
    for item in report["ablations"]:
        print(
            f"- {item['variant_name']}: "
            f"success={item['run_success_rate']:.2%}, "
            f"task_comp={item['task_completion_rate']:.2%}, "
            f"grounding={item['claim_grounding_rate']:.2%}, "
            f"cit_corr={item['citation_correctness_rate']:.2%}, "
            f"conflicts={item['conflict_detection_rate']:.2%}, "
            f"relevance={item['answer_relevance_rate']:.2%}, "
            f"p50={item['p50_latency_ms']}ms, "
            f"tokens={item['avg_tokens_per_run']}"
        )


if __name__ == "__main__":
    main()
