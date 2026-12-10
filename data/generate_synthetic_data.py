"""Generate a synthetic dataset for the Call Center Quality Evaluation Platform case study.

Everything produced by this script is invented. The criteria, call reasons, vendors, agents,
evaluators, dates and answers do not come from any organization. Criteria sets, their sizes
and their weights are illustrative and do not reproduce the production configuration.

Output: one row per evaluation and criterion (long format), the shape used by the
conceptual DAX examples in ../examples/dax-conceptual.md.

Usage:
    python generate_synthetic_data.py              # writes synthetic-evaluations.csv next to this file
    python generate_synthetic_data.py --out other.csv
"""

import argparse
import csv
import random
from datetime import date, timedelta
from pathlib import Path

SEED = 2026

# Illustrative criteria: (id, criterion, error category, weight, allows N/A, requires N/A reason, partial credit)
CRITERIA = {
    "Service": [
        ("S01", "Greeting and identification", "Compliance", 1, False, False, True),
        ("S02", "Customer identity validated before account details", "Critical to the Customer", 1, True, True, False),
        ("S03", "Customer contact details confirmed", "Compliance", 2, True, False, False),
        ("S04", "Correct information given", "Critical to the Customer", 1, False, False, False),
        ("S05", "Need resolved in the first contact", "Critical to the Customer", 1, True, False, False),
        ("S06", "Correct procedure for account changes", "Critical to the Business", 1, True, True, False),
        ("S07", "Interaction recorded in the system", "Critical to the Business", 2, False, False, False),
        ("S08", "Courtesy and empathy", "Experience", 1, False, False, False),
        ("S09", "Clear language", "Experience", 1, False, False, False),
        ("S10", "Proper closing", "Compliance", 1, False, False, True),
    ],
    "Payment": [
        ("P01", "Greeting and identification", "Compliance", 1, False, False, True),
        ("P02", "Customer identity validated before account details", "Critical to the Customer", 1, False, False, False),
        ("P03", "Balance explained correctly", "Critical to the Customer", 1, False, False, False),
        ("P04", "Payment options offered correctly", "Critical to the Business", 2, True, False, False),
        ("P05", "Payment confirmation given", "Critical to the Business", 2, True, True, False),
        ("P06", "Courtesy and empathy", "Experience", 1, False, False, False),
        ("P07", "Clear language", "Experience", 1, False, False, False),
        ("P08", "Proper closing", "Compliance", 1, False, False, True),
    ],
}

CALL_REASONS = {
    "Service": ["Billing question", "Service interruption", "Account update", "New service request", "Meter inquiry"],
    "Payment": ["Payment arrangement", "Payment confirmation", "Balance inquiry"],
}

VENDORS = {"Vendor A": 0.62, "Vendor B": 0.68}          # synthetic baseline probability of "Met"
EVALUATOR_BIAS = {"EVAL-01": -0.06, "EVAL-02": 0.03,      # synthetic leniency or strictness,
                  "EVAL-03": 0.02, "EVAL-04": 0.00}       # so the calibration example has something to show
N_AGENTS_PER_VENDOR = 20
N_EVALUATIONS = 1200
START = date(2025, 1, 6)
WEEKS = 52
NA_REASONS = ["Not required by the call", "Caller was not the account holder", "Transferred before this step"]


def credit(answer: str) -> str:
    """Credit used in the score; empty for Not applicable, which is excluded."""
    return {"Met": "1", "Partially met": "0.5", "Not met": "0"}.get(answer, "")


def main(out: Path) -> None:
    rng = random.Random(SEED)
    agents = {v: [f"{v[-1]}-AGT-{i:03d}" for i in range(1, N_AGENTS_PER_VENDOR + 1)] for v in VENDORS}
    agent_skill = {a: rng.gauss(0, 0.05) for v in agents for a in agents[v]}

    rows = []
    for n in range(1, N_EVALUATIONS + 1):
        call_type = "Service" if rng.random() < 0.75 else "Payment"
        vendor = rng.choice(list(VENDORS))
        agent = rng.choice(agents[vendor])
        evaluator = rng.choice(list(EVALUATOR_BIAS))
        p_met = min(0.98, max(0.40, VENDORS[vendor] + agent_skill[agent] + EVALUATOR_BIAS[evaluator]))
        eval_date = START + timedelta(weeks=rng.randrange(WEEKS), days=rng.randrange(5))
        is_follow_up = rng.random() < 0.08

        answers = []
        for cid, name, category, weight, allows_na, needs_reason, partial in CRITERIA[call_type]:
            if allows_na and rng.random() < 0.15:
                answer = "Not applicable"
            elif rng.random() < p_met:
                answer = "Met"
            elif partial and rng.random() < 0.4:
                answer = "Partially met"
            else:
                answer = "Not met"
            reason = rng.choice(NA_REASONS) if answer == "Not applicable" and needs_reason else ""
            answers.append((cid, name, category, weight, answer, reason))

        has_error = any(a[4] == "Not met" for a in answers)
        if not has_error:
            status = "No error"
        else:
            status = rng.choices(["Notified", "Coaching given", "Re-evaluated"], weights=[0.3, 0.3, 0.4])[0]

        for cid, name, category, weight, answer, reason in answers:
            rows.append({
                "evaluation_id": f"EV-{n:05d}",
                "evaluation_date": eval_date.isoformat(),
                "call_type": call_type,
                "vendor": vendor,
                "agent_id": agent,
                "evaluator_id": evaluator,
                "call_reason": rng.choice(CALL_REASONS[call_type]) if cid.endswith("01") else None,
                "is_follow_up": str(is_follow_up).lower(),
                "follow_up_status": status,
                "criterion_id": cid,
                "criterion": name,
                "error_category": category,
                "weight": weight,
                "answer": answer,
                "na_reason": reason,
                "credit": credit(answer),
            })

    # one call reason per evaluation, repeated on every row of that evaluation
    reason_by_eval = {r["evaluation_id"]: r["call_reason"] for r in rows if r["call_reason"]}
    for r in rows:
        r["call_reason"] = reason_by_eval[r["evaluation_id"]]

    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows):,} rows for {N_EVALUATIONS:,} synthetic evaluations to {out}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, default=Path(__file__).with_name("synthetic-evaluations.csv"))
    main(parser.parse_args().out)
