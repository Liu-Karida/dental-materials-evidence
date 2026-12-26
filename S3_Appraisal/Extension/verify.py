"""Recreate the sample and the descriptive robustness checks. Python 3.12, standard library."""
import csv
import hashlib
import sys
import io
from collections import Counter, defaultdict
from decimal import Decimal as D
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
def read(name):
    with (here/(name+".tsv")).open(encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f,delimiter="\t"))

def digest(p):
    return hashlib.sha256((here/p).read_bytes()).hexdigest()

assert digest("Plan.md")=="89bdcecb3826e64a70ed798695fa9f2e3f8e6411f8fe26f8b4c08782865f561d"
assert digest("Sample_frame.tsv")=="22363d319bf5ef7c345b8866534264613724936afb13467e11e1932b2cb87d39"
# Digest of the distributed ledger with manuscript reference and table numbers.
assert digest("../Rescreen_1937.tsv")=="9abc7672d39f7e4003521436a67c645bb984953a354ec703f988dbe62181f28b"
allrows=read("../Rescreen_1937")
pool={r["PMID"]:r for r in allrows if r["Source_level"]=="Record only"}
frame=read("Sample_frame")
assert len(frame)==len(pool)==1802 and set(pool)=={r["PMID"] for r in frame}
limits={"Other endpoint or design":120,"Contrast cue":80,"Endpoint only":65,"Clinical or exposure cue":32,"Existing use":3}
chosen=set()
for k,n in limits.items():
    records=[r for r in frame if r["Stratum"]==k]
    for j,r in enumerate(sorted(records,key=lambda x:(x["Token"],int(x["Rank"]))),1):
        i=r["PMID"]
        assert r["Token"]==hashlib.sha256(f"20261225|{k}|{i}".encode()).hexdigest()
        assert pool[i]["Rank"]==r["Rank"] and pool[i]["Role"]==k
        assert (int(r["N"]),int(r["n"]),int(r["Position"]))==(len(records),n,j)
        assert (r["Draw"]=="Yes")== (j<=n)
        if j<=n: chosen.add(i)
audit=read("Audit_300")
assert len(chosen)==len(audit)==300 and chosen=={r["PMID"] for r in audit}
orig={x["PMID"]:x for x in read("../../S1_Search/Body_review_1937")}
for x in audit:
    p=pool[x["PMID"]]
    assert (p["Rank"],p["Role"],p["Comparison"],p["Unit"])==(x["Rank"],x["Stratum"],x["Comparison_on_file"],x["Unit_on_file"])
    assert x["Addition"]==x["Clinical_substitute"]=="No"
    assert ("byte match" in x["Source_status"])==(orig[x["PMID"]]["source_sha256"]==x["Checked_SHA256"])
assert sum("byte match" in x["Source_status"] for x in audit)==292
hits=read("Search_44")
assert len({x["PMID"] for x in hits})==len(hits)==44
assert [sum(z in x["Search"].split("+") for x in hits) for z in ("PM","E","Lead")]==[42,38,2]
s1={x["PMID"]:x["Rank"] for x in read("../../S1_Search/Selection")}
assert sum(x["PMID"] not in s1 for x in hits)==23
assert all(s1.get(x["PMID"],"-")==x["S1_rank"] for x in hits)
refs={x["Journal"]:x for x in read("../../S2_Sources/References")}
for x in hits+read("New_sources"):
    if x.get("Reference","-")!="-":assert refs[x["Reference"]]["PMID"]==x["PMID"]
    if "Journal" in x:assert refs[x["Journal"]]["PMID"]==x["PMID"]
data=read("Comparisons")
pairs={int(x["Journal"]) for x in data}
assert pairs==set(range(28,33))|{int(x["Reference"]) for x in hits if x["Action"]=="Add"}
assert len({(x["Journal"],x["Setting"],x["Endpoint"]) for x in data})==len(data)
for x in data:
    assert D(x["Nano"])-D(x["Micro"])==D(x["Difference"])
for r in read("../Matched_arms"):
    if r["Journal"]=="33" or r["Outcome"]=="Surface roughness":continue
    assert any((x["Journal"],x["Setting"],x["Endpoint"],x["Difference"])==(r["Journal"],r["Condition"],r["Outcome"],r["Nano_minus_reference"]) for x in data)
matrix=read("Application")
base={x["Journal"] for x in read("../Case_decisions") if x["Set"]=="Original map"}
assert len(base)==16 and base.isdisjoint(map(str,pairs))
assert {x["Journal"] for x in matrix}==base|set(map(str,pairs))
assert len(matrix)==len(base)+len(pairs)
def diff(n):
    return [D(x["Difference"]) for x in data if x["Journal"]==str(n)]
