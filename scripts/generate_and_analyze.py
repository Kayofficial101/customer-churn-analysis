"""Generate and analyze a deterministic synthetic telecom churn dataset."""

from __future__ import annotations

import csv
import json
import random
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
OUTPUT_DIR = ROOT / "outputs"
VISUAL_DIR = ROOT / "visuals"
SEED = 20250830
CUSTOMERS = 7_043


def choose(rng: random.Random, values: list[str], weights: list[float]) -> str:
    return rng.choices(values, weights=weights, k=1)[0]


def generate() -> list[dict[str, object]]:
    rng = random.Random(SEED)
    rows: list[dict[str, object]] = []
    for index in range(1, CUSTOMERS + 1):
        contract = choose(rng, ["Month-to-month", "One year", "Two year"], [0.55, 0.25, 0.20])
        internet = choose(rng, ["Fiber optic", "DSL", "None"], [0.44, 0.40, 0.16])
        tenure = rng.randint(0, 72)
        tech_support = "No internet service" if internet == "None" else choose(rng, ["Yes", "No"], [0.44, 0.56])
        payment = choose(rng, ["Electronic check", "Bank transfer", "Credit card", "Mailed check"], [0.34, 0.23, 0.24, 0.19])
        senior = "Yes" if rng.random() < 0.16 else "No"
        monthly = 20 + (48 if internet == "Fiber optic" else 30 if internet == "DSL" else 0) + rng.uniform(-6, 30)
        monthly = round(max(18.0, monthly), 2)

        churn_probability = {"Month-to-month": 0.28, "One year": 0.10, "Two year": 0.035}[contract]
        if tenure < 6:
            churn_probability += 0.16
        if tech_support == "No":
            churn_probability += 0.09
        if internet == "Fiber optic":
            churn_probability += 0.07
        if payment == "Electronic check":
            churn_probability += 0.05
        if senior == "Yes":
            churn_probability += 0.035
        churn_probability = min(churn_probability, 0.78)
        churn = "Yes" if rng.random() < churn_probability else "No"

        rows.append(
            {
                "customer_id": f"TEL-{index:05d}",
                "gender": choose(rng, ["Female", "Male"], [0.50, 0.50]),
                "senior_citizen": senior,
                "tenure_months": tenure,
                "contract": contract,
                "internet_service": internet,
                "tech_support": tech_support,
                "payment_method": payment,
                "monthly_charges": monthly,
                "total_charges": round(monthly * max(1, tenure) * rng.uniform(0.94, 1.02), 2),
                "churn": churn,
            }
        )
    return rows


def rate(rows: list[dict[str, object]]) -> float:
    return sum(row["churn"] == "Yes" for row in rows) / len(rows)


def analyze(rows: list[dict[str, object]]) -> dict[str, object]:
    by_contract: dict[str, list[dict[str, object]]] = defaultdict(list)
    by_internet: dict[str, list[dict[str, object]]] = defaultdict(list)
    by_support: dict[str, list[dict[str, object]]] = defaultdict(list)
    for row in rows:
        by_contract[str(row["contract"])].append(row)
        by_internet[str(row["internet_service"])].append(row)
        by_support[str(row["tech_support"])].append(row)

    churned = [row for row in rows if row["churn"] == "Yes"]
    early_churn = sum(int(row["tenure_months"]) < 6 for row in churned) / len(churned)
    monthly_risk = sum(float(row["monthly_charges"]) for row in churned)
    return {
        "data_type": "synthetic",
        "seed": SEED,
        "customers": len(rows),
        "overall_churn_rate": round(rate(rows), 6),
        "contract_churn_rates": {key: round(rate(value), 6) for key, value in sorted(by_contract.items())},
        "internet_churn_rates": {key: round(rate(value), 6) for key, value in sorted(by_internet.items())},
        "tech_support_churn_rates": {key: round(rate(value), 6) for key, value in sorted(by_support.items())},
        "under_6_month_share_of_churn": round(early_churn, 6),
        "monthly_revenue_at_risk": round(monthly_risk, 2),
    }


def write_svg(summary: dict[str, object]) -> None:
    rates = summary["contract_churn_rates"]
    labels = ["Month-to-month", "One year", "Two year"]
    colors = ["#E07A3F", "#0F766E", "#375A7F"]
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="920" height="420" viewBox="0 0 920 420">',
        '<rect width="920" height="420" fill="#ffffff"/>',
        '<text x="55" y="55" font-family="Arial" font-size="28" font-weight="700" fill="#11233F">Churn rate by contract type</text>',
        '<text x="55" y="84" font-family="Arial" font-size="15" fill="#5B6577">Synthetic portfolio dataset · 7,043 customers</text>',
    ]
    for index, label in enumerate(labels):
        value = float(rates[label])
        y = 135 + index * 85
        width = value * 1400
        parts.extend(
            [
                f'<text x="55" y="{y + 26}" font-family="Arial" font-size="17" fill="#172033">{label}</text>',
                f'<rect x="230" y="{y}" width="{width:.1f}" height="36" rx="4" fill="{colors[index]}"/>',
                f'<text x="{245 + width:.1f}" y="{y + 25}" font-family="Arial" font-size="17" font-weight="700" fill="#172033">{value:.1%}</text>',
            ]
        )
    parts.append('<text x="55" y="395" font-family="Arial" font-size="13" fill="#5B6577">Generated by scripts/generate_and_analyze.py with fixed seed 20250830.</text>')
    parts.append("</svg>")
    (VISUAL_DIR / "churn_by_contract.svg").write_text("\n".join(parts), encoding="utf-8")


def main() -> None:
    DATA_DIR.mkdir(exist_ok=True)
    OUTPUT_DIR.mkdir(exist_ok=True)
    VISUAL_DIR.mkdir(exist_ok=True)
    rows = generate()
    with (DATA_DIR / "telecom_churn.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    summary = analyze(rows)
    (OUTPUT_DIR / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    write_svg(summary)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
