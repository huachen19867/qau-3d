# QAU-3D Hero Photorealistic Cycles Upgrade (`blender/hero_cycles/`): Real 4K PolyHaven HDRI + Scanned PBR Photo Textures + True Architectural Detailing (8s Hero Shot)

## Mission & Quota Discipline
The boss reviewed `aerial_v2` (EEVEE Next with procedural `NoiseTexture` on low-poly extruded boxes) and rightly rejected it as **"still looking cheap / Play-Doh / architectural sandbox"**.
Now we execute a **focused, zero-compromise photorealism benchmark**: instead of spreading thin across 50 low-poly buildings for 55 seconds, we laser-focus **100% of geometric, botanical, texture, and Cycles Path Tracing craft** onto **ONE iconic 8-second Hero Aerial Shot (192 frames @ 24 fps)**:
> **Hero Shot Trajectory**: Starting low (~1.8m) over real wind-rippled Hongzi Lake facing the **stone Yuxiu Arch Bridge**, gliding smoothly under/through the weathered masonry arch with the crimson-tiled **Lakeside Pavilion** framed through the opening, then sweeping gracefully upward past sunlit lakeside willows/trees to reveal the **QAU Main Library tower** and surrounding campus bathed in real golden-afternoon cloudy sunlight!

**Strict Quota & Scope Rules**:
- Keep ALL existing folders (`blender/交付/`, `blender/film/`, `blender/aerial_v2/`) completely untouched. Put ALL new code and outputs strictly under `D:\AI\Codex\Zaqizaba\qau-3d\blender\hero_cycles\`.
- **Phase 1 Gate**: Build the complete photorealistic scene (`hero_cycles/青农大-实景精华.blend`) + ready-to-run resumable 8-second clip renderer (`hero_cycles/render_hero_clip.py`), and render **ONLY 3 key 1080p Cycles stills** (`f=1` Bridge Approach, `f=96` Archway & Pavilion, `f=192` Lake & Library Hero Reveal) + a comparison sheet against `aerial_v2` so the boss can approve genuine photorealism BEFORE we spend local CPU hours rendering all 192 frames!
- **Max 1 polish round** after visual inspection to conserve quota.

## Real CC0 Scanned Photographic Assets Already Downloaded (`blender/hero_cycles/assets/`)
Check the exact files present in `D:\AI\Codex\Zaqizaba\qau-3d\blender\hero_cycles\assets\` before wiring nodes:
- **4K Real Sky HDRI**: `kloofendal_48d_partly_cloudy_puresky.exr` — real photographic sky with soft volumetric sunlit clouds and natural dynamic range! Rotate the HDRI azimuth (`Mapping` node) so the real sun disk & bright clouds sit at an ideal ~35–55° three-quarter side-backlight angle casting crisp architectural shadows & sparkling specular highlights across Hongzi Lake!
- **5 Real Scanned 2K PBR Photo Texture Sets** (each folder has `diffuse.*`, `nor_gl.*`, `rough.*`, `ao.*` / `displacement.*`):
  1. `assets/bridge_stone/` — Real sandstone/stone block masonry (`Diffuse`, `Normal`, `Roughness`, `AO`)
  2. `assets/terracotta_brick/` — Real terracotta/red brick masonry for the QAU Library wings & warm architectural accents
  3. `assets/concrete_granite/` — Real weathered concrete/granite stone for bridge railings, coping, white library frame, embankment walls & walkways
  4. `assets/grass_ground/` — Real photographic ground/grass turf texture (NEVER flat green shader!)
  5. `assets/tree_bark/` — Real scanned tree bark for hero lakeside tree trunks & branches
- **Real QAU Reference Photos** (attached, read-only visual targets for realism): `02_qau_hongzi_bridge.jpg` and `07_qau_lake_pavilion.jpg` — match real-world material scale, weathering, water color, dark greenery richness, and camera contrast!

## Mandatory "Kill the Cheap CGI Look" Upgrades (`hero_cycles/build_hero.py`)
Load `D:\AI\Codex\Zaqizaba\qau-3d\blender\交付\青农大城阳.blend` as the exact spatial/landmark anchor, then **surgically upgrade EVERY visible hero element along the shot corridor**:

1. **Hero Yuxiu Arch Bridge (Kill the Play-Doh Bridge!)**:
   - Inspect the exact bridge location/dimensions in `青农大城阳.blend` and either cleanly refine or replace the visible hero bridge mesh with **true architectural stonework**:
     - Individual beveled arch voussoir stone blocks curving cleanly around the arch ring (distinct beveled edges catching real Cycles raking light!)
     - Weathered ashlar stone side spandrel walls mapped with proper **Box/UV projection** of `assets/bridge_stone/` (`Diffuse` × `AO` + `Normal Map` + `Roughness`), PLUS a **Z-height wet mossy waterline gradient** darkening and lowering roughness (`0.18`) along the bottom 0.6m right where the bridge piers meet Hongzi Lake!
     - Detailed carved granite balustrade: proper molded plinth base, tapered stone rail posts with cap finials, recessed carved stone panels, and chamfered top handrail using `assets/concrete_granite/`!
2. **Hero Hongzi Lake & Natural Shoreline (Kill the Sterile Edge!)**:
   - **Cycles Physical Water**: True refractive + reflective water (`Principled BSDF` with `Transmission Weight=0.92`, `IOR=1.333`, `Roughness=0.025`, dark murky jade-olive lakebed mesh 1.5m below water surface so real Cycles refraction + depth absorption creates authentic deep green-teal lake color instead of a flat mirror!), driven by **two animated multi-scale procedural wind-ripple bump layers** (`scale` 12 + 55, subtle strength `0.06`–`0.12` so bridge & clouds reflect crisply with realistic water breakup!).
   - **Natural Shoreline Detailing**: Real beveled stone bank coping with wet waterline darkening + **scattered 3D instanced shoreline reeds, grass blades, low flowering shrubs, and mossy bank stones** along the visible lake edges so water never meets a razor-flat green polygon!
3. **Hero Lakeside Pavilion & Main Library (Kill the Cardboard Boxes!)**:
   - **Lakeside Pavilion**: Crisp layered upturned red roof eaves/ridges, dark varnished timber columns with stone plinths, wooden railing details, and authentic terracotta roof tile texture!
   - **QAU Main Library Tower & Flanking Wings**:
     - Apply `assets/terracotta_brick/` and `assets/concrete_granite/` with realistic box-projected world scale (so bricks/stone grain read properly at aerial distance, NEVER stretched!).
     - **Real Recessed Window Depth & Mullions**: Give the Library's visible facade glass real dark interior depth/backing with varied curtain/room tone + sharp specular glass reflections (`IOR=1.5`, `Roughness=0.03`, subtle pane-normal jitter) catching the real PolyHaven clouds and sunlight!
     - Add subtle rooftop parapet coping, stair bulkhead/mechanical penthouse details so the roofline silhouette looks like a real photographed university building!
4. **Hero Botanical Foliage Along Shot Corridor (Kill the Cloned Green Blobs!)**:
   - For the foreground & midground trees visible near the bridge, lake banks, and pavilion, replace/enrich crude low-poly blobs with **realistic multi-branch weeping willows & lush campus trees**:
     - Textured trunks & forked limbs using `assets/tree_bark/`.
     - Dense instanced **3D leaf clusters / drooping willow frond cards** with realistic botanical green variation (deep olive, sunlit fresh green, dark canopy interior shadows) + **Cycles `Translucent BSDF` mix (~20–30%)** so real HDRI sunlight glows naturally through thin foliage edges!
5. **Cycles Path Tracing & Cinema Photography Settings**:
   - Engine: **`CYCLES`** on CPU with **`use_denoising = True`** (`denoiser = 'OPENIMAGEDENOISE'`, `denoising_input_passes = 'RGB_ALBEDO_NORMAL'`), `use_adaptive_sampling = True`, `adaptive_threshold = 0.02`, `samples = 64` for look-dev stills (and configurable `--samples 48` for the 192-frame 8s production clip), `max_bounces = 8`, `diffuse_bounces = 3`, `glossy_bounces = 4`, `transmission_bounces = 6`, `transparent_max_bounces = 12` (crucial for leaf foliage!).
   - Color Management: **`AgX`** + **`AgX - Punchy`** (or `AgX - Medium High Contrast`), calibrated exposure so bright sunlit stone/clouds have rich detail without clipping and shadows retain realistic blue skylight fill!
   - Camera: 28–35mm cinema aerial lens (Mavic 3 Cine focal length!), subtle physical **Motion Blur (`shutter=0.45`)**, ultra-subtle optical **Glare (FOG_GLOW, low mix)** + faint cinema film grain & delicate vignette in Compositor (NO chalky gray mist!).

## Deliverables & Verification
1. `hero_cycles/build_hero.py` -> builds and saves `hero_cycles/青农大-实景精华.blend`.
2. `hero_cycles/render_lookdev.py` -> renders **3 1920x1080 Cycles stills** (`lookdev/hero_01_bridge.jpg` @ f=1, `lookdev/hero_02_arch_pavilion.jpg` @ f=96, `lookdev/hero_03_library_reveal.jpg` @ f=192) + composites `lookdev/hero_cycles_3stills.jpg` (3-panel showcase) AND `lookdev/eevee_v2_vs_cycles_hero.jpg` (top: old `aerial_v2` EEVEE bridge still; bottom: new `hero_cycles` Cycles scanned-PBR bridge/library stills!).
3. `hero_cycles/render_hero_clip.py` -> ready-to-run resumable local script for all 192 frames (8.0s @ 24 fps) muxed with the most lyrical 8-second segment of `一叶青农.wav` into `hero_cycles/out/青农大-实景精华8秒.mp4` (do NOT run all 192 frames yet — ONLY run the 3 stills!).
4. Inspect `hero_cycles_3stills.jpg` yourself (max 1 targeted polish round if anything clips or looks off), log exact Cycles per-frame render time & estimated 192-frame time, and append a concise note to `D:\AI\Codex\Zaqizaba\qau-3d\技术日志.md`.
