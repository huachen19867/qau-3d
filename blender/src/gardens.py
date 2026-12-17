# The light scene called the smaller Wenyuan bridge Hongzi. Replace in this build only.
for o in list(groups[5].objects):
 if o.name.startswith('虹子桥 · 白石栏'):bpy.data.objects.remove(o,do_unlink=True)
def railpt(u,v,y=0):
 return pos(670+u*cos(.6)+v*sin(.6),1130-u*sin(.6)+v*cos(.6),.46+2.12*(1-(v/11.2)**2)+y)
def segment(u,v0,v1,w,y,h,c):
 B.faces([railpt(x,z,b) for b in [y,y+h] for x,z in [(u-w/2,v0),(u-w/2,v1),(u+w/2,v1),(u+w/2,v0)]],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m(c))
for j in range(32):
 v=-11.2+j*.7
 segment(0,v,v+.7,5.96,-.48,.48,stone)
 for k in range(5):segment((k-2)*1.05,v+.009,v+.692,1.036,.002,.055,R.choice(['b1a8a0','b8afa4','bfb5ac']))
 for s in [-1,1]:
  for y,h,w in [(-.16,.36,.44),(.42,.15,.17),(.87,.19,.27)]:segment(s*2.79,v,v+.7,w,y,h,clad)
  if j%2:continue
  for y,h,w in [(0,1.15,.28),(.06,.23,.37),(1.08,.11,.34),(1.19,.19,.222),(1.38,.08,.25)]:
   segment(s*2.79,v-w/2,v+w/2,w,y,h,clad)
  segment(s*2.79,v+.65,v+.75,.12,.54,.37,edge)
for s in [-1,1]:
 segment(s*2.79,11.02,11.38,.32,0,1.39,clad)
 for j in range(4):segment(s*2.79,10.95,11.44,.42,.18*j,.079,edge)
complete('文苑桥 · 缓拱桥面、望柱和双道石栏',parks,'校方平面图与校园风景 scenes12。桥高和朝向近似。')
# Terraces and roof trusses. Retain the light geometry of the running track.
for s in [-1,1]:
 for row in range(11 if s<0 else 12):
  x=838+s*(50.4+row*.97)
  for j in range(6):
   z=772+j*15
   c=['88adb0','e6d8ac','cb7861','9bb3b4','dabf90','ca775f'][j]
   for k in range(23):
    zz=z+(k-11)*.55
    bx(x+.19*s,zz,.12,.49,1.49+.62*row,.26,c)
    bx(x-.045*s,zz,.48,.49,1.502+.62*row,.079,c)
  for j in range(5):
   bx(x,779.5+15*j,.94,1.33,1.14+.62*row,.13,edge)
for j in range(17):
 z=764+j*5.72
 bx(781.77,z,11.35,.2,12.98,.32,white)
 bx(781.77,z,11.35,.2,12.06,.15,white)
 for i in range(9):
  a=Vector(pos(776.24+i*1.22,z,12.12 if i%2 else 13.07))
  b=Vector(pos(777.46+i*1.22,z,13.07 if i%2 else 12.12))
  card(a,b,.16,0,clad);card(a,b,.16,pi/2,clad)
for i in range(8):
 for j in range(4):
  bx(833.2+1.38*i,706.8,.84,.09,7.97+.19*j,.081,red)
for j in range(4):
 for x in [803.6,872.4]:bx(x,706.76,3.37,.18,7.81+.56*j,.28,red)
for s in [-1,1]:
 for j in range(6):
  bx(838+s*10.3,912.75,5.45,.31,2.88+1.43*j,.09,'b39c90')
complete('体育场 · 分区座椅与西看台桁架',parks,'校方全景与运动场屋顶影像。座椅排数、颜色及桁架形式近似。')
# Culture Square and planting beds.
bx(1250,1324,46,28,.2,.17,slab)
for i in range(-4,5):bx(1249.4+i*4.7,1324,.19,27.6,.375,.026,'736e66')
for i in range(-3,4):bx(1249,1324+i*3.87,44,.16,.378,.026,'736e66')
for j in range(5):
 bx(1230+j*6.93,1324,.33,28,.394,.027,'c5bcb1')
