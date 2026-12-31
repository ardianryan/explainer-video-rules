# Reusable Templates & Examples (`examples/`)

All scripts use clean relative/placeholder paths so you can copy them straight into any new video project.

| Template | Purpose | Quick Run |
| --- | --- | --- |
| [`colab/blender_cycles_render_template.ipynb`](./colab/blender_cycles_render_template.ipynb) | Google Colab Pro GPU render (Blender 5.3.1, `OPTIX`/`CUDA`, 16 samples + OIDN, auto-resume, Pillow overlay, FFmpeg MP4, `runtime.unassign()`). | Upload to Colab Pro → set GPU (`L4`/`A100`/`G4`/`T4`) → **Run all**. |
| [`blender/pbr_and_outline_helpers.py`](./blender/pbr_and_outline_helpers.py) | Reusable Blender 5.x helpers: Cycles-safe `Solidify` outline, PBR clay/ground shader with bump & puddle reflections, Golden Hour HDRI world, and `TRACK_TO` `CUT TO:` camera builder. | `import pbr_and_outline_helpers as h` inside your Blender build script. |
| [`blender/modeling_pbr_water_helpers.py`](./blender/modeling_pbr_water_helpers.py) | Blender 5.x flagship helpers: `bmesh` cleanup + `Subsurf`/`Weighted Normals`, fabric shader (Cavity AO + Sheen + SSS + weave), wet puddle asphalt, and procedural rain/water-splash instancing. | `import modeling_pbr_water_helpers as mpw` inside your Blender build script. |
| [`blender/camera_raycast_audit.py`](./blender/camera_raycast_audit.py) | Pre-render audit sweeping all `timeline_markers` cameras every N frames to catch `< 2.0m` mesh obstructions that render black in Cycles. | `blender --background scene.blend --python examples/blender/camera_raycast_audit.py` |
| [`compositing/grid_calibration_and_composite.py`](./compositing/grid_calibration_and_composite.py) | Two-stage local tool: `--mode grid` renders `100px` coordinate grids on keyframes; `--mode composite` renders per-shot floating badges + `vo_cues.json` subtitles + FFmpeg MP4. | `python3 grid_calibration_and_composite.py --mode grid` |
| [`audio/mix_audio_template.mjs`](./audio/mix_audio_template.mjs) | Node.js + FFmpeg broadcast mixer (vocal clarity EQ/comp, sidechain BGM ducking, SFX, `-14 LUFS` loudnorm, outputs `master_audio.wav` + `vo_cues.json`). | `node examples/audio/mix_audio_template.mjs` |
| [`threejs/halte_hujan_starter.html`](./threejs/halte_hujan_starter.html) | Single-file Three.js r170 procedural 3D toy-cartoon scene (`9:16`, zero external assets, +3% BackSide outline, pure 6s loop, `?motion=1`). | Open directly in browser (add `?motion=1` for rain, idle, lightning & orbit). |
| [`threejs/capture_threejs_mp4.mjs`](./threejs/capture_threejs_mp4.mjs) | Deterministic Playwright + FFmpeg recorder (`window.seekToTime(t)` → `1080×1920` H.264 MP4). | `node examples/threejs/capture_threejs_mp4.mjs examples/threejs/halte_hujan_starter.html out.mp4 6 30` |
