"""Rebuild two districts using the existing axis generator. No writes to earlier outputs."""
from pathlib import Path
base=Path(__file__).resolve().parents[1]
src=(base/'src/axis.py').read_text(encoding='utf-8-sig')
def run(text):
 exec(compile(text,'src/axis.py','exec'),globals())
run(src[:src.index('def tree(kind,')])
bpy.context.preferences.filepaths.save_version=0
S.name='青农大 · 城阳两苑细化'
westA=coll('14  西苑 · 屋顶排架和内院')
westB=coll('15  西苑 · 窗墙推演（可隐藏）')
westC=coll('16  场地 · 路缘和树池示意')
def westEnd(n,co=westA):
 ob=B.end(n,co)
 if ob:ob['依据']='平面及屋顶排布参考校图与 Esri 影像，标高、门窗与构造未实测。'
def quad(x,z,w,d,h,c):
 B.faces([pos(x+u*w,z+v*d,h) for u,v in [(-.5,-.5),(-.5,.5),(.5,.5),(.5,-.5)]],[(0,1,2,3)],m(c))
def glaz(x,z,w,d,y,h,c):B.box(x,z,w,d,y,h,m(c))
# Separate roof elements from the speculative vertical elevations.
for b in D['buildings']:
 if max(x for x,z in b['p'])>=325:continue
 p=b['p'];n=b['name'];F=b['floors'];level=b['level'];H=F*level+.6
 if area(p)<0:p=p[::-1]
 dorm='公寓' in n;hall='餐厅' in n
 for a,e in zip(p,p[1:]+p[:1]):
  L=dist(a,e)
  if L<2:continue
  t=atan2(e[1]-a[1],e[0]-a[0]);u,v=cos(t),sin(t)
  put=facade(B,*a,t,1)
  def sheet(x,y,w,h,offset,c):
   pts=[pos(a[0]+i*u+offset*v,a[1]+i*v-offset*u,j) for i,j in [(x-w/2,y),(x+w/2,y),(x+w/2,y+h),(x-w/2,y+h)]]
   B.faces(pts,[(0,1,2,3)],m(c))
  put(L/2,.045,L,.25,.11,.72,stone)
  put(L/2,.012,L+.12,.46,H+.36,.16,m('eee8dc'))
  put(L/2,.055,L,.43,H-.44,.31,clad)
  if L<5:continue
  N=max(1,round((L-1)/(3.65 if dorm else 4.15)));w=(L-1)/N
  entry=(hall and u<-.9) or (dorm and L>44 and u<-.9) or (not dorm and not hall and L>30 and u<-.5)
  span=4 if hall else 2
  mid=N//2
  for f0 in range(F):
   Y=.53+level*f0
   sheet(L/2,Y+.19,L-.24,level-.45,.043,'dbcfba' if dorm else 'd4c3b1')
   put(L/2,.12,L,.31,Y-.11,.31,clad)
   for j in range(N):
    x=.5+w*(j+.5)
    if entry and mid-span//2<=j<mid+span//2:continue
    ww=w*(.65 if dorm else .78);hh=level*.55
    sheet(x,Y+.87,ww+.15,hh+.17,.09,'574e46')
    sheet(x,Y+.94,ww,hh,.137,pane())
    sheet(x,Y+.95+.72*hh,ww,.25*hh,.168,R.choice(blinds) if R.random()<.29 else pane())
    sheet(x,Y+.92+.71*hh,ww,.075,.212,edge)
    for k in [-1,1]:sheet(x+k*ww/6,Y+.95,.063,hh,.219,'cac5b8')
    put(x,.21,ww+.34,.37,Y+.76,.125,m('e8e3da'))
    if j%4==0 and not f0:put(x-.5*w,.11,.36,.47,.51,H-.88,clad)
    if dorm and j%4==1 and f0>0 and abs(u)>.9:
     put(x+w*.425,.33,.69,.51,Y+.39,.47,m('b8b6a9'))
     for k in range(3):sheet(x+w*.425,Y+.5+k*.1,.58,.04,.61,'6a7070')
  if entry:
   x=.5+w*mid;W=span*w
   put(x,.24,W,.53,.41,H-.41,bronze if hall else clad)
   for k in range(F):
    y=.55+level*k
    put(x,.61,W*.81,.26,y,level-.46,pane())
    for j in range(1,span*3):put(x+W*.81*(j/(span*3)-.5),.785,.082,.128,y,level-.39,m(edge))
    for h in [.08,level*.67,level-.45]:put(x,.79,W*.83,.1,y+h,.08,m(edge))
   put(x,1.85,W+.35,3.91,level-.22,.42,clad)
   put(x,3.81,W+.34,.15,level-.21,.55,m('9e6752'))
   for k in range(4):put(x,2.2,W+.67-k*.17,4.57-k*.65,.22+k*.105,.118,stone)
   for k in [-1,1]:put(x+k*(W/2-.34),3.2,.39,.46,.42,level-.59,clad)
 westEnd(n+' · 示意幕墙与分格窗',westB)
 # The continuous dark strips can be read on the overhead image, function unknown.
 if dorm or hall:
  if hall:rows=[(55,107,997.3)]
  else:rows=[(min(a[0],e[0])+.85,max(a[0],e[0])-.75,a[1]+1.09) for a,e in zip(p,p[1:]+p[:1]) if e[0]-a[0]>38]
  for x0,x1,z in rows:
   M=round((x1-x0)/1.84);w=(x1-x0)/M
   for j in range(M):
    x=x0+w*(j+.5)
    for d in [0,1]:
     zz=z+d*1.63
     coords=[pos(x+i*w,zz+l,H+.61-l*.19) for i,l in [(-.47,-.775),(-.47,.775),(.47,.775),(.47,-.775)]]
     B.faces(coords,[(0,1,2,3)],m(R.choice(['435568','394a57','405363'])))
     if j%3==0:B.box(x,zz,.083,1.61,H+.125,.338,m(steel))
    for d in [-.81,.81,2.44]:B.box(x,z+d,w,.062,H+(.73 if d<1 else .44),.077,m('aaada6'))
   for xx in (x0+2.5,x1-2.6):
    B.box(xx,z+6.8,3.2,4.6,H+.08,1.36,clad)
    B.box(xx,z+6.8,3.44,4.88,H+1.44,.17,m(edge))
    for k in range(3):B.box(xx,z+9.14,1.6,.12,H+.63+k*.19,.094,m(sash))
  for a,e in zip(p,p[1:]+p[:1]):
   if e[0]-a[0]>26:
    for j in range(1,int((e[0]-a[0])/6.2)):
     B.box(a[0]+j*6.2,a[1]+7.4,.07,12.95,H+.096,.04,m('847f77'))
  westEnd(n+' · 屋面排架与接缝')
