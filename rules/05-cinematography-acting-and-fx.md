# Rule 05 — Cinematography, Character Acting, Idle Motion & Weather FX

> Modul lintas-pipeline (berlaku untuk **Blender Cycles**, **Three.js r170**, maupun **2D/2.5D explainer**) agar satu adegan terasa hidup, sinematik, tidak statis, dan punya *timing* akting layaknya animasi profesional.

## 1. Shot Variation Library (Perkaya 1 Adegan dengan Variasi *Shot*)
Jangan bertahan di satu sudut kamera sepanjang dialog. Pecah satu adegan menjadi variasi *shot* agar ritme visual tetap segar:

| Kode | Nama | Komposisi / Jarak | Fungsi Naratif |
| --- | --- | --- | --- |
| **ECU** | *Extreme Close-Up* | Mata, tombol HP, tetesan keringat, tangan menggenggam | Menekankan detail mikro, *trigger*, atau ketegangan. |
| **CU** | *Close-Up* | Kepala–bahu penuh | Menangkap ekspresi wajah, *reaction beat*, dan dialog emosional. |
| **MCU** | *Medium Close-Up* | Dada ke atas | Standar percakapan santai & *explainer* wajah. |
| **MS** | *Medium Shot* | Pinggang ke atas | Memperlihatkan bahasa tubuh, tangan, dan properti yang dipegang. |
| **MLS** | *Medium Long Shot* | Lutut ke atas | Memperlihatkan interaksi 2 tokoh atau pose duduk di furnitur. |
| **LS** | *Long / Establishing Shot* | Seluruh tubuh + lingkungan (halte, ruang tamu, lapangan) | Pembuka lokasi, memperjelas jarak antartokoh, dan *ambience*. |
| **Two-Shot** | Dua Tokoh Seimbang | Kedua tokoh terlihat dalam 1 frame | Dinamika konflik/komedi, dialog bolak-balik. |
| **OTS** | *Over-the-Shoulder* | Mengintip dari balik bahu tokoh A ke B / layar HP | Membuat penonton merasa berada di dalam adegan. |
| **Low / High Angle** | Sudut Rendah / Tinggi | Kamera di bawah dada / di atas mata | *Low* memberi kesan megah/panik; *high* memberi kesan kecil/rentan. |
| **Dutch Tilt** | Miring `6°–14°` | Horizon sedikit dimiringkan | Efek kaget, absurd, kekacauan, atau *plot twist*. |

**Aturan Praktis:** Pada video pendek `30–60 detik`, gunakan minimal **3–4 variasi skala *shot*** (mis. `LS` → `MS` → `CU` *reaction* → `OTS` → `Two-Shot`).

---

## 2. Camera Grammar (Gerak Kamera Sesuai Kebutuhan)
- **Static Lock:** Gunakan hanya untuk *deadpan comedy*, layar UI yang harus dibaca tajam, atau tahap *staging* awal sebelum gerakan ditambahkan.
- **Dolly Push-In:** Maju perlahan menuju subjek saat membangun fokus, rahasia, atau emosi.
- **Camera Orbit (Arc Reveal):**
  - Gunakan untuk memperkenalkan latar/tokoh secara sinematik atau saat momen jeda hening.
  - Sudut kecil (`±10°–25°`) dengan kurva **ease-in-out** terasa mahal; hindari orbit `360°` cepat yang bikin pusing atau menabrak dinding.
- **Rack Focus:** Geser titik fokus *depth of field* dari properti/latar depan (mis. HP) ke wajah tokoh di belakang (atau sebaliknya).
- **Camera Shake (Damped Micro-Tremor):**
  - Gunakan hanya saat **pemicu fisik nyata** (petir menyambar, pintu terbanting, karakter jatuh, *bass drop*).
  - Terapkan kombinasi sinus frekuensi berbeda yang **meluruh cepat** (`exp(-dt * 8)`) agar terasa organik — bukan acak kasar setiap frame.

---

## 3. Character Acting: *Reaction Beat* & *Layered Idle Motion*

