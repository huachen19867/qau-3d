"""Build a separate Chengyang central district from the small offline scene."""
from pathlib import Path
import bpy,bmesh,ast,math,random,json,os
import numpy as np
from math import sin,cos,pi,atan2,hypot,sqrt
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
os.chdir(root)
assert Path(bpy.data.filepath).name=='青农大-轻量.blend'
bpy.context.preferences.view.language='en_US';bpy.context.preferences.view.use_translate_new_dataname=False
S=bpy.context.scene
S.name='青农大 · 东苑中轴精修'
def definitions(file,names):
 t=ast.parse(Path(file).read_text(encoding='utf-8-sig'))
 t.body=[x for x in t.body if getattr(x,'name',None) in names]
 exec(compile(t,file,'exec'),globals())
definitions('src/campus.py',{'Batch','pos','area','inside','facade','dist','linkmesh','coll','rgb','make','noise','masonry','camera','node','plug'})
groups=list(S.collection.children)
cameras=groups[8]
main=coll('10  图书馆 · 入口与办公楼')
plaza=coll('11  虹子广场 · 踏步石栏与旗台')
wings=coll('12  教学楼与生物楼 · 推定窗墙')
grove=coll('13  中轴 · 树列与灌木示意')
R=random.Random(1951)
B=Batch()
# Only modify the copy in this process.
def trim(o,test):
 mesh=bmesh.new();mesh.from_mesh(o.data)
 verts=[v for v in mesh.verts if test(*(o.matrix_world@v.co))]
 bmesh.ops.delete(mesh,geom=verts,context='VERTS')
 mesh.to_mesh(o.data);mesh.free();o.data.update()
for o in list(S.objects):
 n=o.name
 if n.startswith(('图书馆 | 花岗石','中央阶梯')) or n.startswith(('生物楼','教学楼')) and '简化窗带' in n:
  bpy.data.objects.remove(o,do_unlink=True)
 elif n.startswith('图书馆 | 双层'):trim(o,lambda x,y,h:y<-10)
 elif n.startswith('青岛农业大学 · 校名石'):trim(o,lambda x,y,h:-205<y<-82)
 elif n.startswith('树冠体量'):trim(o,lambda x,y,h:abs(x)<67 and -210<y<-35)
 elif n.startswith('广场 · 旗帜'):
  o.location.y-=52;o.location.z+=3.2
 elif n.startswith(('图书馆 |','办公楼 |')):
  if n.startswith('办公楼 | 12'):
   for v in o.data.vertices:
    x,y,h=o.matrix_world@v.co
    if y<-6.4 and 60.32<h<60.35:v.co.z-=1.86
  # Retain light geometry, separate glazing tones obscured by the original reduction.
  for i,m in enumerate(o.data.materials):
   if m.name.startswith('色板 3b5260'):
    o.data.materials[i]=make('窗玻璃 · 旧立面','334452',.22,.29)
mats={}
def m(col):
 if not isinstance(col,str):return col
 if col not in mats:mats[col]=make('构件 · '+col,col)
 return mats[col]
def box(x,z,w,d,y,h,c,t=0):B.box(835+x,z,w,d,y,h,m(c),t)
def cyl(x,z,r,y,h,c,n=10):B.cyl(835+x,z,r,y,h,m(c),n)
def end(n,g=main):
 o=B.end(n,g)
 if o:o['资料范围']='图书馆官网正面及雪景照片、校方航拍。构造和尺寸按照片推估。'
 return o