# Inner courtyards, paths and curb edges left separate from the structural walls.
for x,z,w,d in [(1,1021,60,24),(1,1102,60,26),(3,1220,64,24),(81,1054,62,20),(80,1115,52,20)]:
 B.box(x,z,w,d,.24,.13,slab)
 for s in (-1,1):
  for k in range(2):
   u=x+(k-.5)*w*.433;v=z+s*6.2
   B.box(u,v,w*.33,4.47,.37,.21,stone)
   B.box(u,v,w*.33-.46,4.01,.58,.068,m('68804e'))
   for j in range(2):
    B.box(u+(j-.5)*9,v-s*2.61,3.3,.44,.711,.094,m('896546'))
    for l in (-1,1):B.box(u+(j-.5)*9+l*1.24,v-s*2.61,.15,.37,.37,.34,m('545c60'))
 westEnd('内院 · 透水铺面与树池 '+str(z),westC)
for x in [37.7,49.6,116.5]:
 for z in range(997,1189,13):
  if x==37.7 and z>1165:continue
  B.cyl(x,z,.14,.29,.55,stone,8);B.cyl(x,z,.071,.77,5.64,m('424a45'),8)
  B.box(x,z,.28,.28,6.4,.51,m('ffedcc'));B.box(x,z,.5,.5,6.91,.085,m('424a45'))
for z in [1059,1148,1182]:
 for i in range(9):B.box(42.5,z+i*.74,7.21,.36,.36,.025,m('dfdcd5'))
