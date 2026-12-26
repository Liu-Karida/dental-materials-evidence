"""Check the archived counts, links and selected numerical comparisons, not clinical judgments."""
import csv,hashlib,math
from pathlib import Path
from collections import Counter
root=Path(__file__).resolve().parents[1]
def read(n,f):
 p=next(root.glob('S%d_*'%n))/(f+'.tsv')
 with p.open(encoding='utf-8-sig',newline='')as h:return list(csv.DictReader(h,delimiter='\t'))
s=read(1,'Selection');a=read(1,'Candidate_followup');c=read(1,'Content_checks')
assert len(s)==len({x['PMID'] for x in s})==7917
assert {x['PMID']for x in a}=={x['PMID']for x in s if x['Route']=='Candidate'}
assert len(a)==5706 and sum(r['Stage']!='No verified text' for r in a)==2919
late=read(1,'Later_access')
assert len(late)==1 and late[0]['PMID'] in {x['PMID']for x in a if x['Stage']=='No verified text'}
assert len(c)==2735 and len({x['PMID']for x in read(1,'EuropePMC_rows')})==888
b=read(1,'Body_review_1937');old=read(1,'Assessment_1937')
assert len(b)==len(old)==len({r['PMID'] for r in b})==1937
assert {(x['PMID'],x['rank'],x['prior'])for x in b}=={(x['PMID'],x['Rank'],x['Decision'])for x in old}
refs=read(2,'References');assert len(refs)==130
assert [r['Source'] for r in refs[106:108]]==['https://doi.org/10.7759/cureus.121458','https://doi.org/10.3390/antibiotics14121191']
assert refs[107]['PMID']==s[945]['PMID']=='41463694' and s[945]['Rank']=='946'
assert not {'107','108'} & {x['Journal'] for x in read(7,'Screening')}
assert not {'107','108'} & {x['Journal'] for x in read(3,'Report_roles')}
assert all(not x['journal_reference'] or x['PMID']==refs[int(x['journal_reference'])-1]['PMID']for x in b)
assert len(read(3,'Comparison_selection'))==33
scores=read(6,'Scores');assert len(scores)==12 and len({x['Key'] for x in scores})==10
assert Counter(r['Overall']for r in scores)=={'1':5,'2':7}
for r in scores:
 for k in range(1,6):
  p='D'+str(k);assert r[p]=={'H':'1','S':'2','L':'3'}[next(v[0]for key,v in r.items() if key.startswith(p+' '))]
 assert r['Overall']=={'Some concerns':'2','High':'1'}[r['Judgment']]
 assert refs[int(r['Journal'])-1]['Key']==r['Key']
assert len(read(3,'Signaling'))==264
data={int(r['Index']):r for r in read(5,'study_data')}
assert len(data)==81 and 20 not in data and 21 not in data
for x in data.values():assert refs[int(x['Journal'])-1]['Key']==x['study']
def rate(i):return int(data[i]['events'])/int(data[i]['total'])
def diff(i,j):return 100*(rate(i)-rate(j))
for i,j,p in [(18,19,3.4),(1,2,13.4),(3,4,15.0),(7,8,22.8),(28,29,7.7),(30,31,11.1)]:assert round(diff(i,j),1)==p
assert round(diff(12,11),2)==-1.93 and round(diff(14,13),2)==-2.00
for i,val in [(22,5.21),(24,3.60),(26,5.65),(64,1.33)]:assert round(float(data[i]['value'])-float(data[i+1]['value']),2)==val
sc=read(6,'Scenarios')
assert len(sc)==12
for r in sc:assert round(100*(84+int(r['Fluoride_extra'])-85-int(r['HAP_extra']))/97,2)==float(r['Fluoride_minus_HAP_pp'])
exp=[14-2*k for k in range(7)]+[round(-400/97,2),round(100/97,2),math.ceil(628*972/881-547)]+[round(100*(628/881-(547+k)/972),2)for k in [0,63,191]]+[105-64]+[round(100*(105-64-k)/180,2)for k in (0,30)]
assert exp==[float(x['Value'])for x in read(5,'Sensitivity')]
z=read(4,'Modeled_release');assert len(z)==362
for x in z:
 k={'pH 4.5':0.094,'pH 7.2':0.047}[x['Model']]
 assert float(x['Rate_per_hour'])==k
 assert abs(float(x['Predicted_percent'])-100*(1-math.exp(-k*float(x['Hours']))))<1e-7
for x in read(5,'Airborne_particles'):assert abs(100*(1-float(x['Spray_mean'])/float(x['Dry_mean']))-float(x['Percent_lower']))<0.00051
for x in read(6,'Credits'):
 f=root/'S6_Maps'/x['File']
 assert hashlib.sha256(f.read_bytes()).hexdigest()==x['SHA256']
print('Verified record links, appraisal codes, numerical checks and image source hashes.')

