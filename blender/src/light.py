"""Produce independent campus review models. Run in a new Blender process on the spring source."""
import bpy, math, json, time, random, ast, os, struct
from pathlib import Path
from math import pi,cos,sin,atan2,hypot
import numpy as np
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
os.chdir(root)
S=bpy.context.scene
assert bpy.data.filepath.endswith('青岛农业大学-春日.blend')
original=list(S.objects)
assert len(original)>5000
src=ast.parse(Path('src/campus.py').read_text(encoding='utf-8-sig'))
src.body=[n for n in src.body if isinstance(n,(ast.ClassDef,ast.FunctionDef))]
exec(compile(src,'campus.py','exec'))
before=sum(len(o.data.loop_triangles) for o in original if o.type=='MESH' and not o.hide_render and not o.hide_viewport)
R=random.Random(1951)
D=json.loads(Path('cache/plan.json').read_text(encoding='utf-8'))
new=bpy.data.scenes.new('青农大 · 城阳两苑 | 轻量核对')
old=S
S=new
bpy.context.window.scene=S
S.unit_settings.system='METRIC'
S.render.engine='BLENDER_WORKBENCH'
S.view_settings.view_transform='Standard'
S.render.resolution_x=1600;S.render.resolution_y=1000;S.render.resolution_percentage=100
S.display.render_aa='8'
groups=[coll(n) for n in ['01  道路、水面和场地','02  中轴 · 办公楼与图书馆','03  东苑 · 教学科研','04  东苑 · 公寓及生活区','05  体育场及球场','06  虹子湖、广场与桥梁','07  西苑 · 按校图示意，立面未核实','08  树冠示意 · 可关闭','09  核对机位']]
cameras=groups[-1]
palette={}
def flat(col):
 if col not in palette:
  m=bpy.data.materials.new('色板 '+col);m.diffuse_color=rgb(col);m.roughness=.85
  palette[col]=m
 return palette[col]
def material(m):
 if m is None:return flat('e7e1d3')
 custom={'草地 · 混生':'96ad75','虹子湖 · 微波':'508b90','广场 · 花岗岩铺地':'cec4ae','象牙白 · 外墙面砖':'ede9dc','面砖 · 公寓':'e1d9c8','不上人屋面 · 防水砂浆':'b0afa6','烧结砖 · 塔楼':'ac5e49','沥青面层':'818681','桥栏 · 浅色石材':'fff7e0','校外体量 · 雾灰':'d1d1be'}
 if m.name in custom:return flat(custom[m.name])
 if m.name.startswith('中空镀膜玻璃'):return flat('3b5260')
 return flat(''.join('%02x'%min(255,round(255*x**(1/2.2))) for x in m.diffuse_color[:3]))
def setup(sh):
 sh.type='SOLID';sh.light='STUDIO';sh.color_type='MATERIAL';sh.show_specular_highlight=False;sh.show_cavity=False;sh.show_shadows=False;sh.show_object_outline=False
setup(S.display.shading)
S.world=bpy.data.worlds.new('灰白背景');S.world.color=rgb('e8e9e2')[:3]
def bring(o,g):
 me=o.data.copy()
 obj=bpy.data.objects.new(o.name+' · 轻',me);groups[g].objects.link(obj)
 obj.matrix_world=o.matrix_world.copy()
 for k in o.keys():
  if k!='_RNA_UI':obj[k]=o[k]
 cols=me.color_attributes.get('颜色')
 oldm=list(me.materials)
 ids=np.empty(len(me.polygons),np.int32);me.polygons.foreach_get('material_index',ids)
 if cols:
  vert=np.empty(len(cols.data)*4,np.float32);cols.data.foreach_get('color',vert);vert=vert.reshape((-1,4))
 me.materials.clear()
 local={}
 def slot(m):
  if m not in local:local[m]=len(local);me.materials.append(m)
  return local[m]
 table=[slot(material(m)) for m in oldm]
 if oldm:
  mats=np.take(table,ids)
  if cols:
   for p in me.polygons:
    if oldm[ids[p.index]].name=='细部 · 原色':
     c=vert[p.vertices[0],:3]
     col=''.join('%02x'%min(255,round(255*x**(1/2.2))) for x in c)
     mats[p.index]=slot(flat(col))
   me.color_attributes.remove(cols)
  me.polygons.foreach_set('material_index',np.asarray(mats,dtype=np.int32))
 if g==6:
  for i in range(len(me.materials)):me.materials[i]=flat('e7dac0' if i==0 else 'bdb5a2')
  obj['依据']='校图分区与影像屋面轮廓近似，外立面和标高未核验。'
 return obj
