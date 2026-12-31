![Explainer Video Rules](./assets/banner.svg)

# Explainer Video Rules (`explainer-video-rules`)

[English](./README.md) | **Bahasa Indonesia** | [Changelog](./CHANGELOG.md)

Kumpulan **aturan AI agent, katalog skill dengan *hotlink* langsung ke repositori GitHub, serta template kode & notebook Google Colab** untuk memproduksi video **explainer 2D, *stickman storytelling*, tipografi kinetik, *motion graphics*, dan animasi 3D *stylized* (Blender Cycles + Cloud GPU + ElevenLabs)** secara deterministik dan konsisten.

> Salin atau rujuk repositori ini di dalam proyek video Anda agar AI agent mematuhi standar visual, pencahayaan, kamera, audio, dan *quality control* — bukan menghasilkan video generik, berkedip, atau gagal render.

---

## Mulai Cepat — Gunakan Repo Ini sebagai Core Produksi (Step-by-Step)

Jadikan repositori ini sebagai **core studio produksi video** Anda. Setiap episode baru disimpan di folder terpisah di dalam `projects/` (sudah masuk `.gitignore`), sehingga render berat tidak pernah tercampur atau bentrok saat Anda menarik pembaruan *rules*.

### Langkah 1 — Clone Repo Core
```bash
git clone https://github.com/ardianryan/explainer-video-rules.git my-video-studio
cd my-video-studio
```

