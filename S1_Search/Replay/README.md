# How the screening records were recovered and checked

## Scope and provenance

This retrospective audit documents a coverage check for a narrative review. Each row represents a database record. No prospective systematic review protocol was registered.

* **Recovered directly.** The original screen_rules.py is unchanged, including the dated rules, comments and record-specific adjustments. Its SHA-256 is a0a80156a9cbb61e37e9587eb449c728df22b03a18a97705c5c94b18da9e022c. The dated XML batches, an intermediate metadata table, the classification output, the ledger script, the article text inventory and the assessment files were available for verification.
* **Extracted for this release.** ledger_adjustments.py retains the decision and cue edits from lines 57–76 and 79–87 of publishlog.py, wrapped in a function without its local dependencies. Earlier bibliography numbers in its comments and link notes belong to that working version. Use PMIDs for identity. The archived source file digest is 91eab9181086603150ecaaee3191de7b190a12eb9e878304229559d6050e6602.
* **New audit materials.** replay_screen.py reimplements the relevant XML parsing and orchestration. PMID_inputs.tsv, Stage_codes.tsv, Review_inputs.tsv, check_records.py and these notes were prepared during recovery. They document retrospective reconstruction.

## Two levels of verification

From S1_Search/Replay, use Python 3.12 with the standard library. The first command works offline with this package alone.

    python -B check_records.py

This checks file hashes, identifiers, transitions and decision counts. It does not reclassify text. For a new classification, export the PMIDs in PMID_inputs.tsv from PubMed in PubMed XML format, in batches if needed. Put only .xml or .xml.gz files containing this complete PMID set in one folder. The input order is restored by PMID. Use a fresh output path.

    python -B replay_screen.py /path/to/xml_folder --out replayed.tsv
    python -B check_records.py replayed.tsv

For the archived run, 44 compressed PubMed XML files covered 7,917 unique PMIDs. Rank, PMID and the archived OpenAlex retraction flag (23 positive flags) come from PMID_inputs.tsv. The flag is a historical input, not a current assessment of publication status. All other text and indexing inputs are parsed from the supplied XML. The fingerprint covers the PMID, rank, title, abstract, publication types, MeSH descriptors, keywords, notice types and flag, in that order. The parser uses the same whitespace normalization as the source workflow. The classifier does not read expected decisions to compute predictions. It reads Selection.tsv only afterwards for comparison.

No raw abstracts, article bodies or proprietary article files are distributed here. A new retrieval can differ because PubMed updates records. A changed fingerprint triggers a nonzero exit even when the code agrees. Missing, extra or repeated PMIDs stop the run. The replay restores decisions on a fixed record list, not the historical search ranking, retrieval routes or full-text availability. Never apply these rank-specific exceptions to another search.

## Routing decisions and exceptions

The code uses ordered text and indexing rules. Publication notices, article type, application, material and outcome cues affect routing. I1–I4 indicate human, in vivo, laboratory or unclear design signals for follow-up. B denotes background or case reports, H unresolved records and X reports set aside as independent evidence. The Reason field in Selection.tsv gives the code label. These are triage categories, not clinical evidence grades.

The base classifier already contains a prior discrepancy exception. It flagged 5,759 candidates. Further rules and record-specific revisions changed 133 codes. Subsequent ledger edits changed 14 codes, including version pairs and possible duplicates. One rank (2537) changed at both stages. In total, 146 distinct records differed from the base code. Stage_codes.tsv preserves all three stages. The final routes comprise 5,706 candidates, 1,149 background or case reports, 715 unresolved records and 347 set aside. Replaying archived XML matched all 7,917 input fingerprints and all recorded ranks, PMIDs, routes, codes and three cue fields. Reproducing a decision does not validate its scientific correctness.

## Full-text screening of 1,937 reports

The author searched and screened in batches from early November 2026, completed screening on 23 December and consolidated the search results on that date. This interval comes from the author's account. The date in PubMed_query.tsv identifies the archived coverage check. It cannot date each retrieval or reading. The 9 December Europe PMC searches and the 24 December supplementary PubMed searches are separate records.

The passage and full-text decisions are linked by PMID and rank. File availability varied by report.

Assessment_1937.tsv records the earlier passage-level screening. The later input files joined identifiers, the report title, the available PubMed abstract and ordered article sections with an end marker. The reader supported sequential 12,000-character windows. These are separate from the earlier selected excerpts. The archived input inventory groups the records into four queues of 487, 487, 486 and 477 reports. Queue identifiers describe the organization of the text files and do not identify independent reviewers. The allocation script fixed the first 31 assignments, then cycled through the other reports ordered by length and rank. Each report went to one queue. Review_inputs.tsv records the queues and the archived text digests. The Words field counts whitespace-separated words in the stored sections. It does not measure model tokens.

Body_review_1937.tsv records the question, design, unit, comparator, outcome, limitations, reasons, source locations and gaps. ADD (380) identifies a possible source, CONTEXT (290) a background lead, HOLD (1,176) a comparison withheld and EXCLUDE (91) an exclusion from that comparison set. A hold need not indicate a flawed study. The later classification differed from the immediately preceding decision for 1,472 records. The earlier initial decision is a different field. Only journal_reference indicates citation in the review. The archived record and input checks covered all 1,937 text digests and structured assessment files. The version field describes article retrieval.

[Review methods and author statement](../../README.md#review-methods-and-author-statement)

### Language of the historical records

Some original notes and code comments are in Chinese. The labels 同题 and 可能同队列 flag shared titles and possible cohort overlap, respectively. The English route, code and reason fields in Selection.tsv identify the classifications. Stage_codes.tsv records changes by PMID and rank. In the Chinese link notes, 版本 denotes a publication version, 来信 denotes correspondence and 预印本 denotes a preprint. Letter suffixes identify linked groups, not evidence grades. The original scripts are preserved to allow checks of the recorded file hashes.
