"""Convert the journal data to editable TikZ sources. Run XeLaTeX on each .tex file."""
from pathlib import Path
import csv,math
root=Path(__file__).resolve().parent
def read(file):
 with file.open(encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=',' if file.suffix=='.csv' else '\t'))
scores,data,checks=[read(root/'data'/(q+'.tsv'))for q in ['Scores','Comparisons','Sensitivity']]
calc=read(root/'Excel_values.csv')
assert len(calc)==len(data)==42
for q,t in zip(data,calc):
 assert q['Journal']==t['Report'] and q['Setting']==t['Setting'] and t['Test']==q['Endpoint']
 assert abs(float(q['Nano'])-float(q['Micro'])-float(t['Difference']))<1e-6
 assert abs(float(t['Difference'])-float(q['Difference']))<1e-6
 q['diff']=float(t['Difference'])
preamble=r"""\documentclass[tikz,border=1.6mm]{standalone}
\usepackage{fontspec}
\setsansfont{Arial}
\definecolor{ink}{HTML}{171A1C}
\definecolor{slate}{HTML}{424B54}
\definecolor{navy}{HTML}{215C86}
\definecolor{sea}{HTML}{008779}
\definecolor{plum}{HTML}{B72C66}
\definecolor{violet}{HTML}{7963A5}
\definecolor{gold}{HTML}{D58A22}
\definecolor{light}{HTML}{D2DCE1}
\definecolor{teal}{HTML}{69C5B6}
\definecolor{ochre}{HTML}{F8DFAD}
\definecolor{high}{HTML}{BD3B69}
\definecolor{tealTwo}{HTML}{087D81}
\definecolor{graydot}{HTML}{C4CFD4}
\definecolor{aqua}{HTML}{45C2AF}
\definecolor{coral}{HTML}{ED795F}
\definecolor{indigo}{HTML}{474C8F}
\definecolor{pale}{HTML}{E8EDEE}
\begin{document}
\sffamily
\begin{tikzpicture}[x=1mm,y=-1mm,inner sep=0pt,outer sep=0pt,text=ink,draw=ink,line cap=round,line join=round]
"""
def start():
 global src
 src=[preamble]
 src.append('\\definecolor{ink}{HTML}{141C27}\n\\definecolor{slate}{HTML}{394655}\n\\definecolor{navy}{HTML}{3056B7}\n\\definecolor{sea}{HTML}{008C83}\n\\definecolor{plum}{HTML}{D41B62}\n\\definecolor{violet}{HTML}{8A41AB}\n\\definecolor{gold}{HTML}{F39712}\n\\definecolor{light}{HTML}{C9D5DC}\n\\definecolor{teal}{HTML}{10BAAC}\n\\definecolor{high}{HTML}{CA165A}\n\\definecolor{graydot}{HTML}{BDCBD4}\n\\definecolor{aqua}{HTML}{4EDAC6}\n\\definecolor{indigo}{HTML}{4E3790}\n\\definecolor{pale}{HTML}{E8EDF1}\n\\definecolor{deep}{HTML}{173968}\n\\definecolor{lagoon}{HTML}{00877D}\n\\definecolor{yellow}{HTML}{FFCF62}\n\\definecolor{ice}{HTML}{D5F5EF}\n\\definecolor{shell}{HTML}{FDE3EB}\n\\definecolor{berry}{HTML}{991145}')
def add(line):src.append(line)
def txt(x,y,s,align='center',size=6.9,c='ink',bold=False,rot=0):
 s=str(s).replace('%',r'\%').replace('&',r'\&')
 add(r'\node[anchor=%s,text=%s,rotate=%s,font={\fontsize{%s}{%s}\selectfont%s}] at (%.4f,%.4f) {%s};'%(align,c,rot,size,size*1.12,r'\bfseries' if bold else '',x,y,s))
def ln(x,y,xx,yy,c='ink',w=.44,extra=''):
 add(r'\draw[%s,line width=%.3fpt%s] (%.4f,%.4f) -- (%.4f,%.4f);'%(c,w,extra,x,y,xx,yy))
def box(x,y,w,h,c,stroke='none',lw=.4):
 add(r'\path[fill=%s,draw=%s,line width=%.3fpt] (%.4f,%.4f) rectangle ++(%.4f,%.4f);'%(c,stroke,lw,x,y,w,h))
def dot(x,y,r,c,stroke='none',lw=.45):
 add(r'\path[fill=%s,draw=%s,line width=%.3fpt] (%.4f,%.4f) circle[radius=%.4fmm];'%(c,stroke,lw,x,y,r))
def diamond(x,y,r,c):
 add(r'\fill[%s] (%.4f,%.4f) -- ++(%.4f,%.4f) -- ++(%.4f,%.4f) -- ++(%.4f,%.4f) -- cycle;'%(c,x-r,y,r,-r,r,r,-r,r))

def end(j):
 add('\\end{tikzpicture}\n\\end{document}\n')
 (root/('Fig_%02d.tex'%j)).write_text('\n'.join(src),encoding='utf8')

from PIL import Image
import sys
from collections import Counter
m=root.parent;archive=m.parent
def table(path):return read(archive/(path+'.tsv'))
d={int(r['Index']):r for r in table('S5_Panels/study_data')}
v=lambda i:float(d[i]['value'])
sd=lambda i:float(d[i]['sd'])
pc=lambda i:100*int(d[i]['events'])/int(d[i]['total'])
pair=lambda i:d[i]['events']+'/'+d[i]['total']
te='sea';ma='plum';nv='navy';sl='slate';ic='light'
def let(x,y,t):txt(x,y,t,'west',8.9,'ink',True)
def mark(x,y,c,k=0,r=.83):
 if k==0:dot(x,y,r,c)
 if k==1:box(x-r*.88,y-r*.88,1.76*r,1.76*r,'white',c,.76)
 if k==2:diamond(x,y,r*1.3,c)
 if k==3:dot(x,y,r,'white',c,.7)
