# Sheltered corner of Hongzi Lake. Seasonal art elements, local metres.
water=bpy.data.materials['虹子湖 · 微波']
for nd in water.node_tree.nodes:
 if nd.type=='VALTORGB':
  for el,cl in zip(nd.color_ramp.elements,['142317','566139']):el.color=rgb(cl)
 if nd.type=='TEX_NOISE':
  nd.inputs['Scale'].default_value=2.7;nd.inputs['Detail'].default_value=2.5
  scale=node(water,'ShaderNodeVectorMath',-1010,-404);scale.operation='MULTIPLY'
  scale.inputs[1].default_value=(.36,1,.6)
  plug(water,nd.inputs[0].links[0].from_node,'Position',scale,0);plug(water,scale,0,nd,0)
 if nd.type=='BUMP':
  nd.inputs['Distance'].default_value=.034;nd.inputs['Strength'].default_value=.65
 if nd.type=='BSDF_PRINCIPLED':
  nd.inputs['Roughness'].default_value=.055;nd.inputs['Metallic'].default_value=.075;nd.inputs['IOR'].default_value=1.334
# remove stylised bright flat strokes from the original relief mesh
lake=bpy.data.objects['虹子湖 · 虹子河']
bm=bmesh.new();bm.from_mesh(lake.data)
bmesh.ops.delete(bm,geom=[f for f in bm.faces if all(abs((lake.matrix_world@v.co).z-.426)<.002 for v in f.verts)],context='FACES')
bm.to_mesh(lake.data);bm.free()
green=[noise(make('莲叶 '+str(i),c,.38),23,.001,.3) for i,c in enumerate(['39541f','70863a','4c662e','375732','5d7733','95a341','658952'])]
vein=make('叶脉','9fa950')
def pad(i):
 vs=[];fs=[]
 phase=U(0,6);k=U(.07,.21);sl=U(.07,.24);m=green[i]
 def pt(r,t):
  x=r*cos(t);y=r*sin(t)
  h=k*r*r+sl*y+.04*sin(4*t+phase)*r**2+.023*sin(10*t)*r**3+.011*sin(t*23)*r**4
  return V((x*(1+.04*sin(5*t)),y*.9,h))
 for j in range(6):
  for l in range(49):
   vs.append(pt(.012+.988*j/5,.1+l*(tau-.2)/48))
   a=j*49+l
   if j*l:fs.append((a-50,a-1,a,a-49))
 B.faces(vs,fs,m)
 for l in range(13):
  t=l*.47+.2
  tube([pt(.03+.137*j,t) for j in range(8)],[.011,.008,.006,.004,.004,.003,.002,.001],vein,3)
 tube([(0,0,-2),(.045,-.08,-.65),(0,0,0)],[.024,.018,.015],green[0],6)
 me=template('莲叶 · 放射脉络');me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),dtype=bool))
 return me
pads=[pad(i) for i in range(7)]
def lily():
 tube([(0,0,-.6),(.01,.02,-.19),(0,0,0)],.005,green[2])
 ball((0,0,.027),(.021,.021,.023),yellow[3])
 for j in range(24):
  a=2.4*j;d=V((cos(a),sin(a),0))
  petal((0,0,0),d*(.113-.0037*j),up.cross(d)*.027,.036+.003*j,white[R.choice([1,2,3,4])])
 return template('水中花')
lil=lily()
def patch(x,z,rx,rz,n):
 for j in range(n):
  t=U(0,tau);d=sqrt(U(.01,1))
  a=x+cos(t)*d*rx;b=z+sin(t)*d*rz
  r=U(.084,.29);h=.396+U(.0,.075)+(U(.06,.33) if U(0,1)<.23 else 0)
  place(R.choice(pads),'水面 · 荷',pos(a,b,h),pond,r,U(0,tau))
  if j%17==2:place(lil,'粉白睡莲',pos(a+.08,b+.04,h+.085),pond,U(.7,1.22),U(0,6))
for p in [(1043,1134.55,3,.83,82),(1040.95,1131,1,.9,17),(1044.85,1130.2,.86,.47,12),(1041.9,1129.35,.36,.22,5),(1048,1143,3,1.52,135),(1054,1141,2,1.5,56),(1054,1127,3,2,108),(1052,1130,2,2,72),(1061,1130,1.6,2.2,50),(1035,1136,2,1.5,51),(1024.7,1114.22,1.25,.62,22),(1021.8,1117.6,1.5,.9,40),(1027,1121,2.1,1.1,48),(1035,1121,1.65,1.32,54),(1040,1144.8,5,1.2,92),(1060,1115,1.8,3,110),(1056,1119,2,1.8,51),(1040,1110,3,1.8,49),(1051,1102,2.9,2,76),(1034,1145,4,1,70)]:patch(*p)
log('lotus')
# small overlapping ripples with a rounded crest
def ripple(x,z,r,ratio,phase):
 vs=[];fs=[]
 for j in range(7):
  for i in range(129):
   t=tau*i/128;rr=r+.015*(j-3)+.012*sin(t*5+phase)+.014*sin(7*t)
   vs.append(pos(x+rr*cos(t),z+rr*ratio*sin(t),.3797+.008*sin(j*pi/6)**2*(.74+.26*sin(4*t+phase))))
   k=j*129+i
   if i*j:fs.append((k-130,k-1,k,k-129))
 B.faces(vs,fs,water)
