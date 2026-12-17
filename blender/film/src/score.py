"""一叶知秋 / original score in G, 22 measures. Run from film/."""
from pathlib import Path
import mido as m, random, subprocess
from scipy.io import wavfile
from scipy import signal
import numpy as np
rng=random.Random(921)
sr=48000
sf=Path('../../../Gemini/refs/GeneralUser-GS/GeneralUser-GS.sf2')
exe=next(Path('../../../Gemini/tools/fluidsynth').rglob('fluidsynth.exe'))
mid=m.MidiFile(ticks_per_beat=480)
tr=m.MidiTrack();mid.tracks.append(tr)
tr.append(m.MetaMessage('set_tempo',tempo=625000))
events=[]
def emit(b,ch,kind,**kw):
 events.append((max(0,round(b*480)),m.Message(kind,channel=ch,**kw)))
def note(c,t,n,d,v):
 if not n:return
 k=t+rng.uniform(-.012,.012)
 emit(k,c,'note_on',note=n,velocity=max(1,v+rng.randint(-3,3)))
 emit(k+d,c,'note_off',note=n,velocity=0)
# grand piano, legato, harp, celli, solo horn, short strings, glock, violin section, bass, kit
for c,(program,vol,pan,rev) in enumerate([(0,101,64,57),(49,72,48,72),(46,83,85,68),(42,64,77,47),(60,61,49,64),(45,70,77,46),(10,54,68,82),(48,63,54,64),(43,62,66,41),(0,76,62,56)]):
 emit(0,c,'program_change',program=program)
 for control,value in [(7,vol),(10,pan),(91,rev)]:emit(0,c,'control_change',control=control,value=value)
h={
'G':[43,50,55,59,62,69],'D':[38,45,54,57,62,64],'E':[40,47,55,59,62,67],
'C':[36,43,52,55,59,62],'B':[35,42,50,54,59,62],'A':[33,40,48,55,60,64],
'F':[42,45,50,57,62,66],'L':[35,43,50,55,59,62],'S':[38,45,55,57,62,67]}
bars='G F E C A L C D E B C G A E S C D E C G D G'.split()
mel=[
 [(0,79,1.38),(1.5,81,.45),(2,83,2.3)],[(.5,81,.8),(1.5,78,.45),(2,74,1.45)],
 [(0,76,1.47),(1.5,79,.45),(2,83,1.43),(3.5,86,.45)],[(0,84,1.9),(2,83,.95),(3,79,.92)],
 [(0,81,2.7),(3,76,.85)],[(0,74,1.42),(1.5,76,.4),(2,79,1.45),(3.5,81,.46)],
 [(0,83,.94),(1,79,1.4),(2.5,76,.48),(3,74,.93)],[(0,78,1.9),(2,81,1.4),(3.5,78,.45)],
 [(0,79,1.42),(1.5,81,.43),(2,83,.9),(3,86,.87)],[(0,90,1.4),(1.5,86,.39),(2,83,1.44),(3.5,81,.44)],
 [(0,79,.94),(1,76,.92),(2,79,1.38),(3.5,81,.4)],[(0,83,1.45),(1.5,86,.45),(2,91,1.9)],
 [(0,88,1.45),(1.5,86,.43),(2,84,.9),(3,83,.9)],[(0,83,1.9),(2,79,1.4),(3.5,76,.4)],
 [(0,81,1.42),(1.5,79,.43),(2,78,.9),(3,74,.49),(3.5,78,.41)],
 [(0,79,1.45),(1.5,81,.48),(2,83,.91),(3,84,.9)],[(0,86,1.9),(2,90,.93),(3,93,.91)],
 [(0,95,1.43),(1.5,93,.45),(2,91,.92),(3,86,.91)],[(0,88,1.41),(1.5,86,.43),(2,84,.95),(3,83,.93)],
 [(0,83,1.44),(1.5,81,.46),(2,79,1.8)],[(0,78,1.42),(1.5,74,.49),(2,81,1.73)],
 [(0,79,3.68)]]
