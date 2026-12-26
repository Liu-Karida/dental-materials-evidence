"""Trace report identifiers and the consequences of omitting linked assessments.
Run with Python 3 and assertions enabled. Use --write to regenerate the two tables.
No internet access, reclassification, scoring algorithm or imputation is used.
"""
import csv
import io
import sys
from collections import Counter
from pathlib import Path

here = Path(__file__).resolve().parent
root = here.parent
if not __debug__:
    raise RuntimeError("Enable assertions to check the archived data.")


def read(folder, table):
    with (root / folder / (table + ".tsv")).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def check_file(name, data):
    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=list(data[0]), delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(data)
    content = stream.getvalue().encode()
    path = here / name
    if "--write" in sys.argv:
        path.write_bytes(content)
    assert path.read_bytes() == content, name


def tokens(r):
    doi = (r.get("DOI") or r.get("Identifier") or r.get("Source") or "").strip().lower()
    doi = doi.removeprefix("https://doi.org/").removeprefix("doi:")
    ids = {"doi:" + doi} if doi.startswith("10.") else set()
    if r.get("PMID", "").strip().isdigit():
        ids.add("pmid:" + r["PMID"].strip())
    return ids


def index(name):
    lookup = {}
    for r in read("S1_Search", name):
        for ident in tokens(r):
            lookup.setdefault(ident, []).append(r)
    return lookup


def hits(ids, lookup, col):
    return sorted({r[col] for ident in ids for r in lookup.get(ident, [])}, key=int)


refs = {x["Journal"]: x for x in read("S2_Sources", "References")}
roles = {x["Key"]: x for x in read("S3_Appraisal", "Report_roles")}
pool = {x["Key"] for x in read("S3_Appraisal", "Comparison_selection")}
mapped = {x["Key"]: x["Contrast"] for x in read("S6_Maps", "Chords")}
assert (len(pool), len(mapped), len(pool & mapped.keys())) == (33, 16, 13)
assert pool | mapped.keys() == roles.keys()
lib, eu, pub, full = [index(t) for t in ("Library_decisions", "EuropePMC_rows", "Selection", "Body_review_1937")]
stages = {r["Rank"]: r["Stage"] for r in read("S1_Search", "Candidate_followup")}
body = {r["rank"]: r for r in read("S1_Search", "Body_review_1937")}
assert len(body) == 1937 and sum(x["decision"] == "ADD" for x in body.values()) == 380
linked = {x["journal_reference"] for x in body.values() if x["journal_reference"]}
assert linked == {"52", "71", "125", "27"}
for j in linked:
    match = hits(tokens(refs[j]), full, "rank")
    assert len(match) == 1 and body[match[0]]["journal_reference"] == j
    assert body[match[0]]["decision"] == "ADD"

trace = []
for key, r in roles.items():
    j = r["Journal"]
    ids = tokens(r)
    if j:
        assert ids & tokens(refs[j])
        ids |= tokens(refs[j])
    local = hits(ids, lib, "Local_work")
    europe = hits(ids, eu, "PMID")
    ranks = hits(ids, pub, "Rank")
    checks = hits(ids, full, "rank")
    assert set(checks) <= set(ranks)
    assert mapped.get(key, "") == r["Map_contrast"]
    assert (key in pool) == (r["In_pool_33"] == "yes")
    assert (key in mapped) == (r["In_map_16"] == "yes")
    trace.append(dict(Journal=j, Key=key, Candidate=r["Candidate_ID"], Map=mapped.get(key, ""),
                      Local_work=",".join(local), Europe_PMC_PMID=",".join(europe),
                      PubMed_rank=",".join(ranks), Followup=",".join(stages.get(i, "No follow-up row") for i in ranks),
                      Full_text_rank=",".join(checks), Decision=",".join(body[i]["decision"] for i in checks),
                      Appraisals=r["Appraisals"], Role_or_limit=r["Role_or_limit"], Source=r["Source"]))
