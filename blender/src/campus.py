# Blender 4.5 LTS, local metres. Inputs use east / south / height.
import bpy, numpy as np, math, os, sys, json, random, time
from mathutils import Vector
from math import sin,cos,pi,sqrt,atan2,hypot
from pathlib import Path
root=Path(__file__).resolve().parents[1]
os.chdir(root)
t0=time.time()
def log(*a):print(round(time.time()-t0,1),*a,flush=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
S.name='青岛农业大学 | 城阳校区'
S.unit_settings.system='METRIC'
S.unit_settings.length_unit='METERS'
S.render.engine='CYCLES'
S.cycles.samples=24;S.cycles.use_denoising=True
S.cycles.max_bounces=5;S.cycles.diffuse_bounces=2;S.cycles.glossy_bounces=2
S.cycles.transparent_max_bounces=16
S.cycles.sample_clamp_indirect=3
S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.065
S.render.resolution_x=2400;S.render.resolution_y=1440;S.render.resolution_percentage=100
S.render.image_settings.file_format='PNG'
S.view_settings.view_transform='AgX'
S.view_settings.look='AgX - Medium High Contrast'
S.render.film_transparent=False
S.view_settings.exposure=-.23
R=random.Random(1951)
D=json.loads(Path('cache/plan.json').read_text(encoding='utf8'))
P=json.loads(Path('../src/survey.json').read_text(encoding='utf8'))['p']
def coll(name,parent=None):
 c=bpy.data.collections.new(name);(parent or S.collection).children.link(c);return c
main=coll('01  中轴 · 图书馆及办公楼');teach=coll('02  东苑 · 教学科研');east=coll('03  东苑 · 生活区');west=coll('04  西苑');ground=coll('05  道路与水体');sport=coll('06  运动场馆');garden=coll('07  桥梁与园林');forest=coll('08  乔灌木 · 链接实例');cameras=coll('09  实景机位与光照');markers=coll('10  尺度核对 · 仅视口')
def pos(x,z,h):return (x-835,1230-z,h)
def rgb(h):
 h=h.lstrip('#')
 return tuple((int(h[i:i+2],16)/255)**2.2 for i in [0,2,4])+(1,)
def make(n,col,rough=.65,metal=.0):
 m=bpy.data.materials.new(n);m.diffuse_color=rgb(col);m.use_nodes=True
 bs=m.node_tree.nodes.get('Principled BSDF')
 bs.inputs['Base Color'].default_value=m.diffuse_color;bs.inputs['Metallic'].default_value=metal;bs.inputs['Roughness'].default_value=rough
 return m
def node(m,kind,x,y):
 n=m.node_tree.nodes.new(kind);n.location=(x,y);return n
def plug(m,a,out,b,inp):m.node_tree.links.new(a.outputs[out],b.inputs[inp])
def noise(m,sc,depth,amt,cs=None):
 b=m.node_tree.nodes.get('Principled BSDF')
 p=node(m,'ShaderNodeNewGeometry',-1160,0);n=node(m,'ShaderNodeTexNoise',-890,0)
 n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=4
 plug(m,p,'Position',n,0)
 bm=node(m,'ShaderNodeBump',-260,-270)
 bm.inputs['Distance'].default_value=depth;bm.inputs['Strength'].default_value=amt
 plug(m,n,0,bm,'Height');plug(m,bm,0,b,'Normal')
 if cs:
  q=node(m,'ShaderNodeValToRGB',-500,100)
  for e,s,v in zip(q.color_ramp.elements,cs,[.18,.82]):e.position=v;e.color=rgb(s)
  plug(m,n,0,q,0);plug(m,q,0,b,'Base Color')
 return m
def masonry(n,c,c1,c2,mor,size=.24,h=.068,flat=False):
 m=make(n,c);b=m.node_tree.nodes.get('Principled BSDF')
 p=node(m,'ShaderNodeNewGeometry',-1300,60)
 t=node(m,'ShaderNodeTexBrick',-640,100)
 if not flat:
  sep=node(m,'ShaderNodeSeparateXYZ',-1120,120);add=node(m,'ShaderNodeMath',-940,270);add.operation='ADD'
  comb=node(m,'ShaderNodeCombineXYZ',-790,330)
  plug(m,p,'Position',sep,0);plug(m,sep,0,add,0);plug(m,sep,1,add,1);plug(m,add,0,comb,0);plug(m,sep,2,comb,1);plug(m,comb,0,t,0)
 else:plug(m,p,'Position',t,0);t.offset=0
 for k,cx in [('Color1',c1),('Color2',c2),('Mortar',mor)]:t.inputs[k].default_value=rgb(cx)
 for k,v in [('Scale',1),('Brick Width',size),('Row Height',h),('Mortar Size',.0028 if not flat else .006),('Mortar Smooth',.66)]:t.inputs[k].default_value=v
 plug(m,t,0,b,0)
 bump=node(m,'ShaderNodeBump',-270,-205);bump.inputs['Strength'].default_value=.34;bump.inputs['Distance'].default_value=.007
 plug(m,t,1,bump,'Height');plug(m,bump,0,b,'Normal')
 return m
wall=noise(make('象牙白 · 外墙面砖','e6e2d7'),4,.019,.17,('c8c8bf','f5f1e7'))
sill=make('白铝板','eeeeea',.36,.12)
stone=noise(make('芝麻灰 · 火烧花岗岩','ada596'),19,.012,.38,('7f796f','d5cfc1'))
rail=noise(make('桥栏 · 浅色石材','ddd9c9'),17,.005,.26,('c1bcad','fcf9f2'))
roof=noise(make('不上人屋面 · 防水砂浆','918d84'),.85,.06,.34,('777672','aaa89e'))
terracotta=masonry('烧结砖 · 塔楼','9e5246','803d34','b46854','b0a08b')
apricot=masonry('面砖 · 公寓','c19276','ad785b','d59c73','d3bb9c')
rust=make('陶板 · 浅赭石','bd7351')
metal=make('铝合金 · 氟碳深灰','4b5358',.31,.57)
steel=make('拉丝不锈钢','adb4b6',.27,.72)
bronze=make('门厅 · 棕红花岗岩','79493f',.29,.13)
gold=make('钛金字','dfad56',.28,.62)
dark=make('窗洞暗部','1d2224')
glass=[make('中空镀膜玻璃 '+str(i),c,.15,.34) for i,c in enumerate(['213442','16242b','334451','172329','45515a','202f32','52616b','34434a'])]
for m in glass:m.node_tree.nodes.get('Principled BSDF').inputs['IOR'].default_value=1.64
concrete=make('水泥 · 次结构','9e9d96')
road=noise(make('沥青面层','696d6a'),12,.025,.4,('424649','808487'))
lawn=noise(make('草地 · 混生','789044'),.24,.045,.5,('435525','a5a456'))
water=noise(make('虹子湖 · 微波','275852',.145,.27),1.2,.04,.43,('173e3d','416865'))
slab=masonry('广场 · 花岗岩铺地','c1ada1','b8aaa0','d1c4b6','827d77',1.1,.68,True)
paint=make('细部 · 原色','999999')
att=node(paint,'ShaderNodeVertexColor',-350,120);att.layer_name='颜色';plug(paint,att,0,paint.node_tree.nodes.get('Principled BSDF'),0)
def linkmesh(n,v,f,materials,ids,c,center=True):
 me=bpy.data.meshes.new(n)
 a=np.asarray(v,dtype=np.float32)
 mid=(a.max(axis=0)+a.min(axis=0))*.5 if center else np.zeros(3)
 me.from_pydata((a-mid).tolist(),[],f)
 for m in materials:me.materials.append(m)
 if len(materials)>1:me.polygons.foreach_set('material_index',np.asarray(ids,dtype=np.int32))
 me.update()
 ob=bpy.data.objects.new(n,me);ob.location=mid;c.objects.link(ob)
 return ob
class Batch:
 def __init__(self):
  self.v=[];self.f=[];self.m={};self.ids=[]
 def faces(self,v,fs,m):
  idx=len(self.v);self.v.extend(v)
  self.f.extend(tuple(idx+j for j in f) for f in fs)
  self.ids.extend([self.m.setdefault(m,len(self.m))]*len(fs))
 def solid(self,pts,y,h,m):
  n=len(pts)
  if area(pts)>0:pts=pts[::-1]
  v=[pos(x,z,H) for H in (y,y+h) for x,z in pts]
  fs=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]
  fs.extend((i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n))
  self.faces(v,fs,m)
 def box(self,x,z,w,d,y,h,m,t=0):
  u=cos(t)*w/2;v=sin(t)*w/2;s=-sin(t)*d/2;r=cos(t)*d/2
  p=[(x-u-s,z-v-r),(x-u+s,z-v+r),(x+u+s,z+v+r),(x+u-s,z+v-r)]
  self.faces([pos(x0,z0,H) for H in (y,y+h) for x0,z0 in p],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
 def cyl(self,x,z,r,y,h,m,n=12):
  self.solid([(x+r*cos(i*pi*2/n),z+r*sin(i*pi*2/n)) for i in range(n)],y,h,m)
 def end(self,n,c,bev=0):
  if not self.f:return
  o=linkmesh(n,self.v,self.f,list(self.m),self.ids,c)
  if bev:
   b=o.modifiers.new('棱边圆角','BEVEL');b.width=bev;b.segments=2;b.limit_method='ANGLE';b.harden_normals=True
  self.__init__();return o
def area(p):return sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(p,p[1:]+p[:1]))
def inside(x,z,p):
 return sum((a[1]>z)!=(b[1]>z) and x<(b[0]-a[0])*(z-a[1])/(b[1]-a[1])+a[0] for a,b in zip(p,p[1:]+p[:1]))%2!=0
