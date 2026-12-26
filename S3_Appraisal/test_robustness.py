"""Recalculate post hoc subsets. Uses only the standard library and archived data."""
from pathlib import Path
import csv
import io
import sys

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")
here = Path(__file__).resolve().parent


def read(name):
    with (here / (name + ".tsv")).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def key(x):
    return x["Key"], x["Outcome"]


trace = {x["Journal"]: x for x in read("Selection_trace") if x["Map"]}
matrix = {key(x): x for x in read("Outcome_matrix")}
audit = {x["Result_ID"]: x for x in read("Result_audit")}
group = {x["Journal"]: (x["Journal"] if x["Cohort_link"] == "No link assigned"
                       else x["Cohort_link"]) for x in read("Report_roles") if x["In_map_16"] == "yes"}
assert len(audit) == len(matrix) == 12 and set(map(key, audit.values())) == set(matrix)
for x in audit.values():
    r = matrix[key(x)]
    assert (x["Journal"], x["Source"], x["Overall"]) == (r["Journal"], r["Source"], r["Judgment"])
    assert all(x.values())
    assert ("High" == r["Judgment"]) == any(v.startswith("H ") for k,v in r.items() if k.startswith("D") and k[1].isdigit())
assert all(sum(x["Journal"] == j for x in audit.values()) == int(t["Appraisals"]) for j,t in trace.items())
assert sum((7,6,8,8,3,3)) == 35 and 105 - sum((26,24,25)) == 30
all_map = set(trace)
lib = {j for j,x in trace.items() if x["Local_work"]}
pub = {j for j,x in trace.items() if x["PubMed_rank"]}
full = {j for j,x in trace.items() if x["Full_text_rank"]}
pool = {j for j,x in trace.items() if x["Candidate"]}
report = {i:x["Journal"] for i,x in audit.items()}
link = {i:group[j] for i,j in report.items()}
high = {i for i,x in audit.items() if x["Overall"] == "High"}
silver, coating = {"5","92"}, {"8","113"}
assert group["5"] == group["92"] and group["8"] == group["113"]
rows = []


def ids(a):
    return ",".join(sorted(a)) or "None"


def refs(a):
    return ",".join(sorted(a,key=int))


def run(label, subset, omit=high):
    # Flag a report or linked group before applying the source filter.
    base = {i for i,j in report.items() if j in subset}
    direct = base - omit
    whole = {i for i in base if report[i] not in {report[t] for t in omit}}
    strict = {i for i in base if link[i] not in {link[t] for t in omit}}
    assert strict <= whole <= direct <= base
    rows.append(dict(Scenario=label, Map_reports=len(subset), Map_refs=refs(subset),
                     Map_types=len({trace[j]["Map"] for j in subset}),
                     Appraised_groups=len({link[i] for i in base}), Results=len(base), Initial_IDs=ids(base),
                     High_IDs_full_map=ids(omit), By_result=len(direct), Result_IDs=ids(direct),
                     By_report=len(whole), Report_IDs=ids(whole), By_group=len(strict), Group_IDs=ids(strict)))
    return len(base),len(direct),len(whole),len(strict)


assert run("All",all_map) == (12,7,6,5)
assert run("Library",lib)[0] == 9
assert run("PubMed",pub)[0] == 3
assert run("Library AND PubMed",lib & pub) == (3,3,3,3)
assert len(lib & pub) == 7 and len(lib | pub) == 13
assert run("Library OR PubMed",lib | pub)[0] == 9
assert all_map - (lib | pub) == {"92","109","113"}
assert run("Full text list",full)[0] == 0
assert run("Reconstruction candidates",pool)[0] == 11
assert len(set(link.values())) == 8
for g in sorted(set(link.values())):
    run("Omit group " + g, {j for j in trace if group[j] != g})
assert run("Omit both clinical trials", all_map - silver - coating)[0] == 7
changes = {}
for i in sorted(audit):
    changes[i] = run("Switch " + i,all_map, high ^ {i})
assert changes["R08"] == (12,6,5,4) and changes["R10"] == (12,8,7,7)
assert {v[-1] for v in changes.values()} == {4,5,7}
assert run("Relax both arrest outcomes",all_map,high - {"R04","R05"})[-1] == 5
assert run("Relax all three silver outcomes",all_map,high - {"R04","R05","R06"})[-1] == 8
assert run("Relax caregiver impact and stability",all_map,high - {"R06","R10"})[-1] == 7
# Keep this search-based test separate. S7 records are not additional S3 ratings.
s7 = read("../S7_Clinical/Screening")
direct = {x["Journal"] for x in s7 if x["Decision"] in {"F","A"}}
reviewable = {x["Journal"] for x in s7 if x["Decision"] == "F"} - {"106"}
assert len(s7) == 178 and len(direct) == 10 and direct - reviewable == {"106","115"}
assert reviewable - silver - coating == {"117","103","104","105","114"}
print("S7 direct, restricted and outside both trials:",len(direct),len(reviewable),refs(reviewable - silver - coating))
print("Single overall changes, ranges by rule:",[(min(a),max(a)) for a in list(zip(*changes.values()))[1:]])
stream = io.StringIO()
writer = csv.DictWriter(stream, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
writer.writeheader()
writer.writerows(rows)
data = stream.getvalue().encode()
path = here / "Robustness.tsv"
if "--write" in sys.argv:
    path.write_bytes(data)
assert path.read_bytes() == data
print("Verified",len(rows),"scenarios. No re-estimation or independent rating.")
