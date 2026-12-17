"""Additional spring art-direction layer. Run with the existing campus Blender file open in background."""
import bpy, numpy as np, math, os, sys, json, random, time, ast, bmesh
from mathutils import Vector,Matrix
from math import sin,cos,pi,sqrt,atan2,hypot,exp
from pathlib import Path
root=Path(__file__).resolve().parents[1]
os.chdir(root)
S=bpy.context.scene
R=random.Random(412)
U=R.uniform
tau=pi*2
t0=time.time()
# Share geometry routines without executing the generator or clearing the source.
module=ast.parse(Path('src/campus.py').read_text(encoding='utf-8'))
module.body=[n for n in module.body if isinstance(n,(ast.FunctionDef,ast.ClassDef))]
exec(compile(module,'campus.py','exec'))
assert S.camera and '城阳' in S.name
art=coll('12  春日 · 写实取景')
trees=coll('海棠、连翘与垂柳',art)
paths=coll('毓秀桥 · 拱券与栏杆',art)
pond=coll('荷塘与涟漪',art)
birds=coll('水鸟 · 参考图意象，可隐藏',art)
cameras=coll('春日机位',art)
B=Batch()
V=Vector
up=V((0,0,1))
def place(mesh,name,pt,c,sc=1,rot=0):
 o=bpy.data.objects.new(name,mesh);o.location=pt;o.rotation_euler[2]=rot
 o.scale=(sc,sc,sc) if isinstance(sc,(float,int)) else sc
 c.objects.link(o)
 return o
def template(n):
 obj=B.end(n,art)
 data=obj.data;data.transform(Matrix.Translation(obj.location))
 bpy.data.objects.remove(obj,do_unlink=True)
 return data
def thin(m,amt=.08):
 bs=m.node_tree.nodes.get('Principled BSDF');bs.inputs['Emission Color'].default_value=m.diffuse_color;bs.inputs['Emission Strength'].default_value=amt
 return m
def tube(pts,radii,mat,N=7):
 pts=[V(p) for p in pts];vs=[];fs=[]
 if isinstance(radii,(float,int)):radii=[radii]*len(pts)
 prev=None
 for i,(p,r) in enumerate(zip(pts,radii)):
  tangent=(pts[min(len(pts)-1,i+1)]-pts[max(0,i-1)]).normalized()
  if prev is None:prev=tangent.orthogonal().normalized()
  a=(prev-prev.dot(tangent)*tangent).normalized()
  b=tangent.cross(a);prev=a
  for j in range(N):
   t=tau*j/N;vs.append(p+float(r)*(cos(t)*a+sin(t)*b))
   k=i*N+j;l=i*N+(j+1)%N
   if i:fs.append((k-N,l-N,l,k))
 fs+=[tuple(range(N-1,-1,-1)),tuple(range(len(vs)-N,len(vs)))]
 B.faces(vs,fs,mat)
def ball(c,r,m,n=10,rows=6,tilt=0):
 c=V(c);a,b,d=r;vs=[];fs=[]
 for i in range(rows+1):
  t=pi*(i/rows-.5)
  for j in range(n):
   u=tau*j/n;x=cos(u)*cos(t)*a;z=sin(t)*d
   vs.append(c+V((x*cos(tilt)-z*sin(tilt),sin(u)*cos(t)*b,x*sin(tilt)+z*cos(tilt))))
   k=i*n+j;l=i*n+(j+1)%n
   if i:fs.append((k-n,l-n,l,k))
 B.faces(vs,fs,m)
def petal(p,d,side,lift,m):
 p=V(p);d=V(d);side=V(side)
 q=p+d*.57+up*lift*.24
 B.faces([p,q+side,q+up*(lift*.11),q-side,p+d+up*lift,p+d*.89+side*.68+up*lift*.74,p+d*.89-side*.68+up*lift*.74],[(0,2,1),(0,3,2),(1,2,4,5),(2,3,6,4)],m)
def smooth(o):
 o.data.polygons.foreach_set('use_smooth',np.ones(len(o.data.polygons),dtype=bool))
 return o
def hide(o):
 o.hide_render=True;o.hide_viewport=True
def curve_mesh(p,mat,r=.014):
 tube(p,r,mat,5)
