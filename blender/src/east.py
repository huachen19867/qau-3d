"""Architectural layers. Plan coordinates east/south, positive normal toward the street."""
arts=coll('18  文化广场 · 两馆与文经楼')
science=coll('19  科研区 · 立面与设备推演')
residence=coll('20  东苑 · 公寓与餐厅推演')
parks=coll('21  园林 · 文苑桥和体育场')
for o in list(S.objects):
 if '简化窗带' in o.name or o.name.startswith(('文经楼屋顶','主体 · 美术馆','主体 · 学术会馆','化学楼 · 南面檐口')):
  bpy.data.objects.remove(o,do_unlink=True)
 elif o.name.startswith('主体 · ') and o.users_collection[0] in [groups[2],groups[3]]:
  for i in range(len(o.data.materials)):o.data.materials[i]=clad if i==0 else m('a9a49a')
# Align north rows without changing the reference plan or fitted location statistics.
adjust=json.loads(Path('src/dorm_adjust.json').read_text(encoding='utf-8-sig'))
for building in D['buildings']:
 n=building['name']
 if not n.startswith('东苑 '):continue
 key=n.split()[1]
 if key not in adjust:continue
 dx,dz,*newL=adjust[key]
 p=building['p'];w=dist(p[0],p[1]);u=(p[1][0]-p[0][0])/w;v=(p[1][1]-p[0][1])/w
 midx=sum(q[0] for q in p)/4;midz=sum(q[1] for q in p)/4
 def offset(x,z):
  r=((x-midx)*u+(z-midz)*v)*(newL[0]/w-1) if newL else 0
  return dx+u*r,dz+v*r
 for q in p:
  ax,az=offset(*q);q[0]+=ax;q[1]+=az
 obj=bpy.data.objects['主体 · '+n+' · 轻']
 for vert in obj.data.vertices:
  xx,yy,h=obj.matrix_world@vert.co
  ddx,ddz=offset(xx+835,1230-yy)
  vert.co+=Vector((ddx,-ddz,0))
 obj.data.update()
Path('cache/fitted.json').write_text(json.dumps(D['buildings'],ensure_ascii=False),encoding='utf-8')
def complete(name,group,ref='校图及影像推演，开间、标高、构造无实测。'):
 obj=B.end(name,group)
 if obj:obj['依据']=ref
def bx(x,z,w,d,y,h,c,t=0):B.box(x,z,w,d,y,h,m(c),t)
def panel(a,b,side=1):
 x,z=a;u,v=b[0]-x,b[1]-z;L=hypot(u,v);u/=L;v/=L
 def put(i,d,w,dep,y,h,c):
  bx(x+i*u+v*d*side,z+i*v-u*d*side,w,dep,y,h,c,atan2(v,u))
 def face(i,d,w,y,h,c):
  B.faces([pos(x+j*u+v*d*side,z+j*v-u*d*side,k) for j,k in [(i-w/2,y),(i-w/2,y+h),(i+w/2,y+h),(i+w/2,y)]],[(0,1,2,3)],m(c))
 return put,face
blue='253558';iron='4d5051';red='b76548';aqua=make('窗玻璃 · 蓝绿反光','547381',.123,.51)
def curtain(a,b,y,h,n,k,frame=blue,d=.09):
 p,q=panel(a,b);L=dist(a,b)
 p(L/2,d,L,.17,y,h,frame)
 for j in range(n):
  x=(j+.5)*L/n
  for r in range(k):q(x,d+.102,L/n-.064,y+r*h/k+.044,h/k-.088,R.choice([aqua,aqua,glasses[1],glasses[4]]))
  p(j*L/n,d+.15,.085,.13,y,h,frame)
 for j in range(k+1):p(L/2,d+.175,L+.03,.125,y+j*h/k,.094,frame)
def cap(x,z,w,d,y,h=2.4):
 bx(x,z,w,d,y,h,aqua)
 for i in [-1,1]:
  for j in range(8):bx(x+(j/7-.5)*w,z+i*d/2,.094,.13,y,h,iron)
  for j in range(4):bx(x+i*w/2,z+(j/3-.5)*d,.13,.085,y,h,iron)
  bx(x,z,w+.15,d+.15,y+h*(.5+.5*i),.12,iron)
 bx(x,z,w+.07,d+.07,y+h*.53,.072,iron)
