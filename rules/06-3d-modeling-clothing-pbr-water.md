# Rule 06 — Flagship 3D Modeling, Layered Clothing, PBR Fabric & Water Splash (Blender Cycles + Colab Pro)

> **Track Utama (Flagship):** **Blender 5.x Cycles + Google Colab GPU** adalah pipeline utama untuk produksi 3D berkualitas *Pixar / Vinyl-Toy Chibi Premium*. Gunakan jalur Three.js HTML ([`skills/threejs-procedural-3d-cartoon/SKILL.md`](../skills/threejs-procedural-3d-cartoon/SKILL.md)) hanya sebagai **Track Low-Spec / Preview Cepat** tanpa render cloud.

Helper siap pakai: [`../examples/blender/modeling_pbr_water_helpers.py`](../examples/blender/modeling_pbr_water_helpers.py).

---

## 1. Polygonal Modeling & Clean Quad Topology (`bmesh` + `Subsurf` + `Weighted Normals`)
Target siluet: **halus, empuk, dan terbaca jelas** layaknya mainan vinil / *stylized Pixar* — bukan kubus mentah tanpa bentuk.

- **Urutan Produksi Geometri:**
  `Blockout Proporsi → Quad Topology → Controlled Bevel / Crease → Subdivision Surface → Weighted Normals`
- **Gunakan `bmesh` untuk Cleanup Wajib:**
  - `bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0001)` untuk membuang titik ganda.
  - `bmesh.ops.recalc_face_normals(bm, faces=bm.faces)` agar tidak ada sisi gelap terbalik.
- **Disiplin Topologi Quad:**
  - Hindari *n-gon* dan *pole* berdesakan di area lipatan sendi (bahu, siku, lutut, rahang) agar tidak *pinching* saat di-subdivide.
  - Gunakan *loop* memutar (*edge loops*) di sekitar rongga mata, mulut, dan pangkal lengan/kaki.
- **Modifier Stack Aman untuk Siluet Halus:**
  - `Bevel` tipis pada tepi keras (bila diperlukan, `segments=3`, `clamp_overlap=True`).
  - `Subdivision Surface`: `levels=2`, `render_levels=2` (cukup halus tanpa membebani RAM Colab/lokal).
  - `Weighted Normal` (`keep_sharp=True`) + `use_smooth = True` agar pantulan cahaya di permukaan lebar terlihat bersih dan mulus.

---

## 2. Layered Clothing & Garment Construction
Pakaian **tidak boleh** sekadar mengganti warna badan (*flat painted body*). Bangun sebagai lapisan geometri terpisah agar menangkap *rim light* dan bayangan lipatan nyata:

- **Shell Terpisah (`Solidify`):** Kemeja, rompi (*vest*), jaket, kerah, manset lengan, dan saku dibuat sebagai cangkang terpisah dengan ketebalan fisik (`Solidify` **`0.012–0.025 m`**, `offset=1.0`).
- **Detail Siluet Pakaian:**
  - *Seragam / Kaus:* kerah terlipat, manset lengan, dasi/bet timbul, ikat pinggang + gesper.
  - *Daster / Rok / Sarung:* keliman bawah sedikit melebar, lipatan vertikal tipis (*pleats*) yang memantulkan *rim light*.
  - *Kerudung / Hijab:* kubah kepala halus + *drape* leher terpisah yang menyatu mulus ke bahu.
  - *Sepatu / Sandal:* sol tebal + *upper* + tali terpisah.
- **Anti-Tembus Saat Animasi:** Beri jarak *clearance* kecil (`0.01–0.02 m`) antara kulit dan pakaian di area sendi, serta gunakan `Mask` / *hips solid* di bawah pakaian ketat/pendek saat duduk.

---

## 3. Stylized PBR Fabric, Skin & Cavity Shading (Blender 5.x `Principled BSDF`)
Gabungkan kesederhanaan warna *stylized* dengan perilaku cahaya fisik yang kaya:

- **Cavity & AO Shading Terintegrasi ke `Base Color`:**
  - Kalikan `Base Color` dengan `ShaderNodeAmbientOcclusion` (`samples=8`, `distance=0.35`) yang didorong kontrasnya memakai `ColorRamp` tipis. Hasilnya, celah kerah, lipatan kain, dan bawah dagu otomatis punya bayangan *stylized* yang dalam dan bersih.
- **Fabric Sheen (Efek Halo Serat Kain):**
  - `Sheen Weight`: **`0.35–0.75`** untuk katun, daster, rompi, seragam, dan sarung agar tepi pakaian menangkap cahaya samping secara lembut.
- **Subsurface Scattering (`Random Walk`):**
  - Kulit karakter: `Subsurface Weight` **`0.08–0.14`**, `Subsurface Radius = (1.0, 0.35, 0.18)`.
  - Kain tipis terkena cahaya belakang (*backlit*): `Subsurface Weight` **`0.04–0.10`**.
- **Roughness & Micro-Weave Bump:**
  - Kain kering: `Roughness` **`0.68–0.90`** + *procedural noise/wave micro-weave bump* halus (`strength=0.05–0.12`).

---

## 4. Wet Surfaces, Puddles, Ripples & Procedural Water Splash (Cepat di Colab)
Jangan gunakan *bake* simulasi **Mantaflow Fluid** yang memakan waktu berjam-jam dan GB RAM untuk video pendek! Gunakan pendekatan **prosedural ringan** yang tajam di Cycles `16–32 samples` + `OIDN`:

1. **Wet Puddle Mask (Jalan / Trotoar / Lantai Basah):**
   - `Noise Texture` (skala besar) → `ColorRamp` kontras tajam untuk membentuk pulau genangan air.
   - **Efek Penyerapan (*Absorption*):** Area basah dibuat **lebih gelap** (~`0.45×` *Base Color*).
   - **Roughness Kontras:** Area kering `0.55–0.75`, genangan air **`0.03–0.08`** agar lampu jalan & karakter memantul tajam (*planar-like reflection*).
2. **Animated Ripple Rings (Riak Air Tetesan Hujan):**
   - Gabungkan `Voronoi` / `Wave Texture (Rings)` yang digerakkan driver `#frame` di atas area genangan, masuk ke input `Normal` via `Bump`.
3. **Falling Rain & Water Splash Crowns (Shared Mesh):**
   - **Hujan:** *Instancing* silinder/garis sangat tipis miring sedikit menggunakan *shared mesh* yang bergerak turun secara *loop* modulo frame.
   - **Water Splash:** *Instancing* cincin/mahkota percikan air mungil di permukaan tanah (`z=0.015`) yang membesar dan menghilang cepat selama **`3–5` frame**.
   - **Material Percikan Air:** `Transmission Weight` tinggi / `Alpha`, `IOR = 1.333`, `Roughness = 0.04`, `Coat Weight = 1.0`.

---

## 5. Moody Wet-Night & Rain Lighting untuk Cycles GPU
- **World Ambient Dingin & Gelap:** Biru tua/cyan (`#0e172c`), kekuatan rendah (`0.35–0.75`) agar pantulan lampu jalan menonjol.
- **Lampu Jalan / *Practical Anchor*:** `Point` atau `Spot Light` warna hangat **`3000K–4000K`** di dekat jalan/halte untuk menciptakan jalur refleksi panjang di genangan air.
- **Rim / Fill Kontras:** Lampu lembut kebiruan dari belakang/atas untuk memisahkan siluet rambut/bahu basah dari latar gelap.
- **Volume Scatter Tipis:** `density = 0.004–0.008` pada *World* atau kubus pembatas agar cahaya lampu jalan terlihat menyinari rintik hujan.
- **Optimalisasi Colab GPU:** Pertahankan `max_bounces = 4–6`, `transparent_max_bounces >= 12`, `adaptive_sampling = True` (`0.04–0.05`), `samples = 16–32`, dan `OPENIMAGEDENOISE`.