def key(x,y,c,k,t,size=6.7):
 mark(x,y,c,k);txt(x+2.25,y,t,'west',size)
def linepath(pts,c,w=.8,option=''):
 add(r'\draw[%s,line width=%.3fpt%s] '%(c,w,option)+' -- '.join('(%.4f,%.4f)'%t for t in pts)+';')
def whisk(x,y,e,c,k=0,vertical=False,r=.83):
 if vertical:
  ln(x,y-e,x,y+e,c,.58)
  for u in [y-e,y+e]:ln(x-.72,u,x+.72,u,c,.55)
 else:
  ln(x-e,y,x+e,y,c,.58)
  for u in [x-e,x+e]:ln(u,y-.72,u,y+.72,c,.55)
 mark(x,y,c,k,r)
def axis(x,y,w,h,xlim,ylim,xt,yt,xlabel='',ylabel='',frame=False):
 X=lambda n:x+(n-xlim[0])*w/(xlim[1]-xlim[0])
 Y=lambda n:y+h-(n-ylim[0])*h/(ylim[1]-ylim[0])
 ln(x,y+h,x+w,y+h)
 if yt or frame:ln(x,y,x,y+h)
 if frame:ln(x,y,x+w,y);ln(x+w,y,x+w,y+h)
 for t in xt:
  q,s=t if isinstance(t,tuple) else (t,str(t))
  ln(X(q),y+h,X(q),y+h+1);txt(X(q),y+h+3.4,str(s).replace('-','−'),'center',6.35)
 for t in yt:
  q,s=t if isinstance(t,tuple) else (t,str(t))
  ln(x-1,Y(q),x,Y(q));txt(x-1.85,Y(q),str(s).replace('-','−'),'east',6.35)
 if xlabel:txt(x+w/2,y+h+8.15,xlabel,'center',7)
 if ylabel:txt(x-(10.4 if max(len(str(n)) for n in yt)<4 else 10.9),y+h/2,ylabel,'center',7,'ink',False,90)
 return X,Y
def field(name,x,y,w,crop=None):
 file=('../Jun_Fig4.png' if name=='jun' else '../../S5_Panels/assets/x'+name+'_0.png')
 with Image.open(root/file) as im:W,H=im.size
 l,t,r,b=crop if crop else (0,0,W,H)
 assert 0<=l<r<=W and 0<=t<b<=H
 sc=w/(r-l);h=(b-t)*sc
 add(r'\begin{scope}')
 add(r'\clip (%.5f,%.5f) rectangle ++(%.5f,%.5f);'%(x,y,w,h))
 add(r'\node[anchor=north west] at (%.5f,%.5f) {\includegraphics[width=%.6fmm,height=%.6fmm]{%s}};'%(x-l*sc,y-t*sc,W*sc,H*sc,file))
 add(r'\end{scope}')
 return h
dash=',dash pattern=on 1.9pt off 1.45pt'
dotted=',dash pattern=on .32pt off 1.12pt'


