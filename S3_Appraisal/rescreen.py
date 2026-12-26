"""Rebuild evidence routes from archived records and the documented source decisions."""
from pathlib import Path
from collections import Counter
from decimal import Decimal as D
import csv
import io
import re
import sys

if not __debug__:
    raise RuntimeError("Enable assertions.")
here = Path(__file__).resolve().parent


def read(table, folder="S3_Appraisal"):
    with (here.parent / folder / (table + ".tsv")).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def indexed(rows, key):
    out = {int(r[key]):r for r in rows}
    assert len(out) == len(rows)
    return out


B = indexed(read("Body_review_1937","S1_Search"),"rank")
A = indexed(read("Assessment_1937","S1_Search"),"Rank")
S = indexed(read("Selection","S1_Search"),"Rank")
R = indexed(read("References","S2_Sources"),"Journal")
assert set(A) == set(B) and len(B) == 1937 and len(S) == 7917
assert len(set(b["PMID"] for b in B.values())) == len(set(b["source_sha256"] for b in B.values())) == 1937
assert len(R) == 130
def hits(i):
 b=B[i]
 a=(' '.join([A[i]['Title']]+[b[k] for k in ('question','design','unit','comparator')])).lower()
 c=' '.join([b[k] for k in ('question','comparator')]).lower()
 m=' '.join(b[k] for k in ('design','unit')).lower()
 flags={}
 for name,pat,s in [
 ('Human',r'\b(?:patients?|intraoral appliances?|volunteers?|participants?|in situ (?:study|model|trial|cross\w+)|split.mouth|clinical trial|double.blind|randomi[sz]ed controlled|children|individuals|randomi[sz]ed clinical|clinical (?:follow|outcome)|adults?)\b',a),
 ('Silver',r'nanosilver fluoride|silver (?:diamm?ine|fluoride)|\bNSF\b|\bSDF\b|arrest(?:ed)? (?:caries|lesions?)|caries arrest',a),
 ('Implant',r'implant stability|implant (?:survival|success|failure)|periotest|\bisq\b|resonance frequency|implant loss|implant retention|bone.{0,9}implant contact',a),
 ('Grade',r'\b(?:sizes|sizing|downsizing|nanosizing|particle.size|smaller|larger|finer|coarser|coarse|nano.sized|micro.sized|submicron|submicromet\w*|micronized|nanometric|micrometric|nanosized|microsized|nanosize|size.dependent|different diameter\w*|nanom[ei]tric)\b|\bsize (?:effect|contrast|fraction|group|grade|differ|depend|compar|chang|series|class|distribution|influence)|(?:versus|by|nominal|two|powder|altering|differing|filler|matched|in|different|changing|small|across|reducing|large|particle|grain|crystal) size\b',c),
 ('Micro',r'\bmicro[- ,/]|micro(?:particl|crystal|fill|cluster|granul|hybrid|metre|meter|scal|sized|powder|diameter|sphere)|\bmicrons?\b|μm\b|µm\b|\bbulk (?!fill)|\bnon[- ]?nano',c),
 ('Loading',r'equal (?:mass|concentration|dose|weight|loading|content)|(?:identical|matched|fixed|same|similar) (?:nominal |filler |powder |mass |overall |total )?(?:formulation|material|loading|concentration|fraction|content|mass|base|wt|weight|chemistry|composition|dose|powder)|(?:nano|submicro).{0,48}(?:conventional|regular|standard|bulk)|(?:bulk|conventional|regular|standard).{0,48}(?:nano|submicro)|(?:\bnm\b.*\bnm\b)|\b(?:nano|micro) (?:vs|and|versus)',c),
 ('Geometry',r'\b(?:morpholog(?:y|ies)|agglomerat\w+|aggregat\w+|geometr\w*|porosity|architecture\w*|diameters|shapes|organization|porous versus|mesoporosity|alignment|aligned versus|topograph\w*)\b',c),
 ('Check',r'(?:size|grade|loading|scale|mass|weight|diameter|chemistry).{0,16}(?:match|contrast|compar|alone|held|isolat|varie)|(?:match|equal|fix|isolat|vary)\w*.{0,18}(?:scale|size|particle|loading|concentration|powder|formulation|grade)|(?:nano|micro).{0,12}(?:versus|vs).{0,12}(?:micro|nano)',b['reason']+' '+b['limits']),
 ('Exposure',r'grinding|aerosol|airborne|respirable|breathing zone|dust|wear debris',a)]:
  z=re.search(pat,s,re.I)
  if z:flags[name]=z[0]
 return flags
H={i:hits(i) for i in B}


