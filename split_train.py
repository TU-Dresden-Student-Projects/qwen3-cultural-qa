"""Write the training files without the dev questions.

Usage:
    python split_train.py train_dataset_mcq.csv train_dataset_saq.csv

The dev split holds whole question templates: every country, both languages and both formats of a
question. This script removes all of them from the training files and writes
train_mcq_without_dev.csv and train_saq_without_dev.csv next to this script.
"""
import csv
import json
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
key = json.load(open(os.path.join(here, "dev", "dev_key.json"), encoding="utf-8"))
dev_templates = {item["ID"] for item in key["saq"]}

for source, target in [(sys.argv[1], "train_mcq_without_dev.csv"), (sys.argv[2], "train_saq_without_dev.csv")]:
    with open(source, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = [row for row in reader if row["ID"] not in dev_templates]
        fields = reader.fieldnames
    with open(os.path.join(here, target), "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(target, len(rows), "rows")
