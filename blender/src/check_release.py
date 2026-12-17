import bpy
from pathlib import Path
s=bpy.context.scene
print('FILE',bpy.data.filepath,'VERSION',bpy.app.version_string)
print('OBJECTS',len(s.objects),'MESHES',len(bpy.data.meshes),'MATERIALS',len(bpy.data.materials))
print('FIRST',s.frame_current,s.camera.name,'SAMPLES',s.cycles.samples)
assert s.camera.name.startswith('12 ') and s.frame_current==12 and '5.4 m' in s['精度定义']
assert len(s.timeline_markers)==30
for mk in sorted(s.timeline_markers,key=lambda t:t.frame):
 s.frame_set(mk.frame)
 assert s.camera==mk.camera and mk.camera.name.startswith(str(mk.frame).zfill(2))
 print('VIEW',mk.frame,mk.name)
files=[i for i in bpy.data.images if i.source=='FILE' and i.filepath]
print('IMAGES',len(files),'PACKED',sum(bool(i.packed_file) for i in files),'STILLS',sum(i.name.startswith('成图 ') for i in files))
assert all(i.packed_file for i in files)
assert sum(i.name.startswith('成图 ') for i in files)==21
print('FONTS',[f.filepath for f in bpy.data.fonts if f.filepath!='<builtin>'])
for a in ('西苑 1 号公寓','西苑 2 号公寓','西苑 3 号公寓','西苑餐厅','东苑 1 号公寓','文经楼 A','化学楼','美术馆','教学楼 A'):
 o=bpy.data.objects['主体 · '+a];assert not o.hide_render
print('RENDER WORKSPACE',[(s.name,a.spaces.active.image.name) for s in bpy.data.screens for a in s.areas if a.type=='IMAGE_EDITOR' and a.spaces.active.image])
print('PASS')