def border(x,z,w,d,y,h,c):
 for s in [-1,1]:
  bx(x+s*w/2,z,.22,d,y,h,c);bx(x,z+s*d/2,w+.22,.22,y,h,c)
def steps(x,z,w,d,num,axis=0):
 for j in range(num):bx(x,z,w-.09*j,d-.55*j,.19+.12*j,.122,stone,axis)
# Museum: the three high transverse galleries alternate with recessed, blue glazed links.
for j,z in enumerate([1267.5,1283.7,1299.9]):
 h=[18.7,18.7,16.15][j]
 bx(1250.83,z,26.7,9.7,.24,h,clad)
 bx(1250.83,z,26.8,9.8,h+.23,.18,white)
 bx(1250.83,z,25.9,9.1,h+.41,.04,'b1aca2')
 border(1250.83,z,26.55,9.54,h+.41,.25,clad)
 for s in [-1,1]:
  bx(1237.2,z+s*4.57,1.56,.58,.46,h-.12,clad)
  for k in range(9):
   x=1239.94+k*1.25
   bx(x,z+s*4.88,.54,.116,h-3.72,2.79,glasses[0])
   bx(x,z+s*4.95,.62,.19,h-3.78,.07,edge)
  for k in range(0 if s<0 else 7):bx(1255.85+k*1.03,z+4.91*s,.54,.14,h-3.72,2.8,glasses[2])
 curtain((1237.49,z+4.27),(1237.49,z-4.27),2.1,h-2.24,7,4,iron)
 for k in range(6):
  zz=z+(k-2.5)*1.22
  bx(1236.94,zz,.68,.22,2.11,h-2.2,red)
  bx(1236.59,zz,.065,.24,2.17,h-2.34,'d08669')
 for y in [2.1,8.1,14.1,h]:bx(1236.79,z,1.15,9.13,y,.25,white)
 if j==2:continue
 zz=z+8.1
 bx(1251,zz,25,6.58,.22,13.72,clad)
 curtain((1238.48,zz+3.21),(1238.48,zz-3.21),1.2,12.44,4,6)
 for y in [4.96,9.36,13.57]:bx(1238.26,zz,.57,6.47,y,.46,clad)
bx(1252.25,1283.6,4.48,51.76,.28,14.2,clad)
for s in [-1,1]:
 z=1283.6+s*23.15
 bx(1257.8,z,7.21,5.81,1.02,12.46,blue)
 curtain((1254.19,z+2.88),(1254.19,z-2.88),1.24,11.93,4,6)
 curtain((1257.8+3.6*s,z+s*2.91),(1257.8-3.6*s,z+s*2.91),1.24,11.93,5,6)
steps(1236,1291.7,6,6.8,5)
complete('美术馆 · 三列展厅、天窗和深蓝角窗',arts,'校方校园风景 scenes4、scenes9 与屋顶影像。侧窗按照片比例推演。')
# Tall hall with west fins, two flat roof bays, vents and a deep central seam.
bx(1251.8,1369,30.3,49.6,.24,14.16,clad)
curtain((1236.66,1393.45),(1236.66,1344.55),1.2,12.52,35,6,iron)
for i in range(34):
 z=1345.95+1.397*i
 bx(1236.14,z,.545,.188,1.27,12.62,red if i<14 or i>20 else '984f41')
 bx(1235.85,z,.067,.202,1.28,12.58,'d08868')
for s in [-1,1]:
 z=1369+s*24.54
 bx(1235.9,z,1.83,.64,.3,13.9,clad)
 for y in [3.78,8.75]:
  bx(1235.86,1369+s*14.97,.29,13.51,y,.32,white)
 curtain((1252+9*s,z+s*.34),(1252-9*s,z+s*.34),1.47,9.83,12,5)
 border(1254.2,1369+s*14.56,24.84,19.55,14.4,.88,clad)
 for k in range(5):
  x=1245.8+k*3.86
  bx(x,1369+s*20.3,.68,2.16,14.42,.69,'868783')
  for l in range(5):bx(x,1369+s*20.3+(l-2)*.38,.72,.11,15.11,.06,iron)