def dist(a,b):return hypot(a[0]-b[0],a[1]-b[1])
B=Batch()
def xyz(a):
 a=np.array(a,dtype=np.float32).reshape(-1,3)
 return np.column_stack((a[:,0]-835,1230-a[:,2],a[:,1]))
def site():
 for g in D['terrain']:
  n=g['name'];v=xyz(g['xyz']);f=np.array(g['idx']).reshape(-1,3)
  colors=np.array(g['rgb']).reshape(-1,3)/255
  c=colors[f].mean(1)
  ids=np.zeros(len(f),dtype=int)
  dest=ground
  if n=='地台':
   n='校区 · 道路 / 绿地 / 围墙'
   ids[(c[:,1]>c[:,0]*1.22)&(c[:,1]>c[:,2]*1.35)]=1
   ids[(np.abs(c[:,0]-c[:,2])<.09)&(c[:,0]<.38)&(ids==0)]=2
  elif n=='虹子湖 · 虹子河':
   ids[(c[:,2]>c[:,0]*2)&(c[:,1]>c[:,0]*2)]=3
  elif n=='广场铺装':
   ids[(c[:,0]>.5)&(c[:,2]>.32)]=4
  elif n in ['东苑球场','体育场 · 看台','文体馆']:dest=sport
  elif n in ['生物楼 B','教学楼 · 主楼','教学楼 B','教学楼 D']:dest=teach;n+=' · 屋顶及连通'
  elif n in ['办公服务楼','沿街商业楼']:dest=west;n+=' · 入口及广场'
  else:dest=garden
  o=linkmesh(n,v,f.tolist(),[paint,lawn,road,water,slab],ids,dest)
  col=o.data.color_attributes.new(name='颜色',type='FLOAT_COLOR',domain='POINT')
  col.data.foreach_set('color',np.column_stack((colors*.85,np.ones(len(v)))).astype('f').ravel())
 B.box(650,1010,5000,4800,-.58,.36,noise(make("周边 · 淡灰绿","a2ab95"),.023,.06,.4,("858f7e","b9b9a2")))
 B.end('场地基准面 · 无城市周边',ground)
