# S7. Targeted checks of the two clinical examples

These searches were designed after the examples were known. They test whether additional direct comparisons change what the examples can illustrate. They do not estimate retrieval sensitivity, update a systematic review or expand the sets of 16 examples, 33 candidates and 12 appraisals. A separate reassessment of existing domains appears in S3.

[Silver search](Query_A.txt) and [implant search](Query_B.txt) preserve the PubMed requests, date, translated terms and identifier lists. The publication window was 1 January 2010 to 8 December 2026, English only. Both requests were run on 24 December 2026. A repeat search may differ as indexing changes. The two known trial pairs were used to design the searches. Finding them again is not an independent validation.

## How to read the record table

[Screening.tsv](Screening.tsv) follows the original order in query A (records 1–65) then B (66–178). The record number is local to S7. Journal numbers in square brackets refer to [the reference index](../S2_Sources/References.tsv). The Original_rank field is an exact PMID match to S1. A blank means no match in that file. Of 65 and 113 records, 34 and 22 respectively matched S1. The other 122 identifiers do not represent 122 eligible studies.

[Review methods and author statement](../README.md#review-methods-and-author-statement)

The clinical questions were arrest or inactivation of existing lesions in children treated with silver nanoparticle and fluoride preparations versus SDF, and stability, success or survival of dental implants with versus without a nano-apatite coating. Direction of effect and significance did not define eligibility. Direct comparisons could involve other differences between treatments. Such comparisons need not identify a particle effect. Reports were kept separate by endpoint and visit. No estimates were pooled and no new bias or certainty ratings were assigned.

| Code | Meaning | Silver | Implants |
| --- | --- | ---: | ---: |
| F | Direct comparison checked against article text | 5 | 4 |
| A | Relevant comparison, abstract only | 0 | 1 |
| L | Protocol or companion outcome without a separate qualifying comparison | 3 | 0 |
| U | Pediatric comparison could not be separated | 1 | 0 |
| E | Alternative clinical or instrumental endpoint | 2 | 0 |
| C | Comparator or intervention outside scope | 2 | 12 |
| R | Secondary publication or overview | 18 | 7 |
| X | Nonclinical model, other site or other out-of-scope question | 34 | 89 |

A single reason is given when several apply. The broad exclusion group comprises X, C, R and E (164). The three L records and one U record contribute no independent comparison. The nine F reports represent eight apparent cohorts under the identified links. Four of the nine were already cited in the original review. Five newly cited reports have direct article checks. The sixth new citation [115] remains abstract-only. Unknown overlaps cannot be excluded.

## Source checks and interpretive limits

* Records 33 and 39 [5, 92] share NCT05255913. Caregiver experience adds a different endpoint. Records 26, 47 and 49 share NCT05221749. Only 47 [104] supplies the comparison of lesion inactivity here. The others report salivary counts and the protocol. The one-month counts in Table 3 are 45/71 for NSF and 38/59 for SDF. Use the labeled columns to assign the percentages.
* Record 58 [103] started with 159 lesions in 50 children and excluded 12 lost lesions. Its lesion-level comparisons through 12 months are distinct from arrest of all lesions in a child. Record 23 [105] compares numbers and proportions of arrested teeth in children with special health care needs. Failure to detect a difference does not establish equivalence.
* Record 27 [106], Table 2, gives 21 arrests and 8 failures with NSF and 16 arrests and 12 failures with SDF at six months. The table labels the test as Pearson chi-square and reports P = 0.008. Applying that test to those four cells without continuity correction gives chi-square 1.45858 (one degree of freedom), P = 0.22716. This calculation only checks internal consistency. Several of the 57 teeth belonged to the same child. It cannot recover the within-child data or supply a valid cluster-adjusted inference.
* Record 19 reports treatment percentages in a sample described as including children and adults. Without separable pediatric denominators, it is unresolved. Record 15 uses increment in caries experience and record 29 uses laser fluorescence.
* Records 94 and 67 [8, 113] share KCT0006364. Early failure removes later stability observations but remains relevant to success. Record 117 [117] reports stability at six weeks. Record 128 [114] describes two control implants with mobility at week two, followed by submerged healing for six weeks. Interrupted readings need not imply loss of integration. The abstract for record 80 [115] describes higher stability at weeks four and six without a detectable difference at month four. No effect size was reconstructed and no full-text inference is made.
* Table 3 compares the scope of earlier reviews. Figure 5 summarizes sensitivity analyses for the laboratory comparisons.

Run `python -B S7_Clinical/verify.py` from the archive root. It verifies identifiers, links between tables, counts and the reported arithmetic discrepancy. It does not retrieve articles or adjudicate scientific judgments.

## Focused recheck

The Recheck field in Screening.tsv identifies the point checked in nine F reports, one abstract (A), three linked records (L), and one mixed-age record (U). Blank cells indicate records outside this focused check. These checks do not add new appraisals.

In [106] Table 1 gives 12 children per group. Table 3 gives 6/12 and 4/10 successes. The NSF counts for success, failure and both total 11 (6 + 2 + 3), which does not account for all 12. No patient-level analysis was reconstructed. The denominator issue is distinct from the Pearson discrepancy in Table 2.

Removing records 27 and 80 from the interpretation leaves eight direct reports checked against article text, including both reports from KCT0006364. The remaining silver comparisons [103–105] do not duplicate the all-lesions endpoint of [5]. Record 128 [114] still distinguishes interrupted readings from the permanent loss of the original implant in [8]. No claim about which treatment is superior depends on [106] or [115].