assert diff(34)==[D(x) for x in ["1.9","-2.9","-2.7","-15","27.9","4"]]
assert diff(35)==[D(x) for x in ["4.6","-3.7","3.4","-1.1"]]
assert diff(36)==[D(x) for x in ["-3.3","1.0","-1.3","0.6"]]
assert diff(37)==[D("0.6"),D("-0.64")]
assert diff(38)==[D("-5.24"),D("-15.51")]
assert diff(39)==list(map(D,"2.3 -23.9 1.1 0.2 -17.1 -56.3 2.5 -0.9 -13.7 -34.6 0.3 -3.3".split()))
assert diff(40)==[D("6.7")]
assert diff(41)==[D('-9.42')]
assert len(data)==42 and len(pairs)==13 and len(matrix)==29
assert not any(r['Action']=='Pending' for r in hits)
added=[r for r in hits if r['Action']=='Add']
assert len(added)==8 and sum(r['S1_rank']=='-' for r in added)==5
assert refs['41']['PMID']=='36169158' and refs['110']['PMID']=='32383274'
allrows_ids={x["PMID"] for x in allrows}
pdfs=[r for r in hits if "author-supplied" in r["Stage"]]
assert sum(r["Action"]=="Add" for r in pdfs)==4
assert len(pdfs)==7 and all(len(r["SHA256"])==64 and r["PMID"] not in allrows_ids for r in pdfs)
assert all(next(y["SHA256"] for y in pdfs if y["PMID"]==r["PMID"])==r["SHA256"] for r in read("New_sources") if int(r["Journal"])>=38)
checks=[]
def check(tag,sub):
    by=defaultdict(list)
    for x in sub:
        if x["Unit"]=="MPa":by[x["Journal"]].append(D(x["Difference"]))
    mixed=sorted(k for k,v in by.items() if min(v)<0<max(v))
    checks.append(dict(Condition=tag,Reports=len(set(x["Journal"] for x in sub)),Contrasts=len(sub),
        Opposite_strength_signs=", ".join(mixed) or "None observed",
        Scope="Laboratory means only" if sub else "No comparison retained"))
check("All matched reports",data)
for n in sorted(pairs):
    check("Omit "+str(n),[x for x in data if x["Journal"]!=str(n)])
    assert checks[-1]["Opposite_strength_signs"]!="None observed"
check("Omit both printed silica reports with overlapping authors",[x for x in data if x["Journal"] not in {"28","38"}])
check("Omit uncertain readings and specimen allocations",[x for x in data if x["Journal"] not in {"32","39"}])
check("Omit original 16 illustrations",[x for x in data if x["Journal"] not in base])
check("Only initial S3 series",[x for x in data if int(x["Journal"])<33])
check("Only new reports",[x for x in data if int(x["Journal"])>=34])
check("Omit three readings with uncertain specimen count",[x for x in data if x["Journal"]!="32"])
check("Omit comparison with two pretest losses",[x for x in data if not (x["Journal"]=="35" and "14/16" in x["Caveat"])])
check("Omit S-PRG liner [35]",[x for x in data if x["Journal"]!="35"])
check("Equal achieved additive fraction reported",[x for x in data if x["Equal_achieved"]=="Equal"])
check("Additionally require equal achieved co-filler and matrix fractions",[x for x in data if x["Whole_formula_match"]=="Yes" and x["Equal_achieved"]=="Equal"])
check("Omit both S-PRG reports",[x for x in data if x["Journal"] not in {"35","41"}])
assert (checks[-1]["Reports"],checks[-1]["Contrasts"],checks[-1]["Opposite_strength_signs"])==(11,37,"34, 36, 37, 39")
for ep in sorted({x["Endpoint"] for x in data}):
    check("Only "+ep,[x for x in data if x["Endpoint"]==ep])
stream=io.StringIO()
w=csv.DictWriter(stream,list(checks[0]),delimiter="\t",lineterminator="\n")
w.writeheader()
w.writerows(checks)
f=here/"Sensitivity.tsv"
if "--write" in sys.argv:f.write_bytes(stream.getvalue().encode())
assert f.read_bytes()==stream.getvalue().encode()
print("Verified draw, 300 audit links, 44 search records,",len(matrix),"applications,",len(data),"contrasts and",len(checks),"scenarios.")
print("Original source interpretation and independent replication cannot be verified by this script.")
