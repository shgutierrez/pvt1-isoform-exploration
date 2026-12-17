# Results to date

**PVT1 isoform exploration — summary of findings**
Sheila Gutiérrez · last updated 17 December 2026

This file summarises what this project has tested and found so far. Every result below comes
from a notebook in `notebooks/`, and the raw numbers, figures and caveats live there. The
analysis uses only open-access data; no controlled-access dataset was used.

---

## 1. What the project set out to do

PVT1 is a long non-coding RNA at 8q24, immediately downstream of *MYC*, annotated with more
than 400 transcripts in GENCODE v47. Most published work treats it as a single gene. This
project asks whether its **isoform composition** — in particular which promoter is used —
carries information that total PVT1 expression hides, and whether that information relates to
*MYC* in haematological malignancies.

The work ran in three phases:

1. **Acute myeloid leukaemia** (Beat AML), as a didactic phase to build the pipeline.
2. **Burkitt lymphoma** (CGCI-BLGSP), where the PVT1–*MYC* relationship was tested in depth.
3. **Diffuse large B-cell lymphoma**, where isoform-level quantification became possible.

---

## 2. Data

| Cohort | Disease | Samples used | Data level | Notebooks |
| --- | --- | --- | --- | --- |
| GDC BEATAML1.0-COHORT | AML | 19 healthy BM, 215 AML BM at diagnosis, 177 PB at diagnosis | Gene (STAR-Counts, GENCODE v36) | 01–03 |
| GDC CGCI-BLGSP | Burkitt lymphoma | 134 patients (frozen, primary tumour) | Gene | 04, 06–08 |
| GDC CGCI-BLGSP (CNV) | Burkitt lymphoma | 99 patients | Gene-level copy number (WGS, AscatNGS) | 05 |
| GDC CGCI-BLGSP (miRNA) | Burkitt lymphoma | 132 patients | miRNA-seq | 09 |
| UCSC Xena Toil (TCGA + GTEx) | DLBCL, normal tissues | 42 DLBCL, 91 EBV-LCL, 69 spleen, 93 whole blood | Transcript (RSEM, GENCODE v23) | 11 |
| GEO GSE337531 | DLBCL (FFPE) | 60 of 184 runs | Transcript (own Salmon run, GENCODE v47) | 10, 12 |

Quality control rules were fixed before looking at PVT1 and applied unchanged to every cohort:
exclude a sample above 50 % mitochondrial TPM; exclude a library above 50 % rRNA-like reads;
always include the unassigned-read fraction (`N_noFeature`) as a covariate. See
`METHODOLOGY.md`.

---

## 3. Main findings

### 3.1 PVT1 level in AML