context=read(2,'Context_sources')
assert len(context)==43 and len({q['PMID'] for q in context})==43
library={r['Local_work']:r['PMID'] for r in read(1,'Library_decisions')}
assert all(library[r['Library_work']]==r['PMID']==refs[int(r['Journal'])-1]['PMID'] for r in context)
assert all(r['Citation'].startswith('['+str(i)+'] ') and int(r['Journal'])==i for i,r in enumerate(refs,1))
ch=read(6,'Chords')
assert len(ch)==len({r['Key'] for r in ch})==16
assert len({r['Key'] for r in ch}&{r['Key'] for r in read(3,'Comparison_selection')})==13
for n,f in [(6,'Chords'),(6,'Settings'),(3,'Comparison_selection'),(3,'Outcome_matrix'),(3,'Signaling')]:
 for r in read(n,f):
  j=r.get('Journal',r.get('Reference'))
  if j:assert refs[int(j)-1]['Key']==r['Key']
for r in read(6,'Credits'):assert refs[int(r['Journal_ref'])-1]['Source'].lower()==r['DOI'].lower()
print('Verified 130 source links, 43 context records and report sets.')

files={r['file_id']:r for r in read(1,'File_inventory')}
works={r['Local_work']:r for r in read(1,'Library_decisions')}
for r in context:
 source=works[r['Library_work']]
 assert r['File_ID'] in source['File_IDs'].split()
 assert files[r['File_ID']]['work_key'].lower()==source['Identifier'].lower()
 assert r['PDF_pages'] and r['Topic'] and r['Section']
 assert r['Source']==refs[int(r['Journal'])-1]['Source']
print('Verified 43 contextual citation links to the file inventory.')
cross=read(3,'Report_roles')
assert len(cross)==len({r['Key'] for r in cross})==36
assert {r['Key']for r in cross if r['In_map_16']=='yes'}=={r['Key']for r in ch}
assert {r['Key']for r in cross if r['In_pool_33']=='yes'}=={r['Key']for r in read(3,'Comparison_selection')}
assert all(int(r['Appraisals'])==sum(q['Key']==r['Key'] for q in scores) for r in cross)
assert {(r['rank'],r['PMID'],r['journal_reference']) for r in b if r['rank']=='4937'}=={('4937','32178372','27')}
assert sum(bool(x['journal_reference']) for x in b if x['decision']=='ADD')==4
for i,lo,est,hi in [(89,1.10,1.71,2.65),(90,1.52,2.37,3.69)]:
 assert tuple(float(data[i][x]) for x in ['lower','value','upper'])==(lo,est,hi)
val=lambda i:float(data[i]['value'])
assert round(100*(val(53)/val(51)-val(52)/val(50)),2)==21.45
assert round(val(54)-val(55),1)==20.7
assert (int(data[30]['total']),int(data[31]['total']))==(20-1,20-2)
assert sum(int(data[k]['total']) for k in [28,29])==50
assert sum(int(data[k]['events']) for k in [28,29])==48
assert len(read(4,'Rate_sensitivity'))==2
for x in read(4,'Rate_sensitivity'):
 r=next(t for t in read(4,'Rate_check') if t['Condition']==x['Condition'])
 assert float(r['Reported_fitted_rate_per_hour'])==float(x['Fitted_k'])
 assert abs(math.log(2)/float(r['Reported_half_life_hours'])-float(x['From_rounded_half_life_k']))<1e-8
 for key,output in [('Fitted_k','Main_prediction_percent'),('From_rounded_half_life_k','Alternative_percent')]:
  assert abs(100*(1-math.exp(-12*float(x[key])))-float(x[output]))<1e-8
 assert abs(float(x['Alternative_percent'])-float(x['Main_prediction_percent'])-float(x['Alternative_minus_main_pp']))<1e-8
print('Checked 36 report roles, child ORs, denominators, recovery and fitted versus rounded rate predictions.')

credits=read(6,'Credits')
assert len(credits)==len({r['File'] for r in credits})==7
assert len({r['DOI'] for r in credits})==5
assert Counter(r['Panel'] for r in credits)==Counter(['3b','3c','8c','8d','8d','8d','6b'])
assert {r['Journal_ref'] for r in credits if r['Panel']!='Archive only'}=={'13','52','8','9','54'}
for r in credits:
 assert r['Licence']=='https://creativecommons.org/licenses/by/4.0/'
 assert r['Authors'] and r['Copyright_notice'] and r['Changes'] and r['Source_panels']
 assert r['Figure_PDF'].endswith('#page='+r['PDF_page'])
 assert r['Notice_PDF'].endswith('#page='+r['License_PDF_page'])
 assert r['Figure_PDF'].split('#')[0]==r['Notice_PDF'].split('#')[0]
 assert r['Article_PMCID'] in r['Figure_PDF'] and len(r['Source_PDF_SHA256'])==64
 assert r['Original_figure'].startswith('https://pmc.ncbi.nlm.nih.gov/articles/'+r['Article_PMCID']+'/figure/')
print('Checked 7 source image records and license locators across five articles. No live rights determination.')
