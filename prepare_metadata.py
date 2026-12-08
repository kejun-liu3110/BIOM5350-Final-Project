python3 - <<'PY'
import gzip
import csv
import re
from collections import Counter

# Read clinical labels from GEO metadata
with gzip.open("GSE164416_series_matrix.txt.gz", "rt") as f:
    for line in f:
        if line.startswith("!Sample_title"):
            titles = next(csv.reader([line], delimiter="\t"))[1:]
            break

sample_groups = {}
for title in titles:
    match = re.fullmatch(
        r"Islets_(DP\d+)_(ND|IGT|T2D|IFG|T3cD)", title
    )
    if not match:
        raise ValueError(f"Unexpected sample title: {title}")
    sample_groups[match.group(1)] = match.group(2)

# Read sample IDs from the count matrix
with open("GSE164416_DP_htseq_counts.txt") as f:
    sample_ids = f.readline().strip().split("\t")[1:]

# Check that the samples match
missing = [s for s in sample_ids if s not in sample_groups]
if missing:
    raise ValueError(f"Unmatched samples: {missing}")

# Keep only the three groups of interest
included = [
    s for s in sample_ids
    if sample_groups[s] in ("ND", "IGT", "T2D")
]

# Save the metadata
with open("sample_metadata.tsv", "w") as f:
    writer = csv.writer(f, delimiter="\t")
    writer.writerow(["sample_id", "condition"])
    for sample in included:
        writer.writerow([sample, sample_groups[sample]])

print("Total samples in count matrix:", len(sample_ids))
print("Included samples:", len(included))
print("Group counts:", dict(Counter(sample_groups[s] for s in included)))
print("Saved sample_metadata.tsv")
PY
head sample_metadata.tsv