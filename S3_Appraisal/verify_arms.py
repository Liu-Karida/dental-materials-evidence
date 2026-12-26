"""Check identifiers and decision consistency, not the scientific interpretation."""
import csv
from collections import Counter
from pathlib import Path
from re import fullmatch

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")
root = Path(__file__).resolve().parent

def read(name, key="Rank"):
    with (root / (name + ".tsv")).open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    indexed = {int(x[key]): x for x in rows}
    assert len(indexed) == len(rows)
    return indexed

follow = read("Arm_review_87")
first = read("Source_checks")
ledger = read("Rescreen_1937")
archive = read("../S1_Search/Body_review_1937", "rank")
assert set(archive) == set(ledger) and len(ledger) == 1937
assert len(first) == 48 and len(follow) == 87 and not set(first).intersection(follow)
assert set(follow) == {i for i, x in ledger.items() if x["Role"] == "Outside Table 2 after arm check"}
assert set(first) | set(follow) == {i for i,x in ledger.items() if x["Source_level"] != "Record only"}
for key in ("PMID", "Reason"):
    assert len({x[key] for x in follow.values()}) == 87
for i, x in follow.items():
    assert all(v.strip() for v in x.values())
    for key in ["PMID","Title","Reason","Prior_label","Article"]:
        assert x[key] == ledger[i][key], (i, key)
    assert x["PMID"] == archive[i]["PMID"]
    assert x["Table_2"] == "Exclude" and x["Clinical_replacement"] == "No"
    assert not ledger[i]["Journal"]
    assert x["PMID_link"] == "https://pubmed.ncbi.nlm.nih.gov/" + x["PMID"] + "/"
    digest = x["Follow_up_SHA256"]
    if i in (7064, 7915):
        assert x["S1_file"] == digest == "Not compared"
    else:
        assert fullmatch("[a-f0-9]{64}", digest)
        assert x["S1_file"] == ("Different" if i == 1570 else "Match")
        assert (digest == archive[i]["source_sha256"]) == (i != 1570)
assert "preprint" in follow[36]["Source_version"].lower()
counts = Counter(x["Primary_reason"] for x in follow.values())
assert counts == dict(Dose=34, Composition=19, Product=13, Treatment=15, Scale=3, Endpoint=3)
assert {i for i,x in follow.items() if x["Primary_reason"]=="Scale"} == {2531,2954,5523}
print("87 additional checks, 135 distinct records checked against available texts, 1802 record-only.")
print(counts)
