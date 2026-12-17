# 青岛农业大学 · 城阳校区 Blender 工程

## 城阳校区 · 两苑漫游交付版

[完整离线包](青农大城阳-离线包.zip) 包含两份网页、工程、成图与精度记录。

打开 [三维漫游](交付/青农大城阳.html) 或 [成图与实拍](交付/仅看成图与实拍.html)，两份均可脱离本目录单独浏览。编辑请用 [本机启动入口](交付/打开青农大城阳.lnk) 或 [Blender 4.5 工程](交付/青农大城阳.blend)。见 [使用与精度](交付/使用与精度.md)、[当前建筑依据](交付/建筑依据.csv) 和 [成图](交付/成图/)。

在本目录重建时先用 Blender 4.5 从 `青农大-轻量.blend` 后台执行 `src/release.py`。它复用 twins.py、axis.py 和 south.py，再应用 east.py、gardens.py 和 dorm_adjust.json。楼体和索引共同读取调整后的 cache/fitted.json。使用 `node src/east_check.mjs` 和 `python src/release_notes.py` 更新对照。按成图文件编号渲染 JPEG 至交付/成图，文件名为城阳-两位帧号。使用 `node src/pack_tour.mjs` 输出网页。默认通过 Edge 编码网页图片，也可用环境变量 QAU_BROWSER 指向 Chromium。重建会覆盖交付版生成文件，个人修改请另存。

## 早期版本 · 两苑细化与南门、虹子湖和西苑

打开 [两苑细化 HTML](青农大-两苑细化.html) 从南门看长花坛、校名石和远处主楼，点「南门俯视」可对照 Esri 影像。「教学楼」和「毓秀桥」可看水面倒影。「内院」与「餐厅」展示西苑推测外观。去掉「西苑推测窗墙」会保留按校图与影像制作的主体和屋顶。去掉「精细树木与倒影」可降低静止时的绘制负担。模型与纹理已嵌在网页里，对照资料和成图仍需同目录 refs、renders 和上级 research 文件夹。

编辑请用 [两苑细化快捷方式](打开青农大两苑细化.lnk) 或在 Blender 里打开 [两苑细化工程](青农大-两苑细化.blend)。集合 15 为西苑推测窗墙，集合 13 为树木。时间轴第 14 到 22 帧对应 [公寓内院](renders/twins-14.jpg)、[餐厅入口](renders/twins-15.jpg)、[主楼](renders/twins-16.jpg)、[门厅](renders/twins-17.jpg)、[西苑俯瞰](renders/twins-18.jpg)、[东苑教学区](renders/twins-19.jpg)、[南门](renders/twins-20.jpg)、[校名石](renders/twins-21.jpg) 和 [湖岸](renders/twins-22.jpg)。还原范围详见 [精度说明](精度说明.md)。

重建时在本目录运行 `blender -b 青农大-轻量.blend --python-exit-code 1 -P src/twins.py` 和 `node src/pack_twins.mjs`。生成器调用 axis.py 与 south.py，依赖原轻量版、校图缓存、本机字体、refs 内的 Poly Haven 材质、tools/package 的 EZ Tree 叶片及上级 Node 依赖。重建覆盖本版生成文件，单独保存个人编辑。渲染图由 Blender 单独输出。

## 东苑中轴精修

从 [精修网页](青农大-中轴精修.html) 打开中轴，选择「正面」「门厅」「旗台」「东苑」检查细部和航拍比例。右侧是固定参考照片，切换地点时更新。浏览器只需 WebGL 2，模型已内嵌，参考照片依赖本地 refs 和上层 research 目录。工程用 [本机快捷方式](打开青农大中轴精修.lnk) 或从 Blender 打开 [中轴精修版](青农大-中轴精修.blend)。第 9 至 13 帧为新增机位。Cycles 成图包括 [门厅](renders/axis-09.jpg)、[旗台](renders/axis-10.jpg)、[正面](renders/axis-12.jpg) 和 [中轴](renders/axis-13.jpg)。