stone=noise(make('石材 · 灰棕花岗石','ab9d92'),11,.012,.29,('70675e','d4c9bb'))
slab=masonry('铺装 · 石板错缝','b6a69d','a4948c','c8bcb1','776e68',1.2,.74,True)
tile=masonry('墙砖 · 烧结砖','a45543','8e4839','ab5d48','b4947b')
clad=masonry('墙砖 · 象牙面板','eeeae3','e2dfd7','f3f0e9','bfbcb4',1.02,.6)
bronze=masonry('门厅 · 棕色挂板','855546','754d42','835a49','513d39',.84,.56)
white='f4f1e8';dark='27282a';steel='878780';sash='505050';edge='c9c3b8';gold=make('题字 · 黄铜','f5c267',.3,.48)
glasses=[make('窗玻璃 · '+s,s,.17,.36) for s in ['26323e','47596a','354452','23303a','34444b','495359']]
blinds=[make('窗帘 · '+s,s) for s in ['a3acac','7f8e95','c5c5ba','b2b6af','909391']]
def pane():return R.choice(glasses)
def window(x,z,w,y,h,count,curtain=.4,side=False):
 # Recessed glass, top lights, transoms, partly drawn blinds and individual profiles.
 box(x,z,w,.1,y,h,dark)
 u=w/count
 for i in range(count):
  a=x-w/2+u*(i+.5)
  box(a,z+.073,u-.04,.05,y+.025,h-.05,pane())
  hh=R.choice([.27,.32,.49,.67,.92]) if R.random()<curtain else .0
  if hh:box(a,z+.111,u-.068,.026,y+h*(1-hh),h*hh-.032,R.choice(blinds))
  if i:box(a-u/2,z+.143,.052,.097,y,h,sash)
 for b in [0,.69,1]:box(x,z+.152,w,.11,y+h*b-.028,.057,sash)
 for s in [-1,1]:box(x+s*w/2,z+.14,.065,.13,y,h,sash)
 box(x,z+.12,w+.085,.36,y-.097,.085,edge)
# Library front. Tower walls and roof are reused from OSM-derived massing.
for s in [-1,1]:
 box(s*24.7,1264.55,30.5,.31,.27,14.83,clad)
 for j in range(5):
  x=s*(12.52+j*6.09)
  box(x,1264.91,6.04,.56,.39,12.96,'d68b67' if j<4 else clad)
  for k in range(3):
   y=1.03+4.24*k
   if k<2 and j<3:
    box(x,1265.72,4.65,1.24,y-.32,3.89,bronze)
    box(x,1265.95,4.87,1.73,y+3.12,.76,clad)
    box(x,1265.95,4.93,1.86,y+3.08,.099,'a58677')
    for a in [-1,1]:
     box(x+a*2.28,1265.92,.19,1.28,y-.24,3.41,'decfc2')
     box(x+a*2.35,1265.88,.06,1.01,y,3.06,pane())
    window(x,1266.4,4.33,y,3.06,5,.76)
   else:window(x,1265.24,5.78,y,3.07,7,.6)
  if j in (0,3,4):box(s*(9.47+j*6.09),1265.54,.41,1.35,.4,13.14,clad)
  if j in (1,2):box(s*(9.47+j*6.09),1265.47,.13,.34,9.06,4.51,white)
 box(s*23.37,1265.53,33.43,2.54,13.17,1.97,clad)
 box(s*23.37,1266.91,33.52,1.15,13.54,.53,white)
 box(s*23.37,1266.92,33.52,1.18,13.48,.069,edge)
 box(s*23.37,1265.77,33.46,2.16,15.12,.15,white)
 for k in range(3):
  x=s*(14+10*k)
  box(x,1266,.12,.13,15.27,.36,sash)
  box(x,1266.06,.27,.21,15.56,.24,steel)
end('图书馆 · 六组双层凸窗与分格窗扇')
# South portico, glass and doors
box(0,1264.67,19.02,.47,.38,14.04,dark)
for i in range(-10,11):
 x=i*.889
 for k in range(4):
  y=6.66+1.46*k
  box(x,1265.03,.876,.12,y,1.43,pane() if k%2 else R.choice(blinds))
  if k%2==1 and R.random()<.38:box(x,1265.12,.847,.063,y+.67,.745,R.choice(blinds))
 box(x-.444,1265.17,.069,.19,6.65,5.92,'796e60')
for k in range(5):
 box(0,1265.19,18.86,.23,6.61+1.46*k,.08,'918677')
 box(0,1265.27,18.86,.09,6.61+1.46*k,.022,'c3b8a5')
