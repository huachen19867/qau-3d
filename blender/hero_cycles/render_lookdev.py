from pathlib import Path
import json,time,sys,subprocess
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'lookdev'
BLENDER=ROOT.parents[3]/'jijiji/tools/blender-4.5.12/blender.exe'
STILLS={1:'hero_01_bridge',96:'hero_02_arch_pavilion',192:'hero_03_library_reveal'}
def launch(samples=64,clip=False):
 subprocess.run([str(BLENDER),'-b',str(ROOT/'青农大-实景精华.blend'),'--python-exit-code','1','-P',str(Path(__file__).resolve()),'--','clip' if clip else 'still',str(samples)],check=True)
def render():
 import bpy
 mode,samples=sys.argv[sys.argv.index('--')+1:];scene=bpy.context.scene;scene.cycles.samples=int(samples);scene.render.image_settings.file_format='JPEG';scene.render.image_settings.quality=97;scene.render.use_persistent_data=True
 timings={};folder=OUT if mode=='still' else ROOT/'frames'/samples;folder.mkdir(exist_ok=True,parents=True)
 for frame in STILLS if mode=='still' else range(1,193):
  target=folder/((STILLS[frame] if mode=='still' else f'{frame:04d}')+'.jpg')
  if mode=='clip' and target.exists():continue
  start=time.perf_counter();scene.frame_set(frame);temp=target.with_suffix('.partial.jpg');scene.render.filepath=str(temp);bpy.ops.render.render(write_still=True);temp.replace(target);timings[frame]=round(time.perf_counter()-start,3)
  if mode=='still':(folder/'times.json').write_text(json.dumps(timings))
def sheets():
 from PIL import Image,ImageDraw
 images=[Image.open(OUT/(name+'.jpg')).convert('RGB') for name in STILLS.values()];old=Image.open(ROOT.parent/'aerial_v2/lookdev/still_02_bridge_lake.jpg')
 for name,group in [('hero_cycles_3stills',images),('eevee_v2_vs_cycles_hero',[old,images[0],images[2]])]:
  sheet=Image.new('RGB',(1600,2700));draw=ImageDraw.Draw(sheet)
  for index,image in enumerate(group):
   assert image.size==(1920,1080);sheet.paste(image.resize((1600,900),Image.Resampling.LANCZOS),(0,index*900));draw.text((24,index*900+20),'EEVEE   /   V2' if image is old else 'CYCLES   /   %03d'%list(STILLS)[images.index(image)],fill='white',stroke_width=2,stroke_fill='black',font_size=21)
  sheet.save(OUT/(name+'.jpg'),quality=96)
if __name__=='__main__':
 if 'bpy' in sys.modules or '--' in sys.argv:render()
 else:
  if '--sheets' not in sys.argv:launch()
  sheets()
