"""Run in Blender 4.5 on the lightweight foundation. Reuse the two-district stage without writing it."""
from pathlib import Path
base=Path(__file__).resolve().parents[1]
stage=(base/'src/twins.py').read_text(encoding='utf-8-sig')
out=base/'交付'
out.mkdir(exist_ok=True)
def phase(code):
 exec(compile(code,'src/twins.py','exec'),globals())
stage=stage.replace("tree(4,x-835,z,min", "if 1180<x<1235 and 1202<z<1257 or hypot(x-664,z-1121)<14:continue\n tree(4,x-835,z,min")
phase(stage[:stage.index('# Lights and cameras.')])
for module in ['east','gardens']:
 phase(Path('src/'+module+'.py').read_text(encoding='utf-8-sig'))
phase(stage[stage.index('# Lights and cameras.'):stage.index('S.frame_end=22')])
S.name='青岛农业大学 · 城阳校区'
shots=[
 ('文经楼 · 文化广场',(1099,1326,17),(1265,1322,11),33),
 ('美术馆 · 西北转角',(1206,1219,5.8),(1245,1272,10.3),30),
 ('学术会馆 · 竖向遮阳',(1210,1321,12),(1244,1366,7.8),35),
 ('东苑 · 怡馨路',(1102,855,68),(1114,715,3),26),
 ('东苑 · 公寓窗墙推演',(1073,877,14),(1043,841,11),30),
 ('海都餐厅与博爱餐厅',(1213,764,117),(1210,655,4),22),
 ('化学楼 · 南立面',(539,1496,10),(463,1398,10),35),
 ('工程楼 · 内庭',(1176,1206,64),(1282,1142,6),35),
 ('体育场 · 南入口',(838,1030,37),(838,812,4),46),
 ('文苑桥 · 生物楼',(661.3,1116.6,2.65),(677,1144,3.66),37),
 ('科技楼与信息楼',(595,1340,102),(469,1214,7),27),
 ('文化广场 · 采光屋面',(1132,1445,151),(1284,1320,1),32),
 ('东苑 · 北部屋顶',(1138,831,590),(1138,647,0),27),
 ('西苑 · 生活区',(243,1392,214),(68,1126,0),29),
 ('毓秀桥 · 单拱倒影',(1004,1097,4.7),(1060,1141,3.2),53),
 ('南门与虹子桥',(832,1601,297),(832,1572,1),26),
 ('西苑 · 游园与环阶',(179,1190,49),(115,1118,2),32)]
for i,(name,eye,at,lens) in enumerate(shots,23):
 name=str(i)+' '+name
 ca=camera(name,eye,at,lens);mk=S.timeline_markers.new(name,frame=i);mk.camera=ca
S.frame_end=22+len(shots);S.frame_set(23);S.render.filepath='//成图/城阳-'
S['视觉依据']='城阳校区公开资料外观推演。23–39 帧为新增视角。文经楼一带按校方西、北面照片和屋面影像建模。两苑宿舍立面均为推演，20、21 号位置按校图。西苑文体中心与影像不符。尺寸未实测。'
S['平面差']='校区16处同源影像平面对照差 2.0 至 16.1 米，中位数 4.7 米。东苑公寓19点调校后 2.0 至 7.0 米，中位数 4.0 米。均非实测误差上限。'
for textblock in bpy.data.texts:textblock.name='城阳校区 · 资料范围'
phase(stage[stage.index('for screen in bpy.data.screens:'):stage.index("S['视觉依据']='东苑正面")])
phase(stage[stage.index('for t in bpy.data.texts:'):].replace("root/'青农大-两苑细化.blend'","out/'青农大城阳.blend'").replace('westC,south]','westC,south,arts,science,residence,parks]').replace('15,16,17,18]','15,16,17,18,19,20,21,22]').replace('cache/twins.','cache/release.').replace("if g==0 and mm.name.startswith('色板 96ad75')","if mm==grass"))





