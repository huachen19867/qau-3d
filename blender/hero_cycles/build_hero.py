import bpy, bmesh, random, math, numpy as np
from math import sin, cos, pi, sqrt
from mathutils import Vector
from pathlib import Path
ROOT=Path(__file__).resolve().parent
bpy.ops.wm.open_mainfile(filepath=str(ROOT.parent/'交付/青农大城阳.blend'))
scene=bpy.context.scene
scene.animation_data_clear()
scene.timeline_markers.clear()
scene.render.engine='CYCLES'
scene.render.resolution_x=1920
scene.render.resolution_y=1080
scene.render.resolution_percentage=100
scene.render.fps=24
scene.frame_start,scene.frame_end=1,192
scene.render.use_motion_blur=True
scene.render.motion_blur_shutter=.45
scene.render.use_sequencer=False
scene.render.use_border=False
for key,value in dict(device='CPU',samples=64,use_denoising=True,denoiser='OPENIMAGEDENOISE',denoising_input_passes='RGB_ALBEDO_NORMAL',use_adaptive_sampling=True,adaptive_threshold=.02,max_bounces=8,diffuse_bounces=3,glossy_bounces=4,transmission_bounces=6,transparent_max_bounces=12).items():setattr(scene.cycles,key,value)
scene.view_settings.view_transform='AgX'
scene.view_settings.look='AgX - Medium High Contrast'
scene.view_settings.exposure=.12
random.seed(864)
rand=random.uniform
axis=Vector((cos(.6),-sin(.6),0))
side=Vector((sin(.6),cos(.6),0))
def pos(along,cross,height):return Vector((225,89,height))+axis*along+side*cross
for obj in scene.objects:
 if obj.type=='LIGHT' or obj.name.startswith('毓秀桥'):obj.hide_render=True

def node(kind,**values):
 item=tree.nodes.new('ShaderNode'+kind)
 for key,value in values.items():setattr(item,key,value)
 return item
def wire(source,target,socket):tree.links.new(source,target.inputs[socket])
def mathnode(operation,first,second):
 item=node('Math',operation=operation)
 wire(first,item,0)
 if isinstance(second,(float,int)):item.inputs[1].default_value=second
 else:wire(second,item,1)
 return item.outputs[0]
scene.world=bpy.data.worlds.new('Kloofendal')
scene.world.use_nodes=True
tree=scene.world.node_tree
env=node('TexEnvironment');env.image=bpy.data.images.load(str(next((ROOT/'assets').glob('*.exr'))))
pixels=np.empty(len(env.image.pixels),dtype='f');env.image.pixels.foreach_get(pixels)
row,col=np.unravel_index(pixels.reshape(env.image.size[1],-1,4)[:,:,0].argmax(),(env.image.size[1],env.image.size[0]))
rotation=pi-2*pi*col/env.image.size[0]-.23
mapping=node('Mapping');mapping.inputs['Rotation'].default_value[2]=rotation
wire(node('TexCoord').outputs['Generated'],mapping,0);wire(mapping.outputs[0],env,0);wire(env.outputs[0],next(item for item in tree.nodes if item.type=='BACKGROUND'),0)
print('HDR',tuple(env.image.size),row,col,rotation,flush=True)
del pixels

def material(name,color,rough=.6):
 global tree,shader,output
 result=bpy.data.materials.new(name);result.use_nodes=True;tree=result.node_tree;shader=next(item for item in tree.nodes if item.type=='BSDF_PRINCIPLED');output=next(item for item in tree.nodes if item.type=='OUTPUT_MATERIAL')
 shader.inputs[0].default_value=(*color,1);shader.inputs['Roughness'].default_value=rough
 return result

