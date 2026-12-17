import bpy,sys,time
from mathutils import Vector
scene=bpy.context.scene
render=scene.render
render.engine=sys.argv[-1]
render.resolution_x,render.resolution_y,render.resolution_percentage=1920,1080,100
render.use_persistent_data=True
scene.eevee.use_raytracing=True
scene.eevee.taa_render_samples=8
scene.cycles.device='CPU'
scene.cycles.samples=24
scene.cycles.use_denoising=True
scene.cycles.denoiser='OPENIMAGEDENOISE'
scene.cycles.max_bounces=3
scene.timeline_markers.clear()
bpy.ops.object.camera_add(location=(185,174,44))
scene.camera=cam=bpy.context.object
cam.data.lens=40
cam.data.clip_end=4000
cam.rotation_euler=(Vector((0,0,22))-cam.location).to_track_quat('-Z','Y').to_euler()
render.image_settings.file_format='JPEG'
render.filepath='bench_'+render.engine+'.jpg'
import os
render.filepath=os.path.abspath(render.filepath)
for index in range(2):
    cam.location.x+=0.1
    start=time.perf_counter()
    bpy.ops.render.render(write_still=True)
    elapsed=time.perf_counter()-start
    print('BENCH',render.engine,index,elapsed,flush=True)
    if elapsed>45 and render.engine=="CYCLES": break