for i in range(-9,10):
 x=i*.96
 box(x,1265.17,.95,.17,4.66,1.96,pane())
 for s in [-1,1]:box(x+.459*s,1265.33,.045,.17,4.64,1.99,steel)
 for y in [4.65,6.56]:box(x,1265.32,.95,.15,y,.079,steel)
 if abs(i)<7:
  box(x,1265.297,.84,.031,5.11,.1,'aa3532')
  box(x+(.344 if i%2 else -.344),1265.455,.037,.114,5.31,.77,'b4aca0')
  if abs(i) in (1,5):box(x,1265.31,.255,.055,5.71,.375,'d9d8cf')
box(0,1265.1,18.99,1.02,12.48,2.25,bronze)
for i in [-3,-1,1,3]:
 x=i*3.074
 box(x,1266.06,.81,1.16,4.51,10.17,bronze)
 box(x,1266.08,.97,1.32,4.57,.44,'65483b')
 for j in range(13):box(x,1266.647,.79,.035,5.04+.73*j,.021,'664537')
 for s in [-1,1]:box(x+.39*s,1266.65,.036,.057,4.97,9.59,'b58771')
 if abs(i)==1:
  box(x,1266.69,.51,.046,4.98,.87,'254679')
  for k in range(5):box(x,1266.722,.38,.019,5.2+.11*k,.028,'adbac6')
box(0,1266.68,21.84,4.86,14.55,.78,'aba79f')
box(0,1266.78,22.03,4.83,15.29,.21,white)
for i in range(-11,12):
 box(i*.95,1269.16,.93,.087,14.65,.74,clad)
 if i%3==0:cyl(i*.95,1268.52,.12,14.51,.059,'fff4d7')
for i in [-9,-5,5,9]:
 box(i,1268.8,.094,.15,15.49,.19,sash)
 box(i,1268.8,.27,.21,15.64,.18,steel)
end('图书馆 · 雨篷挂板与铜色幕墙门斗')
# Photo reads right to left. Convert to a mesh so the output needs no installed font.
f=bpy.data.curves.new('图书馆题字','FONT');f.body='館 書 圖'
f.font=bpy.data.fonts.load('C:/Windows/Fonts/STKAITI.TTF')
f.size=1.44;f.align_x='CENTER';f.align_y='CENTER';f.extrude=.042;f.resolution_u=4
ob=bpy.data.objects.new('图书馆 · 门楣题字近似字形',f);main.objects.link(ob);ob.location=pos(835,1265.69,13.47)
ob.rotation_euler[0]=pi/2;f.materials.append(gold)
bpy.ops.object.select_all(action='DESELECT');bpy.context.view_layer.objects.active=ob
ob.select_set(True);bpy.ops.object.convert(target='MESH');ob.select_set(False)
assert len(ob.data.vertices)>0
# Inset shadow reveals on the twin piers and exposed-brick bays
for s in [-1,1]:
 x=.6+s*8.65
 for j in range(13):
  y=15.72+j*3.5
  for k in [-1,0,1]:
   a=x+k*1.96
   box(a,1237.235,.91,.065,y-1.505,1.476,'de956a')
   window(a,1237.273,.86,y,1.73,1,.25)
   for d in [-1,1]:box(a+d*.49,1237.29,.092,.64,y-1.57,3.5,clad)
  for u in [-3.74,-1.01,1.01,3.74]:
   box(x+u,1237.24,1.76 if abs(u)>2 else .94,.78,y-1.54,3.49,clad)
  if j<12:
   for u in [2.25,15.52]:
    a=.6+s*u
    box(a,1236.84,3.31,.28,y-1.31,1.265,tile)
    window(a,1236.94,2.57,y,1.64,3,.33)
    box(a,1237.1,2.72,.42,y+1.68,.13,edge)
   for u,w in [(2.02,4.01),(15.83,4.56)]:box(.6+s*u,1236.91,w,.56,y+1.838,.18,white)
 for u in [-4.64,4.64]:box(x+u,1237.15,.12,.82,14.2,55.72,clad)
 box(x,1237.29,9.28,.69,59.68,10.25,clad)
 for j in range(5):box(x,1237.98,1.22,.87,66.96+j*.27,.15,'353635')
 box(x,1237.87,1.26,.91,68.23,.27,steel)
 box(x,1237.04,9.43,1.34,69.83,.17,white)
 for j in range(19):box(.6+j*s,1236.51,.045,.063,65.08,.78,sash)
 for h in [65.44,65.86]:box(.6+s*9,1236.51,18,.058,h,.052,sash)