def rgb_list(name,colors):return [thin(make(name+' '+str(i),c),.10) for i,c in enumerate(colors)]
pink=rgb_list('海棠花瓣',['ae324f','d9607e','f18ba4','ffb5bf','ffd8d3'])
white=rgb_list('樱花',['d47492','efa7bb','ffdde3','fff6f1','facace'])
yellow=rgb_list('连翘',['ab6b22','f4bf4f','edb228','f8d16c','fdd787'])
leaf=rgb_list('鲜叶',['26482a','46742a','769232','8eac45','415b24'])
wood=noise(make('海棠树皮','48352a'),11,.018,.45,('211815','835939'))
# A full branched floral tree. Mesh leaves and inflorescences are shared across planted specimens.
def blossom(kind,palette,seed):
 rng=random.Random(seed);u=rng.uniform
 for i in range(7):
  a=2.4*i
  tube([(0,0,.38),(.21*cos(a),.21*sin(a),.16),(.62*cos(a),.62*sin(a),.01)],[.14,.089,.012],wood)
 p0=V((0,0,0));p1=V((.07,.03,.79));p2=V((-.12,.08,1.52));p3=V((0,.04,2.09))
 tube([p0,p1,p2,p3],[.21,.158,.13,.083],wood,10)
 def sprig(q,d,fat,lvl):
  lateral=V((-d.y,d.x,0)).normalized()
  mid=q+d*.49+lateral*u(-.12,.12)-up*.055
  end=q+d+up*u(-.1,.11)
  tube([q,mid,end],[fat,fat*.69,fat*.24],wood,5 if lvl else 8)
  if lvl<3:
   for j in range(4 if lvl==0 else 3):
    k=u(.38,.58) if j==0 else u(.66,1.)
    angle=atan2(d.y,d.x)+u(.36,1.55)*(-1)**j if j<2 else atan2(d.y,d.x)+u(-.61,.61)
    reach=d.length*u(.40,.68)
    v=V((cos(angle)*reach,sin(angle)*reach,reach*u(.1,.96)))
    if j==3:v*=.8
    sprig(q.lerp(mid,2*k) if k<.5 else mid.lerp(end,2*k-1),v,fat*.49,lvl+1)
  else:
   for j in range(6):
    angle=u(0,tau);rr=u(.09,.36);v=V((rr*cos(angle),rr*sin(angle),u(-.16,.32)))
    a=mid.lerp(end,u(-.33,1.2));b=a+v
    tube([a,b],[.007,.002],wood,3)
    for g in range(6):
     center=a.lerp(b,u(.33,1.12))+V((u(-.078,.078),u(-.078,.078),u(-.042,.073)))
     r=u(.041,.089) if kind!=2 else u(.032,.074)
     m=rng.choice(palette if g>0 else leaf)
     t=u(0,6.28)
     # Five overlapping petals with a shaded centre and varied tilt.
     normal=V((u(-1,1),u(-1,1),u(-.58,1))).normalized()
     vx=normal.orthogonal().normalized();vy=normal.cross(vx)
     pts=[center]
     for l in range(10):
      w=t+l*pi/5
      pts.append(center+r*((1 if l%2 else .53)*(cos(w)*vx+sin(w)*vy)+(.4 if l%2 else .17)*normal))
     B.faces(pts,[(0,2*k+1,2*k+2,2*k+3 if k<4 else 1) for k in range(5)],m)
 for j in range(10):
  t=2.399*j+u(-.27,.27);a=u(1.27,2.13)
  start=p1.lerp(p2,u(.49,.94)) if j<4 else p2.lerp(p3,u(.1,.97))
  sprig(start,V((a*cos(t),a*sin(t),u(.67,1.22) if j<5 else u(1.22,2.3))),u(.071,.114),0)
 return template(['垂丝海棠','浅樱','金色花木'][kind])
spec=[blossom(i,p,160+i) for i,p in enumerate([pink,white,yellow])]
def flower(x,z,i,s,h=.06):
 return place(spec[i],['海棠','浅樱','金色花木'][i],pos(x,z,h),trees,(s,s,s*U(.88,1.16)),U(0,tau))
for s in [-1,1]:
 for j in range(16):
  z=1299+j*8.95
  x=834.5+s*(31.4+U(-1.8,1.8))
  flower(x,z,0 if j%3 else 1,U(1.32,1.88),.37)
  flower(834+s*(21.6+U(-.7,.7)),z+2.9,2,U(.95,1.24),.43)
  for d in [21.6,31.4]:
   B.box(834.25+s*d,z,4.61,8.97,.35,.21,bpy.data.materials['芝麻灰 · 火烧花岗岩'])
   B.box(834.25+s*d,z,4.18,8.96,.56,.04,bpy.data.materials['草地 · 混生'])
 for j in range(9):flower(833+s*(18.2+U(-1,1)),1486+8.3*j,j%2,U(1.09,1.46))