### Langkah 2 — Cek Prasyarat Lokal (`doctor.py`)
```bash
python3 scripts/doctor.py
```
- **Wajib (semua video):** `ffmpeg`, `ffprobe`, `python3` (+ `Pillow` untuk *compositing*), dan `node` (Node.js 18+).
- **Untuk animasi 3D *stylized*:** [Blender](https://www.blender.org/) 5.x (merakit scene & cek cepat EEVEE di lokal) + [Google Colab](https://colab.research.google.com/) Pro (render Cycles GPU cepat di cloud).
- **Opsional:** ElevenLabs (`eleven_v4`) atau Kokoro TTS untuk *voiceover*, serta Playwright untuk *insert* UI `60 fps` tajam.

### Langkah 3 — Buka Folder di AI Coding Agent
Buka folder `my-video-studio/` di **Antigravity, Cursor, Claude Code, atau Codex**. AI agent akan otomatis membaca `AGENTS.md`, `CLAUDE.md`, atau `.cursorrules` lalu hanya memuat modul `rules/*.md` yang relevan sesuai kebutuhan.

### Langkah 4 — Buat Kerangka Episode Baru (`new_episode.py`)
```bash
python3 scripts/new_episode.py ep1-topik-ku --type 3d   # atau --type 2d | --type threejs
```
Perintah ini otomatis membuat folder terpisah di `projects/ep1-topik-ku/` lengkap dengan `BRIEF.md` dan salinan template siap pakai (notebook Colab, compositor lokal, mixer audio). Lalu kirim prompt:
```text
Baca AGENTS.md, projects/ep1-topik-ku/BRIEF.md, dan modul rules/*.md yang relevan.
Kerjakan seluruh perubahan di dalam projects/ep1-topik-ku/ (jangan ubah file core).
Mulai dari naskah, beat breakdown, dan rencana preview lokal dulu.
```

### Langkah 5 — Preview & Audit Pra-Render di Lokal
Sebelum menghabiskan kuota GPU cloud:
1. Render *still* verifikasi cepat dengan **EEVEE** (`540×960`).
2. Untuk adegan duduk/furnitur, jalankan **audit kontak sudut samping 3/4** (pastikan pinggul menempel rata di dudukan, lutut melewati tepi depan sofa, dan sandal menapak lantai).
3. Jalankan [`examples/blender/camera_raycast_audit.py`](./examples/blender/camera_raycast_audit.py) untuk memastikan **nol** kamera terhalang dinding/mesh (`< 2,0 m`).

### Langkah 6 — Render GPU di Colab & Compositing Lokal (~1 Menit)
1. Upload **`blender_cycles_render_template.ipynb`** ke **Google Colab** (*File → Upload notebook*).
2. Upload file **`.blend`** yang sudah di-*pack* ke **Google Drive** (`MyDrive/<proyek>/`) — *jangan upload `.blend` ke dialog notebook Colab, dan abaikan file bayangan `._*` bawaan macOS di harddisk exFAT*.
3. Jalankan seluruh sel di GPU (`L4`/`A100`/`G4`/`T4`). Fitur *auto-resume* melindungi progres Anda, dan `runtime.unassign()` otomatis memutus runtime setelah selesai.
4. Unduh folder `frames/` ke `projects/<nama-episode>/exports/colab_frames/`, kalibrasi posisi teks/skor memakai `--mode grid`, lalu jalankan `--mode composite` lewat [`examples/compositing/grid_calibration_and_composite.py`](./examples/compositing/grid_calibration_and_composite.py) (~1 menit di lokal untuk subtitle, *insert* UI/recap `60 fps`, dan audio `-14 LUFS` tanpa perlu render ulang 3D).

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
│   ├── 04-voiceover-elevenlabs-audio.md # Voiceover ElevenLabs eleven_v4 natural, fonetik & mix -14 LUFS
│   ├── 05-cinematography-acting-and-fx.md # Variasi shot, orbit/shake, reaction beat, idle & weather FX
│   └── 06-3d-modeling-clothing-pbr-water.md # Track Utama 3D: quad modeling, pakaian, PBR fabric & water splash
├── skills/                            # Skill lokal di dalam repo
│   └── threejs-procedural-3d-cartoon/ # Track Low-Spec: Three.js r170 preview 3D prosedural
│       └── SKILL.md
├── scripts/                           # Utilitas CLI core
│   ├── doctor.py                      # Cek lingkungan (ffmpeg, ffprobe, node, Pillow, Blender)
│   └── new_episode.py                 # Membuat folder episode terpisah projects/<slug>/
└── examples/                          # Template siap pakai & siap dijalankan
    ├── README.md                      # Panduan pemakaian setiap template
    ├── colab/
    │   └── blender_cycles_render_template.ipynb # Render GPU Colab Pro + overlay + auto-stop
    ├── blender/
    │   ├── pbr_and_outline_helpers.py # Helper Blender 5.x (outline, PBR, HDRI & kamera TRACK_TO)
    │   ├── modeling_pbr_water_helpers.py # Cleanup quad, Subsurf, fabric sheen/AO & rain/splash FX
    │   └── camera_raycast_audit.py    # Audit raycast < 2,0 m pada seluruh kamera sebelum render cloud
    ├── compositing/
    │   └── grid_calibration_and_composite.py # Grid kalibrasi 100px + compositor lokal Pillow/FFmpeg
    ├── threejs/
    │   ├── halte_hujan_starter.html   # Contoh single-file Three.js r170 9:16 halte malam hujan
    │   └── capture_threejs_mp4.mjs    # Recorder deterministik Playwright + FFmpeg ke MP4
    └── audio/
        └── mix_audio_template.mjs     # Mixer audio Node.js + FFmpeg (-14 LUFS + auto-ducking)
```

### Anatomi Folder Episode (`projects/<slug>/`)
```text
projects/ep1-topik-ku/                 # Diabaikan Git agar pembaruan core selalu bersih
├── BRIEF.md                           # Spesifikasi, profil suara, beat breakdown & checklist QC
├── assets/                            # vo/ (.mp3), audio/ (BGM/SFX), images/
├── blender/                           # (3D) skrip scene, .blend packed, render_colab.ipynb
├── ui-phone/                          # (3D) opsional insert UI flagship 60fps (HTML/SVG/Playwright)
├── scripts/                           # mix_audio.mjs & composite_local.py
└── exports/                           # eevee_checks/, colab_frames/, qc/, MP4 final
```

### Alur Produksi End-to-End

```mermaid
flowchart LR
  A["1. Clone Core + doctor.py"] --> B["2. new_episode.py + BRIEF.md"]
  B --> C["3. Naskah + VO (eleven_v4)"]
  C --> D["4. EEVEE Stills + Audit Samping/Raycast"]
  D --> E["5. Render 3D Mentah GPU Colab"]
  E --> F["6. Compositing Lokal (grid 100px + -14 LUFS)"]
  F --> G["7. ffprobe + QC 6 Frame"]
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

## Playbook Prompt (4 Skenario Umum)

### 1. Explainer 2D / Stickman Baru
> "Baca `AGENTS.md` dan `rules/01-core-code-to-video.md`. Buat video explainer `9:16` berdurasi 30 detik di `projects/ep1-dns/` memakai Motion Canvas + GSAP dengan audio `-14 LUFS` dan subtitle di *safe zone*."

### 2. Animasi 3D *Stylized* Hybrid Baru (Blender + Colab Pro)
> "Baca `AGENTS.md`, `rules/02-blender-cycles-3d-stylized.md`, dan `rules/03-cloud-render-and-compositing.md`. Bangun scene *Golden Hour* di `projects/ep2-cerita/` dengan properti multi-bagian, rig ekspresif, *lip-sync* RMS tiap 2 frame, kamera `CUT TO:` `TRACK_TO`, jalankan audit *raycast* + cek kontak samping 3/4, lalu siapkan `blender/render_colab.ipynb`."

### 3. Revisi Cepat Lokal (VO, Subtitle, atau Video Recap — Tanpa Render Ulang 3D)
> "Baca `rules/03-cloud-render-and-compositing.md` dan `rules/04-voiceover-elevenlabs-audio.md`. Perbarui subtitle / ganti video recap sisipan / rapikan mix `-14 LUFS` di `projects/ep2-cerita/` lalu jalankan ulang `scripts/composite_local.py` tanpa mengubah frame 3D yang sudah selesai."

### 4. Perbaikan Pencahayaan, Kontak Duduk, atau Kamera Sebelum Render Cloud
> "Baca `rules/02-blender-cycles-3d-stylized.md`. Hapus sementara `timeline_markers` di memori saja, render cek samping 3/4 EEVEE untuk posisi duduk & genggaman properti, perbaiki bagian yang tembus/bocor langit, *pack* ulang `.blend`, dan verifikasi ulang kelima kamera."

---

## Checklist Pra-Render & Final QC

### Gerbang Pra-Render (Sebelum Render GPU Colab)
- [ ] `python3 scripts/doctor.py` lulus untuk tool inti (`ffmpeg`, `ffprobe`, `node`).
- [ ] Ruangan & properti multi-bagian tertutup rapat (`Room_Ceiling`, lis plafon, *AREA* fill hangat) — nol bocor langit.
- [ ] Cek samping 3/4 EEVEE membuktikan pinggul menempel di bantal, lutut melewati tepi depan sofa, dan sandal menapak lantai.
- [ ] `camera_raycast_audit.py` mencatat **nol** halangan `< 2,0 m`.
- [ ] Arah sendi lokal terverifikasi (`rx < 0` mengayun ke depan) + kurva Bezier + *offset* kedipan + *lip-sync* RMS tiap 2 frame.
- [ ] Folder `frames/` lama di Google Drive sudah dihapus/*rename* sebelum render `.blend` versi baru.

### Gerbang Pengiriman Akhir (Setelah Compositing Lokal)
- [ ] `ffprobe` mengonfirmasi resolusi, fps (`30`/`60`), durasi, video H.264, dan audio AAC `48 kHz` stereo.
- [ ] Loudness audio dinormalisasi ke **`-14 LUFS`** dengan *sidechain ducking* musik latar.
- [ ] Subtitle berada di dalam *safe zone* dengan ejaan bersih (tanpa trik fonetik seperti `ra-pènak`).
- [ ] Pemeriksaan visual **6 frame sampel** termasuk titik sambung transisi (`3D → UI`, `UI → recap`, dan batas ganti GPU).

---

## Tabel Troubleshooting Cepat

| Gejala / Error | Penyebab Utama | Solusi Cepat |
| --- | --- | --- |
| `SyntaxError: Unexpected token '(' ... is not valid JSON` di Colab | File `.blend` (Zstd) atau `._*.ipynb` ter-upload ke Colab | Upload `.ipynb` ke **Colab** (*File → Upload notebook*) dan `.blend` ke **Google Drive** |
| Frame Cycles hitam pekat semua | Kamera di balik dinding, `compositing_node_group` kosong, atau atap/lampu kurang | Jalankan `camera_raycast_audit.py`; set `compositing_node_group = None` |
| Karakter tampak hitam pekat di Cycles | Outline `Solidify` mengabaikan `use_backface_culling` | Pakai node `LightPath.Is Camera Ray × (1 - Geometry.Backfacing)` + `transparent_max_bounces >= 12` |
| Tangan berayun ke belakang punggung | Salah tanda rotasi sumbu X lokal (Z-up hadap `-Y`) | Gunakan `rx < 0` agar tangan mengayun ke depan dada |
| Lutut/betis tembus bantal sofa | Dudukan sofa terlalu dalam atau panggul melayang | Sesuaikan kedalaman sofa dengan paha chibi; cek sudut samping 3/4; batasi ayunan duduk `±0,8 cm` |
| Lupa ganti `.blend` saat dapat GPU cepat (G4/A100) | Render sudah terlanjur berjalan dengan file lama | Klik **Stop** pada **sel render saja**, jalankan `rm -f .../frames/*.png`, lalu **Run** ulang sel render |
| GPU turun di tengah jalan (`G4 → L4 → T4`) | Pergantian kuota/ketersediaan Colab | Jalankan ulang notebook; *auto-resume* melewati frame selesai (`> 10 KB`) dengan warna OIDN konsisten |
| Muncul file `4 KB` `._*` mengganggu upload/zip | Metadata AppleDouble macOS di drive eksternal exFAT | Abaikan `._*` saat upload dan hapus `._*` setelah ekstrak zip di lokal |

---

## Memperbarui Core Rules

Karena folder `projects/` dan seluruh hasil render berat sudah diabaikan oleh `.gitignore`, Anda bisa memperbarui aturan dan template kapan saja tanpa mengganggu episode yang sedang dikerjakan:

```bash
cd my-video-studio
git pull origin main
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
