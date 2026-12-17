from pathlib import Path
import bpy,sys,math,random,os
from mathutils import Vector
ROOT=Path(__file__).resolve().parent
os.chdir(ROOT)
sys.path.insert(0,str(ROOT))
import shots
scene=bpy.context.scene
render=scene.render
render.engine='BLENDER_EEVEE_NEXT'
render.resolution_x,render.resolution_y,render.resolution_percentage=1920,1080,100
render.use_border=False
render.use_motion_blur=True
render.motion_blur_shutter=.45
render.film_transparent=False
render.use_sequencer=False
scene.eevee.use_raytracing=True
scene.eevee.taa_render_samples=12
scene.eevee.motion_blur_steps=1
scene.view_settings.view_transform='AgX'
scene.view_settings.look='AgX - Medium High Contrast'
scene.animation_data_clear()
world=bpy.data.worlds.new('胶州湾 · 天光')
world.use_nodes=True
scene.world=world
world['dusk_glow']=0.

def node(kind,**values):
    item=tree.nodes.new(kind)
    for key,value in values.items(): setattr(item,key,value)
    return item

def put(socket,value):
    if isinstance(value,bpy.types.NodeSocket): tree.links.new(value,socket)
    else: socket.default_value=value

def mix(factor,left,right,mode='MIX'):
    blend=node('ShaderNodeMixRGB',blend_type=mode)
    for index,value in enumerate((factor,left,right)): put(blend.inputs[index],value)
    return blend.outputs[0]

def calc(op,left,right):
    mathnode=node('ShaderNodeMath',operation=op)
    put(mathnode.inputs[0],left)
    put(mathnode.inputs[1],right)
    return mathnode.outputs[0]

def key(item,attr,value,frame):
    setattr(item,attr,value)
    item.keyframe_insert(attr,frame=frame)

tree=world.node_tree
sky=node('ShaderNodeTexSky',sky_type='NISHITA',sun_disc=False)
bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=11)
solar=bpy.context.object
solar.name='太阳 · 可见光盘'
solar.visible_shadow=False
solar_mat=bpy.data.materials.new('太阳 · 光晕');solar_mat.use_nodes=True
solar_tree=solar_mat.node_tree
emission=solar_tree.nodes.new('ShaderNodeEmission')
emission.inputs[0].default_value=(1,.62,.24,1);emission.inputs[1].default_value=65
solar_tree.links.new(emission.outputs[0],next(item for item in solar_tree.nodes if item.type=='OUTPUT_MATERIAL').inputs[0])
solar.data.materials.append(solar_mat)
background=next(item for item in tree.nodes if item.type=='BACKGROUND')
ray=node('ShaderNodeTexCoord').outputs['Generated']
dot=node('ShaderNodeVectorMath',operation='DOT_PRODUCT')
put(dot.inputs[0],ray)
disc=calc('GREATER_THAN',dot.outputs['Value'],.99996)
halo=calc('POWER',calc('MAXIMUM',dot.outputs['Value'],0.),360)
put(background.inputs[0],mix(calc('ADD',calc('MULTIPLY',disc,60),halo),sky.outputs[0],(1,.52,.16,1),'ADD'))
for obj in scene.objects:
    if obj.type=='LIGHT': obj.hide_render=True
bpy.ops.object.light_add(type='SUN')
sun=bpy.context.object
sun.data.angle=.022
sun.name='日照 · 海岸'
for frame,alt,az,power,tint,light,glow in [(1,18,-40,4.1,(1,.69,.42),.24,0),(115,18,-39,4.1,(1,.71,.46),.24,0),(250,26,-22,4.7,(1,.84,.66),.21,0),(410,38,8,5,(1,.94,.83),.19,0),(580,40,23,5,(1,.95,.87),.19,0),(730,28,48,4.6,(1,.82,.61),.21,0),(880,10,78,3.7,(1,.52,.22),.31,.04),(960,8,85,3,(1,.46,.19),.32,.25),(1100,5,112,2.5,(1,.39,.12),.34,1),(1200,1.5,128,.28,(1,.39,.2),.12,1.7),(1320,1.5,132,.12,(1,.32,.16),.085,2)]:
    if frame>=1100: az+=14
    angle,rotation=map(math.radians,(alt,az))
    direction=Vector((math.cos(rotation)*math.cos(angle),-math.sin(rotation)*math.cos(angle),math.sin(angle)))
    key(sun,'rotation_euler',(-direction).to_track_quat('-Z','Y').to_euler(),frame)
    key(sun.data,'energy',power,frame)
    key(sun.data,'color',tint,frame)
    key(dot.inputs[1],'default_value',direction,frame)
    key(solar,'location',direction*1450,frame)
    key(solar,'scale',Vector((1,1,1))*(1 if frame<=1100 else .001),frame)
    for attr,value in [('sun_elevation',angle),('sun_rotation',rotation),('air_density',1.06-alt*.003),('dust_density',1.75-alt*.025),('ozone_density',1.4-alt*.01)]: key(sky,attr,value,frame)
    key(background.inputs[1],'default_value',light,frame)
    world['dusk_glow']=float(glow)
    world.keyframe_insert('['+chr(34)+'dusk_glow'+chr(34)+']',frame=frame)