westEnd('西苑 · 路灯和路面标线示意',westC)
# Keep all uncertain details separately switchable.
for ob in groups[6].objects:
 if '主体' in ob.name:
  for j,ma in enumerate(ob.data.materials):ob.data.materials[j]=m('e6dbc9' if j==0 else '9a958b')
clad.node_tree.nodes.get('Brick Texture').offset=0
# Finer pedestrian-scale features in the east
for s in [-1,1]:
 for j in range(6):
  x=s*(19.55+j*4.2)
  for k in range(10):
   box(x,1301.12+k*.083,2.25,.045,.451,.035,'575655')
 for j in range(13):
  z=1306+j*9.87
  box(s*56.65,z,.67,1.22,.448,.034,'666360')
  for a in range(8):box(s*56.65,z-.49+a*.139,.51,.069,.482,.016,'343536')
 for k in range(3):
  for i in range(6):
   x=s*(14.67+k*6.09)
   box(x,1265.96,.059,1.01,1.03+i*1.17,.047,sash)
 for k in range(4):box(s*(3.076+k*.172),1265.55,.078,.21,6.56,5.93,'8e7c63')
 for j in range(3):
  x=s*(12.52+j*6.09)
  for i in [-1,1]:
   box(x+i*2.41,1266.46,.066,.16,1.02,7.49,'a88876')
  for h in [4.89,9.12]:
   for i in range(-3,4):box(x+i*.627,1266.831,.019,.043,h-.7,.63,'b9ae9e')
 for k in range(12):
  y=15.72+k*3.5
  for u in [2.25,15.52]:
   x=.6+s*u
   for w in [-1,1]:
    box(x+w*1.39,1236.76,.21,.79,y-.12,1.91,tile)
   box(x,1237.19,2.8,.49,y-.123,.094,stone)
   box(x,1237.24,2.83,.38,y+1.735,.08,edge)
 for j in range(13):
  for u in [-1.96,0,1.96]:
   x=.6+s*8.65+u
   box(x,1237.54,.914,.23,15.61+3.5*j,.093,edge)
   box(x,1237.478,.041,.104,15.72+3.5*j,1.69,sash)
for j in [-6,-4,-2,0,2,4,6]:
 box(j*.95,1269.22,.024,.027,14.69,.68,'8f8c85')
 for x in [-.081,.081]:
  for h in [14.79,15.24]:box(j*.95+x,1269.222,.032,.053,h,.032,'605f5e')
for j in range(3,16):
 x=(j-9)*.96
 box(x,1265.35,.91,.051,4.7,.164,'5c5f5b')
 if abs(j)<7:
  for k in range(5):box(x-.21+.105*k,1265.331,.066,.026,5.144,.025,'f4d5bd')
end('南立面 · 侧框、金属压条与踢脚')
# Improve the library stair risers. Eliminate longitudinal projection seams.
for mat0 in glasses:
 bs=mat0.node_tree.nodes.get('Principled BSDF')
 bs.inputs['Roughness'].default_value=.115
 bs.inputs['Metallic'].default_value=.46
 bs.inputs['Coat Weight'].default_value=.45
 bs.inputs['Coat Roughness'].default_value=.08
for ma in blinds:
 bs=ma.node_tree.nodes.get('Principled BSDF');bs.inputs['Coat Weight'].default_value=.27
 bs.inputs['Coat Roughness'].default_value=.15
def texture(file):
 im=bpy.data.images.load(str(root/file),check_existing=True)
 if not im.packed_file:im.pack()
 return im
def patina(ma,im,factor,amt):
 nt=ma.node_tree;bs=nt.nodes.get('Principled BSDF')
 tex=node(ma,'ShaderNodeTexImage',-480,-650);tex.image=im;tex.projection='BOX';tex.projection_blend=.15
 uv=node(ma,'ShaderNodeNewGeometry',-994,-650);scale=node(ma,'ShaderNodeVectorMath',-750,-650)
 scale.operation='SCALE';scale.inputs['Scale'].default_value=factor
 plug(ma,uv,'Position',scale,0);plug(ma,scale,0,tex,0)
 mix=node(ma,'ShaderNodeMixRGB',-240,332);mix.blend_type='OVERLAY';mix.inputs[0].default_value=amt
 slot=bs.inputs['Base Color']
 if slot.links:nt.links.new(slot.links[0].from_socket,mix.inputs[1])
 else:mix.inputs[1].default_value=ma.diffuse_color
 nt.links.new(tex.outputs[0],mix.inputs[2]);nt.links.new(mix.outputs[0],slot)