for i,(key,line) in enumerate(zip(bars,mel)):
 a=h[key];t=i*4
 v=[58,51,64,59,54,61,64,61,70,68,69,77,74,69,76,81,84,86,76,59,51,56][i]
 for j,n,d in line:
  note(0,t+j,n,d,v+(4 if j==0 else -4))
  if i in [0,2,5,11,15,19,21] and j==0:note(6,t+j+.025,n,2.2,49)
  if 8<=i<19:note(7,t+j,n-12,d+.03,v-17)
 note(0,t,a[0],3.6,v-9)
 for k in [2,3,4]:
  note(1,t+.025*k,a[k],3.84,max(20,v-27))
 if i in [0,1,19,20,21]:
  for j,k in enumerate([1,2,3,4]):
   note(0,t+j*(.07 if i==21 else .49),a[k],2.27,v-17)
 else:
  for j,k in enumerate([1,2,3,4,5,4,3,2]):
   note(2,t+.5*j,a[k]+(12 if k>1 else 0),.78,v-14+(6 if j%4==0 else 0))
  note(3,t,a[0]+12,3.75,v-18)
  if i>=7:
   note(8,t,a[0],1.86,v-12);note(8,t+2,a[1],1.8,v-20)
   for j in [0,.75,1.5,2,2.75,3.5]:
    note(5,t+j,a[2 if j%1==0 else 3],.29,v-14)
  if i>=10:
   note(4,t,a[3],3.62,v-15)
  if i>=8:
   for j in [0,2.5]:note(9,t+j,41,.8,v-10)
   for j in [1,3]:note(9,t+j,37,.22,44)
   if i in [10,14,16,18]:
    for j in range(4):note(9,t+3+j*.25,47-j,.22,43+j*8)
 if i in (2,6,8,11,15,17,19):note(9,t,49,2.5,40 if i<10 else 52)
prev=0
for pos,e in sorted(events,key=lambda kv:kv[0]):
 e.time=pos-prev;tr.append(e);prev=pos
mid.save('assets/leaf.mid')
subprocess.run([str(exe),'-ni','-r',str(sr),'-g','.44','-o','synth.reverb.room-size=0.79','-o','synth.reverb.level=0.46','-F','cache/music.wav',str(sf),'assets/leaf.mid'],check=True)
hz,raw=wavfile.read('cache/music.wav')
assert hz==sr
N=55*sr
x=np.zeros((N,2));x[:min(len(raw),N)]=raw[:N]/32768
print('dry peak',abs(x).max())
x*=.126/x.std()
noise=np.random.default_rng(423)
def dur(sec):return np.arange(round(sr*sec))/sr
def air(t,lo,hi):
 y=signal.sosfilt(signal.butter(3,[lo,hi],btype='band',fs=sr,output='sos'),noise.standard_normal(len(t)))
 return y/np.std(y)
def add(s,y,p=.5):
 i=int(sr*s);j=min(N-i,len(y))
 x[i:i+j,0]+=y[:j]*np.sqrt(1-p)
 x[i:i+j,1]+=y[:j]*np.sqrt(p)
def breeze(s,d,vol,f,p):
 t=dur(d)
 env=np.sin(np.pi*t/d)**2
 add(s,vol*env*(air(t,100,f)*.63+air(t,1500,5100)*.195),p)
for cut in (5,10,13.35,15,20,27.5,30,32.5,37.5,42.5,47.5):
 t=dur(2.4)
 big=cut in (5,15,27.5,37.5,42.5,47.5)
 breeze(cut-1.48,2.55,.035 if big else .018,650,.31)
 breeze(cut-.97,1.95,.021,920,.76)
 if big:
  add(cut,(np.sin(2*np.pi*(48.999*t-1.35*np.exp(-26*t))))*np.exp(-t*3.2)*(.24 if cut!=47.5 else .16)*(1-np.exp(-t*132)))
for p in (.17,.83):
 for start,length in [(0,6),(9,11),(47,8)]:
  t=dur(length)
  add(start,.012*air(t,280,1520)*np.sin(np.pi*t/length)**1.1*(.7+.24*np.sin(t*4+p*7)+.13*np.cos(t*7)),p)
for s in [.4,1.29,11.1,12.24,50,51.55]:
 t=dur(1.4)
 add(s,air(t,2000,6900)*(.55+.39*np.cos(t*31))*.014*np.sin(np.pi*t/1.4)**2,.76 if s<1 or s>50 else .23)
for s,pan in [(2.88,.22),(4.1,.83),(16.17,.76),(49,.27)]:
 for j in range(3):
  t=dur(.136+.046*j)
  y=np.sin(2*np.pi*((2370-190*j)*t+380*t*t+15*np.sin(9*t)))*np.sin(np.pi*t/t[-1])**3
  add(s+.25*j,y*.011,pan)
x*=np.interp(dur(55),[0,.34,52.65,54.6,55],[0,1,1,.21,0])[:,None]
x=np.tanh(x*1.42)*.875
wavfile.write('assets/一叶青农.wav',sr,np.rint(x*32767).astype('int16'))
