# AI Use Documentation: Prompt and Chat Interaction History

**BIOM 5350 Final Project — Differential Expression of Beta-Cell-Related Genes Across Glycemic States in Human Pancreatic Islets**

**Dataset:** GEO GSE164416  
**AI system:** ChatGPT (OpenAI)  
**Interaction period:** December 4–9, 2026  
**Purpose:** Document the development of the revised proposal and subsequent AI-assisted code review, results validation, and visualization refinement.

**Record accuracy:** This is a reconstructed, selected interaction log, not a verbatim transcript. Exact prompts below are reproduced from the accessible conversation or an earlier saved project interaction record. When my input was a screenshot rather than a written question, the question/intent is paraphrased and labeled as such. Suggested prompt formulations are not presented as messages I actually sent. ChatGPT provided example code and initiated some specific methodological suggestions; I executed the analyses and returned outputs for validation.

## 1. Presenting My Revised Project Proposal for Feedback

**My prompt (recorded wording):**

> “re-evaluate on whether this new project proposal will work”

**What I presented:** After receiving feedback that my earlier plan to compare statistical-significance thresholds did not establish a clear scientific hypothesis, I proposed studying differences in pancreatic-islet gene expression across glycemic conditions. I initially considered a comparison involving multiple datasets and wanted to evaluate its scientific value and feasibility.

**ChatGPT's feedback:** ChatGPT discussed the risks of cross-dataset comparisons, including different preprocessing, clinical-group definitions, and potential batch effects. It identified a focused single-cohort analysis as a more manageable option within the final-project timeline.

**Decision and follow-up:** I continued considering how to make the proposal hypothesis-driven and reproducible.

## 2. Asking for an Approach Based on Instructor Feedback and Project Guidelines

**My prompt (recorded wording):**

> “given these final project requirements and guidelines, reassess the proposal that we have and how we would approach it”

**What I supplied:** The final-project requirements, GEO project guide, instructor feedback, and implementation expectations.

**ChatGPT's response:** ChatGPT compared a two-dataset analysis with a simpler single-dataset approach and suggested focusing on GEO **GSE164416** to compare **non-diabetic (ND)**, **impaired glucose tolerance (IGT)**, and **type 2 diabetes (T2D)** samples. It proposed differential expression analysis with DESeq2 and a biologically defined gene panel, while explaining the limitations of cross-sectional bulk-islet data.

**My project decision:** I adopted the question: *Do beta-cell-related genes differ in expression among ND, IGT, and T2D pancreatic-islet samples?* The final analysis would use GSE164416 rather than attempt an extensive independent-dataset validation.

## 3. Beginning the Analysis and Checking the Downloaded Files

**My prompt (recorded wording):**

> “ok, guide me through how you would approach a project like this and double check the code for the first step to obtain the datasets, ”

**What I did:** I ran the dataset download and inspection commands in my CoCalc terminal and shared the outputs to confirm that the GEO count-matrix and series-metadata files were present and correctly formatted.

**ChatGPT's contribution:** Supplied example `wget`, decompression, and double-checked file-inspection commands. I ran those commands in CoCalc and checked the file contents.

**Validated result:** The count matrix contained 133 samples and gene identifiers in Ensembl format.

## 4. Preparing Sample Metadata and Checking Sample Inclusion

**My interaction:** I submitted terminal outputs while extracting sample labels from the GEO series matrix and matching them to count-matrix columns. These exchanges were primarily screenshots and output checks, with a series of written prompts to ask AI to double-check my output.

**Question/intent (paraphrased, not verbatim):** Check that my metadata processing and exclusion rules correctly retain the ND, IGT, and T2D donor groups and preserve count-matrix sample order.

**ChatGPT's contribution:** Supplied a Python metadata-generation example and discussed checking that the sample IDs matched the expression columns. I executed and inspected the processing in CoCalc.

**Validated result:** **95 included donors: 18 ND, 38 IGT, and 39 T2D**; 3 IFG and 35 T3cD samples were excluded. The resulting `sample_metadata.tsv` was used for DESeq2.

## 5. Reviewing the R Data Setup and DESeq2 Workflow

**My prompt (recorded wording):**

> “now that we have filtered the data, should the next step be in using R to run DESeq2 analysis, or if there are other steps that should be performed before? Also, check if the R codes are correct in running the DESeq2 analysis”

**What I did:** I loaded the gene-count matrix and sample metadata into my R notebook, checked that sample identifiers aligned, and executed the DESeq2 analysis in CoCalc.

**Question/intent (paraphrased, not verbatim):** Validate my R data import, group reference level, low-count filtering, DESeq2 design, and contrast definitions before I interpret the results.

**ChatGPT's contribution:** Double-checked and supplied suggested edits in R code, explained `design = ~ condition`, suggested checks such as `identical(colnames(counts), rownames(metadata))`, and helped explain the contrast specification. I executed the code and shared the resulting tables and summaries.

**Validated implementation:** `ND` was the reference level; genes with at least 10 reads in at least 3 samples were retained, leaving **25,656 genes**. DESeq2 was run with the model `~ condition`.

**Illustrative retrospective question:**

> “I have loaded the 95 samples and filtered the count matrix. Can you double-check my sample alignment, DESeq2 design, and comparisons to make sure they answer my project question?”

## 6. Validating DESeq2 Significance Thresholds and Comparison Results

**My interaction:** I shared screenshots of the DESeq2 `summary()` output, first at the default adjusted-p-value summary threshold and then using **0.05**.

**Question/intent (paraphrased, not verbatim):** Check whether the analysis ran as intended, whether the reported up- and downregulated gene counts were consistent, and which significance threshold should be presented in the final report.

