"""Architectural additions based on QAU's captioned photographs and campus plan."""
mat=bpy.data.materials
wall=mat['象牙白 · 外墙面砖'];al=mat['白铝板'];metal=mat['铝合金 · 氟碳深灰'];rust=mat['陶板 · 浅赭石']
slab=mat['广场 · 花岗岩铺地'];stone=mat['芝麻灰 · 火烧花岗岩'];brick=mat['烧结砖 · 塔楼']
inlay=make('铺地 · 青石','5b6569');brass=mat['钛金字'];dark=make('幕墙 · 深蓝','345879',.16,.52)
glass=[mat['中空镀膜玻璃 '+str(i)] for i in range(8)]
hedge=noise(make('整形灌木','43601a'),7,.055,.54,('1e3613','7d9337'))
roses=noise(make('红叶带','8c3239'),7,.052,.46,('501529','bc4856'))
grit=noise(make('太湖石','aca498'),3,.19,.85,('584e42','e1d8cb'))
east=coll('东苑 · 看台、文经楼和美术馆',art)
west=coll('西苑 · 公寓、餐厅与下沉广场',art)
lakeview=coll('知音广场 · 滨水花园',art)
def clear_mesh(name,pred):
 obj=bpy.data.objects[name]
 bm=bmesh.new();bm.from_mesh(obj.data)
 def match(v):
  a,b,h=obj.matrix_world@v.co
  return pred(a+835,1230-b,h)
 bmesh.ops.delete(bm,geom=[v for v in bm.verts if match(v)],context='VERTS')
 bm.to_mesh(obj.data);bm.free()
def band(x,z,a,b,r,w,y,h,m,N=60):
 for j in range(N):
  u=a+(b-a)*j/N;v=a+(b-a)*(j+1)/N
  B.solid([(x+d*cos(t),z+d*sin(t)) for d,t in [(r,u),(r,v),(r+w,v),(r+w,u)]],y,h,m)
def sign(txt,x,z,h,sz,rot,cl,m=brass):
 font=Path('C:/Windows/Fonts/msyhbd.ttc')
 if not font.exists():return
 f=bpy.data.curves.new(txt,'FONT');f.body=txt;f.size=sz;f.font=bpy.data.fonts.load(str(font),check_existing=True)
 f.extrude=.028;f.bevel_depth=.008;f.align_x='CENTER';f.align_y='CENTER'
 ob=bpy.data.objects.new(txt,f);cl.objects.link(ob);ob.location=pos(x,z,h);ob.rotation_euler=(pi/2,0,rot);ob.data.materials.append(m)
 bpy.context.view_layer.objects.active=ob;ob.select_set(True);bpy.ops.object.convert(target='MESH');ob.select_set(False)
# 2017 athletics field panorama: open east terraces and a single covered west grandstand.
clear_mesh('体育场 · 看台',lambda x,z,h:(x>873 and 756<z<866 and h>8.05 and (x>897 or h>11)) or (x>870 and 756<z<866 and h>13) or (z>906 and h>9 and 823<x<853))
B.box(774.6,810,5.1,93.9,1.1,12.2,wall)
for k in range(20):
 z=765.5+k*4.69;B.box(777.24,z,.31,4.36,8.46,4.69,glass[k%3])
 B.box(777.53,z+2.23,.44,.23,8.51,4.74,brick)
for s in [-1,1]:
 B.box(780.7,810+s*46.7,16.2,.8,6.2,7.27,wall)
 for j in range(3):B.box(780.7,810+s*47.14,16.3,.12,7.1+j*2.45,.28,rust)
 x=838+s*9
 B.box(x,911,3.35,3.36,.18,12.9,stone);B.box(x+s*2.93,911,3,3.18,.18,10.98,stone)
 for d in [-.46,0,.46]:B.box(x+d,912.79,.27,.25,9.04,4.66,brick)
 for j in range(14):
  t=.115+j*.107
  x=838+s*60.7*cos(t);z=853+60.7*sin(t)
  B.box(x,z,.87,.88,.2,7.3,brick)
