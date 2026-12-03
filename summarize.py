from pathlib import Path
import csv
import json
from datetime import datetime

ROOT = Path(__file__).resolve().parent
RUNS_DIR = ROOT / "runs"
OUTPUT_FILE = ROOT / "runs_summary.csv"

def read_results(csv_path):
    with open(csv_path, "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        return list(reader)

def to_float(value):
    try:
        return float(str(value).strip())
    except (ValueError, TypeError):
        return None

def summarize_run(run_dir):
    result_files = list(run_dir.rglob("results.csv"))

    if not result_files:
        return None

    results_file = result_files[0]
    rows = read_results(results_file)

    if not rows:
        return None

    accuracy_key = "metrics/accuracy_top1"
    loss_key = "val/loss"

    # Cari epoch dengan Top-1 accuracy tertinggi
    valid_accuracy = [
        (i, to_float(row.get(accuracy_key)))
        for i, row in enumerate(rows)
        if to_float(row.get(accuracy_key)) is not None
    ]

    if valid_accuracy:
        best_index = max(valid_accuracy, key=lambda x: x[1])[0]
        best_metric = "Top-1 Accuracy"
    else:
        valid_loss = [
            (i, to_float(row.get(loss_key)))
            for i, row in enumerate(rows)
            if to_float(row.get(loss_key)) is not None
        ]

        if valid_loss:
            best_index = min(valid_loss, key=lambda x: x[1])[0]
            best_metric = "Validation Loss"
        else:
            best_index = len(rows) - 1
            best_metric = "Tidak tersedia"

    best_row = rows[best_index]

    weights = list(run_dir.rglob("weights/best.pt"))

    return {
        "run": str(run_dir.relative_to(RUNS_DIR)),
        "total_epoch": len(rows),
        "best_epoch": best_row.get("epoch", best_index + 1),
        "best_metric": best_metric,
        "top1_accuracy": to_float(best_row.get(accuracy_key)),
        "top5_accuracy": to_float(
            best_row.get("metrics/accuracy_top5")
        ),
        "validation_loss": to_float(best_row.get(loss_key)),
        "best_pt": "Ada" if weights else "Tidak ada",
        "best_pt_path": str(weights[0]) if weights else "",
    }

def main():
    summaries = []

    for directory in sorted(RUNS_DIR.iterdir()):
        if not directory.is_dir():
            continue

        summary = summarize_run(directory)

        if summary:
            summaries.append(summary)

    if not summaries:
        print("Belum ditemukan file results.csv.")
        return

    with open(
        OUTPUT_FILE, "w", newline="", encoding="utf-8-sig"
    ) as f:
        writer = csv.DictWriter(
            f, fieldnames=summaries[0].keys()
        )
        writer.writeheader()
        writer.writerows(summaries)

    print("\n===== RINGKASAN TRAINING YOLO =====\n")

    for item in summaries:
        print(f"Run             : {item['run']}")
        print(f"Total epoch     : {item['total_epoch']}")
        print(f"Best epoch      : {item['best_epoch']}")
        print(f"Top-1 Accuracy  : {item['top1_accuracy']}")
        print(f"Top-5 Accuracy  : {item['top5_accuracy']}")
        print(f"Validation Loss : {item['validation_loss']}")
        print(f"Best.pt         : {item['best_pt']}")
        print("-" * 40)

    print(f"\nFile ringkasan tersimpan: {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
