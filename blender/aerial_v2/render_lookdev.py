from pathlib import Path
import time,sys,json,subprocess,os
ROOT=Path(__file__).resolve().parent
os.chdir(ROOT)
OUT=ROOT/'lookdev'
OUT.mkdir(exist_ok=True)
STILLS={115:'01_gate_morning',250:'02_bridge_lake',580:'03_aerial_campus',1100:'04_sunset_beacon'}
PYTHON=ROOT.parents[2]/'arknights-astra-film/.venv/Scripts/python.exe'

def draw():
    from PIL import Image,ImageDraw,ImageFont
    old=Image.open('../film/cache/film.jpg')
    font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',22)
    for compare in [False,True]:
        sheet=Image.new('RGB',(1920,4*586 if compare else 2*586),'#10171b')
        pen=ImageDraw.Draw(sheet)
        for index,(frame,name) in enumerate(STILLS.items()):
            image=Image.open(OUT/f'still_{name}.jpg')
            assert image.size==(1920,1080)
            left,top=(960,index*586) if compare else (index%2*960,index//2*586)
            sheet.paste(image.resize((960,540),Image.Resampling.LANCZOS),(left,top))
            pen.text((left+22,top+556),f'V2    /    {name.replace("_"," ").upper()}     ·     F{frame:04}',font=font,fill='#efe5cd')
            if compare:
                slot=[1,3,9,14][index];east=slot%3*480;north=slot//3*218
                sheet.paste(old.crop((east,north,east+480,north+218)).resize((960,436),Image.Resampling.LANCZOS),(0,top+52))
                pen.text((22,top+556),'ORIGINAL    /    THREE.JS',font=font,fill='#a2b2b8')
        sheet.save(OUT/('old_vs_new.jpg' if compare else 'aerial_v2_4stills.jpg'),quality=96,subsampling=0)

def render_frames(pairs):
    import bpy
    scene=bpy.context.scene
    scene.render.image_settings.file_format='JPEG'
    scene.render.image_settings.quality=98
    for frame,path in pairs:
        scene.frame_set(frame)
        scene.camera=max((mark for mark in scene.timeline_markers if mark.frame<=frame),key=lambda mark:mark.frame).camera
        scene.render.filepath=str(path.with_suffix('.part.jpg'))
        start=time.perf_counter()
        bpy.ops.render.render(write_still=True)
        os.replace(scene.render.filepath,path)
        elapsed=time.perf_counter()-start
        print('FRAME',frame,scene.camera.name,elapsed,flush=True)
        yield frame,elapsed

if __name__=='__main__':
    if '--sheet' in sys.argv: draw()
    else:
        args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
        selected=list(map(int,args)) or list(STILLS)
        record=OUT/'times.json'
        times=json.loads(record.read_text()) if record.exists() else {}
        for frame,elapsed in render_frames([(frame,OUT/f'still_{STILLS[frame]}.jpg') for frame in selected]):
            times[str(frame)]=elapsed
            record.write_text(json.dumps(times,indent=2))
        if len(selected)>1:
            steady=sum(times[str(frame)] for frame in selected[1:])/(len(selected)-1)
            print('Warm seconds/frame:',steady,'Estimated hours at 240 frames/chunk:',(steady*1314+times[str(selected[0])]*6)/3600)
        subprocess.run([str(PYTHON),__file__,'--sheet'],check=True)
