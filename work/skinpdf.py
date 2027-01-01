from skinlayout import *
import sightlines
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor as hx
from fractions import Fraction
from math import ceil
for font,name in [('r','segoeui'),('b','segoeuib'),('m','consola')]:
 fm.registerFont(TTFont(font,'C:/Windows/Fonts/'+name+'.ttf'))
c=canvas.Canvas('skins.pdf',pagesize=(1224,792))
c.setTitle('Liars at a Funeral | 1/8 inch scenic skin study')
c.setAuthor('Scenic coordination, adapted from Hans Saefkow drawings')
ink='#172d41'; teal='#006d6a'; gold='#9d5413'; pale='#eef5f4'; mist='#f2f5f7'; steel='#466173';rule='#b5c7cf'; red='#903e23'; hot='#fff2dc'; white='#ffffff'; axis='#799396'
def lab(x,y,t,size=11,col=ink,font='r',al='l',angle=0,maxw=None):
 w=fm.stringWidth(t,font,size)
 if maxw and w>maxw:print("OVERFLOW",w,maxw,t)
 c.saveState(); c.translate(x,y); c.rotate(angle); c.setFont(font,size); c.setFillColor(hx(col)); c.drawString({'l':0,'c':-.5*w,'r':-w}[al],0,t);c.restoreState()
def ln(x,y,u,v,col=ink,wd=1,dash=None):
 c.saveState(); c.setStrokeColor(hx(col)); c.setLineWidth(wd)
 if dash:c.setDash(dash)
 c.line(x,y,u,v); c.restoreState()
def box(x,y,w,h,fill=None,stroke=None,wd=1):
 c.saveState()
 if stroke:c.setStrokeColor(hx(stroke));c.setLineWidth(wd)
 if fill:c.setFillColor(hx(fill))
 c.rect(x,y,w,h,stroke=bool(stroke),fill=bool(fill));c.restoreState()
def para(x,y,w,t,size=11.2,col=ink,lead=15.8,font='r'):
 buf=''
 for word in t.split(' '):
  if fm.stringWidth((buf+' '+word).strip(),font,size)>w:
   lab(x,y,buf,size,col,font); buf=''; y-=lead
  buf=(buf+' '+word).strip()
 if buf:lab(x,y,buf,size,col,font);y-=lead
 return y
def head(n,title,subtitle):
 lab(40,753,'LIARS AT A FUNERAL    /    THEATRE NORTHWEST',11,teal,'b')
 lab(1184,753,'SCENIC CARPENTRY     /     WALL SKINS     /     S0'+str(n),11,teal,'b','r')
 ln(40,742,1184,742,teal,1.6)
 lab(40,704,title,28,ink,'b')
 lab(40,679,subtitle,12.6,steel,maxw=1144)
 box(926,692,258,29,hot);lab(1055,701,'FOR REVIEW   /   HOLD CUTS',11,gold,'b','c')
 ln(40,49,1184,49,rule,.75)
 lab(40,27,'Design by Hans Saefkow   /   Theatre NorthWest   /   16 Dec 2026   /   Sheets 2, 5, 6, 7 and 8',10,steel,'r')
 lab(1184,27,'Scenic face blanks only   /   Dimensions in inches   /   Do not scale these diagrams',10,steel,'b','r')
def frac(x):
 f=Fraction(round(x*16),16); i=f.numerator//f.denominator
 return str(i) if f.denominator==1 else (str(i)+' ' if i else '')+str(f-i)
def dim(w,h):return frac(w)+' × '+frac(h)
def tint(w):
 if w in pillars:return '#e0d5f1'
 if w in ['W1','W15','W5','W11']:return '#c6dae9'
 if w in ['W3','W13','W7','W9']:return '#abddd6'
 if w=='W8':return '#ffe0a5'
 return '#d0e5ce'
def textblock(x,y,width,height,title,body,col=pale,accent=teal,size=10.6):
 box(x,y,width,height,col);box(x,y,3,height,accent)
 lab(x+12,y+height-17,title,size,accent,'b',maxw=width-24)
 end=para(x+12,y+height-34,width-24,body,size,ink,14)
 if end+8<y:print('low text',title,y,end)
def badge(x,y,w,h,a,b='',size=10):
 if w<fm.stringWidth(a,'b',size)+5 or w<20:
  t=a+('   /   '+b if b else '')
  fs=min(size,(h-4)/fm.stringWidth(t,'b',1),w*.80)
  lab(x+w*.5+fs*.33,y+h*.5,t,fs,ink,'b','c',90)
 elif b:
  lab(x+w*.5,y+h*.5+1,a,size,ink,'b','c')
  lab(x+w*.5,y+h*.5-size-1,b,size-1,steel,'m','c')
 else:lab(x+w*.5,y+h*.5-size*.33,a,size,ink,'b','c')
def arch(x,y,w,h,r):
 c.saveState();p=c.beginPath();p.moveTo(x,y);p.lineTo(x,y+h-r)
 p.curveTo(x,y+h-r*.448,x+w*.224,y+h,x+w*.5,y+h)
 p.curveTo(x+w*.776,y+h,x+w,y+h-r*.448,x+w,y+h-r)
 p.lineTo(x+w,y);p.close()
 c.setFillColor(hx(white));c.setStrokeColor(hx(gold));c.setLineWidth(.9)
 c.drawPath(p,fill=1,stroke=1);c.restoreState()
