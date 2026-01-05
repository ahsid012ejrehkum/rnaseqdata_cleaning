import pandas as pd
import numpy as np
from pathlib import Path

RAW = Path("data/raw")
OUT = Path("data/processed")
OUT.mkdir(parents=True, exist_ok=True)

# Update this filename to the unzipped .txt name you get
infile = RAW / "GSE293054_raw_counts_ILC_transfer.txt"

# 1) Load (GEO raw counts matrices are commonly tab-delimited) :contentReference[oaicite:3]{index=3}
df = pd.read_csv(infile, sep="\t")

# Expect: first col = gene ID, rest = samples
gene_col = df.columns[0]
df = df.rename(columns={gene_col: "gene_id"})

# 2) Force numeric for count columns
count_cols = [c for c in df.columns if c != "gene_id"]
df[count_cols] = df[count_cols].apply(pd.to_numeric, errors="coerce").fillna(0).astype(int)

# 3) Drop duplicate genes by summing counts (common safe choice)
df = df.groupby("gene_id", as_index=False)[count_cols].sum()

# 4) Remove all-zero genes
df = df.loc[df[count_cols].sum(axis=1) > 0].copy()

# 5) Filter low-expression genes (tweak thresholds later)
# Keep genes with >=10 counts in at least 2 samples
mask = (df[count_cols] >= 10).sum(axis=1) >= 2
df_filt = df.loc[mask].copy()

# Save
df.to_csv(OUT / "counts_nozeros.tsv", sep="\t", index=False)
df_filt.to_csv(OUT / "counts_cleaned.tsv", sep="\t", index=False)

print("Saved:")
print(" -", OUT / "counts_nozeros.tsv")
print(" -", OUT / "counts_cleaned.tsv")
print("Rows original:", len(pd.read_csv(infile, sep="\t")))
print("Rows nozeros:", len(df))
print("Rows cleaned :", len(df_filt))