for j in range(16):
 z=1253.5+9.34*j
 if 1308<z<1341:continue
 bx(1225,z,3.3,8.6,.184,.24,stone)
 bx(1225,z,2.91,8.34,.43,.64,'567237')
 tree(3,1225-835,z,R.uniform(6.4,9.3))
 if j%2:
  B.cyl(1228,z,.079,.22,4.83,m(iron),9)
  B.cyl(1228,z,.26,5.03,.41,m('fbefd3'),10)
  B.cyl(1228,z,.34,5.44,.093,m(iron),10)
for x,z,step,count in [(1093,574,12,22),(1194,552,12,23),(1210,559,12,22),(998,584,11,23),(448,1429,9,2)]:
 for i in range(count):
  zz=z+i*step
  if 646<zz<677:continue
  tree(3,x-835,zz,R.uniform(6.2,10.5))
  bx(x,zz,2.17,2.17,.219,.21,stone)
  bx(x,zz,1.93,1.93,.432,.07,'5b6231')
for x in [1095,1206]:
 for z in [611,705,753,815]:
  for k in range(8):bx(x-4.2+.92*k,z,.47,4.32,.273,.037,'e2dfcf')
for j in range(26):
 x=416+j*4.1
 bx(x,1431+2.8*sin(j*.35),4.21,2.57,.24,1.28,'4b6924')
 if j%3==1:tree(0,x-835,1428,R.uniform(5.,8.1))
complete('文化广场 · 嵌带、绿篱、树池及步道',parks)
# Site decoration and converted lettering.
def inscription(name,x,z,h,angle,size,c,group):
 f=bpy.data.curves.new(name,'FONT');f.body=name;f.size=size
 f.font=bpy.data.fonts.load('C:/Windows/Fonts/STKAITI.TTF',check_existing=True)
 f.extrude=.022;f.align_x='CENTER';f.align_y='CENTER';f.resolution_u=3
 ob=bpy.data.objects.new(name.replace('\n','')+' · 近似题字',f)
 group.objects.link(ob);ob.location=pos(x,z,h);ob.rotation_euler=(pi/2,0,angle)
 f.materials.append(m(c));bpy.ops.object.select_all(action='DESELECT')
 bpy.context.view_layer.objects.active=ob;ob.select_set(True);bpy.ops.object.convert(target='MESH');ob.select_set(False)
inscription('美\n术\n馆',1239.91,1262.55,10.45,pi,1.18,'866841',arts)
inscription('学 术 会 馆',1232.67,1369,4.49,-pi/2,.94,gold,arts)
bx(1232.71,1369,.21,11.5,3.86,1.25,bronze)
complete('学术会馆 · 入口标识推演',arts)

# Ground finish and pedestrian access. Paths are illustrative and do not imply surveyed routes.
grass=noise(make('绿地 · 草坡','7e9d55'),.28,.081,.48,('425b25','b1bc67'))
patina(grass,texture('refs/grass_path_2.jpg'),.16,.84)
for o in groups[0].objects:
 for j,ma in enumerate(o.data.materials):
  if ma.name.startswith('色板 96ad75'):o.data.materials[j]=grass
for i in range(3):
 for s in [-1,1]:
  bx(838+s*9,913,.41+i*.19,.35,10.4+i*.74,.79,stone)
for o in groups[4].objects:
 if o.name.startswith('体育场 · 西看台'):trim(o,lambda x,y,h:abs(x-3)<7 and y<322 and h<8.2)
for s in [-1,1]:
 z=811+s*51.5
 for j in range(23):bx(834+j*.361,z+s*1.93,.028,.039,.55,2.49,white)
 for j in range(9):bx(838,z+s*1.93,8,.034,.6+j*.29,.026,white)
