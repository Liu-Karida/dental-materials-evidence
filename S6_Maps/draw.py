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
if __name__=='__main__':
 for n in ([int(t)for t in sys.argv[1:]if t!='--tiff']or range(1,9)):export(n)
