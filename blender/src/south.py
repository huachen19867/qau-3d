"""South entrance, based on Esri crop and QAU's front-facing photo. Metres."""
south=coll('17  南门 · 校名石与带状花坛')
for obj in groups[1].objects:
 if not obj.name.startswith('青岛农业大学 · 校名石'):continue
 for v in obj.data.vertices:
  x,y,h=obj.matrix_world@v.co
  # Match the sign separately from the bridge kerbs.
  if 1506<1230-y<1514:
   v.co.x+=-.66-(x+2)*.175
   v.co.y-=159.3
   v.co.z+=.23
 obj.data.update();obj['校名石中心南坐标']=1669.3
 obj['资料']='Esri 南侧局部影像与校方南门实拍。原网格红字保留。'
# The long forecourt is between the bridge and the six blocks.
B.box(832.7,1584.6,51.6,222.6,.17,.227,slab)
for s in [-1,1]:
 x=832.7+s*25.73
 B.box(x,1584.9,.31,221,.39,.148,m(edge))
 for j in range(20):B.box(x-s*.8,1490+j*10,.4,1.2,.399,.032,m('777772'))
 for j in range(9):
  z=1501+j*20.9
  B.cyl(x+s*.65,z,.25,.34,.54,stone,12)
  B.cyl(x+s*.65,z,.105,.88,6.48,m('63615b'),10)
  B.cyl(x+s*.65,z,.142,7.13,.31,m('ab9677'),10)
  for i in range(4):
   t=i*pi*.5
   a=x+s*.65+.73*cos(t);b=z+.73*sin(t)
   B.box(x+s*.65+.36*cos(t),z+.36*sin(t),.75,.091,6.46,.081,m('696354'),t)
   B.cyl(a,b,.061,6.46,.31,m(steel),8)
   orb(a-835,b,7,.253,.27,'fffbe0')
  orb(x+s*.65-835,z,7.6,.277,.291,'fffbe0')
 for j in range(7):
  z=1500+25*j
  B.cyl(832.5+s*14.48,z,.078,.52,.72,m(sash),8);orb(-2.5+s*14.48,z,1.29,.193,.195,'fff7d5')
end('南门 · 石材车道和两侧灯列',south)
# Garden-bed band geometry in parametric sections from the historic school photo.
palette2=['254a27','58722a','641e2b','a08a31','426530','782331']
plants=[noise(make('绿篱 · '+c,c),4,.125,.84) for c in palette2]
rim=m('cfc1ab')
prng=random.Random(416)
def bedrow(fn,N,colors):
 for j in range(N):
  a=fn(j/N);b=fn((j+1)/N)
  for h,k in enumerate(colors):
   c=plants[k];y=.69+(k%3)*.059
   for l in range(3):
    def point(row,i):
     u=i/3;v=row[h];w=row[h+1]
     return pos(v[0]*(1-u)+w[0]*u,v[1]*(1-u)+w[1]*u,y+(.064 if i in (1,2) else 0))
    B.faces([point(a,l),point(b,l),point(b,l+1),point(a,l+1)],[(0,1,2,3)],c)
   for l in [h,h+1]:
    B.faces([pos(*pt,t) for pt,t in [(a[l],.44),(b[l],.44),(b[l],y),(a[l],y)]],[(0,1,2,3)],c)
   for l in range(6):
    u=prng.random();q=prng.random()
    x,z=[((1-u)*a[h][i]+u*a[h+1][i])*(1-q)+((1-u)*b[h][i]+u*b[h+1][i])*q for i in range(2)]
    r=prng.uniform(.091,.226)
    B.faces([pos(x-r,z,y+.021),pos(x,z+r,y+.041),pos(x+r,z,y+.04),pos(x,z-r,y+.02),pos(x+.024,z,y+.145)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],c)
  for l in [0,-1]:
   u,v=a[l];x,z=b[l]
   B.box((u+x)/2,(v+z)/2,hypot(x-u,z-v)+.041,.19,.398,.174,rim,atan2(z-v,x-u))
def longrow(t):
 z=1493.3+166.8*t;cx=832.68-.52*t
 u=.5+.159*sin(t*pi*3.54+.07)+.052*sin(t*pi*7.5)
 a=.12+.07*cos(t*pi*6.1)
 return [(cx+30.66*(v-.5),z) for v in [0,u*.52,u-a*.73,u,u+a,u+.56*(1-u),1]]
bedrow(longrow,132,[2,4,1,3,4,1])
for i,r in enumerate([10.7,9.2,7.5]):
 B.cyl(832.37,1575,r,.73+i*.13,.18,plants[[0,4,2][i]],64)
for j in range(48):
 a=j*.13-.45
 B.box(832.37+5.91*cos(a),1575+4.36*sin(a),.98,1.07,1.135,.213,plants[4],a)
for j in range(19):
 x=828.5+.426*j
 B.box(x,1575+1.93*sin(j*.316),.68,1.64,1.131,.33,plants[1])
def fan(t):
 a=(t-.5)*1.16
 return [(832.21+r*sin(a),1658.4+r*cos(a)) for r in (20.5,22,23.7,25.3,27.3,28.7,30.2)]
bedrow(fan,56,[0,3,2,4,3,0])
B.cyl(832.21,1684.55,1.94,.691,.23,plants[2],32)
for z in (1493.3,1660.1):B.box(832.45,z,30.76,.23,.393,.186,rim)
ob=end('南门 · 长花坛、中央纹样与前方弧形绿篱',south)
ob['资料范围']='校图南北轴线和 Esri 影像外框。花带颜色与曲线近似校方相册，当前季节及具体纹样未核实。'
for s in (-1,1):
 for j in range(23):
  tree(0,-2.4+s*30.5,1487+j*8.74,R.uniform(11.5,15.9))
  if j%2==0:tree(1,-2.4+s*36.8,1490+j*8.74,R.uniform(12.8,16.3))
# Leaf clusters lining the lakeside. Preserve shore views towards the pavilion.
lake=json.loads(Path('../src/survey.json').read_text(encoding='utf-8'))['p']['546402499']
last=None
for a,b in zip(lake,lake[1:]+lake[:1]):
 d=dist(a,b)
 for j in range(max(1,int(d/9))):
  x,z=[u+(v-u)*j/max(1,int(d/9)) for u,v in zip(a,b)]
  if 975<x<1042 and z<1055 or hypot(x-1060,z-1141)<21:continue
  if last and dist(last,(x,z))<7:continue
  t=atan2(z-1090,x-1009);p=x+6.4*cos(t);q=z+6.4*sin(t)
  if inside(p,q,lake) or q>1154:continue
  tree(3,p-835,q,R.uniform(6.2,10.6));last=(p,q)