B.end('中轴 · 春日花池示意',trees)
for x,z,i,s in [(1051,1155,0,1.44),(1043,1152,1,1.54),(1036,1151,0,1.17),(1073,1124,1,1.27),(1069,1116,0,1.44),(1067,1106,0,1.65),(1093,1135,1,1.6),(1086,1136,2,1.33),(1017,1151,1,1.53),(1025,1151,0,1.5),(974,1025,0,1.46),(1026,1044,1,1.24),(1052,1036,2,1.45)]:
 flower(x,z,i,s)
log('bloom',len(spec[0].polygons))
# The reference shows an opening cut in solid stone, a flight of steps and a cut-stone outer arch.
for obj in list(S.objects):
 if obj.name.startswith('虹子桥 · 白石栏'):
  bm=bmesh.new();bm.from_mesh(obj.data)
  bmesh.ops.delete(bm,geom=[v for v in bm.verts if (obj.matrix_world@v.co).x>110],context='VERTS')
  bm.to_mesh(obj.data);bm.free()
archmat=[noise(make('拱券 · 砂岩 '+str(i),h),23,.032,.36) for i,h in enumerate(['b69772','d0b18e','b89a7c','d2b28d','ac8c69'])]
stone=noise(make('拱桥 · 花岗石','baa588'),6,.036,.38,('a18b70','ead4af'))
ivory=bpy.data.materials['桥栏 · 浅色石材']
theta=.60
def ap(u,v,h):return V(pos(1060+cos(theta)*u-sin(theta)*v,1141+sin(theta)*u+cos(theta)*v,h))
def top(v):return .65+5.53*(cos(v*pi/34)**2)
def intrados(v):return .21+sqrt(max(0,4.89**2-v*v)) if abs(v)<4.89 else .1
def panel(p,y0,y1,m):
 vs=[ap(y,v,h) for y in (y0,y1) for v,h in p]
 B.faces(vs,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],m)
for j in range(170):
 a=j*.2-17;b=a+.2
 panel([(a,intrados(a)),(b,intrados(b)),(b,top(b)),(a,top(a))],-2.45,2.45,stone)
for j in range(85):
 a=j*.4-17;b=a+.4
 panel([(a,top(a)-.1),(b,top(b)-.1),(b,max(top(a),top(b))+.055),(a,max(top(a),top(b))+.055)],-2.54,2.54,R.choice(archmat))
for sign in [-1,1]:
 for j in range(37):
  p=[]
  for r,k in [(4.8,j+.03),(4.8,j+.97),(5.46,j+.97),(5.46,j+.03)]:
   t=pi*k/37;p.append((r*cos(t),.21+r*sin(t)))
  panel(p,2.43*sign,2.58*sign,R.choice(archmat))
 for j in range(27):
  v=-17+j*(34/26);x,y,z=ap(2.29*sign,v,top(v))
  B.box(x+835,1230-y,.27,.27,z-.12,1.36,ivory,theta)
  B.box(x+835,1230-y,.34,.34,z+1.14,.12,ivory,theta)
  ball((x,y,z+1.34),(.14,.14,.15),ivory)
 for j in range(68):
  a=j*.5-17;b=a+.5
  for dh,thick in [(.07,.27),(.51,.115),(.94,.16)]:
   panel([(a,top(a)+dh),(b,top(b)+dh),(b,top(b)+dh+thick),(a,top(a)+dh+thick)],2.18*sign,2.4*sign,ivory)
B.end('毓秀桥 | 圆拱、分块拱石与石栏',paths,.015)
def willow():
 trunk=[V(p) for p in [(0,0,0),(.16,0,1.2),(-.14,-.24,2.7),(-.35,0,4.45)]]
 tube(trunk,[.34,.28,.245,.11],wood,10)
 for i in range(22):
  t=i*2.399;d=V((cos(t),sin(t),0))
  p=trunk[2].lerp(trunk[3],U(0,1))
  end=p+d*U(2.05,4.67)+up*U(1.24,4.52)
  tube([p,p.lerp(end,.53)+up*.76,end],[.14,.084,.032],wood,7)
  for j in range(16):
   q=end+V((U(-1.43,1.43),U(-1.32,1.32),U(-.62,.72)))
   tube([end,q],[.016,.008],wood,4)
   l=U(.8,4.61);a=U(0,tau)
   def at(t):return q+V((sin(a+4*t)*.14+t*.36,cos(3*t+a)*.16,-l*t))
   tube([at(k/7) for k in range(8)],.007,leaf[0],3)
   for k in range(int(13*l)):
    f=U(0,1);b=U(0,tau);petal(at(f),V((.108*cos(b),.108*sin(b),-.205)),V((-.029*sin(b),.029*cos(b),0)),-.014,R.choice(leaf))
 return template('垂柳 · 枝条')