# Small planting beds and footpaths, keep the route to the canteens clear.
for b in D['buildings']:
 n=b['name']
 if not n.startswith('东苑 '):continue
 p=b['p'];idx=int(n.split()[1])
 if idx>14:continue
 x1,z1=p[3];x2,z2=p[2];w=x2-x1;x=(x1+x2)/2
 bx(x,z1+4.43,w+5,5.1,.164,.077,slab)
 for s in [-1,1]:
  xx=x+s*w*.305
  bx(xx,z1+8.13,w*.347,1.86,.16,.29,stone)
  bx(xx,z1+8.13,w*.347-.23,1.62,.45,.52,plants[0])
  for j in range(3):tree(3,xx+(j-1)*w*.115-835,z1+8.2,R.uniform(5.53,8.61))
  bx(xx,z1+6.6,3.2,.57,.57,.13,'975f3e')
  for j in [-1,1]:bx(xx+j*1.31,z1+6.6,.16,.54,.24,.35,iron)
 bx(x,z1+10.14,5.37,6.65,.169,.076,slab)
for x,z,w,d in [(1225.7,652,31,37),(1192,657,14,29),(1110,663,18,44),(1150,701,54,8),(1252,698,12,14)]:
 bx(x,z,w,d,.19,.104,slab)
 for j in range(1,round(w/3.1)):
  bx(x-w/2+j*3.1,z,.08,d,.296,.017,'716a65')
for j in range(15):
 x=1180.3+7.08*(j%2);z=619.7+6.44*j
 if 643<z<673:continue
 tree(0,x-835,z,R.uniform(6.61,9.2))
for z in [647,661]:
 for j in range(10):
  bx(1196+j*1.44,z,.72,4.26,.315,.042,'d9d8cf')
for j in range(56):
 x=1133+R.uniform(0,54);z=1232+R.uniform(0,168)
 if 1260<z<1380:tree(4,x-835,z,R.uniform(6.17,10.69))
for z in [1251,1267,1283,1299,1349,1366,1381,1397]:
 bx(1230.3,z,1.34,12.7,.21,.74,plants[0])
for s in [-1,1]:
 for j in range(8):
  x=664+s*4.06*cos(.6)-j*.68;z=1121-s*4.06*sin(.6)-j
  bx(x,z,1.28,1.56,.12,.58,plants[0],-.6)
complete('公寓前庭、餐厅步道、球网及岸边绿篱示意',parks)


for j in range(6):
 tree(3,1236+j*5-835,1259-j*.51,R.uniform(4.6,6.5))
for x,z,w,d in [(1322,1130,14,31),(1264,1170,34,7),(459,1278,58,8),(463,1134,49,6),(495,1171,8,31),(465,1210,42,7)]:
 border(x,z,w,d,19.82 if z>1220 or x>1000 else 23.65,.39,edge)
 y=19.92 if z>1220 or x>1000 else 23.75
 for j in range(6):
  u=x+(j-2.5)*w*.124;v=z+(-1)**j*d*.23
  bx(u,v,1.07,1.48,y,.47,steel)
  for q in range(4):bx(u,v+(q-1.5)*.33,1.06,.13,y+.47,.05,iron)
complete('科研区 · 院落和屋顶构件示意',science)
# Informal west garden. Deliberately separate its speculative details.
for x,z,r,h in [(220,1030,12.21,12),(15,1290,11.2,12.8)]:
 for k in range(3):
  B.cyl(x,z,r,1.34+k*3.68,2.51,aqua,56)
  B.cyl(x,z,r+.22,1.18+k*3.68,.22,clad,56)
 for j in range(40):
  t=j*pi/20
  bx(x+r*cos(t),z+r*sin(t),.32,.14,.45,h-.46,white,t)
 B.cyl(x,z,r+.36,h,.52,clad,56)
 B.cyl(x,z,r-.49,h+.51,.13,m('837e75'),56)