fine=texture('refs/granular_concrete.jpg');wear=texture('refs/concrete_floor_02.jpg')
for ma,fac,amt in [(stone,.44,.34),(slab,.125,.22),(clad,.39,.095),(bronze,.67,.13),(tile,.59,.16)]:
 patina(ma,fine,fac,amt);patina(ma,wear,fac*.25,amt*.67)
for obj in groups[0].objects:
 for j,ma in enumerate(obj.data.materials):
  if ma.name.startswith('色板 818681'):
   road=m('777772');patina(road,texture('refs/aerial_asphalt_01.jpg'),.045,.46);obj.data.materials[j]=road
  if ma.name.startswith('色板 508b90'):
   water=noise(make('虹子湖 · 反光水面','336769',.17,.37),1.1,.18,.21,('234946','487575'));obj.data.materials[j]=water

# Branch clusters have individual cutouts. Geometry is linked for repeated tree instances.
leafmat={}
for typ,col in [('pine','35572e'),('oak','5d7a33')]:
 ma=make('复叶 · '+typ,col,.72);leafmat[typ]=ma
 tx=node(ma,'ShaderNodeTexImage',-670,200);tx.image=texture('tools/package/src/lib/assets/leaves/'+typ+'_color.png')
 thresh=node(ma,'ShaderNodeMath',-380,-110);thresh.operation='GREATER_THAN';thresh.inputs[1].default_value=.42
 tint=node(ma,'ShaderNodeMixRGB',-310,270);tint.blend_type='MULTIPLY';tint.inputs[0].default_value=1.
 tint.inputs[2].default_value=(.36,.57,.57,1.) if typ=='pine' else (.82,.9,.64,1.)
 bs=ma.node_tree.nodes.get('Principled BSDF')
 plug(ma,tx,0,tint,1);plug(ma,tint,0,bs,0);plug(ma,tx,1,thresh,0);plug(ma,thresh,0,bs,'Alpha')
 bs.inputs['Specular IOR Level'].default_value=.12
 ma.use_transparency_overlap=False
def card(a,b,width,twist,ma):
 axis=(b-a).normalized()
 p=axis.cross(Vector((0,0,1)))
 if p.length<.0001:p=axis.orthogonal()
 p.normalize();q=axis.cross(p)
 side=(p*cos(twist)+q*sin(twist))*width*.5
 B.faces([a-side,a+side,b+side,b-side],[(0,1,2,3)],ma)
def sprig(rng,x,z,y,t,length,rise,w,ma):
 start=Vector(pos(835+x,z,y))
 end=start+Vector((cos(t)*length,-sin(t)*length,rise))
 v=rng.uniform(-1.37,1.37)
 card(start,end,w,v,ma)
 if rng.random()<.57:card(start,end,w,v+pi*.5,ma)