# Copy only the buildings, streets, structural details, and photographed landmarks.
for o in original:
 if o.type!='MESH' or o.hide_render or o.hide_viewport:continue
 n=o.name
 if n.startswith('主体 · '):
  x=o.matrix_world.translation.x+835
  g=6 if x<325 else (3 if '公寓' in n or '餐厅' in n else 2)
 elif n.startswith(('办公楼 |','图书馆 |','广场 · 旗','中央阶梯','青岛农业大学 · 校名石','虹子桥 |')):g=1
 elif n.startswith(('校区 ·','虹子湖 · 虹子河','广场铺装','东苑与西苑 · 地下','道路垫层')):g=0
 elif n.startswith(('体育场 ·','东苑球场','环形看台','文体馆','西苑 · 校图')):g=4
 elif n.startswith(('毓秀桥 |','知音广场 ·','湖畔 · 假山','虹子桥 · 白石栏','怡心亭 · 知音')):g=5
 elif n.startswith(('教学楼','生物楼','化学楼','温室','文经楼屋顶')):g=2
 elif n.startswith(('西苑 · 环阶','办公服务楼 · 入口','沿街商业楼 · 入口')):g=6
 else:continue
 obj=bring(o,g)
# Modest, flat window strips on east blocks, neutral roof outlines on west.
B=Batch()
for b in D['buildings']:
 n=b['name'];p=b['p'];h=b['level']*b['floors']+.6
 if n=='海都餐厅' and b['floors']==4:continue
 if area(p)<0:p=p[::-1]
 w=max(x for x,z in p)<325
 g=6 if w else (3 if '公寓' in n or '餐厅' in n else 2)
 if n=='美术馆':continue
 for a,d in zip(p,p[1:]+p[:1]):
  l=dist(a,d)
  if l<.3:continue
  t=atan2(d[1]-a[1],d[0]-a[0]);put=facade(B,*a,t,1)
  put(l/2,.02,l+.08,.28,h,.38,flat('ebe7d9'))
  if w or l<6:continue
  def panel(lo,hi,y1,y2,dep,col):
   B.faces([pos(a[0]+i*cos(t)+dep*sin(t),a[1]+i*sin(t)-dep*cos(t),j) for i,j in [(lo,y1),(lo,y2),(hi,y2),(hi,y1)]],[(0,1,2,3)],flat(col))
  count=max(1,round(l/(3.9 if g==3 else 4.62)))
  step=(l-.85)/count
  for j in range(b['floors']):
   y=.2+j*b['level']
   if l>12:panel(.32,l-.32,y+.46,y+b['level']-.11,.055,'c79375' if g==2 else 'd6c5ad')
   for i in range(count):
    lo=.425+i*step
    panel(lo+.15*step,lo+.85*step,y+1.03,y+b['level']-.36,.12,'455765' if i%4 else '526367')
 obj=B.end(n+' · 檐口' if w else n+' · 简化窗带示意',groups[g])
 if obj:obj['说明']='除有立面资料的地标外，简化窗带只表达楼层节奏。'
# Batch coarse 3D canopies. Discard alternate trees and all flowering rows.
for i,(x,z,size,k,t) in enumerate(D['trees']):
 if i%3 or k>9 or x<330 or z>1465 or (775<x<894 and z>1278) or hypot(x-1014,z-1006)<28:continue
 h=size*[11,10.9,13.8,10.5,11.3,8,7.3,7.7,15.9,10][k];r=h*(.21 if k==8 else .32)
 m=flat(R.choice(['537951','6e9054','779755','719359','58805d','638751']))
 v=[pos(x,z,h),pos(x,z,h*.22)]
 for z0,rad in [(.81,.77),(.51,1),(.32,.68)]:
  for j in range(6):
   a=t+j*pi/3+.8*z0;d=r*rad*R.uniform(.91,1.09)*(1.28-z0 if k==8 else 1)
   v.append(pos(x+d*cos(a),z+d*sin(a),h*(z0+R.uniform(-.05,.05))))
 fs=[(0,(j+1)%6+2,j+2) for j in range(6)]+[(1,j+14,(j+1)%6+14) for j in range(6)]
 for i in [2,8]:
  for j in range(6):
   a=i+j;b=i+(j+1)%6;fs.append((a,b,b+6,a+6))
 B.faces(v,fs,m)
 trunk=[pos(x+.17*cos(u+t),z+.17*sin(u+t),y) for y in [0,h*.41] for u in [0,2.094,4.189]]
 B.faces(trunk,[(0,1,4,3),(1,2,5,4),(2,0,3,5)],flat('6a5845'))