def pbr(folder,size,tint=(1,1,1),wet=False):
 result=material(folder,tint);point=node('NewGeometry').outputs['Position'];scale=node('VectorMath',operation='SCALE');wire(point,scale,0);scale.inputs['Scale'].default_value=1/size
 def photo(name):
  image=node('TexImage',projection='BOX',projection_blend=.12);image.image=bpy.data.images.load(str(ROOT/'assets'/folder/name),check_existing=True)
  if not name.startswith('diffuse'):image.image.colorspace_settings.name='Non-Color'
  wire(scale.outputs[0],image,0);return image.outputs[0]
 color=node('MixRGB',blend_type='MULTIPLY');color.inputs[0].default_value=1;wire(photo('diffuse.jpg'),color,1);wire(photo('ao.png'),color,2)
 multiply=node('VectorMath',operation='MULTIPLY');wire(color.outputs[0],multiply,0);multiply.inputs[1].default_value=tint;surface=multiply.outputs[0];rough=photo('rough.jpg')
 if wet:
  split=node('SeparateXYZ');wire(point,split,0);gradient=node('MapRange');wire(split.outputs[2],gradient,0);gradient.inputs[1].default_value=.4;gradient.inputs[2].default_value=.99
  for original,dark in [(surface,(.14,.21,.09,1)),(rough,(.18,.18,.18,1))]:
   mix=node('MixRGB');wire(gradient.outputs[0],mix,0);mix.inputs[1].default_value=dark;wire(original,mix,2)
   if original==surface:
    mix.blend_type='MULTIPLY';wire(original,mix,1);mix.inputs[2].default_value=dark;gradient.inputs[3].default_value=1;gradient.inputs[4].default_value=0;surface=mix.outputs[0]
   else:wire(original,mix,1);mix.inputs[2].default_value=dark;rough=mix.outputs[0]
 wire(surface,shader,0);wire(rough,shader,'Roughness');normal=node('NormalMap');normal.inputs[0].default_value=.65;wire(photo('nor_gl.jpg'),normal,1);bump=node('Bump');bump.inputs[0].default_value=.32;bump.inputs[1].default_value=.035;wire(photo('displacement.jpg'),bump,'Height');wire(normal.outputs[0],bump,'Normal');wire(bump.outputs[0],shader,'Normal');return result
stone=pbr('bridge_stone',3.7,wet=True);granite=pbr('concrete_granite',2.6,(4.3,4.5,4.7),wet=True);brick=pbr('terracotta_brick',2.8);grass=pbr('grass_ground',4,(.5,.61,.4));bark=pbr('tree_bark',2);roof=pbr('terracotta_brick',1.4,(.88,.32,.21));wood=material('朱漆',(.16,.025,.012),.28)
water=material('虹子湖',(.36,.61,.49),.025);shader.inputs['Transmission Weight'].default_value=.92;shader.inputs['IOR'].default_value=1.333
previous=None
for frequency in (12,55):
 noise=node('TexNoise',noise_dimensions='4D');wire(node('NewGeometry').outputs['Position'],noise,0);noise.inputs['Scale'].default_value=frequency;noise.inputs['W'].driver_add('default_value').driver.expression='frame*0.008';bump=node('Bump');bump.inputs[0].default_value=.09;bump.inputs[1].default_value=.038 if frequency==12 else .006;wire(noise.outputs[0],bump,'Height')
 if previous:wire(previous,bump,'Normal')
 previous=bump.outputs[0]
wire(previous,shader,'Normal');absorb=node('VolumeAbsorption');absorb.inputs[0].default_value=(.24,.64,.48,1);absorb.inputs[1].default_value=.62;wire(absorb.outputs[0],output,'Volume')
bed=material('淤泥',(.028,.052,.024));glass=material('天光玻璃',(.06,.11,.15),.03);shader.inputs['IOR'].default_value=1.5;shader.inputs['Transmission Weight'].default_value=.58
for obj in list(scene.objects):
 if obj.type!='MESH':continue
 for slot in obj.material_slots:
  name=slot.name
  if '草坡' in name:slot.material=grass
  elif '反光水面' in name:slot.material=water
  elif obj.name.startswith('虹子湖'):slot.material=granite
  elif obj.name.startswith('怡心亭') and name.startswith('色板') and name[3] in '789a':slot.material=roof if name[3]!='7' else wood
  elif obj.name.startswith(('办公楼','图书馆','教学楼')) and slot.material:
   red,green,blue,alpha=slot.material.diffuse_color
   if '玻璃' in name:slot.material=glass
   elif red>green*1.6:slot.material=brick
   elif red>.54:slot.material=granite

def mesh(name,verts,faces,mat,bevel=0):
 data=bpy.data.meshes.new(name);data.from_pydata(verts,[],faces);data.materials.append(mat);data.update();obj=bpy.data.objects.new(name,data);scene.collection.objects.link(obj)
 if bevel:
  mod=obj.modifiers.new('磨边','BEVEL');mod.width=bevel;mod.segments=3;mod.harden_normals=True
 return obj
faces=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def box(center,size,mat,angle=0,bevel=0,topscale=1):
 width,depth,height=size;obj=mesh(mat.name,[(sign*width*factor/2,other*depth*factor/2,level*height/2) for level,factor in [(-1,1),(1,topscale)] for sign,other in [(-1,-1),(1,-1),(1,1),(-1,1)]],faces,mat,bevel);obj.location=center;obj.rotation_euler.z=angle;return obj

