"""Replay the archived PubMed screen on local PubMed XML or XML.GZ batches.
Run with Python 3.12. No network or third-party packages are required.
Input ranks are fixed by the dated PMID manifest. Do not apply rank rules to a new search.
"""
from pathlib import Path
import csv, gzip, json, hashlib, sys, argparse, collections, xml.etree.ElementTree as ET
from screen_rules import final_rules, classify
from ledger_adjustments import apply_adjustments

folder = Path(__file__).resolve().parent
def read(path):
    with path.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))
def save(path, records):
    with path.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(records[0]),delimiter='\t')
        w.writeheader()
        w.writerows(records)
def compact(x):
    return ' '.join(x.split())
def xmltext(node):
    return compact(''.join(node.itertext())) if node is not None else ''
def unpack(path):
    data=path.read_bytes()
    if path.suffix=='.gz':
        data=gzip.decompress(data)
    for z in ET.fromstring(data):
        pm=z.findtext('.//PMID')
        a=z.find('.//Article')
        if a is None:
            a=z.find('.//BookDocument')
        if not pm or a is None:
            continue
        yield dict(pm=pm,title=xmltext(a.find('ArticleTitle')),
                   ab=compact(' '.join(xmltext(v) for v in a.findall('Abstract/AbstractText'))),
                   pub='|'.join(xmltext(v) for v in a.findall('.//PublicationType')),
                   mesh=[xmltext(v) for v in z.findall('.//MeshHeading/DescriptorName')],
                   kw=[xmltext(v) for v in z.findall('.//Keyword')],
                   notices=[v.attrib['RefType'] for v in z.findall('.//CommentsCorrections')])
def fingerprint(row):
    fields=['pm','rank','title','ab','pub','mesh','kw','notices','orp']
    wire=json.dumps([row[k] for k in fields],ensure_ascii=False,separators=(',',':')).encode()
    return hashlib.sha256(wire).hexdigest()
def fixed_inputs():
    rows=read(folder/'PMID_inputs.tsv')
    if len(rows)!=7917 or len(set(r['PMID'] for r in rows))!=7917:
        raise ValueError('Expected 7917 unique PMIDs')
    for i,r in enumerate(rows,1):
        if int(r['Rank'])!=i:
            raise ValueError('Rank mismatch')
    return rows
def run(xml):
    index=fixed_inputs()
    source={}
    for f in sorted(xml.iterdir()):
        if not f.is_file() or not f.name.endswith(('.xml','.xml.gz','.gz')):
            continue
        for r in unpack(f):
            if r['pm'] in source:
                raise ValueError('Duplicate PMID '+r['pm'])
            source[r['pm']]=r
    requested={x['PMID'] for x in index}
    if set(source)!=requested:
        raise ValueError(f'Expected the fixed PMID set. Missing {len(requested-set(source))}, extra {len(set(source)-requested)}')
    result=[]
    for meta in index:
        item=source[meta['PMID']]
        item.update(rank=int(meta['Rank']),orp=meta['OpenAlex_flag']=='1')
        item['same']=fingerprint(item)==meta['Input_SHA256']
        item['base_code']=classify(item)['code']
        item.update(final_rules(item))
        item['rule_code']=item['code']
        result.append(item)
    apply_adjustments(result)
    out=[]
    for x in result:
        out.append(dict(Rank=x['rank'],PMID=x['pm'],Input_match=int(x['same']),
                        Base=x['base_code'],Refined=x['rule_code'],Code=x['code'],
                        Route={'I':'Candidate','B':'Background or case','H':'Unresolved','X':'Set aside'}[x['code'][0]],
                        Material_cue=x['material'],Application_cue=x['dental'],Outcome_cue=x['endpoint']))
    return out
def compare(out):
    # Reference results are opened only after all calls to the classifier.
    expected=read(folder.parent/'Selection.tsv')
    if len(out)!=len(expected):
        raise ValueError('Reference row count differs')
    fields='Rank PMID Route Code Material_cue Application_cue Outcome_cue'.split()
    errors=collections.Counter(k for x,y in zip(out,expected) for k in fields if str(x[k])!=y[k])
    drift=sum(1-int(x['Input_match']) for x in out)
    print('Rows:',len(out),'Changed input fingerprints:',drift,'Field disagreements:',dict(errors))
    print('Routes:',dict(collections.Counter(x['Route'] for x in out)))
    print('Changed codes, base to refined / refined to ledger / base to ledger:',
        *[sum(x[a]!=x[b] for x in out) for a,b in [('Base','Refined'),('Refined','Code'),('Base','Code')]])
    return bool(errors or drift)
if __name__=='__main__':
    arg=argparse.ArgumentParser(description=__doc__)
    arg.add_argument('xml_folder',type=Path)
    arg.add_argument('--out',type=Path,default=Path('replayed.tsv'))
    args=arg.parse_args()
    if args.out.exists():
        arg.error('Choose a new output path')
    out=run(args.xml_folder)
    save(args.out,out)
    sys.exit(compare(out))