B.end('树冠体量 · 位置示意',groups[7])
shots=[
 ('01 两苑总图',(633,2270,1985),(633,1033,0),42,2100),
 ('02 东苑 · 南门至教学区',(986,1698,253),(837,1262,9),38,None),
 ('03 西苑 · 公寓球场及餐厅',(357,1376,422),(74,1128,0),39,610),
 ('04 虹子湖 · 北岸与教学楼',(1144,964,125),(984,1119,5),36,None),
 ('05 体育场与宿舍',(927,1041,163),(835,798,0),36,None),
 ('06 主楼与图书馆',(835,1426,22),(835,1240,28),52,None),
 ('07 西苑 · 正北平面',(95,1193,950),(95,1193,0),40,805),
 ('08 知音广场',(950,1117,68),(1000,1026,2),49,None)]
for i,(n,p,q,l,d) in enumerate(shots,1):
 c=camera(n,p,q,l)
 if d:c.data.type='ORTHO';c.data.ortho_scale=d
 mk=S.timeline_markers.new(n,frame=i);mk.camera=c
 if i==1:S.camera=c
S.frame_start=1;S.frame_end=len(shots);S.frame_set(1)
S['视觉依据']='西苑体块按校图和屋面推定，东苑窗带示意。移除春日虚构花海、水鸟、荷叶和校外远景。'
S['平面差']='16 点与同源影像对照 2.0 至 16.1 米，中位 5.4 米，不代表校区测绘误差上限。'
S.render.filepath='//light-'
for screen in bpy.data.screens:
 for a in screen.areas:
  if a.type=='VIEW_3D':
   sp=a.spaces.active;sp.camera=S.camera;sp.clip_start=.1;sp.clip_end=8000
   setup(sp.shading);sp.shading.background_type='WORLD';sp.overlay.show_overlays=False
   v=sp.region_3d;v.view_location=(-202,197,0);v.view_distance=1180;v.view_perspective='ORTHO'
   v.view_rotation=(Vector((0,1.15,-1.85))).to_track_quat('-Z','Y')
  if a.type=='IMAGE_EDITOR':a.spaces.active.image=None
  if a.type=='TEXT_EDITOR':a.spaces.active.text=None
# Only drop the old data from this background process. The source file is never written.
bpy.data.scenes.remove(old)
for im in bpy.data.images:im.use_fake_user=False
for t in list(bpy.data.texts):bpy.data.texts.remove(t)
for w in bpy.data.worlds:w.use_fake_user=False
bpy.ops.outliner.orphans_purge(do_recursive=True)
txt=bpy.data.texts.new('简版说明');txt.write(S['视觉依据']+'\n'+S['平面差']+'\n小键盘 0 切换相机，时间轴第 1 至 8 帧查看预设机位。\n平面资料 © OpenStreetMap contributors / ODbL，青岛农业大学公开校图。')
bpy.context.preferences.filepaths.save_version=0
bpy.context.view_layer.update()
bpy.ops.wm.save_as_mainfile(filepath=str(root/'青农大-轻量.blend'),compress=True)
raw=bytearray()
for g,c in enumerate(groups[:-1]):
 for o in c.objects:
  me=o.data;nt=len(me.loop_triangles)
  if not nt:continue
  v=np.empty(len(me.vertices)*3,'f');me.vertices.foreach_get('co',v)
  w=np.array(o.matrix_world);v=v.reshape(-1,3)@w[:3,:3].T+w[:3,3]
  v=np.column_stack([v[:,0]+835,v[:,2],1230-v[:,1]])
  tri=np.empty(nt*3,'i');me.loop_triangles.foreach_get('vertices',tri)
  mi=np.empty(nt,'i');me.loop_triangles.foreach_get('material_index',mi)
  colors=np.array([m.diffuse_color[:3] for m in me.materials])
  rgb8=np.round(255*colors[mi]**(1/2.2)).astype('u1')
  # Quantize relative to the campus centre, about 3 cm in plan, 5 mm vertical.
  out=np.empty(nt,dtype=[('v','<i2',(9,)),('c','u1',(3,)),('id','u1')])
  q=np.rint((v[tri]-[625,0,1000])*[36,200,36])
  assert np.max(np.abs(q))<32767,(o.name,q.min(),q.max())
  out['v']=q.reshape(-1,9);out['c']=rgb8;out['id']=g
  raw+=out.tobytes()
Path('cache/light.bin').write_bytes(raw)
print('TRIANGLES',before,len(raw)//22,'OBJECTS',len(S.objects),'TEXTURES',len(bpy.data.images),flush=True)
