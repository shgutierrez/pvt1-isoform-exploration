"""
Extract PVT1 TPM from each sample of a cohort (GDC STAR - Counts files)
and save a table with one row per sample.

Built step by step on 2026-12-01 using the normal cohort (n = 21).

Usage (inside ~/linfoma_lncRNA, after `conda activate bioinfo`):
    python scripts/extract_pvt1_expression.py
"""

from pathlib import Path

import pandas as pd

# Which cohort to process and where to save the result
GROUP = "normal"
SAMPLES_DIR = Path("cohorts") / GROUP / "samples"
OUTPUT = Path("resultados") / f"{GROUP}_pvt1_expression.csv"


def pvt1_tpm(path):
    """Read one STAR - Counts file and return the PVT1 TPM."""
    # sep="\t": tab-separated columns
    # comment="#": skip the "# gene-model: GENCODE v36" line
    table = pd.read_csv(path, sep="\t", comment="#")
    # Boolean mask: True only on the PVT1 row
    pvt1 = table[table["gene_name"] == "PVT1"]
    # .iloc[0] takes the number out of the one-row table
    return pvt1["tpm_unstranded"].iloc[0]


# List sample files in order, skipping hidden entries (such as .git)
files = [f for f in sorted(SAMPLES_DIR.iterdir()) if not f.name.startswith(".")]
print(f"{len(files)} files found in {SAMPLES_DIR}")

# One row (dictionary) per sample
rows = []
for f in files:
    rows.append({"sample_id": f.name, "group": GROUP, "pvt1_tpm": pvt1_tpm(f)})

# Build the table and save it
df = pd.DataFrame(rows)
print(df["pvt1_tpm"].describe())

OUTPUT.parent.mkdir(exist_ok=True)
df.to_csv(OUTPUT, index=False)
print(f"Table saved to {OUTPUT}")
