"""Render the submission map and two analytical figures as editable vector LaTeX.
Input files: five_tsa_map_archived.pdf (fresh-yan archived five_tsa_map.pdf),
bc_albers.json (Natural Earth 1:50m Admin-1 BC geometry reprojected to EPSG:3005),
thresholds.csv (cross_tsa_thresholds.csv), near.csv (near_optimal_summary.csv).
Run from the directory containing these inputs. Requires PyMuPDF and pandas.
Map coordinates are recovered from the archived PDF's vector paths and tick locations.
"""
import json, math
import fitz
import pandas as pd

COLORS=['#0072B2','#D55E00','#009E73','#8B4E9F','#555555']
def rgb(hex):
    return ' '.join(f'{int(hex[i:i+2],16)/255:.4f}' for i in (1,3,5))
def num(x): return f'{x:.3f}'
class Fig:
    def __init__(self,w,h): self.w=w;self.h=h;self.p=[];self.t=[]
    def path(self,pts,stroke='#333333',fill=None,width=.6,dash=None,close=False):
        self.compound([pts],stroke,fill,width,dash,close)
    def compound(self,rings,stroke='#333333',fill=None,width=.6,dash=None,close=True):
        s=['q',num(width)+' w','1 J 1 j']
        if stroke:s.append(rgb(stroke)+' RG')
        if fill:s.append(rgb(fill)+' rg')
        if dash:s.append('['+' '.join(map(str,dash))+'] 0 d')
        for pts in rings:
            if not pts:continue
            s.append(' '.join(map(num,pts[0]))+' m')
            s.extend(' '.join(map(num,p))+' l' for p in pts[1:])
            if close:s.append('h')
        s.append('B*' if stroke and fill else 'f*' if fill else 'S')
        self.p.extend(s+['Q'])
    def line(self,x,y,X,Y,color='#333333',width=.6,dash=None): self.path([(x,y),(X,Y)],color,width=width,dash=dash)
    def rect(self,x,y,w,h,stroke='#333333',fill=None,width=.5):self.path([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],stroke,fill,width,close=True)
    def dot(self,x,y,r,stroke='#333333',fill=None,width=.7):
        self.path([(x+r*math.cos(i*math.pi/16),y+r*math.sin(i*math.pi/16)) for i in range(32)],stroke,fill,width,close=True)
    def label(self,x,y,s,align='c',size=9,bold=False,rotate=False):
        t=r'\fontsize{'+str(size)+'}{'+str(size+1)+r'}\selectfont '+(r'\bfseries ' if bold else '')+s
        if rotate:t=r'\rotatebox{90}{'+t+'}'
        self.t.append(r'\put('+num(x)+','+num(y)+r'){\makebox(0,0)['+align+']{'+t+'}}%')
    def write(self,name):
        # Standard pdfTeX literal uses current TeX position as origin, not page origin.
        with open(name,'w') as f:
            f.write('% Generated from archived numeric records; see build_submission_figures.py.\n')
            f.write(r'\begingroup\setlength{\unitlength}{1bp}%'+'\n'+r'\resizebox{\linewidth}{!}{%'+'\n'+r'\begin{picture}('+str(self.w)+','+str(self.h)+')%\n')
            # Keep pdf literal on single logical line; newline spaces are PDF token delimiters.
            f.write(r'\put(0,0){\pdfliteral{'+ ' '.join(self.p)+'}}%\n')
            f.write('\n'.join(self.t)+'\n'+r'\end{picture}}\endgroup%'+'\n')
# Map; retain actual outlines of five archived polygons, including disjoint rings.
p=fitz.open('five_tsa_map_archived.pdf')[0]
sc=100000/(116.8523636-79.2422867)
def albers(pt): return (900000+(pt[0]-79.2422867)*sc,1700000+(30.9588013-pt[1])*sc)
polys=[]
for d in p.get_drawings():
    if d['type']!='fs' or len(d['items'])<=40:continue
    rings=[]; ring=[]; prev=None
    for cmd,a,b in d['items']:
        assert cmd=='l'
        if prev is None or abs(a-prev)>0.02:
            if ring:rings.append(ring)
            ring=[albers(a)]
        ring.append(albers(b));prev=b
    if ring:rings.append(ring)
    polys.append(rings)
