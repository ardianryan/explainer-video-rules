# Rule 02 — 3D Stylized / Chibi Production (Blender Cycles)

> Standar wajib untuk animasi 3D *stylized* (misalnya karakter *blocky/chibi*, lingkungan lokal Indonesia dari [asia-3d-assets](https://github.com/PandhuWibowo/asia-3d-assets), dan referensi tata letak kota padat [JakSim](https://github.com/alexandephilia/JakSim)).

## 1. Material PBR, Tekstur, Normal Map & Instancing
- **Wajib PBR Lengkap:** Gunakan tekstur prosedural atau foto, *normal/bump map* (untuk plester, batu, genteng), *roughness map* (termasuk variasi genangan air/*wet puddle* untuk efek pantulan *planar* pada lantai/jalan), *ambient occlusion* (AO), dan *weathering* ringan.
- **Kulit Karakter:** Tambahkan *subsurface scattering* (SSS) hangat agar karakter tidak tampak seperti plastik mati.
- **Instancing (*Shared Mesh*):** Gunakan *shared mesh* untuk properti berulang (daun kering, kerikil, semak, bendera) agar hemat RAM pada perangkat lokal (mis. 8 GB RAM).
- **Aturan Anti-Hitam Outline `Solidify` di Cycles:**
  - Cycles mengabaikan `use_backface_culling` pada *hull* `Solidify`, sehingga karakter dapat tampak hitam pekat.
  - **Wajib** gunakan graf node:
    `LightPath.Is Camera Ray × (1 - Geometry.Backfacing)` → `MixShader(Transparent BSDF, Emission)`.
  - Atur `scene.cycles.transparent_max_bounces >= 12`.
  - Contoh siap pakai: [`../examples/blender/pbr_and_outline_helpers.py`](../examples/blender/pbr_and_outline_helpers.py).

## 2. Pencahayaan, HDRI *Golden Hour* & *Color Management*
- **HDRI Asli Siang / *Golden Hour*:** Gunakan HDRI langit sore hangat dari [Poly Haven](https://polyhaven.com/hdris) (misalnya `qwantani_sunset_puresky_2k.hdr`).
- **Hindari HDRI Malam Berbintang:** Jangan memakai HDRI senja gelap/berbintang seperti `kloppenheim_02_puresky_2k.hdr` untuk adegan siang/sore.
- **Key Sun & Atmosfer:** Arahkan *Key Sun* dari sudut *front-three-quarter* (`elev_deg` **20°–24°**), *soft shadow*, *mist pass* / kabut atmosfer ringan, dan *color management* **AgX** (`AgX - Punchy` atau `AgX - Medium High Contrast`).
- **Catatan Kompatibilitas Blender 5.x:**
  - `ShaderNodeTexSky.sky_type`: gunakan `MULTIPLE_SCATTERING` (bukan `NISHITA`).
  - Jangan biarkan `scene.compositing_node_group` dalam keadaan kosong karena dapat merender *frame* hitam penuh.

## 3. Disiplin Kamera (`CUT TO:` + *Raycast Audit*)
- **Kamera Fisik Terpisah:** Gunakan transisi `CUT TO:` dengan satu objek `Camera` fisik per *shot*, masing-masing ditautkan ke `scene.timeline_markers` dan memakai *constraint* `TRACK_TO` menuju *empty target*. Hindari menganimasikan satu kamera dengan `rotation_euler` karena rawan berputar liar (*Euler wrap-around*).
- **Bersihkan Aset Liar:** Hapus mesh yang saling menabrak atau kabel liar (misalnya `power_line` / `telecom_cable` pada aset tiang listrik yang melintas di depan kamera).
- **Audit *Raycast Sweep* Wajib:** Sebelum render cloud, jalankan [`../examples/blender/camera_raycast_audit.py`](../examples/blender/camera_raycast_audit.py) untuk memastikan **nol kamera** yang terhalang mesh pada jarak `< 2,0 m` (di EEVEE dapat tampak normal karena *backface culling*, tetapi di Cycles akan merender hitam penuh).
- **Verifikasi Lokal EEVEE:** Selalu render *still* verifikasi cepat dengan EEVEE (`540×960`) sebelum masuk render panjang.
- **Interior Tertutup (*Zero Sky Leak*):** Untuk adegan dalam ruangan, wajib buat plafon (`Room_Ceiling`), *crown trim*, lampu *AREA* fill hangat di dalam ruangan, dan bukaan jendela agar HDRI langit tidak bocor dari atas dinding.
- **Audit Kontak Sudut Samping (*Side-Angle Contact Check*):** Untuk adegan duduk atau berinteraksi dengan furnitur, wajib render 1 *still* EEVEE diagnostik dari sudut samping 3/4 (hapus sementara `scene.timeline_markers` di memori tanpa menyimpan file) untuk memastikan:
  - Pinggul/celana karakter menempel rata di atas dudukan kursi/sofa (tanpa melayang).
  - Jarak lutut melewati tepi depan dudukan (`Y_knee + half_shin_depth <= Y_sofa_front`) sehingga betis/kaki tidak menembus bantal sofa.
  - Telapak kaki/sandal menapak rata di karpet/lantai, dan gerak *groove/breathing* panggul saat duduk dibatasi kecil (`±0,8 cm`).

## 4. Rig Karakter, Arah Sendi & Animasi Joget Luwes
- **Verifikasi Arah Rotasi Sendi Lokal:** Pada sistem Z-up Blender dengan karakter menghadap `-Y` (lengan menggantung ke `-Z`):
  - Rotasi **`rx < 0`** mengayunkan lengan **ke depan dada (`-Y`)**.
  - Rotasi `rx > 0` mengayunkan lengan **ke belakang punggung (`+Y`)** (kesalahan umum!).
- **Animasi Joget Luwes & Tidak Kaku (*Expressive Motion*):**
  - Hindari *rig* kaku yang hanya memutar `root` dan bahu (temuan *post-mortem* `v1` vs `v2`: lengan 1-segmen + *sampling* sinus linear terasa robotik).
  - Wajib pisahkan hirarki sendi: `pelvis → torso → head`, `upper_arm → forearm`, dan `thigh → shin` (termasuk *hip/pelvis sway*, *torso counter-rotation*, tekukan lutut/*knee bounce* + *squash-and-stretch*, tekukan siku, *head bob/tilt*, serta *secondary motion* pada rambut/dasi/rok).
  - Sinkronkan tempo gerakan ke **BPM asli lagu**, gunakan kurva *easing* **Bezier** (`apply_bezier_easing()` di `examples/blender/pbr_and_outline_helpers.py`), terapkan *phase offset* antar-sendi (pinggul → bahu → lengan → kepala), dan tambahkan *continuous breath/idle* di antara dialog.
- **Lip-Sync 3D Berbasis Audio & Ekspresi Wajah:**
  - Ekstrak amplop RMS asli dari MP3 VO lewat FFmpeg (`8 kHz mono f32le`) tiap 2 frame untuk menggerakkan `scale.z` / `scale.x` mulut 3D agar sinkron dengan ucapan.
  - Tambahkan kedipan mata alami (*blink*) tiap `~96–108` frame.
  - Batasi lebar alis (`<= 0.115`) dan rotasi miring (`±12°` maks.) agar alis tidak pernah bertabrakan/menyilang saat berpindah emosi (mis. kesal → hangat).

## 5. Detail UI HP Flagship & Parodi Aplikasi
- Ketika cerita menampilkan layar HP, desain perangkat dan antarmuka secara autentik setara *flagship* (*bezel* tipis, *punch-hole*, *status bar* sinyal/baterai/jam, *gesture bar*, serta logo parodi vektor SVG tajam — jangan pakai *mockup* kasar atau emoji).
- Untuk keterbacaan tajam, render *insert* UI secara deterministik pada `60 fps` (HTML/CSS/SVG + Playwright `seekToTime(t)`), lalu sambungkan dari *shot* 3D *push-in* ke insert UI dan video tujuan menggunakan *xfade* halus (`0.22s`) serta *zoom-in* eksponensial (`logScale`).
