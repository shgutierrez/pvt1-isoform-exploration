# Methodology

Working conventions for this project, so that anyone can reproduce the analyses
and follow the reasoning behind each decision.

## Notebook conventions

1. **Explain before computing.** Each notebook starts with a Markdown cell stating its goal,
   the data it uses and the metrics it reports.
2. **Record every conclusion in Markdown.** Whenever a result leads to a conclusion or a decision
   (for example, excluding a sample or choosing a threshold), add a Markdown cell right after the
   output that states what was observed, how it was interpreted and what was decided.
3. **Validate on a known case first.** Before applying a function to a whole cohort, run it on one
   sample whose values were already checked by hand, and confirm it reproduces them.
4. **Cross-check counts.** Compare the number of samples seen by different tools
   (for example `ls | wc -l` in the shell and `len(files)` in Python) before analysing.
5. **English for code and documentation.** Variable names, function names, comments,
   notebook text and repository documents are written in English.
6. **Version code, not raw data.** Code, notebooks, figures and small result tables are committed.
   Raw GDC files stay local; each cohort's `manifest.tsv` records where they came from.

## Sample quality control (GDC STAR - Counts, peripheral blood)

Metrics computed per sample (`notebooks/01_qc_coortes.ipynb`):

- `reads_in_genes`: sum of `unstranded` counts over genes (the `N_*` summary rows excluded),
  a measure of sequencing depth.
- `pct_mito`: share of total TPM assigned to mitochondrial genes (`MT-*`).
  Because TPM always sums to one million per sample, a very high mitochondrial share compresses
  the TPM of every nuclear gene, PVT1 included. High values also suggest degraded RNA or stressed cells.

### Exclusion criterion

Samples with **`pct_mito` > 50%** are excluded.

- Defined on the normal cohort (2026-12-01), **before** comparing PVT1 between cohorts,
  and applied unchanged to all cohorts.
- The criterion depends only on sample quality, never on PVT1 values.
- There is no universal mitochondrial threshold for bulk RNA-seq. The value was chosen from the
  observed distribution: in the normal cohort 20 samples range from 24% to 36% and one sample
  lies at 88%. A data-driven alternative (median + 3 × MAD, about 35.6% here) was considered and
  rejected because, with n = 21 and a narrow distribution, it would also exclude a sample (36.5%)
  with no other sign of poor quality.
- Excluded samples and the reason for exclusion are reported in the QC notebook.
