# 虹子湖 · Cycles 镜头
以交付版世界坐标为准，桥心 (225,89)，沿原桥洞东南向穿行，回望原文件标作“办公楼”的 70 米高楼和图书馆裙楼。原始工程无需另存。静帧和成片都依赖本目录 assets，保留相对路径。

在本目录用 PowerShell 运行：

    $blender = 'D:\AI\Codex\jijiji\tools\blender-4.5.12\blender.exe'
    $python = '..\..\..\arknights-astra-film\.venv\Scripts\python.exe'
    & $blender -b --python-exit-code 1 -P build_hero.py
    & $python -B render_lookdev.py

仅重拼图片用 --sheets。验收通过后才运行以下命令：

    & $python -B render_hero_clip.py --samples 48

成功帧以原子重命名写到 frames/采样数，重复运行跳过完成帧。改动场景后请先另存旧帧目录，避免混入旧画面。默认配乐时间为 13–21 秒，按旋律频段能量筛选而非听审，可用 --music-start 修改。成片在 out 下。

素材为本目录预置的 Poly Haven 天空和五套扫描材质。ao.png 不是原厂通道：由位移灰度减去 3、14、40 像素高斯邻域均值的负差估算凹处遮蔽。原指向 qau-campus-film 的照片缺失，校内建筑参照 blender/refs/photo-index.jpg。旧版对照取自 aerial_v2/lookdev/still_02_bridge_lake.jpg，并非同机位 A/B。
