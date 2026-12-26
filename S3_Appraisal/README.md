# S3. Evidence appraisal

One author initially assessed the risk of bias for 12 clinical outcomes across 10 reports. The other two authors reviewed each judgment, and all three authors confirmed the final ratings. S3 records the reasons for each judgment.

[Outcome_matrix.tsv](Outcome_matrix.tsv) summarizes the judgments. [Signaling.tsv](Signaling.tsv) records the reasons for each domain.

[Review methods and author statement](../README.md#review-methods-and-author-statement)

## What changed when the screening records were revisited?

[Reassessment](Reassessment.md) covers the later checks, added evidence and reasons for the original selections. The tables below describe the historical 16-report map. The 13 matched reports and broader comparator in Section 3.1 are separate from this map.

The [87 follow-up checks](Arm_review_87.tsv) cover every remaining record flagged for arm comparison. None met the Table 2 criteria. Each row gives the primary reason, source version and locator. One check relies on a full preprint and the corresponding journal abstract. Run `python -B S3_Appraisal/verify_arms.py` from the extracted archive root to check these entries against the ledger.

The [stratified audit](Extension/README.md) covered 300 of 1,802 remaining records. The [targeted search](Extension/Search_44.tsv) yielded 44 records. Eight reports [34–41] extended the laboratory set to 13 reports and [42 comparisons](Extension/Comparisons.tsv) in Table 2. Review [3] is discussed in Table 3. See also the [application table](Extension/Application.tsv).

## What depends on the choice of reports?

The two clinical examples address different questions. In the silver trial [5, 92], the same children contribute to surface arrest, arrest of all lesions and family experience. Changing the outcome changes what success means. In the implant trial [8, 113], two early failures preclude later measurements of stability. The other reports illustrate what the comparator, the exposure conditions and the unit of analysis allow an investigator to infer. No claim about the prevalence of a design or the relative effectiveness of product classes follows from this map.

### Two routes into the review

[Selection trace](Selection_trace.tsv) joins all 36 reports to the archived lists by exact DOI or available PMID. The columns give the local record number, Europe PMC identifier, PubMed rank, follow-up stage and full-text record where matched. A blank means no recorded match in that column. It does not establish why a report was missed. The last column links to the article. Use [Report roles](Report_roles.tsv) for the unit and shared cohorts.

| Recorded subset of the 16 examples | Reports | Contrast types | Appraisals | What is missing |
| --- | ---: | ---: | ---: | --- |
| All examples | 16 | 6 | 12 | This is a purposive set |
| In the initial library | 12 | 5 | 9 | Exposure control [71], family impact [92] and implant success [113] |
| In the PubMed search results | 8 | 5 | 3 | Both silver reports and both reports from the coating trial, among others |
| In the 1,937 full-text records | 1 | 1 | 0 | Only the grinding study [71] overlaps |

Each row restricts the original map separately. The rows overlap and cannot be added. Matching reports after selection cannot establish representativeness or recover an unrecorded discovery route. For example, the PubMed search alone would lose both clinical examples discussed in depth.

Seven of the eight PubMed matches were already marked Cited in the working bibliography. The eighth, [71], went through passage and full-text screening. Of 380 records marked ADD, four carry citation numbers in the original S1 archive. Two supply contextual images [52, 125], one illustrates exposure control [71] and one provides a later challenge to the map [27]. Thus 1,937 is the size of one screening record set. It cannot serve as the denominator for the 16 examples.

The reconstruction pool and the comparison map also serve different purposes. Thirteen reports belong to both. Twenty appear only in the reconstruction pool and three only in the map [54, 71, 92]. For example, the pain outcome [90] does not measure prevention or mineral recovery. The implant companion report [113] makes the two failures visible in the success denominator. These descriptions document analytical roles retrospectively. They do not reconstruct a prospective selection protocol.

### Which results remain under stricter exclusions?

[Appraisal restrictions](Appraisal_restrictions.tsv) records one row per assessed result. A value of 1 means retained under that rule. These post hoc checks use the revised domain and overall judgments for the primary analysis. They ask how much evidence remains when concerns are allowed to affect related observations. They do not assign a high-risk judgment to other results.

| Exclusion rule | Assessments remaining | Change from the preceding row |
| --- | ---: | --- |
| None | 12 | Ten reports. The two pairs of companion reports give eight groups under the recorded links. |
| Omit each high-risk result | 7 | Omit the per-protocol analysis [80], both arrest outcomes [5], caregiver impact [92] and conditional stability [8]. |
| Omit reports with any high-risk result | 6 | Also omit the reported intention-to-treat result in [80]. |
| Omit linked cohorts with any high-risk result | 5 | Also omit success in [113] because [8] describes the same placement cohort. |

The final five comparisons concern paired restorative products [74], a lotion added to a common toothpaste [4], periodontal care without nanoparticles [109], curcumin added to a carrier [6] and bone contact for surfaces differing in chemistry and geometry [9]. The carrier comparison tests the addition of cargo. It lacks a free-drug arm at the same dose. None of these five comparisons isolates a single nanoscale feature. All five still raised some concerns. Loss of the silver and coating examples under stricter rules means this restricted set cannot estimate those clinical differences. It does not show absence of benefit.

The script treats each unlinked report as a separate group. Unknown overlap could alter these counts. These automated checks cannot detect a mistaken judgment consistently copied across files, estimate agreement between reviewers or recover missing studies.

### Reproduce the checks

From the extracted archive root, run `python -B S3_Appraisal/check_scope.py` with Python 3.12. It reconstructs both tables in memory, compares them with the stored files and checks 22 question records per result against the matrix and plotting inputs. Use `--write` only to regenerate the two tables in a working copy. No source file is changed in the default mode. The checks use only archived identifiers, links and labels.

## How the examples were selected

[Report roles](Report_roles.tsv) links the 33 numerical reconstruction candidates and 16 examples retrospectively. Thirteen reports belong to both sets, yielding 36 distinct reports. Candidate_ID links to Comparison_selection.tsv. The pool includes candidates without a plotted estimate. The map illustrates design questions across indications. The 12 judgments concern selected randomized comparisons in ten reports. The role column explains the use or limitation of each contrast in this review. The table cannot reconstruct undocumented intentions.

S1_identifier_matches lists matches by DOI or available PMID to Library_decisions, EuropePMC_rows and Selection. A match establishes presence in a list. The original discovery routes for [92], [109] and [113] cannot be recovered from those lists. Cohort linkage is separate. Reports [5, 92] share NCT05255913. Reports [8, 113] describe the same placement cohort. Overlap between [72, 73] remains possible.

### Comparing specific arms

The comparison of interest holds the base material, chemical identity of the additive and mass fraction fixed, then asks which property changed. In [21] the dispersed and clustered silica arms within each loading address organization. Filler volume, dispersion after curing, packing and coupling remain potential explanations. The glass arm fails the chemistry check.

The later example [27] (S1 rank 4937, Tables 1 and 2) meets the same nominal matching rule for particle size. Both groups used 85 wt% Heliomolar Flow and 15 wt% unsilanized 45S5 glass. The reported mean sizes were 0.07 and 5.6 micrometers. The smaller powder was flame synthesized and the larger one made by melt quenching. Equal mass fraction does not demonstrate equal dispersion or accessible surface area. The difference in buffer pH concerns reactivity. The paper was added to Section 3.1 to test the limits of the map after its composition was fixed. It did not change the map, reconstruction pool or clinical assessments.

Two screening records illustrate the boundary. Rank 1186 describes a common base and 15 wt% apatite at two nominal size scales, without verification of dispersion in the final material. Rank 173 describes a nominal 5% versus 5% contrast across different toothpaste formulations. Other ingredients remain a competing explanation. The later check uses rank 1186 for the Table 2 strength contrast [29]. Neither supplies a clinical estimate or a reason to infer how often a design occurs.

### Reading the judgments

In [80], the reported ITT and primary per-protocol results address the same endpoint. For the assignment question, adherence exclusions could break comparability, giving the per-protocol result a high overall risk. The reported ITT estimate retains more patients but excludes five without follow-up and includes 15 without a final visit. The resulting concerns remain below the high-risk judgment. For [5] visible staining could reveal assignment during lesion examination. Both the surface classification and the all-lesions rule inherit this measurement problem. In [92] staining may influence reporting and may itself affect family experience.

Pocket depth and attachment in [109] and [6] share allocation, examination procedures and participant losses within each trial. The common judgment covers these features only. The 2–4 month stability measurements in [8] share selection on integration. Counts by visit cannot be recovered. Different estimates were never pooled. Outcome-specific missingness or different measurement methods would warrant separate assessments. Qualitative references to [112, 116] do not amount to a separate SYRCLE rating.

Question 5.1 was coded NI for all 12 judgments. NI denotes insufficient information to check the analysis plan. For 5.2, eight were probably no and four NI. For 5.3, two were probably no and ten NI. The lack of a verifiable plan does not establish selective reporting or the absence of a plan.

With the five high-risk assessments set aside, the silver and conditional stability contrasts cannot support a clinical preference in this set. The remaining assessments still concern particular products, background therapies or selected surfaces and cannot identify a clinical effect of particle size alone.

### What changed on reassessment

The purpose is to appraise use of the estimates to infer an effect of assignment. These are adapted domains, not an official RoB 2 algorithm. D2 covers selection in the analysis as well as departures from treatment. D3 concerns absent observations of an outcome that could be measured. NI means insufficient information. NA means a question does not apply. The first reassessment changed three domain labels without changing an overall judgment. A subsequent check of the published denominators changed two more domain labels and one overall rating, as detailed below.

* [74] D1 changed from low to some concerns. The matching and coin toss described on page 192 support random generation (1.1). A low-risk reading would assume that pairs and the mapping from coin face to cavity were fixed before the toss. The report does not explicitly establish those safeguards (1.2). This conservative judgment reflects uncertainty, not demonstrated bias.
* [80] For the per-protocol analysis, 2.6 = N and 2.7 = Y support high D2. Eligibility for that analysis depended on events after randomization. The reported ITT analysis retains the assigned groups among those with follow-up. Its losses are considered in D3.
* [8] D2 changed from low to high. As in the per-protocol example, 2.6 = N and 2.7 = Y. Conditioning on integration removes two control devices. If healing predicts both integration and stability, the surviving groups may differ even after randomization. The risk concerns a causal interpretation across assigned groups. A mean among retained devices is still a useful description. No hypothetical ISQ after failed integration is defined.
* [8] D3 changed from high to some concerns. Answers 3.1–3.4 changed from N, N, Y, Y to NI throughout. In this adaptation the questions refer only to visits when a reading could exist. We cannot establish how many retained devices were measured at each visit, the impact of any missing readings or whether their values predicted absence. We did not count failures twice. See [visit counts](../S5_Panels/ISQ_availability.tsv), Ko et al., Results and Table 2.
* [113] Success includes the same two failures. See Figure 1 for placement and Table 2 for success. Three pre-placement withdrawals leave uncertainty about assignment (2.6 = N, 2.7 = NI, D2 some concerns). Success is accounted for in all placed devices (D3 low). An interruption followed by renewed observation [114] differs from both permanent failure and an unexplained missed visit.

### Checking each assessment against the source

[Result audit](Result_audit.tsv) gives the article, locator, observation, counterargument and inference for each of the 12 assessments. R01–R12 follow the matrix and Figure 2. The row identifiers distinguish analyses from the same publication. Uncertainty about concealed allocation differs from evidence of a compromised allocation. Similarly, absence of a verified plan warrants caution but does not establish selective reporting. No numerical scores were added. In these 12 assessments, every high overall judgment has at least one domain judged high. The possibility of combined concerns was considered separately.

* [109] D3 and overall changed from high to some concerns. The 12-month counts are 26, 24 and 25 out of 35, ordered by photodynamic therapy, doxycycline and control. There is no verified basis for assigning a direction to the losses. They could depend on outcomes (3.3 = Y), but whether that is likely remains unknown (3.4 changed from PY to NI). Similar numbers lost provide no guarantee of similar prognosis. The extra treatment visit may reveal allocation even though masking is reported (2.2 changed from Y to PY). The account does not establish consequential differences in care or a combination of concerns likely to cause substantial distortion. Switching R08 back to high restores the earlier exclusion counts of 6, 5 and 4.
* [9] D3 changed from some concerns to low. Table 3 accounts for all 35 implants across the two retrieval times. Question 3.1 changed from NI to Y and 3.2–3.4 from NI to NA. That reconciliation does not resolve site allocation, field selection or the statistical dependence of implants. Overall risk remains some concerns.
* [4] Section 2.5 and Section 3 place different enamel blocks first. The crossover note no longer assumes a known order. [6] Figure 2 separates the earlier assays from the later clinical observations. Neither clarification changes an overall rating.
* [92] Visible changes may genuinely affect a family. Only differential reporting beyond that experience contributes to D4. The high rating reflects a judgment about recall and attribution in an unmasked proxy assessment. A less severe reading is tested by switching R06. That change alone cannot restore the cohort under the strictest rule.

### Sensitivity to one overall label

As a diagnostic only, treating [8] as some concerns while holding every other overall label fixed retains 8, 7 and 7 assessments under the three rules. At cohort level this restores both [8] and [113]. Their coating contrast changes surface chemistry together with structure. Thus the restriction counts depend on the label, whereas the design limitation does not. Changing only [74] D1 and [8] D3 to low would leave the overall labels unchanged under this appraisal. Measurement and reporting still raise concerns for [74], and selection remains a serious threat to an assignment claim for [8]. This separate check does not relax the overall judgment on [8]. The code computes the sets from the data. Expected counts and reference lists serve only to detect version mismatches.

### Joint tests of selection and appraisal

Run `python -B S3_Appraisal/test_robustness.py` from the extracted archive root after checking the selection trace. The default run verifies [31 scenarios](Robustness.tsv) without writing files. Use `--write` to rebuild the table in a working copy. Scenarios include seven source or pool definitions, eight single-group omissions, removal of both clinical trials, twelve single-label changes and three joint changes. Each starts from the full set unless stated otherwise. IDs refer to Result_audit.tsv. The report and group flags are determined before filtering sources, so removal of a companion cannot clear an existing flag. Unlinked reports count separately. Group counts apply to appraised reports only.

| Filter on the 16 reports | Examples | Assessments | After excluding results, reports, groups |
| --- | ---: | ---: | --- |
| No filter | 16 | 12 | 7, 6, 5 |
| Initial library and PubMed | 7 | 3 | 3, 3, 3 |
| Initial library or PubMed | 13 | 9 | 5, 4, 4 |
| In the reconstruction pool | 13 | 11 | 7, 6, 5 |
| Omit both clinical trials | 12 | 7 | 6, 5, 5 |

Two sets of 13 examples yield different answers. The source union omits [92, 109, 113]. The reconstruction overlap omits [54, 71, 92]. Only the latter retains both reports on coating. Neither subset contains the family outcome. The seven examples common to the library and PubMed include just three assessments [4, 6, 9]. None addresses arrest in a whole child or success after implant placement. Matching an identifier after selection cannot establish how the paper was found.

Switching one overall label between high and some concerns gives ranges of 6–8 results, 5–8 after excluding reports and 4–7 after excluding groups. Only 4, 5 or 7 occur for groups. Relaxing the per-protocol judgment [80] or stability judgment [8] each restores two assessments under the group rule. Even relaxing both arrest judgments leaves the silver cohort excluded because family impact was rated high. Relaxing all three restores the cohort, without separating the treatment ingredients or schedules. These are stress tests, not additional ratings or independent replications.

The separate S7 check starts with ten direct reports. Excluding [106] for unresolved denominators and [115] for abstract-only access leaves eight. Removing direct reports from the two focal trials [5, 8, 113] leaves five [103–105, 114, 117]. The companion [92] is a linked record, outside the ten. The remaining comparisons illustrate lesion or tooth outcomes and early implant measurements. They cannot replace the two focal endpoints. No S7 record acquires a new risk rating through this check.
