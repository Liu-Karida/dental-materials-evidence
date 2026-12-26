# Can a change of particle grade support the same claim under other conditions?

This extension addresses two different sources of uncertainty. An audit asks what the earlier screening may have missed **among records already retrieved**. A new search asks what the retrieval itself may have missed. The separate search recovered five eligible reports absent from S1 and three present in S1 without text assessment. None was in the 1,937-record frame.

## 1. How the 300 were drawn

The dated audit plan is preserved as recorded. The distributed screening ledger uses the manuscript’s citation and table numbers. The verification script checks the distributed ledger and the frozen sampling frame separately. Sampling ranks, PMIDs, decisions and study outcomes are unchanged.

The [local plan](Plan.md) fixes the inclusion conditions, seed, allocation and expansion rule. This is post hoc work. Two leads were known before the search. The timestamp records local preparation, without external registration. The [complete frame](Sample_frame.tsv) uses the prior [ledger](../Rescreen_1937.tsv) without changing its values. Its Source_level refers to the earlier stage. Match subsequent checks by rank and PMID in [Audit_300.tsv](Audit_300.tsv).

| Earlier disposition | Frame | Draw | Sampling fraction |
| --- | ---: | ---: | ---: |
| Other endpoint or design | 1,057 | 120 | 11.4% |
| Contrast cue | 453 | 80 | 17.7% |
| Endpoint only | 226 | 65 | 28.8% |
| Clinical or exposure cue | 63 | 32 | 50.8% |
| Existing use | 3 | 3 | 100% |
| Total | 1,802 | 300 | 16.6% |

Records were selected without replacement. The last stratum was a census. The differing sampling fractions preclude treating this draw as a simple random sample. No new qualifying pair or replacement clinical comparison was identified. This did not trigger expansion. In this post hoc assessment 48 + 87 + 300 = 435 distinct records received additional checks. For the remaining 1,502 only the archived records were reconsidered after the author's original screening.

The audit checked eligibility. Automated cues can miss implicit comparisons and can also match background discussion. A missing cue is not a reason for exclusion. The three cue columns describe electronic text signals for locally processed documents. See [cue patterns](cues.py). The original Comparison, Unit and Locator fields remain S1 pointers. Specific problems include different nominal silver loadings and a color endpoint at rank 6706, and glass used in separate physical tests at rank 1318. A trial substitute would need whole-child arrest with the specified regimens or traceable implant outcomes under the assigned coating contrast. Specimens, animals and alternative devices do not supply those outcomes.

