---
name: threejs-procedural-3d-cartoon
description: Build single-file procedural 3D toy-cartoon scenes using Three.js r170 (zero external assets, pure time function, 9:16 framing, flush movable faces, +3% inverted-hull outline, 5-stage incremental build, and deterministic Playwright-to-MP4 capture).
---

# Three.js r170 Procedural 3D Cartoon Skill

Gunakan skill ini saat membuat adegan animasi **3D kartun/mainan (*toy-cartoon*)** dalam **satu file HTML siap buka** menggunakan **Three.js r170** — cepat dipratinjau di browser dan deterministik untuk direkam ke MP4 tanpa Blender/GPU cloud.

> **Posisi Track:** Ini adalah **Track Low-Spec / Preview Cepat (Non-Colab)** di browser tanpa Blender/GPU cloud. Untuk produksi utama berkualitas penuh (*quad modeling*, pakaian berlapis, PBR Fabric Sheen/Cavity AO, genangan & *water splash* Cycles), gunakan **Track Utama: Blender 5.x Cycles + Google Colab GPU** ([`../../rules/02-blender-cycles-3d-stylized.md`](../../rules/02-blender-cycles-3d-stylized.md), [`../../rules/03-cloud-render-and-compositing.md`](../../rules/03-cloud-render-and-compositing.md), [`../../rules/06-3d-modeling-clothing-pbr-water.md`](../../rules/06-3d-modeling-clothing-pbr-water.md)).
> Referensi sinematografi lintas-pipeline: [`../../rules/05-cinematography-acting-and-fx.md`](../../rules/05-cinematography-acting-and-fx.md).

---

## 1. Kontrak Teknis Wajib
1. **Single-File HTML + Three.js r170 Importmap:**
   ```html
   <script type="importmap">
   {
     "imports": {
       "three": "https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js"
     }
   }
   </script>
   ```
2. **Rasio Tegak `9:16` Responsif:** Kanvas selalu menjaga rasio `9:16` di tengah jendela dan menyesuaikan ukuran layar.
3. **100% Prosedural (Zero External Assets):** Semua bentuk dan tekstur (mis. motif *sarung* kotak-kotak, papan tulisan `HALTE`, jendela gedung) dibuat lewat kode & **HTML5 CanvasTexture** — jangan memuat gambar/model dari luar.
4. **Fungsi Waktu Murni (*Pure Deterministic Loop*):**
   - Semua gerakan **wajib** dihitung dari satu variabel waktu `t` (mis. `const LOOP = 6.0; const u = ((t % LOOP) + LOOP) % LOOP;`).
   - **Dilarang** menumpuk perubahan antar frame (`obj.position.y += speed` atau `Math.random()` tiap frame).
   - Wajib expose `window.seekToTime = (t) => updateScene(t);` agar bisa direkam frame-akurat ke MP4 oleh Playwright.

---

## 2. Arsitektur Karakter *Toy-Cartoon*
- **Proporsi Utama:** Tinggi total ~**`2,6 m`**, kepala bulat besar (~**`50%`** tinggi total), badan pendek, lengan & kaki bulat, sepatu tebal.
- **Hirarki Sendi Bertingkat (*Pivots*):**
  `tokoh` → `badan` → `leher` *(pivot di pangkal leher)* → `kepala`
  `badan` → `bahu_L / bahu_R` *(pivot tepat di bahu)* → `lengan_L / lengan_R`
- **Wajah Menempel di Permukaan Kepala (Tidak Melayang):**
  - Putih mata oval, **bola mata hitam terpisah** (bisa digeser untuk *eye dart*), titik kilap putih kecil (*glint*), **alis terpisah**, hidung kecil, dan **mulut terpisah** (bisa diskala/diubah ekspresinya).
- **Garis Tepi Gelap Tipis (+3% Inverted-Hull Outline):**
  - Duplikasi mesh dengan skala **`1.03`**, material `MeshBasicMaterial({ color: 0x1a1412, side: THREE.BackSide })`.
- **Properti Panjang Diparent ke Lengan:**
  - Payung, sapu, atau tongkat **wajib** menjadi *child* dari `lengan` (*pivot* di genggaman). Untuk payung terbuka, arahkan ke **sisi luar tokoh** agar tidak menutupi wajah siapa pun.

---

## 3. Alur Kerja 5 Tahap (*Incremental Build Protocol*)
Tulis kode rapi terpisah per bagian agar mudah ditambah satu per satu:
1. **`// 1. TOKOH`** — Bangun rig bertingkat, kostum/CanvasTexture, wajah terpisah, outline `+3%`, dan properti ter-parent ke lengan.
2. **`// 2. TEMPAT`** — Bangun latar 3 lapis: foreground (trotoar/aspal), midground (halte, bangku, papan `HALTE`), background (gedung berjendela menyala, langit malam).
3. **`// 3. CAHAYA`** — Terapkan kontras **Key/Moonlight dingin** (bayangan lembut) + **Fill hangat depan** supaya wajah jelas terbaca + kabut jarak halus.
4. **`// 4. KAMERA`** — Mulai dari *staging lock* di depan setinggi dada (`FOV 34°`), kedua tokoh utuh (jarak ~`2 m`), kaki berada di **seperempat bawah layar** tanpa terlalu banyak aspal kosong.
5. **`// 5. GERAK`** — Tambahkan secara bertahap lewat fungsi murni `updateScene(t)`:
   - Hujan `300+` garis tipis deterministik
   - *Idle motion* (napas, kedip *staggered*, lirikan mata)
   - *Reaction beat* 4 tahap (antisipasi → lirik & menoleh → jeda → reaksi penuh)
   - *Camera orbit*, *shot variation*, dan *lightning flicker* + *micro shake* bila diperlukan.

---

## 4. Template Prompt Siap Salin
```text
Gunakan skill skills/threejs-procedural-3d-cartoon/SKILL.md dan rules/05-cinematography-acting-and-fx.md.
Buatkan adegan 3D dua tokoh kartun di [lokasi & suasana], dalam 1 file HTML siap buka.
- Three.js r170 via importmap (cdn.jsdelivr.net/npm/three@0.170.0/)
- Rasio 9:16 responsif, 100% prosedural (tanpa aset eksternal), loop murni 6 detik + window.seekToTime(t)
- Karakter gaya mainan (~2,6 m, kepala 50%), rig bertingkat, wajah menempel & terpisah, outline +3% BackSide
- Properti panjang diparent langsung ke lengan dan tidak menutupi wajah
- Kode dibagi rapi: // 1. TOKOH, // 2. TEMPAT, // 3. CAHAYA, // 4. KAMERA, // 5. GERAK
Tahap 1 ini: framing kamera & pose diam dulu (atau ?motion=1 untuk preview gerak).
```

---

## 5. Starter Files & Render MP4 Deterministik
- **Starter HTML Siap Buka:** [`../../examples/threejs/halte_hujan_starter.html`](../../examples/threejs/halte_hujan_starter.html) (tambahkan `?motion=1` di URL untuk mengaktifkan hujan, *idle*, *lightning flicker*, & *orbit* halus).
- **Capture ke MP4 (`1080×1920`, `30/60 fps`):** [`../../examples/threejs/capture_threejs_mp4.mjs`](../../examples/threejs/capture_threejs_mp4.mjs).