def fig2():
 start()
 rr=table('S3_Appraisal/Appraisal_restrictions')
 assert len(rr)==12 and [(r['Key'],r['Journal'],r['Judgment']) for r in rr]==[(r['Key'],r['Journal'],r['Judgment']) for r in scores]
 keys=['Keep_outcome','Keep_report','Keep_group']
 assert [sum(int(z[k]) for z in rr)for k in keys]==[7,6,5]
 ds=['D1','D2','D3','D4','D5','Overall']
 labs=[('HAP toothpaste','DMFS, ITT'),('HAP toothpaste','DMFS, PP'),('nHAP lotion','Block recovery'),('NSF','Arrest per surface'),('NSF','Arrest per child'),('NSF','Family impact'),('Nanohybrid resin','Class II failure'),('Doxycycline / light','PPD and CAL'),('Curcumin','PPD and CAL'),('HAP coating','Early stability'),('HAP coating','Implant success'),('Calcium surface','Bone contact')]
 def p(t,r):return (r*math.sin(math.radians(t)),-r*math.cos(math.radians(t)))
 def pt(t,r):return '(%.5f,%.5f)'%p(t,r)
 def arc(t,u,r):return ' -- '.join(pt(t+(u-t)*i/32,r)for i in range(33))
 def band(t,u,l,h,c):
  add(r'\path[fill=%s,draw=none] '%c+arc(t,u,h)+' -- '+arc(u,t,l)+' -- cycle;')
 a=lambda i:37.2+23.8*(i+.5)
 colors=['','high','yellow','lagoon']
 for i,r in enumerate(scores):
  mid=a(i);u=mid-11.73;w=mid+11.73
  txt(*p(mid,16.55),r['Journal'],'center',6.65,sl,True)
  for j,k in enumerate(ds):
   n=int(r[k]);inner=19.2+4.58*j+(0.76 if j==5 else 0);h=4.43 if j<5 else 5.55
   band(u,w,inner,inner+h,colors[n])
   txt(*p(mid,inner+h/2),' HSL'[n],'center',6.55 if j<5 else 7.55,'white' if n in [1,3] else 'ink',j==5)
  for j,k in enumerate(keys):
   inn=49.45+j*3.62;keep=int(rr[i][k])
   band(u,w,inn,inn+3.44,'deep' if keep else 'pale')
   if keep:dot(*p(mid,inn+1.72),.67,'white')
   else:dot(*p(mid,inn+1.72),.56,'white','slate',.45)
  side=1 if i<6 else -1
  tx=[52,65,67,60,44,23][i if i<6 else 11-i]*side
  ty=[-45,-21,7.5,34,54.5,64.5][i if i<6 else 11-i]
  linepath([p(mid,62.25),p(mid,64.25),(tx-side*2.1,ty),(tx-side*.95,ty)],sl,.43)
  align='west' if side==1 else 'east'
  txt(tx,ty-1.55,labs[i][0],align,7.25,'ink',True)
  txt(tx,ty+1.95,labs[i][1],align,6.95,sl)
 groups=[(0,1,'I',nv),(2,2,'II',te),(3,5,'II–III','violet'),(6,6,'III',ma),(7,8,'Periodontal','gold'),(9,11,'Implant','indigo')]
 for i,j,name,c in groups:
  band(a(i)-11.63,a(j)+11.63,60.86,62.1,c)
  if i<7:assert all(scores[k]['Stage']==name for k in range(i,j+1))
 for name,n in Counter(q['Group']for q in rr).items():
  if n==1:continue
  inds=[i for i,r in enumerate(rr) if r['Group']==name]
  c=next(c for i,j,lab,c in groups if i<=inds[0]<=j)
  mid=(a(inds[0])+a(inds[-1]))/2
  for i in inds:
   add(r'\draw[%s,line width=.68pt] '%c+pt(a(i),13.9)+' .. controls '+pt(a(i),9.3)+' and '+pt(mid,9.8)+' .. '+pt(mid,6.1)+';')
   dot(*p(a(i),13.9),.6,c)
  dot(*p(mid,6.1),1.12,c)
 for j,k in enumerate(['Allocation','Deviations','Missing data','Measurement','Reporting','Overall','Outcome','Report','Cohort']):
  h=21.415+4.58*j if j<5 else (45.64 if j==5 else 51.17+(j-6)*3.62)
  txt(0,-h,k,'center',6.95,'ink',j==5)
  if j>=6:txt(9.6,-h,sum(int(q[keys[j-6]]) for q in rr),'center',7.2,'deep',True)
  for side in [-1,1]:
   off=[7.7,8,9,10,7.9,6.45,13,13,13][j]
   ln(side*off,-h,*p(side*36.7,h),ic,.5)
 txt(0,-16.55,'Ref.','center',6.4,sl)
 for x,c,k,name in [(-64,'high','H','High risk'),(-45,'yellow','S','Some concerns'),(-18,'lagoon','L','Low risk')]:
  box(x-1.85,71,3.7,3.7,c);txt(x,72.85,k,'center',6.5,'ink' if c=='yellow' else 'white',True)
  txt(x+3,72.85,name,'west',7)
 for x,k,name in [(2,1,'Retained'),(21,0,'Excluded')]:
  box(x-1.85,71,3.7,3.7,'deep' if k else 'pale')
  dot(x,72.85,.68,'white','none' if k else sl)
  txt(x+3,72.85,name,'west',7)
 for x in [40,45]:dot(x,72.85,.58,sl);ln(x,72.85,42.5,74.1,sl,.6)
 dot(42.5,74.1,.77,sl);txt(47,72.85,'Shared cohort','west',7)
 for x,(_,__,name,c) in zip([-56,-36,-16,9,31,58],groups):
  box(x-2.4,-67.9,4.8,1.45,c)
  txt(x+3.9,-67.2,('Caries ' if name.startswith('I')and name!='Implant' else '')+name,'west',6.85)
 end(2)