### A. 4-Stage *Reaction Beat* (Jangan Langsung Kaget di Frame yang Sama!)
Contoh klasik: ada kejadian di belakang tokoh (copet, Ibu masuk bawa sapu, suara aneh). Wajib pecah menjadi 4 ketukan:
1. **Trigger / Anticipation (`0.10–0.20s`):** Bahu sedikit menegang atau tubuh diam sejenak saat suara/kejadian muncul.
2. **Eye Dart → Head Turn First (`0.15–0.25s`):** **Bola mata** melirik lebih dulu, disusul **kepala** menoleh ke arah sumber (*phase offset*), baru bahu/torso ikut memutar.
3. **Hold / Processing Beat (`0.18–0.30s`):** Beri jeda singkat untuk "otak tokoh mencerna kejadian" — jeda ini yang membuat komedi/kaget terasa nyata!
4. **Full Reaction (`0.25–0.45s`):** Alis terangkat/turun, mulut terbuka (*squash-and-stretch*), tubuh sedikit mundur/jengkel, lalu *settle* kembali ke pose baru.

### B. *Layered Idle Motion* (Karakter Tidak Pernah Membeku!)
Saat tokoh tidak sedang berbicara atau bergerak besar, tetap berikan lapisan gerak mikro dengan *phase offset* berbeda tiap karakter:
- **Napas (*Breathing*):** Naik-turun halus dada/bahu (`±0,8–1,5%`, periode `3,2–4,0 detik`).
- **Pergeseran Berat (*Micro Weight Shift*):** Ayunan sangat kecil di pinggul/kepala.
- **Kedipan Mata (*Staggered Blinks*):** Setiap `~96–108` frame (`3–3,6 detik`), beri *offset* berbeda antar tokoh agar tidak pernah berkedip serempak.
- **Lirikan Mata Halus (*Eye Glances*):** Bola mata sedikit bergeser melirik lawan bicara atau sekitar secara berkala.
- **Secondary Sway:** Rambut, kupluk, ujung rok, atau payung bergoyang kecil mengikuti angin/napas.

---

## 4. Weather FX & Living Environment Ambience
- **Partikel Cuaca Deterministik:** Misalnya hujan dari **`300+` garis tipis** miring sedikit yang jatuh berulang menggunakan fungsi waktu murni `((y0 - speed * t) % height)` (bukan posisi acak yang bertambah tiap frame).
- **Lightning Flicker (Kilat Realistis):**
  - Buat **pola kilat ganda (*double flash*)**: kilat utama tajam → jeda pendek `0,08s` → kilat kedua lebih redup.
  - Naikkan sementara intensitas cahaya directional (*moon/sky*) + warna langit sedikit lebih terang kebiruan.
  - Picu **micro camera shake** halus dan **suara guntur** dengan jeda `0,4–1,2 detik` setelah kilat (realisme kecepatan cahaya vs suara).
- **Living Background Layers:**
  - Susun kedalaman 3 lapis: **Foreground** (hujan dekat, tiang, tepi meja) → **Midground** (tokoh + halte/sofa) → **Background** (gedung dengan sebagian jendela menyala hangat, pohon, langit bergradasi).
  - Kontras warna sinematik: **Key/Rim dingin** (biru bulan/malam) vs **Fill/Practical hangat** (kuning lampu halte/jendela/lampu ruang tamu) agar wajah tokoh tetap terbaca jelas.
- **Kabut Atmosfer (*Fog / Mist*):** Gunakan kabut jarak halus agar latar belakang mundur secara alami dan tidak tampak datar.

---

## 5. Kamus & Standar Directing Animasi 3D (Playblast-First, Blocking & Staging)
> Aturan wajib lintas episode (disarikan dari *post-mortem* Episode 3) agar tidak membuang kredit GPU cloud untuk kesalahan *blocking*, *framing*, atau kontinuitas yang seharusnya ketahuan di tahap draf.

