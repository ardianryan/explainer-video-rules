# Skills, Libraries & Repository Hotlinks (`SKILLS_AND_LINKS.md`)

[English README](./README.md) | [Bahasa Indonesia README](./README.id.md)

Complete curated index of **recommended skills, animation libraries, 3D asset packs, and core production tools** with direct clickable links. Load only what the active video task requires.

---

## 1. Stickman & 2D Storytelling Skills (4 Repos)

| Skill / Repo | Link | Language / Tech | Best For |
| --- | --- | --- | --- |
| **stickman-video-director** | [doorlessai/stickman-video-director](https://github.com/doorlessai/stickman-video-director) | Python / AI Skill | Script → animated stickman Shorts/Reels/YouTube (20+ styles, VO, captions, SFX). |
| **free_stick_man_video_skill** | [i-amraj/free_stick_man_video_skill](https://github.com/i-amraj/free_stick_man_video_skill) | HTML / SVG / GSAP | 2D Forward Kinematics (FK) stickman rig, ~35 SVG props, procedural backgrounds, continuous motion. |
| **Stickman-Studio** | [atharv01h/Stickman-Studio](https://github.com/atharv01h/Stickman-Studio) | Python / Canvas | Offline 13-track storyboard studio with Moving & Illustrated modes (zero API keys). |
| **stickman-skill** | [krishnagoswami52/stickman-skill](https://github.com/krishnagoswami52/stickman-skill) | Python / Kokoro TTS | Code-based stickman story films as MP4 with free built-in offline AI voiceover. |

---

## 2. Kinetic Typography & AI Film Directing (3 Repos)

| Skill / Repo | Link | Best For |
| --- | --- | --- |
| **kinetic-typography-skills** | [iart-ai/kinetic-typography-skills](https://github.com/iart-ai/kinetic-typography-skills) | Beat-synced kinetic typography, split-text reveals, lyric videos & title cards (CSS, GSAP, Framer Motion, Remotion). |
| **visual-skills** | [smixs/visual-skills](https://github.com/smixs/visual-skills) | Cinematic dramaturgy (Murch, blocking, montage) + prompt syntax for Seedance, Kling, Veo, Nano Banana & GPT Image. |
| **director-skills** | [0xhughs/director-skills](https://github.com/0xhughs/director-skills) | Full AI filmmaking pipeline router (idea → screenplay → shotlist → visual bible → model adaptation → QA). |

---

## 3. 12 Animation & Programmatic Video Libraries

| Library | GitHub Repository | Quick Install | Primary Use Case |
| --- | --- | --- | --- |
| **Remotion** | [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | `npx create-video@latest` | React/TypeScript programmatic MP4 videos, captions, data-driven templates. |
| **HyperFrames** | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | See repo README | Deterministic HTML/CSS video composition built for agentic workflows. |
| **Motion Canvas** | [motion-canvas/motion-canvas](https://github.com/motion-canvas/motion-canvas) | `npm init @motion-canvas@latest` | Technical explainers, code animations & vector diagrams in TypeScript. |
| **GSAP** | [greensock/GSAP](https://github.com/greensock/GSAP) | `npm i gsap` | Precision timelines, easing curves, SplitText & continuous camera motion. |
| **Three.js** | [mrdoob/three.js](https://github.com/mrdoob/three.js) | `npm i three` | 3D WebGL/WebGPU scenes, PBR lighting, shaders & GLB export to Blender. |
| **Anime.js** | [juliangarnier/anime](https://github.com/juliangarnier/anime) | `npm i animejs` | Lightweight SVG, CSS & DOM animation timelines and logo reveals. |
| **Two.js** | [jonobr1/two.js](https://github.com/jonobr1/two.js) | `npm i two.js` | Renderer-agnostic 2D vector drawing API (SVG, Canvas, WebGL). |
| **Konva.js** | [konvajs/konva](https://github.com/konvajs/konva) | `npm i konva` | Interactive 2D Canvas scene graph, layers, drag/drop & storyboard UIs. |
| **Zdog** | [metafizzy/zdog](https://github.com/metafizzy/zdog) | `npm i zdog` | Lightweight flat/clay pseudo-3D engine for Canvas & SVG. |
| **Lottie Web** | [airbnb/lottie-web](https://github.com/airbnb/lottie-web) | `npm i lottie-web` | Native playback of After Effects / Bodymovin JSON animations. |
| **Matter.js** | [liabru/matter-js](https://github.com/liabru/matter-js) | `npm i matter-js` | 2D rigid-body physics (gravity, collisions, joints, comedy ragdolls). |
| **p5.js** | [processing/p5.js](https://github.com/processing/p5.js) | `npm i p5` | Generative art, noise textures, particles & procedural backgrounds. |

---

## 4. 3D Environment Assets & Layout References

| Resource | Link | What It Provides |
| --- | --- | --- |
| **asia-3d-assets** | [PandhuWibowo/asia-3d-assets](https://github.com/PandhuWibowo/asia-3d-assets) | Ready-to-use Indonesian/Southeast Asian 3D `.glb` props (rain tree, mango tree, utility pole, bakso cart, angkot, etc.). |
| **JakSim** | [alexandephilia/JakSim](https://github.com/alexandephilia/JakSim) | Reference layout & asset density for crowded Indonesian urban environments. |
| **Poly Haven HDRIs** | [polyhaven.com/hdris](https://polyhaven.com/hdris) | Free CC0 HDRI skies. Recommended Golden Hour example: `qwantani_sunset_puresky_2k.hdr`. |

---

## 5. Core Production Toolchain & Recommended Agent Skills

### Toolchain
- **[Blender 5.x](https://www.blender.org/)** — Cycles GPU path tracing, PBR shaders, AgX color management & headless cloud rendering.
- **[FFmpeg](https://ffmpeg.org/)** — Video/audio encoding (`libx264` + `aac`), sidechain auto-ducking, `-14 LUFS` normalization, and frame QC.
- **[Google Colab Pro](https://colab.research.google.com/)** — Cloud GPU rendering (`L4` / `A100` / `G4` / `T4`) for Cycles sequences.
- **[ElevenLabs](https://elevenlabs.io/)** — Natural expressive multilingual TTS (`eleven_v4` with inline emotion tags), SFX & music.
- **[Playwright](https://playwright.dev/)** — Deterministic frame-by-frame browser capture (`window.seekToTime(t)`) for HTML/SVG/WebGL videos.
- **[Pillow (PIL)](https://python-pillow.org/)** — Fast local transparent PNG overlay generation (subtitles, floating scores, badges).
- **[EYD V (Kemendikdasmen RI)](https://ejaan.kemendikdasmen.go.id/)** — Official Indonesian spelling standard for formal narration & subtitles.

### Recommended Agent Skill Roles (Used in Workflows)
- **`openmotion-director` & `cinetic`** — Shot pacing, `CUT TO:` camera discipline, visual continuity, and sound-picture alignment.
- **`threejs-materials`, `threejs-lighting`, `threejs-textures`, `threejs-postprocessing`** — PBR textures, normal/roughness maps, lighting ratios, and grading principles.
- **`svg-character-animation` & `pose-library-design`** — Clean FK rigs, reusable pose cycles, and expressive motion timing.
- **`character-animation-qa`** — Automated frame sampling, Playwright preview & FFprobe verification checks.
- **`elevenlabs` & `ffmpeg-skill`** — TTS prompt crafting, pause handling, sidechain ducking, and broadcast-ready MP4 mastering.

### Repo-Included Skills, Rules & Flagship 3D Helpers
- **Primary Flagship 3D Track (Blender 5.x Cycles + Google Colab Pro):**
  - [`rules/06-3d-modeling-clothing-pbr-water.md`](./rules/06-3d-modeling-clothing-pbr-water.md) — Quad `bmesh` modeling, `Subsurf` + `Weighted Normals`, layered clothing, PBR fabric sheen & cavity AO, wet puddles & procedural water splash.
  - [`examples/blender/modeling_pbr_water_helpers.py`](./examples/blender/modeling_pbr_water_helpers.py) — Ready-to-import Blender 5.x helpers for topology cleanup, fabric shaders, wet asphalt & rain/splash FX.
  - [`examples/blender/pbr_and_outline_helpers.py`](./examples/blender/pbr_and_outline_helpers.py) — Cycles-safe `Solidify` outline, Golden Hour HDRI world & `TRACK_TO` `CUT TO:` camera helpers.
  - [`examples/blender/camera_raycast_audit.py`](./examples/blender/camera_raycast_audit.py) — Pre-render `< 2.0m` obstruction sweep across all cameras.
- **Cross-Pipeline Cinematography & Acting:**
  - [`rules/05-cinematography-acting-and-fx.md`](./rules/05-cinematography-acting-and-fx.md) — Shot variation (`ECU–LS`, `OTS`, `Dutch`), camera orbit/shake, 4-stage reaction beat, layered idle motion & weather/lightning FX.
- **Low-Spec / Fast Preview Track (Three.js r170 Single-File HTML):**
  - [`skills/threejs-procedural-3d-cartoon/SKILL.md`](./skills/threejs-procedural-3d-cartoon/SKILL.md) — Local repo skill for browser-native procedural 3D toy-cartoon scenes (`9:16`, pure `t` loop).
  - [`examples/threejs/halte_hujan_starter.html`](./examples/threejs/halte_hujan_starter.html) & [`examples/threejs/capture_threejs_mp4.mjs`](./examples/threejs/capture_threejs_mp4.mjs).