for z in [768,853]:
 band(838,z,pi if z==768 else 0,2*pi if z==768 else pi,60.6,.5,6.42,1.32,wall)
for j in range(19):
 z=766+5*j
 B.cyl(900,z,.058,7.2,3.62,metal)
 B.box(900,z,.08,1.68,10.8,.09,metal)
 for s in [-1,1]:ball(pos(900,z+s*.78,10.93),(.23,.28,.115),al)
B.box(838,706,69,1.27,6,4.3,wall)
B.box(838,706,70,1.55,10.18,.28,al)
B.box(838,910,15,.28,10.4,.17,metal)
for j in range(16):
 a=831+j*.86
 tube([pos(a,910,10.43),pos(a+.43,910,9.22),pos(a+.86,910,10.43)],.038,metal)
B.end('体育场 · 西看台、东露台与南入口',east)
# Wenjing and the art museum. Frame rhythm and blue glazed corner taken from the north-west photo.
for o in list(S.objects):
 if o.name.endswith(' | 美术馆'):hide(o)
# Close the raised north gallery volume behind the clerestory and connect to the glazed atrium.
B.box(1250.76,1283.75,26.31,40.79,12.05,7.69,wall)
B.box(1250.76,1283.75,26.56,41.1,19.74,.25,al)
for z in [1263.12,1304.42]:
 B.box(1250.53,z,4.05,3.24,.24,19.96,wall)
 for k in range(3):
  B.box(1244.7,z,6.44,.51,1.52+k*3.57,2.7,dark)
  for i in range(4):B.box(1241.54+i*1.88,z,.165,.7,1.48+k*3.57,2.97,metal)
for z in [1264,1319,1379,1391]:
 B.box(1286,z,14,7,20.6,.38,wall)
 B.box(1286,z,11,5,20.94,2.09,dark)
 for j in range(8):B.box(1280.8+j*1.47,z,.087,5.13,20.96,2.14,metal)
for j in range(22):
 B.box(1276.4,1256+j*6.4,.48,.42,20.6,1.07,al)
B.box(1276.4,1323,.5,136,21.65,.34,al)
for z in [1254,1393]:
 for j in range(5):
  B.box(1275.6,z,4.1,6.2,4+j*3.8,.33,wall)
  B.box(1273.64,z,.073,6.15,4.99+j*3.8,.065,al)
  for k in range(12):B.box(1273.64,z-2.81+k*.51,.047,.054,4.25+j*3.8,.74,al)
for j in range(3):
 z=1270.1+13.55*j
 B.box(1237,z,3.2,12.36,2.12,17.86,wall)
 B.box(1235.36,z,.12,10.66,2.97,16.33,glass[0])
 for k in range(6):B.box(1235.1,z-4.7+k*1.88,.72,.61,2.9,16.51,rust)
 for k in range(4):B.box(1235.17,z,.42,10.95,3+k*4.04,.36,wall)
for z in [1263.12,1304.42]:
 for k in range(9):B.box(1237.5+1.17*k,z,.48,.56,15.51,3.02,glass[1])
 B.box(1255,z,8,3,2,13.82,dark)
 for k in range(6):B.box(1251.14+k*1.54,z,.081,3.23,2,13.87,metal)
 for k in range(9):B.box(1255,z,8.08,3.21,2+1.71*k,.084,metal)
B.end('文经楼屋顶玻璃采光井 · 美术馆格栅和高侧窗',east,.016)
for j,c in enumerate('美术馆'):sign(c,1238.9,1263.21,13.32-1.32*j,1.09,pi,east,metal)
for j in range(10):
 flower(1224+U(-1,1),1251+j*7.15,j%2,U(.66,1.14))