def fig3():
 start()
 for x,y,t in [(0,2,'a'),(89,2,'b'),(0,69,'c'),(89,69,'d')]:let(x,y,t)
 key(37,3,te,0,'20 wt%');box(57.9,1.9,2.2,2.2,ma);txt(61.35,3,'60 wt%','west',6.7)
 X,Y=axis(30,8,50,48,(1,4.6),(-.5,2.5),[1,2,3,4],[],'Flexural modulus (GPa)',frame=True)
 ln(X(v(34)),8,X(v(34)),56,sl,.48,dash)
 for j,name in enumerate(['Silica','Clusters','Glass']):
  y=16+j*16;cx=15.5
  box(cx-6.5,y-7.62,13,11.42,'ink')
  if j<2:
   for m1 in range(7):
    phi=math.pi*m1/3
    step=[4.16,2.75][j]
    dx=step*math.cos(phi) if m1<6 else 0
    dy=step*math.sin(phi) if m1<6 else 0
    dot(cx+dx,y-1.95+dy,1.29,'aqua','white',.36)
    dot(cx+dx-.33,y-2.28+dy,.42,'ice')
  else:
   add(r'\path[draw=white,fill=teal,line width=.36pt] (10.9,45.7) -- (14.9,41.5) -- (19.1,43) -- (20,47.7) -- (16,50) -- (11.25,48.4) -- cycle;')
   add(r'\fill[ice] (10.9,45.7)--(14.9,41.5)--(19.1,43)--(16.2,46.4)--cycle;')
   add(r'\fill[sea] (16.2,46.4)--(19.1,43)--(20,47.7)--(16,50)--cycle;')
   linepath([(10.9,45.7),(16.2,46.4),(19.1,43)],'white',.4);ln(16.2,46.4,16,50,'white',.4)
  txt(cx,y+6.15,name,'center',6.7)
  a,b=v(35+j),v(38+j)
  ln(X(a),y,X(b),y,'light',3.4);ln(X(a),y,X(b),y,'slate',.5)
  for k,val in enumerate([a,b]):
   dot(X(val),y,1.55,te) if k==0 else box(X(val)-1.42,y-1.42,2.84,2.84,ma)
   txt(X(val),y-3.2,'%.1f'%val,'center',6.55)
 for k,lab in enumerate(['Water','SAGF','Saliva']):key(118+k*17,3,[te,ma,nv][k],k,lab)
 X,Y=axis(116,8,55,48,(0,3050),(-.5,2.5),[0,1000,2000,3000],[],'Hydrodynamic diameter (nm)',frame=True)
 for j,l in enumerate([162,733,1323]):
  y=16+j*16
  field('8_8',95,y-7.65,14.45,(l,49,l+450,432))
  txt(102.23,y+6.4,['Amine','COOH','Plain'][j],'center',6.4)
  if j:ln(116,y-8,171,y-8,ic,.45)
  for k in range(3):
   i=[47,41,44][k]+j
   cy=y+(k-1)*3.9
   box(X(0)+.1,cy-1.08,X(v(i))-X(0)-.1,2.16,[te,ma,nv][k]+'!27!white')
   whisk(X(v(i)),cy,sd(i)*55/3050,[te,ma,nv][k],k,r=1.05)
   if k==2:txt(X(v(i)+sd(i))+2.2,y+3.9,int(v(i)),'west',6.35)
 for j,crop in enumerate([(429,3,825,365),(840,3,1236,365),(429,383,825,744),(840,383,1236,744)]):
  # Keep each 396-pixel field at 32 mm in the publication layout.
  field('jun',11.2+32.45*(j%2),73.835+29.69*(j//2),32.0,crop)
 dot(113,71,1.1,te);txt(115.5,71,'Nanohybrid only','west',6.8)
 box(142,70,2,2,ma);txt(145.4,71,'Hybrid only','west',6.8)
 X,Y=axis(114,76,55,52,(-.5,6.5),(0,15),range(7),range(0,15,2),'Pairs with two failures','Discordant pairs',True)
 r1,r2=[int(d[q]['events'])for q in [18,19]]
 for j,t in enumerate(table('S5_Panels/Sensitivity')[:7]):
  n=r1+r2-2*j
  assert n==int(t['Value'])
  for k in range(14):
   if k>=n:continue
   elif k<r1-j:dot(X(j),Y(k+.5),1.36,te)
   else:box(X(j)-1.23,Y(k+.5)-1.23,2.46,2.46,ma)
  txt(X(j),Y(n+.47),n,'center',6.5,'ink',True)
 end(3)





def fig7():
 start()
 for x,y,t in [(0,1.8,'a'),(86,1.8,'b'),(0,58,'c'),(86,58,'d')]:let(x,y,t)
 X,Y=axis(16,6,62,36,(-6,22),(-.5,1.5),[-5,0,5,10,15,20],[],'Fluoride − HAP (pp)',frame=True)
 box(X(20),6.12,X(22)-X(20)-.1,35.8,'shell')
 for x,c,code in [(0,sl,dotted),(v(17),ma,dash)]:ln(X(x),6,X(x),42,c,.64,code)
 txt(X(20)-1.1,24,'Margin','east',6.9,ma,True)
 for j,i in enumerate((11,13)):
  y=Y(1-j);a=pc(i+1)-pc(i);b=v(15+j)
  txt(13.3,y,['PP','ITT'][j],'east',7.45,'ink',True)
  ln(X(a),y,X(b),y,'navy!24!white',4.8);ln(X(a),y,X(b),y,nv,.83)
  ln(X(b),y-1.65,X(b),y+1.65,nv,1.1);dot(X(a),y,1.61,'deep')
  for x in (a,b):txt(X(x)-(1.4 if x==a else 0),y-4.2,('%+.2f'%x).replace('-','−'),'center',7,'deep')
 rows=table('S6_Maps/Scenarios')
 for j in range(3):
  txt(108,36-12*j,j,'east',7.2)
  for i in range(4):
   q=next(t for t in rows if int(t['HAP_extra'])==i and int(t['Fluoride_extra'])==j)
   n=100*((84+j)-(85+i))/97
   assert abs(float(q['Fluoride_minus_HAP_pp'])-n)<.005
   col=['deep','navy','teal','ice','pale','high'][j-i+3]
   x=116.55+12*i;y=36-12*j
   box(x-5.89,y-5.89,11.78,11.78,col)
   txt(x,y,('%+.2f'%n).replace('-','−') if n else '0.00','center',7.3,'white'if col in ['deep','navy','high']else 'ink',True)
   if j==0:txt(x,45.5,i,'center',7.1)
 txt(134.5,50.15,'Additional HAP successes','center',7)
 txt(102.8,24,'Additional F successes','center',7,'ink',False,90)
 txt(134.5,2.6,'Fluoride − HAP (pp)','center',7)
 for x,t,c in [(36,'NSF',te),(57,'SDF',ma)]:
  box(x-2.4,56.95,4.8,2.1,c);txt(x+3.8,58,t,'west',7)
 X,Y=axis(24,63,54,47,(0,100),(-.5,3.5),[0,20,40,60,80,100],[],'Arrest (%)')
 U,V=axis(94,63,43,47,(-.2,3),(-.5,3.5),[(i,str(2**i)) for i in range(4)],[],'Adjusted OR (NSF vs SDF)')
 ln(U(0),63,U(0),110,sl,.68,dash)
 txt(152.5,58,'OR (95% CI)','center',7)
 ln(2,Y(1.5),168,Y(1.5),ic,.43)
 for j,ref in enumerate([9,10,89,90]):
  i=1+2*j;y=Y(3-j)
  txt(21.75,y,['Surface, 6 mo','Surface, 12 mo','Child, 6 mo','Child, 12 mo'][j],'east',6.95)
  for k,c in enumerate([te,ma]):
   yy=y+(k-.5)*4.15;z=pc(i+k)
   box(X(0)+.1,yy-1.86,53.9,3.72,'pale')
   box(X(0)+.1,yy-1.86,X(z)-X(0)-.1,3.72,c)
   txt(X(z)-1.2,yy,pair(i+k),'east',6.8,'white',True)
  l,u=float(d[ref]['lower']),float(d[ref]['upper'])
  A,B=U(math.log2(l)),U(math.log2(u));c=nv if j<2 else 'indigo'
  ln(A,y,B,y,c+'!24!white',4.1);ln(A,y,B,y,c,.84)
  for x in [A,B]:ln(x,y-1.27,x,y+1.27,c,.75)
  mark(U(math.log2(v(ref))),y,c,0 if j<2 else 2,1.32)
  txt(152.5,y,'%.2f (%.2f–%.2f)'%(v(ref),l,u),'center',7.05)
 end(7)




def fig1():
 start()
 rows=table('S6_Maps/Chords')
 family=['Model particles','Restorative resins','Apatite formulations','Silver formulations','Local delivery','Implant surfaces']
 target=['Environment','Structure','Exposure control','Product','Regimen','Adjunct']
 colors=[nv,'teal','gold',ma,'violet','indigo']
 assert len(rows)==16 and len(set(t['Journal'] for t in rows))==16
 def polar(t,r):return r*math.cos(math.radians(t)),r*math.sin(math.radians(t))
 def pp(t,r):return '(%.5f,%.5f)'%polar(t,r)
 def arc(t,u,r):
  return ' -- '.join(pp(t+(u-t)*k/24,r)for k in range(25))
 def ring(t,u,r1,r2,c):
  add(r'\path[fill=%s,draw=none] '%c+arc(t,u,r1)+' -- '+arc(u,t,r2)+' -- cycle;')
 source={};dest={}
 for side,items,sgn in [('Family',family,-1),('Contrast',target,1)]:
  theta=-78.8
  for i,lab in enumerate(items):
   group=[q for q in rows if q[side]==lab]
   group.sort(key=lambda q: (target.index(q['Contrast']),rows.index(q)) if sgn<0 else -source[q['Journal']][0])
   col=colors[i] if sgn<0 else 'ink'
   beg=theta
   for q in group:
    t=theta+4.4 if sgn>0 else 180-theta-4.4
    if sgn<0:
     source[q['Journal']]=(t,col)
     txt(*polar(t,56.25),q['Journal'],'center',6.85,'ink',True)
    else:dest[q['Journal']]=t
    ring(t-4.13,t+4.13,48.8,52.1,colors[family.index(q['Family'])])
    theta+=8.8
   a,b=(beg,theta)if sgn>0 else(180-theta,180-beg)
   ring(a+.16,b-.16,52.58,53.47,col)
   mid=(a+b)/2
   p=polar(mid,58.8 if sgn<0 else 54.2)
   y=[-57.3,-45,-18.4,1.8,33,54][i] if sgn<0 else [-54,-40,-28,-6,21,49][i]
   e=(64 if sgn<0 else 60)*sgn
   linepath([p,(e-2.3*sgn,y),(e,y)],col,.65);dot(*p,.53,col)
   label=lab if sgn<0 else lab+' ('+str(len(group))+')'
   txt(e+1.4*sgn,y,label,'east' if sgn<0 else 'west',7.15)
   theta+=3.36
 for ref,(t,c) in source.items():
  u=dest[ref];w=3.96
  depth=17 if abs(t-u)<180 else 20
  def filament(k):
   return pt2(t+k,48.8)+' .. controls '+pt2(t+k,depth)+' and '+pt2(u-k,depth)+' .. '+pt2(u-k,48.8)
  pt2=pp
  path=filament(-w)+' -- '+arc(u+w,u-w,48.8)+' .. controls '+pp(u-w,depth)+' and '+pp(t+w,depth)+' .. '+arc(t+w,t-w,48.8)
  add(r'\path[fill=%s,fill opacity=.27,draw=%s,draw opacity=.9,line width=.24pt] '%(c,c)+path+' -- cycle;')
  for h in range(23):
   add(r'\draw[%s,opacity=.68,line width=.21pt] '%c+filament(w*(-1+2*(h+.5)/23))+';')
 end(1)


def fig8():
 start()
 for x,y,t in [(0,2,'a'),(87,2,'b'),(0,57,'c'),(87,57,'d')]:let(x,y,t)
 for j in range(2):
  x=16+j*88
  key(x+14,2,te,0,'Baseline');key(x+39,2,ma,1,'Month 12')
  lo,hi,yt=(2.05,3.52,[2.2,2.5,2.8,3.1,3.4])if not j else(2,5.6,[2,3,4,5])
  X,Y=axis(x,6.2,65,37,(-.5,2.5),(lo,hi),[],yt,'',['Probing depth (mm)','Clinical attachment level (mm)'][j],True)
  for i,lab in enumerate(['SI + saline','SI + DOX','SI + PDT']):
   a=77+j*6+2*i
   txt(X(i),46.7,lab,'center',7.05)
   txt(X(i),50.3,d[a]['total']+' / '+d[a+1]['total'],'center',6.7,sl)
   if i:ln(X(i-.5),6.4,X(i-.5),43,ic,.43,dotted)
   ln(X(i-.18),Y(v(a)),X(i+.18),Y(v(a+1)),sl,.65)
   for k,c in enumerate([te,ma]):
    px=X(i+(k-.5)*.36);py=Y(v(a+k));err=Y(0)-Y(sd(a+k))
    box(px-2.19,py-err,4.38,2*err,c+'!19!white')
    whisk(px,py,err,c,k,True,1.16)
    txt(px,py-err-2.1,'%.2f'%v(a+k),'center',6.25,'ink')
 txt(25,57,'Uncoated','center',6.8);txt(64,57,'HAP-coated','center',6.8)
 field('12_3',5.5,60,78.8)
 for j,n in enumerate([10,8,6]):
  x=92+26.5*j
  field('195_'+str(n),x,60,26)
  txt(x+13,57,['Calcium','SLA','Machined'][j],'center',6.7)
 key(27,104,te,0,'HAP-coated');key(53,104,ma,1,'Uncoated')
 X,Y=axis(14,109,67,38,(1.65,4.35),(65,85),[2,3,4],[65,70,75,80,85],'Month','Implant stability quotient',True)
 for k,c in enumerate([te,ma]):
  pts=[(X(j+2+.1*(k-.5)),Y(v(22+j*2+k)))for j in range(3)]
  linepath(pts,c,1.15,dash if k else '')
  for j,(x,y) in enumerate(pts):
   e=Y(0)-Y(sd(22+2*j+k))
   box(x-1.2,y-e,2.4,e*2,c+'!21!white')
   whisk(x,y,e,c,k,True,1.13)
 for x,c,label in [(114,te,'Week 4'),(142,ma,'Week 6')]:
  box(x-2,102.87,4,2.26,c);txt(x+3.55,104,label,'west',6.9)
 X,Y=axis(104,109,65,38,(-.5,2.5),(0,46),[(0,'Calcium'),(1,'SLA'),(2,'Machined')],[0,10,20,30,40],'','Bone contact (%)',True)
 for j in range(3):
  for k,c in enumerate([te,ma]):
   x=X(j+(k-.5)*.315);n=v(56+3*k+j);y=Y(n)
   box(x-3.06,y,6.12,Y(0)-y-.14,c)
   txt(x,y-2.1,'%.1f'%n,'center',6.8,'ink',True)
 end(8)


def fig6():
 start()
 for x,y,t in [(0,1,'a'),(87,1,'b'),(0,74,'c'),(98,74,'d')]:let(x,y,t)
 X,Y=axis(16,3.5,58,58,(0,36),(0,103),[0,6,12,18,24,30,36],range(0,101,20),'Time (h)','Released (%)',True)
 rates={r['Condition']:float(r['Reported_fitted_rate_per_hour']) for r in table('S4_Reconstruction/Rate_check')}
 ln(X(0),Y(50),X(14.75),Y(50),sl,.5,dotted)
 def trace(k):
  rate=rates[d[32+k]['arm']]
  return [(X(i/5),Y(100*(1-math.exp(-i/5*rate))))for i in range(181)]
 add(r'\fill[ice] '+' -- '.join('(%.4f,%.4f)'%q for q in trace(0)+trace(1)[::-1])+' -- cycle;')
 for k,c in enumerate([te,ma]):
  lab=d[32+k]['arm'];rate=rates[lab];half=math.log(2)/rate
  samples=[a/5 for a in range(181)]
  curve=lambda h:100*(1-math.exp(-h*rate))
  assert abs(curve(half)-50)<1e-7 and abs(curve(36)-[96.61,81.59][k])<.03
  linepath([(X(h),Y(curve(h))) for h in samples],c,1.25,dash if k else '')
  ln(X(half),Y(50),X(half),Y(0),c,.55,dotted)
  mark(X(half),Y(50),c,k,1.32)
  txt(X(half)+1,Y(5),('%.1f h'%half),'west',6.35,c)
  txt(X(25+k*5),Y(100*(1-math.exp(-rate*(25+k*5))))+[-3.3,4.1][k],lab,'center',7.15,c,True)
 field('292_6',93,3.5,84.5,(0,770,2050,2174))
 for k in [0,1]:txt(90.8,17.8+29.1*k,['pH 4.5','pH 7'][k],'center',6.85,'ink',False,90)
 dust=sorted(table('S5_Panels/Airborne_particles'),key=lambda r:-float(r['Percent_lower']))
 key(45,74,te,0,'Dry');key(65,74,ma,1,'Water spray')
 X,Y=axis(30,78,62,51,(0,4),(-.5,6.5),range(5),[],'Concentration (10⁶ particles/cm³)')
 U,V=axis(104,78,68,51,(0,100),(-.5,6.5),[0,25,50,75,100],[],'Reduction with water spray (%)')
 
 for j,r in enumerate(dust):
  a,b=[float(r[k+'_mean'])/1e6 for k in ['Dry','Spray']]
  reduction=100*(1-b/a);assert abs(reduction-float(r['Percent_lower']))<.00051
  y=Y(6-j);txt(27.5,y,r['Material'],'east',6.45)
  ln(X(a),y,X(b),y,'navy!21!white',3.8);ln(X(a),y,X(b),y,sl,.54)
  for k,arm in enumerate(['Dry','Spray']):whisk(X([a,b][k]),y,15.5*float(r[arm+'_SD'])/1e6,[te,ma][k],k,r=1.08)
  c=['deep','navy','navy!82!sea','navy!76!sea','navy!56!sea','navy!30!sea','sea'][j]
  box(U(0),y-2.22,U(100)-U(0),4.44,'pale')
  box(U(0),y-2.22,U(reduction)-U(0),4.44,c)
  txt(U(reduction)-1.3,y,'%.1f'%reduction,'east',7,'white',True)
 end(6)



def fig4():
 start()
 def sub(n,ep):return [r for r in data if r['Journal']==str(n) and r['Endpoint'].startswith(ep)]
 g=[sub(34,'Flexural')[:2]+sub(34,'Diametral')[:2],sub(35,'Shear'),sub(28,'Flexural')+sub(38,'Flexural'),sub(39,'Compressive')[:2]+sub(39,'Diametral')[:2]]
 assert [len(q) for q in g]==[4]*4
 names=['HA composite [34]','Denture liner [35]','Printed resin','Glass ionomer [39]']
 cond=['2.5%, 5%','24 h, 10,000 cycles','1%, 2%','6% HMP, days 1 and 7']
 tests=[['Flexural','Diametral tensile'],['5% powder','10% powder'],['Mesoporous [28]','Nonporous [38]'],['Compressive','Diametral tensile']]
 # Each row combines two pairs of contrasts with four points in the common scatter plot.
 u=15.85;x0=34;y0=9;W=4*u
 def bubble(x,y,n):
  r=3.94*math.sqrt(abs(n)/30)
  dot(x,y,r,te if n>0 else ma,'none',.0)
 for x,c,t in [(36,1,'Nano > micro'),(73,-1,'Nano < micro')]:
  bubble(x,3,c*4);txt(x+2.5,3,t,'west',6.95)


 for i,row in enumerate(g):
  for j,q in enumerate(row):
   z=q['diff']
   c=('teal' if z>0 else 'plum')+'!'+str(round(9+abs(z)*.94))+'!white'
   box(x0+j*u+.08,y0+i*u+.08,u-.16,u-.16,c)
 box(x0,y0,W,W,'none','ink',.45)
 ln(x0+u*2,y0,x0+u*2,y0+W,'slate',.48)
 for i,row in enumerate(g):
  y=y0+(i+.5)*u
  let(0,y-2,'abcd'[i]);txt(3.7,y-2,names[i],'west',6.7,'ink',True)
  txt(3.7,y+2.2,cond[i],'west',6.8,sl)
  if i:ln(x0,y-u/2,x0+W,y-u/2,ic,.4)
  for j,t in enumerate(tests[i]):txt(x0+u*(1+2*j),y-5.55,t,'center',6.6)
  for j,q in enumerate(row):
   x=x0+(j+.5)*u;val=q['diff']
   bubble(x,y-.1,val)
   txt(x,y+5.46,(('%+.2f' if i==2 else '%+.1f')%val).replace('-','−'),'center',6.65,'ink',True)
 ticks=[(math.log10(z),str(z)) for z in [10,15,20,30,50,80,120,160]]
 X,Y=axis(113,y0,W,W,(1,math.log10(160)),(1,math.log10(160)),ticks,ticks,'Micro (MPa)','Nano (MPa)',True)
 # Both measured means share a common logarithmic scale.
 top=math.log10(160)
 for c,vertex in [('ice',(X(1),Y(top))),('shell',(X(top),Y(1)))]:
  add(r'\path[fill=%s,fill opacity=.58] '%c+' -- '.join('(%.5f,%.5f)'%q for q in [(X(1),Y(1)),vertex,(X(top),Y(top))])+' -- cycle;')
 box(113,y0,W,W,'none','ink',.47)
 for row in g:
  for q in row:
   x=math.log10(float(q['Micro']));y=math.log10(float(q['Nano']))
   ln(X(x),Y(x),X(x),Y(y),te if y>x else ma,.58)
 
 ln(X(1),Y(1),X(math.log10(160)),Y(math.log10(160)),sl,.58,dash)
 
 diamond(154,43,1.05,ma);txt(156.4,43,'Resin (c)','west',6.7)
 box(148.7,46.5,23,18.7,'white')
 U,V=axis(148.7,46.5,23,18.7,(110,140),(95,140),[110,125,140],[100,120,140],frame=True)
 ln(U(110),V(110),U(140),V(140),sl,.44,dash)
 for i,row in enumerate(g):
  for j,q in enumerate(row):
   x=X(math.log10(float(q['Micro'])));y=Y(math.log10(float(q['Nano'])))
   c=te if q['diff']>0 else ma
   if i==0:dot(x,y,1.28,c,'white',.36)
   if i==1:box(x-1.12,y-1.12,2.24,2.24,c,'white',.32)
   if i==2:
    diamond(x,y,.85,c)
    diamond(U(float(q['Micro'])),V(float(q['Nano'])),1.23,c)
   if i==3:add(r'\path[draw=%s,line width=1pt] (%.4f,%.4f) -- ++(2.1,2.1) (%.4f,%.4f) -- ++(2.1,-2.1);'%(c,x-1.05,y-1.05,x-1.05,y+1.05))
 for i,x in enumerate([111,128,145,162]):
  if i==0:dot(x,3,.98,'ink')
  if i==1:box(x-.82,2.18,1.64,1.64,'ink')
  if i==2:diamond(x,3,1.05,'ink')
  if i==3:
   ln(x-.8,2.2,x+.8,3.8,'ink',.72);ln(x-.8,3.8,x+.8,2.2,'ink',.72)
  txt(x+1.9,3,'abcd'[i],'west',6.9)
 txt(23,78,'|Δ| (MPa)','west',6.7)
 for x,n in [(40,1),(50,5),(62,15),(79,30)]:
  r=3.94*math.sqrt(n/30);dot(x,78,r,'white',sl,.46);txt(x+r+1.2,78,n,'west',6.3)
 end(4)





def fig5():
 start()
 refs=sorted({int(q['Journal']) for q in data})
 s=[('All reports',0,data),('Initial series',17,[r for r in data if int(r['Journal'])<33]),('Additional series',18,[r for r in data if int(r['Journal'])>=34]),('Omit printed silica',14,[r for r in data if int(r['Journal']) not in [28,38]]),('Omit [32, 39]',15,[r for r in data if int(r['Journal']) not in [32,39]]),('Omit S-PRG liner',21,[r for r in data if r['Journal']!='35']),('Equal additive fraction',22,[r for r in data if r['Equal_achieved']=='Equal']),('All fractions matched',23,[r for r in data if r['Equal_achieved']=='Equal' and r['Whole_formula_match']=='Yes'])]
 nm=['Printed resin','Glass ionomer','Varnish','Pulp cement','Resin','Composite','Liner','Etchant','Bonding systems','Printed resin','Glass ionomer','Zirconia','Denture base']
 X=lambda j:100+8*j
 Y=lambda i:39+5.6*i+(.95 if i>=5 else 0)
 x0=65.9
 for j,(title,idx,sub) in enumerate(s):
  qr=checks[idx];mixed=[];kept=[]
  for i,n in enumerate(refs):
   group=[q for q in sub if int(q['Journal'])==n]
   val=[q['diff'] for q in group if q['Unit']=='MPa']
   if group:kept.append(n)
   if val and min(val)<0<max(val):mixed.append(n)
  assert len(kept)==int(qr['Reports']) and len(sub)==int(qr['Contrasts']) and (', '.join(map(str,mixed)) or 'None observed')==qr['Opposite_strength_signs']
  x=X(j);h=len(sub)*.59
  if h:
   box(x-2.95,30-h,5.9,h,'deep')
   for cut in range(10,len(sub),10):ln(x-2.95,30-cut*.59,x+2.95,30-cut*.59,'white',.33)
  txt(x,27.7-h,len(sub),'center',7.05,'deep',True)
  for i,n in enumerate(refs):
   c='indigo' if n in mixed else 'teal!34!white' if n in kept else 'pale'
   box(x-3.91,Y(i)-2.69,7.82,5.38,c)
   if n in mixed:diamond(x,Y(i),1.43,'white')
   elif n in kept:dot(x,Y(i),.94,'white','deep',.6)
   else:dot(x,Y(i),.44,'graydot')
  txt(x,113.2,title,'east',6.9,'ink',False,51)
  txt(x,34,'%d/%d'%(len(mixed),len(kept)) if kept else '–','center',6.75,'ink',True)
 ln(96,30,160,30)
 ln(96,30,96,6.4)
 for n in [0,10,20,30,40]:
  y=30-n*.59;ln(95,y,96,y);txt(94,y,n,'east',6.25)
 txt(87,17.5,'Comparisons','center',6.7,'ink',False,90)
 txt(94.3,34,'Mixed / total','east',6.55,sl)
 for j in [0,3,6,8]:ln(96+j*8,36.1,96+j*8,110,'light',.42)
 for y in [36.1,64.68,110]:ln(2,y,160,y,sl if y!=64.68 else ic,.43)
 for i,ref in enumerate(refs):
  y=Y(i);txt(30.6,y,nm[i],'east',7.15);txt(38.4,y,'['+str(ref)+']','east',6.7,sl)
  row=[r for r in data if int(r['Journal'])==ref]
  for sign in [-1,1]:
   n=sum(q['diff']*sign>0 for q in row)
   for j in range(n):
    x=x0+sign*(j+.52)*3.6
    c='gold' if ref==30 else te if sign>0 else ma
    box(x-1.65,y-1.65,3.3,3.3,c)
    if sign<0:
     if ref==30:dot(x,y,.77,'ink')
     else:ln(x-1.55,y+1.55,x+1.55,y-1.55,'white',.43)
 ln(x0,36.1,x0,110,sl,.44)
 for n in [-6,-4,-2,0,2,4,6]:
  x=x0+3.6*n;ln(x,110,x,111.2);txt(x,113.65,abs(n),'center',6.35)
 txt(x0,118.8,'Comparisons','center',6.85)
 for x,c,lab in [(7,ma,'Nano < micro'),(33,te,'Nano > micro'),(59,'gold','Less wear [30]')]:
  box(x-1.65,11.7,3.3,3.3,c);txt(x+3.25,13.35,lab,'west',6.8)
  if x==7:ln(x-1.55,14.9,x+1.55,11.8,'white',.43)
  if x==59:dot(x,13.35,.77,'ink')
 for x,c,lab in [(7,'indigo','Opposite signs'),(33,'teal!34!white','Other retained'),(59,'pale','Not retained')]:
  box(x-2.42,20.2,4.84,3.9,c);txt(x+3.25,22.15,lab,'west',6.8)
  if x==7:diamond(x,22.15,1.43,'white')
  elif x==33:dot(x,22.15,.94,'white','deep',.6)
  else:dot(x,22.15,.44,'graydot')
 for i,j,c,l in [(0,4,'navy','Initial'),(5,12,'teal','Additional')]:
  box(6,Y(i)-2.66,1.08,Y(j)-Y(i)+5.32,c)
  txt(3.4,(Y(i)+Y(j))/2,l,'center',6.95,'ink',False,90)
 end(5)




for num in (sys.argv[1:] or list('12345678')):globals()['fig'+num]()
