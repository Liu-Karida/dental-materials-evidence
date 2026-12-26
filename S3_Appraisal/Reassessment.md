# Reassessment of candidate reports for Section 3.1

The original map describes 16 purposively selected reports. The additional series in Table 2 tests a narrower question under stated matching conditions. The two series answer different questions. Neither is a sample from which to estimate the frequency of a design or the probability of clinical benefit.

This record describes the initial 135 source checks before the [additional stratified audit and targeted search](Extension/README.md). Table 2 now includes five further experiments outside S1 and three from S1 records without earlier text assessments. The [complete matched series](Extension/Comparisons.tsv) supersedes the original subset for analysis of the 13 laboratory reports. S1, the original S3 ledgers and their claim checks are preserved to reconstruct the selection history.

## Trace a decision

1. [Rescreening ledger](Rescreen_1937.tsv) lists all 1,937 records by S1 rank and PMID. Read the question, unit, comparison and limitations alongside the disposition. A record without a verified match is not evidence that no such comparison exists in the full article.
2. [Source checks](Source_checks.tsv) lists 48 targeted checks, including the six articles added during this revision. Links identify the original article and the public JATS XML. SHA256 refers to the publisher text archived by PMC. Each retrieved XML file matched the original source hash. Earlier locators are retained to help find material in the papers. This check did not extend to every image, supplement or participant record.
3. [Case decisions](Case_decisions.tsv) gives the role of each original report, an alternative and the reason for retaining or adding the case. Numbers in the alternative column are article references unless marked as search ranks.
4. [Matched arms](Matched_arms.tsv) lists paired means in source precision and the arithmetic difference, nano minus comparator. The rows include additional outcomes used to check interpretation. Differences have no common clinical scale. Lower wear, lower roughness and higher failure stress measure different properties.
5. [Checks on conclusions](Claim_checks.tsv) describes twelve changes of comparator, endpoint, restriction or evidence source. These are qualitative challenges to specific statements. The [31 retention scenarios](Robustness.tsv) concern the original report map and judgments only.

## What was reconsidered

