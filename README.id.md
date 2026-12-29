![Explainer Video Rules](./assets/banner.svg)

# Explainer Video Rules (`explainer-video-rules`)

[English](./README.md) | **Bahasa Indonesia**

Kumpulan **aturan AI agent, katalog skill dengan *hotlink* langsung ke repositori GitHub, serta template kode & notebook Google Colab** untuk memproduksi video **explainer 2D, *stickman storytelling*, tipografi kinetik, *motion graphics*, dan animasi 3D *stylized* (Blender Cycles + Cloud GPU + ElevenLabs)** secara deterministik dan konsisten.

> Salin atau rujuk repositori ini di dalam proyek video Anda agar AI agent mematuhi standar visual, pencahayaan, kamera, audio, dan *quality control* — bukan menghasilkan video generik, berkedip, atau gagal render.

---

## Struktur Repositori

```text
explainer-video-rules/
├── README.md                          # Halaman utama bahasa Inggris
├── README.id.md                       # Halaman utama bahasa Indonesia (EYD V)
├── AGENTS.md                          # Aturan induk universal & tabel routing AI agent
├── CLAUDE.md                          # Titik masuk untuk Claude Code & agen kompatibel
├── .cursorrules                       # Ringkasan aturan padat untuk Cursor
├── .gitignore                         # Mengabaikan file media berat, cache, rahasia & file OS
├── SKILLS_AND_LINKS.md                # Katalog lengkap skill & repositori beserta hotlink GitHub
├── rules/                             # Aturan modular (dimuat sesuai kebutuhan / on-demand)
│   ├── README.md                      # Indeks aturan & panduan kapan harus membacanya
│   ├── 01-core-code-to-video.md       # Render deterministik, Quality Doctrine, audio & QC gate
│   ├── 02-blender-cycles-3d-stylized.md # PBR, HDRI Golden Hour, outline Cycles, kamera CUT TO, joget luwes
│   ├── 03-cloud-render-and-compositing.md # Render Colab Pro Cycles GPU + compositing lokal grid 100px
│   └── 04-voiceover-elevenlabs-audio.md # Voiceover ElevenLabs eleven_v4 natural, fonetik & mix -14 LUFS
└── examples/                          # Template siap pakai & siap dijalankan
    ├── README.md                      # Panduan pemakaian setiap template
    ├── colab/
    │   └── blender_cycles_render_template.ipynb # Render GPU Colab Pro + overlay + auto-stop
    ├── blender/
    │   ├── pbr_and_outline_helpers.py # Helper Blender 5.x (outline, PBR, HDRI & kamera TRACK_TO)
    │   └── camera_raycast_audit.py    # Audit raycast < 2,0 m pada seluruh kamera sebelum render cloud
    ├── compositing/
    │   └── grid_calibration_and_composite.py # Grid kalibrasi 100px + compositor lokal Pillow/FFmpeg
    └── audio/
        └── mix_audio_template.mjs     # Mixer audio Node.js + FFmpeg (-14 LUFS + auto-ducking)
```

---

## Panduan Integrasi Multi-Agent

| AI Agent / Editor | File yang Dibaca Otomatis | Keterangan |
| --- | --- | --- |
| **Antigravity / Codex / Gemini CLI** | `AGENTS.md` | Mengarahkan tugas secara *on-demand* ke `rules/*.md` dan `SKILLS_AND_LINKS.md`. |
| **Claude Code** | `CLAUDE.md` | Merujuk ke `AGENTS.md` dan hanya memuat modul `rules/*.md` yang relevan. |
| **Cursor** | `.cursorrules` | Aturan inti ringkas dengan referensi lengkap ke folder `rules/`. |

---

## Dua Alur Produksi Utama

### 1. Explainer 2D, Stickman & Motion Graphics (*Code-First*)
1. **Brief & Pemecahan *Beat*** (2–4 detik per *beat*, rasio `9:16` / `16:9` / `1:1`).
2. **Pilih Stack** dari [`SKILLS_AND_LINKS.md`](./SKILLS_AND_LINKS.md) (Remotion, HyperFrames, Motion Canvas, GSAP, atau *rig* FK Stickman).
3. **Voiceover & Kunci Waktu** (Kokoro TTS offline atau ElevenLabs `eleven_v4` → `-14 LUFS`).
4. **Render Deterministik** (`seekToTime(t)` / `useCurrentFrame()`) + encode FFmpeg & audit QC.

