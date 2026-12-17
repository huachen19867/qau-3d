import requests,pathlib,concurrent.futures,json
def grab(p):
 n,x,z,w,size=p
 f=pathlib.Path('refs/'+n+'.jpg')
 if f.exists():return
 try:
  r=requests.get('https://services.arcgisonline.com/arcgis/rest/services/World_Imagery/MapServer/export',params=dict(bbox=','.join(map(str,[120.382+(x-w)/89800,36.33-(z+w)/110970,120.382+(x+w)/89800,36.33-(z-w)/110970])),bboxSR=4326,imageSR=3857,size=f'{size},{size}',format='jpg',f='image'),timeout=18)
  print(n,r.status_code,len(r.content))
  if r.content[:2]==b'\xff\xd8':
   f.write_bytes(r.content)
   f.with_suffix('.json').write_text(json.dumps(dict(href=r.url,x=x,z=z,half=w,size=size)))
 except Exception as ex:print(str(ex)[:80])
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(grab,[('north',1135,640,270,1240),('sport',831,819,145,870),('research',520,1090,235,1240),('gallery',1278,1322,109,872),('agronomy',1260,1060,180,1080)]))