**ChatGPT's contribution:** Explained the difference between the default summary threshold and `alpha = 0.05`, and helped interpret the results without treating statistically nonsignificant estimates as evidence of no difference.

**Validated results at adjusted p-value below 0.05:**

- **IGT vs ND:** 229 upregulated and 29 downregulated genes (258 total).
- **T2D vs ND:** 1,548 upregulated and 1,147 downregulated genes (2,695 total).

**Illustrative retrospective question:**

> “Here are my DESeq2 summaries. Can you verify the adjusted-p-value cutoff, the number of significant genes, and whether I am interpreting the two contrasts correctly?”

## 7. Validating and Interpreting the PCA Workflow

**My interaction:** I ran a variance-stabilizing transformation and generated a PCA plot in R; I sent a screenshot of the output to ChatGPT with a prompt asking it to double-check my code and output, suggest potential edits, and help interpret the results.

**Question/intent (paraphrased, not verbatim):** Validate the PCA output and determine how to describe the overlap between clinical groups.

**ChatGPT's contribution:** Reviewed the plot and cautioned that overlap between the three groups should not be described as clear clustering or separation. It explained that PCA explores sample variation rather than establishing differential expression or causality.

**Validated result:** PC1 explained **34%** and PC2 explained **21%** of the variance; ND, IGT, and T2D points overlapped considerably.

**Illustrative retrospective question:**

> “I generated this PCA plot using variance-stabilized counts. Can you check whether the plot is appropriate and help me interpret the substantial overlap between the ND, IGT, and T2D samples?”

## 8. Checking Gene Annotation and Troubleshooting Output Visibility

**My exact prompt:**

> “how should I check whether I have the required gene annotation package ready”

**What I shared:** A screenshot of the `requireNamespace("org.Hs.eg.db", quietly = TRUE)` check without an obvious printed result. After the package check, I ran the gene-symbol annotation code and submitted a table of mapped genes for review.

**ChatGPT's contribution:** Suggested explicitly printing the package-check result and supplied example annotation code using `org.Hs.eg.db` and `AnnotationDbi`.

**Validated result:** All seven panel genes were located: **INS, PDX1, MAFA, GCK, ABCC8, KCNJ11, SLC2A2**.

## 9. Checking the Gene-Specific DESeq2 Results and Initial ggplot

**My interaction:** I shared a seven-gene results table and my first ggplot of log2 fold changes for **IGT vs ND** and **T2D vs ND**, asking for feedback through a written prompt.

**Question/intent (paraphrased, not verbatim):** Validate that the gene-specific log2 fold changes and adjusted p-values were extracted correctly and that the visualization was an accurate representation of the findings.

**ChatGPT's contribution:** Checked the values and suggested improving the ggplot to visually distinguish statistically significant and nonsignificant gene comparisons. It provided revised plotting code using comparison colors and significance shapes.

**Validated results:** Among the seven predefined genes, **PDX1** and **SLC2A2** were significantly downregulated in **T2D vs ND**; no panel gene was significant in **IGT vs ND**.

**Illustrative retrospective question:**

> “I extracted the seven beta-cell-related genes and made an initial ggplot of their fold changes. Can you verify the table and suggest a clearer way to show which gene comparisons are statistically significant?”

## 10. Refining ggplot and Evaluating a Direct T2D-versus-IGT Contrast

**My interaction:** I ran the updated ggplot and submitted a screenshot. I also ran a direct **T2D vs IGT** DESeq2 contrast and shared the corresponding seven-gene results table.

**Question/intent (paraphrased, not verbatim):** Validate the visual encoding of statistical significance and assess how the direct comparison changed the scientific interpretation.

**ChatGPT's contribution:** Suggested the direct T2D-versus-IGT test to avoid treating a significant contrast versus ND and a nonsignificant contrast versus ND as proof of a difference between the two disease groups. It then supplied code for a three-comparison figure; I ran the analysis and checked its output.

**Validated direct-comparison findings:**

- **SLC2A2:** log2FC = −1.551; adjusted p = 9.06 × 10⁻¹⁵.
- **PDX1:** log2FC = −0.462; adjusted p = 0.0235.
- **INS:** log2FC = −0.512; adjusted p = 0.00958.

**Illustrative retrospective question:**

> “I've updated the ggplot to distinguish significant and nonsignificant results, and here is my T2D-versus-IGT contrast table. Can you verify the values and check whether including all three comparisons improves how I answer the hypothesis?”

## 11. Preparing the Analysis for Reproducible Submission

**What I did:** I organized my code and asked how to best package the existing CoCalc workflow so that the professor could reproduce it. I created a public GitHub repository, uploaded the notebook and scripts, and requested AI review of the metadata script and README.

**ChatGPT's contribution:** Explained the distinction between CoCalc and GitHub, spotted issues within existing coding documents and offered a standalone version of `prepare_metadata.py`, supplied a README, and recommended keeping the download steps in `download_data.sh`. It also pointed out that running a notebook successfully during development does not establish that it runs from a fresh kernel.

## AI Use and Responsibility Statement

ChatGPT helped assess the feasibility of the revised proposal; double-checked my code and intended approach; suggested a manageable dataset and methods; supplied examples for download commands, Python metadata processing, DESeq2 contrasts, annotation, and ggplot; and reviewed screenshots and output tables I submitted. **ChatGPT also proposed several next steps, including the direct T2D-versus-IGT contrast and certain visualization refinements.** I selected the final project direction, executed the analysis in CoCalc, reviewed the outputs, and assembled the submission. I am responsible for the scientific accuracy and reproducibility of the final work.

**Repository:** https://github.com/kejun-liu3110/BIOM5350-Final-Project  
**Dataset:** https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE164416