def rod(start,end,radius,mat,ratio=.65):
 direction=Vector(end)-Vector(start);count=9;obj=mesh(mat.name,[(radius*factor*cos(2*pi*idx/count),radius*factor*sin(2*pi*idx/count),height) for height,factor in [(0,1),(direction.length,ratio)] for idx in range(count)],[(idx,(idx+1)%count,(idx+1)%count+count,idx+count) for idx in range(count)]+[tuple(reversed(range(count))),tuple(range(count,2*count))],mat);obj.location=start;obj.rotation_euler=direction.to_track_quat('Z','Y').to_euler();return obj

def deck(cross):return .65+5.53*cos(cross*pi/34)**2
def panel(points,left,right,mat,edge):return mesh('石作',[pos(along,cross,height) for along in (left,right) for cross,height in points],faces,mat,edge)
for idx in range(170):
 low=idx*.2-17;high=low+.2
 def vault(offset):return .15+sqrt(max(0,4.94**2-offset**2))
 panel([(low,vault(low)),(high,vault(high)),(high,deck(high)),(low,deck(low))],-2.45,2.45,stone,0)
for idx in range(37):
 panel([(radius*cos(angle*pi/37),.21+radius*sin(angle*pi/37)) for radius,angle in [(4.79,idx+.025),(5.48,idx+.025),(5.48,idx+.975),(4.79,idx+.975)]],-2.59,2.59,granite,.022)
for sign in (-1,1):
 along=sign*2.29
 for idx in range(27):
  low=34*idx/26-17;high=low+34/26
  for height,width,thick,factor in [(.56,.29,1.22,.78),(1.17,.35,.13,.84),(1.31,.23,.16,.5),(.16,.39,.29,.82)]:box(pos(along,low,deck(low)+height),(width,width,thick),granite,-.6,.018,factor)
  if idx==26:continue
  for offset,width,height,inset in [(-.09,.57,.2,0),(.1,.32,.2,0),(.3,.135,.58,.09),(.35,.19,.065,.15),(.78,.19,.065,.15),(.88,.29,.15,0),(1.03,.23,.055,0)]:
   first,last=low+inset,high-inset
   panel([(first,deck(first)+offset),(last,deck(last)+offset),(last,deck(last)+offset+height),(first,deck(first)+offset+height)],along-width/2,along+width/2,granite,.014)
  for cross in (low+.23,high-.23):box(pos(along,cross,deck(cross)+.59),(.19,.06,.44),granite,-.6,.009)
def channel_cut(mat):
 global tree
 tree=mat.node_tree;point=node('NewGeometry').outputs['Position'];mask=None
 for direction,limit in [(axis,54),(-axis,22),(side,6.1),(-side,6.1)]:
  dot=node('VectorMath',operation='DOT_PRODUCT');wire(point,dot,0);dot.inputs[1].default_value=direction;inside=mathnode('LESS_THAN',dot.outputs['Value'],limit+direction.dot(pos(0,0,0)));mask=inside if mask is None else mathnode('MULTIPLY',mask,inside)
 target=next(item for item in tree.nodes if item.type=='OUTPUT_MATERIAL');mix=node('MixShader');wire(target.inputs[0].links[0].from_socket,mix,1);wire(mask,mix,0);wire(node('BsdfTransparent').outputs[0],mix,2);wire(mix.outputs[0],target,0)
channel_cut(grass)
box(pos(16,0,-1.16),(80,15,.1),bed,-.6)
for sign in (-1,1):
 for idx in range(32):
  along=5+idx*1.53;cross=sign*(8.4+max(0,25-along)*.28)
  if sign==1 and along<10:continue
  angle=-.6-sign*(.273 if along<25 else 0)
  for height,width,thick in [(.38,.65,.95),(.91,.85,.17)]:box(pos(along,cross,height),(1.59 if along<25 else 1.52,width,thick),granite,angle,.025)
  box(pos(along,cross+sign*2.2,.48),(1.65,4,.67),grass,angle)
leaves=[]
for color in [(.027,.063,.009),(.064,.133,.018),(.14,.22,.034),(.22,.31,.06),(.32,.37,.08),(.67,.32,.28)]:
 leaf=material('薄叶',color);trans=node('BsdfTranslucent');trans.inputs[0].default_value=(*color,1);mix=node('MixShader');mix.inputs[0].default_value=.24;wire(shader.outputs[0],mix,1);wire(trans.outputs[0],mix,2);wire(mix.outputs[0],output,0);leaves.append(leaf)