PVT1 is **not** higher in AML bone marrow at diagnosis than in healthy donor bone marrow
(median 2.83 vs 2.44 TPM, Mann–Whitney p 0.185, n 215 vs 19). What differs is **dispersion**:
the log2 PVT1/*MYC* ratio has a standard deviation of 0.31 in healthy marrow and 1.35 in AML
(Brown–Forsythe p < 0.0001), driven largely by *MYC* variability. The healthy group is small
and unpaired, so from notebook 03 onwards it is used only as a descriptive reference.

A high-PVT1 tail (13 of 215 samples above the Tukey fence of 6.28 TPM) is **not** explained by
trisomy 8 or 8q24 gain. It is enriched for *KMT2A* rearrangements (4 of 13 versus 13 of 202).

### 3.2 PVT1 is higher in *KMT2A*-rearranged AML

Tested as a pre-registered one-sided hypothesis in an **independent** peripheral-blood cohort
at diagnosis (177 patients, 11 *KMT2A*-rearranged, no patient overlap with the marrow cohort):
median PVT1 3.24 vs 2.41 TPM, Mann–Whitney p 0.023, probability of superiority 0.68. An
exploratory check suggests the effect follows the rearrangement rather than monocytic lineage
(*KMT2A*-r 3.24 vs monocytic non-*KMT2A* 1.98, p 0.049), but both groups have n = 11.

This is the clearest positive finding in the project. There is no published evidence that PVT1
is a direct *KMT2A*-fusion target, so the most likely route is convergence on the 8q24 axis.

### 3.3 PVT1–*MYC* coupling in Burkitt lymphoma

Burkitt lymphoma carries *MYC* translocations in essentially every case, and the variant
translocations t(2;8) and t(8;22) break **inside** PVT1. The hypothesis was that PVT1–*MYC*
coupling, present in healthy tissue, is lost in disease.

In 134 Burkitt patients the correlation is absent: Spearman rho −0.07 (95 % CI −0.24 to 0.10,
p 0.39), and 0.03 after adjusting for the unassigned-read fraction. It is robust to restricting
to classic Burkitt (n 113, rho −0.09) and to excluding patients with any 8q24 copy-number
alteration (n 90, rho −0.05). Copy-number gains are rare: PVT1 gain in 6 of 98 patients and
*MYC* gain in 8.

The comparison with healthy marrow (rho 0.42, n 19, Fisher z p 0.049) is **cross-cohort and
cross-tissue**, so it is reported as indicative only and does not support the hypothesis on its
own.

### 3.4 PVT1/*MYC* ratio differs between Burkitt clinical variants

Within Burkitt only, the log2((PVT1+1)/(*MYC*+1)) ratio adjusted for library composition is
higher in endemic than in sporadic paediatric cases (−0.02 vs −0.76, Mann–Whitney p 0.002,
n 106 vs 18; p 0.008 in classic Burkitt only). Sporadic cases have both lower PVT1 and higher
*MYC*.

Tested against an empirical null of 1,000 expression-matched lncRNA/mRNA ratio pairs, the
observed effect sits at the 96.9th percentile (empirical p 0.062). So it is **not** a
composition artefact, but it is also not exceptional against its own null. It is reported as
suggestive and awaiting replication in the FFPE cohort.

T-cell infiltration was ruled out as the explanation: a CD3E+CD2 score is unrelated to PVT1
(rho −0.04), does not differ between variants (p 0.96), and leaves the result unchanged
(p 0.003).

### 3.5 PVT1 isoform composition in DLBCL

Transcript-level analysis required running Salmon on raw reads. Two routes were used.

**UCSC Xena (notebook 11).** GENCODE v23 contains only 20 of the 426 PVT1 transcripts in v47,
and only **one** of them starts at the PVT1b promoter, with a median of 0 % in every group. The
exon 1a versus 1b comparison is therefore impossible in this resource. The promoter-proximal
share (all transcripts starting near the canonical TSS) is 17.8 % in DLBCL, 13.1 % in spleen
(p 0.0005) and 33.1 % in EBV-transformed lymphocytes. The largest contrast is between cultured
cells and tissues, not between tumour and normal. Internal transcription start sites dominate
everywhere (82 % in DLBCL).

**Own Salmon quantification of GSE337531 (notebooks 10 and 12).** Sixty FFPE DLBCL libraries
were quantified from the first 10 million read pairs each against GENCODE v47. The isoform
composition is remarkably stable across patients:

| PVT1 TSS group | Mean share | SD |
| --- | --- | --- |
| Exon 1a (canonical) | 31.7 % | 4.5 |
| PVT1b (p53-responsive) | 9.3 % | 2.5 |
| Intron 1, upstream of the p53 response element | 7.0 % | 1.8 |
| Internal TSS (≥ 56 kb into the gene) | 48.6 % | 4.4 |
| Other upstream | 3.6 % | 1.4 |

The 1a/(1a+1b) ratio has a median of 0.77 (range 0.63–0.88), replicating the pilot of five
samples exactly.

**An FFPE degradation control was run before any biological test**, with its decision rule
written first: all correlations between TSS-group shares and library quality metrics were
|rho| ≤ 0.17, in the wrong direction for 5′ degradation, with no batch effect (p 0.21–0.46).
A uniform 5′ loss affecting all samples equally would not be detected by this control, so the
absolute internal-TSS level is not interpreted as biology.

### 3.6 Two pre-registered null results in DLBCL

Both tests were specified, with their directions, before being run.

| Test | Prediction | Observed | Empirical p |
| --- | --- | --- | --- |
| PVT1b share vs p53 target score (200 HALLMARK_P53_PATHWAY genes) | Positive | rho +0.048 | 0.60 |
| Exon 1a share vs *MYC* | Positive | rho −0.164 | 0.84 (one-sided) |

Both are null. Neither moves towards the prediction when the two lowest-mapping libraries are
removed (n 58: −0.020 and −0.130) or when PVT1 read depth is added as a covariate (+0.044 and
−0.070). The negative sign for *MYC* was not predicted and is not interpreted; it sits well
within the null distribution.

The limit on power is explicit: with the observed single-gene null spread (SD 0.125), only a
correlation above roughly +0.2 would have been detectable at n = 60. PVT1b varies little
between patients (SD 2.5 percentage points) and is estimated from a few hundred PVT1 reads per
sample.

---

## 4. Methodological findings

These are the most transferable results of the project.

1. **PVT1 correlations with protein-coding genes need an expression-matched empirical null.**
   A partial Spearman correlation adjusted for library composition still carries a systematic
   positive bias: the null median was +0.06 across all 12,739 expressed protein-coding genes,
   and +0.29 for a 200-gene signature. A "MYC activity" association of rho 0.31 with p 0.0003
   in Burkitt turned out to sit at empirical p 0.21 — an artefact. When the literature panel
   was recalibrated against an expression-matched null, only *CDKN1A* survived (1.6th
   percentile, empirical p 0.032), and the positive associations with *FOXP1*, *CCNG2* and
   *CDC20* did not.
2. **The unassigned-read fraction is a strong confounder for this gene.** PVT1 rises with it
   within a single library batch. Several correlations flipped sign once it was included.
3. **A positive control can fail for an interpretable reason.** The *MYC* ⊣ miR-150 ⊣
   *MYB*/*ZDHHC11* axis did not reproduce in the Burkitt miRNA-seq data (correlations 0.00 and
   0.07), because miR-150 tracks T-cell content (CD3E rho 0.65) rather than *MYC* activity.
   Because the control failed, the PVT1–miRNA tests it was meant to license were not run.