[Review methods and author statement](../../README.md#review-methods-and-author-statement)

Of 298 locally processed texts, 292 were byte-identical to S1 (265 XML, 21 PDF and six HTML files). Identifiers and study details were checked for six differing files. Two checks used online article material without a file comparison. Rank 358 concerns the nanofiller blends in the publisher report. For rank 2815 the indexed journal manuscript passages establish a rat periodontitis intervention. The latter was a passage check. Hashes confirm file identity only. No replacements were drawn and no article files are redistributed.

## 2. What the additional search found

[PubMed](PubMed.txt) returned 42 records and [Europe PMC](EuropePMC.txt) returned 38. All Europe PMC records had a MED identifier. The sources overlap and are not independent coverage samples. The 36 shared records, six PubMed-only records and two Europe PMC-only records give [44 distinct records](Search_44.tsv) by PMID, of which 21 were in S1. The two known leads were found in both services. PM and E denote the two services. Search times are UTC. PubMed flagged the quoted phrases “micro versus nano” and “nano versus micro” as absent from its phrase index. The results reflect the requests as processed. Publication-date definitions and indexing can differ.

The new search targeted laboratory comparisons. It does not extend the clinical searches in S7. Two earlier Table 2 reports were retrieved again and [21] remains a comparison of particle assembly in the original map. An initial 30 exclusions included the correction linked to PMID 41409578. Four experiments supplied comparisons [34–37]. All seven initially pending records were checked against author-supplied PDFs (hashes and page locators in Search_44.tsv). Four qualified [38–41] and three were excluded. These seven papers were outside the 1,937 original text assessments. Their PDFs are not redistributed. S1 ranks 376, 4980 and 5522 had no original text assessment. This distinction explains why the audit of records within that set did not recover the three additions. In total 33 were excluded, two were already included, one was already mapped, and eight were added. All 44 records have decisions. The [source list](New_sources.tsv) includes the separate contextual JDSR review [3], outside the search yield. No report received a new clinical risk judgment.

## 3. How to read the new evidence

[Comparisons](Comparisons.tsv) gives 42 contrasts from 13 reports. Subtract micro from nano within each condition. An increase in wear denotes greater loss. Reported SDs are included for the new experiments. A dash marks an untranscribed SD for a historical contrast. Earlier arm means and ancillary endpoints are still in [Matched_arms.tsv](../Matched_arms.tsv). The conventional powder comparison [33] remains separate. Group settings within a report are correlated evidence and do not count as independent studies.

* **[34] Concentration and test.** Tables A2 and A3 give means, not the median-derived scores in Table 3 of the source. At 2.5%, 5% and 7.5% nominal hydroxyapatite, nano minus micro differences in mean flexural strength are −15.0, +27.9 and +4.0 MPa. Corresponding diametral tensile differences are +1.9, −2.9 and −2.7 MPa. Only the 5% pair has equal achieved hydroxyapatite content in Table 2. Its silica fractions still differ, 44.9% versus 44.7%. Separate specimens and formulation differences limit interpretation. The means alone do not test an interaction.
* **[35] Storage and failure.** Pair 5 with 5 and 10 with 10 in the powder, corresponding to 3.1% and 6.2% in the final mix. The authors call 0.8–1 µm micro and 0.3–0.5 µm nano. Use these names as grades, without asserting a regulatory size classification. Table 5 reports observed means. At 10% after thermal cycling only 14 of 16 micro specimens survived versus 16 of 16 nano specimens. No missing value was assigned here. At 5% both groups retained all specimens at both times. The differences were +4.6 and −3.7 MPa. Table 4 gives Weibull characteristic strength, which is not interchangeable with an arithmetic mean.
* **[36] Conditioning.** Within 37% or 40% phosphoric acid, compare the two hydroxyapatite grades at a powder-to-liquid ratio of 0.4:1. The [original table image](https://pmc-oa-opendata.s3.amazonaws.com/PMC9994656.1/jced-15-e102-t001.jpg) reports five teeth per condition at 24 hours or after 5,000 cycles. The reported time comparisons do not test the difference in grade effects. Each time point uses different teeth.
* **[37] Adhesive system.** After 1,000 cycles, the 25% hydroxyapatite contrast is +0.60 MPa in Z350 and −0.64 MPa in P90. The systems use different adhesives. These small differences provide no clear evidence that the grade effect differs between systems.

* **[38] Nonporous silica.** The authors report a size-by-concentration interaction for flexural strength (P = 0.010). The small minus large difference was −5.24 MPa at 1 wt% and −15.51 MPa at 2 wt%. The 1% means have a shared letter. The nominally matched powder grades are 150 nm and 2.0 µm. Shared authors and resin with [28] do not establish independence. That report used mesoporous powders and nine bars per arm. Omitting both together retains opposing signs elsewhere.
* **[39] Hexametaphosphate.** Table 2 gives 12 differences across two tests, three concentrations and two times. At 6% the day 1 compression means share a statistical letter. The change from +2.3 to −23.9 MPa is descriptive. Six specimens are stated, but counts by time and test and their relation to repeated experiments are unclear. No effective sample size was inferred.
* **[40] Alumina.** Piston-on-three-ball biaxial testing used 11 specimens per group. Mean strength differed by +6.7 MPa. The overall comparison was nonsignificant. Different powder suppliers and absence of a predefined equivalence margin preclude isolated size and equivalence claims.

* **[41] Denture base.** See the [table check](Jitaluk.md) for the matched S-PRG grades. Omitting both [35] and [41] leaves 37 contrasts in 11 reports. Four still show opposite signs [34, 36, 37, 39].

## 4. What remains if the selection changes?

[Application](Application.tsv) applies the four attribution questions to the original 16 reports and the 13 matched reports. Even if one answer limits attribution, the remaining columns show what can still be learned. This is a descriptive framework without an aggregate score, validation claim or change to the 12 clinical ratings.

[Sensitivity](Sensitivity.tsv) reports the number of reports and conditions retained. The last numerical check flags reports containing both positive and negative differences in strength means, including across different tests. Signs do not establish statistical significance, equivalence or clinical preference. The check does not combine units, substitute one endpoint for another or estimate an average effect. When more than one endpoint is involved, examine the individual test rows. Only [34] changes sign across concentrations within the same flexural test. Storage contrasts in [35] and [36] remain after discarding the single condition with pretest losses.

* Omitting any single report leaves cases with opposing strength differences. Restricting evidence to the five earlier studies removes those examples. The smoother but weaker printed resin [28] compares roughness and strength, so it does not count as two opposing strength outcomes.
* Removing [32] and [39] excludes ambiguities about readings and allocation to tests or times. It does not establish independent manufacturing batches. Requiring documented equal achieved additive content leaves two outcomes in one report [34]. Further requiring identical achieved co-filler and matrix fractions leaves none. Composition specified by a mixing recipe is not a measured final composition.
* Removing the original 16 illustrations leaves all 13 matched reports but loses the paired clinical examples. These laboratory observations cannot recover the whole-child arrest difference or implant survival. See [the earlier clinical checks](../Claim_checks.tsv) for those questions.
* Unknown studies, inaccessible reports and alternative endpoint restrictions can still change the examples. These post hoc checks do not quantify publication bias or remove selection bias.

Run `python -B S3_Appraisal/Extension/verify.py` from the archive root to regenerate the draw in memory, check identifiers, reconcile original contrasts and reproduce the sensitivity table. Use `--write` only on a working copy to regenerate Sensitivity.tsv. All checks use local files. Link availability, article interpretation and human decisions cannot be reproduced by the checks alone.

### Reading the dated plan

The frozen plan's Table 3 is the laboratory comparison table, now Table 2 in the manuscript. The plan preserves the hash of the earlier screening ledger. The distributed ledger uses the current reference and table numbers. The verification script checks its digest separately and checks the frozen plan and sampling frame against their original digests. The sampling frame and reported outcomes have not changed.

Figure 5 omits the reline study [35] in one column (12 reports, 38 comparisons). The separate omission of both S-PRG studies [35, 41] in Sensitivity.tsv leaves 11 reports and 37 comparisons. In both cases, four reports show strength or stress differences in both directions.