bx(1235.88,1369,1.68,49.78,13.83,.61,white)
bx(1254,1369,25.8,8,14.41,.21,iron)
for z in [1365,1373]:bx(1254,z,26,.46,14.4,.96,clad)
bx(1235,1369,4.57,11.3,4.14,.31,clad)
steps(1234.88,1369,13.8,6.7,6,pi/2)
complete('学术会馆 · 长窗、遮阳翼与双屋面',arts,'校方校园风景 scenes4、屋面影像。分格与层高推估。')
# Wenjing portico and rooftop lanterns.
bx(1275.96,1324,1.08,24,.49,19.04,glasses[0])
curtain((1275.38,1335.6),(1275.38,1312.4),.65,18.41,12,10)
for y in [4,7.84,11.68,15.52,19.36]:
 bx(1273.65,1324,4.46,23.64,y,.37,clad)
 bx(1271.39,1324,.16,23.71,y,.61,blue)
 if y<19:
  for k in range(41):bx(1271.4,1312.55+.572*k,.046,.047,y+.56,.76,steel)
  bx(1271.4,1324,.08,23.52,y+1.28,.075,steel)
for z in [1314.1,1319.95,1328.05,1333.9]:
 B.cyl(1270.4,z,.72,.42,19.12,m('dcae99'),20)
 for y in [.39,.65,18.94,19.21]:B.cyl(1270.4,z,.84,y,.25,clad,20)
bx(1273,1324,7.82,24.85,19.43,.59,clad)
steps(1269.7,1324,25.7,9.5,6,pi/2)
for z in [1258.8,1305.4,1342.6,1389.2]:
 bx(1275.78,z,1.8,11.4,.4,20.87,clad)
 for h in range(5):
  for j in [-1,0,1]:
   zz=z+3.31*j;y=.58+h*3.86
   bx(1274.84,zz,.21,1.25,y+.21,1.34,red)
   bx(1274.83,zz,.24,1.25,y+1.55,2.2,pane())
   bx(1274.68,zz,.15,1.27,y+3.13,.098,edge)
 cap(1289,z,8,6.46,20.3,3.78)
 bx(1289,z,9.1,7.64,19.7,.65,clad)
for j in range(37):
 z=1250+j*4.11
 bx(1276.65,z,.41,.43,19.67,1.78,clad)
 bx(1284.9,z,16.86,.18,21.53,.18,white)
bx(1276.6,1324,.8,149.7,21.37,.48,white)
bx(1293.32,1324,.65,149.7,21.37,.48,white)
cap(1305,1324,21.5,24.3,19.75,1.3)
for i in range(30):bx(1305,1312.25+i*.81,21.6,.065,21.19,.065,steel)
for i in range(22):bx(1294.64+i*.98,1324,.066,24.3,21.19,.075,edge)
for z in [1264,1382]:
 for j in range(4):
  bx(1299.7+11.73*j,z,8.44,3.68,19.8,.28,'4b5456')
  for i in range(5):bx(1296+11.73*j+i*1.82,z,.11,3.7,20.08,.1,edge)
for s in [-1,1]:
 z=1324+s*71
 for i in range(5):
  y=.24+3.84*i
  bx(1275.5,z,5.3,7.64,y,.47,clad)
  if i:bx(1272.84,z,.09,7.5,y+1.27,.08,steel)
  for j in range(19):bx(1272.84,z-3.63+j*.4,.049,.046,y+.45,.82,steel)
 bx(1275.38,z,5.5,7.86,19.63,.51,clad)
 for d in [-1,1]:bx(1273.24,z+3.42*d,.38,.42,.34,19.42,clad)
complete('文经楼 · 四柱门廊、玻璃天井与屋顶花架',arts,'按学校正面及西北角实拍、屋面影像，柱距和背面推演。')

