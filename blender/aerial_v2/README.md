# 一叶青农 · 航拍 V2 / Phase 1

先看 [四帧样片](lookdev/aerial_v2_4stills.jpg) 和 [新旧对照](lookdev/old_vs_new.jpg)。[工程](青农大-实景航拍.blend) 使用八台独立相机、时间标记切换，24 fps，共 1320 帧。旧图取自原联系表，并非同分辨率对照。远景为程序化街区占位，不是实测。指定的外部照片缺失，参考了项目内 photo-index.jpg 的校门和楼体以及 south.jpg 的俯视布局，未贴照片充当场景。

## 资产与坐标

[检查数据](scene.json) 保存全部集合、332 个材质、5282 个几何对象的世界包围盒、面数与槽位。包围盒含校外底板，从 (-2400,-1975,-1.75203) 到 (1900,2075,73.1) 米。原校图东、南、高转 Blender 为 (东−835,1230−南,高)。校名石中心 (-2.65,-439.3,1.95)，毓秀桥拱心平面 (225,89)，桥下虹子湖水面约 0.28，亭顶中心 (268,56,8.96)，图书馆裙楼中心约 (0,-12,8)，相连的高塔在模型中名为办公楼，中心 (0.6,4.35)，冠顶高 70。美术馆 (413.6,-53.6)，体育场 (3,419.5)，东苑 3 号公寓 (207,395)，西苑 1 号公寓 (-844,209)。

[净空](clearance.json) 每行是起始帧、最近距离米、最近帧与对象。12/null 表示至少 12 米。按每帧相机中心到评估网格三角面检查，不包含帧间连续扫掠和画面遮挡判断。第二镜末段转向主楼较快，未验证连续播放观感。原生贴图已打包，生成脚本保留叶片透明与砖石纹理。色板启用节点时必须显式继承 diffuse_color。参考源码 blender_anim_reference.py 来自 Blender 官方 v4.5.0 scripts/startup/bl_operators/anim.py，不是运行依赖。

## 本机运行

在本目录用 PowerShell。已有工程可直接打开，不必重建。下列前三行仅设置路径，最后一行须通过样片审批后才执行。

~~~powershell
$blender = 'D:\AI\Codex\jijiji\tools\blender-4.5.12\blender.exe'
$python = '..\..\..\arknights-astra-film\.venv\Scripts\python.exe'
$model = '青农大-实景航拍.blend'
& $python -B render_film.py --render --chunk 240
~~~

同命令续跑，检查 frames 下 JPEG 完整性后跳过可读帧；更改工程后先另存旧帧目录以防混用。输出 out/一叶青农-实景航拍版-1080p.mp4。合成使用原配乐和透明题字，14–18 秒、51–55 秒，H.264 CRF 15 / AAC 320k。未运行全片或封装。

需要重建时运行 `& $blender -b '../交付/青农大城阳.blend' --python-exit-code 1 -P upgrade_scene.py`，会覆盖 V2 工程。样片命令 `& $blender -b $model --python-exit-code 1 -P render_lookdev.py --`，可在末尾指定已有样片中的帧号。仅重拼用 `& $python render_lookdev.py --sheet`。

## 性能与验收

原模型基准：EEVEE Next 8 采样光追首次 55.311 秒，另一次启动 27.244 秒、连续帧 1.086 秒；Cycles CPU 24 采样 OIDN 28.170 / 27.456 秒。详见 eevee.log、warm.log、cycles.log。升级工程 12 采样光追、运动模糊、合成器；最终四帧 138.915 / 4.217 / 3.409 / 3.254 秒，见 lookdev/times.json。首张含着色器编译，后 3 张平均 3.6265 秒。按 6 批各承担一次首帧开销估算 93 分钟，不含封装。旧日志里把冷启动摊到每四帧的投影无效，脚本已修正。仅完成一次复渲，球场偏灰、远景重复、太阳有环边、窗灯过齐，尚不等同实拍。