will=willow()
for x,z,s in [(1070,1120,1.53),(1067,1112,1.78),(1068,1094,1.28),(1040,1152,1.35),(1026,1151,1.03),(1004,1151,1.55),(979,1029,1.3),(1059,1040,1.64),(955,1044,1.54),(983,1151,1.44)]:
 place(will,'临水垂柳',pos(x,z,.12),trees,s,U(0,6))
log('willows')
if Path('src/waterlife.py').exists():exec(compile(Path('src/waterlife.py').read_text(encoding='utf-8-sig'),'waterlife.py','exec'))
exec(compile(Path('src/districts.py').read_text(encoding='utf-8-sig'),'districts.py','exec'))
for font in list(bpy.data.fonts):
 if font.filepath.lower().endswith('msyhbd.ttc') and not font.users:bpy.data.fonts.remove(font)
sun=bpy.data.lights['日光'];sun.energy=6.3;sun.color=(1,.827,.645);sun.angle=.032
bpy.data.objects['日光 · 西南向'].rotation_euler=V((.92,.54,-.63)).to_track_quat('-Z','Y').to_euler()
S.view_settings.exposure=-.24
shots=[
 ('10 图书馆 · 春日中轴',(835,1406,19),(835,1240,23),49),
 ('11 海棠 · 西南侧',(783,1410,23),(835,1240,22),47),
 ('12 毓秀桥 · 水中月',(1019,1113,1.47),(1060,1141,2.53),46),
 ('13 柳岸 · 桥上春色',(1035,1115,29),(1057,1137,1),36),
 ('14 南门 · 校名石',(833,1552,3.45),(835,1231,22),45),
 ('15 浮光 · 两只黑天鹅',(1042.6,1125.9,1.32),(1043,1131,.64),65),
 ('16 涟漪 · 黑天鹅',(1041.88,1128.41,.93),(1043.2,1131,.727),79),
 ('17 西苑 · 公寓与庭院',(82,1161,93),(-6,1092,6),41),
 ('18 西苑 · 餐厅与西苑路',(64,1065,6),(82,1044,6.08),31),
 ('19 体育场 · 南看台',(839,1041,60),(838,813,2),51),
 ('20 文经楼 · 美术馆',(1202,1207,9),(1256,1274,9),44),
 ('21 知音广场与怡心亭',(958,1094,49),(1001,1023,1),34),
 ('22 虹子湖 · 教学区',(1011,1060,6),(929,1215,18),31),
 ('23 图书馆 · 正立面核对',(835,1289,1.72),(835,1236,22),17),
 ('24 东苑 · 教学楼组团',(1142,1452,138),(982,1252,2),36),
 ('25 西苑 · 下沉广场',(147,1213,61),(77,1132,2),46),
 ('26 东苑 · 学生公寓',(943,917,119),(1090,765,1),34),
 ('27 西苑 · 正北总图',(97,1192,815),(97,1192,0),47),
 ('28 城阳 · 东西两苑',(623,2091,1844),(623,1045,0),40),
 ('29 虹子河 · 化学楼',(537,1487,30),(465,1414,8),38),
 ('30 西苑路 · 公寓楼下',(40,1146,2.1),(22,1101,7),37)]
for j,(name,eye,aim,lens) in enumerate(shots):
 o=camera(name,eye,aim,lens);mk=S.timeline_markers.new(name,frame=10+j);mk.camera=o
 if j==18:o.data.type='ORTHO';o.data.ortho_scale=1610
 if j==17:o.data.type='ORTHO';o.data.ortho_scale=490
 if j in (5,6):
  d=o.data.dof;d.use_dof=True;d.aperture_fstop=3.8 if j==5 else 3.2;d.focus_distance=(V(eye)-V(aim)).length
S.frame_end=9+len(shots);S.frame_set(12);S.camera=bpy.data.objects[shots[2][0]]
S.render.resolution_x=S.render.resolution_y=1280
S.render.filepath='//spring/frame-'
for area3 in bpy.context.screen.areas:
 if area3.type=='VIEW_3D':
  space=area3.spaces.active;space.region_3d.view_camera_zoom=6;space.shading.show_cavity=False;space.overlay.show_overlays=False
S.render.image_settings.file_format='PNG'
S['校区说明']='东苑与西苑 · 公开资料复原。23 为馆前核对，27 西苑正北，28 两苑全景。高差、材质和园林非实测。'
S['春日说明']='10–30 帧为艺术取景，花木、荷叶和水鸟为配景。毓秀桥尺寸依外观推演。'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(root/'青岛农业大学-春日.blend'),compress=True)
log('saved')
