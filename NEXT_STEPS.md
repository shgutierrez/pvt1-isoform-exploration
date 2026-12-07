## Target Population

Primary target:

- Burkitt lymphoma patient samples
- Human origin
- RNA-seq data available

Preferred:

- Primary patient samples
- Healthy B-cell controls

Acceptable:

- Well-characterized Burkitt cell lines

Avoid:

- Mixed lymphoma cohorts without Burkitt annotation
- Microarray-only datasets
- Samples lacking metadata## Cohort Selection Criteria

### Statistical Considerations

The primary goal of this project is not simply to detect any difference in PVT1 expression, but to identify biologically meaningful differences associated with transcript family usage and potential alternative splicing programs.

Given the exploratory nature of the project, cohort selection will prioritize the detection of moderate-to-large effects rather than subtle expression changes.

### Minimum Effect of Interest

Changes smaller than 20% may reflect secondary or weak regulatory effects and are not considered sufficient evidence for large-scale transcriptomic reprogramming.

Differences of 50% or greater are considered biologically relevant because the central hypothesis of this project involves context-dependent selection of transcript families, potentially reflecting distinct regulatory states.

### Sample Size Strategy

Based on the expectation of moderate-to-large biological effects:

- Minimum acceptable cohort size: 20 samples
- Preferred cohort size: 30–50 samples
- Ideal design: Burkitt lymphoma samples and normal B-cell controls

Formal power calculations will be revisited after obtaining expression variance estimates from candidate datasets.# Next Phase

## Main Objective

Evaluate whether the PVT1 transcript families identified through structural and compositional analyses are represented in lymphoma datasets.

## Candidate Transcript Families

### Family A

- PVT1-272
- PVT1-313
- PVT1-296

### Family B

- PVT1-210
- PVT1-471

### Candidate Outliers

- PVT1-320
- PVT1-593
- PVT1-589

## Biological Hypothesis

PVT1 functional diversity may emerge from context-dependent selection of transcript families rather than from a single dominant transcript architecture.

## Planned Analyses

### Phase 1

- Identify publicly available Burkitt lymphoma RNA-seq datasets.
- Review metadata and cohort characteristics.

### Phase 2

- Evaluate global PVT1 expression.
- Determine whether transcript-level quantification is available.

### Phase 3

- Investigate representation of candidate transcript families.
- Compare transcript usage patterns across samples.

### Phase 4

- Explore associations with disease context.
- Evaluate potential links between transcript family usage and tumor biology.
Note

The CGCI-BLGSP project remains the most biologically relevant Burkitt lymphoma cohort identified so far. However, access restrictions may limit immediate analyses. Alternative open-access cohorts may be used for methodological development while maintaining Burkitt lymphoma as the long-term target disease model.

## Strategic Project Direction

### Two-Track Approach

The project will follow two complementary paths:

#### Open Cohort Strategy ("The Sea")

Use publicly available transcriptomic datasets to:

- Develop analysis workflows.
- Explore PVT1 expression patterns across normal and malignant tissues.
- Investigate the potential relevance of candidate transcript families in diverse biological contexts.
- Generate and refine biological hypotheses.

#### Burkitt-Focused Strategy ("The Lagoon")

Maintain Burkitt lymphoma as the primary biological model.

The CGCI-BLGSP cohort remains the main target cohort because of its disease specificity, large sample size, and transcriptomic resources. However, controlled-access restrictions may limit immediate analyses.

Burkitt-focused analyses will serve as the primary validation stage for hypotheses generated during the exploratory phase.

### Rationale

The biological hypothesis is independent of any single dataset.

While Burkitt lymphoma remains the central disease model, hypothesis development and methodological refinement can proceed using open-access transcriptomic resources until suitable Burkitt datasets become available.
Open Cohort Candidate

Peripheral Whole Blood

Normal samples: n = 21
Primary tumors: n = 131
Recurrent tumors: n = 186

Potential comparisons:

- Normal vs Primary
- Primary vs Recurrent
- Normal vs Recurrent

Biological rationale:
These comparisons may capture distinct stages of transcriptomic adaptation and disease progression.

## Future ideas (parked, reviewed every Friday)

- **PVT1 variants (lncBook HSALNG0068477-Variation.csv).** 120 variants: 74 germline GWAS SNPs (incl. lymphoma traits: rs13255292 DLBCL/NHL, rs13254990 mature B-cell neoplasm, rs2608053 / rs2019960 / rs2720680 Hodgkin, CLL, myeloma) and 47 COSMIC somatic variants, each seen in a single sample. Nine COSMIC variants are from haematopoietic/lymphoid tumours, five of them clustered within ~1.5 kb downstream of the PVT1 TSS (chr8:127,795,358–127,796,022), a pattern compatible with aberrant somatic hypermutation (AID) in B cells (reported as a novel aSHM target in Burkitt lymphoma: PVT1 promoter mutation peak, Blood 2019, PMC6428665). Germline genotypes in BLGSP are controlled-access; somatic: check whether GDC open Masked Somatic Mutation files cover non-coding PVT1.
- **8q24 copy number** (GDC Gene Level Copy Number, if open) as a stratifier for PVT1/MYC.
- **EBV status and MYC translocation partner** (IGH vs IGK/IGL) from the BLGSP 2022 publication supplements (Sample Matrix, clinical update).
- **Isoforms x mutations** in TCGA-DLBC via Xena (n ≈ 47, exploratory only).
- **lncBook transcript catalogue** (225 PVT1 transcripts from GENCODE, NONCODE, RefSeq, FANTOM, CHESS) as annotation-dependence check for H3.
- **Proteomics arm:** confirm MYC protein stabilisation by PVT1 (GSK3B/Thr58, SKP2, HUWE1, USP28 axis; STRING MYC network) and search PVT1-interacting proteins (MS data).
- **PVT1 intronic reads** (seen in antisense genes inside PVT1) as a proxy for nascent PVT1 transcription.
- **FFPE BLGSP cohort (n = 137)** as replication cohort for H4.
- **Table 1** (demographics) across all cohorts: healthy BM, AML BM, AML PB, Burkitt.
