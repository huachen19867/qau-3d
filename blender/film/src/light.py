from pathlib import Path
import imageio_ffmpeg as media,subprocess
src=Path('../交付/一叶青农-城阳校区.mp4')
v=src.with_name('一叶青农-轻量版.mp4')
subprocess.run([media.get_ffmpeg_exe(),'-v','error','-y','-i',str(src),'-vf','scale=1280:582:flags=lanczos,setsar=1,pad=1280:720:0:68:black,format=yuv420p','-c:v','libx264','-crf','20','-preset','fast','-threads','6','-profile:v','main','-level','3.1','-maxrate','4000k','-bufsize','7000k','-c:a','aac','-b:a','160k','-movflags','faststart',str(v)],check=True)
print(v.stat().st_size,media.count_frames_and_secs(str(v)))