site();log('site built')
# Window modules use local tangential / outward normal offsets in the façade plane.
def facade(batch,x,z,t=0,side=-1):
 u,v=cos(t),sin(t)
 def put(a,b,w,d,y,h,m):
  batch.box(x+a*u+b*v*side,z+a*v-b*u*side,w,d,y,h,m,t)
 return put
def bay(put,a,b,y,w,h,div=2,high=False):
 put(a,b,w+.09,.105,y-.045,h+.09,metal)
 if high:
  unit=w/div
  for i in range(div):
   u=a-w*.5+(i+.5)*unit
   put(u,b+.059,unit-.046,.048,y+.02,h-.04,R.choice(glass))
   if R.random()<.33:put(u,b+.089,unit-.075,.014,y+h*.72,h*.234,R.choice([concrete,stone,roof]))
 else:
  put(a,b+.063,w-.05,.045,y+.024,h-.048,R.choice(glass))
  for i in range(1,div):put(a-w/2+i*w/div,b+.104,.047,.058,y,h,metal)
 put(a,b+.11,w,.068,y+h*.71,.055,metal)
 if high:put(a,b+.094,w+.22,.34,y-.14,.095,concrete)
def library():
 # OSM way 778030799. White tower caps end at 70 m, separate aerials above them.
 tx,tz=835.60,1225.65
 B.box(tx,tz,36.4,21.9,0,58.47,terracotta)
 B.box(tx,tz,30.8,16.9,58.44,6.11,dark)
 B.box(tx,tz,36.6,22.1,64.53,.61,terracotta)
 for s in [-1,1]:
  B.box(tx+s*17.98,tz,.43,21.9,58.4,6.7,terracotta)
  B.box(tx+s*8.65,tz,9.3,22.72,.12,69.88,wall)
  B.box(tx+s*8.65,tz,9.4,22.8,69.86,.14,sill)
 tower=B.end('办公楼 | 主体 · 白色冠顶 70 m',main,.04)
 tower['height_source']='OSM way 778030799 height=70; interpretation: parapet top, excludes lightning rods'
 tower['height_m']=70.0
 for s in [-1,1]:
  x=tx+s*8.65
  B.cyl(x,tz,.075,70,3.1,steel)
  B.box(x,tz,1.35,1.4,70,.34,concrete)
  for i in range(5):B.box(x,1237.17,1.22,.51,66.94+i*.255,.15,metal)
  B.box(x,1237.1,1.12,.56,68.15,.31,steel)
  for side in [-1,1]:
   f=facade(B,tx,tz+side*10.95,0,-side)
   for u in [s*17.03,s*13.42,s*4.05,s*.93]:f(u,.083,.13,.22,14.54,45.8,sill)
   for j in range(13):
    y=14.18+3.5*j
    for k in [-1,0,1]:
     a=s*8.65+1.96*k
     f(a,.437,.91,.113,y+.05,1.45,rust)
     bay(f,a,.475,y+1.54,.84,1.71,1,True)
    if j<12:
     for u in [s*2.25,s*15.52]:bay(f,u,.056,y+1.59,2.49,1.62,3,True)
     for a,w in [(2.03,4.05),(15.84,4.38)]:f(s*a,.145,w,.22,y+3.38,.17,sill)
   for k in range(15):f(s*8.65,.425,9.33,.032,15.3+k*3.5,.025,concrete)
  f=facade(B,tx+s*18.2,tz,pi/2,s)
  for j in range(12):
   for i in [-2,-1,0,1,2]:
    bay(f,i*4.24,.03,15.47+j*3.5,2.91,1.78,3)
   f(0,.047,22,.2,17.45+j*3.5,.155,sill)
  for u in [-10.73,-6.4,6.4,10.73]:f(u,.18,.58,.62,13,51.7,wall)
 B.end('办公楼 | 12 排横窗 · 双组三列竖窗 · 避雷针',main)
 B.box(835.14,1241.94,79.7,44.9,0,14.54,wall)
 B.box(835.14,1241.94,80.14,45.3,14.5,.27,roof)
 for i in [-1,1]:
  B.box(835+i*39.76,1242,.55,45,.0,15.4,wall)
  B.box(835,1242+i*22.37,80,.45,14.48,.97,wall)
  B.box(835+i*26,1241,12,28,14.8,.54,concrete)
  for j in range(6):
   B.box(835+i*26,1230+j*4.4,10,3.6,15.32,.28,metal)
   for k in range(6):B.box(835+i*26-4.05+k*1.62,1230+j*4.4,1.55,3.48,15.6,.038,glass[6])
  for j in range(3):
   B.box(835+i*48.7,1240.5,17.5,7.1,1.4+j*4.1,3.15,glass[1])
   B.box(835+i*48.7,1240.5,17.7,7.8,4.53+j*4.1,.49,sill)
   for k in range(10):B.box(835+i*(40.7+k*1.74),1240.5,.085,7.24,1.4+j*4.1,3.18,metal)
 B.end('图书馆 | 裙楼 · 屋顶天窗与连廊',main)
 for side in [-1,1]:
  f=facade(B,835,1242+side*22.46,0,-side)
  for s in [-1,1]:
   f(s*24,.31,31.5,.8,.35,13.95,wall)
   for k in range(5):
    x=s*(12.13+k*6.14)
    f(x,.84,5.94,.34,.56,12.65,apricot if k in (1,3) else wall)
    for j in range(3):
     y=1.2+j*4.22
     if j<2 and k<3:
      f(x,1.34,4.71,1.37,y-.43,3.9,bronze)
      f(x,1.55,4.93,1.64,y+3.04,.57,wall)
      bay(f,x,2.03,y,4.57,3,5,True)
     else:bay(f,x,1.02,y,5.69,2.98,6,True)
    if k in [0,3,4]:f(s*(9.08+k*6.14),1.03,.48,1.36,.6,13.15,wall)
   f(s*24.7,1.2,30.8,2.71,13.34,1.85,wall)
  f(0,.54,18.83,.67,0,14.95,glass[1])
  for i in range(-11,12):f(i*.827,.96,.068,.22,3.8,10.31,metal)
  for j in range(7):f(0,.96,18.68,.22,4.5+j*1.38,.085,steel)
  for i in [-3,-1,1,3]:
   f(i*3.06,1.3,.79,1.59,0,15.14,bronze)
   f(i*3.06,1.3,1.03,1.84,4.64,.24,gold)
  for i in range(-3,4):
   f(i*1.35,1.24,1.27,.19,4.54,2.39,glass[1])
   f(i*1.35-.63,1.32,.062,.21,4.54,2.43,steel)
   f(i*1.35+.49,1.5,.038,.08,5.22,.96,steel)
  f(0,1.37,18.56,.71,12.5,2,bronze)
  f(0,2.18,21.2,4.65,14.59,.74,bronze)
  f(0,2.25,21.66,4.73,15.29,.26,sill)
 B.end('图书馆 | 双层凸窗 · 幕墙与门斗',main)
 for side in [-1,1]:
  f=facade(B,835+side*40,1242,pi/2,side)
  for j in range(3):
   for k in range(-3,4):bay(f,6.1*k,.17,1+j*4.25,5.7,2.95,5)
 B.end('图书馆 | 东西侧窗带',main)
 for j in range(27):
  z=1279.4-j*.405-(j//9)*.79
  d=.405+(.79 if j%9==8 else 0)
  B.box(835,z-d/2,34.4-j*.22,d+.01,.27,.16*(j+1),stone)
  for s in [-1,1]:B.box(835+s*(17.24-j*.11),z-d/2,.77,d+.024,.22,.84+.16*(j+1),rail)
 B.box(835,1265.55,29,2.3,0,4.59,stone)
 for i in range(3):
  for s in [-1,1]:
   x=835+s*(16.7-i*1.01);z=1278.7-4.46*i
   for k in [-1,0,1]:
    B.box(x+.75*k,z,.69,.7,.49+i*1.44,.57,bronze)
    B.box(x+.75*k,z,.76,.76,1.06+i*1.44,.095,rust)
 B.end('图书馆 | 花岗石台阶与花钵',main,.018)
 fontfile=Path('C:/Windows/Fonts/STXINGKA.TTF')
 if fontfile.exists():
  f=bpy.data.curves.new('图书馆题字','FONT');f.body='图 书 馆';f.size=1.21;f.font=bpy.data.fonts.load(str(fontfile));f.extrude=.043;f.bevel_depth=.008;f.align_x='CENTER';f.align_y='CENTER'
  ob=bpy.data.objects.new('图书馆 · 门楣',f);main.objects.link(ob);ob.location=pos(835,1266.24,13.47);ob.rotation_euler[0]=pi/2;ob.data.materials.append(gold)
  bpy.context.view_layer.objects.active=ob;ob.select_set(True);bpy.ops.object.convert(target='MESH');ob.select_set(False)
library();log('library built')
def block(g):
 p=g['p'];name=g['name'];f=g['floors'];style=g['style'];level=g['level']
 if name=='海都餐厅' and f==4:return
 if area(p)<0:p.reverse()
 dorm=style==1
 westside=max(x for x,z in p)<323
 dest=west if westside else (east if dorm or sum(z for x,z in p)/len(p)<905 else teach)
 c=coll(name,dest)
 h=f*level+.6
 B.solid(p,0,h,wall if not dorm else apricot)
 B.solid(p,h,.09,roof)
 osmid=next((k for k,v in P.items() if len(k)==3 and all(q in v for q in p)),None)
 shell=B.end('主体 · '+name,c)
 shell['平面来源']='OSM way '+('778312' if osmid=='674' else '778030')+osmid if osmid else '校方平面图分区 / 公开影像目视估算'
 shell['楼高依据']='OSM building:levels × 假定层高' if osmid in ['738','741'] else '外观推定层数 × 假定层高'
 shell['主屋面标高 m']=round(h,2);shell['层高假定 m']=level
 shell['核验程度']='平面轮廓 / 未逐栋实测' if osmid else '示意布置 / 未逐栋实测'
 shell['层数参数']=f
 report.append([name,shell['平面来源'],f,level,round(h,2),shell['核验程度'],shell['楼高依据']])
 for a,b in zip(p,p[1:]+p[:1]):
  l=dist(a,b)
  if l<.1:continue
  t=atan2(b[1]-a[1],b[0]-a[0])
  put=facade(B,*a,t,1)
  put(l/2,.01,l+.22,.37,h,.78,wall)
  put(l/2,.02,l+.33,.48,h+.75,.11,sill)
  put(l/2,.14,l+.39,.61,h-.56,.46,wall)
  put(l/2,.045,l,.15,.16,.76,stone)
  if l<4:continue
  steps=max(1,round((l-1)/(3.75 if dorm else 4.55)))
  w=(l-1)/steps
  if l>15:
   for j in range(f):
    y=.46+level*j
    put(l/2,.05,l-.64,.15,y+.28,level-.49,apricot if dorm or style==3 else terracotta if style==0 else wall)
    put(l/2,.21,l,.48,y-.15,.35,wall)
  for j in range(steps):
   u=.5+w*(j+.5)
   if j%3==0:put(u-w*.5,.26,.54,.68,.39,h-.71,wall)
   for k in range(f):
    y=.65+level*k
    bay(put,u,.206,y+.85,w*(.63 if dorm else .804),level*(.53 if dorm else .585),2 if dorm else 3)
    put(u,.245,w*.83,.39,y+.724,.134,sill)
    if dorm and l>17 and (j+1)%4!=0 and k>0:
     put(u,.76,w-.22,1.32,y,.18,wall)
     put(u,1.34,w-.24,.16,y+.17,.64,wall)
     put(u,1.38,w-.18,.068,y+1.12,.062,metal)
     for du in [-.37,0,.37]:put(u+w*du,1.38,.055,.063,y+.75,.41,metal)
    elif j%4==2 and k>0:
     put(u+w*.29,.46,.84,.46,y+.14,.48,concrete)
     put(u+w*.29,.71,.68,.044,y+.22,.31,metal)
  if l>29:
   u=l*.5
   put(u,.48,4.86,.39,.34,3.25,glass[2])
   for j in range(-2,3):put(u+1.16*j,.73,.085,.17,.34,3.24,steel)
   put(u,1.55,6.3,3.78,3.57,.26,wall)
   for s in [-1,1]:put(u+s*2.83,2.52,.34,.34,.31,3.26,bronze)
   for j in range(3):put(u,1.56,6.4-.31*j,3.6-.61*j,.12+.145*j,.15,stone)
   for j in range(11,int(l)-5,34):
    if not inside(a[0]+j*cos(t)-sin(t)*5,a[1]+j*sin(t)+cos(t)*5,p):continue
    put(j,-5,5.8,5,h+.07,2.56,wall)
    put(j,-5,6.31,5.4,h+2.6,.23,concrete)
    for k in range(4):
     put(j-1.95+1.29*k,-5,1.19,3.61,h+2.84,.24,glass[4])
 B.end('窗墙 · 挑檐 · 附属设施 | '+name,c)
report=[]
for g in D['buildings']:block(g)
log('blocks',len(report))
def bridge():
 # Central crossing with a widened centre, two service strips and two flanking arches.
 y=lambda a:.44+2.21*(1-(a/17)**2)
 for i in range(68):
  a=-17+.5*i;b=a+.5
  for l,r in [(-21,-12),(-12,-5),(-5,5),(5,12),(12,21)]:
   v=[pos(834+u,1454+z,y(z)-h) for h in (0,.47) for u,z in [(l,a),(l,b),(r,b),(r,a)]]
   B.faces(v,[(0,1,2,3),(4,7,6,5),(0,4,5,1),(3,2,6,7)],slab if l==-5 else rail)
  for dx in [-21,-12,-5,5,12,21]:
   for dh,w,h in [(.02,.42,.18),(.45,.14,.15),(.92,.22,.18)]:
    v=[pos(834+dx+u,1454+z,y(z)+dh+t) for t in [0,h] for u,z in [(-w/2,a),(-w/2,b),(w/2,b),(w/2,a)]]
    B.faces(v,[(4,5,6,7),(0,1,5,4),(2,3,7,6),(0,3,2,1)],rail)
 for x in [-21,-12,-5,5,12,21]:
  for j in range(23):
   dz=-17+34*j/22
   B.box(834+x,1454+dz,.255,.26,y(dz),1.39,rail)
   B.box(834+x,1454+dz,.31,.31,y(dz)+1.37,.067,rail)
   B.box(834+x,1454+dz,.35,.35,y(dz)+.13,.14,rail)
 B.end('虹子桥 | 五道桥面与石栏',garden,.013)
bridge()
# Details at the plaza and surrounding planted strips
for side in [-1,1]:
 for j in range(6):
  x=835+side*37;z=1310+22*j
  B.cyl(x,z,.12,.38,5.3,metal)
  for dx in [-.62,0,.62]:
   B.box(x+dx*.5,z,.64,.09,5.43,.1,metal)
   B.cyl(x+dx,z,.074,5.43,.41 if dx else .94,metal)
   B.cyl(x+dx,z,.19,5.82 if dx else 6.33,.31,sill)
B.end('庭院灯 · 虹子广场',garden)
def tree_material(file,leaf=False):
 m=make(('复叶 · ' if leaf else '树皮 · ')+file.stem,'537035' if leaf else '655849')
 i=node(m,'ShaderNodeTexImage',-770,35);i.image=bpy.data.images.load(str(file),check_existing=True)
 b=m.node_tree.nodes.get('Principled BSDF')
 plug(m,i,0,b,'Base Color')
 if leaf:
  hue=node(m,'ShaderNodeHueSaturation',-460,225);hue.inputs['Saturation'].default_value=.84;hue.inputs['Value'].default_value=.89
  plug(m,i,0,hue,'Color');plug(m,hue,0,b,'Base Color')
  cmp=node(m,'ShaderNodeMath',-395,-115);cmp.operation='GREATER_THAN';cmp.inputs[1].default_value=.34
  plug(m,i,'Alpha',cmp,0);plug(m,cmp,0,b,'Alpha')
  b.inputs['Roughness'].default_value=.69;b.inputs['Specular IOR Level'].default_value=.19
  plug(m,i,0,b,'Emission Color');b.inputs['Emission Strength'].default_value=.125
 return m
def woods():
 mats={};meshes=[];path=root/'tools/package/src/lib/assets'
 for k,s in enumerate(D['species']):
  vs=[];fs=[];uvs=[];ms=[];ids=[]
  for j,g in enumerate(s['parts']):
   fn=path/('leaves/'+s['leaf']+'_color.png' if j else 'bark/'+s['bark']+'_color_1k.jpg')
   if fn not in mats:mats[fn]=tree_material(fn,j==1)
   ms.append(mats[fn])
   v=np.asarray(g['xyz'],dtype='f').reshape(-1,3)
   f=np.asarray(g['idx'],dtype='i').reshape(-1,3)
   u=np.asarray(g['uv'],dtype='f').reshape(-1,2)
   fs.extend((f+len(vs)).tolist());vs.extend(np.column_stack((v[:,0],-v[:,2],v[:,1])).tolist());uvs.extend(u.tolist());ids.extend([j]*len(f))
  v=np.asarray(vs,'f');v/=v[:,2].max()
  mesh=bpy.data.meshes.new('树型 '+str(k));mesh.from_pydata(v.tolist(),[],fs)
  for m in ms:mesh.materials.append(m)
  mesh.polygons.foreach_set('material_index',np.asarray(ids,dtype='i'))
  layer=mesh.uv_layers.new(name='叶脉映射')
  layer.data.foreach_set('uv',np.asarray(uvs,dtype='f')[np.asarray(fs).ravel()].ravel())
  mesh.update();meshes.append(mesh)
 groups=[coll(n,forest) for n in ['东苑 · 北','东苑 · 南','西苑','中轴绿化']]
 def place(x,z,r,i,t,low=False):
  name=['白蜡','栎','杨','栎','白蜡','杨','白蜡','栎','松','垂枝','灌丛','灌丛'][i]
  grp=groups[3 if low else 2 if x<330 else 0 if z<950 else 1]
  o=bpy.data.objects.new(name,meshes[i])
  o.location=pos(x,z,.33 if low else .02)
  o.rotation_euler[2]=t
  w=r*(.83 if i!=8 else .89)
  o.scale=(w,w,r);grp.objects.link(o)
  o.display_type='TEXTURED'
 for x,z,size,i,t in D['trees']:
  if z>1465 and abs(x-834)<18:continue
  if 773<x<896 and 1280<z<1439 and abs(x-834)<45:continue
  height=1.13*size*[11,10.9,13.8,10.5,11.3,8,7.3,7.7,15.9,10][i]
  place(x,z,height,i,t)
 for s in [-1,1]:
  for i in range(20):
   place(834+s*(55+R.uniform(-2,2)),1290+i*7.4,R.uniform(13.5,18.7),8 if i%3 else 1,R.uniform(0,6))
  for j in range(8):
   place(834+s*(28+j*.82),1436-j*6,12+R.random()*4,8 if j%3 else 4,R.uniform(0,6),True)
  for j in range(124):
   place(834+s*(43.6+R.uniform(-.28,.28)),1290+j*1.16,R.uniform(1.22,1.61),10+j%2,R.uniform(0,6),True)
  for j in range(84):
   place(833+s*(8.4+sin(j*.097)*2.7),1515+j*1.5,R.uniform(1.1,1.76),10+j%2,R.uniform(0,6),True)
woods();log('plantings')
exec(compile(Path('src/detail.py').read_text(encoding='utf8'),'detail.py','exec'))
S.world=bpy.data.worlds.new('日照 | 晴间多云')
w=S.world;w.use_nodes=True
env=node(w,'ShaderNodeTexEnvironment',-580,0)
env.image=bpy.data.images.load(str(root/'refs/sky.hdr'));bg=w.node_tree.nodes.get('Background')
plug(w,env,0,bg,0);bg.inputs[1].default_value=.67
lp=node(w,'ShaderNodeLightPath',-540,-430);mult=node(w,'ShaderNodeMath',-270,-290);mult.operation='MULTIPLY_ADD'
mult.inputs[1].default_value=1.35;mult.inputs[2].default_value=.47;plug(w,lp,0,mult,0);plug(w,mult,0,bg,1)
sun=bpy.data.lights.new('日光','SUN');sun.energy=5.4;sun.angle=math.radians(2.4);sun.color=(1,.89,.77)
so=bpy.data.objects.new('日光 · 西南向',sun);cameras.objects.link(so)
so.location=pos(720,1420,190);so.rotation_euler=Vector((.88,.58,-.74)).to_track_quat('-Z','Y').to_euler()
def camera(name,eye,at,lens):
 ca=bpy.data.cameras.new(name);ca.lens=lens;ca.clip_end=8000;ca.clip_start=.15;ca.display_size=3
 ob=bpy.data.objects.new(name,ca);cameras.objects.link(ob)
 ob.location=pos(*eye);ob.rotation_euler=(Vector(pos(*at))-ob.location).to_track_quat('-Z','Y').to_euler()
 return ob
cams=[
 camera('01 虹子桥 · 南向北',(834.5,1485,3.65),(835.4,1230,29),42),
 camera('02 东苑 · 虹子湖',(1153,937,92),(965,1128,21),44),
 camera('03 西苑 · 公寓与餐厅',(353,1480,263),(66,1137,0),34),
 camera('04 图书馆 · 西南角',(725,1401,53),(835,1234,32),41),
 camera('05 两苑全景',(1200,2360,1280),(675,1100,0),32),
 camera('06 体育场与公寓',(609,1108,183),(912,759,7),43),
 camera('07 南门校名石',(833,1552,3.45),(835,1231,22),45),
 camera('08 教学区 · 临湖',(971,1037,4.7),(902,1227,22),42),
 camera('09 垂直总平面',(639,1020,2450),(639,1020,0),42)]
cams[-1].data.type='ORTHO';cams[-1].data.ortho_scale=2440
for j,c in enumerate(cams):
 mk=S.timeline_markers.new(c.name,frame=j+1);mk.camera=c
S.frame_start=1;S.frame_end=len(cams);S.frame_set(1);S.camera=cams[0]
for k,a,b in [('塔楼 · 图载 70 m',(835.6,1225.65,0),(835.6,1225.65,70)),('跑道内场 · 映射长度',(838,762,0),(838,866,0))]:
 o=bpy.data.objects.new(k,None);markers.objects.link(o);o.empty_display_type='SINGLE_ARROW';o.empty_display_size=dist(a,b) or abs(b[2]-a[2]);o.location=pos(*a);o.rotation_euler=(Vector(pos(*b))-o.location).to_track_quat('Z','Y').to_euler()
markers.hide_viewport=True;markers.hide_render=True
for a in bpy.context.screen.areas:
 if a.type=='VIEW_3D':
  s=a.spaces.active;s.clip_end=8000;s.clip_start=.1;s.overlay.show_overlays=False
  s.shading.type='SOLID';s.shading.color_type='MATERIAL';s.shading.show_cavity=True
  s.region_3d.view_location=(0,0,15);s.region_3d.view_distance=260;s.region_3d.view_perspective='CAMERA'
S['数据说明']='公开参考外观复原，详见精度说明。单位米，局部坐标。OSM © contributors / ODbL.'
S['精度定义']='16 点同源影像对照平面差中位 5.4 m，范围 2.0–16.1 m。非独立地面测量。详见精度说明。'
import csv
with open('建筑依据.csv','w',encoding='utf-8-sig',newline='') as fp:
 wr=csv.writer(fp);wr.writerow(['名称','平面来源','设定层数','设定层高 m','主屋面或冠顶 m','核验程度','高度来源'])
 wr.writerow(['办公楼','OSM way 778030799','','',70,'未实测','OSM height=70，未实测'])
 wr.writerow(['图书馆裙楼','OSM way 778030800 外包范围，简化矩形',3,'',15.45,'未实测','立面照片和门厅比例推算'])
 wr.writerows(report)
for path in ['精度说明.md','tools/package/LICENSE']:
 if Path(path).exists():bpy.data.texts.load(str(root/path),internal=True)
for font in list(bpy.data.fonts):
 if font.filepath.endswith('STXINGKA.TTF'):bpy.data.fonts.remove(font)
bpy.ops.file.pack_all()
bpy.context.preferences.filepaths.save_version=0
S.render.filepath='//renders/城阳-'
bpy.ops.wm.save_as_mainfile(filepath=str(root/'青岛农业大学-城阳.blend'),compress=True)
log('saved',len(bpy.data.objects),len(bpy.data.meshes))