def more(i):
 b=B[i]
 s=' '.join([A[i]['Title']]+[b[k] for k in ('question','design','unit','comparator','result','limits','reason','missing')])
 matches=[]
 for tag,p in [('Clinical',r'clinical trial|in patients|split[ -]mouth|\bRCT\b|\d (?:patients|participants|volunteers|children)\b|caries arrest|arrest of (?:caries|lesion)|implant survival|implant success|patients received|prosthesis delivery|ISQ\b|periotest|all.lesions|restoration failure|in situ (?:trial|appliance|exposure)|[0-9]+.year follow.up'),
 ('Grades',r'micromet(?:er|re)|micro[- ](?:and |or |versus |vs|size|particle|nano)|microsiz|micron\b|micrometric|microcrystal|microparticle|nano[- ](?:and |or |versus |vs|micro)|size[ -](?:depend|compar|contrast|series|effect|alone|match|grad)|coarse|finer|finest|\bgrades?\b|\bdifferent (?:particle )?(?:sizes|diameters)|\d+.{1,13}(?:vs\.?|and|/|or|to|versus|–|&|,|x) (?:about |nominally |approximately )?\d+(?:\.\d+)?[ -]?(?:nm|μm|µm|nanomet)|\d+\s?nm.{1,50}\d+\s?nm|[0-9]+.?(?:nm|μm|µm).{0,42}(?:nano|micro)|smaller.{0,40}larger|different sizes|nano.micr|micr[o].nano'),
 ('Strength or wear',r'flexural|diametral|fracture resistance|compressive strength|tensile strength|shear strength|bond strength|wear (?:depth|loss|resistance)|erosive wear|wear rate|surface wear|abrasive wear|abrasion resistance|push.out|failure load|breaking load|breaking strength|fracture load|tooth wear|material loss|root wear')]:
  m=re.search(p,s,re.I)
  if m:matches.append(tag)
 return matches
M={i:more(i) for i in B}


review = indexed(read("Source_checks"),"Rank")
cases = indexed(read("Case_decisions"),"Journal")
assert len(review) == 48 and set(review) <= set(B)
assert {i for i in cases if cases[i]["Set"]=="Original map"} == {int(x["Journal"]) for x in read("Chords","S6_Maps")}
assert {i for i in cases if cases[i]["Set"]=="Table 2"} == set(range(28,33))
assert len(cases)==22 and len(read("Claim_checks"))==12
for i,x in review.items():
    assert x["PMID"]==A[i]["PMID"] and x["SHA256"]==B[i]["source_sha256"]
    assert x["Source"]==A[i]["Article"]
    if x["Journal"]:
        j=int(x["Journal"])
        assert R[j]["PMID"]==x["PMID"] and R[j]["Source"].lower().endswith(B[i]["DOI"].lower())
        if 28 <= j <= 33:
            assert cases[j]["Decision"]==x["Reason"]
            assert cases[j]["Set"]==x["Role"]


def clinical(i):
    # Search across the design and observed unit. A human donor does not imply a patient endpoint.
    r=B[i]
    text=" ".join(r[k] for k in ["question","design","unit","comparator"])
    if i==5048:
        return "Existing exposure example"
    if re.search(r"\b(implant|implants|peri-implant|osseointegration|osseointegrated)\b",text,re.I):
        return "Implant context. No comparable linked human placement and success series established."
    if re.search(r"\b(SDF|NSF|NSSF|arrest|silver fluoride|silver diamm?ine|carious|caries)\b",text,re.I):
        return "Caries or related term. No comparable randomized whole-child arrest result established."
    if re.search(r"\b(rats?|mice|rabbits?|dogs?|canine model|rodents?|porcine|murine)\b",r["unit"]+" "+r["design"],re.I):
        return "Animal or animal-derived material indicated. No matching human trial established."
    if re.search(r"\b(extracted|blocks?|slabs?|wells?|bars?|cultures?|discs?|disks?|roots?|teeth|specimens?)\b",r["unit"],re.I):
        return "Specimen or assay units recorded. No matching human trial established."
    if "Human" in H[i] or "Clinical" in M[i]:
        return "Human or clinical cue, but neither target clinical comparison established."
    return "Neither target trial identified in the recorded design and unit."


