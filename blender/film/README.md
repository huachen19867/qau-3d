# 一叶青农 · 城阳校区

[《一叶青农》在线播放](https://huachen19867.github.io/qau-campus-film/) · [GitHub 公开仓库](https://github.com/huachen19867/qau-campus-film)。独立发布目录为 [publish](publish/)，仅含网页、两版成片、封面和说明。[高清原版直链](https://huachen19867.github.io/qau-campus-film/qau-campus-hd.mp4)。

[宽银幕原版](../交付/一叶青农-城阳校区.mp4)和[轻量版](../交付/一叶青农-轻量版.mp4)均为 55 秒、24 帧每秒的 H.264 / AAC 立体声影片，无需联网或启动 Blender。[封面](../交付/一叶青农-封面.jpg)取自成片 17.5 秒处。[抽帧总览](cache/film.jpg)含 18 个时刻。

## 画面与声音

焦点从银杏叶移至校名石，沿南门中轴向上抬升。10 秒切到水面，穿过毓秀桥，15 秒虹子湖岸出片名。20 秒后按小节切过图书馆、美术馆、文化广场、体育场与东苑，32.5 秒转入西苑。37.5 秒从虹子广场升至主楼，47.5 秒落回夕阳中的湖面。

场景取自[城阳三维漫游](../交付/青农大城阳.html)中与 Blender 工程共用的模型，使用 Three.js 重新布光和逐帧渲染。西苑外墙、部分绿植与楼体细节沿用推演，日照与季节为艺术设计，详见[使用与精度](../交付/使用与精度.md)。成片没有混剪官网实拍。音乐和拟音均由[配乐脚本](src/score.py)生成，保存了 [MIDI](assets/leaf.mid) 和 [48 kHz 混音](assets/一叶青农.wav)。片名和校名用开源书法字体排印，并非官方标准字。

## 本机复用

从本目录运行。需要上级 qau-3d 已安装的 npm 依赖、本机 Playwright Chromium headless shell 1228、Python 3.12 和原有 Gemini 工具目录内的 FluidSynth、GeneralUser GS。Python 使用 Pillow、numpy、scipy、mido 和 imageio-ffmpeg。缓存目录保留了各段的无字幕画面，重做片名和声音时可跳过渲染。

```powershell
node src/render.mjs proof 0,1,2,3,4,5,6,7,8,9,10,11,12 .045,.5,1
python src/overview.py
node src/render.mjs record
python src/score.py
python src/finish.py
python src/light.py
python src/check.py
```

[轨迹](src/paths.mjs)依次使用东、高、南三个坐标，修改一段后可用 node src/render.mjs record 2 只重绘第 3 镜。输出会覆盖制作缓存及同名成片。色调、景深、银杏叶与运动模糊在 [cinema.mjs](src/cinema.mjs) 里设置。影片沿用原场景的材质和资料来源。地图数据 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)。参考 [Three.js BokehShader](assets/BokehShader.js)（[MIT](assets/Three-LICENSE.txt)），使用 [Ma Shan Zheng](https://github.com/google/fonts/tree/main/ofl/mashanzheng)（[OFL](assets/MaShanZheng-OFL.txt)）及 [GeneralUser GS](https://github.com/mrbumpy409/GeneralUser-GS)（[许可](assets/SoundFont-license.txt)）。
