# 青岛农业大学 · 城阳校区三维校园与实景航拍演进（qau-3d）

> **在线成片**：[《一叶青农》在线播放](https://huachen19867.github.io/qau-campus-film/) · [《一叶青农》发布仓库](https://github.com/huachen19867/qau-campus-film)  
> **本仓库说明**：收录从 OSM 地理测绘、Three.js 三维沙盘与首版 55 秒航拍影片，一路迭代到 **Blender 4.5 EEVEE Next 光追（`aerial_v2`）** 与 **Blender Cycles + PolyHaven 4K HDRI/真实扫描 PBR 贴图（`hero_cycles`）** 的完整源码、精度依据、提示词、技术日志与视觉对照样片。大体积 `.blend/.mp4/.wav/.exr/.glb` 及离线单文件 HTML 均通过 `.gitignore` 排除。

## 实景化三代演进对照（Three.js → EEVEE Next → Cycles 真光追 + 真实扫描 PBR）

1. **终极实景突破（`blender/hero_cycles/`：Cycles 真光追 + PolyHaven 4K 云天 EXR + 5 套扫描 PBR 照片贴图）**  
   将近中景毓秀桥、虹子湖水线与湖心亭重做为真实风化石作、物理水体与垂柳芦苇，近景穿桥质感已跨过实拍级门槛（高空远景仍暴露低模与远山分层）：  
   ![EEVEE 旧版玩具桥 vs Cycles 真实扫描 PBR 对比](blender/hero_cycles/lookdev/eevee_v2_vs_cycles_hero.jpg)

2. **中段工程升级（`blender/aerial_v2/`：Blender 4.5 EEVEE Next 光追 + 332 材质 PBR + 8 段变速航拍运镜）**  
   相比初版 Three.js 网页沙盘，水面、南门树影与黄昏亮灯图书馆显著提升，但程序噪波贴在低模上仍有建筑沙盘感：  
   ![Three.js 旧版 vs Blender 4.5 EEVEE Next 四镜对比](blender/aerial_v2/lookdev/old_vs_new.jpg)

- **新增演进目录**：[Cycles 实景精华脚本与定调](blender/hero_cycles/prompt_hero_cycles.md) · [Cycles 三镜拼图](blender/hero_cycles/lookdev/hero_cycles_3stills.jpg) · [EEVEE 八镜航拍说明](blender/aerial_v2/README.md) · [完整技术日志](技术日志.md)

---

## 本地交付与早期版本索引

[《一叶青农》轻量播放](blender/交付/一叶青农-轻量版.mp4) · [宽银幕原版](blender/交付/一叶青农-城阳校区.mp4) · [封面](blender/交付/一叶青农-封面.jpg) · [影片制作记录](blender/film/README.md)

当前版请打开 [城阳校区三维漫游](blender/交付/青农大城阳.html) 或 [低负担成图与实拍](blender/交付/仅看成图与实拍.html)。两份均为单文件离线网页。可从 [本机快捷方式](blender/交付/打开青农大城阳.lnk) 进入 [Blender 工程](blender/交付/青农大城阳.blend)。更新后的 [使用与精度](blender/交付/使用与精度.md) 包含东苑公寓位置调校与两苑样本对照。

旧版 [两苑细化网页](blender/青农大-两苑细化.html)，从南门进入，可切换 17 个地点。编辑用 [两苑细化 Blender 快捷方式](blender/打开青农大两苑细化.lnk)。西苑外墙为推测，可以单独隐藏。[精度说明](blender/精度说明.md) 区分了资料依据与建模假设。

上一版 [东苑中轴精修](blender/青农大-中轴精修.html)，可对照实拍查看入口、塔楼和虹子广场。编辑用 [中轴精修工程](blender/打开青农大中轴精修.lnk)。旧版保留在 [轻量三维与资料对照](blender/青农大-轻量浏览.html)。需要编辑时可用 [Blender 轻量版](blender/打开青农大轻量版.lnk)。查看 [六图核对](blender/六图核对.html) 可分辨实拍依据与推演部分。

高细节艺术效果版为 [Blender 春日版](blender/青岛农业大学-春日.blend)。本机请用 [打开青农大春日版](blender/打开青农大春日版.lnk)。[打开离线影集](blender/春日影集.html) 可按东苑、西苑、湖畔筛选 21 张渲染，点击地图看取景，或将模型和公开资料并排核对。详见 [Blender 使用说明](blender/README.md) 与 [精度说明](blender/精度说明.md)。

## 早期网页沙盘

双击 [青岛农业大学.html](青岛农业大学.html) 即可离线浏览。场景是春季微缩建筑沙盘，同时呈现东苑和西苑。网页只需要支持 WebGL 2 的现代浏览器。按住左键旋转，右键平移，滚轮缩放，双击场景可移近所点位置。右上角可以切换地标、夕照和净览，单击画面或按 Esc 恢复界面。

[全景](preview/0.jpg) · [东苑](preview/1.jpg) · [西苑](preview/2.jpg) · [虹子桥](preview/3.jpg) · [图书馆](preview/4.jpg) · [虹子湖](preview/5.jpg) · [体育场](preview/6.jpg) · [生活区](preview/7.jpg) · [南门中轴](preview/8.jpg) · [夕照与地标](preview/夕照.jpg)

![东苑与西苑](preview/home.jpg)

## 使用模型

[青岛农业大学.glb](青岛农业大学.glb) 是按建筑和景观命名分组的 glTF 2.0 模型，约定 1 单位为 1 米，Y 朝上，X 向东，Z 向南。材质使用顶点色，林木使用 EXT_mesh_gpu_instancing，请使用支持该扩展及顶点色的导入器。网页中的相机动画、投影、湖面实时反射、地面环境遮蔽和地标界面由浏览器生成。GLB 保留几何、顶点色和静态水面，灯光需在目标软件中设置。

## 建模依据

[学校官网校园地图](https://www.qau.edu.cn/channel/xiaoyuanditu) 的[平面图原图](https://www.qau.edu.cn/userfiles/image/zhuye/2024/04/20240417094651.jpg)用于辨认楼名、两苑分区、宿舍行列和景观节点，原图留在 [research/campus.jpg](research/campus.jpg)。[官网校园风景](https://www.qau.edu.cn/content/xiaoyuanfengg/4474277cc06c4458a1528c57af8a6a0e)及[新闻网校园风光](https://news.qau.edu.cn/channel/xyfg)的实拍参考沿用相邻项目 [实景索引](../qau-campus-film/refs/official_qau_preview.jpg)，重点参照第 10、12、14 至 20、22 张。校名石参考 [南门照片](../qau-campus-film/refs/selected/01_qau_gate_stone_library.jpg)，字形用本机华文行楷近似。

校园边界来自 [OpenStreetMap 关系 8448450](https://www.openstreetmap.org/relation/8448450)。[本地 OSM 数据](research/osmmap.xml)来自 [OSM API](https://api.openstreetmap.org/api/0.6/map?bbox=120.382,36.309,120.406,36.33)，提取了两苑外轮廓、虹子湖、部分道路和主体建筑基底。原数据与 [提取的平面数据](src/survey.json) 署名 © OpenStreetMap contributors，适用 [ODbL 1.0](https://www.openstreetmap.org/copyright)。[Esri World Imagery](https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer) 的公开影像用于目视比对两苑相对位置和楼群朝向。研究用图片未作为贴图嵌入成品，校方及影像提供方保有各自资料权利。三维引擎及其控件、反射和导出模块使用 [Three.js r180](https://github.com/mrdoob/three.js/tree/r180)，附 [MIT 许可证](research/Three-LICENSE.txt)。

## 还原范围

校方示意图中西苑有独立比例尺，三维版按两苑实际地块相对尺度放置。已参照照片单独处理图书馆中轴、白石桥栏、校名石、运动场看台和湖畔亭。宿舍和部分配套楼的位置按校图对应到地块，楼高、窗格、背立面、植物、铺地、停放车辆等采用美术估算。场景只做建筑外观，地形简化，未逐栋现场测量，不宜用于施工或实地导航。

## 继续修改

用 Node.js 24 在本目录执行 `npm ci`，随后执行 `npm run build` 重建单文件网页和 GLB。已有依赖时只需后一个命令。修改 [模型生成器](src/model.mjs) 可调整建筑与植物，修改 [浏览器场景](src/viewer.mjs)、[湖面](src/water.mjs) 和 [界面](src/page.html) 可调整展示。已有 [平面数据](src/survey.json) 和 [校名轮廓](src/glyphs.json)，常规构建无需联网获取地理数据。只有替换原始数据时才需运行 `python geo.py`，依赖 Pillow、fontTools 和 Windows 字体 STXINGKA.TTF。生成预览用 `npm run preview`，依赖已安装的 Edge。

[技术日志](技术日志.md) 记录数据取舍、实现细节和核验范围。

## Blender 外观复原版

[打开 Blender 工程](blender/青岛农业大学-城阳.blend) · [九张 Cycles 渲染与使用说明](blender/README.md) · [精度和来源](blender/精度说明.md)。此版重新制作建筑与材质，独立于首版沙盘网页和 GLB。



