import bpy, math, json
from mathutils import Vector, Quaternion
from mathutils.bvhtree import BVHTree

tracks=[
(168,'南门中轴',(-11,-471,2.2),(-2,-455,3),(-1,-420,39),(-3,-439,2),(-1,-440,2),(0,-10,14),30,1.5),
(336,'毓秀桥',(195,109.52,2.28),(210,99.26,2.05),(239,79.42,2.65),(225,89,2.5),(244,76,2.2),(253,70,4),27,-1.4),
(492,'图书馆',(-65,-80,14),(0,-128,47),(89,-52,85),(0,-15,29),(0,0,28),(9,8,17),30,3),
(648,'体育场',(-70,488,178),(-76,472,160),(40,328,88),(-64,480,0),(0,429,0),(52,40,19),20,-2),
(804,'两苑',(-185,32,109),(-294,65,120),(-418,83,104),(85,133,5),(-350,263,0),(-725,100,10),26,2),
(960,'树梢',(72,-115,25),(150,-88,28),(233,-73,33),(124,-43,12),(225,-10,9),(317,8,13),32,-2),
(1140,'落日',(250,12,85),(275,164,48),(170,192,19),(0,0,29),(0,0,21),(0,0,17),36,2),
(1320,'暮色',(141,164,16),(204,198,35),(271,229,57),(0,0,24),(0,0,19),(0,0,15),38,-1)]

def pose(index,progress):
    end,name,start,mid,finish,first,lead,last,lens,bank=tracks[index]
    phase=progress-.55*math.sin(2*math.pi*progress)/(2*math.pi)
    if index==7: phase=phase*(2-phase)
    if index==3: phase=.45*phase+.55*phase**2
    def curve(left,center,right):
        return Vector(left)*(1-phase)**2+Vector(center)*2*phase*(1-phase)+Vector(right)*phase**2
    point=curve(start,mid,finish)
    target=curve(first,lead,last)
    if index==0:
        rise=max(0,(progress-.61)/.39)
        point.y=-480+22*phase+33*rise**2
        point.z=2.2+1.65*phase+35*rise**2
        target=Vector((-2.6,-439,3.35)).lerp(Vector((0,-8,18)),rise**2)
    if index==1:
        point.z+=max(0,(progress-.79)/.21)**2*6
        reveal=max(0,(progress-.80)/.20)
        point.z+=reveal**2*12
        target.z+=reveal**2*7
        if reveal:
            yaw=-.60-2.18*reveal**2*(3-2*reveal)
            target=point+Vector((math.cos(yaw),math.sin(yaw),.04-reveal*.02))*24
    if index==3:
        tilt=max(0,(progress-.59)/.41)
        target=Vector((0,417,0)).lerp(last,tilt*tilt*(3-2*tilt))
    direction=target-point
    rotation=direction.to_track_quat('-Z','Y') @ Quaternion((0,0,1),math.radians(bank*math.sin(math.pi*progress)))
    return point,rotation,direction.length,lens

def build(scene):
    scene.timeline_markers.clear()
    scene.frame_start,scene.frame_end,scene.render.fps,scene.render.fps_base=1,1320,24,1
    start=1
    paths=[]
    for index,(end,name,*rest) in enumerate(tracks):
        camera=bpy.data.cameras.new(name)
        obj=bpy.data.objects.new(name,camera)
        scene.collection.objects.link(obj)
        scene.timeline_markers.new(name,frame=start).camera=obj
        if start==1: scene.camera=obj
        obj.rotation_mode='QUATERNION'
        camera.clip_start,camera.clip_end=.08,6000
        camera.dof.use_dof=index<2
        camera.dof.aperture_fstop=5.6
        path=[]
        previous=None
        for frame in range(start,end+1):
            point,rotation,distance,camera.lens=pose(index,(frame-start)/(end-start))
            if previous and previous.dot(rotation)<0: rotation.negate()
            previous=rotation
            obj.location,obj.rotation_quaternion=point,rotation
            camera.dof.focus_distance=distance
            camera.dof.keyframe_insert('focus_distance',frame=frame)
            for key in ('location','rotation_quaternion'): obj.keyframe_insert(key,frame=frame)
            path.append(point)
        paths.append((start,path))
        start=end+1
    bpy.context.view_layer.update()
    verify(scene,paths)

def verify(scene,paths):
    obstacles=[]
    for obj in scene.objects:
        if obj.type not in {'MESH','FONT','CURVE'} or obj.hide_render: continue
        bounds=list(zip(*(obj.matrix_world@Vector(corner) for corner in obj.bound_box)))
        obstacles.append((obj,Vector(tuple(map(min,bounds))),Vector(tuple(map(max,bounds)))))
    graph=bpy.context.evaluated_depsgraph_get()
    report=[]
    for start,path in paths:
        best=12.0
        hit=None
        axes=list(zip(*path))
        lower=Vector(tuple(map(min,axes)))
        upper=Vector(tuple(map(max,axes)))
        for obj,low,high in obstacles:
            if any(low[axis]>upper[axis]+best or high[axis]<lower[axis]-best for axis in range(3)): continue
            candidates=[(frame,point) for frame,point in enumerate(path,start) if all(low[axis]-best<=point[axis]<=high[axis]+best for axis in range(3))]
            if not candidates: continue
            evaluated=obj.evaluated_get(graph)
            mesh=evaluated.to_mesh()
            mesh.transform(obj.matrix_world)
            tree=BVHTree.FromPolygons([vert.co[:] for vert in mesh.vertices],[face.vertices[:] for face in mesh.polygons])
            evaluated.to_mesh_clear()
            for frame,point in candidates:
                distance=tree.find_nearest(point,best)[3]
                if distance is not None and distance<best: best,hit=distance,(frame,obj.name)
        report.append((start,best,hit))
    print('CLEARANCE',report,flush=True)
    json.dump(report,open('clearance.json','w',encoding='utf8'),ensure_ascii=False,indent=2)
    if min(row[1] for row in report)<.65: raise RuntimeError('Unsafe route')

if __name__=='__main__': build(bpy.context.scene)
