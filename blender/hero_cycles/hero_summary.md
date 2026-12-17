老板，第一阶段已完成，**只渲染了指定的三个帧号，做了一轮精修，没有启动全片渲染。** 原有三个工程目录均未修改。

**直接看效果**

[三张高清静帧拼图](blender/hero_cycles/lookdev/hero_cycles_3stills.jpg) ｜ [EEVEE 旧版与 Cycles 新版对照](blender/hero_cycles/lookdev/eevee_v2_vs_cycles_hero.jpg)

[Blender 工程](blender/hero_cycles/青农大-实景精华.blend) ｜ [续渲脚本](blender/hero_cycles/render_hero_clip.py) ｜ [技术日志](技术日志.md)

最终三帧实测耗时分别为 113.439、163.959、114.209 秒。按 48 采样线性估算，完整八秒约需 **5.22 小时**。

我看过成图了。石桥、拱腹、湖水和植被相比旧版有明显改善，但尾帧建筑仍有模型感，远山分层也比较明显，**还没有达到以假乱真的实拍质感**。

建议先验收这三张，再决定是否投入整片渲染。