def cluster(kind,count):
 verts=[];polys=[];tones=[]
 for idx in range(count):
  angle=rand(0,2*pi);rad=rand(.05,1);height=rand(0,1);base=Vector((cos(angle)*rad,sin(angle)*rad,0));direction=Vector((cos(angle),sin(angle),0));lateral=Vector((-sin(angle),cos(angle),0))
  if kind=='柳':base=base*.28+Vector((0,0,-height*2.6));delta=direction*.11+Vector((0,0,-.21));width=.022
  elif kind=='芦':base*=.43;delta=direction*.26+Vector((0,0,.42+height*.77));width=.023
  else:base=base*sqrt(1-(height*2-1)**2)+Vector((0,0,height*1.35-.6));delta=direction*.19+Vector((0,0,rand(-.12,.18)));width=.062
  mid=base+delta*.48;offset=len(verts);verts.extend([base,mid+lateral*width,mid+Vector((0,0,.026)),mid-lateral*width,base+delta]);polys.extend([tuple(offset+num for num in face) for face in [(0,1,2),(2,1,4),(0,2,3),(3,2,4)]]);tones.extend([5 if kind=='花' and height>.76 and rand(0,1)<.22 else random.choice([0,1,1,2,2,3,4])]*4)
 obj=mesh(kind,verts,polys,leaves[0]);obj.hide_render=True;obj.hide_set(True)
 for mat in leaves[1:]:obj.data.materials.append(mat)
 for poly,tone in zip(obj.data.polygons,tones):poly.material_index=tone
 return obj.data
clusters={kind:cluster(kind,count) for kind,count in [('柳',310),('芦',80),('花',460),('冠',950)]}
def instance(kind,point,size):
 obj=bpy.data.objects.new(kind,clusters[kind]);scene.collection.objects.link(obj);obj.location=point;obj.rotation_euler.z=rand(0,6.28);obj.scale=(size,size,size*rand(.78,1.26))
rock=bmesh.new();bmesh.ops.create_icosphere(rock,subdivisions=2,radius=1);clusters['岩']=bpy.data.meshes.new('岩');rock.to_mesh(clusters['岩']);rock.free();clusters['岩'].materials.append(stone)
for sign in (-1,1):
 for idx in range(170):
  along=rand(11,52);cross=sign*(8.4+max(0,25-along)*.28)
  instance('芦',pos(along,cross-sign*rand(.35,1.05),.34),rand(.35,1.17));instance('岩',pos(along,cross-sign*.52,.36),rand(.1,.43))
  if idx%3==0:instance('花',pos(along,cross+sign*rand(.8,2),.95),rand(.4,.98))
 for index,along in enumerate([11,19,27,34,43,51,62,70]):
  cross=sign*(10.4+max(0,25-along)*.28);base=pos(along,cross,.45);height=rand(6,11);fork=base+Vector((rand(-.6,.6),rand(-.6,.6),height*.37));rod(base,fork,.37,bark)
  for branch in range(11):
   angle=branch*2.4;end=base+Vector((cos(angle)*rand(1,3.7),sin(angle)*rand(1,3.7),height*rand(.64,1.08)));joint=fork.lerp(end,.54)+Vector((0,0,.82));rod(fork,joint,.145,bark);rod(joint,end,.095,bark,.28)
   for twig in range(5):
    tip=end+Vector((rand(-1.35,1.35),rand(-1.35,1.35),rand(-.8,.95)));rod(end,tip,.033,bark,.18);instance('冠',tip,rand(.82,1.57))
    if index%2==0:
     for strand in range(4):instance('柳',tip+Vector((rand(-.55,.55),rand(-.55,.55),0)),rand(.68,1.55))
for level in range(12):
 for column in range(9):
  center=-5.45+column*2.41;height=16.3+level*4.08
  curtain=material('帘幕',random.choice([(.022,.027,.03),(.085,.075,.06),(.18,.16,.12)]));box((18.96,center,height),(.08,2.03,2.7),curtain)
  for offset in [-.49,.49]:box((19.14,center+offset,height),(.035,.945,2.55),glass,rand(-.009,.009))
  for offset in [-1,0,1]:box((19.2,center+offset,height),(.22,.075,2.74),granite)
  for offset in [-1.34,1.34]:box((19.18,center,height+offset),(.36,2.1,.12),granite)
for sign in (-1,1):
 box((.6,4.35+sign*11.34,70.12),(36.7,.31,.32),granite,0,.035);box((.6+sign*18.15,4.35,70.12),(.31,22.7,.32),granite,0,.035)
