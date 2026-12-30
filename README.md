![Explainer Video Rules](./assets/banner.svg)

# Explainer Video Rules (`explainer-video-rules`)

**English** | [Bahasa Indonesia](./README.id.md)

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

### Step 2 — Check Local Prerequisites
- **Core (all videos):** `ffmpeg`, `python3` (+ `Pillow` for compositing), and `node` (Node.js 18+).
- **For 3D stylized videos:** [Blender](https://www.blender.org/) 5.x (for local scene building & quick EEVEE checks) + [Google Colab](https://colab.research.google.com/) Pro (for fast Cycles GPU rendering).
- **Optional:** ElevenLabs (`eleven_v4`) or Kokoro TTS for voiceover, and Playwright for crisp `60 fps` UI inserts.

### Step 3 — Open the Folder in Your AI Coding Agent
Open `my-video-studio/` in **Antigravity, Cursor, Claude Code, or Codex**. Your agent automatically reads `AGENTS.md`, `CLAUDE.md`, or `.cursorrules` and loads only the relevant `rules/*.md` module on demand.

### Step 4 — Create an Isolated Episode in `projects/<episode-name>/`
Start your first video with a prompt like this:
```text
Read AGENTS.md and the relevant rules/*.md modules.
Create a new isolated episode inside projects/ep1-my-topic/ (do not modify core files).
Specs: 9:16, 45 seconds, Indonesian voiceover (eleven_v4 / casual tone),
3D stylized Golden Hour scene with multi-part props, articulated character rigs,
and decoupled local compositing (-14 LUFS audio + safe-zone subtitles).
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
│   └── 04-voiceover-elevenlabs-audio.md # ElevenLabs eleven_v4 natural pauses, phonetics & -14 LUFS mix
└── examples/                          # Runnable starter templates
    ├── README.md                      # Usage guide for every example
    ├── colab/
    │   └── blender_cycles_render_template.ipynb # Colab Pro GPU render + overlay + auto-stop
    ├── blender/
    │   ├── pbr_and_outline_helpers.py # Blender 5.x outline, PBR, HDRI & TRACK_TO camera helpers
    │   └── camera_raycast_audit.py    # Pre-render < 2.0m obstruction sweep for all CUT TO cameras
    ├── compositing/
    │   └── grid_calibration_and_composite.py # 100px calibration grid + Pillow/FFmpeg local compositor
    └── audio/
        └── mix_audio_template.mjs     # Node.js + FFmpeg broadcast mixer (-14 LUFS + sidechain ducking)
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

## Quick-Start Prompt Example

> "Read `AGENTS.md` and `rules/01-core-code-to-video.md`. Build a 30-second 9:16 explainer video about how DNS works using Motion Canvas + GSAP with `-14 LUFS` audio and safe-zone captions."

> "Read `AGENTS.md`, `rules/02-blender-cycles-3d-stylized.md`, and `rules/03-cloud-render-and-compositing.md`. Set up a Blender 5.x Cycles Golden Hour scene with `CUT TO:` `TRACK_TO` cameras, run the raycast audit, and prepare `blender_cycles_render_template.ipynb` for Colab Pro."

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
