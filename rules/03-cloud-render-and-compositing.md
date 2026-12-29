# Rule 03 — Cloud GPU Rendering (Colab Pro) & Decoupled Local Compositing

> Panduan menghemat kuota GPU cloud sambil menjaga hasil render Cycles tajam dan proses revisi teks/audio tetap cepat (~1 menit di komputer lokal).

## 1. Pengaturan Render Cycles GPU di Google Colab Pro
Gunakan template notebook [`../examples/colab/blender_cycles_render_template.ipynb`](../examples/colab/blender_cycles_render_template.ipynb) dengan parameter seimbang:
- **Backend Otomatis:** Utamakan `OPTIX`, fallback otomatis ke `CUDA`.
- **Samples & Bounce Optimal:** `samples = 16`, `use_adaptive_sampling = True`, `adaptive_threshold = 0.05`, `max_bounces = 4`, `diffuse_bounces = 2`, `use_denoising = True`, `denoiser = 'OPENIMAGEDENOISE'`.
- **Auto-Resume Aman:** Simpan setiap frame ke Google Drive (`frames/frame_%04d.png`) dan *skip* frame yang sudah ada (`size > 10 KB`) agar koneksi terputus tidak mengulang dari awal.
- **Auto-Stop Kuota:** Wajib panggil `runtime.unassign()` di akhir Cell 4 setelah file MP4 selesai dirakit agar unit komputasi langsung berhenti.
- **Aturan Re-Render Versi Baru:** Sebelum me-render ulang `.blend` yang sudah direvisi, **hapus atau *rename* folder `frames/` lama** agar skrip tidak me-resume frame lama.

### Estimasi Karakteristik GPU Colab
| GPU | Catatan |
| --- | --- |
| **L4** | Paling hemat biaya/performa untuk produksi rutin (`OPTIX`). |
| **A100** | Sangat cepat untuk scene besar & resolusi penuh. |
| **G4** | Tercepat bila slot tersedia. |
| **T4** | Paling irit kuota per jam, tetapi ~1,5–2× lebih lambat dari L4. |

## 2. Pisahkan Frame 3D Mentah dari Teks & Overlay
- **Jangan membakar teks/subtitle/skor langsung ke Blender.** Render frame 3D mentah yang bersih tanpa teks.
- Tempelkan elemen berikut pada tahap *compositing* terpisah (**Pillow + FFmpeg**):
  - Skor / label melayang di atas kepala karakter
  - Subtitle dialog + nama pembicara di *safe zone*
  - Logo penutup (*outro*), *fade-in* (`0.6s`), dan *fade-out* (`1.2s`)
  - Track audio master (`-14 LUFS`)

## 3. Kalibrasi *Overlay* Per Shot Berbasis Grid `100px`
Koordinat skor di atas kepala **tidak boleh ditebak secara global**. Wajib kalibrasi per kamera:
1. Ekstrak seluruh frame mentah Cycles dari Drive ke lokal (`exports/colab_frames/`).
2. Jalankan mode grid pada [`../examples/compositing/grid_calibration_and_composite.py`](../examples/compositing/grid_calibration_and_composite.py) (`--mode grid`) untuk menghasilkan gambar ber-*grid* koordinat `100px` pada 1 *keyframe* perwakilan tiap kamera.
3. Baca posisi `(cx, cy)` tepat di tengah atas kepala tiap karakter pada setiap *shot*.
4. Masukkan peta koordinat tersebut lalu jalankan `--mode composite` untuk menghasilkan MP4 final lokal (~1 menit tanpa render ulang 3D).