# West. Preserve campus-plan use labels where newer overhead imagery is inconsistent.
for n,z in enumerate([994,1034,1074,1116,1193,1233]):
 end=[31,27,32,28,40,36][n]
 for k in range(2):
  a=-46 if n%2==0 else -28
  for j in range(int((end-a-2)/1.65)):
   x=a+1.65*j
   B.box(x,z+1.22+k*1.51,1.58,1.45,21.09,.13,dark)
   B.box(x,z+1.22+k*1.51,1.61,.04,21.225,.03,al)
 for x in [end-1.53]:
  B.box(x,z+7,4.17,10,0,21.82,wall)
  for j in range(6):
   B.box(x+2.14,z+7,.28,4.31,1.39+j*3.38,1.85,glass[2])
   B.box(x+2.29,z+7,.14,4.68,1.27+j*3.38,.16,al)
for i,z in enumerate([1021,1102,1220]):
 for dx in [-14,8]:
  for dz in [-5.6,5.6]:
   B.box(dx,z+dz,16.8,3.89,.24,.34,stone)
   B.box(dx,z+dz,16.34,3.62,.58,.27,hedge)
   for k in range(3):flower(dx+(k-1)*5.7,z+dz,(i+k)%2,U(.65,.92),.76)
 B.box(3.9,z,65,4.6,.1,.23,slab)
# West canteen upper terrace and dividing mullions.
for x,z,w,d in [(81,995.52,55,.26),(81,1042.48,55,.26),(53,1019,.26,46),(109,1019,.26,46)]:
 B.box(x,z,w,d,4.04,.55,brick);B.box(x,z,w,d,7.94,.55,brick)
B.box(81,1042.75,18,.63,.44,11.59,dark)
for k in range(13):B.box(72+1.5*k,1043.09,.076,.115,.5,11.53,al)
B.box(81,1044.11,16,4.8,3.92,.57,al)
B.box(81,1046.55,15.95,.16,3.61,1.18,brick)
for k in range(6):B.box(81,1044.73,16-k*.48,5.6-k*.52,.12+k*.11,.12,stone)
for k in range(12):B.box(55.4+k*4.62,1019,3.98,36,12.28,.26,metal)
B.end('西苑 · 公寓采光带、内院与餐厅入口推演',west)
sign('西 苑 餐 厅',81,1046.68,4.21,1.04,0,west,al)
for signx in [-1,1]:
 for j in range(13):flower(40.1+signx*7.48,997+j*12.22,1 if j%3 else 0,U(.84,1.17))
for j in range(19):
 t=tau*j/19
 flower(83+24*cos(t),1150+23*sin(t),j%3,U(.71,1.26))
log('districts')
# Drone 6 shows a square hipped waterside pavilion, not the octagonal proxy.
clear_mesh('怡心亭 · 知音广场',lambda x,z,h:960<x<1042 and 970<z<1064)
clear_mesh('广场铺装',lambda x,z,h: (hypot(x-1014,z-1006)<27.3 and h>.455) or (hypot(x-83,z-1150)<9 and h>.46))
# Dais, lotus motif and radial paving around the lower level
x,z=1014,1006
B.cyl(x,z,27,.44,.12,slab,120)
for r,w in [(2.6,.18),(11.8,.26),(14.6,.16),(20.7,.37),(26,.18)]:band(x,z,0,tau,r,w,.552,.025,inlay,100)
for k in range(12):
 t=k*pi/6
 B.cyl(x+cos(t)*2.91,z+sin(t)*2.91,.74,.559,.021,brick,20)
 B.box(x+18.2*cos(t),z+18.2*sin(t),7.1,.26,.563,.017,inlay,t)
for i in range(7):
 t=pi*.83+i*pi*.208
 for j in range(5):
  band(x,z,t,t+.644,15+j*.89,.905,.563,.137*(j+1),stone,22)
 band(x,z,t+.026,t+.62,15.4,3.14,1.2,.38,ivory,20)
 band(x,z,t+.044,t+.598,15.52,2.84,1.57,.51,hedge if i%2==0 else roses,20)
