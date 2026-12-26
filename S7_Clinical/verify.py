"""Offline checks for the archived, post hoc search. Run with assertions enabled."""
import csv
import math
from collections import Counter
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions.")
here = Path(__file__).resolve().parent

def read(p):
    with p.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))

rows = read(here / "Screening.tsv")
refs = {x["PMID"]:x["Journal"] for x in read(here.parent / "S2_Sources/References.tsv")}
ranks = {x["PMID"]:x["Rank"] for x in read(here.parent / "S1_Search/Selection.tsv")}
assert len(rows) == len({x["PMID"] for x in rows}) == 178
for g, n, overlap, counts in [
    ("A", 65, 34, dict(F=5, L=3, U=1, E=2, C=2, R=18, X=34)),
    ("B", 113, 22, dict(F=4, A=1, C=12, R=7, X=89))]:
    ids = (here / f"Query_{g}.txt").read_text(encoding="utf8").split("PMIDs\n")[1].split()
    subset = [r for r in rows if r["Query"] == g]
    assert [r["PMID"] for r in subset] == ids and len(ids) == n
    assert Counter(r["Decision"] for r in subset) == counts
    assert sum(m in ranks for m in ids) == overlap
for i, x in enumerate(rows, 1):
    assert int(x["Record"]) == i and x["Title"] and x["Reason"] and x["Locator"]
    assert x["Original_rank"] == ranks.get(x["PMID"], "")
    assert x["Journal"] == refs.get(x["PMID"], "")
    if x["Decision"] == "F":
        assert x["Evidence"] == "Article sections"
assert {x["Journal"] for x in rows if x["Decision"]=="F"} == set("5 8 113 117 103 104 105 106 114".split())
assert [x["Journal"] for x in rows if x["Decision"]=="A"] == ["115"]
for group in [[33,39],[26,47,49],[67,94]]:
    assert len({rows[n-1]["Registration"] for n in group}) == 1 and rows[group[0]-1]["Registration"]
a,b,c,d = 21,8,16,12
chi2 = (a+b+c+d)*(a*d-b*c)**2/((a+b)*(c+d)*(a+c)*(b+d))
p = math.erfc(math.sqrt(chi2/2))
assert round(p,3) == 0.227
print(f"Checked 178 records, 56 matches and the article links. Table check only: chi-square {chi2:.5f}, P {p:.5f}.")

reviewed = {int(x["Record"]) for x in rows if x["Recheck"]}
assert reviewed == {19,23,26,27,33,39,47,49,58,67,80,94,117,128}
assert reviewed == {int(x["Record"]) for x in rows if x["Decision"] in {"F","A","L","U"}}
restricted = [x for x in rows if x["Decision"] in {"F","A"} and x["Journal"] not in {"106","115"}]
assert {x["Journal"] for x in restricted} == {"5","8","113","117","103","104","105","114"}
assert len(restricted) == 8
print("Checked 14 follow-up notes and the eight remaining direct reports after setting aside [106] and [115].")