[Review methods and author statement](../README.md#review-methods-and-author-statement)

The first pass checked identity across the search, passage and full-text tables and examined title, question, design, unit and comparator for patient, device, silver, particle-grade, loading, geometry and exposure terms. An additional pass included the recorded results, reasons, gaps and limitations to flag comparisons omitted from a title or summary, mechanical endpoints and potential clinical evidence. Descriptions of children, extracted teeth, donors and animal implants require different interpretations. A clinical term alone cannot establish a human treatment effect. Searches used both the earlier ADD and the other labels. Earlier decisions and the sign or statistical significance of a result were not eligibility requirements. The outcomes were visible during this retrospective exercise.

For the principal caries question, a substitute would need a direct childhood silver comparison with a recoverable whole-child definition. For implants, it would need a comparable assigned coating contrast with failures represented in the success denominator and the availability of later readings traceable to that cohort. Neither question can be resolved using animal, specimen, biofilm or short-term stability measurements alone. The separate [supplementary search](../S7_Clinical/README.md) supplies the direct clinical alternatives. The laboratory extension does not raise the number of clinical ratings.

For the matched laboratory series, check the following within each pair.

* A dental formulation or treated dental substrate, with the same base, identified additive and nominal proportion. When the liquid differs, compare only within that liquid.
* Explicit micro and nano grades of that constituent, by report or stated dimensional range. Do not equate commercial product labels, surface coating versus no coating or less versus more porosity with this contrast. These are nominal categories. Available size measurements do not verify dispersion during use.
* Directly tabulated arm means for mechanical failure strength or stress, or for tissue loss from wear. This restriction avoids reading approximate values from graphs. Hardness, stiffness, roughness, pH, cell responses and deposition alone address other questions. Additional outcomes from a qualifying report can test whether conclusions depend on the endpoint.
* Retain discordant and inconclusive results. Note uncertainties about replication and material changes. Do not infer superiority from means or equivalence from a nonsignificant comparison.

The initial 48 source checks were selected for relevance or ambiguity, including boundary cases, possible clinical substitutes and exposure comparisons. They were not a random validation sample. The ledger records the level of checking. Its cue categories are overlapping text signals and the role column gives one disposition per record. Source decisions incorporate judgment and take precedence over cue labels. Unchecked articles could contain missed arms, especially when summaries were incomplete. The historical availability field concerns an earlier access check.

## Follow-up of all 87 remaining arm comparisons

The [individual decisions](Arm_review_87.tsv) cover 87 follow-up comparisons. The archived eligibility reasons refer to each study’s materials, doses, and reported outcomes.

Each report has one primary reason for exclusion from Table 2. Several criteria can fail together. Counts describe the assigned reasons, not the prevalence of design features. No checked comparison supplied a replacement for either clinical trial.

| Reason | Reports | Why the comparison was set aside |
| --- | ---: | --- |
| Dose | 34 | Presence or amount of an additive varies without a matched larger grade. |
| Composition | 19 | The compound, matrix or payload changes. |
| Treatment | 15 | Processing, surface treatment, conditioning or geometry changes. |
| Product | 13 | Different products lack documented matching of the base and dose. |
| Scale | 3 | The dimensions compared do not span the two required grades. |
| Endpoint | 3 | No eligible failure strength or wear loss for the contrast. |

### Comparisons that might be mistaken for matches

* At rank 2531, chitosan at 20 and 131 nm provides a within-material comparison. Both sizes are below one micrometre. For 131 nm the bond strength paragraph gives 12.5 MPa and Table 3 gives 13.3 MPa. No value was chosen. At rank 5523 all specified gold diameters are also below one micrometre. The group definitions for Bb and Cb differ from the corresponding microscopy captions. Size range alone excludes both studies irrespective of those reporting discrepancies. Rank 2954 instead compares millimetre fibre lengths.
* At rank 4538, Table 1 includes both zirconia grades, but nanozirconia occupies 5–30 wt% and microzirconia 40–60 wt%. The silica grade also changes. A fixed total filler fraction does not fix each constituent's loading. At rank 3198, even the equal 10 wt% arms compare different substances, Biosilicate and hydroxyapatite.
* At rank 6631 the abstract and methods describe ZnO differently. Only one ZnO preparation is identifiable. A difference in terminology does not create a second arm. At rank 7376 the rabbit experiment changes surface preparation, with no human implant denominator.

### Source versions and scope

The Article and Retrieval fields link to the available article or its persistent record. Locator points to relevant sections or tables and can include earlier S1 pointers. Historical observations in the main ledger remain separate from the current Reason field. The 84 matching files include 73 PMC XML records, eight PDFs and three HTML files. A file match verifies bytes only. At rank 36 the complete [preprint](https://doi.org/10.20944/preprints202508.1545.v1) and [journal abstract](https://pubmed.ncbi.nlm.nih.gov/43125654/) agree on the four strength groups. The final journal text was unavailable. No discrepancy in the preprint is attributed to the published paper.

At rank 1570 the Manchester accepted manuscript matched the title and DOI but differed in file hash. Table 1 provided the formulations. At ranks 7064 and 7915 the checks used PMC HTML and a university copy of the journal PDF, respectively, without a byte comparison. Source checks concern the eligibility decision. They do not certify every number, image or supplementary file. No article file is distributed with this ledger.

## Why the added reports matter

Of 380 earlier ADD entries, four had original citations [27, 52, 71, 125]. Three more now contribute to Table 2 [29–31]. The table also revisits two HOLD records [28, 32] for restricted descriptive use. Original reservations remain visible. The printed-resin paper supports comparing the two powder grades at both concentrations, without relying on its disputed comparison with unfilled resin. For the titania study only the pure micro and nano rows of Set 1 enter the comparison. Printed values come from three readings, with the independent sample count unresolved. Excluding both HOLD records removes the smoother but weaker resin example. The other three experiments still measure properties under laboratory conditions.

A previous CONTEXT record [33] illustrates what changes when the comparator is conventional powder of unverified size. It is outside Table 2. The original Table 2 gives P = 0.895 for the direct comparison. Separate comparisons against no medication cannot answer that question. The clinical outcomes of interest remain unmeasured.

S1 preserves the four historical citation links. Use the Journal column in the current ledger to locate all ten links, including the six new citations. Table 2 supplements the original 16 examples. It does not change the original 33 reconstruction candidates, 12 judgments, number of figures or any trial outcome.

## Reproduce the checks

From the extracted archive root run `python -B S3_Appraisal/rescreen.py` with Python 3.12 and assertions enabled. Then run `python -B S3_Appraisal/verify_arms.py` to check the 87 decisions, identifiers, counts and file-hash fields. Both scripts read local files only by default. The optional `--write` flag regenerates the ledger from the archived records, rules and recorded source decisions in a working copy. The script checks identifiers, labels, source links, case membership and arithmetic. It cannot verify a paper's content independently or quantify selection bias. Recheck against the linked original tables for substantive review.
