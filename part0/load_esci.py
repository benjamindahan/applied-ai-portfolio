from pathlib import Path

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parent.parent
EXAMPLES_PATH = REPO_ROOT / "data" / "esci" / "shopping_queries_dataset_examples.parquet"

examples = pd.read_parquet(EXAMPLES_PATH)
examples = examples[
    (examples["small_version"] == 1) & (examples["product_locale"] == "us")
]

print("query_id uniques:", examples["query_id"].nunique())
print("lignes:", len(examples))
label_share = examples["esci_label"].value_counts(normalize=True).mul(100).round(2)
for label, share in label_share.items():
    print(f"{label}: {share:.2f} %")