# Changelog

All notable changes to **`explainer-video-rules`** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [0.2.2] - 2027-01-02

Episode 3 v6 verification learnings: dual Clay + EEVEE verification gate, progressive prop reveal timing, horizontal sleeper camera offset, pause-synced `subChunks`, and spatial VO continuity.

### Added
- **`rules/02-blender-cycles-3d-stylized.md` (§7.9–11):** Mandatory full-color EEVEE per-camera contact sheet (with overlays), strict `show_from` prop reveal ordering (e.g. duct-tape gap → RGB fan/router → `PANEL SERVER` sign), and horizontal character head-center framing offset rule (`root` tilted `~-86°` shifts head `~1.0 m` left).
- **`rules/04-voiceover-elevenlabs-audio.md` (§3):** Natural `tempo = 1.00` + `+0.40s` `silencedetect` inter-sentence pauses, real pause-synced `subChunks` mapping, and consistent spatial vocabulary across consecutive VO cues.
- **`rules/05-cinematography-acting-and-fx.md` (§5):** Added *Overlay Safe-Zone & Beat Delay* and *Dual Verification Gate (Clay + EEVEE)* to the 3D directing table.

---

## [0.2.1] - 2027-01-01

Production learnings from Episode 3: Blender 5.x pitfall fixes, progressive set continuity, film-look grading, pre-flight QA gates, and the centralized single-ZIP Colab Pro workflow.

### Added
- **Episode 3 Production Rules (`rules/02-blender-cycles-3d-stylized.md` §7):**
  - Explicit `bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)` rule to prevent Blender 5.x from resetting animated eye/pivot origins to `(0, 0, 0)`.
  - Physical 4-slab cut-out holes (with rafters, jagged shards, and real sky behind) instead of flat black sticker rectangles.
  - Progressive set construction continuity (`show_from` using `hide_render` keyframes) so late-story props never leak into early scenes.
  - Hollow 5-panel drawer/box geometry (bottom + 4 walls + handle) so revealed contents sit naturally inside.
  - `CONSTANT` interpolation on character `root` keyframes for cross-set teleport cuts (`kelas → atap → bunker`).
  - Re-using master `.blend` sets across episodes: delete old character hierarchies (`bpy.data.objects.remove`) on the copy instead of relying only on `hide_render` (which old F-curves override).
  - Film-look color grading preset (`cinetic` + JakSim Golden Hour): `AgX - Punchy`, `exposure 0.28–0.32`, `gamma 0.96`, split-tone `curve_mapping` (cool teal shadows + warm golden highlights), warm diagonal key sun vs cool fill + practical RGB `POINT` accents.
  - Mandatory pre-flight gate: labeled multi-camera contact sheet (`01..N`) + `0` raycast hits (`< 1.8–2.0 m`).
- **Centralized Colab Folder & Single-ZIP Workflow (`rules/03-cloud-render-and-compositing.md` §1.2):**
  - Standard Drive layout `MyDrive/render/{PROJECT_NAME}/` with a single clean `assets.zip` auto-extracted to fast local SSD (`/content/work/{PROJECT_NAME}/`), filtering macOS `._*` and `__MACOSX`.
  - Sequential multi-blend rendering (`frame_offset`) into one continuous `frames/` folder with `auto-resume` and automatic `runtime.unassign()`.

### Changed
- Upgraded `examples/colab/blender_cycles_render_template.ipynb` to implement `PROJECT_NAME`, `MyDrive/render/{PROJECT_NAME}/`, `assets.zip` auto-extract, and `BLENDS` multi-blend `frame_offset` while preserving `shell=False` and static JSON config (`/content/render_config.json`).

---

## [0.2.0] - 2026-12-31

Major upgrade transforming `explainer-video-rules` into a complete, plug-and-play **Core Studio Starter Kit** with flagship Blender 5.x + Google Colab GPU 3D craft, cross-pipeline cinematography/acting rules, CLI scaffolding tools, and a low-spec Three.js r170 browser preview track.

### Added
- **Core Studio CLI Utilities (`scripts/`):**
  - `scripts/doctor.py` — safe cross-platform environment checker (`ffmpeg`, `ffprobe`, `node`, `Pillow`, `blender`, `git`) with OS-specific install hints.
  - `scripts/new_episode.py` — isolated episode scaffolder (`--type 3d|2d|threejs`) creating `projects/<slug>/`, `BRIEF.md`, and copying all relevant helper/template files automatically.
