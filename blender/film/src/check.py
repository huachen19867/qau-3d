import subprocess,imageio_ffmpeg
from pathlib import Path
from PIL import Image
ff=imageio_ffmpeg.get_ffmpeg_exe()
p=Path('../交付/一叶青农-城阳校区.mp4')
print('bytes',p.stat().st_size)
proc=subprocess.run([ff,'-hide_banner','-nostats','-i',str(p),'-vf','scale=480:218,select='+'+'.join(f'eq(n\\,{round(t*24)})' for t in [1.2,3,8,12.4,13.6,17,21,24,26,29,31,35,41,45,48,51.2,52.8,53.9])+',tile=3x6','-fps_mode','vfr','-q:v','2','-update','1','-y','cache/film.jpg','-vn','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],capture_output=True)
log=proc.stderr.decode('utf8','replace')
Path('cache/verify.txt').write_text(log,encoding='utf8')
print(log[:1100],log[-790:])
print('frames and duration',imageio_ffmpeg.count_frames_and_secs(str(p)))
