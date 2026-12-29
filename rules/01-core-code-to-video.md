# Rule 01 — Core Code-to-Video & Explainer Quality Doctrine

> Aturan dasar wajib untuk seluruh proyek explainer 2D, *stickman storytelling*, tipografi kinetik, *motion graphics*, dan komposisi video programatik.

## 1. Isolasi & Seleksi Skill (*On-Demand*)
- Jangan memuat seluruh katalog skill sekaligus; baca hanya aturan di `rules/` dan tautan di [`../SKILLS_AND_LINKS.md`](../SKILLS_AND_LINKS.md) yang relevan dengan tugas aktif.
- Instal *dependency* (`npm` / `pip`) **hanya di dalam folder sub-proyek**, bukan di root repositori aturan.

## 2. Kualitas Animasi ("Quality Doctrine")
1. **Deterministic Render:** Gunakan fungsi *seek* deterministik (`window.seekToTime(t)` pada Playwright, `useCurrentFrame()` pada Remotion, atau generator ter-seed). Hindari `Date.now()` dan `requestAnimationFrame` acak.
2. **Continuous Motion ("Camera Never Stops"):** Hindari *shot* mati/statis; gunakan *subtle drift*, *parallax*, atau *punch-in zoom* saat pengungkapan informasi.
3. **Forward Kinematics (FK) Utuh:** Pada karakter 2D *stickman*/vektor, selalu gunakan transformasi *parent-child* (`translate(joint) -> rotate(angle)`) agar lengan dan kaki tidak pernah terputus.
4. **Zero White Flash & Seam Craft:** Pastikan tidak ada *flash* putih antar-frame pada pergantian *scene*; gunakan *velocity-matched cut*, *fade-in/out* halus, atau *ground compositing*.
5. **Caption Aman (*Safe Zone*):** Tempatkan teks/subtitle di dalam area aman rasio `9:16` (hindari area tombol kanan & bar bawah TikTok/Reels/Shorts), `16:9`, atau `1:1`.
6. **Audio Broadcast Ready:** Normalisasi loudness akhir ke **`-14 LUFS`** (`TP -1.5 dBTP`) dengan *auto-ducking* musik latar saat narasi berbicara.
7. **Bahasa Baku (EYD V):** Untuk narasi dan subtitle Bahasa Indonesia formal, patuhi pedoman [EYD V](https://ejaan.kemendikdasmen.go.id/).

## 3. Target Format Default
| Format | Resolusi | Rasio | FPS | Codec |
| --- | --- | --- | --- | --- |
| Shorts / Reels / TikTok | `1080×1920` | `9:16` | `30 fps` (atau `60 fps`) | H.264 (`libx264`, `yuv420p`) + AAC `48 kHz` |
| YouTube / Explainer | `1920×1080` | `16:9` | `30 fps` (atau `60 fps`) | H.264 (`libx264`, `yuv420p`) + AAC `48 kHz` |
| Feed / Square | `1080×1080` | `1:1` | `30 fps` | H.264 (`libx264`, `yuv420p`) + AAC `48 kHz` |

## 4. Gate Verifikasi Wajib (QC)
Sebelum menganggap video selesai:
- Periksa `ffprobe` (resolusi, fps, durasi sinkron dengan audio, codec H.264/AAC, `48 kHz` stereo).
- Ekstrak *still* perwakilan dari tiap *beat/scene* dan periksa secara visual (tidak ada *frame* hitam/kosong, teks tidak terpotong, karakter tidak *clipping*).
