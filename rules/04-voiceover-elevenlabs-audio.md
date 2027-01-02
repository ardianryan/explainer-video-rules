# Rule 04 — Natural Indonesian Voiceover (ElevenLabs `eleven_v4`) & Broadcast Mix

> Standar penulisan prompt TTS Bahasa Indonesia yang luwes, jeda alami, penguncian *timing*, dan *mixing* audio broadcast `-14 LUFS`.

## 1. Model & Arahan Gaya (`eleven_v4`)
- Gunakan model **`eleven_v4`** untuk narasi dan dialog ekspresif Bahasa Indonesia.
- Tambahkan tag emosi/gaya *inline* di awal kalimat sesuai konteks karakter:
  - `[excited]`, `[cheerful]`, `[panicking]`, `[smug]`, `[dramatic]`, `[surprised]`
- Gunakan kalimat lisan santai yang alami bila bertema komedi/Shorts (misalnya *"nggak"*, *"kok"*, *"nih"*, *"deh"*); gunakan EYD V untuk video edukasi/dokumenter formal.

## 2. Jeda Alami (`//`) & Pelafalan Fonetik
- **Gunakan baris kosong (`\n\n`)** untuk menandai jeda alami (`//`). Contoh:
  ```text
  [excited] Di sekolah ini,

  kalau kamu nggak joget ra-pènak,

  nilaimu bakal jeblok!
  ```
- **Hindari tanda elipsis (`...`)** karena berisiko dibaca sebagai suara/gumaman aneh oleh TTS.
- **Fonetik Khusus Hanya di Prompt TTS:** Bila ada kata daerah atau serapan yang sering salah lafal (misalnya vokal `e` pepet vs `è` taling terbuka seperti *ra-pènak*, **`Ge-dèg`** untuk *Gedeg*, atau **`Sman-sa-ge`** untuk *Smansage*), tulis ejaan fonetik hanya pada prompt TTS, sedangkan teks *subtitle* tetap memakai ejaan bersih (`Rapenak`, `Gedeg`, `Smansage`).
- Jika jeda masih kurang presisi, rapikan dengan memotong/menyisipkan *silence* lewat FFmpeg alih-alih menghabiskan kredit untuk mengulang berkali-kali.

## 3. Revisi VO, Tempo Santai & Subtitle Sinkron Jeda (`subChunks`)
- **Tempo Alami (`tempo = 1.00`) + Jeda Antar-Kalimat (`+0.40s`):** Hindari mempercepat VO berlebihan; sisipkan jeda napas `+0.40s` otomatis menggunakan FFmpeg `silencedetect` (`noise=-32dB:d=0.22`) tanpa menghabiskan kredit ElevenLabs tambahan.
- **Subtitle `subChunks` Sinkron Jeda Riil:** Jangan membagi subtitle semata dari bobot jumlah huruf (rawan melaju lebih cepat dari ucapan). Petakan setiap *chunk* 2 baris langsung ke segmen bicara `[start, end]` asli di dalam `vo_paced/*.wav`, lalu simpan ke `vo_cues.json` (`subChunks`).
- **Konsistensi Terminologi Ruang Antar-Cue:** Jaga agar istilah lokasi tidak melompat-lompat antar kalimat berurutan (mis. *"kolong panggung guru" → "rongga samping kolong panggung" → "dinding panggung"*, bukan mendadak *"papan tulis"*). Bila ada ketidaksesuaian istilah, cukup *regenerate* cue yang bermasalah di `flow_id` yang sama (`eleven_v4`, `generations_count: 1`).
- **Revisi VO pada Video 3D yang Sudah Selesai di-Render:** Kunci batas waktu *beat* mengikuti jumlah frame 3D yang sudah ada, simpan stempel waktu riil ke **`vo_cues.json`**, dan gunakan **`atempo` ringan (`1.05–1.10`)** hanya bila satu baris sedikit melebihi ruang *beat*.

## 4. Mixing Audio Broadcast Ready (`-14 LUFS`)
Gunakan template [`../examples/audio/mix_audio_template.mjs`](../examples/audio/mix_audio_template.mjs):
- **Vocal Clarity Bus:** `highpass=f=95`, EQ boost ringan `3.2 kHz`, kompresor `ratio=3.2`.
- **Auto-Ducking Musik:** Gunakan `sidechaincompress` yang dipicu oleh bus VO agar musik otomatis mengecil saat dialog berbunyi.
- **Normalisasi Akhir:** `loudnorm=I=-14:TP=-1.5:LRA=11` pada `48 kHz` stereo (`pcm_s16le` untuk master WAV, AAC `192k` untuk MP4).
- **Audio Diegetik / Spasial HP & Foley Halus:** Untuk suara yang keluar dari speaker HP di dalam adegan 3D, terapkan *bandpass* cempreng (`highpass=f=420, lowpass=f=3200`) dengan otomasi volume & *stereo pan* mengikuti posisi HP/kamera; lapisi *foley* tipis (mis. suara sapu *sek-sek-sek*) di bawah dialog agar ruangan terasa hidup.
