import requests,concurrent.futures as cf,re,sys
from pathlib import Path
def get(u):
 name,url=u
 try:
  r=requests.get(url,headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'},timeout=16)
  print(name,r.status_code,len(r.content),flush=True)
  if r.ok: Path("refs/"+name).write_bytes(r.content)
 except Exception as e:print(name,str(e)[:120],flush=True)
def run(d):
 with cf.ThreadPoolExecutor(8) as p: list(p.map(get,d.items()))
if __name__=='__main__':
 run({'assets.json':'https://api.polyhaven.com/assets?t=models','textures.json':'https://api.polyhaven.com/assets?t=textures','hdrs.json':'https://api.polyhaven.com/assets?t=hdris','qau.html':'https://www.qau.edu.cn/channel/xuexiaogaikuang','lib.html':'https://lib.qau.edu.cn/','wiki.html':'https://baike.baidu.com/item/青岛农业大学','search.html':'https://www.baidu.com/s?wd=青岛农业大学+图书馆+主楼+地上+层+米','bing.html':'https://cn.bing.com/search?q="青岛农业大学"+"图书馆"+城阳+楼高','gba.html':'https://tum-lmf.github.io/GlobalBuildingAtlas/','osm.html':'https://www.openstreetmap.org/relation/8448450','trees.json':'https://api.github.com/repos/abpy/vegetation/contents/'})