for j in range(45):
 t=2.78+j*.085
 u=x+cos(t)*22;v=z+sin(t)*22
 if j%4==0:
  B.cyl(u,v,.195,.55,4.1,al)
  B.cyl(u,v,.36,4.5,.24,al)
 B.box(u,v,5.1,.18,4.76,.23,wall,t)
 ball(pos(x+cos(t)*20.3,z+sin(t)*20.3,1.18),(.77,.78,.74),hedge if j%3 else roses,12)
for r in [20.75,23.25]:band(x,z,2.74,6.55,r,.28,4.46,.33,wall,65)
# Small plaza stage
for j in range(3):B.box(1013,1026,12-j,5-j,.55+j*.15,.16,stone)
B.box(1013,1026,11,4.4,.99,.16,brick)
for k in range(5):B.cyl(1008+k*2.5,1027.8,.18,1.05,2.9-.28*abs(k-2),rust)
def pavilion(x,z):
 B.box(x,z,10.8,10.8,.55,.71,stone)
 B.box(x,z,11.2,11.2,1.24,.19,wall)
 B.box(x,z,7.4,7.4,1.4,.22,brick)
 for i in [-1,1]:
  for j in [-1,1]:
   B.cyl(x+i*2.94,z+j*2.94,.184,1.59,4.35,brick)
   B.cyl(x+i*2.94,z+j*2.94,.27,1.53,.33,ivory)
  B.box(x+i*2.94,z,.31,7.31,5.49,.47,brick)
  B.box(x,z+i*2.94,7.31,.31,5.49,.47,brick)
  B.box(x+i*5.27,z,.17,10.6,2.13,.11,ivory)
  for j in range(5):B.cyl(x+i*5.27,z+j*2.6-5.2,.105,1.38,1.05,ivory)
 for j in range(4):
  def p(r,s):
   a=j*pi/2
   return V(pos(x+cos(a)*r-sin(a)*r*s,z+sin(a)*r+cos(a)*r*s,8.65-r*.91+.064*r*r+.039*s*s*r*r))
  for k in range(39):
   a=-1+2*k/39;b=a+2/39
   path=[p(.03+i*.53,a) for i in range(10)]
   tube(path,.064 if k else .122,rust if k%2 else brick,6)
   for i in range(9):
    r=.03+i*.53
    B.faces([path[i],path[i+1],p(r+.53,b),p(r,b)],[(0,1,2,3)],brick)
 B.cyl(x,z,.145,8.56,.68,brick)
 ball(pos(x,z,9.24),(.22,.22,.27),rust)
pavilion(986,1049)
B.box(986,1036.59,3.44,14.3,.69,.71,stone)
for s in [-1,1]:
 B.box(986+s*1.64,1036.59,.16,14.3,2.03,.14,ivory)
 for k in range(10):B.cyl(986+s*1.64,1029.6+1.55*k,.08,1.33,.97,ivory)
for k in range(7):B.box(986,1026.8+k*.42,3.45,.451,.55,.121*(k+1),stone)
B.end('知音广场 · 花心铺地、环形台阶、花架和四角亭',lakeview)
# Rock garden behind the pavilion
for j in range(69):
 x=U(960,979);z=U(1011,1025);r=U(1.2,3.2)
 h=U(.53,1.04)*(2.6+8*exp(-.018*((x-970)**2+(z-1018)**2)))
 ball(pos(x,z,.33+h*.45),(r,r*.82,h*.65),grit,6,5,U(-.38,.38))
B.end('湖畔 · 假山叠石',lakeview)
for j in range(32):
 t=U(2.67,6.53);r=U(27.3,34)
 flower(1014+cos(t)*r,1006+sin(t)*r,j%2,U(.83,1.6))
