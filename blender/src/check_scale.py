"""Visual comparison with public overview imagery, not survey control."""
import json,math,statistics,csv
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parents[1])
d=json.loads(Path('refs/extent.json').read_text());e=d['extent']
def pixel(x,y):
 lon=math.degrees((e['xmin']+(e['xmax']-e['xmin'])*x/d['width'])/6378137)
 lat=math.degrees(math.atan(math.sinh((e['ymax']-(e['ymax']-e['ymin'])*y/d['height'])/6378137)))
 return (lon-120.382)*89800,(36.33-lat)*110970
rows=[
 ('体育场跑道中心',1015,474,838,810.5),
 ('知音广场圆心',1193,670,1014,1006),
 ('东侧足球场中心',1456,694,1270,1030),
 ('虹子桥中心',1013,1119,834,1454),
 ('教学楼B区天窗',1145,967,969,1300),
 ('教学楼D区天窗',1246,969,1073,1300),
 ('文体馆外廓中心',820,616,654.25,945.45),
 ('科技楼外廓中心',639,842,461,1171),
 ('东苑篮球场组中心',1133,435,955,775.5),
 ('东苑 3 号公寓屋面中心',1218,500,1042,835),
 ('东苑 6 号公寓屋面中心',1230,345,1049,671),
 ('东苑 8 号公寓屋面中心',1212,246,1032,577),
 ('西苑 1 号公寓外廓中心',170,682,-9,1021),
 ('西苑 2 号公寓外廓中心',170,772,-8.5,1102),
 ('西苑 3 号公寓外廓中心',180,907,-4.5,1245),
 ('西苑餐厅中心',264,682,81,1019)]
# Read the outer wall extents from the cached plan actually used by Blender.
plan=json.loads(Path('cache/plan.json').read_text(encoding='utf8'))
polys={g['name']:g['p'] for g in plan['buildings'] if g['name'].startswith(('东苑 ','西苑 ')) or g['name'] in ('科技楼','西苑餐厅')}
polys['文体馆']=json.loads(Path('../src/survey.json').read_text(encoding='utf8'))['p']['750']
def correct(row):
 n,u,v,x,z=row
 for key,p in polys.items():
  if n.startswith(key):
   x,z=[round((min(a)+max(a))/2,2) for a in zip(*p)]
   break
 return (n,u,v,x,z)
rows=[correct(row) for row in rows]
err=[]
with open('影像对照.csv','w',encoding='utf-8-sig',newline='') as file:
 w=csv.writer(file);w.writerow(['同名位置','像素横','像素纵','模型东 m','模型南 m','影像东 m','影像南 m','平面差 m'])
 for n,u,v,x,z in rows:
  a,b=pixel(u,v);delta=math.hypot(a-x,b-z);err.append(delta)
  w.writerow([n,u,v,x,z,round(a,1),round(b,1),round(delta,1)])
  print(n,round(delta,1))
print('min/median/rms/max',min(err),statistics.median(err),math.sqrt(statistics.mean(t*t for t in err)),max(err))
