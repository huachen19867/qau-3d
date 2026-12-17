from xml.etree import ElementTree as ET
import json
from pathlib import Path
r=ET.parse('research/osmmap.xml')
n={p.get('id'): (round((float(p.get('lon'))-120.382)*89800,1),round((36.33-float(p.get('lat')))*110970,1)) for p in r.findall('node')}
ways=[]
for w in r.findall('way'):
 t={v.get('k'):v.get('v') for v in w.findall('tag')}
 pts=[n[p.get('ref')] for p in w.findall('nd')]
 x,z=zip(*pts)
 b=list(map(round,[min(x),min(z),max(x),max(z)]))
 ways.append([t,pts,b,w.get("id")])
from PIL import Image,ImageDraw
im=Image.new('RGB',(1560,1690),'#f8f7f4')
d=ImageDraw.Draw(im)
for i in range(0,1700,100):
 d.line((i,0,i,1690),'#bbbbbb');d.line((0,i,1560,i),'#bbbbbb')
 for k in range(0,1600,500):
  d.text((i,k),str(i),'black');d.text((k,i),str(i),'black')
for t,p,b,i in ways:
 if b[2]<0 or b[0]>1550 or b[3]<0 or b[1]>1690:continue
 if 'building' in t: d.polygon(p,'#c39983','#685751')
 elif 'highway'in t:d.line(p,'#898d90' if t['highway']!='footway' else '#b29d67',3)
 elif 'water'in t or 'waterway'in t:d.polygon(p,'#5caace')
 else:d.line(p,'#78ba7e',2)
 if 'building' in t and b[0]>0 and b[2]<1380 and b[1]>350 and b[3]<1450:d.text(p[0],str(i)[-3:],'black')
im.save('research/geo.png')
# Local metres in X (east) and Z (south). Source © OpenStreetMap contributors, ODbL 1.0
footprints={}
roads=[]
for t,p,b,i in ways:
 if i in ('533607786','607952192','546402499','778030788','778030769') or (t.get('building')=='university' and i!='778372766'):
  footprints[i[-3:] if t.get('building') else i]=p
 if t.get('highway') and b[0]>355 and b[2]<1380 and b[1]>380 and b[3]<1435 and b[0]<1370:
  if i in ['533628267','533630066','546402501','533628275','533628276','533628274'] or t.get('area')=='yes' or i.endswith(('780','808','791','751')):continue
  if b[3]<865 or b[0]<385 and b[1]<1080:continue
  roads.append([p,t['highway'],i])
with open('src/survey.json','w',encoding='utf8') as f:
 json.dump(dict(p=footprints,roads=roads,attribution='© OpenStreetMap contributors, ODbL 1.0 | openstreetmap.org/copyright'),f,separators=(',',':'))
# Outline the six glyphs on the south entrance stones.
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
class Outline(BasePen):
 def _moveTo(self,p):self.path.append([p])
 def _lineTo(self,p):self.path[-1].append(p)
 def _qCurveToOne(self,c,b):
  a=self.path[-1][-1]
  for t in (.25,.5,.75,1):
   self._lineTo([round(x*(1-t)**2+2*y*t*(1-t)+z*t*t,1) for x,y,z in zip(a,c,b)])
 def _closePath(self):pass
font=TTFont('C:/Windows/Fonts/STXINGKA.TTF')
g=font.getGlyphSet()
out=[]
for ch in '青岛农业大学':
 pen=Outline(g);pen.path=[]
 g[font.getBestCmap()[ord(ch)]].draw(pen)
 out.append(pen.path)
Path('src/glyphs.json').write_text(json.dumps(out))


