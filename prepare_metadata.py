
"""
BIOM 5350 Final Project
Prepare sample metadata for GSE164416 RNA-seq analysis.

This script:
1. Reads sample information from the GEO series matrix.
2. Extracts sample IDs and clinical conditions.
3. Selects ND, IGT, and T2D samples.
4. Matches metadata to the RNA-seq count matrix.
5. Saves sample_metadata.tsv for DESeq2 analysis.
"""

from pathlib import Path
import gzip
import csv
import re
from collections import Counter


# Step 1: Define data directory and file paths

data_dir = Path.home() / "P00_Final_Project_Data"

metadata_file = data_dir / "GSE164416_series_matrix.txt.gz"
counts_file = data_dir / "GSE164416_DP_htseq_counts.txt"
output_file = data_dir / "sample_metadata.tsv"

# Check that the input files exist
for file in [metadata_file, counts_file]:
    if not file.exists():
        raise FileNotFoundError(f"Required file not found: {file}")


# Step 2: Read sample titles from GEO metadata

with gzip.open(metadata_file, "rt") as f:
    for line in f:
        if line.startswith("!Sample_title"):
            titles = next(
                csv.reader([line], delimiter="\t")
            )[1:]
            break
    else:
        raise ValueError("Sample titles not found in GEO metadata.")


# Step 3: Extract sample IDs and clinical conditions

sample_groups = {}

for title in titles:
    match = re.fullmatch(
        r"Islets_(DP\d+)_(ND|IGT|T2D|IFG|T3cD)",
        title
    )

    if not match:
        raise ValueError(f"Unexpected sample title: {title}")

    sample_id, condition = match.groups()

    if sample_id in sample_groups:
        raise ValueError(f"Duplicate sample ID: {sample_id}")

    sample_groups[sample_id] = condition


# Step 4: Read sample IDs from RNA-seq count matrix

with open(counts_file, "r") as f:
    header = f.readline().strip().split("\t")

if header[0] != "ensembl":
    raise ValueError("Unexpected count matrix format.")

sample_ids = header[1:]

# Verify that every count matrix sample has metadata
missing = [
    sample_id
    for sample_id in sample_ids
    if sample_id not in sample_groups
]

if missing:
    raise ValueError(f"Unmatched samples: {missing}")


# Step 5: Select samples for differential expression analysis

# Include:
# ND  = Non-diabetic
# IGT = Impaired glucose tolerance
# T2D = Type 2 diabetes

# Exclude IFG and T3cD samples from this analysis.

included = [
    sample_id
    for sample_id in sample_ids
    if sample_groups[sample_id] in ("ND", "IGT", "T2D")
]


# Step 6: Save sample metadata

# Preserve the order of samples in the count matrix.

with open(output_file, "w", newline="") as f:
    writer = csv.writer(f, delimiter="\t")

    writer.writerow(["sample_id", "condition"])

    for sample_id in included:
        writer.writerow([
            sample_id,
            sample_groups[sample_id]
        ])


# Step 7: Print summary for verification

group_counts = Counter(
    sample_groups[sample_id]
    for sample_id in included
)

print("Total samples in count matrix:", len(sample_ids))
print("Included samples:", len(included))
print("Group counts:", dict(group_counts))
print("Saved metadata to:", output_file)