正面参照[青岛农业大学图书馆](https://lib.qau.edu.cn/content/gsgy/40489e78ce0e4c5cb172be87c7707231)的照片，结合[学校航拍](https://www.qau.edu.cn/content/xiaoyuanfengg/85364a052b46436a96ef9097a5915af6)调整台阶、旗杆、石栏和树列。窗格数、石材、楷体字形、树种以及构件尺寸按照片近似，西苑仍为简版，未测量立面精度。

重建时在本目录用 Blender 4.5 后台运行 `blender -b 青农大-轻量.blend --python-exit-code 1 -P src/axis.py`，再执行 `node src/pack_axis.mjs`。依赖 Windows 华文楷体、已有轻量工程、cache/plan.json、原版页面模板和上级 Node 依赖。重建覆盖精修工程和精修网页，请先另存个人编辑。

## 轻量浏览与实景核对

先打开 [轻量三维](青农大-轻量浏览.html)，可在本机 Edge 中切换九个地点，左键旋转、右键平移、滚轮缩放。页面内嵌模型，旁边的对照图片从本目录 refs 和上一级 research 加载。另有 [六图核对](六图核对.html)，专门说明春日版展示图里哪些是配景、哪些有照片参考。

需要编辑时用 [打开青农大轻量版](打开青农大轻量版.lnk)，或从 Blender 文件菜单打开 [青农大-轻量.blend](青农大-轻量.blend)。这份 5.3 MB 的独立文件仅保留 167 个对象、8 个机位和约 34 万个三角面。默认是自由视图，用小键盘 0 切换相机，时间轴第 1 至 8 帧可切换地点。西苑只显示简化体块，东苑非地标窗墙和树冠为示意，适合看布局。原始高细节模型仍保留。

在本目录用 Blender 后台打开春日版并执行 [src/light.py](src/light.py)，再运行 `node src/pack_light.mjs`，可以重建简版和轻量页面。重建会覆盖这两份生成文件，请先另存个人编辑。脚本复用本工程缓存以及 Three.js 和 OrbitControls。

## 春日艺术效果版

在本机使用 [打开青农大春日版](打开青农大春日版.lnk)。也可直接在 Blender 的文件菜单打开 [青岛农业大学-春日.blend](青岛农业大学-春日.blend)。工程约 70 MB，已打包 8 张贴图和 21 张渲染成图。原版和春日版互相独立。本机旧的 Windows 双击关联仍指向已经失效的 Blender 路径，快捷方式直接调用当前可用的 Blender 4.5.12。

[离线影集与资料对照](春日影集.html) · [21 张取景索引](spring/index.jpg) · [两苑全景](spring/28.jpg) · [西苑总图](spring/27.jpg) · [精度说明](精度说明.md)

![春日版取景](spring/preview.jpg)

打开后为第 12 帧的可编辑实体视图。切换至 Rendering 工作区可以直接查看打包的成图，在图像下拉菜单中搜索「成图」切换。Layout 工作区可用时间轴选机位，按 F12 重新渲染。第 1 至 9 帧沿用原版机位，第 10 至 30 帧与影集图号一致。请用小键盘 0 切换相机和自由视图。在大纲视图关闭「远景」「水鸟」和「荷塘」等子集合的相机图标可去除对应配景。

两苑主体在同一场景。东苑包括教学楼组团、文经楼与美术馆、化学楼、体育场、公寓、虹子湖、知音广场和南门中轴等。西苑有三组公寓、餐厅、文体教学活动中心、下沉广场、球场和沿街建筑。西苑分区采用校方平面图，餐厅与公寓外观为推演，影集内有 11 组公开资料对照。

## 原版工程

打开 [青岛农业大学-城阳.blend](青岛农业大学-城阳.blend)。文件约 36 MB，已打包全部 8 张外部贴图。无需安装第三方插件。工作区使用 Blender 4.5.12 LTS。默认是可编辑的实体视图。时间轴第 1 至 9 帧对应九个相机，选中帧后按 F12 渲染。若编辑时显卡压力较大，可暂时在大纲视图中隐藏集合「08 乔灌木」，保留相机图标即可继续出图。

[虹子桥](renders/1.jpg) · [虹子湖](renders/2.jpg) · [西苑](renders/3.jpg) · [图书馆](renders/4.jpg) · [东苑和西苑](renders/5.jpg) · [体育场](renders/6.jpg) · [南门](renders/7.jpg) · [湖岸](renders/8.jpg) · [正北总平面](renders/9.jpg)

![虹子桥与图书馆](renders/1.jpg)

## 可核实的精度

平面核对结果和局限见 [精度说明](精度说明.md)、[影像对照](影像对照.csv) 和 [建筑依据](建筑依据.csv)。文件内也嵌入了精度说明，可用 Blender 文本编辑器打开。建筑依据表的记录单位是楼体分段，包含同名分段和裙楼，不按此表统计独立建筑数。塔楼采用公开地图的 70 米标注，楼层与园林在缺少实测依据处按照片和校图推定。

## 复用

工程复用上一级项目的路网、运动场线位、植被坐标与部分场地细节。Blender 版另建建筑主体、立面、门窗、桥面与栏杆、看台、树木、草坪和材质。两版独立，修改 Blender 不会覆盖沙盘网页。

以本目录为当前目录。已有缓存可直接用 Blender 后台执行 [campus.py](src/campus.py)，会同时载入 [detail.py](src/detail.py)，输出同名工程与建筑依据表。若在 Blender 里手工修改过模型，请另存后再重新生成。使用本机便携版的 PowerShell 命令如下。

```powershell
$blender = 'D:\AI\Codex\jijiji\tools\blender-4.5.12\blender.exe'
& $blender -b --factory-startup -t 9 --python-exit-code 1 -P src/campus.py
& $blender -b --factory-startup -t 9 --python-exit-code 1 '青岛农业大学-城阳.blend' -P src/render.py -- 16 1800 1 2 3 4 5 6 7 8 9
```

若上级沙盘更新，使用 Node.js 24 运行 `node src/prepare.mjs` 刷新 cache/plan.json。该脚本从上级模型生成器采集平面参数，依赖该文件的函数结构。升级时需核对输出的楼体与树位数量。使用 `python src/check_scale.py` 可按记录的像素和局部坐标重算对照表，模型移动后应同步更新脚本里的对应点。核对用影像位于上级 research/context.jpg。

技术记录见 [技术日志](../技术日志.md)。

## 春日版再生成

仅在需要复建时执行。下面的命令会覆盖春日版及其成图。请先另存手工修改。以本目录为当前目录，沿用上面定义的 $blender。只打开现有工程无需运行脚本。

```powershell
& $blender -b --factory-startup -t 11 --python-exit-code 1 '青岛农业大学-城阳.blend' -P src/spring.py -P src/render_spring.py -- 14 1280 (10..30)
& $blender -b --factory-startup --python-exit-code 1 '青岛农业大学-春日.blend' -P src/finish.py
& $blender -b --factory-startup --python-exit-code 1 '青岛农业大学-春日.blend' -P src/check_release.py
node src/gallery.mjs
```

[spring.py](src/spring.py) 读取原工程并复用其米制几何函数，加载 [waterlife.py](src/waterlife.py) 和 [districts.py](src/districts.py)。生成器需要当前工作区的缓存与字体，影集缩略页使用上级项目的 playwright-core 和本机 Edge。影集在本机离线使用，若要独立携带工程，单独复制春日版 blend 即可。网页依赖同目录 spring、refs 和上级目录中的 research/campus.jpg，复制网页时请保留目录结构。


[东苑同视角对照](东苑同视角对照.jpg) 将学校航拍局部与轻量模型以近似相同视角上下排列。网页右侧资料随地点切换，左侧相机的缩放与旋转独立。




