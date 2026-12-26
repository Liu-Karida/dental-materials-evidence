# Do nanoscale structures confer clinical benefits in dental materials? A critical narrative review

Supplementary data and code for a critical narrative review. The clinical examples and the separate laboratory comparisons address different questions. A report can contribute more than one outcome, and two reports can describe the same trial.

## Supplementary files

### [S1. Search and screening](S1_Search/README.md)

The PubMed search returned 7,917 records, including 5,706 candidates. The archive links passage screening to 1,937 full-text assessments and documents how the screening decisions can be checked.

### [S2. Cited sources](S2_Sources/README.md)

The index links 130 references to source identifiers and 43 contextual publications to the sections in which they are discussed.

### [S3. Appraisal and laboratory comparisons](S3_Appraisal/README.md)

The files trace 16 illustrative reports and 12 outcome judgments across 10 clinical reports. The laboratory extension includes an audit of 300 records and 42 comparisons from 13 reports.

### [S4. Numerical reconstruction](S4_Reconstruction/README.md)

Fitted rate constants, modeled release curves, and sensitivity to rounding support Figure 6a. The verification script also checks clinical denominators and source links.

### [S5. Clinical and laboratory data](S5_Panels/README.md)

The tables distinguish study arms, analytical units, and visits. Conditional scenarios examine restoration pairing, missing follow-up, and caries arrest.

### [S6. Figure sources and credits](S6_Maps/README.md)

The files contain captions, plotting inputs, source code for Figures 1–8, and attributions for seven source images from five publications.

### [S7. Targeted clinical searches](S7_Clinical/README.md)

Two supplementary searches cover 65 records on silver regimens and 113 on implant coatings. Screening decisions and checks of selected reports are linked by record number and PMID.

## Reading the records

The Journal column gives the reference number in the manuscript. [References.tsv](S2_Sources/References.tsv) lists the 130 cited sources in order of first citation. Use the bibliographic key, PMID or DOI to identify the same report across files. Numbers in primary-source locators refer to the cited publications.

The data are aggregate summaries. Scenario calculations vary assumptions about unobserved outcomes. They do not recover individual patient trajectories. The [image credit table](S6_Maps/Credits.tsv) identifies the terms for each reused panel.

## Verification

Run `python -B verify_all.py` from the extracted archive with Python 3.12 or later and assertions enabled. The eight offline checks test record links, arithmetic, saved screening rules, and source image hashes. They cannot validate scientific judgments or reconstruct the complete search history. See [the screening audit](S1_Search/Replay/README.md) and [the figure build notes](S6_Maps/Typeset/README.txt).

## Review methods and author statement

### Section 2.1

OpenAI ChatGPT and Codex (including GPT-6) assisted with preliminary record screening, bibliographic linkage, identification of contextual sources (S2), supplementary search construction and screening checks (S3, S7), exclusion-analysis scripts, and Python/TikZ plotting code. The author independently screened the primary full-text corpus and verified titles, abstracts, and selected full texts from supplementary searches. All authors take joint responsibility for study selection, clinical sensitivity analyses, and scientific interpretations. Incomplete model and prompt logs limit full computational reproducibility of the AI-assisted screening steps (S1).

### Clinical risk-of-bias assessment (Section 2.2)

One author initially assessed the risk of bias for 12 clinical outcomes across 10 reports. The other two authors reviewed each judgment, and all three authors confirmed the final ratings. See [S3](S3_Appraisal/README.md) for the rationale for each judgment.

### Limitations as reported in Section 5

Purposive selection of the 16 illustrative reports, first-page retrieval limits, AI-assisted preliminary screening, and incomplete reading-date or initial-source logs for three reports [92, 109, 113] constrain comprehensive coverage: seven illustrative reports and three clinical assessments were common to the archive and PubMed results. Their union covered 13 reports and nine assessments but neither complete pair of linked clinical reports.

### Declaration of Generative AI and AI-assisted technologies in the writing process

The author used OpenAI ChatGPT and Codex (including GPT-6) for translation and language editing, paying personally without third-party support.

Research and figure assistance is described in Section 2.1. Codex also helped check calculations and prepare tables. All microscopy images came from cited reports.

The author reviewed and edited the manuscript. All authors take full responsibility for its content, including all scientific judgments.
