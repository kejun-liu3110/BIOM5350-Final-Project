# BIOM 5350 Final Project — AI-Assisted Implementation Plan

**Project:** Differential Expression of Beta-Cell-Related Genes Across Glycemic States in Human Pancreatic Islets  
**Dataset:** NCBI GEO GSE164416  
**Analysis environment:** CoCalc (Python and R)  
**AI tool:** ChatGPT (OpenAI)  
**Public code repository:** https://github.com/kejun-liu3110/BIOM5350-Final-Project

## 1. Project proposal and feasibility assessment

After receiving instructor feedback that my earlier idea of comparing statistical significance thresholds lacked a sufficiently clear biological hypothesis, I proposed a revised project involving pancreatic-islet gene-expression datasets. I shared the revised proposal, instructor feedback, and final-project requirements with ChatGPT and asked for an assessment of its scientific rationale, feasibility, and computational scope.

A comparison across two independent datasets was considered, but differences in sample composition, preprocessing, and clinical metadata could complicate a reliable analysis within the project timeline. Following this feasibility review, I chose a focused reanalysis of **GSE164416**, which contains human pancreatic-islet RNA-seq data with multiple glycemic-status groups. The final project emphasizes a biologically defined question and a reproducible single-dataset workflow rather than an overly broad cross-study comparison.

**Research question:** Do genes associated with pancreatic beta-cell identity, glucose sensing, and insulin secretion exhibit different expression patterns among non-diabetic (ND), impaired glucose tolerance (IGT), and type 2 diabetes (T2D) donor groups?

**Hypothesis:** Some beta-cell-related genes show altered expression in T2D relative to ND, potentially with detectable differences in IGT. Because samples come from different donors, these comparisons assess associations and do not establish progression over time.

**Predefined gene panel:** `INS`, `PDX1`, `MAFA`, `GCK`, `ABCC8`, `KCNJ11`, and `SLC2A2`. The genes were selected for biological relevance, not because they produced statistically significant results.

## 2. Dataset and sample selection

The analysis uses the processed gene-level count matrix (`GSE164416_DP_htseq_counts.txt.gz`) and GEO series metadata (`GSE164416_series_matrix.txt.gz`). The files are downloaded into the CoCalc directory `~/P00_Final_Project_Data/`, with download commands documented in `download_data.sh`.

The full count matrix contains **133 samples**. Using clinical labels in the GEO metadata, the analysis retains **95 samples**: 18 ND, 38 IGT, and 39 T2D. Three impaired fasting glucose (IFG) samples and 35 type 3c diabetes (T3cD) samples are excluded to keep the comparison focused on the three selected groups.

The Python script `prepare_metadata.py` extracts sample IDs and conditions, checks that the IDs match the count-matrix columns, and produces `sample_metadata.tsv` in the same data directory.

## 3. Computational implementation

The workflow was organized into the following steps:

1. **Download and inspect input files.** Obtain the processed RNA-seq counts and GEO metadata; decompress the count matrix and check sample identifiers.
2. **Prepare and validate metadata.** Parse donor IDs and clinical groups using Python, exclude IFG and T3cD, and verify that the count matrix and metadata have matching sample IDs and ordering.
3. **Load data into R.** Import the expression matrix and metadata into the CoCalc R notebook (`final_project_analysis.ipynb`). Set ND as the reference level for `condition`.
4. **Filter low-expression genes.** Keep genes with at least 10 counts in at least three samples. The completed analysis retained **25,656 genes**.
5. **Fit the statistical model.** Use DESeq2 to estimate normalized expression differences with a negative-binomial model and the design formula `~ condition`.
6. **Test three contrasts.** Evaluate **IGT vs ND**, **T2D vs ND**, and **T2D vs IGT**. Use Benjamini–Hochberg adjusted p-values below **0.05** to classify statistically significant results. The direct T2D-versus-IGT contrast is important because significance in one comparison with ND, but not another, does not by itself establish a difference between IGT and T2D.
7. **Explore sample-level variation.** Apply variance-stabilizing transformation and generate a PCA plot to assess overlap and heterogeneity among clinical groups.
8. **Analyze predefined target genes.** Use `org.Hs.eg.db` and `AnnotationDbi` to map Ensembl IDs to gene symbols. Extract log2 fold changes and adjusted p-values for the seven-gene panel across all three contrasts.
9. **Create figures.** Use `ggplot2` to visualize estimated log2 fold changes, distinguish the three comparisons, and mark statistically significant results. Save the main figure as `figures/beta_cell_gene_comparisons.png`; retain the PCA as supporting evidence.
10. **Interpret and report results.** Summarize the observed differential-expression patterns, evaluate the initial hypothesis, and discuss limitations without making causal claims.

