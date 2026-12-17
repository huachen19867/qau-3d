from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import math,subprocess,sys,imageio_ffmpeg
ff=imageio_ffmpeg.get_ffmpeg_exe()
S=3
W,H=1920,872
brush='assets/MaShanZheng-Regular.ttf'
roman='C:/Windows/Fonts/times.ttf'
def art(end=False):
 im=Image.new('RGBA',(W*S,H*S))
 d=ImageDraw.Draw(im)
 def letters(s,y,x,size,gap,font,c):
  f=ImageFont.truetype(font,size*S)
  lengths=[f.getlength(k) for k in s]
  l=x*S-(sum(lengths)+S*gap*(len(s)-1))/2
  for k,z in zip(s,lengths):
   d.text((l,y*S),k,font=f,anchor='lm',fill=c)
   l+=z+gap*S
 def line(l,c,w=1):d.line([(int(x*S),int(y*S)) for x,y in l],fill=c,width=int(w*S))
 if not end:
  ink='#182f32'
  letters('一叶青农',170,442,131,10,brush,ink)
  d.rounded_rectangle(tuple(i*S for i in (740,127,785,215)),radius=5*S,fill='#a13323')
  for i,k in enumerate('城阳'):
   letters(k,147+i*41,762,39,0,brush,'#fff1cd')
  letters('QINGDAO AGRICULTURAL UNIVERSITY',278,475,23,4.8,roman,ink)
 else:
  gold='#ffdf99';ivory='#fff8e7'
  for i in range(-14,15):
   a=i/14
   r=(1-.23*math.exp(-abs(i)*1.6)-a*a*.14+math.sin(6*i)*.03)*69
   line([(960,299),(960+r*math.sin(1.23*a),299-r*math.cos(a*1.23))],gold,1.65)
  line([(960+13*u**2,298+24*u) for u in [i/15 for i in range(16)]],gold,2.1)
  line([(735,284),(871,284)],gold,1.3);line([(1049,284),(1185,284)],gold,1.3)
  letters('青岛农业大学',417,960,142,12,brush,ivory)
  letters('QINGDAO AGRICULTURAL UNIVERSITY',551,960,32,7.65,roman,ivory)
  letters('城阳校区',633,960,30,16,'C:/Windows/Fonts/STSONG.TTF',gold)
 im=im.resize((W,H),Image.Resampling.LANCZOS)
 im.save('assets/end.png' if end else 'assets/title.png')
 return im
a,b=art(),art(True)
def preview(frame,im,dark=False):
 pic=Image.open('cache/'+frame+'.jpg').convert('RGBA')
 if dark:pic=Image.blend(pic,Image.new('RGBA',pic.size,'#0c1c25'),.55)
 Image.alpha_composite(pic,im).convert('RGB').resize((1152,523),Image.Resampling.LANCZOS).save('cache/'+frame+'-type.jpg',quality=94)
def still(file,sec,dest):
 subprocess.run([ff,'-loglevel','error','-y','-ss',str(sec),'-i',file,'-frames:v','1','-q:v','2',dest],check=True)
if 'proof' in sys.argv:
 still('cache/cut03.mp4',2,'cache/lake.jpg')
 preview('lake',a)
 still('cache/cut12.mp4',5.8,'cache/dusk.jpg')
 preview('dusk',b,True)
 sys.exit()
Path('cache/sequence.txt').write_text(''.join(f"file 'cut{i:02}.mp4'\n" for i in range(13)),encoding='ascii')
v=Path('../交付/一叶青农-城阳校区.mp4')
graph="""[0:v]settb=1/24,setpts=N,setsar=1,fade=t=out:st=51.35:d=2.95:color=0x0d1a1e,fade=t=out:st=54.3:d=0.66[foot];
[1:v]format=yuva444p,fade=t=in:st=15.20:d=0.84:alpha=1,fade=t=out:st=18.84:d=0.8:alpha=1[t];
[2:v]format=yuva444p,fade=t=in:st=51.72:d=0.86:alpha=1,fade=t=out:st=54.19:d=0.76:alpha=1[e];
[foot][t]overlay=0:'max(0,14*pow(max(0,1-(t-15.2)/1.7),3))':enable='between(t,15.17,19.7)':shortest=1[op];
[op][e]overlay=shortest=1:enable='gte(t,51.7)',format=yuv420p[out]"""
args=[ff,'-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i','cache/sequence.txt']
for f in ['title','end']:args+=['-loop','1','-framerate','24','-i','assets/'+f+'.png']
args+=['-i','assets/一叶青农.wav','-filter_complex',graph,'-map','[out]','-map','3:a','-t','55','-r','24','-c:v','libx264','-crf','16','-preset','fast','-threads','6','-profile:v','high','-level','4.1','-maxrate','18M','-bufsize','28M','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart','-metadata','title=一叶青农 | 青岛农业大学城阳校区','-metadata','comment=城阳校区三维模型演绎 · 非实拍',str(v)]
subprocess.run(args,check=True)
still(str(v),17.5,'../交付/一叶青农-封面.jpg')
