# rnaseqdata_cleaning
## Data Cleaning & Preprocessing

Before differential expression analysis, RNA-seq data must be cleaned to ensure biological interpretability.

This project includes a small data-cleaning pipeline that demonstrates:

- handling missing values
- removing duplicated genes
- filtering unexpressed genes
- filtering low-expression genes

Files:
- `counts_matrix_messy.csv` – simulated raw data with common issues
- `clean_rnaseq_data.py` – data cleaning script
- `counts_matrix_cleaned.csv` – cleaned dataset used for analysis