| Istilah Studio | Arti & Aturan Wajib |
| --- | --- |
| **Playblast / Animatic-First Gate** | Sebelum upload ke Google Colab Cycles, **wajib** render *full video* draf lokal **`BLENDER_WORKBENCH`** (*clay* abu-abu `540×960 @ 15fps`) + audio master + subtitle 2 baris + HUD `SHOT \| FRAME \| TIME`. Tonton penuh `0:00` sampai akhir; nol kredit cloud sebelum ACC. |
| **Hold Keyframe (`CONSTANT`)** | Sebelum *hard cut* atau saat karakter jatuh/tergeletak (mis. jatuh di atap), **kunci *kedua* `location` dan `rotation_euler`** di `fEnd` dengan interpolasi **`CONSTANT`**. Jangan pernah membiarkan kurva Bezier menarik karakter balik tegak/duduk sebelum *cut* berganti! |
| **Ease-Out Slide-In vs *1-Frame Pop*** | Hindari memunculkan properti besar (kasur, furnitur, kotak) secara mendadak dengan `hide_render`. Gerakkan masuk secara mulus (*Ease-Out Bezier*, `20–32` frame) dari luar *frame* agar terasa berbobot dan fisik. |
| **180-Degree Rule & 3/4 OTS Two-Shot** | Saat tokoh A memeriksa/menemukan tokoh B, **jangan pernah menaruh tokoh A membelakangi kamera (`180°`)** sehingga menutupi ekspresi kedua tokoh. Gunakan sudut **3/4 serong (`~135°–140°`)** agar wajah takjub A **dan** ekspresi B (mis. molor) terbaca bersamaan dalam satu *frame*. |
| **Staging & Silhouette Clarity** | Pastikan penutup *cutaway* (pintu triplek, dinding) bergeser cukup lebar dan tidak pernah menutupi wajah tokoh utama. Papan label penting (mis. `PANEL SERVER`) wajib di-*parent* langsung pada sisi **depan** penutup agar ikut bergerak dan selalu terbaca. |
| **Spatial Breathing Room** | Beri jarak lorong meja/furnitur yang lega (tidak saling mepet). Hindari menumpuk terlalu banyak *close-up* (`lens 35–42mm`) yang bikin sesak; gunakan mayoritas **MS / MLS (`lens 22–28mm`)** supaya penonton melihat konteks ruang dan bahasa tubuh penuh. |
| **Acting Beats vs Generic Idle** | Setiap kalimat narasi aktif (kepanasan, mengipas muka, jalan, menulis, kabur panik) wajib punya **pose & properti spesifik** (mis. keringat + kipas tangan + kipas RGB 4-baling berputar), bukan sekadar goyang sinus di tempat. |
| **Overlay Safe-Zone & Beat Delay** | Tempatkan *badge* apresiasi pembuka (mis. `"TEMBUS 1,5 JUTA VIEWS!"`) di *safe zone* atas selama *hook* awal (`0.15–2.55s`). Skor melayang (mis. `100`) wajib diletakkan di area dinding kosong (tidak menutupi diagram papan tulis) dan **ditunda** tepat hingga kalimatnya diucapkan. |
| **Dual Verification Gate (Clay + EEVEE)** | *Playblast* clay mengecek *timing, audio, dan akting*; **Contact Sheet EEVEE berwarna per kamera (`01..N`)** mengecek *cropping* kepala/wajah, urutan kemunculan properti (*prop leak*), tabrakan teks papan tulis, dan arah hadap wajah. |

**Arsip Skill Lokal Terkait (di `SKILLS.md`):**
- `visual-skills` (dramaturgi Walter Murch, *blocking*, *montage*, *shot/reverse-shot*)
- `director-skills` (*shotlist*, *visual bible*, *staging*)
- `pose-library-design` (*action cycles*, perpustakaan ekspresi & pose karakter)
- **12 Prinsip Animasi Disney** (*Anticipation*, *Staging*, *Follow-Through*, *Slow In & Slow Out*, *Arcs*, *Secondary Action*)