def route(i):
    if i in review:
        return review[i]["Role"],review[i]["Reason"]
    if i in (4258,5048,5749):
        return "Existing use","Retain the cited illustration for its original purpose. No new matched grade pair established."
    h=set(H[i])|set(M[i])
    if "Strength or wear" in h:
        if h & {"Grades","Micro","Loading","Grade","Geometry","Check"}:
            return "Compare arms","Mechanical cue. The recorded arms do not establish the same constituent in matched micro and nano grades at a fixed loading in a common base."
        return "Endpoint only","A mechanical term occurs, but a matched nano and micro pair is not established by the comparator and design."
    if h & {"Grade","Micro","Loading","Geometry","Grades","Check"}:
        return "Contrast cue","A size, formulation or structure term occurs. The record does not establish a matched pair with tabulated failure strength or wear."
    if h & {"Human","Clinical","Silver","Implant","Exposure"}:
        return "Clinical or exposure cue","The recorded unit and comparator do not establish a replacement trial or a matched mechanical series."
    return "Other endpoint or design","No combined target contrast and endpoint identified. Retain the specific comparison, observation unit and limitations for review."


follow = indexed(read("Arm_review_87"),"Rank")
assert len(follow)==87
assert set(follow)=={i for i in B if route(i)[0]=="Compare arms"}
assert set(follow).isdisjoint(review)
data=[]
for i,r in sorted(B.items()):
    assert all(r[k].strip() for k in "question design unit comparator result limits reason locations missing".split())
    for field in ["PMID","DOI"]:
        assert r[field]==A[i][field]==S[i][field]
    assert re.fullmatch("[0-9a-f]{64}",r["body_sha256"])
    assert A[i]["Title"] and r["scope"]=="BODY"
    action,why=route(i)
    j=review[i]["Journal"] if i in review else r["journal_reference"]
    if j:
        assert R[int(j)]["PMID"]==r["PMID"]
    cues="; ".join(dict.fromkeys(list(H[i])+M[i])) or "None"
    x=dict(Rank=i,PMID=r["PMID"],DOI=r["DOI"],Title=A[i]["Title"],Journal=j,Role=action,
           Reason=why,Clinical_check=clinical(i),Cues=cues,Question=r["question"],Design=r["design"],
           Unit=r["unit"],Comparison=r["comparator"],Recorded_result=r["result"],Recorded_limits=r["limits"],
           Location=r["locations"],Unavailable_or_caveat=r["missing"],Prior_label=r["decision"],
           Prior_reference=r["journal_reference"],Record_version=r["version"],
           Source_level="Original XML checked" if i in review else "Record only",Article=A[i]["Article"])
    if i in follow:
        row = follow[i]
        assert row["PMID"]==x["PMID"] and row["Title"]==x["Title"]
        assert row["Table_2"]=="Exclude" and row["Clinical_replacement"]=="No"
        x.update(Role="Outside Table 2 after arm check", Reason=row["Reason"],
                 Clinical_check="No substitute for either human trial in the checked comparison.",
                 Source_level="Preprint and journal abstract" if i==36 else "Follow-up article check")
    data.append(x)
assert Counter(x["Prior_label"] for x in data)=={"HOLD":1176,"ADD":380,"EXCLUDE":91,"CONTEXT":290}
assert {x["Journal"] for x in data if x["Journal"]}=={"52","71","125","27","28","29","30","31","32","33"}
assert {x["Rank"] for x in data if x["Role"]=="Table 2"}=={1155,1186,2270,3822,5309}
assert {int(x["Journal"]) for x in data if x["Role"]=="Table 2" and x["Prior_label"]=="ADD"}=={29,30,31}
assert {int(x["Journal"]) for x in data if x["Role"]=="Table 2" and x["Prior_label"]=="HOLD"}=={28,32}
assert len({x["Rank"] for x in data if x["Source_level"]=="Original XML checked"})==48
stream=io.StringIO()
w=csv.DictWriter(stream,fieldnames=list(data[0]),delimiter="\t",lineterminator="\n")
w.writeheader()
w.writerows(data)
target=here/"Rescreen_1937.tsv"
if "--write" in sys.argv:
    target.write_bytes(stream.getvalue().encode())
assert target.read_bytes()==stream.getvalue().encode()
arms=read("Matched_arms")
assert len(arms)==15
for x in arms:
    assert review[int(x["Rank"])]["Journal"]==x["Journal"]
    assert D(x["Nano"])-D(x["Reference"])==D(x["Nano_minus_reference"])
diff=[D(x["Nano_minus_reference"]) for x in arms]
assert diff[:4]==[D(x) for x in ("-0.51","-10.24","-30.50","-59.13")]
assert all(x>0 for x in diff[4:6]+diff[8:12]) and all(x<0 for x in diff[6:8])
assert diff[12]>0>diff[13] and diff[14]>0
print("Checked 1937 records, 48 initial checks, 87 follow-up checks, 16 original cases, five initial extensions and one comparator boundary.")
print(Counter(x["Role"] for x in data))
print("Checked 15 arm contrasts and presence of 12 claim checks. This script cannot independently adjudicate a study.")