def tree(kind,x,z,height):
 global B
 key=kind*3+R.randrange(3)
 if key not in trees:
  previous=B;B=Batch()
  rng=random.Random(1773+key)
  branch(0,0,0,0,0,9.82 if kind in (1,2) else 6.64,.172)
  sprays=[]
  if kind==4:
   for j in range(7):
    a=j*2.4;r=rng.uniform(1.75,3.25) if j<5 else 1.15
    y=rng.uniform(4.,5.4) if j<5 else 7.27
    X=r*cos(a);Z=r*sin(a)
    branch(0,0,3.1,X,Z,y,.089)
    for l in range(8):
     t=l*2.4;w=rng.uniform(2.6,3.55)
     sprays.append((X,Z,y,t,w*.8,rng.uniform(-1.6,2.7),w*1.25))
  elif kind in (1,2):
   pine=kind==2
   for j in range(119 if pine else 49):
    y=1.04+j*(8.76/(119 if pine else 49))
    a=j*2.398+rng.uniform(-.14,.14)
    r=rng.uniform(.78,1.14)*(.16+(10.-y)*(.345 if pine else .193))
    dy=rng.uniform(-.13,.49) if pine else .75
    branch(0,0,y,r*.84*cos(a),r*.84*sin(a),y+dy,.044 if pine else .068)
    for l in range(8 if pine else 4):
     p=rng.uniform(.07,.94)
     t=a+rng.uniform(-1.04,1.04)
     w=rng.uniform(.82,1.37)*(.58+r*.25) if pine else 1.78
     sprays.append((r*p*cos(a),r*p*sin(a),y+dy*p,t,w*.89,rng.uniform(-.25,.47) if pine else rng.uniform(.2,1.15),w*1.19))
  else:
   for j in range(19 if kind==0 else 12):
    t=j*2.4
    y=rng.uniform(4.7,6.9) if j<10 else rng.uniform(7.,8.9)
    r=(3.5 if j<10 else 2.2)*rng.uniform(.52,1.12)
    X=r*cos(t);Z=r*sin(t)
    branch(0,0,rng.uniform(2.2,4.5),X,Z,y,.098)
    for l in range(6):
     a=t+l*2.4
     u=X+cos(a)*1.03;v=Z+sin(a)*1.03;h=y+rng.uniform(-.68,1.04)
     branch(X,Z,y,u,v,h,.038)
     for k in range(4 if kind==0 else 3):
      ang=a+k*2.4;w=rng.uniform(1.34,2.04)
      sprays.append((u,v,h,ang,w*.8,rng.uniform(-.94,1.5),w*1.25))
  wood=end('枝干 '+str(key),grove)
  species='pine' if kind==2 else 'oak'
  for spec in sprays:sprig(rng,*spec,leafmat[species])
  leaf=end('枝叶 '+str(key),grove)
  uv=leaf.data.uv_layers.new(name='枝叶纹理')
  xy=np.tile(np.array([0,0,1,0,1,1,0,1],'f'),len(uv.data)//4)
  uv.data.foreach_set('uv',xy);leaf.data.update()
  trees[key]=[(wood,wood.location.copy(),[],12),(leaf,leaf.location.copy(),[],13 if kind==2 else 14)]
  for _,v,_,_ in trees[key]:v.y-=1230
  B=previous
 ang=R.random()*2*pi;scale=height/10.
 for baseObj,mid,items,typ in trees[key]:
  o=baseObj
  if items:o=baseObj.copy();grove.objects.link(o)
  o.scale=(scale,)*3;o.rotation_euler.z=ang
  o.location=Vector(pos(835+x,z,.41))+o.rotation_euler.to_matrix()@(mid*scale)
  o['依据']='林带和草坪位置由航拍推估，株距、树种和枝叶均为配景。'
  items.append(o)
# Keep established planting locations, distribute grove specimens to the west.
run(src[src.index('for s in [-1,1]:',src.index('def tree(kind,')):src.index('# Neutral daylight')])
for x,z in [(1,1021),(1,1102),(3,1220),(81,1054)]:
 for i in (-1,1):
  for j in (-1,1):tree(0,x-835+13*i,z+6*j,R.uniform(6.1,8.6))
for j in range(13):
 tree(3,112-835,997+13*j,R.uniform(6.3,9.35))
 if j not in (4,9):tree(3,35-835,997+13*j,R.uniform(6.6,8.3))
for i in range(14):
 t=2*pi*i/14;tree(3,83-835+26*cos(t),1150+26*sin(t),R.uniform(6.4,9.1))
# Replace a few low-detail trees in front of buildings near the main view.
for s in (-1,1):
 for j in range(7):tree(0,s*51,1250+j*6.7,R.uniform(7.9,12.3))
# Visual support surface outside the mapped boundary, with no extrapolated buildings.
B.box(585,1180,4300,4050,-.66,.4,m('9b9e87'))
westEnd('校界外 · 中性底板',westC)
exec(compile(Path('src/south.py').read_text(encoding='utf-8-sig'),'src/south.py','exec'))
# Use the original tree placement set with cutout leaf clusters instead of solid placeholders.
for o in list(groups[7].objects):
 if o.name.startswith('树冠体量'):bpy.data.objects.remove(o,do_unlink=True)
for i,(x,z,size,k,ang) in enumerate(D['trees']):
 if i%3 or k>9 or x<330 or z>1465 or (770<x<900 and z>1270) or hypot(x-1014,z-1006)<28:continue
 if inside(x,z,lake) or (1035<x<1080 and 1040<z<1075) or hypot(x-1060,z-1141)<16:continue
 tree(4,x-835,z,min(15.8,max(5.5,10.15*size)))
# Lights and cameras.
run(src[src.index('# Neutral daylight'):src.index("S['视觉依据']=")])
sun.energy=4.68;sun.angle=.046;bg.inputs[1].default_value=.184
sun.color=(1,.899,.784);S.cycles.transparent_max_bounces=15
S.cycles.samples=14;S.cycles.use_adaptive_sampling=True
for i,(name,eye,at,lens) in enumerate([
 ('14 西苑 · 内院',(67,1133,52),(-2,1100,7),31),
 ('15 西苑 · 餐厅及公寓',(119,1060,14),(76,1036,6),31),
 ('16 中轴 · 台阶与双塔',(835,1322,2.2),(835,1254,22),20),
 ('17 图书馆 · 近人视角',(819,1293,5.5),(835,1266,10.1),39),
 ('18 西苑 · 俯瞰',(260,1441,242),(61,1112,0),36),
 ('19 东苑 · 两翼与松林',(765,1434,54),(835,1253,27),36),
 ('20 南门 · 校名石',(832,1716,18),(833,1630,5),32),
 ('21 南门 · 广场轴线',(832,1698,5.8),(834,1248,17),33),
 ('22 虹子湖 · 教学区',(1053,1062,5.1),(944,1213,12),39)],14):
 ca=camera(name,eye,at,lens);mk=S.timeline_markers.new(name,frame=i);mk.camera=ca
S.frame_end=22;S.frame_set(20);S.render.filepath='//renders/twins-'
for screen in bpy.data.screens:
 for a in screen.areas:
  if a.type=='VIEW_3D':
   sp=a.spaces.active;sp.camera=S.camera;sp.shading.color_type='TEXTURE';sp.region_3d.view_perspective='CAMERA'
S['视觉依据']='东苑正面有实拍，西苑立面与环境为推演。可隐藏集合 15。屋面构件外观据影像推测，餐厅南的文体中心沿用校图，与公开影像不一致。'
for t in bpy.data.texts:t.clear();t.write(S['视觉依据']+'\n'+S['平面差']+'\n© OpenStreetMap contributors / ODbL、青岛农业大学。参考影像 Esri。材质 Poly Haven CC0。树叶贴图许可如下。\n'+Path('tools/package/LICENSE').read_text())
bpy.context.view_layer.update()
bpy.ops.outliner.orphans_purge(do_recursive=True)
bpy.ops.wm.save_as_mainfile(filepath=str(root/'青农大-两苑细化.blend'),compress=True)
# Shared compact mesh exporter from the axis release. Encode leaf corner indices in the otherwise unused RGB bytes.
exporter=src[src.index('raw=bytearray();manifest=[]'):src.index('for g,c in enumerate(groups[:8]')]
exporter=exporter.replace("if mm==stone:return 5","if mm==stone:return 5\n  if mm.name.startswith('绿篱 ·'):return 11\n  if mm.name.startswith('窗帘'):return 9\n  if mm.name.startswith('虹子湖 · 反光'):return 8\n  if mm.name.startswith('构件 · 777772'):return 10")
exporter=exporter.replace("manifest.append", "if g in (13,14):out['c']=(tri%4).reshape(-1,3)\n manifest.append")
run(exporter)
for g,c in enumerate(groups[:8]+[main,plaza,wings,westA,westB,westC,south]):
 for ob in c.objects:
  if ob.type=='MESH':emit(ob,[15,16,17,18][g-11] if g>=11 else g)
for ents in trees.values():
 for ob,mid,items,typ in ents:
  emit(ob,typ,[[round(i.location.x+835,3),round(i.location.z,3),round(1230-i.location.y,3),round(i.scale.x,4),round(i.rotation_euler.z,4)] for i in items])
Path('cache/twins.bin').write_bytes(raw)
Path('cache/twins.json').write_text(json.dumps(manifest,separators=(',',':')))
print('TWINS',len(S.objects),len(raw)//22,sum(len(o.data.loop_triangles) for o in S.objects if o.type=='MESH'),len(bpy.data.images))




