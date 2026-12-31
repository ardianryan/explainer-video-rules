![Explainer Video Rules](./assets/banner.svg)

# Explainer Video Rules (`explainer-video-rules`)

**English** | [Bahasa Indonesia](./README.id.md) | [Changelog](./CHANGELOG.md)

Battle-tested **AI agent rules, required skills with direct GitHub links, and runnable code/Colab templates** for producing deterministic **2D explainer, stickman storytelling, kinetic typography, motion graphics, and 3D stylized (Blender Cycles + Cloud GPU + ElevenLabs)** videos with AI coding agents.

> Drop this repo into your project (or reference it from `AGENTS.md` / `CLAUDE.md` / `.cursorrules`) so AI agents produce cinematic, reproducible, broadcast-ready videos instead of generic, flickering, poorly lit outputs.

---

## Quick Start — Use as Your Production Core (Step-by-Step)

Treat this repository as your **core studio backbone**. Every new video/episode lives in its own isolated folder inside `projects/` (already in `.gitignore`), so heavy renders never pollute or conflict when you pull new rule updates.

### Step 1 — Clone the Core Repo
```bash
git clone https://github.com/ardianryan/explainer-video-rules.git my-video-studio
cd my-video-studio
```

### Step 2 — Check Local Prerequisites (`doctor.py`)
```bash
python3 scripts/doctor.py
```
- **Core (all videos):** `ffmpeg`, `ffprobe`, `python3` (+ `Pillow` for compositing), and `node` (Node.js 18+).
- **For 3D stylized videos:** [Blender](https://www.blender.org/) 5.x (local scene building & quick EEVEE checks) + [Google Colab](https://colab.research.google.com/) Pro (fast Cycles GPU rendering).
- **Optional:** ElevenLabs (`eleven_v4`) or Kokoro TTS for voiceover, and Playwright for crisp `60 fps` UI inserts.

### Step 3 — Open the Folder in Your AI Coding Agent
Open `my-video-studio/` in **Antigravity, Cursor, Claude Code, or Codex**. Your agent automatically reads `AGENTS.md`, `CLAUDE.md`, or `.cursorrules` and loads only the relevant `rules/*.md` module on demand.

### Step 4 — Scaffold an Isolated Episode (`new_episode.py`)
```bash
python3 scripts/new_episode.py ep1-my-topic --type 3d   # or --type 2d | --type threejs
```
This creates a ready-to-use folder inside `projects/ep1-my-topic/` with `BRIEF.md` and copied starter templates (Colab notebook, local compositor, audio mixer). Then prompt your agent:
```text
Read AGENTS.md, projects/ep1-my-topic/BRIEF.md, and the relevant rules/*.md modules.
Keep all edits inside projects/ep1-my-topic/ (do not modify core files).
Start with the script, beat breakdown, and local preview plan first.
```

### Step 5 — Local Pre-Flight Preview & Audits
Before spending cloud GPU quota:
1. Render fast **EEVEE preview stills** (`540×960`).
2. For seated/furniture scenes, run a **side-3/4 contact audit** (verify hips sit flat on the seat, knees clear the front edge, slippers rest on the floor).
3. Run [`examples/blender/camera_raycast_audit.py`](./examples/blender/camera_raycast_audit.py) to confirm **zero** cameras sit behind/inside walls (`< 2.0 m`).

### Step 6 — Cloud GPU Render & 1-Minute Local Composite
1. Upload **`blender_cycles_render_template.ipynb`** to **Google Colab** (*File → Upload notebook*).
2. Upload your packed **`.blend`** file to **Google Drive** (`MyDrive/<project>/`) — *do not upload `.blend` into Colab's notebook dialog, and skip macOS `._*` shadow files on exFAT drives*.
3. Run all cells on GPU (`L4`/`A100`/`G4`/`T4`). Auto-resume protects your progress, and `runtime.unassign()` stops billing automatically when finished.
4. Download `frames/` into `projects/<episode-name>/exports/colab_frames/`, calibrate overlays with `--mode grid`, and run `--mode composite` via [`examples/compositing/grid_calibration_and_composite.py`](./examples/compositing/grid_calibration_and_composite.py) (~1 minute locally for subtitles, `60 fps` UI/recap inserts, and `-14 LUFS` audio — zero 3D re-render needed for text/audio edits).

---

## Repository Structure

```text
explainer-video-rules/
├── README.md                          # English landing page & quick start
├── README.id.md                       # Indonesian landing page (EYD V)
├── AGENTS.md                          # Universal AI agent master rulebook & routing table
├── CLAUDE.md                          # Entrypoint for Claude Code / compatible agents
├── .cursorrules                       # Concise high-signal rules for Cursor
├── .gitignore                         # Ignores heavy media, caches, secrets & OS junk
├── SKILLS_AND_LINKS.md                # Curated catalog of all skills & repos with GitHub hotlinks
├── rules/                             # Modular on-demand production rules
│   ├── README.md                      # Rule index & when to load each file
│   ├── 01-core-code-to-video.md       # Deterministic render, Quality Doctrine, audio & QC gate
│   ├── 02-blender-cycles-3d-stylized.md # PBR, Golden Hour HDRI, Solidify outline, CUT TO cameras, dance rig
│   ├── 03-cloud-render-and-compositing.md # Colab Pro Cycles GPU + 100px-grid local compositing
│   ├── 04-voiceover-elevenlabs-audio.md # ElevenLabs eleven_v4 natural pauses, phonetics & -14 LUFS mix
│   ├── 05-cinematography-acting-and-fx.md # Shot variation, orbit/shake, reaction beat, idle & weather FX
│   └── 06-3d-modeling-clothing-pbr-water.md # Primary 3D: quad modeling, clothing, PBR fabric & water splash
├── skills/                            # Local repo-scoped skills
│   └── threejs-procedural-3d-cartoon/ # Low-Spec Track: Three.js r170 procedural 3D preview skill
│       └── SKILL.md
├── scripts/                           # Core CLI utilities
│   ├── doctor.py                      # Environment check (ffmpeg, ffprobe, node, Pillow, Blender)
│   └── new_episode.py                 # Scaffolds isolated projects/<slug>/ episode workspace
└── examples/                          # Runnable starter templates
    ├── README.md                      # Usage guide for every example
    ├── colab/
    │   └── blender_cycles_render_template.ipynb # Colab Pro GPU render + overlay + auto-stop
    ├── blender/
    │   ├── pbr_and_outline_helpers.py # Blender 5.x outline, PBR, HDRI & TRACK_TO camera helpers
    │   ├── modeling_pbr_water_helpers.py # Quad cleanup, Subsurf, fabric sheen/AO & rain/splash FX
    │   └── camera_raycast_audit.py    # Pre-render < 2.0m obstruction sweep for all CUT TO cameras
    ├── compositing/
    │   └── grid_calibration_and_composite.py # 100px calibration grid + Pillow/FFmpeg local compositor
    ├── threejs/
    │   ├── halte_hujan_starter.html   # Single-file Three.js r170 9:16 procedural night-rain scene
    │   └── capture_threejs_mp4.mjs    # Deterministic Playwright + FFmpeg MP4 recorder
    └── audio/
        └── mix_audio_template.mjs     # Node.js + FFmpeg broadcast mixer (-14 LUFS + sidechain ducking)
```

### Isolated Episode Anatomy (`projects/<slug>/`)
```text
projects/ep1-my-topic/                 # Ignored by Git so core updates stay clean
├── BRIEF.md                           # Specs, voice profiles, beat breakdown & QC checklist
├── assets/                            # vo/ (.mp3), audio/ (BGM/SFX), images/
├── blender/                           # (3D) scene builder, packed .blend, render_colab.ipynb
├── ui-phone/                          # (3D) optional 60fps flagship UI inserts (HTML/SVG/Playwright)
├── scripts/                           # mix_audio.mjs & composite_local.py
└── exports/                           # eevee_checks/, colab_frames/, qc/, final MP4
```

### End-to-End Production Flow

```mermaid
flowchart LR
  A["1. Clone Core + doctor.py"] --> B["2. new_episode.py + BRIEF.md"]
  B --> C["3. Script + VO (eleven_v4)"]
  C --> D["4. EEVEE Stills + Side/Raycast Audits"]
  D --> E["5. Colab GPU Raw 3D Frames"]
  E --> F["6. Local Composite (100px grid + -14 LUFS)"]
  F --> G["7. ffprobe + 6-Frame QC"]
```

---

## Multi-Agent Setup

| Agent / Tool | File Automatically Read | Notes |
| --- | --- | --- |
| **Antigravity / Codex / Gemini CLI** | `AGENTS.md` | Routes tasks on-demand to `rules/*.md` and `SKILLS_AND_LINKS.md`. |
| **Claude Code** | `CLAUDE.md` | Points to `AGENTS.md` and selectively loads only needed `rules/*.md`. |
| **Cursor** | `.cursorrules` | Distilled ruleset with pointers to full specs in `rules/`. |

---

## Two Core Production Pipelines

### 1. Code-First 2D Explainer / Stickman / Motion Graphics
1. **Brief & Beat Breakdown** (2–4s beats, target aspect `9:16` / `16:9` / `1:1`).
2. **Select Stack** from [`SKILLS_AND_LINKS.md`](./SKILLS_AND_LINKS.md) (e.g. Remotion, HyperFrames, Motion Canvas, GSAP, Stickman FK rig).
3. **Voiceover & Timing Lock** (Kokoro offline TTS or ElevenLabs `eleven_v4` → `-14 LUFS`).
4. **Deterministic Render** (`seekToTime(t)` / `useCurrentFrame()`) + FFmpeg encode & QC gate.

### 2. 3D Stylized / Chibi (Blender Cycles + Cloud GPU)
1. **Scene & PBR Setup** ([`rules/02-blender-cycles-3d-stylized.md`](./rules/02-blender-cycles-3d-stylized.md)): Procedural/photo textures, normal/roughness/puddle maps, AO, weathering, warm SSS, Cycles-safe `Solidify` outline, Golden Hour HDRI (`qwantani_sunset_puresky_2k.hdr`), and `CUT TO:` cameras on `timeline_markers` with `TRACK_TO`.
2. **Pre-Flight Audits**: Verify local joint rotation signs, expressive BPM-synced dance rig, and run [`examples/blender/camera_raycast_audit.py`](./examples/blender/camera_raycast_audit.py) so **zero** cameras sit behind/inside geometry.
3. **Cloud Render Clean Raw Frames** ([`rules/03-cloud-render-and-compositing.md`](./rules/03-cloud-render-and-compositing.md)): Run [`examples/colab/blender_cycles_render_template.ipynb`](./examples/colab/blender_cycles_render_template.ipynb) on Google Colab Pro (`L4`/`A100`/`G4`/`T4`, `16 samples`, adaptive sampling, OIDN, auto-resume, auto `runtime.unassign()`).
4. **Decoupled Local Compositing & Audio**: Generate natural VO via [`rules/04-voiceover-elevenlabs-audio.md`](./rules/04-voiceover-elevenlabs-audio.md), mix with [`examples/audio/mix_audio_template.mjs`](./examples/audio/mix_audio_template.mjs), calibrate floating score/text coordinates using a `100px` grid, and composite locally with [`examples/compositing/grid_calibration_and_composite.py`](./examples/compositing/grid_calibration_and_composite.py) in ~1 minute without re-rendering 3D.

---

## Essential Hotlinks (Summary)

Full categorized catalog: **[`SKILLS_AND_LINKS.md`](./SKILLS_AND_LINKS.md)**

- **Stickman:** [stickman-video-director](https://github.com/doorlessai/stickman-video-director) · [free_stick_man_video_skill](https://github.com/i-amraj/free_stick_man_video_skill) · [Stickman-Studio](https://github.com/atharv01h/Stickman-Studio) · [stickman-skill](https://github.com/krishnagoswami52/stickman-skill)
- **Kinetic Typography & Directing:** [kinetic-typography-skills](https://github.com/iart-ai/kinetic-typography-skills) · [visual-skills](https://github.com/smixs/visual-skills) · [director-skills](https://github.com/0xhughs/director-skills)
- **Programmatic Video & 3D:** [Remotion](https://github.com/remotion-dev/remotion) · [HyperFrames](https://github.com/heygen-com/hyperframes) · [Motion Canvas](https://github.com/motion-canvas/motion-canvas) · [GSAP](https://github.com/greensock/GSAP) · [Three.js](https://github.com/mrdoob/three.js)
- **3D Assets & Tools:** [asia-3d-assets](https://github.com/PandhuWibowo/asia-3d-assets) · [JakSim](https://github.com/alexandephilia/JakSim) · [Blender](https://www.blender.org/) · [Poly Haven HDRIs](https://polyhaven.com/hdris) · [FFmpeg](https://ffmpeg.org/) · [Google Colab](https://colab.research.google.com/)

---

## Prompt Playbook (4 Common Scenarios)

### 1. New 2D Explainer / Stickman
> "Read `AGENTS.md` and `rules/01-core-code-to-video.md`. Build a 30s `9:16` explainer in `projects/ep1-dns/` using Motion Canvas + GSAP with `-14 LUFS` audio and safe-zone captions."

### 2. New 3D Stylized Hybrid (Blender + Colab Pro)
> "Read `AGENTS.md`, `rules/02-blender-cycles-3d-stylized.md`, and `rules/03-cloud-render-and-compositing.md`. Build a Golden Hour scene in `projects/ep2-story/` with multi-part props, articulated rigs, 2-frame RMS lip-sync, `CUT TO:` `TRACK_TO` cameras, run raycast + side-3/4 contact audits, and prep `blender/render_colab.ipynb`."

### 3. Fast Local Revision (VO, Subtitles, or Recap Insert — Zero 3D Re-Render)
> "Read `rules/03-cloud-render-and-compositing.md` and `rules/04-voiceover-elevenlabs-audio.md`. Update the subtitles / replace the attached recap MP4 / tweak the `-14 LUFS` mix inside `projects/ep2-story/` and re-run `scripts/composite_local.py` without touching the rendered 3D frames."

### 4. Fix 3D Lighting, Contact, or Camera Framing Before Cloud Render
> "Read `rules/02-blender-cycles-3d-stylized.md`. Clear `timeline_markers` in memory only, render a side-3/4 EEVEE contact check for seated pose and prop grip, fix any cushion clipping or sky leak, re-pack `.blend`, and verify all 5 camera stills."

---

## Pre-Render & Final Delivery Checklists

### Pre-Render Gate (Before Colab GPU)
- [ ] `python3 scripts/doctor.py` passes core tools (`ffmpeg`, `ffprobe`, `node`).
- [ ] Multi-part room & props closed (`Room_Ceiling`, trim, warm `AREA` fill) — zero sky leak.
- [ ] Side-3/4 EEVEE check confirms seated hips rest on cushion, knees clear front edge, feet/slippers sit flat on floor.
- [ ] `camera_raycast_audit.py` reports **zero** obstructions `< 2.0 m`.
- [ ] Local joint axes verified (`rx < 0` swings forward) + Bezier easing + offset blinks + 2-frame RMS lip-sync.
- [ ] Stale `frames/` folder on Google Drive deleted/renamed before rendering a new `.blend` version.

### Final Delivery Gate (After Local Composite)
- [ ] `ffprobe` confirms target resolution, fps (`30`/`60`), duration, H.264 video, and AAC `48 kHz` stereo audio.
- [ ] Audio loudness normalized to **`-14 LUFS`** with sidechain BGM ducking.
- [ ] Subtitles sit inside safe zone with clean spelling (no phonetic hacks like `ra-pènak`).
- [ ] Visual inspection of **6 sampled frames** including transition joins (`3D → UI`, `UI → recap`, and GPU-switch seams).

---

## Troubleshooting Quick Table

| Symptom / Error | Root Cause | Fix |
| --- | --- | --- |
| `SyntaxError: Unexpected token '(' ... is not valid JSON` in Colab | Uploaded Zstd-compressed `.blend` (or `._*.ipynb`) to Colab instead of `.ipynb` | Upload `.ipynb` to **Colab** (*File → Upload notebook*) and `.blend` to **Google Drive** |
| Solid black Cycles frames | Camera behind wall, empty `compositing_node_group`, or missing ceiling/light | Run `camera_raycast_audit.py`; set `compositing_node_group = None` |
| Characters render solid black in Cycles | `Solidify` outline ignores `use_backface_culling` in Cycles | Use `LightPath.Is Camera Ray × (1 - Geometry.Backfacing)` + `transparent_max_bounces >= 12` |
| Arms swing behind the character's back | Wrong local X rotation sign on Z-up rig facing `-Y` | Use `rx < 0` to swing arms forward in front of chest |
| Knees/shins clip through sofa cushion | Sofa seat too deep or pelvis floating too high | Match seat depth to chibi thigh length; run side-3/4 EEVEE check; cap seated bob to `±0.8 cm` |
| Forgot to replace `.blend` on fast GPU (G4/A100) | Old `.blend` already started rendering | Click **Stop** on the **render cell only**, `rm -f .../frames/*.png`, re-run that cell |
| GPU downgraded mid-render (`G4 → L4 → T4`) | Colab quota/availability shift | Re-run notebook; *auto-resume* skips finished frames (`> 10 KB`) with matching OIDN color |
| Random `4 KB` `._*` files break uploads/zips | macOS AppleDouble metadata on exFAT external drives | Ignore `._*` during upload and delete `._*` after unzipping locally |

---

## Updating Your Core Rules

Because `projects/` and heavy render outputs are ignored by `.gitignore`, you can safely pull the latest rules and templates anytime without touching your episodes:

```bash
cd my-video-studio
git pull origin main
```

---

## Security Notes

All runnable templates avoid shell injection and dynamic code execution:
- `subprocess.run([...], check=True)` / `execFileSync` / `spawnSync` (`shell=False`) everywhere.
- Colab notebook passes parameters to Blender via a static JSON config (`/content/render_config.json`) instead of f-string code generation.
- `mix_audio_template.mjs` validates cue IDs and numeric timestamps before constructing FFmpeg arguments.
- `assets/banner.svg` uses pure CSS `@keyframes` (no `<script>`, no `foreignObject`, no external requests).

## License

MIT — feel free to fork, adapt, and extend for your own explainer and stylized animation workflows.