def noise(scale,wind=0):
    tex=node('ShaderNodeTexNoise')
    put(tex.inputs['Vector'],position)
    put(tex.inputs['Scale'],scale)
    put(tex.inputs['Detail'],3.)
    if wind:
        tex.noise_dimensions='4D'
        tex.inputs['W'].driver_add('default_value').driver.expression=f'frame*{wind}'
    return tex.outputs[0]

def existing(socket): return socket.links[0].from_socket if socket.is_linked else tuple(socket.default_value)

for mat in bpy.data.materials:
    if mat==solar_mat: continue
    was_flat=not mat.use_nodes
    mat.use_nodes=True
    tree=mat.node_tree
    shader=next((item for item in tree.nodes if item.type=='BSDF_PRINCIPLED'),None)
    if not shader: print('UNHANDLED',mat.name);continue
    inputs=shader.inputs
    position=node('ShaderNodeNewGeometry').outputs['Position']
    color=tuple(mat.diffuse_color) if was_flat or mat.name.startswith('色板 ') else existing(inputs['Base Color'])
    name=mat.name
    water='反光水面' in name
    glass='窗玻璃' in name
    leaf='复叶' in name
    pavement='铺装' in name or '777772' in name or '999999' in name or '8c3239' in name
    macro=noise(.12,.012 if water else 0)
    micro=noise(4.8 if water else 16,.025 if water else 0)
    bump=node('ShaderNodeBump')
    if inputs['Normal'].is_linked and not (water or glass): put(bump.inputs['Normal'],existing(inputs['Normal']))
    put(bump.inputs['Height'],micro)
    put(bump.inputs['Distance'],.006)
    put(bump.inputs['Strength'],.3)
    put(inputs['Normal'],bump.outputs[0])
    rough=calc('ADD',.4 if pavement else .55,calc('MULTIPLY',micro,.3))
    if leaf:
        info=node('ShaderNodeObjectInfo').outputs['Random']
        color=mix(.7,color,mix(info,(.47,.64,.49,1),(1.35,1.05,.64,1)),'MULTIPLY')
        if 'oak' in name:
            color=mix(calc('GREATER_THAN',info,.975),color,(.67,.34,.022,1))
            color=mix(calc('LESS_THAN',info,.014),color,(.86,.46,.48,1))
        put(inputs['Subsurface Weight'],.055)
    elif glass:
        panes=node('ShaderNodeVectorMath',operation='MULTIPLY')
        put(panes.inputs[0],position);put(panes.inputs[1],(.48,.48,.285))
        cell=node('ShaderNodeVectorMath',operation='FLOOR');put(cell.inputs[0],panes.outputs[0])
        room=node('ShaderNodeTexWhiteNoise');put(room.inputs[0],cell.outputs[0])
        random_value=room.outputs[0]
        color=mix(random_value,(.012,.026,.038,1),(.065,.11,.14,1))
        rough=calc('ADD',.04,calc('MULTIPLY',random_value,.04))
        put(inputs['Metallic'],.38);put(inputs['IOR'],1.52)
        put(bump.inputs['Height'],macro);put(bump.inputs['Distance'],.075)
        kelvin=node('ShaderNodeBlackbody');put(kelvin.inputs[0],calc('ADD',2800,calc('MULTIPLY',random_value,700)))
        put(inputs['Emission Color'],kelvin.outputs[0])
        level=node('ShaderNodeValue').outputs[0]
        driver=level.driver_add('default_value').driver
        var=driver.variables.new();var.name='dusk';var.type='SINGLE_PROP'
        target=var.targets[0];target.id_type='WORLD';target.id=world;target.data_path='["dusk_glow"]'
        driver.expression='dusk*2.3'
        put(inputs['Emission Strength'],calc('MULTIPLY',level,calc('GREATER_THAN',random_value,.68)))
    else:
        if water:
            color=(.009,.066,.056,1);rough=.095
            put(inputs['Metallic'],.24);put(inputs['IOR'],1.333)
            put(bump.inputs['Height'],calc('ADD',noise(.93,.018),calc('MULTIPLY',micro,.23)))
            put(bump.inputs['Distance'],.068);put(bump.inputs['Strength'],.65)
        elif '草坡' in name:
            color=mix(.76,color,mix(macro,(.025,.064,.026,1),(.23,.26,.075,1)))
        shade=node('ShaderNodeAmbientOcclusion',samples=3)
        put(shade.inputs['Distance'],1.4)
        color=mix(.43,color,shade.outputs[0],'MULTIPLY')
        color=mix(.63,color,mix(macro,(.59,.56,.52,1),(1.27,1.25,1.19,1)),'MULTIPLY')
        color=mix(.18,color,micro,'MULTIPLY')
    put(inputs['Base Color'],color);put(inputs['Roughness'],rough)