end('办公楼 · 竖窗凹槽与砖砌窗间墙')

# Forecourt. Projected foot of steps and flag platform from the school aerial.
box(0,1350.5,117.7,171,.308,.112,slab)
for i in range(-4,5):
 x=i*14.04
 box(x,1368,.33,136,.421,.026,'826f66')
 for s in [-1,1]:box(x+s*.31,1368,.095,136,.421,.024,'dbcabe')
for i in range(11):
 z=1300.3+i*13.4
 box(0,z,116,.26,.42,.03,'928076')
 if i in [0,8]:box(0,z+1.09,116,.39,.421,.036,'7f7066')
for s in [-1,1]:
 for j in range(71):
  box(s*57.82,1266.4+j*2.4,.67,2.38,.42,.055,'9e968a')
 for j in range(25):
  box(s*53,1305+j*3.08,5.1,.098,.425,.046,'e8e1d4')
end('虹子广场 · 分色石材与两侧地面标线',plaza)
def rake(x,z,d,y,h,w,c):
 pts=[pos(835+x+off,z+u,v) for off in [-w*.5,w*.5] for u,v in [(0,.38),(d,.38),(d,y),(0,y+h)]]
 B.faces(pts,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],m(c))
# Three broad landings. The run and exact riser count are estimates.
z=1302.4
for k in range(3):
 for j in range(10):
  i=k*10+j
  h=(i+1)*.141+.42
  d=.42
  box(0,z-d/2,35.8,d+.003,.38,h-.38,stone)
  box(0,z+.011,35.82,.048,h-.045,.043,'d3c9bc')
  for a in range(-8,9):box(a*2+.97*(i%2),z-.2,.028,.42,h,.007,'82776e')
  z-=d
 for s in [-1,1]:rake(s*17.91,z,4.2,.98+k*1.41,1.41,.67,'d8cdbc')
 landing=[7.96,7.96,8.88][k]
 box(0,z-landing/2,35.86,landing,.38,h-.38,stone)
 for u in range(1,round(landing)):box(0,z-u,35.75,.033,h,.008,'857c71')
 for s in [-1,1]:
  box(s*17.91,z-landing/2,.67,landing,.38,h+.18,'d8cdbc')
  box(s*17.91,z-landing/2,.72,landing,h+.56,.081,edge)
  for a in range(3):
   x=s*(16.99-a*.91)
   box(x,z-.68,.8,.91,h,.53,'7e3e35');box(x,z-.68,.89,1.02,h+.53,.085,'954c40')
   box(x,z-.68,.74,.86,h+.615,.034,'3d3227')
   for t in range(13):cyl(x+R.uniform(-.29,.29),z-.68+R.uniform(-.39,.39),.106,h+.64,R.uniform(.08,.29),R.choice(['556134','677342','374d2b']),5)
 z-=landing
end('图书馆 · 花岗石踏步、平台和压顶',plaza)
def orb(x,z,y,w,h,col,n=7):
 pts=[]
 for l in range(5):
  for j in range(n):
   a=2*pi*j/n;b=(l-2)*.771
   pts.append(pos(835+x+w*cos(a)*cos(b),z+w*sin(a)*cos(b),y+h*sin(b)))
 fs=[(l*n+j,(l+1)*n+j,(l+1)*n+(j+1)%n,l*n+(j+1)%n) for j in range(n) for l in range(4)]
 B.faces(pts,fs,m(col))
# Small vessels to the sides of the entrance.
for s in [-1,1]:
 x=s*9.97
 cyl(x,1267,.43,4.65,.13,dark,16)
 orb(x,1267,5.34,.428,.74,'313834',14);cyl(x,1267,.23,5.75,.54,'373b36',14)
 cyl(x,1267,.32,6.24,.11,'565343',16)