for x,z in [(1043.23,1131),(1042.39,1132.44)]:
 for j in range(5):ripple(x,z,.49+.165*j,.647+(.035*j),U(0,6))
smooth(B.end('泛起的涟漪',birds))
for i in range(286):
 a=U(0,tau);p=pos(U(1040,1046),U(1128,1135),.383)
 petal(p,V((.026*cos(a),.026*sin(a),0)),V((-.008*sin(a),.008*cos(a),0)),U(-.001,.006),R.choice(pink+yellow))
B.end('落英',pond)

plume=[noise(make('羽色 '+str(i),c,.39),168,.00065,.67,('0b0b10',c)) for i,c in enumerate(['222227','343136','24242a','373438','413e3b'])]
for m in plume:
 bs=m.node_tree.nodes.get('Principled BSDF');bs.inputs['Sheen Weight'].default_value=.16;bs.inputs['Sheen Roughness'].default_value=.45
red=make('喙 · 朱红','d02a13',.32)
milk=make('喙 · 环带','ffddd2',.36)
eye=make('瞳','090609',.135)
iris=make('虹膜','933216',.27)
def feather(p,d,w,l,h,m):
 vs=[];fs=[]
 for j in range(11):
  t=j/10;c=p+d*(t*l)+up*(t*t*h-.015*sin(t*pi))
  for k in range(5):
   v=k/2-1
   vs.append(c+up.cross(d)*(w*v*(.045+sin(pi*t**1.19)**.66))+up*(1-v*v)*.008*sin(pi*t))
   a=j*5+k
   if j*k:fs.append((a-6,a-1,a,a-5))
 B.faces(vs,fs,m)
def swan(curved):
 ball((-.044,0,.034),(.404,.196,.172),plume[1],46,24,-.079)
 ball((-.25,0,.055),(.298,.134,.133),plume[0],32,18,-.21)
 for s in [-1,1]:
  ball((-.118,s*.086,.093),(.313,.114,.143),plume[1],38,20,-.116)
  for j in range(7):
   t=j/6
   for k in range(10):
    x=.135-.048*k+U(-.009,.009);q=sqrt(max(.08,1-((x+.118)/.347)**2))
    a=t*1.8-.25
    p=V((x,s*(.084+.118*cos(a)*q),.105+.145*sin(a)*q-.108*(x+.118)))
    v=k/10
    feather(p,V((-1,s*U(-.14,.17),0)),.034+v*.016,.119+v*.097,U(.016,.045)+v**6*.159*(.5+t),R.choice(plume))
  for k in range(14):
   y=U(.01,.145);x=U(-.335,-.24)
   feather(V((x,s*y,.193)),V((-1,s*U(-.18,.19),0)),.045,U(.11,.19),U(.06,.131),R.choice(plume))
 pts=[(.193,.015,.147),(.283,.127,.093),(.295,.23,.063),(.275,.334,.048),(.268,.469,.042),(.30,.598,.041),(.352,.68,.043),(.414,.693,.046)]
 if curved:pts=[(.193,.012,.141),(.277,.132,.085),(.302,.234,.057),(.29,.335,.047),(.247,.431,.039),(.156,.482,.038),(.049,.45,.041),(-.025,.38,.044)]
 q=np.array(pts);q=np.vstack([q[0],q,q[-1]])
 def sample(i,t):
  a,b,c,d=q[i:i+4]
  return .5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t**2+(-a+3*b-3*c+d)*t**3)
 pts=[sample(i,k/7) for i in range(len(q)-3) for k in range(7)]+[q[-1]]
 tube([(x,0,h) for x,h,r in pts],[r for x,h,r in pts],plume[0],28)
 x,h,_=pts[-1];hd=V((x,0,h));sg=-1 if curved else 1
 def face(a,b,c):return hd+V((a*sg,b,c))
 ball(hd,(.081,.047,.052),plume[0],32,18,-.19*sg)
 for s in [-1,1]:
  ball(face(.033,s*.041,.008),(.011,.005,.01),iris,20,12)
  ball(face(.034,s*.044,.008),(.007,.004,.007),eye,20,12)
  ball(face(.039,s*.047,.01),(.0018,.001,.0018),milk)
 def beak(x):
  return face(x,0,-.009-(x-.055)*.54)
 for a,b,r1,r2,m in [(.048,.075,.032,.026,red),(.075,.137,.026,.016,red),(.137,.151,.016,.015,milk),(.151,.166,.015,.008,red),(.166,.169,.008,.003,eye)]:
  tube([beak(a),beak(b)],[r1,r2],m,20)
 for s in [-1,1]:
  ball(face(.091,s*.021,-.022),(.009,.002,.003),eye,16,10,-.55*sg)
  tube([face(a,s*.91*r,-.018-(a-.055)*.54) for a,r in [(.062,.03),(.106,.023),(.152,.014),(.166,.007)]],.0014,eye)
 return smooth(B.end('黑天鹅 · '+('理羽' if curved else '游水'),birds))
for x,z,a,k in [(1043.23,1131,pi+.16,False),(1042.39,1132.44,pi-.34,True)]:
 o=swan(k);o.rotation_euler.z=a;o.location=V(pos(x,z,.38))+o.rotation_euler.to_matrix()@o.location
log('waterfowl')