assert len(polys)==5
bc=json.load(open('bc_albers.json'))['features'][0]['geometry']['coordinates']
assert len(bc)>1
def transform(rings, fn):return [[fn(pt) for pt in ring] for ring in rings]
f=Fig(390,354)
s=.000357
def main(pt):return (12+(pt[0]-815000)*s,15+(pt[1]-850000)*s)
fill=['#D9E9ED','#C8E0E6','#D9E9ED','#C8E0E6','#D9E9ED']
for rings,c in zip(polys,fill):f.compound(transform(rings,main),'#2B505E',c,.65)
for b in p.get_text('dict')['blocks']:
 for l in b.get('lines',[]):
  for a in l['spans']:
   if a['text'].startswith('TSA '):
    x,y,X,Y=a['bbox'];xx,yy=main(albers(((x+X)/2,(y+Y)/2)))
    if a['text']=='TSA 24': xx+=27; yy-=21
    f.label(xx,yy,a['text'],bold=True,size=10)
# North arrow oriented toward true north at representative map point (EPSG:3005).
x,y=227,313; dx,dy=-.0700,.9975
X,Y=x+dx*23,y+dy*23
f.line(x,y,X,Y,width=1.1)
f.path([(X,Y),(X-4,Y-10),(X+4,Y-10)],'#333333','#333333',.6,close=True)
f.label(X,Y+7,'N',size=10,bold=True)
# Scale in projected metres.
x,y=14,12; seg=100000*s
f.rect(x,y,seg,3,'#333333','#333333');f.rect(x+seg,y,seg,3,'#333333','#FFFFFF')
for n,t in enumerate(['0','100','200 km']):f.label(x+seg*n,y+9,t,size=8)
# Provincial context inset; same projection, separate scale.
f.rect(246,88,139,236,'#A5A5A5','#FAFAF8',.5)
s2=.000078
def inset(pt):return (253+(pt[0]-260000)*s2,130+(pt[1]-350000)*s2)
for poly in bc:f.compound(transform(poly,inset),'#777777','#E4E6E3',.24)
for rings in polys:f.compound(transform(rings,inset),'#305665','#719BA9',.35)
f.label(315,306,'British Columbia',bold=True,size=10)
f.label(315,101,'Study areas',size=9)
f.rect(269,99,8,5,'#305665','#719BA9',.5)
# Move label from centre to right of symbol
f.t[-1]=f.t[-1].replace('315.000,101.000','316.000,101.000')
f.label(315,117,'Canada',size=9)
f.write('study_area_map.tex')
# Response midpoints plus literature comparison in a separate aligned panel.
d=pd.read_csv('thresholds.csv')
assert len(d)==1000
f=Fig(390,265);x0,y0,w,h=44,54,234,175
def xx(x):return x0+(x-1)/199*w
def yy(y):return y0+y/2.4*h
for v in [0,.4,.8,1.2,1.6,2,2.4]:
 y=yy(v);f.line(x0,y,x0+w,y,'#D8D8D8',.42);f.label(x0-7,y,f'{v:.1f}',align='r')
for v in [1,50,100,150,200]:
 x=xx(v);f.line(x,y0,x,y0-3);f.label(x,y0-11,str(v))
for v in [2,25,35]:f.line(xx(v),y0,xx(v),y0+h,'#777777',.65,[1,2])
dash=[None,[5,2],[2,2],[6,2,1,2],[1,2]]
for j,(label,g) in enumerate(d.groupby('label')):
 g=g.sort_values('half_life'); f.path([(xx(x),yy(y)) for x,y in zip(g.half_life,g.df50)],COLORS[j],width=1.6,dash=dash[j])