# Flag is the original folded mesh, translated along with its pole.
for i in range(4):box(0,1343,10.48-i*.8,8.44-i*.73,.42+i*.155,.155,stone)
cyl(0,1343,.29,1.04,.32,edge,16);cyl(0,1343,.125,1.36,18.93,'969c9e',16)
orb(0,1343,20.32,.152,.152,'d3cec2',12)
def rail(x,z,dx,dz,n):
 a=atan2(dz,dx);u=hypot(dx,dz)/n
 for i in range(n+1):
  X=x+dx*i/n;Z=z+dz*i/n
  if i or not dx:
   box(X,Z,.22,.22,1.04,1.26,'e1d7c6')
   box(X,Z,.27,.27,2.28,.33,'efe5d4')
   box(X,Z,.31,.31,2.22,.08,white)
  if i==n:continue
  X+=dx/n*.5;Z+=dz/n*.5
  for y,h,w in [(1.04,.24,.23),(1.29,.36,.145),(1.91,.15,.19)]:
   box(X,Z,u-.16,w,y,h,'e4dccb',a)
  box(X,Z,u-.32,.16,1.34,.23,'c2baa7',a)
  box(X,Z,.22,.19,1.65,.26,'eee7d8',a)
for s in [-1,1]:
 rail(s*4,1340.1,0,5.8,5)
 for d in [-1,1]:rail(s*4,1343+d*2.9,-s*3.02,0,3)
end('虹子广场 · 旗台、石栏和旗杆',plaza)
# Forecourt flanks, approximate positions from the aerial.
for s in [-1,1]:
 for x,z,w,d in [(s*30.4,1284.9,22.7,28.9),(s*61.2,1364,4.4,151)]:
  box(x,z,w,d,.27,.36,'cfc7b9')
  box(x,z,w-.74,d-.72,.63,.12,'587245')
 for i in range(3):
  box(s*30.4,1273.3+i*11.4,21.9,.52,.74,.11,'abb08f')
 for x,z in [(s*24,1293),(s*44,1295)]+[(s*58.7,1313+19*j) for j in range(7)]:
  cyl(x,z,.32,.42,.36,edge);cyl(x,z,.183,.78,.64,sash);cyl(x,z,.091,1.42,7.01,'45443e')
  for a in range(4):
   t=a*pi/2
   box(x+.337*cos(t),z+.337*sin(t),.72,.069,7.35,.08,sash,t)
   cyl(x+.66*cos(t),z+.66*sin(t),.075,7.35,.39,sash)
   orb(x+.66*cos(t),z+.66*sin(t),7.94,.235,.24,'fff9e6')
  orb(x,z,8.47,.277,.282,'fff9e6')