box((1,4,71),(8,6,2),granite,0,.08)
for idx in range(8):box((6,1+idx*.72,71),(.8,.54,1.1),brick)
cam=bpy.data.objects.new('湖上长镜头',bpy.data.cameras.new('28mm'));scene.collection.objects.link(cam);scene.camera=cam;cam.data.lens=28;cam.data.clip_end=3000
for frame in range(1,193):
 phase=(frame-1)/191;rise=max(0,(phase-.71)/.29);turn=max(0,(phase-.69)/.31);turn=turn*turn*(3-2*turn);height=2.18+53*rise**2*(2-rise);cam.location=pos(-20+16*phase+36*phase**3,18*rise**2,height);yaw=-.6-2.53*turn;pitch=.061+.04*sin(phase*pi)-.326*turn;cam.rotation_euler=(pi/2+pitch,0,yaw-pi/2);cam.keyframe_insert('location',frame=frame);cam.keyframe_insert('rotation_euler',frame=frame)
scene.use_nodes=True;tree=scene.node_tree;tree.nodes.clear();layers=tree.nodes.new('CompositorNodeRLayers');glow=tree.nodes.new('CompositorNodeGlare');glow.glare_type='FOG_GLOW';wire(layers.outputs[0],glow,0)
if glow.inputs.get('Strength'):glow.inputs['Strength'].default_value=.07
else:glow.mix=-.93
vertical,horizontal=np.mgrid[-1:1:1080j,-1:1:1920j];grain=1-.044*(vertical**2+horizontal**2)+np.random.default_rng(36).normal(0,.012,vertical.shape);image=bpy.data.images.new('暗角与颗粒',1920,1080,float_buffer=True);image.pixels.foreach_set(np.stack((grain,grain,grain,np.ones_like(grain)),axis=-1).astype('f').ravel());image.pack();plate=tree.nodes.new('CompositorNodeImage');plate.image=image;mix=tree.nodes.new('CompositorNodeMixRGB');mix.blend_type='MULTIPLY';mix.inputs[0].default_value=1;wire(glow.outputs[0],mix,1);wire(plate.outputs[0],mix,2);wire(mix.outputs[0],tree.nodes.new('CompositorNodeComposite'),0)
for idx in range(190):
 along=rand(3,46);cross=rand(-6.53,-5.88)
 instance('岩',pos(along,cross,.36),rand(.09,.39))
 if sin(along*.89)+rand(-.6,.6)>.05:instance('芦',pos(along,cross,.37),rand(.35,1.16))
for sector in range(8):
 angle=sector*pi/4;radial=Vector((cos(angle),sin(angle),0));center=Vector((268,56,0));foot=center+radial*3.1
 rod(foot+Vector((0,0,1.28)),foot+Vector((0,0,1.72)),.235,granite,.84);rod(foot+Vector((0,0,1.69)),foot+Vector((0,0,5.24)),.135,wood,.94)
 for idx in range(9):
  bearing=angle+idx*pi/36;direction=Vector((cos(bearing),sin(bearing),0))
  def tile(step):
   phase=step/12;return center+direction*(phase*(4.37+.24*cos(idx*pi/4.5)))+Vector((0,0,8.45-5.29*phase+2.03*phase**2+.42*phase**5*cos(idx*pi/4.5)))
  for step in range(12):rod(tile(step),tile(step+1),.098 if not idx else .043,roof,1)
for layer in range(3):
 ridge=material('远山',[(.142,.205,.248),(.205,.27,.329),(.304,.362,.424)][layer]);verts=[];polys=[]
 for idx in range(301):
  angle=1.75+idx*.009;radius=950+layer*270;altitude=89+layer*46+23*sin(angle*13+layer)+11*sin(angle*29)+5*sin(angle*68+layer)+rand(-3,3)
  for height in (-4,altitude):verts.append((radius*cos(angle),radius*sin(angle),height))
  if idx:polys.append((2*idx-2,2*idx,2*idx+1,2*idx-1))
 mesh('远山轮廓',verts,polys,ridge)
for idx in range(1500):
 angle=rand(2.18,4.03);radius=rand(480,870);instance('冠',(radius*cos(angle),radius*sin(angle),rand(3,12)),rand(7,16))
for obj in list(scene.objects):
 if obj.name.startswith('办公楼') and obj.type=='MESH':
  for slot in obj.material_slots:
   if slot.name.startswith(('色板 ede9dc','色板 eee','墙砖')):slot.material=granite
for sign in (-1,1):
 for offset in [-.5,7.6,14.55]:box((19.44,offset,41.8),(.57,1.06,56.7),granite,0,.065)
 for offset in range(13):box((19.35,4.3,15+offset*4.12),(.38,21.7,.28),granite,0,.025)
 break
scene.frame_set(1);bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'青农大-实景精华.blend'),relative_remap=True)

