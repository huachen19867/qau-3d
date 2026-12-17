from pathlib import Path
import bpy,sys
s=bpy.context.scene
samples,w,*views=sys.argv[sys.argv.index('--')+1:]
s.render.resolution_x=int(w);s.render.resolution_y=int(w)*3//5
s.cycles.samples=int(samples)
s.render.use_persistent_data=True
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=97
for i in views:
 s.frame_set(int(i))
 s.render.filepath=bpy.path.abspath('//renders/'+('draft-' if int(w)<1200 else '')+str(i)+'.jpg')
 bpy.ops.render.render(write_still=True)