end('虹子广场 · 草坪边石与多球庭院灯',plaza)
# Modular side wings. Use a single quad for flush secondary profiles.
D=json.loads(Path('cache/plan.json').read_text(encoding='utf-8'))
for b in D['buildings']:
 name=b['name']
 if not name.startswith(('教学楼','生物楼')):continue
 p=b['p'];H=b['floors']*b['level']+.6
 if area(p)<0:p=p[::-1]
 for a,e in zip(p,p[1:]+p[:1]):
  L=dist(a,e)
  if L<.65:continue
  t=atan2(e[1]-a[1],e[0]-a[0])
  put=facade(B,*a,t,1)
  put(L/2,0,L+.22,.38,H,.69,clad)
  put(L/2,0,L+.26,.55,H+.69,.13,m(white))
  put(L/2,.1,L,.44,H-.53,.45,m(white))
  put(L/2,.07,L,.28,0,.8,stone)
  if L<5:continue
  def rect(x,y,w,h,q,c):
   v=[pos(a[0]+u*cos(t)+q*sin(t),a[1]+u*sin(t)-q*cos(t),r) for u,r in [(x-w/2,y),(x+w/2,y),(x+w/2,y+h),(x-w/2,y+h)]]
   B.faces(v,[(0,1,2,3)],m(c))
  N=max(1,round((L-.8)/4.24));d=(L-.8)/N
  for j in range(b['floors']):
   y=.56+j*b['level']
   put(L/2,.07,L-.25,.37,y,.42,clad)
   rect(L/2,y+.43,L-.63,3.13,.055,'d9af99' if name[-1] in 'BCD' else 'e4dcd0')
   for i in range(N):
    x=.4+(i+.5)*d;w=.779*d
    rect(x,y+1.02,w,2.39,.142,pane())
    rect(x,y+2.75,w,.55,.185,R.choice(blinds) if R.random()<.45 else pane())
    for l in [-1,1]:rect(x+l*w/6,y+1.02,.072,2.39,.215,steel)
    rect(x,y+2.68,w,.083,.247,sash)
    rect(x,y+.86,w+.23,.15,.253,edge)
    if i%3==0 and not j:put(x-d*.5,.21,.41,.53,.47,H-.55,clad)
  if L>20 and max(a[1],e[1])>1310 and cos(t)<-.75:
   x=L/2
   put(x,.36,5.9,.62,.43,H-1.16,bronze if name.startswith('教学楼') else clad)
   for j in range(b['floors']):
    y=.64+j*3.82
    put(x,.73,4.45,.29,y,3.11,pane())
    for k in [-2,-1,0,1,2]:put(x+k*.8,.91,.063,.087,y,3.11,m(steel))
    put(x,.91,4.56,.09,y+2.37,.068,m(steel))
   put(x,1.41,6.45,3.1,3.66,.33,clad)
   for i in range(3):put(x,1.5,6.7,3.25-i*.69,.14+i*.15,.16,stone)
 o=end(name+' · 分格窗与檐口',wings)
 o['资料范围']='按校图轮廓与航拍推定，层数和窗扇未逐面核实。'

# Reuse a few irregular tree meshes. Per-instance transforms only in the web file.
trees={}
def branch(x,z,y,u,v,h,r):
 a=Vector(pos(835+x,z,y));b=Vector(pos(835+u,v,h));d=(b-a).normalized()
 l=d.orthogonal().normalized();q=d.cross(l)
 v=[p+w*(l*cos(i*pi*.4)+q*sin(i*pi*.4)) for p,w in [(a,r),(b,r*.37)] for i in range(5)]
 B.faces(v,[(i,(i+1)%5,(i+1)%5+5,i+5) for i in range(5)],m('534132'))
def foliage(x,z,y,w,h,pal):
 n=7
 v=[pos(835+x,z,y+h),pos(835+x,z,y-h)]
 for j in range(3):
  for i in range(n):
   t=i*pi*2/n+j*.46;r=R.uniform(.74,1.26)*w*(1-.27*abs(j-1))
   v.append(pos(835+x+cos(t)*r,z+sin(t)*r,y+h*((1-j)*.63+R.uniform(-.26,.26))))
 for i in range(n):
  a=2+i;b=2+(i+1)%n
  for j,f in enumerate([(0,b,a),(a,b,b+n,a+n),(a+n,b+n,b+2*n,a+2*n),(1,a+2*n,b+2*n)]):
   pts=[v[k] for k in f];B.faces(pts,[tuple(range(len(f)))],m(pal[min(4,j+R.randint(0,1))]))
