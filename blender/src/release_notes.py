"""Derive the final point comparison and building schedule without overwriting past versions."""
import csv,json,os
from pathlib import Path
os.chdir(Path(__file__).resolve().parents[1])
s=Path('src/check_scale.py').read_text(encoding='utf-8-sig')
s=s.replace("plan=json.loads(Path('cache/plan.json').read_text(encoding='utf8'))","plan={'buildings':json.loads(Path('cache/fitted.json').read_text(encoding='utf8'))}")
exec(compile(s.replace("open('影像对照.csv'","open('交付/校区点位对照.csv'"),'src/check_scale.py','exec'))
with open('建筑依据.csv',encoding='utf-8-sig') as f:rows=list(csv.reader(f))
adjust=json.loads(Path('src/dorm_adjust.json').read_text(encoding='utf-8-sig'))
for row in rows[1:]:
 n=row[0]
 if n=='美术馆':row[1:]=['校图、OSM 与展厅屋顶影像','未核','不适用','19.11 / 16.56','展厅西面与西北角有实拍','两种展厅外壳标高按照片比例推演']
 if n=='学术会馆':row[1:]=['校图与屋顶影像','2','未核','14.40','西立面有实拍','OSM 层数，挑高外壳按照片推演']
 if n.startswith('东苑 '):
  if n.split()[1] in adjust:row[1]='校图分区与北部影像调整'
  if n.split()[1] in ['20','21']:row[1]='仅校图，影像中无法确认'
  row[5]='宿舍区远景，单楼立面推演'
 if n.startswith('西苑文体'):row[1]='按校方平面图，影像有差异'
 if n.startswith('文经'):row[5]='西面与西北角有实拍，背面推演'
 if n=='化学楼':row[5]='校方河岸实拍，开间按比例推演'
with open('交付/建筑依据.csv','w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rows)