rng=random.Random(73)
vertices=[];faces=[]
for east in range(-1940,1550,72):
    for north in range(-1670,1760,88):
        if -1030<east<640 and -550<north<980: continue
        height=rng.uniform(9,63)
        offset=len(vertices)
        vertices.extend((east+dx,north+dy,level) for level in (-1,height) for dx,dy in [(0,0),(48,0),(48,19),(0,19)])
        faces.extend(tuple(offset+idx for idx in face) for face in [(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
mesh=bpy.data.meshes.new('远景街区 · 非测绘')
mesh.from_pydata(vertices,[],faces);mesh.update()
mesh.materials.append(bpy.data.materials['构件 · 868783'])
scene.collection.objects.link(bpy.data.objects.new(mesh.name,mesh))
base=next(obj for obj in scene.objects if '中性底板' in obj.name)
base.data.materials[0]=bpy.data.materials['绿地 · 草坡']
shots.build(scene)
scene.use_nodes=True
render.use_compositing=True
scene.view_layers[0].use_pass_mist=True
world.mist_settings.start=20
world.mist_settings.depth=1700
world.mist_settings.falloff='LINEAR'
tree=scene.node_tree
tree.nodes.clear()
layers=node('CompositorNodeRLayers')
haze=node('CompositorNodeMixRGB')
limit=node('CompositorNodeMath',operation='LESS_THAN')
put(limit.inputs[0],layers.outputs['Mist']);put(limit.inputs[1],.9999)
weight=node('CompositorNodeMath',operation='MULTIPLY')
put(weight.inputs[0],layers.outputs['Mist']);put(weight.inputs[1],limit.outputs[0])
put(haze.inputs[0],weight.outputs[0]);put(haze.inputs[1],layers.outputs['Image'])
for frame,tone in [(1,(.59,.56,.48,1)),(460,(.58,.68,.77,1)),(880,(.68,.52,.34,1)),(1100,(.47,.26,.14,1)),(1200,(.055,.081,.14,1))]: key(haze.inputs[2],'default_value',tone,frame)
glare=node('CompositorNodeGlare',glare_type='FOG_GLOW',quality='HIGH')
put(glare.inputs[0],haze.outputs[0])
for label,value in [('Threshold',1.35),('Strength',.15),('Size',.68)]:
    if label in glare.inputs: put(glare.inputs[label],value)
mask=node('CompositorNodeEllipseMask');mask.mask_width=.9;mask.mask_height=.55
blur=node('CompositorNodeBlur',filter_type='GAUSS',size_x=370,size_y=300)
put(blur.inputs[0],mask.outputs[0])
vignette=node('CompositorNodeMixRGB',blend_type='MULTIPLY')
put(vignette.inputs[0],.09);put(vignette.inputs[1],glare.outputs[0]);put(vignette.inputs[2],blur.outputs[0])
put(node('CompositorNodeComposite').inputs[0],vignette.outputs[0])
scene.frame_set(115)
render.filepath='//frames/'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'青农大-实景航拍.blend'),compress=True)