def tree(kind,x,z,height):
 key=kind*3+R.randrange(3)
 if key not in trees:
  pal=R.choice([['9ea95b','869549','647b39','455c2e','283e28'],['99ae62','738d48','587938','355831','263d2c'],['a4b968','809d50','5f7c33','445f2a','2a4226']])
  if kind==1:pal=['859557','688047','405f38','2f482e','193328']
  if kind==2:pal=['70865b','4c694a','345436','244630','1d382c']
  branch(0,0,0,0,0,9.7 if kind in [1,2] else 6.54,.16)
  if kind==3:
   for k in range(11):
    a=k*2.4;r=2.42 if k<7 else 1.2
    foliage(r*cos(a),r*sin(a),5.34 if k<7 else 7.67,2.16,2.53,pal)
  elif not kind:
   for k in range(14):
    t=k*2.4;r=R.uniform(1.45,3.37) if k<10 else R.uniform(.1,1.53)
    u=r*cos(t);v=r*sin(t);y=R.uniform(5,6.8) if k<10 else R.uniform(7.3,8.35)
    branch(0,0,2.63+.12*k,u,v,y,.095)
    foliage(u,v,y,1.59,1.82,pal)
    for j in range(3):foliage(u+R.uniform(-1.2,1.2),v+R.uniform(-1.2,1.2),y+R.uniform(-.8,1.36),.83,.91,pal)
  else:
   for k in range(12):
    y=1.24+k*.734;r=(11-y)*(.172 if kind==1 else .321)
    for j in range(5):
     a=k*2.3+j*1.257
     foliage(r*.59*cos(a),r*.59*sin(a),y+r*.11,r*.66,.91 if kind==1 else .65,pal)
     if kind==2:
      for l in range(9):
       u=a+R.uniform(-.66,.66);h0=y+R.uniform(-.16,.47);w=R.uniform(.88,1.37)*r
       pts=[pos(835+rad*cos(u+da),rad*sin(u+da),h0+dy) for rad,da,dy in [(w*.42,0,.57),(w*.7,.22,.05),(w*.7,-.22,.01),(w,0,-.1)]]
       B.faces(pts,[(0,1,3),(0,3,2),(1,2,3)],m(R.choice(pal)))
  o=end(['阔叶树','列植乔木','雪松','远景阔叶树'][kind]+str(key),grove)
  mid=o.location.copy();mid.y-=1230;trees[key]=(o,mid,[])
 else:
  o=trees[key][0].copy();grove.objects.link(o)
 base,mid,items=trees[key];scale=height/10;ang=R.random()*6.28
 o.scale=(scale,)*3;o.rotation_euler.z=ang
 o.location=Vector(pos(835+x,z,.41))+o.rotation_euler.to_matrix()@(mid*scale)
 items.append(o)
for s in [-1,1]:
 for x,z,h in [(29,1282,13),(38,1275,10),(61,1297,12),(59,1307,12)]:tree(2,s*x,z,h)
 for k in range(16):tree(0,s*62,1316+k*7.8,R.uniform(9,14))
 for i in range(27):
  for z in [1394,1401]:tree(1,s*(68+i*4.13),z+R.uniform(-.43,.43),R.uniform(13,18))
 for i in range(5):
  for j in range(10):tree(0,s*(72+j*10+R.uniform(-2,2)),1332+i*12+R.uniform(-3,3),R.uniform(9,16))
 for i in range(15):tree(0,s*(71+i*7.6),1418+R.uniform(-4,4),R.uniform(9,16))
 for x in [20,41]:
  for j in range(23):foliage(s*x,1270+j*1.23,1.06,.94,.65,['88984a','6f833b','526839','465832','384d29'])
end('图书馆 · 两侧低篱',plaza)
for i,(x,z,size,k,t) in enumerate(D['trees']):
 if i%3==1 and 565<x<1140 and 965<z<1262 and k<10 and not (785<x<889 and z>1210):
  tree(3,x-835,z,min(16,max(7,12.2*size)))
