# Local additions for the Blender edition. Shares the model's material library.
def stands():
 for z,start,end in [(768,pi,2*pi),(853,0,pi*.43),(853,pi*.57,pi)]:
  for j in range(10):
   d=50+j*1.06
   for k in range(52):
    a=start+(end-start)*k/52;b=start+(end-start)*(k+1)/52
    q=[(838+cos(t)*r,z+sin(t)*r) for t,r in [(a,d),(b,d),(b,d+1.07),(a,d+1.07)]]
    B.solid(q,.05,1+j*.69,wall if j%4==0 else concrete)
    if k%8!=0:
     B.solid([(838+cos(t)*r,z+sin(t)*r) for t,r in [(a,d+.35),(b,d+.35),(b,d+.83),(a,d+.83)]],1.05+j*.69,.24,apricot if j<4 else sill)
 B.end('环形看台 · 南北端',sport)
stands()
def surroundings():
 from xml.etree import ElementTree as ET
 context=coll('11  校外背景 · OSM 轮廓 / 高度示意')
 r=ET.parse('../research/osmmap.xml')
 n={p.get('id'):((float(p.get('lon'))-120.382)*89800,(36.33-float(p.get('lat')))*110970) for p in r.findall('node')}
 faint=make('校外体量 · 雾灰','adb5b0');grey=make('校外道路 · 暖灰','878a85')
 for way in r.findall('way'):
  props={t.get('k'):t.get('v') for t in way.findall('tag')}
  if not ('building' in props or 'highway' in props):continue
  p=[n[w.get('ref')] for w in way.findall('nd')]
  if any(inside(x,z,P['533607786']) or inside(x,z,P['607952192']) for x,z in p):continue
  if 'building' in props and props['building']!='university' and len(p)>3 and p[0]==p[-1]:
   if abs(area(p))<80:continue
   B.solid(p[:-1],-.25,12,faint)
  if props.get('highway') in ['residential','primary','secondary','tertiary','trunk','unclassified','service']:
   w={'primary':19,'secondary':14,'trunk':18,'tertiary':9}.get(props['highway'],5)
   for a,b in zip(p,p[1:]):
    if max(abs(a[0]-710),abs(a[1]-1025))>1900 or dist(a,b)>.9e3:continue
    B.box((a[0]+b[0])*.5,(a[1]+b[1])*.5,dist(a,b)+.8,w,-.23,.06+R.random()*.025,grey,atan2(b[1]-a[1],b[0]-a[0]))
 B.end('校外 · 平面参照，建筑高度统一占位',context)
surroundings()
def flowers():
 # Polygonal leaf sprays create the deep red curves on the entrance lawn.
 mats=[make('小檗 · 叶尖','8e3143'),make('小檗 · 暗面','5f2632'),make('金叶女贞','95ae3d'),make('女贞 · 嫩梢','6b9027')]
 for s in [-1,1]:
  for j in range(2):
   for i in range(65):
    t=i/64
    x=833+s*(1.31+j*2.48+3.56*sin(t*pi));z=1515+i*.83
    B.box(x,z,1.83,.98,.01,.41,mats[2*j+1])
    for k in range(128):
     a=R.random()*pi*2;u=x+R.uniform(-1.21,1.21);v=z+R.uniform(-.54,.54)
     y=.57+R.uniform(0,.19)-.24*abs(u-x)**2;r=.155
     p=pos(u,v,y)
     B.faces([p,pos(u+cos(a)*r,v+sin(a)*r,y+.13),pos(u+cos(a+.61)*r,v+sin(a+.61)*r,y+.19),pos(u+cos(a+1.25)*r,v+sin(a+1.25)*r,y+.116)],[(0,1,2),(0,2,3)],mats[j*2+R.randrange(2)])
 B.end('南门地被 · 金叶女贞与红叶带',garden)
flowers()
def grass():
 palette=[make('草尖 '+str(i),c) for i,c in enumerate(['657636','758f43','9caa53','43582b'])]
 for i in range(44000):
  x=833+R.uniform(-9.8,9.8);z=1513+R.random()*43
  h=R.uniform(.10,.29)
  for j in range(2):
   t=R.uniform(0,pi);a=sin(t)*.019;b=cos(t)*.019
   B.faces([pos(x-a,z-b,.025),pos(x+a,z+b,.025),pos(x+b*3,z-a*3,h)],[(0,1,2)],R.choice(palette))
 B.end('校名石前 · 草坪近景',garden)
grass()
def flag():
 fabric=make('旗面 · 绯红','cd1521',.8)
 yellow=make('五星 · 明黄','ffda35')
 def pt(u,v,offs=0):
  return pos(835.08+u*.95,1291+.18*sin(3*u+v)+.16*u+offs,16.97-v-u*.11+.064*sin(u*5+v*2))
 for j in range(24):
  for i in range(36):
   B.faces([pt(x/10,y/10) for x,y in [(i,j),(i+1,j),(i+1,j+1),(i,j+1)]],[(0,1,2,3)],fabric)
 for x,y,r in [(5,5,3),(10,2,1),(12,4,1),(12,7,1),(10,9,1)]:
  a=atan2(5-y,5-x) if r==1 else -pi/2
  for k in range(10):
   def vertex(n):
    t=a+pi*n/5;b=r*(1 if n%2==0 else .382)
    return pt(.12*(x+cos(t)*b),.12*(y+sin(t)*b),.021)
   B.faces([pt(.12*x,.12*y,.022),vertex(k),vertex(k+1)],[(0,1,2)],yellow)
 B.end('广场 · 旗帜',garden)
flag()