## 4. Validation and quality checks

I executed the terminal commands and R notebook in CoCalc and reviewed the resulting outputs. The principal checks were:

- Confirmation of **133 original samples** and **95 included donors**, with the intended ND, IGT, and T2D group counts.
- Confirmation that gene-count columns aligned exactly with metadata rows before fitting DESeq2.
- Verification of the gene-filtering rule, model formula, adjusted-p-value threshold, and the reported differential-expression counts.
- Inspection of the PCA plot rather than assuming that the groups would form clearly separated clusters.
- Verification that all seven selected gene symbols mapped to Ensembl identifiers and that gene-specific results matched the displayed output tables.
- A direct **T2D vs IGT** test to support claims about differences between those two groups.

The resulting analysis identified significant T2D-versus-ND decreases in `PDX1` and `SLC2A2`, and significant T2D-versus-IGT decreases in `PDX1`, `SLC2A2`, and `INS` within the predefined panel. No panel genes were statistically significant in IGT versus ND at adjusted p-value < 0.05. These findings are observations from the executed analysis, not assumptions used to design the project.

## 5. Limitations and interpretation rules

The study is a **cross-sectional reanalysis of bulk pancreatic-islet RNA-seq data**. The groups consist of different donors, so the results cannot show that expression changes occurred sequentially during progression from IGT to T2D. Islets contain multiple cell types, preventing the assignment of observed differences exclusively to beta cells. The model `~ condition` also does not adjust for possible donor-level or technical covariates such as age, BMI, medication use, islet composition, or batch effects. A nonsignificant adjusted p-value is not proof of no biological difference, and observed expression changes do not demonstrate altered insulin secretion or glucose transport directly.

## 6. Reproducibility and submission plan

The public GitHub repository contains the documented data-download workflow, Python metadata script, R analysis notebook, and README describing package dependencies, execution order, required data paths, and figure output. The original data are stored in `~/P00_Final_Project_Data/` on CoCalc, and the final write-up is submitted under `~/P00_Final_Project/` with the GitHub link.

The intended reproduction sequence is:

```bash
bash download_data.sh
python3 prepare_metadata.py
```

Then open `final_project_analysis.ipynb` in CoCalc, restart the R kernel, and run every cell in order. The workflow should reproduce the tables and figures without depending on objects retained from a previous interactive session. A successful interactive run alone does not substitute for this fresh-session check.

## 7. AI assistance and student responsibilities

I used ChatGPT to **assess the revised proposal against instructor feedback and course requirements**, evaluate the feasibility of the dataset and analytical scope, and help organize the implementation plan. ChatGPT also supplied example shell, Python, and R code; explained DESeq2 methods; suggested the direct T2D-versus-IGT comparison and visualization refinements; and reviewed the CoCalc screenshots and outputs I shared for interpretation and troubleshooting.

I selected the final project direction, ran the commands and analyses in CoCalc, checked outputs, and assembled the final submission. ChatGPT did not independently execute the analysis in my CoCalc environment. I remain responsible for verifying all code, numerical results, scientific claims, references, and reproducibility. This document records the implementation plan and roles; the separate prompt/chat-history record documents the underlying AI interactions and should not be misrepresented as a complete verbatim transcript if it is only a selection.
