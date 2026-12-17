"""Attach the actual Cycles stills to the editable scene and refresh survey notes."""
from pathlib import Path
import bpy
root=Path(__file__).resolve().parents[1]
s=bpy.context.scene
s['精度定义']='16 点同源影像平面差中位 5.4 m，范围 2.0–16.1 m。未实测。'
s['取景']='10–30 帧，打开 Rendering 工作区查看已打包的成图。'
s.frame_set(12)
s.render.resolution_x=s.render.resolution_y=1280
s.cycles.samples=14
notes=bpy.data.texts.get('精度说明.md') or bpy.data.texts.new('精度说明.md')
notes.clear();notes.write((root/'精度说明.md').read_text(encoding='utf-8-sig'))
guide=bpy.data.texts.get('00 开始阅读') or bpy.data.texts.new('00 开始阅读')
guide.clear()
guide.write('青岛农业大学 · 城阳校区 | 东苑与西苑\n\n在时间轴切帧，按 F12 渲染。按小键盘 0 切换相机与自由视图。\nRendering 工作区的图像菜单已载入第 10 至 30 帧渲染。\n精度说明和公开影像核对表可在此文本编辑器里查看。\n\n')
for fn in ['影像对照.csv','建筑依据.csv']:
 data=bpy.data.texts.get(fn) or bpy.data.texts.new(fn)
 data.clear();data.write((root/fn).read_text(encoding='utf-8-sig'))
imgs={}
for mk in sorted(s.timeline_markers,key=lambda x:x.frame):
 guide.write(mk.name+'\n')
 if mk.frame<10:continue
 p=root/'spring'/(str(mk.frame)+'.jpg')
 im=bpy.data.images.get('成图 '+mk.name)
 if not im:
  im=bpy.data.images.load(str(p),check_existing=False)
  im.name='成图 '+mk.name;im.pack();im.filepath='//spring/'+p.name
 im.use_fake_user=True;imgs[mk.frame]=im
 assert im.packed_file and tuple(im.size)==(1280,1280)
for sc in bpy.data.screens:
 for a in sc.areas:
  if a.type=='IMAGE_EDITOR' and sc.name.lower().startswith('render'):
   a.spaces.active.image=imgs[12]
  if a.type=='TEXT_EDITOR':a.spaces.active.text=guide
for o in s.objects:
 if o.type=='CAMERA':
  o.data.passepartout_alpha=.97
  if o.name.startswith('12 '):
   s.camera=o
# Aim the edit pivot at the bridge, and keep the opening view in the selected camera.
for a in bpy.context.screen.areas:
 if a.type=='VIEW_3D':
  v=a.spaces.active
  v.region_3d.view_location=(225,89,2.5);v.region_3d.view_distance=56
  v.region_3d.view_perspective='CAMERA'
  v.region_3d.view_camera_zoom=-6
  v.clip_end=8000;v.clip_start=.08
  v.shading.show_shadows=True;v.shading.show_cavity=False
  v.shading.shadow_intensity=.35
  v.overlay.show_overlays=False
bpy.context.preferences.filepaths.save_version=0
assert len(imgs)==21 and len(s.timeline_markers)==30
bpy.ops.wm.save_as_mainfile(filepath=str(root/'青岛农业大学-春日.blend'),compress=True)
print('PACKAGED',len(imgs),[sc.name for sc in bpy.data.screens],flush=True)
