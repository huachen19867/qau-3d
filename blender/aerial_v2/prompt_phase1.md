# QAU-3D Aerial Cinema Upgrade (`blender/aerial_v2/`) — Phase 1: Photorealistic PBR Scene, 8-Shot Aerial Rig & 4 Look-Dev Stills

## Goal & Strict Quota Discipline
The boss wants to push `D:\AI\Codex\Zaqizaba\qau-3d` from its old Three.js sandbox look (`blender/film/cache/film.jpg`, attached) up to a **photorealistic, real-drone-grade aerial promotional film ("实景级完美运镜航拍学校宣传视频")** using the ALREADY-INSTALLED **Blender 4.5.12** and the accurate OSM-calibrated campus model `blender/交付/青农大城阳.blend`.

**Quota discipline**: Be surgical, clean, and efficient. Do NOT touch or modify any existing files in `blender/交付/`, `blender/film/`, or parent folders. Put ALL new scripts and outputs strictly under `D:\AI\Codex\Zaqizaba\qau-3d\blender\aerial_v2\`. Do NOT render the full 1,320-frame video yet — build the complete ready-to-render pipeline AND render **4 representative 1080p look-dev stills** first so the boss can approve visual realism before local batch rendering!

## Local Environment & Existing Assets
- Blender 4.5.12 binary: `D:\AI\Codex\jijiji\tools\blender-4.5.12\blender.exe`
- Source Blender model (read-only): `D:\AI\Codex\Zaqizaba\qau-3d\blender\交付\青农大城阳.blend`
- Existing 55.0s 48 kHz orchestral soundtrack (read-only): `D:\AI\Codex\Zaqizaba\qau-3d\blender\film\assets\一叶青农.wav`
- Existing calligraphy title/end overlays (read-only): `D:\AI\Codex\Zaqizaba\qau-3d\blender\film\assets\title.png`, `end.png`
- Python venv with `cv2`, `PIL`, `numpy`, `imageio_ffmpeg`: `D:\AI\Codex\Zaqizaba\arknights-astra-film\.venv\Scripts\python.exe` (or Blender's bundled Python for `bpy` scripts).
- Real QAU visual reference (read-only): attached `01_qau_gate_stone_library.jpg` (also inspect real colors/proportions — never paste photos as fake flat backdrops!).

## Step 1: Inspect `青农大城阳.blend` & Benchmark Render Speed
Run a quick headless Blender inspection script on `青农大城阳.blend` to list:
- Exact scene bounds, collections, key landmark coordinates (South Gate / QAU monolith, Yuxiu Arch Bridge, Hongzi Lake & Pavilion, Main Library tower, Art Museum, Stadium, East/West campus dorms), and all material names.
- Test 1920x1080 render time on this PC (Intel Graphics) for **EEVEE Next (`BLENDER_EEVEE_NEXT` with Raytracing enabled)** vs **Cycles CPU (`CYCLES` + OpenImageDenoise at 24–32 samples)**. Pick the engine that achieves the **highest photorealistic real-drone look** while staying practical for batch rendering (~1–5 seconds per 1080p frame; if EEVEE Next raytracing looks stunning at ~0.8–2s/frame, use EEVEE Next; if Cycles OIDN looks dramatically more photorealistic and renders in <=4–6s/frame, or supports hybrid Cycles look-dev + fast production settings, report exact timings clearly!).

## Step 2: Build `aerial_v2/upgrade_scene.py` -> Saves `aerial_v2/青农大-实景航拍.blend`
Upgrade the entire campus scene from "3D sandbox" to **real DJI Mavic 3 Cine aerial photography**:
1. **Photorealistic Architectural & Landscape PBR Materials** (procedurally upgrade every existing material in `青农大城阳.blend` based on its actual name/role):
   - **Terracotta Brick / Granite / Stucco / White Facades**: Multi-scale world-space procedural weathering (`ShaderNodeTexNoise` macro + micro detail), real subtle bump normal maps, `ShaderNodeAmbientOcclusion` crevice/ground-contact darkening, realistic matte/semi-matte roughness variation (`0.55–0.88`), zero flat uniform plastic surfaces!
   - **Architectural Glass Windows**: Realistic low-roughness (`0.04–0.08`) Fresnel reflective glass with subtle pane-to-pane normal wobble (breaking up reflected sky/clouds naturally like real curtain walls), PLUS a **world-driven `dusk_glow` attribute/driver** so randomized interior rooms in the Library, teaching buildings, and dorms softly light up warm amber (`2800K–3500K`) during Golden Hour & Blue Hour!
   - **Hongzi Lake Water**: Realistic dark jade-teal water with layered wind-driven normal ripples (animated cleanly by frame!), crisp Fresnel grazing sky/building reflections, subtle shoreline contact darkening — zero flat dead mirror!
   - **Roads, Plazas, Running Track & Lawns**: Weathered asphalt/paving tile micro-variation with subtle sheen (`0.40–0.70`) and curb AO; multi-scale natural lawn tones (sunlit olive + rich deep emerald + subtle soil/shadow variation — kill the neon flat green!).
   - **Botanical Foliage & Seasonal Life**: Per-tree `ObjectInfo.Random` color & saturation diversity across canopies, subtle leaf `Subsurface Weight` translucency so low golden sunlight glows warmly through tree edges, plus realistic subtle cherry-blossom / spring-flower and golden-ginkgo accent trees along the main avenue & lakeside!
2. **Physical Sky, Atmosphere & Cinema Color Science**:
   - **Nishita Physical Sky (`ShaderNodeTexSky`, `sky_type='NISHITA'`)** with animated `sun_elevation`, `sun_rotation`, `air_density`, `dust_density`, and `ozone_density` progressing smoothly across the 55-second film: **Crisp Morning Golden (`18°`) → Bright Clear Daylight (`38°`) → Warm Golden Hour (`9°`) → Glowing Blue-Hour Dusk (`1.5°`)**!
   - Subtle physical distance atmospheric perspective (soft realistic coastal Qingdao haze, NEVER chalky white fog!).
   - **AgX Color Management** (`view_transform='AgX'`, `look='AgX - Medium High Contrast'` or `'AgX - Punchy'`), real physical camera **Motion Blur** enabled (`shutter=0.45`), subtle Depth-of-Field on close low passes, and a clean **Blender Compositor** pass (gentle warm cinema `Glare / FOG_GLOW` on sunlit highlights & dusk windows + very subtle optical vignette — zero overcooked bloom!).
3. **8 Masterclass Speed-Ramped Aerial Cinema Shots (`aerial_v2/shots.py`, `1,320 frames @ 24 fps = 55.0s`)**:
   Replace plain linear drone pans with **8 fluid, collision-free Mavic 3 Cine / FPV aerial moves** with smooth S-curve speed ramps, proper banking/lead-look targeting, and verified minimum clearance from all buildings/trees/bridge arch:
   - **Shot 1 (`1–168`, 7.0s, Morning Golden `18°`)**: Low sweeping push-in skimming South Gate flowerbeds & QAU stone monolith, rising smoothly into a majestic axial crane reveal of the East Campus Plaza & Main Library tower with crisp long morning shadows!
   - **Shot 2 (`169–336`, 7.0s, Bright Morning `26°`)**: Iconic low-altitude FPV skim ~2.0m over rippled Hongzi Lake, threading cleanly centered under the Yuxiu Arch Bridge toward the lakeside pavilion, then rising gently to reveal the Library shimmering on the water!
   - **Shot 3 (`337–492`, 6.5s, Clear Daylight `38°`)**: Sweeping wide-angle architectural crane orbit rising across the Library terracotta facade, reflective glass curtain walls, and Cultural Plaza!
   - **Shot 4 (`493–648`, 6.5s, Clear Daylight `40°`)**: Signature drone reveal — starting high top-down over the vibrant red-and-green Stadium & track, smoothly pitching the gimbal up toward the horizon while accelerating across East Campus avenues!
   - **Shot 5 (`649–804`, 6.5s, Afternoon `28°`)**: Grand 110m high-altitude panoramic sweep bridging East Campus and West Campus under coastal atmospheric depth haze!
   - **Shot 6 (`805–960`, 6.5s, Golden Hour `10°`)**: Low canopy-skimming warm-backlit parallax glide sweeping over sunlit tree crowns and teaching-building courtyards!
   - **Shot 7 (`961–1140`, 7.5s, Sunset `5°`, interior lights turning on!)**: Hero backlit sunset orbit curving around the Main Library tower with golden sunlight blazing across Hongzi Lake below and warm interior library lights glowing!
   - **Shot 8 (`1141–1320`, 7.5s, Blue-Hour Twilight `1.5°`, campus illuminated!)**: Tranquil pullback over Hongzi Lake reflecting warm campus lights and the glowing Library beacon, holding cleanly for end title fade-out!

## Step 3: Build `aerial_v2/render_lookdev.py` & `aerial_v2/render_film.py`
1. **`aerial_v2/render_lookdev.py`**:
   - Renders **4 key 1920x1080 photorealistic stills** from `青农大-实景航拍.blend`:
     - `lookdev/still_01_gate_morning.jpg` (Shot 1, frame 115 — South Gate & Library Morning)
     - `lookdev/still_02_bridge_lake.jpg` (Shot 2, frame 250 — Arch Bridge & Rippled Hongzi Lake)
     - `lookdev/still_03_aerial_campus.jpg` (Shot 4/5, frame 580 — High Aerial Stadium / Campus)
     - `lookdev/still_04_sunset_beacon.jpg` (Shot 7/8, frame 1100 — Golden Sunset / Glowing Dusk Library over Lake)
   - Composites a clean 2x2 labeled sheet `aerial_v2/lookdev/aerial_v2_4stills.jpg` AND a side-by-side comparison `aerial_v2/lookdev/old_vs_new.jpg` (old Three.js frames from `blender/film/cache/film.jpg` on left vs new Blender 4.5 photorealistic frames on right!).
   - Prints exact per-frame render time & projected total time for 1,320 frames.
2. **`aerial_v2/render_film.py`**:
   - Complete turnkey local script (NOT executed in full during Phase 1!) that renders frames `1..1320` in resumable chunks, composites `title.png` (around 14–18s) and `end.png` (around 51–55s) with clean fade-in/fade-out, and muxes with `一叶青农.wav` via `imageio_ffmpeg` into `aerial_v2/out/一叶青农-实景航拍版-1080p.mp4` (H.264 high-bitrate + AAC 320k).
3. **Visual Self-Critique (Max 1 targeted refinement round!)**:
   - Inspect `aerial_v2_4stills.jpg` and `old_vs_new.jpg` yourself! Fix any obvious collision, flat plastic grass, blown-out exposure, or dark bridge interior, then re-render ONLY the affected still(s) and rebuild the 2x2 sheet!
   - Append a concise note to `D:\AI\Codex\Zaqizaba\qau-3d\技术日志.md` recording render engine choice, per-frame speed, and Phase 1 look-dev results.