examples = [x for x in trace if x["Map"]]
assert Counter(x["Followup"] for x in examples) == {"Cited": 7, "Passage screen": 1, "": 8}
assert [x["Journal"] for x in examples if x["Full_text_rank"]] == ["71"]
assert {x["Journal"] for x in examples if not (x["Local_work"] or x["Europe_PMC_PMID"] or x["PubMed_rank"])} == {"92","109","113"}
for field in ("Map", "Local_work", "PubMed_rank", "Full_text_rank"):
    subset = [x for x in examples if x[field]]
    print(field, len(subset), "mapped reports,", len({x["Map"] for x in subset}), "contrasts,",
          sum(int(x["Appraisals"]) for x in subset), "assessments")
check_file("Selection_trace.tsv", trace)


def identity(r):
    return r["Key"], r["Outcome"]


def group(r):
    tag = roles[r["Key"]]["Cohort_link"]
    return r["Key"] if tag == "No link assigned" else tag


matrix = read("S3_Appraisal", "Outcome_matrix")
scores = read("S6_Maps", "Scores")
signals = read("S3_Appraisal", "Signaling")
assert len(set(map(identity, matrix))) == len(matrix) == len(scores) == 12
assert len(signals) == 264
assert len({group(x) for x in matrix}) == 8
high = [r for r in matrix if r["Judgment"] == "High"]
report_drop = {r["Key"] for r in high}
group_drop = {group(r) for r in high}
out = []
for r in matrix:
    s, = [s for s in scores if identity(s) == identity(r)]
    assert all(s[k] == v for k, v in r.items())
    questions = [q for q in signals if identity(q) == identity(r)]
    assert len(questions) == 22 and {q["Question"] for q in questions} == {
        f"{d}.{i}" for d, n in enumerate((3, 7, 4, 5, 3), 1) for i in range(1, n+1)}
    for q in questions:
        d = "D" + q["Question"][0]
        reason, = [v for k, v in r.items() if k.startswith(d + " ")]
        assert q["Domain_reason"] == reason and q["Overall"] == r["Judgment"]
        assert q["Reference"] == r["Journal"] and q["Link"] == r["Source"]
        assert s[d] == {"L":"3", "S":"2", "H":"1"}[reason[0]]
    assert s["Overall"] == {"High":"1", "Some concerns":"2"}[r["Judgment"]]
    out.append(dict(Journal=r["Journal"], Key=r["Key"], Group=group(r), Outcome=r["Outcome"],
                    Judgment=r["Judgment"], Keep_outcome=int(r not in high),
                    Keep_report=int(r["Key"] not in report_drop), Keep_group=int(group(r) not in group_drop),
                    Attribution=r["Attribution_level"], Limit=r["Clinical relevance and attribution"]))
for field, expected in (("Keep_outcome", [4,6,9,74,80,109,113]), ("Keep_report", [4,6,9,74,109,113]),
                        ("Keep_group", [4,6,9,74,109])):
    remaining = sorted(int(x["Journal"]) for x in out if x[field])
    assert remaining == expected
    print(field, len(remaining), remaining)
check_file("Appraisal_restrictions.tsv", out)
print("Verified the 36 report links, 264 entries and 12 recorded judgments. No independent appraisal.")


# Cross-check the published adaptation, without deciding clinical validity.
paths = read("S6_Maps", "Ring_paths")
assert len(paths) == 72 and len({(x["Row"], x["Domain"]) for x in paths}) == 72
for x in paths:
    s = scores[int(x["Row"]) - 1]
    assert (x["Reference"], x["Code"]) == (s["Journal"], s[x["Domain"]])
for m in matrix:
    answers = {q["Question"]:q["Answer"] for q in signals if identity(q) == identity(m)}
    if (answers["2.6"], answers["2.7"]) == ("N", "Y"):
        assert m["D2 deviations"].startswith("H ")
    if m["Journal"] == "8":
        assert all(answers[f"3.{i}"] == "NI" for i in range(1,5))
        assert m["D3 missing data"].startswith("S ")

def retention(omit):
    keys = {x["Key"] for x in omit}
    links = {group(x) for x in omit}
    sets = [[x for x in matrix if x not in omit], [x for x in matrix if x["Key"] not in keys],
            [x for x in matrix if group(x) not in links]]
    print("Remaining assessments by result, report and cohort", [[x["Journal"] for x in a] for a in sets])
    return tuple(map(len, sets))

primary = retention(high)
print("Illustration only, relaxing the overall label for [8]")
alternative = retention([r for r in high if r["Journal"] != "8"])
assert primary == (7,6,5) and alternative == (8,7,7)