for o in list(S.objects):
 if not o.name or o.type!='MESH' or not o.data.name.startswith('树型'):continue
 x,y,_=o.location;x+=835;z=1230-y
 if (47<x<107 and 1042<z<1067) or hypot(x-1014,z-1006)<26.8 or (abs(x-986)<3 and 1025<z<1047) or (1184<x<1241 and 1175<z<1258 and abs((x-1202)*1.26+1207-z)<34):hide(o)
for j in range(35):
 x=U(922,1042);z=U(953,975)
 place(bpy.data.meshes['树型 '+str(R.choice([0,1,3,4,8]))],'湖岸乔木',pos(x,z,0),trees,U(10,17),U(0,6.28))
for x,z in [(955,1040),(962,1033),(997,1030),(1034,1045),(1049,1035),(1063,1040),(945,1050),(931,1089),(927,1128),(942,1153),(961,1151),(994,1152),(1019,1152),(1037,1151)]:
 place(will,'临水垂柳',pos(x,z,.09),trees,U(1.17,1.9),U(0,tau))
# Main teaching building and landscape along Hongzi Lake
for x in (917,964,1023):
 for k in range(5):
  B.box(x+1.1*k,1166.85,.99,.4,.51,15.63,wall)
  for j in range(4):B.box(x+1.1*k,1166.56,.66,.32,1.63+j*3.82,2.28,glass[2] if k%2 else rust)
 B.box(x+2.1,1166.75,6.6,1.02,15.93,1.36,wall)
for j in range(20):
 x=901+8*j
 flower(x,1158.6,0 if j%3 else 1,U(.62,1.1))
B.end('教学楼北侧 · 竖窗节奏推定',east)
for j in range(2):
 for k in range(11):
  t=j*pi+k*.281
  band(83,1150,t,t+.263,18.3,1.29,2.14,.42,hedge if k%3 else roses,12)
for j in range(4):band(83,1150,.04,tau,8.2+j*1.16,1.13,.5,.19*(j+1),slab,64)
B.end('西苑 · 环阶绿带',west)
# Varied garden and street trees along the outer edges. Background blocks are a separate switch.
back=coll('远景 · 校外住宅与树带示意，非测绘',art)
def grove(x,z,i=0):
 n=R.choice([0,1,3,4,8])
 h=U(9,17) if i==0 else U(12,22)
 place(bpy.data.meshes['树型 '+str(n)],'校外树带',pos(x,z,0),back,(1.06*h,1.06*h,h),U(0,6))
for j in range(185):
 grove(U(-107,-58),U(912,1272))
 grove(U(-84,290),U(919,969))
 grove(U(726,876),U(523,598))
 grove(U(1377,1433),U(471,1419))
for j in range(230):
 x=U(310,1145);grove(x,1324-.822*x-U(23,95),1)
# Repeated grey and red roofs outside the campus are blocked in from aerial context only.
stucco=[make('远景 · 灰墙'+str(j),c) for j,c in enumerate(['b7afa4','bfb7ab','bdbcb0','a1998d'])]
tiles=[make('远景 · 瓦顶'+str(j),c) for j,c in enumerate(['935341','9e5944','83534b','7e7d78'])]
def house(x,z,w,d,n):
 h=n*3.1;B.box(x,z,w,d,-.21,h+.21,R.choice(stucco))
 m=R.choice(tiles);B.box(x,z,w+.65,d+.57,h,.44,m)
 for s in [-1,1]:
  for k in range(n):
   B.box(x,z+s*(d*.5+.02),w-.72,.24,1.02+3.1*k,1.52,glass[4])
  for j in range(int(w/3.8)):
   B.box(x-w/2+j*3.8+.32,z+s*(d*.5+.12),1.31,.4,.4,h-.4,stucco[1])
 for i in range(5):B.box(x,z,w-.47,(d+.52)*(1-.2*i),h+.42+.38*i,.4,m)
for a in range(7):
 for j in range(8):house(-114-a*62,841+j*55,52,13,5)
