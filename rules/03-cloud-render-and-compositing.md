# Rule 03 — Cloud GPU Rendering (Colab Pro) & Decoupled Local Compositing

> Panduan menghemat kuota GPU cloud sambil menjaga hasil render Cycles tajam dan proses revisi teks/audio tetap cepat (~1 menit di komputer lokal).

## 1. Pengaturan Render Cycles GPU di Google Colab Pro
Gunakan template notebook [`../examples/colab/blender_cycles_render_template.ipynb`](../examples/colab/blender_cycles_render_template.ipynb) dengan parameter seimbang:
- **Backend Otomatis:** Utamakan `OPTIX`, fallback otomatis ke `CUDA`.
- **Samples & Bounce Optimal (Teruji ~6× Lebih Cepat di L4):**
  - `samples = 16`, `use_adaptive_sampling = True`, `adaptive_threshold = 0.08`, `max_bounces = 4`, `diffuse_bounces = 2`, `transparent_max_bounces = 8` *(aman untuk outline `Solidify`, jangan `< 8` tanpa cek)*, `use_denoising = True`, `denoiser = 'OPENIMAGEDENOISE'`.
  - **Wajib Aktifkan:** `scene.render.use_persistent_data = True` dan `scene.cycles.denoising_use_gpu = True` (dengan `try/except`).
  - **SSD Lokal + Batch Sync:** Render ke `/content/work/{PROJECT_NAME}/frames_local` terlebih dahulu lalu `shutil.move` ke Drive tiap **50 frame** — teruji memangkas waktu L4 dari `~11,6 dtk/frame` menjadi **`~1,94 dtk/frame`** dengan kualitas visual identik.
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

### 1.1 Troubleshooting & Tips Colab Pro + macOS exFAT
- **2 Tempat Upload Terpisah:** File `.ipynb` di-upload lewat *Colab → File → Upload notebook*; file `.blend` di-upload ke *Google Drive* (`MyDrive/<project>/`). Salah meng-upload `.blend` (terkompresi Zstandard) ke dialog Colab memicu `SyntaxError: Unexpected token '(' ... is not valid JSON`.
- **Jebakan File Bayangan macOS (`._*`) di Drive exFAT:** Harddisk eksternal exFAT menghasilkan file metadata tersembunyi `._*.ipynb` / `._*.blend` (`4 KB`). Jangan pilih file berawalan `._` saat upload, dan hapus `._*` ketika mengekstrak arsip `frames/` di lokal.
- **Re-Render Tanpa Kehilangan GPU Cepat (G4/A100):** Bila lupa mengganti `.blend` sebelum render berjalan, klik **Stop (⏹) pada sel render saja** (*jangan Disconnect runtime!*), hapus PNG lama lewat terminal Colab (`rm -f .../frames/*.png`), pastikan tidak ada file duplikat `file (1).blend`, lalu klik **Run (▶)** hanya pada sel render — GPU dan instalasi Blender tetap aktif.
- **Auto-Resume Lintas Pergantian GPU (G4 → L4 → T4):** Karena sama-sama NVIDIA GPU (`OPTIX`/`CUDA`) + `OPENIMAGEDENOISE`, warna dan *noise* konsisten antar-GPU. Cukup jalankan ulang notebook agar *auto-resume* melewati frame `> 10 KB` yang sudah selesai.

### 1.2 Struktur Folder Terpusat (`/render/{PROJECT_NAME}/`) & Single-ZIP Auto-Extract
- **Satu Folder per Proyek:** Simpan seluruh aset render rapi di `MyDrive/render/{PROJECT_NAME}/` (jangan tercecer di root Google Drive).
- **1 File ZIP Bersih:** Bungkus 1 atau beberapa file `.blend` ke dalam `assets.zip` (kecualikan file bayangan macOS `._*` dan folder `__MACOSX`), lalu biarkan Colab **mengekstrak otomatis ke SSD lokal cepat** (`/content/work/{PROJECT_NAME}/`) untuk I/O lebih ngebut.
- **Multi-Blend Berurutan (`frame_offset`):** Notebook mendukung render beberapa file `.blend` secara berurutan (mis. scene utama `1..3125` + outro maket episode lama `3126..3263`) ke **satu folder `frames/`** yang sama dengan *auto-resume* dan `runtime.unassign()` otomatis.

## 2. Pisahkan Frame 3D Mentah dari Teks & Overlay
- **Jangan membakar teks/subtitle/skor langsung ke Blender.** Render frame 3D mentah yang bersih tanpa teks.
- Tempelkan elemen berikut pada tahap *compositing* terpisah (**Pillow + FFmpeg**):
  - Skor / label melayang di atas kepala karakter
  - Subtitle dialog + nama pembicara di *safe zone*
  - Logo penutup (*outro*), *fade-in* (`0.6s`), dan *fade-out* (`1.2s`)
  - Track audio master (`-14 LUFS`)
  - *Insert* video tambahan/recap (mis. video `60 fps` yang disambung setelah *zoom-in* UI) — seluruh revisi video sisipan, teks, maupun audio cukup dikerjakan lokal (~1 menit) tanpa render ulang 3D di Colab.

## 3. Kalibrasi *Overlay* Per Shot Berbasis Grid `100px`
Koordinat skor di atas kepala **tidak boleh ditebak secara global**. Wajib kalibrasi per kamera:
1. Ekstrak seluruh frame mentah Cycles dari Drive ke lokal (`exports/colab_frames/`).
2. Jalankan mode grid pada [`../examples/compositing/grid_calibration_and_composite.py`](../examples/compositing/grid_calibration_and_composite.py) (`--mode grid`) untuk menghasilkan gambar ber-*grid* koordinat `100px` pada 1 *keyframe* perwakilan tiap kamera.
3. Baca posisi `(cx, cy)` tepat di tengah atas kepala tiap karakter pada setiap *shot*.
4. Masukkan peta koordinat tersebut lalu jalankan `--mode composite` untuk menghasilkan MP4 final lokal (~1 menit tanpa render ulang 3D).