### 2. Animasi 3D *Stylized* / Chibi (Blender Cycles + Cloud GPU)
1. **Material PBR & Pencahayaan** ([`rules/02-blender-cycles-3d-stylized.md`](./rules/02-blender-cycles-3d-stylized.md)): Tekstur prosedural/foto, *normal/roughness/puddle map*, AO, *weathering*, SSS kulit hangat, *outline* `Solidify` aman untuk Cycles, HDRI *Golden Hour* asli (`qwantani_sunset_puresky_2k.hdr`), dan kamera `CUT TO:` terpisah pada `timeline_markers` dengan *constraint* `TRACK_TO`.
2. **Audit Pra-Render**: Pastikan arah rotasi sendi lokal benar, animasi joget sinkron BPM dan luwes, lalu jalankan [`examples/blender/camera_raycast_audit.py`](./examples/blender/camera_raycast_audit.py) agar tidak ada kamera yang berada di belakang/dalam mesh.
3. **Render Frame Mentah di Cloud** ([`rules/03-cloud-render-and-compositing.md`](./rules/03-cloud-render-and-compositing.md)): Jalankan [`examples/colab/blender_cycles_render_template.ipynb`](./examples/colab/blender_cycles_render_template.ipynb) di Google Colab Pro (`L4`/`A100`/`G4`/`T4`, `16 samples`, *adaptive sampling*, OIDN, *auto-resume*, dan `runtime.unassign()` otomatis).
4. **Compositing Lokal & Audio Terpisah**: Buat VO natural mengikuti [`rules/04-voiceover-elevenlabs-audio.md`](./rules/04-voiceover-elevenlabs-audio.md), campur audio lewat [`examples/audio/mix_audio_template.mjs`](./examples/audio/mix_audio_template.mjs), ukur koordinat skor/teks memakai *grid* `100px`, lalu gabungkan secara lokal memakai [`examples/compositing/grid_calibration_and_composite.py`](./examples/compositing/grid_calibration_and_composite.py) (~1 menit tanpa render ulang 3D).

---

## Ringkasan Hotlink Penting

Daftar lengkap tersedia di **[`SKILLS_AND_LINKS.md`](./SKILLS_AND_LINKS.md)**

- **Stickman:** [stickman-video-director](https://github.com/doorlessai/stickman-video-director) · [free_stick_man_video_skill](https://github.com/i-amraj/free_stick_man_video_skill) · [Stickman-Studio](https://github.com/atharv01h/Stickman-Studio) · [stickman-skill](https://github.com/krishnagoswami52/stickman-skill)
- **Tipografi Kinetik & Penyutradaraan:** [kinetic-typography-skills](https://github.com/iart-ai/kinetic-typography-skills) · [visual-skills](https://github.com/smixs/visual-skills) · [director-skills](https://github.com/0xhughs/director-skills)
- **Video Programatik & 3D:** [Remotion](https://github.com/remotion-dev/remotion) · [HyperFrames](https://github.com/heygen-com/hyperframes) · [Motion Canvas](https://github.com/motion-canvas/motion-canvas) · [GSAP](https://github.com/greensock/GSAP) · [Three.js](https://github.com/mrdoob/three.js)
- **Aset 3D & Alat Utama:** [asia-3d-assets](https://github.com/PandhuWibowo/asia-3d-assets) · [JakSim](https://github.com/alexandephilia/JakSim) · [Blender](https://www.blender.org/) · [Poly Haven HDRIs](https://polyhaven.com/hdris) · [FFmpeg](https://ffmpeg.org/) · [Google Colab](https://colab.research.google.com/)

---

## Contoh Prompt Cepat

> "Baca `AGENTS.md` dan `rules/01-core-code-to-video.md`. Buatkan video explainer 9:16 berdurasi 30 detik tentang cara kerja DNS menggunakan Motion Canvas + GSAP dengan audio `-14 LUFS` dan subtitle di *safe zone*."

> "Baca `AGENTS.md`, `rules/02-blender-cycles-3d-stylized.md`, dan `rules/03-cloud-render-and-compositing.md`. Siapkan scene Blender 5.x Cycles bertema *Golden Hour* dengan kamera `CUT TO:` + `TRACK_TO`, jalankan audit *raycast*, lalu siapkan notebook Colab Pro."

---

## Cara Push ke GitHub

```bash
cd explainer-video-rules
git init
git add .
git commit -m "feat: initial explainer-video-rules & templates"
git branch -M main
git remote add origin https://github.com/ardianryan/explainer-video-rules.git
git push -u origin main
```

---

## Keamanan (Anti-RCE & Injection)

Seluruh template skrip dirancang aman tanpa eksekusi shell dinamis maupun injeksi kode:
- Seluruh pemanggilan proses memakai `subprocess.run([...], check=True)` / `execFileSync` / `spawnSync` (`shell=False`).
- Notebook Colab mengirim parameter ke Blender melalui file JSON statis (`/content/render_config.json`), bukan interpolasi *f-string* ke dalam skrip Python.
- `mix_audio_template.mjs` memvalidasi ID *cue* (`/^[a-zA-Z0-9_-]+$/`) dan nilai angka waktu sebelum menyusun argumen FFmpeg.
- `assets/banner.svg` murni memakai CSS `@keyframes` (tanpa `<script>`, tanpa `foreignObject`, tanpa URL eksternal).

## Lisensi

MIT — bebas di-*fork*, dimodifikasi, dan dikembangkan untuk alur kerja produksi video explainer maupun animasi *stylized* Anda.