for a in range(6):
 for j in range(5):house(-42+a*83,881-j*57,67,19,R.choice([5,6,9]))
for a in range(8):
 for j in range(5):house(562+a*71,406-j*54,61,16,R.choice([5,6,7]))
for a in range(5):
 for j in range(12):house(1480+a*87,537+j*76,68,17,R.choice([6,11,14]))
for j in range(5):
 for a in range(7):house(1090+a*72,307-60*j,61,18,R.choice([6,8,11]))
for j in range(33):
 for k in range(4):grove(U(-101,-52),U(790,975));grove(U(1240,1468),U(317,398))
B.end('城阳 · 远景轮廓示意',back)
# Soften the skyline with a distant ridge, never included in map checks.
for j,col in enumerate(['96a4ac','b0b8be']):
 m=make('远山 · 空气透视 '+str(j),col)
 n=node(m,'ShaderNodeEmission',-280,370);n.inputs[0].default_value=rgb(col);n.inputs[1].default_value=2.13
 plug(m,n,0,m.node_tree.nodes.get('Material Output'),'Surface')
 p=node(m,'ShaderNodeNewGeometry',-1140,75)
 sep=node(m,'ShaderNodeSeparateXYZ',-980,60);plug(m,p,'Position',sep,0)
 grain=node(m,'ShaderNodeTexNoise',-980,-270);grain.inputs['Scale'].default_value=.06;plug(m,p,'Position',grain,0)
 val=node(m,'ShaderNodeMath',-760,-270);val.operation='MULTIPLY_ADD';val.inputs[1].default_value=91;plug(m,grain,0,val,0);plug(m,sep,2,val,2)
 remap=node(m,'ShaderNodeMapRange',-550,90);remap.inputs['From Min'].default_value=16;remap.inputs['From Max'].default_value=155+42*j
 plug(m,val,0,remap,0)
 ramp=node(m,'ShaderNodeValToRGB',-500,515);plug(m,remap,0,ramp,0)
 ramp.color_ramp.elements[0].color=rgb('b9c1ce');ramp.color_ramp.elements[1].color=rgb('647684' if j==0 else '8c9eb6')
 plug(m,ramp,0,n,0)
 pts=[];fs=[]
 for k in range(901):
  a=tau*k/900;r=1800+j*370+57*sin(a*18)
  h=(74+42*j+23*sin(a*9+j)+17*sin(a*17+3*j)+9*cos(37*a+j)+4*cos(97*a)+U(-3,3))
  for y in [-1,h]:pts.append(pos(605+r*cos(a),995+r*sin(a),y))
  if k:fs.append((k*2-2,k*2-1,k*2+1,k*2))
 B.faces(pts,fs,m)
ridge=B.end('山脊线 · 艺术示意',back)
ridge.visible_shadow=False
for nod in mat['周边 · 淡灰绿'].node_tree.nodes:
 if nod.type=='VALTORGB':
  for e,c in zip(nod.color_ramp.elements,['677c64','a0ab8b']):e.color=rgb(c)
for nod in mat['草地 · 混生'].node_tree.nodes:
 if nod.type=='VALTORGB':
  for e,c in zip(nod.color_ramp.elements,['2e4822','889542']):e.color=rgb(c)
# Highlighted materials and spring planting in the courtyards.
for j in range(9):
 for x in [715,747,891,942,993,1044,1102]:
  flower(x+U(-1.2,1.2),1334+j*5.95,j%3,U(.83,1.42))
for j in range(23):
 for x in [1002,1113]:
  flower(x,601+j*10.61,j%2,U(.81,1.44))
for j in range(17):
 flower(751+10.71*j,937+U(-.54,.54),j%2,U(1,1.52))
