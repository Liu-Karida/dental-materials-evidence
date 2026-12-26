"""Offline integrity checks. No remote calls. Run with Python 3.12."""
from pathlib import Path
import collections, csv, hashlib, sys
from replay_screen import read, fixed_inputs, compare
here=Path(__file__).resolve().parent
def need(condition,message):
    if not condition:
        raise ValueError(message)
def main():
    for line in (here/'checksums.sha256').read_text(encoding='utf-8').splitlines():
        digest,name=line.split('  ',1)
        need(hashlib.sha256((here/name).read_bytes()).hexdigest()==digest,name)
    trace=read(here/'Stage_codes.tsv')
    index=fixed_inputs()
    selected=read(here.parent/'Selection.tsv')
    need(len(trace)==len(selected)==len(index),'Rows')
    for a,b,c in zip(trace,index,selected):
        need(a['PMID']==b['PMID']==c['PMID'] and a['Rank']==b['Rank']==c['Rank'],'Identifiers')
        need(a['Code']==c['Code'] and a['Route']==c['Route'],'Routing')
    for x,y,count in [('Base','Refined',133),('Refined','Code',14),('Base','Code',146)]:
        need(sum(a[x]!=a[y] for a in trace)==count,'Edits')
    prior={r['Rank']:r for r in read(here.parent/'Assessment_1937.tsv')}
    review={r['rank']:r for r in read(here.parent/'Body_review_1937.tsv')}
    queue=read(here/'Review_inputs.tsv')
    need(len(queue)==len(review)==len(prior)==len({r['Rank']for r in queue})==1937,'Review set')
    for r in queue:
        k=r['Rank']
        x,y=prior[k],review[k]
        need(x['PMID']==r['PMID']==y['PMID']==selected[int(k)-1]['PMID'],k)
        need(x['Decision']==y['prior'] and x['Initial_decision']==y['initial'],k)
        need(y['body_sha256']==r['Text_SHA256'] and y['reason'].strip(),k)
    counts=collections.Counter(x['decision'] for x in review.values())
    need(counts==dict(ADD=380,CONTEXT=290,HOLD=1176,EXCLUDE=91),'Decisions')
    need(sum(x['prior']!=x['decision'] for x in review.values())==1472,'Transitions')
    print('Offline checks passed for 7917 routes and 1937 reassessment records.')
    if len(sys.argv)>1:
        result=read(Path(sys.argv[1]))
        need(not compare(result),'XML replay differs')
        need(all(r[k]==w[k] for r,w in zip(result,trace) for k in w),'Intermediate codes')
        print('All replayed stages matched the archived trace.')
if __name__=='__main__':
    main()