for o in grove.objects:o['说明']='按校方航拍补足植被层次，树种与株距仅为示意。'
# Neutral daylight for Cycles, material studio mode at startup.
S.render.engine='CYCLES';S.cycles.samples=10;S.cycles.use_denoising=True;S.cycles.max_bounces=4
S.world.use_nodes=True
world=S.world.node_tree;bg=world.nodes.get('Background')
sky=world.nodes.new('ShaderNodeTexSky');sky.sky_type='NISHITA';sky.sun_elevation=.68;sky.sun_rotation=2.31;sky.sun_disc=False
world.links.new(sky.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.31
sun=bpy.data.lights.new('午后日光','SUN');sun.energy=3.5;sun.angle=.07;sun.color=(1,.895,.765)
obj=bpy.data.objects.new('午后日光',sun);cameras.objects.link(obj);obj.rotation_euler=Vector((.58,.65,-.95)).to_track_quat('-Z','Y').to_euler()
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
for i,(name,eye,at,lens) in enumerate([('09 入口近景',(823,1295,6.6),(835,1265,10),42),('10 广场旗台',(831,1365,3.1),(835,1327,15),22),('11 东苑航拍',(839,1649,161),(847,1264,15),26),('12 图书馆正面',(835,1334,2.2),(835,1251,26),22),('13 东苑中轴',(808,1386,40),(835,1254,31),32)],9):
 cam=camera(name,eye,at,lens);mk=S.timeline_markers.new(name,frame=i);mk.camera=cam
S.frame_end=13;S.frame_set(13);S.camera=cam
for screen in bpy.data.screens:
 for a in screen.areas:
  if a.type=='VIEW_3D':
   sp=a.spaces.active;sp.camera=cam;sp.region_3d.view_perspective='CAMERA';sp.region_3d.view_camera_zoom=10
   sp.shading.show_cavity=True;sp.shading.cavity_type='WORLD';sp.shading.show_shadows=True
S['视觉依据']='东苑中轴精修。第 9 至 13 帧为新增机位。台阶数量、尺寸、旗台位置及门楣字体均为近似。两翼窗墙和树木按航拍推定，西苑沿用简版。'
for t in bpy.data.texts:t.clear();t.write(S['视觉依据']+'\n'+S['平面差']+'\n公开资料 © 青岛农业大学、OpenStreetMap contributors / ODbL。')
bpy.context.view_layer.update()
bpy.ops.outliner.orphans_purge(do_recursive=True)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(root/'青农大-中轴精修.blend'),compress=True)
# Mesh groups and compact instance data. Local origin and centimetre grid for close details.
raw=bytearray();manifest=[]
def emit(o,g,inst=None):
 me=o.data;nt=len(me.loop_triangles)
 if not nt:return
 v=np.empty(len(me.vertices)*3,'f');me.vertices.foreach_get('co',v)
 w=np.eye(4) if inst else np.array(o.matrix_world);v=v.reshape(-1,3)@w[:3,:3].T+w[:3,3]
 v=np.column_stack([v[:,0],v[:,2],-v[:,1]])
 if not inst:v+=[835,0,1230]
 tri=np.empty(nt*3,'i');me.loop_triangles.foreach_get('vertices',tri)
 mi=np.empty(nt,'i');me.loop_triangles.foreach_get('material_index',mi)
 colors=np.array([mm.diffuse_color[:3] for mm in me.materials])
 rgb8=np.round(255*colors[mi]**(1/2.2)).astype('u1')
 def surface(mm):
  if mm.name.startswith('窗玻璃'):return 1
  if mm==slab:return 2
  if mm==tile or mm.name.startswith('色板 ac5e49'):return 3
  if mm==clad or mm==bronze:return 4
  if mm==stone:return 5
  if g in [7,12]:return 6
  if g==0 and mm.name.startswith('色板 96ad75'):return 7
  if g==0 and mm.name.startswith('色板 508b90'):return 8
  if mm.name.startswith('色板 3b5260'):return 1
  return 0
 ids=np.array([surface(mm) for mm in me.materials])
 origin=np.round((v.min(0)+v.max(0))/2,3)
 scale=min(800,int(32760/max(.1,np.max(abs(v-origin)))))
 out=np.empty(nt,dtype=[('v','<i2',(9,)),('c','u1',(3,)),('id','u1')])
 out['v']=np.rint((v[tri]-origin)*scale).reshape(-1,9)
 out['c']=rgb8;out['id']=ids[mi]
 manifest.append([nt,g,origin.tolist(),scale,inst])
 raw.extend(out.tobytes())
for g,c in enumerate(groups[:8]+[main,plaza,wings]):
 for o in c.objects:
  if o.type=='MESH':emit(o,g)
for o,mid,items in trees.values():
 emit(o,12,[[round(i.location.x+835,3),round(i.location.z,3),round(1230-i.location.y,3),round(i.scale.x,4),round(i.rotation_euler.z,4)] for i in items])
Path('cache/axis.bin').write_bytes(raw)
Path('cache/axis.json').write_text(json.dumps(manifest,separators=(',',':')))
print('AXIS',len(S.objects),len(raw)//22,sum(len(o.data.loop_triangles) for o in S.objects if o.type=='MESH'),flush=True)