4. **Library chemistry separates samples before biology does.** Fifteen Burkitt patients had
   two files each; the extra file had a much lower unassigned-read fraction and much lower
   PVT1, consistent with polyA versus total-RNA selection. Cross-cohort comparisons of absolute
   PVT1 level are not interpretable for this reason.
5. **Verify read counts, not just mapping rates.** One Salmon run looked merely "low quality"
   at 12.7 % mapping; a separate run had silently been quantified from a truncated download.
   Checking `num_processed` in `meta_info.json` against the expected read count is now part of
   the pipeline.

---

## 5. Limitations

- No cohort exceeded 215 samples; most analyses ran at n = 60 to 134. Small-n caveats are
  recorded in each notebook.
- No multiple-testing correction was applied; alpha was 0.05 per test by design, with empirical
  nulls used in place of correction where the question allowed.
- GSE337531 has no public clinical annotation (cell of origin, outcome, *TP53* status), so p53
  activity had to be inferred from expression.
- Isoform-level analysis of Burkitt lymphoma is impossible with open data: BLGSP reads are
  controlled-access, and only gene-level counts are open.
- Per-patient EBV status and *MYC* translocation partner are not in the public BLGSP sample
  matrix or supplement, which blocked several planned stratifications.

---

## 6. What we intend to continue

- **lncRNA–protein interactions in lymphoma.** The original motivation for the isoform work was
  that different PVT1 isoforms may bind different proteins. No ChIRP-MS or RAP-MS dataset
  exists for PVT1 in lymphoma; the only published pulldown is in osteosarcoma. Candidate
  routes are ENCODE eCLIP via ENCORI/POSTAR3 and the PRIDE proteome PXD004936.
- **Endemic Burkitt, malaria and AID.** Chronic *P. falciparum* exposure drives B-cell
  activation and AID overexpression, and the PVT1 promoter is a confirmed target of aberrant
  somatic hypermutation in Burkitt lymphoma. A first test on open gene-level data — *AICDA*
  versus PVT1 by clinical variant, with an empirical null — is feasible. Per-patient malaria
  exposure data is likely controlled-access.
- **EBV and *TP53* in the clinical-variant finding.** Sporadic Burkitt cases, which are mostly
  EBV-negative and carry more *TP53* mutations, had the lower PVT1/*MYC* ratio. Whether less
  p53 activity means less PVT1b is testable with a p53 target score and *CDKN1A*, stratified by
  variant, with both directions pre-registered.
- **Remaining Burkitt questions.** *MYC* versus *CDKN1A*; the PVT1–*CDKN1A* partial correlation
  adjusted for *MYC* and infiltration; and whether the *MKI67* relationship is a purity effect.
  These run on data already downloaded.
- **FFPE replication.** The 137 FFPE Burkitt libraries were reserved from the start as a
  replication cohort for the clinical-variant result.

---

## 7. Notebook index

| Notebook | Content |
| --- | --- |
| `01_qc_cohorts.ipynb` | QC rules and their application to the AML cohorts |
| `02_clinical_annotation.ipynb` | Linking GDC identifiers to Beat AML clinical data |
| `03_hypothesis_tests.ipynb` | H1 (AML vs healthy), dispersion, high-PVT1 tail, H5 (*KMT2A*) |
| `04_burkitt_h4.ipynb` | Burkitt QC, library batches, PVT1–*MYC* coupling, demographics |
| `05_burkitt_cnv_8q24.ipynb` | Gene-level copy number at PVT1 and *MYC* |
| `06_burkitt_literature_panel.ipynb` | Literature-derived gene panel, partial correlations |
| `07_burkitt_pvt1_myc_ratio.ipynb` | PVT1/*MYC* ratio by clinical variant, with empirical null |
| `08_burkitt_myc_activity.ipynb` | *MYC* activity score, and the expression-matched null that invalidated it |
| `09_burkitt_mirna.ipynb` | miRNA-seq, the failed positive control, purity checks |
| `10_h3_dlbcl_pilot.ipynb` | Salmon pilot on five DLBCL libraries, PVT1 TSS groups |
| `11_h3_xena_dlbc.ipynb` | Xena transcript-level PVT1 composition, DLBCL vs GTEx |
| `12_h3_block1_scaleup.ipynb` | 60 DLBCL libraries: QC, degradation control, two null tests |

Supporting scripts are in `scripts/`; the methods and conventions are in `METHODOLOGY.md`;
planned work is in `NEXT_STEPS.md`.
