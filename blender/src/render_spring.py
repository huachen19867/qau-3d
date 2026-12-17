from pathlib import Path
import bpy,sys
s=bpy.context.scene
samples,w,*views=sys.argv[sys.argv.index('--')+1:]
s.render.resolution_x=s.render.resolution_y=int(w)
s.cycles.samples=int(samples)
s.render.use_persistent_data=True
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=97
print('CHECK',len(s.objects),len(bpy.data.meshes),len(bpy.data.materials),len(s.timeline_markers),s.frame_current,[x.filepath for x in bpy.data.images if x.source=='FILE' and not x.packed_file],flush=True)
for i in views:
 s.frame_set(int(i))
 s.render.filepath=bpy.path.abspath(('//cache/test-' if int(w)<1200 else '//spring/')+str(i)+'.jpg')
 bpy.ops.render.render(write_still=True)