# Apartments, refectories, laboratories and courtyard wings. Use planar profiles for glazing, relief for trims.
def facade_set(b):
 p=b['p'];n=b['name'];F=b['floors'];lev=b['level'];H=F*lev+.6
 if max(x for x,z in p)<325 or n.startswith(('教学楼','生物楼','美术馆','学术会馆')) or n=='海都餐厅' and F==4:return
 if area(p)<0:p=p[::-1]
 dorm='公寓' in n;food='餐厅' in n;art='文经楼' in n;chem=n=='化学楼'
 idx=int(n.split()[1]) if dorm else 0
 accent=('a78272' if idx<11 else 'bca88a' if idx<15 else '998378') if dorm else 'b66346' if not food else 'b19169'
 for a,e in zip(p,p[1:]+p[:1]):
  L=dist(a,e)
  if L<1.9:continue
  u=(e[0]-a[0])/L;v=(e[1]-a[1])/L
  P,Q=panel(a,e)
  P(L/2,0,L,.38,H-.12,.65,clad)
  P(L/2,.015,L+.11,.52,H+.52,.093,white)
  P(L/2,.044,L,.23,.23,.64,stone)
  if L<5:continue
  N=max(2,round((L-1)/(3.87 if dorm else 4.05 if chem else 4.32)))
  if idx in [15,16] and L>40:N=16
  w=(L-1)/N
  balcony=dorm and u<-.51
  front=u<-.95 and L>31 and not art or (food and v<-.9 and L>20)
  mid=N//2
  for f in range(F):
   y=.46+f*lev
   P(L/2,.09,L,.27,y-.09,.17,edge if not dorm else clad)
   if dorm and L>25:Q(L/2,.06,L-.28,y+.15,lev-.36,accent)
   if art and L>30 and f>=3:Q(L/2,.056,L-.18,y+.07,lev-.21,blue)
   for j in range(N):
    x=.5+(j+.5)*w
    if front and mid-1<=j<mid+1 and (f==0 or food):continue
    if dorm and L<22 and j not in [1,N-2]:continue
    if n=='文经楼 · 连廊' and v<-.98 and abs(a[1]+x*v-1324)<11.79:continue
    ww=w*(.57 if dorm else .79 if not food else .87);hh=lev*(.59 if not food else .71)
    sill=y+(.87 if not food else .65)
    Q(x,.101,ww+.19,sill-.096,hh+.17,'423d39')
    Q(x,.136,ww,sill,hh,pane())
    if R.random()<.32:Q(x,.162,ww*R.uniform(.4,.9),sill+.3*hh,hh*.684,R.choice(blinds))
    Q(x,.18,ww,sill+.72*hh,.067,edge)
    for k in [-1,1]:Q(x+ww*k/6,.19,.062,sill,hh,edge if not food else iron)
    if balcony:
     P(x,.55,w,1.28,y-.03,.16,clad)
     Q(x,1.18,w-.13,y+.13,.61,accent)
     P(x,1.2,w,.07,y+1.12,.059,iron)
     for l in range(5):Q(x+(l-2)*w/5,1.21,.043,y+.74,.39,iron)
     if not f:P(x-w*.5,.6,.203,1.22,.43,H-.31,clad)
    else:
     P(x,.164,ww+.32,.36,sill-.138,.114,clad)
    if not f and j and j%(4 if dorm else 3)==0:P(x-w/2,.18,.45,.53,.42,H-.51,clad)
    if not dorm and not food and not art and j%4==0:
     Q(x+w*.465,.215,.29,y+.22,lev-.28,accent)
    if dorm and not balcony and f>0 and L>26 and j%3==1:
     P(x+w*.385,.27,.78,.52,y+.63,.56,'bdbdb2')
     for k in range(4):Q(x+w*.385,.545,.66,y+.71+.112*k,.052,steel)
  if front:
   x=.5+w*mid;W=2*w;hh=H-.87 if food else lev
   P(x,.33,W,.69,.4,hh,glasses[0])
   for k in range(7):P(x+(k-3)*W/6,.72,.089,.16,.43,hh,edge)
   for k in range(F*2 if food else 2):P(x,.74,W,.12,.55+k*lev/2,.081,steel)
   P(x,1.89,W+.77,4.29,lev+.08,.32,clad)
   P(x,4.02,W+.8,.21,lev+.06,.62,accent)
   for k in [-1,1]:P(x+k*(w-.18),3.5,.32,.35,.48,lev-.34,clad)
   for k in range(4):P(x,2.34,W+1-k*.2,5.27-k*.58,.18+.107*k,.111,stone)
  if dorm and e[0]-a[0]>30:
   # Narrow parapet grids on both long edges and setback stair heads.
   for s in [1,-1]:
    x=L/2+s*(L/2-4.22)
    P(x,-7.14,6.15,10.9,H+.08,1.32,clad)
    P(x,-7.14,6.41,11.14,H+1.39,.23,edge)
    for k in range(3):P(x,-1.61,4.18,.21,H+.45+.19*k,.095,iron)
   for d in [-1.18,-14.8]:
    for j in range(N-3):
     x=L/2+w*(j-(N-4)/2)
     P(x,d,w-.13,1.98,H+.19,.27,'56606a' if idx<6 or idx in [11,12,13,14] else '918779')
     P(x-w/2,d,.15,2.13,H+.18,.42,edge)
    P(L/2,d+.98,(N-3)*w,.11,H+.52,.11,clad)
   for j in range(1,N,2):P(.45+j*w,-7.9,.075,10.7,H+.094,.046,'867e75')
  if food and L>26:
   for i in range(1,N):P(.55+i*w,.49,.21,.87,.73,H-.72,clad)
   P(L/2,.56,L,1.36,H-.61,.35,edge)
  if not (art or dorm or food) and L>29 and chem:
   for r in [-1,1]:
    x=L/2+r*(L/2-6.29)
    P(x,-4.65,9.1,9.21,H+.09,.27,clad)
    for d in [-.9,-8.4]:
     for j in range(4):P(x+(j-1.5)*2.7,d,.28,.28,H+.33,1.97,clad)
    P(x,-4.65,10.83,10.91,H+2.27,.24,'aeaba4')
    P(x,-4.65,10.97,11.02,H+2.51,.08,iron)
   if chem:
    P(.64,.32,1.44,.83,.32,H+2.29,red)
    P(L-1,.33,2,.93,.32,H+1.42,red)
  if dorm and idx==17 and v>.7:
   P(L/2+.52,4.49,13.14,9.39,.28,H-.27,clad)
   for j in range(F):
    for k in [-1,0,1]:Q(L/2+.52+k*3.7,9.21,2.6,j*lev+1.25,1.88,pane())
   P(L/2+.52,4.66,13.41,9.53,H,.53,clad)
 complete(n+' · 阳台与屋顶' if dorm else n+' · 幕墙与檐口',residence if dorm or food else arts if art else science,'校图位置，影像中该楼轮廓未确认。' if idx>=20 else '立面按片区推演。院落和屋顶参考影像，窗型和设备未测。')
for b in D['buildings']:facade_set(b)
# Haidu rotunda and skylight, Boai courtyard.
B.cyl(1243,655,7.54,.36,12.29,aqua,48)
for i in range(33):
 t=i*pi/16
 B.cyl(1243+7.53*cos(t),655+7.53*sin(t),.096,.57,12.34,clad,8)
for i in range(4):B.cyl(1243,655,7.84,.41+4.1*i,.32,clad,48)
B.cyl(1243,655,7.63,13.03,.24,m(iron),48)
cap(1261,655,16.2,8.2,12.27,1.24)
cap(1309,655,5.8,14,12.27,1.24)
bx(1170,658,4,32,12.2,1.2,clad)
for x in [1132,1140,1148,1156]:
 for z in [683,689]:
  bx(x,z,4,2.6,12.19,1.06,steel)
  for j in range(8):bx(x-1.76+j*.5,z,.23,2.44,13.25,.073,iron)
B.cyl(1148,694,6.1,.34,11.97,aqua,40)
for i in range(4):B.cyl(1148,694,6.43,.33+3.97*i,.32,clad,40)
complete('海都与博爱 · 弧形入口、天井与屋面设备',residence)





