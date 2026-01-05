import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

INP = Path("data/processed/counts_cleaned.tsv")
df = pd.read_csv(INP, sep="\t")

gene_col = "gene_id"
count_cols = [c for c in df.columns if c != gene_col]

# Library size
libsize = df[count_cols].sum(axis=0).sort_values(ascending=False)

plt.figure()
plt.bar(libsize.index, libsize.values)
plt.xticks(rotation=90)
plt.ylabel("Total counts (library size)")
plt.title("Library size per sample")
plt.tight_layout()
plt.savefig("library_size.png")
plt.close()

# Simple log transform distribution (sanity)
log_counts = np.log2(df[count_cols] + 1)
plt.figure()
plt.boxplot([log_counts[c].values for c in count_cols], labels=count_cols)
plt.xticks(rotation=90)
plt.ylabel("log2(count+1)")
plt.title("Expression distribution per sample")
plt.tight_layout()
plt.savefig("logcount_boxplots.png")
plt.close()

print("Made: library_size.png, logcount_boxplots.png")