- **Cinematography, Acting & Weather FX (`rules/05-cinematography-acting-and-fx.md`):**
  - Shot Variation Library (`ECU`, `CU`, `MCU`, `MS`, `MLS`, `LS`, `Two-Shot`, `OTS`, `Low/High Angle`, `Dutch Tilt`).
  - Camera Grammar (*Static Lock*, *Dolly Push-In*, *Camera Orbit*, *Rack Focus*, damped *Camera Shake*).
  - 4-stage *Reaction Beat* (`Anticipation → Eye Dart & Head Turn First → Hold Beat → Full Reaction`) & *Layered Idle Motion* (breathing, staggered blinks, eye glances, secondary sway).
  - Weather FX (`300+` deterministic rain streaks, double-flash *lightning flicker* + delayed thunder, warm-key vs cool-rim contrast, living background layers).
- **Flagship 3D Modeling, Clothing, PBR & Water Splash (`rules/06-3d-modeling-clothing-pbr-water.md`):**
  - Primary Flagship Track (**Blender 5.x Cycles + Google Colab Pro GPU**): `bmesh` quad cleanup (`remove_doubles`, `recalc_face_normals`), `Subsurf` (`levels=2`) + `Weighted Normals`, layered clothing (`Solidify` `0.012–0.025 m`), PBR fabric `Sheen Weight` + Cavity AO + SSS, wet puddle roughness contrast (`0.04` vs `0.65`), and shared-mesh procedural rain & water splash rings (zero Mantaflow bake).
  - Tested Blender 5.3.1 helper module: `examples/blender/modeling_pbr_water_helpers.py`.
- **Low-Spec / Fast Preview Track (`skills/threejs-procedural-3d-cartoon/` & `examples/threejs/`):**
  - Local repo skill `SKILL.md` for single-file procedural Three.js r170 toy-cartoon scenes (`9:16`, zero external assets, pure `t` 6s loop, `+3%` BackSide outline).
  - Runnable starter `examples/threejs/halte_hujan_starter.html` and deterministic recorder `examples/threejs/capture_threejs_mp4.mjs`.
- **Studio Playbook & Visual Branding:**
  - Step-by-step Core Starter Kit quickstart, Mermaid production flow, 4-scenario Prompt Playbook, Pre-Render & Final QC Checklists, and Troubleshooting Quick Table in `README.md` & `README.id.md`.
  - Pure-CSS animated SVG banner (`assets/banner.svg`) and `1280×640` social preview (`assets/social-preview.png`).

### Changed
- **Expanded `rules/02-blender-cycles-3d-stylized.md`:** added closed-ceiling interior rules, side-3/4 furniture contact audit, multi-part asset/character/motion detailing, 2-frame RMS-driven 3D lip-sync, narrow non-crossing brows (`<= 0.115`, `±12°`), articulated rig post-mortem (`v1` vs `v2`), flagship phone UI parody standards, and **strict prop-to-hand parenting** for long/leveraged props (brooms, umbrellas).
- **Expanded `rules/03-cloud-render-and-compositing.md`:** added Colab upload separation (`.ipynb` vs `.blend`), macOS exFAT `._*` warning, stop-render-cell-only GPU recovery, and cross-GPU auto-resume (`G4 → L4 → T4`).
- **Expanded `rules/04-voiceover-elevenlabs-audio.md`:** added Indonesian `e` pepet vs `è` taling phonetic examples (`Ge-dèg`, `Sman-sa-ge`, `ra-pènak`), diegetic phone speaker bandpass (`420–3200 Hz`) + stereo pan/volume, and subtle foley layering.
- **Synced `SKILLS_AND_LINKS.md`, `AGENTS.md`, `.cursorrules`, `rules/README.md`, and `examples/README.md`** to clearly separate the Primary Flagship 3D Track (Blender Cycles + Colab Pro) from the Low-Spec Preview Track (Three.js r170 HTML).

### Security
- Hardened all runnable templates against RCE/shell injection (`shell=False`, static JSON config `/content/render_config.json` in Colab notebook, strict regex slug/cue ID validation, and pure-CSS SVG banner with no `<script>` or `foreignObject`).

---

## [0.1.0] - 2026-12-29

Initial public release (`bf9a935`) establishing the deterministic code-to-video & Blender Cycles rule system.

### Added
- Multi-agent entrypoints: `AGENTS.md`, `CLAUDE.md`, `.cursorrules`, `.gitignore`, and MIT `LICENSE`.
- Bilingual documentation: `README.md` (English), `README.id.md` (Bahasa Indonesia, EYD V), and `SKILLS_AND_LINKS.md` with curated GitHub hotlinks.
- Modular rules (`rules/01`–`04`): core code-to-video doctrine, Blender Cycles 3D stylized basics, Google Colab Pro cloud render & `100px`-grid local compositing, and ElevenLabs `eleven_v4` voiceover & `-14 LUFS` audio mixing.
- Initial runnable templates: `examples/colab/blender_cycles_render_template.ipynb`, `examples/blender/pbr_and_outline_helpers.py`, `examples/blender/camera_raycast_audit.py`, `examples/compositing/grid_calibration_and_composite.py`, and `examples/audio/mix_audio_template.mjs`.