for i in [-1,1]:
 for j in range(4):
  x=81+i*(9+j*4.82)
  flower(x,1048,0 if j%2 else 1,U(.64,.91))
  B.box(x,1048,4.76,2.8,.26,.23,stone)
  B.box(x,1048,4.57,2.61,.48,.51,hedge)
 for z in [1310,1330,1350,1370,1390,1410,1430]:
  x=834+i*18.21
  for d in [-2,2]:
   B.box(x,z+d,.53,3.61,.23,.22,stone)
  B.box(x,z,1.03,5.28,.14,.22,stone)
  B.box(x,z,1.02,5.04,.35,.18,hedge)
B.end('庭前 · 花境与树池',east)
# Low fillet for ground-level render, a tiled forecourt at the steps.
B.box(835,1284.65,38.2,10.28,.387,.032,slab)
for j in range(27):
 z=1279.4-j*.405-(j//9)*.79
 B.box(835,z+.004,34.37-j*.22,.037,.258+.16*(j+1),.026,inlay)
B.end('中央阶梯 · 踏步前缘',east)
# Small glints on the water in shadow.
for m in plume:
 bs=m.node_tree.nodes.get('Principled BSDF')
 bs.inputs['Emission Color'].default_value=rgb('26242a');bs.inputs['Emission Strength'].default_value=.27
 bs.inputs['Roughness'].default_value=.51
for nd in water.node_tree.nodes:
 if nd.type=='VALTORGB':
  for el,cl in zip(nd.color_ramp.elements,['162e24','455b39']):el.color=rgb(cl)
for nd in S.world.node_tree.nodes:
 if nd.type=='MATH' and nd.operation=='MULTIPLY_ADD':nd.inputs[2].default_value=.59
log('gardens')

# Modelling the west entrance details is a visual inference, with no measured dimensions.
for k in range(3):
 B.box(81,1043.17,18.27,.21,.36+k*3.91,.19,metal)
for k in range(4):
 x=76.5+3*k
 B.box(x,1043.3,2.88,.26,.84,2.86,glass[2])
 for s in [-1,1]:
  B.box(x+s*1.39,1043.5,.076,.19,.84,2.87,al)
  B.box(x+s*.141,1043.57,.047,.052,1.54,1.16,al)
 B.box(x,1043.53,.055,.11,.84,2.87,al)
for k in range(5):
 B.box(81,1046.88-k*.26,16.1-k*.48,.032,.21+.11*k,.04,metal)
for i in range(6):
 x=75+i*2.4
 B.cyl(x,1049,.116,.33,.69,metal);B.cyl(x,1049,.122,.88,.065,brass)
for j in range(6):
 x=78+1.24*j
 B.box(x,1054.56,.59,7.17,.259,.008,al)
B.end('西苑 · 餐厅门扇和过街线示意',west)
# Traces of the five small rectangular courts in the official plan.
clear_mesh('东苑球场',lambda x,z,h:-49<x<36 and 1049<z<1073)
paint=make('场地 · 绿蓝色','487e75')
for j in range(5):
 x=-34+9.79*j
 B.box(x,1061,9.62,16,.21,.23,paint)
 for s in [-1,1]:
  B.box(x+3.04*s,1061,.084,13.4,.44,.016,al)
  B.box(x,1061+6.7*s,6.18,.087,.44,.016,al)
  B.box(x,1061+1.98*s,6.18,.087,.44,.016,al)
  B.cyl(x+s*3.28,1061,.046,.46,1.56,al)
 B.box(x,1061,6.54,.044,1.9,.06,al)
 for k in range(7):B.box(x,1061,6.57,.021,1.27+.086*k,.014,metal)
B.end('西苑 · 校图五片小场地，线网示意',west)
# Shading and shade trees
for j in range(14):flower(1215+j*3.4,1257-U(.8,3.35),j%2,U(.62,1.09))
for k in range(3):
 for j in range(12):
  x=466+j*3.8;z=1424+4*k
  flower(x,z,0 if k==0 else 1,U(.67,1.08))
for j in range(12):
 x=419+j*7;z=1419
 B.box(x,z+1.24,5.16,1.6,19.9,.18,al)
 for i in range(3):B.box(x-1.5+1.5*i,z+.27,.31,.27,17.17,2.69,brick)
for s in [-1,1]:
 for j in range(13):
  x=834.6+s*41.61;z=1299+10.42*j
  place(bpy.data.meshes['树型 8'],'中轴松',pos(x,z,.18),trees,U(10.41,16.4),U(0,6))
B.end('化学楼 · 南面檐口',east)
for j in range(2):
 for i in range(15):
  z=990+i*11.6
  x=44.76-10.51*j
  if z>=1147 or min(abs(z-1055),abs(z-1113))<5.1:continue
  B.cyl(x,z,.049,.015,4.05,metal)
  ball(pos(x,z,4.15),(.21,.21,.23),al)
B.end('西苑路 · 庭院灯示意',west)
# A little less repetitive background and a tree line to separate building groups.
for j in range(225):
 grove(U(890,1430),U(310,366))
 grove(U(379,930),U(412,468))

# Distant scenery fades out of high-angle views, including campus plans.
for m in ridge.data.materials:
 geo=node(m,'ShaderNodeNewGeometry',-950,-650)
 sep=node(m,'ShaderNodeSeparateXYZ',-690,-650);plug(m,geo,'Incoming',sep,0)
 f=node(m,'ShaderNodeMapRange',-450,-650);f.clamp=True;f.inputs['From Min'].default_value=.085;f.inputs['From Max'].default_value=.205
 plug(m,sep,2,f,0)
 mix=node(m,'ShaderNodeMixShader',180,-21)
 transp=node(m,'ShaderNodeBsdfTransparent',-210,-290)
 plug(m,f,0,mix,0);plug(m,next(n for n in m.node_tree.nodes if n.type=='EMISSION'),0,mix,1);plug(m,transp,0,mix,2);plug(m,mix,0,m.node_tree.nodes.get('Material Output'),'Surface')
# Restore solid kerbs under paths that were drawn as raised planes in the map.
streets=json.loads(Path('cache/plan.json').read_text(encoding='utf8'))['streets']
for a,b,w in streets:
 if dist(a,b)<.18:continue
 h=.145 if w>2.51 else .07
 t=atan2(b[1]-a[1],b[0]-a[0])
 B.box((a[0]+b[0])*.5,(a[1]+b[1])*.5,dist(a,b),2*w+1.78,-.015,h+.015,stone,t)
B.end('道路垫层 · 路缘收边',art)
for j in range(29):
 x=390+j*6.5;z=1457.4-.018*(x-374)
 place(will,'虹子河 · 柳岸',pos(x,z,.08),trees,U(.79,1.29),U(0,6))
# Clipped hedge beds at the art museum
for i in range(4):
 B.box(1219+i*7.1,1248.01,6.9,2.71,.08,.87,hedge)
 B.box(1219+i*7.1,1249.53,6.91,.83,.08,.59,roses)
B.end('美术馆 · 路侧花境',east)
# Fruit and flower borders with small, dense foliage along the west avenue.
for i in range(510):
 ang=U(0,6.283);q=V((U(-.54,.54),U(-.48,.48),U(.19,.44)))
 petal(q,V((.13*cos(ang),.13*sin(ang),.07)),V((-.049*sin(ang),.049*cos(ang),0)),.025,R.choice(leaf))
B.box(0,0,1,1,.02,.25,hedge)
bush=template('矮篱 · 新叶')
for i in range(2):
 for j in range(155):
  z=992+j
  if min(abs(z-1055),abs(z-1113),abs(z-1021),abs(z-1102))<5:continue
  x=45.3-11.56*i
  place(bush,'沿街矮篱',pos(x,z,.04),west,(1.04,1.03,U(.86,1.18)))
for i in range(4):
 for k in range(10):place(bush,'湖岸 · 树下灌木',pos(1032+i*5+.5*k,1149-i*.53,.1),lakeview,1.45)