f.rect(x0,y0,w,h,width=.6)
f.label(13,y0+h/2,r'Displacement factor (tC/tC)',rotate=True)
f.label(x0+w/2,y0-26,'Solid-wood half-life (years)',size=9)
f.label(x0+w/2,242,'Harvest-response midpoint',size=10,bold=True)
f.label(332,242,'Published estimates',size=10,bold=True)
# Reference endpoints clipped to range. Thin full-height bars, arrows for truncation.
for idx,(x,lo,hi,lab) in enumerate([(295,-.7,5.1,'L'),(315,.4,6.,'S'),(335,.45,.54,'G'),(355,2.1,2.2,'B')]):
    Y1=yy(max(lo,0));Y2=yy(min(hi,2.4))
    f.line(x,Y1,x,Y2,'#626262',2.2)
    if lo>=0:f.line(x-3,Y1,x+3,Y1,'#626262',.9)
    else:f.path([(x,Y1),(x-3,Y1+5),(x+3,Y1+5)],'#626262','#626262',.5,close=True)
    if hi<=2.4:f.line(x-3,Y2,x+3,Y2,'#626262',.9)
    else:f.path([(x,Y2),(x-3,Y2-5),(x+3,Y2-5)],'#626262','#626262',.5,close=True)
    f.label(x,y0-11,lab,bold=True)
for j,k in enumerate(['08','16','24','40','41']):
 x=45+j*67;f.line(x,10,x+17,10,COLORS[j],1.5,dash[j]);f.label(x+21,10,'TSA '+k,align='l',size=9)
f.write('literature_overlay.tex')
# near-optimal plot: 5 rows x 2 columns; exact optimum and baseline coincide to plotting accuracy.
d=pd.read_csv('near.csv');assert len(d)==120
f=Fig(390,402)
xstart=[74,235]; pw=140; ph=48
tol=['rel_0.1pct','rel_1pct','rel_5pct']; cs=['#0072B2','#D55E00','#555555']
for j,lab in enumerate(['30-year half-life','100-year half-life']):f.label(xstart[j]+pw/2,385,lab,bold=True,size=10)
for i,tsa in enumerate(['tsa08','tsa16','tsa24','tsa40','tsa41']):
 y=316-i*66
 f.label(34,y+ph/2,'TSA '+tsa[-2:],bold=True,size=9)
 for j,hl in enumerate([30,100]):
  x=xstart[j]
  for v in [0,.5,1]:
   Y=y+v*ph;f.line(x,Y,x+pw,Y,'#D4D4D4',.45);f.label(x-5,Y,f'{v:g}',align='r',size=8)
  f.rect(x,y,pw,ph,width=.6)
  g=d[(d.tsa==tsa)&(d.half_life==hl)]
  for k,role in enumerate(['low','intermediate','high']):
   gr=g[g.displacement_role==role].set_index('tolerance_label'); b=gr.loc['exact'];mid=x+pw*(k+.5)/3
   f.label(mid,y-8,f'{b.displacement_factor:.1f}',size=8)
   f.dot(mid-13,y+ph*b.baseline_harvest_frac_base,2.15,'#222222','#FFFFFF')
   for m,t in enumerate(tol):
    a=gr.loc[t]; X=mid-4+8*m;Y=y+ph*a.min_harvest_frac_base;Z=y+ph*a.max_harvest_frac_base
    f.line(X,Y,X,Z,cs[m],1.15);f.line(X-2.5,Y,X+2.5,Y,cs[m],.85);f.line(X-2.5,Z,X+2.5,Z,cs[m],.85)
f.label(8,211,'Harvest fraction of maximum feasible volume',rotate=True,size=9)
f.label(213,34,'Displacement factor (tC/tC)',size=9)
f.dot(48,14,2,'#222222','#FFFFFF');f.label(55,14,'Exact / baseline',align='l',size=9)
for x,c,l in zip([151,224,293],cs,['0.1\\%','1\\%','5\\%']):
 f.line(x,10,x,18,c,1.15);f.line(x-2.5,10,x+2.5,10,c,.85);f.line(x-2.5,18,x+2.5,18,c,.85);f.label(x+7,14,l,align='l',size=9)
f.write('near_optimal_intervals.tex')
