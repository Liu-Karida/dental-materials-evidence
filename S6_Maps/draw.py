"""Export the compiled TeX figures. Run python S6_Maps/draw.py --tiff from the data archive."""
from pathlib import Path
from pypdf import PdfReader,PdfWriter
import csv,sys
import pypdfium2 as fd
home=Path(__file__).resolve().parent
out=home/'plates'
out.mkdir(exist_ok=True)
def read(n):
 with (home/(n+'.tsv')).open(encoding='utf-8-sig') as h:return list(csv.DictReader(h,delimiter='\t'))
def image_credit(j):
 # Keep source information with an individual plate if it is downloaded separately.
 assets=[r for r in read('Credits') if r['Panel'].startswith(str(j))]
 if not assets:return ''
 lines=['Published material under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Grayscale conversion applies only to print.']
 for r in assets:
  creator=r['Authors'].split(',')[0]+' et al.'
  where=r['Panel']+' from Fig. '+r['Figure']+' ('+r['Source_panels']+')'
  change=r['Changes'].replace(' Grayscale in print.','')
  lines.append(where+'. '+creator+', '+r['Copyright_notice']+'. '+r['DOI']+'. '+change)
 return ' '.join(lines)

def export(j):
 stem=f'Fig_{j:02d}'
 p=home/'Typeset'/(stem+'.pdf')
 c=image_credit(j)
 reader=PdfReader(p);assert len(reader.pages)==1
 w=PdfWriter();w.add_page(reader.pages[0])
 w.add_metadata({'/Title':f'Figure {j}','/Subject':c,'/Creator':'XeLaTeX and TikZ','/Author':''})
 w.write(out/p.name)
 pdf=fd.PdfDocument(out/p.name)
 page=pdf[0]
 page.render(scale=185/72).to_pil().convert('RGB').save(out/f'preview{j}.png')
 if '--tiff' in sys.argv:
  dpi=600 if c else 1000
  im=page.render(scale=dpi/72).to_pil().convert('RGB')
  for mode,name in [('RGB','Colour'),('L','Grayscale')]:
   kwargs={}
   if c:kwargs['tiffinfo']={270:c.replace('©','(c)').replace('–','-').replace('μ','um').encode('ascii','replace').decode()}
   im.convert(mode).save(out/(stem+'_'+name+'.tif'),compression='tiff_lzw',dpi=(dpi,dpi),**kwargs)
 pdf.close()

def print_plates():
    """Export an additional print set from the original TikZ coordinates and source panels."""
    import subprocess
    import tempfile
    root = home / 'Typeset'
    # Adjacent classes use different gray levels. The risk letters, plot symbols,
    # line styles and numerical labels remain available without color.
    base = dict(ink=16, slate=53, light=202, pale=237, sea=32, plum=123,
                navy=73, violet=97, indigo=49, gold=185, deep=49,
                high=17, lagoon=107, yellow=219, ice=239, shell=222,
                graydot=180, teal=131, berry=44, aqua=179)
    adjust = {
        1: dict(navy=88, teal=21, gold=172, plum=55, violet=136, indigo=98),
        2: dict(navy=16, sea=126, violet=56, plum=165, gold=206, indigo=91),
        3: dict(sea=27, plum=108, navy=59),
        4: dict(sea=26, plum=137, ice=242, shell=226),
        5: dict(sea=43, plum=117, gold=191, violet=70),
        6: dict(sea=21, plum=103),
        7: dict(sea=19, plum=107, navy=50, violet=100),
        8: dict(sea=24, plum=127)
    }
    for j in range(1,9):
        name = f'Fig_{j:02d}'
        codes = {**base, **adjust.get(j, {})}
        src = (root/(name+'.tex')).read_text(encoding='utf8')
        palette = '\n'.join(r'\definecolor{%s}{gray}{%.6f}'%(key,value/255) for key,value in codes.items())
        marker = r'\begin{tikzpicture}'
        assert src.count(marker)==1
        start=src.index('\n',src.index(marker))
        # Apply definitions only after the last palette declaration.
        start=max(start,src.index('\n',src.rindex(r'\definecolor')))
        src=src[:start]+'\n'+palette+src[start:]
        with tempfile.TemporaryDirectory(dir=root) as td:
            tmp=Path(td)
            draft=tmp/(name+'.tex')
            draft.write_text(src.replace('{../','{../../'),encoding='utf8')
            subprocess.run(['tectonic','--untrusted','--outdir',str(tmp),str(draft)],cwd=tmp,check=True)
            dest=out/f'Figure_{j:02d}_BW'
            subprocess.run(['pdftoppm','-gray','-tiff','-tiffcompression','lzw','-singlefile',
                '-r','600' if j in (3,6,8) else '1000',str(tmp/(name+'.pdf')),str(dest)],check=True)
            print(dest.name,flush=True)

if __name__=='__main__':
 if sys.argv[1:]==['--print']:
  print_plates()
 else:
  for n in ([int(t)for t in sys.argv[1:]if t!='--tiff']or range(1,9)):export(n)