# Widths are gross on the stock cards. Trim only after fitting the bare walls.
# Each entry is (trial width, edge to trim as seen from the audience).
fits={}
for wall,n,edge in [
 ('W1B',24.125,'R'),('W15A',24.125,'L'),
 ('W3A',6.125,'L'),('W13C',6.125,'R'),
 ('W5A',48-sightlines.trim,'L'),('W11B',48-sightlines.trim,'R'),
 ('W5B',16.125,'R'),('W11A',16.125,'L'),
 ('W7A',9.0625,'L'),('W7C',26.875,'R'),
 ('W9A',26.875,'L'),('W9C',9.0625,'R'),
 ('M1B',19.375,'R'),('M4A',19.375,'L')]:
 for suffix in ('','T'):
  if wall+suffix in pieces:fits[wall+suffix]=(n,edge)

def fitline(ident,x,y,w,h,rotated=False):
 if ident not in fits:return
 fw,edge=fits[ident]
 gross=pieces[ident]['w']
 assert 0<fw<gross
 r=(fw if edge=='R' else gross-fw)/gross
 if rotated:
  ln(x,y+h*r,x+w,y+h*r,gold,1.1,[2,1.8])
 else:
  ln(x+w*r,y,x+w*r,y+h,gold,1.1,[2,1.8])
def face(wall,X,Y,s):
 W,H=walls[wall]
 for p in [v for v in layout if v['wall']==wall]:
  x,y=X+p['x']*s,Y+p['y']*s;w,h=s*p['w'],s*p['h']
  box(x,y,w,h,tint(wall),steel,.78)
  if p['id'] in fits:
   fw,edge=fits[p['id']]
   fw*=s
   if w-fw>1:box(x+fw if edge=='R' else x+.4,y+.4,w-fw-.4,h-.8,hot)
   fitline(p['id'],x,y,w,h)
   badge(x if edge=='R' else x+w-fw,y,fw,h,p['id'],str(p['sheet']).zfill(2),9.4)
  elif p['id'] in ['W8C','W8G']:
   badge(x,y,w,s*38,p['id'],str(p['sheet']).zfill(2))
  else:badge(x,y,w,h,p['id'],str(p['sheet']).zfill(2))
 if wall in ('W3','W7','W9','W13'):
  off=pieces[wall+'B']['x']
  arch(X+off*s,Y,s*32,s*84.25,s*8.5)
  ln(X+off*s,Y+72.25*s,X+(off+32)*s,Y+72.25*s,gold,.65,[2,2])
 if wall=='W8':
  for off in [50,190.25]:
   arch(X+off*s,Y+38.75*s,13*s,46.25*s,6.5*s)
  lab(X+126.625*s,Y+48*s,'96 1/4 × 93',11,ink,'b','c')
  lab(X+126.625*s,Y+48*s-15,'ALCOVE OPENING',9,gold,'b','c')
  lab(X+126.625*s,Y+48*s-29,'Back and returns excluded',9.5,steel,'r','c')
 lab(X+W*s*.5,Y-16,wall,11.6,ink,'b','c')
 if wall in ('W7','W9'):
  lab(X+W*s*.5,Y-30,'72 7/16″ frame × 153″',9.5,gold,'b','c')
 elif wall in ('W5','W11'):
  lab(X+W*s*.5,Y-30,'64⅛″ frame   /   61⅞″ skin',9.6,gold,'b','c')
 elif wall in ('M1','M4'):
  lab(X+W*s*.5,Y-30,'71″ × 96″ gross',9.8,gold,'b','c')
 else:lab(X+W*s*.5,Y-30,dim(W,H),10.2,steel,'r','c')
def face_row(arr,y,s):
 span=sum(walls[n][0] for n in arr)*s
 gap=(1144-span)/(len(arr)-1)
 x=40
 for n in arr:face(n,x,y,s); x+=s*walls[n][0]+gap
def wallpage():
 head(1,f"Flats and masks  /  {sum('face' not in item for item in layout)} blanks",'Audience view. T marks a top blank and M a mask. Numbers refer to stock sheets on S02–03. Amber dashes mark trial trim lines on gross blanks. Fit first.')
 face_row(['W1','W3','W5','W7','W9','W11','W13','W15'],435,1.44)
 ln(40,389,1184,389,rule,.65)
 face_row(['W8','M1','M2','M3','M4'],160,1.44)
 textblock(40,61,361,60,'ARCHES   /   FOUR 32″ OPENINGS','The head blank starts at 72¼″. Spring at 75¾″ and peak at 84¼″. For the 8½″ rise see G03. Keep the opening clear.',hot,gold,10.3)
 textblock(411,61,375,60,'W7 AND W9   /   67 15/16″ FITTED SKIN','W7 skin spans 9 1/16″ left and 26⅞″ right. Mirror for W9. Stop 4⅜″ from the pillar end and ⅛″ at W8. See W12.',hot,gold,10.3)
 textblock(796,61,388,60,'MASKS   /   TRIAL FIT ON W14','From the audience, trim 3⅝″ off the right end of M1 and the left end of M4. Confirm against W3 and W13.',hot,gold,10.3)
 c.showPage()
wallpage()

