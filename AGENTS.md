# AGENTS.md — Universal AI Agent Rules for Code-to-Video & Explainer Production

> **Read this file first** before creating any 2D explainer, stickman film, kinetic typography, motion graphic, or 3D stylized video. Load only the rule module(s) relevant to the active task — never bloat context with every file at once.

## 1. Golden Rules

1. **On-Demand Loading:** Check the routing table below and open **only** the relevant `rules/*.md` file and links in [`SKILLS_AND_LINKS.md`](./SKILLS_AND_LINKS.md).
2. **Code-First & Deterministic:** Prefer reproducible pipelines (SVG/Canvas/HTML/React/TS, Blender Python, Playwright `window.seekToTime(t)` / Remotion `useCurrentFrame()`, FFmpeg). Never rely on `Date.now()` or unseeded randomness during final capture.
3. **No Global Skill Pollution:** Keep project-specific templates, dependencies, and heavy renders inside each sub-project folder.
4. **Indonesian Spelling (EYD V):** When narration or formal on-screen text is in Indonesian, follow [EYD V](https://ejaan.kemendikdasmen.go.id/). Use relaxed spoken phrasing only when the brief calls for casual comedy/dialogue.

## 2. Task Routing Table

| Active Task | Read Rule Module | Reference Links / Examples |
| --- | --- | --- |
| Core 2D explainer, stickman, motion graphics, Remotion, HyperFrames, Motion Canvas, QC | [`rules/01-core-code-to-video.md`](./rules/01-core-code-to-video.md) | [`SKILLS_AND_LINKS.md`](./SKILLS_AND_LINKS.md) (§1–§3) |
| 3D stylized / chibi scene, PBR textures, normal maps, Golden Hour HDRI, Cycles outline, `CUT TO:` cameras, dance rig | [`rules/02-blender-cycles-3d-stylized.md`](./rules/02-blender-cycles-3d-stylized.md) | [`examples/blender/pbr_and_outline_helpers.py`](./examples/blender/pbr_and_outline_helpers.py), [`examples/blender/camera_raycast_audit.py`](./examples/blender/camera_raycast_audit.py) |
| Cloud GPU rendering (Google Colab Pro) & decoupled local compositing (`100px` grid) | [`rules/03-cloud-render-and-compositing.md`](./rules/03-cloud-render-and-compositing.md) | [`examples/colab/blender_cycles_render_template.ipynb`](./examples/colab/blender_cycles_render_template.ipynb), [`examples/compositing/grid_calibration_and_composite.py`](./examples/compositing/grid_calibration_and_composite.py) |
| Natural Indonesian Voiceover (ElevenLabs `eleven_v4`), pauses, phonetics, BGM ducking & `-14 LUFS` mix | [`rules/04-voiceover-elevenlabs-audio.md`](./rules/04-voiceover-elevenlabs-audio.md) | [`examples/audio/mix_audio_template.mjs`](./examples/audio/mix_audio_template.mjs) |
| Shot variation (ECU–LS, OTS, Dutch), camera orbit/shake, 4-stage reaction beat, idle motion, weather/lightning FX | [`rules/05-cinematography-acting-and-fx.md`](./rules/05-cinematography-acting-and-fx.md) | Cross-pipeline cinematography & acting grammar |
| **Primary 3D Track (Blender Cycles + Colab):** Quad `bmesh`, `Subsurf`/`Weighted Normals`, layered clothing, Fabric Sheen + Cavity AO, wet puddles & procedural water splash | [`rules/06-3d-modeling-clothing-pbr-water.md`](./rules/06-3d-modeling-clothing-pbr-water.md) | [`examples/blender/modeling_pbr_water_helpers.py`](./examples/blender/modeling_pbr_water_helpers.py) |
| **Low-Spec / Fast Preview Track:** Single-file procedural 3D toy-cartoon in Three.js r170 (no Colab/Blender) | [`skills/threejs-procedural-3d-cartoon/SKILL.md`](./skills/threejs-procedural-3d-cartoon/SKILL.md) | [`examples/threejs/halte_hujan_starter.html`](./examples/threejs/halte_hujan_starter.html), [`examples/threejs/capture_threejs_mp4.mjs`](./examples/threejs/capture_threejs_mp4.mjs) |

## 3. Standard End-to-End Workflow

0. **Core Setup (Once per Workspace):** Run `python3 scripts/doctor.py` to check local tools (`ffmpeg`, `ffprobe`, `node`, `Pillow`, `blender`), and scaffold each new isolated episode with `python3 scripts/new_episode.py <slug> --type 3d|2d|threejs` (inside gitignored `projects/<slug>/`).
1. **Brief & Specs:** Fill out `projects/<slug>/BRIEF.md` — confirm duration, aspect ratio (`9:16`, `16:9`, `1:1`), visual style, narration language, and target platform.
2. **Script & Beat Breakdown:** Split into 2–4s visual beats with concrete action and camera framing.
3. **Preview & Audits Before Long Renders:** Render keyframe stills (EEVEE / Playwright) and run camera obstruction audits (`< 2.0m` raycast sweep) before spending cloud GPU quota.
4. **Voiceover & Timing Lock:** Generate audio first (`eleven_v4` / Kokoro offline) and lock scene durations (or adapt to existing 3D frames via `vo_cues.json`).
5. **Render Clean Visuals:** Keep subtitles, floating scores, and logo outros decoupled from raw 3D renders.
6. **Mix & Composite:** Normalize to **`-14 LUFS`** with sidechain auto-ducking; calibrate text/score overlays via `100px` grids.
7. **QC Gate:** Inspect sampled frames + verify resolution, fps, duration, and audio streams with `ffprobe` / `ffmpeg`.