for j in range(34):
 x=136+j*1.43
 bx(x,1045,1.408,4.47,2.96,.177,'617c80')
 if j%3==0:
  for z in [1043.17,1046.85]:bx(x,z,.14,.14,.24,2.74,iron)
 bx(x,1045,.09,4.67,3.14,.084,edge)
 for s in [-1,1]:
  bx(x+.28*s,1045,.064,1.36,.27,.65,steel)
bx(159.5,1045,49.27,5.2,.13,.19,slab)
complete('西苑 · 入口弧窗与停车棚推演',westB)
for i in range(41):
 t=i*2*pi/41
 x=83+20.42*cos(t);z=1150+20.42*sin(t)
 if i in [1,2,8,9,10,18,19,30,31]:continue
 bx(x,z,2.32,3.31,.47,.94,plants[0],t)
 if i%5==0:tree(3,x-835,z,8.37)
for j in range(17):
 x=132+j*5.9;z=1062-abs(min(0,210-x))*.18
 tree(3,x-835,z,R.uniform(6.75,9.21))
 if j%2:bx(x,z,9.8,2.05,.26,.79,plants[0])
for j in range(15):
 x=137+j*6.7;z=1169-j*5.68
 tree(3,x-835,z,R.uniform(5.4,9.31))
 bx(x,z,8.36,2.46,.26,.81,plants[0],-.706)
for x,z,r in [(144,1074,8.5),(199,1096,6.5),(150,1134,7.4),(152,1156,4.2),(184,1107,5.5),(137,1120,5.2),(181,1033,6.1),(154,1031,5.2),(95,1177,3.7),(36,1169,4.2)]:
 for j in range(6):
  t=j*2.4
  tree(4,x-835+cos(t)*r*.73,z+sin(t)*r*.73,R.uniform(5.9,10.88))
  B.cyl(x+cos(t)*r*.5,z+sin(t)*r*.5,r*.44,.21,.74,plants[j%2],12)
for j in range(13):
 x=64+j*4.25
 tree(3,x-835,1062,R.uniform(4.9,7.12))
for j in range(18):
 x=-46+j*4.32
 tree(3,x-835,1181,R.uniform(5.45,8.28))
for j in range(19):
 x=4+j*3.52;z=1303-j*4.09
 tree(3,x-835,z,R.uniform(6.9,9.1))
complete('西苑 · 环阶、游园和路侧绿带推演',westC)


# Overlapping west-wing volumes share a roof plane in the map foundation.
for obj in groups[6].objects:
 if obj.name.startswith('主体 · 办公服务楼.001'):
  for v in obj.data.vertices:
   if (obj.matrix_world@v.co).z>15.6:v.co.z+=.074
  obj.data.update()

# Keep the schematic perimeter road north of the mapped 20 and 21 blocks.
for roadObj in groups[0].objects:
 if roadObj.name.startswith(('校区 · 道路','道路垫层')):
  for vtx in roadObj.data.vertices:
   xx,yy,h=roadObj.matrix_world@vtx.co
   if not -.03<h<.28:continue
   for xc,zc,dz in [(1004,554,-25),(1186,401,-5),(1000,587,6),(1110,587,6)]:
    if hypot(xx+835-xc,1230-yy-zc)<4.86:
     vtx.co.y-=dz
     break
  roadObj.data.update()
for b in D['buildings']:
 n=b['name']
 if n.startswith('东苑 ') and int(n.split()[1])>=15:
  p=b['p'];L=dist(p[2],p[3])
  P,_=panel(p[2],p[3])
  P(L/2,3.53,L+.43,3.36,.111,.128,slab)
  for k in range(3):
   x=L*(.19+.31*k)
   P(x,5.14,6.24,.74,.22,.36,stone)
   P(x,5.14,6.01,.61,.58,.37,plants[0])
  for j in range(3):P(L/2,1.43,4.6-j*.12,3.47-j*.45,.18+.09*j,.095,stone)
complete('东苑北路 · 斜排公寓步道示意',parks)

