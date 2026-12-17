from pathlib import Path
import argparse,sys,subprocess,os
ROOT=Path(__file__).resolve().parent
os.chdir(ROOT)
sys.path.insert(0,str(ROOT))
from render_lookdev import render_frames
FRAMES=ROOT/'frames'
OUTPUT=ROOT/'out/一叶青农-实景航拍版-1080p.mp4'
BLENDER=ROOT.parents[3]/'jijiji/tools/blender-4.5.12/blender.exe'

def mux():
    import imageio_ffmpeg
    assets=ROOT.parent/'film/assets'
    command=[imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-y','-framerate','24','-start_number','1','-i',str(FRAMES/'%04d.jpg')]
    for name in ['title','end']:
        command.extend(['-loop','1','-framerate','24','-i',str(assets/(name+'.png'))])
    graph=';'.join(['[1:v]format=rgba,fade=in:st=14:d=0.75:alpha=1,fade=out:st=17.25:d=0.75:alpha=1[title]',
        '[2:v]format=rgba,fade=in:st=51:d=0.85:alpha=1,fade=out:st=54.2:d=0.75:alpha=1[end]',
        '[0:v]fade=out:st=51:d=4[base]',
        '[base][title]overlay=0:(H-h)/2:shortest=1[tmp]',
        '[tmp][end]overlay=0:(H-h)/2:shortest=1,format=yuv420p[video]'])
    temp=OUTPUT.with_suffix('.part.mp4')
    subprocess.run(command+['-i',str(assets/'一叶青农.wav'),'-filter_complex',graph,'-map','[video]','-map','3:a','-t','55','-r','24','-c:v','libx264','-profile:v','high','-preset','slow','-crf','15','-maxrate','45M','-bufsize','90M','-c:a','aac','-b:a','320k','-ar','48000','-metadata','comment=青岛农业大学城阳校区三维演绎，非实拍','-movflags','+faststart',str(temp)],check=True)
    temp.replace(OUTPUT)

def main():
    from PIL import Image
    parser=argparse.ArgumentParser()
    parser.add_argument('--chunk',type=int,default=240)
    parser.add_argument('--render',action='store_true',required=True)
    options=parser.parse_args()
    if options.chunk<1: parser.error('chunk must be positive')
    FRAMES.mkdir(exist_ok=True);OUTPUT.parent.mkdir(exist_ok=True)
    def valid(frame):
        try:
            with Image.open(FRAMES/f'{frame:04}.jpg') as image:
                image.load()
                return image.size==(1920,1080)
        except OSError: return False
    pending=[frame for frame in range(1,1321) if not valid(frame)]
    for offset in range(0,len(pending),options.chunk):
        batch=pending[offset:offset+options.chunk]
        subprocess.run([str(BLENDER),'-b',str(ROOT/'青农大-实景航拍.blend'),'--python-exit-code','1','-P',__file__,'--','worker',*map(str,batch)],check=True)
        if not all(map(valid,batch)): raise RuntimeError('Incomplete batch; resume with the same command')
    mux()

if __name__=='__main__':
    if 'worker' in sys.argv:
        frames=map(int,sys.argv[sys.argv.index('worker')+1:])
        for result in render_frames((frame,FRAMES/f'{frame:04}.jpg') for frame in frames): print(result,flush=True)
    else: main()
