import bpy,json
from mathutils import Vector
scene=bpy.context.scene
rows=[]
for obj in scene.objects:
    if obj.type not in {'MESH','CURVE','FONT'}: continue
    points=[obj.matrix_world@Vector(point) for point in obj.bound_box]
    rows.append([obj.name,[[func(axis) for axis in zip(*points)] for func in (min,max)],len(getattr(obj.data,'polygons',[])),[slot.name for slot in obj.material_slots]])
report=dict(bounds=[[func(axis) for axis in zip(*(row[1][idx] for row in rows))] for idx,func in enumerate((min,max))],collections=[col.name for col in bpy.data.collections],materials={mat.name:list(mat.diffuse_color) for mat in bpy.data.materials},objects=rows)
json.dump(report,open('scene.json','w',encoding='utf8'),ensure_ascii=False)
