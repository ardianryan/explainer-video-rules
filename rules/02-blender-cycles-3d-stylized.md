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

## 4. Detailing Aset & Lingkungan (Multi-Part Craft, Bukan Kubus Tunggal)
- **Struktur Ruangan Utuh:** Tutup plafon (`Room_Ceiling`), tambahkan lis plafon (*crown trim*), kusen pintu, ambang jendela (*window sill*), serta lampu gantung + lampu pengisi (*AREA* fill hangat) agar ruangan terasa nyata dan bebas bocor langit.
- **Furnitur & Properti Multi-Bagian:** Pecah furnitur dan properti menjadi komponen detail — contoh:
  - *Sofa:* kaki kayu + rangka bawah + 3 bantal dudukan terpisah + 3 sandaran miring (`-0.12 rad`) + sandaran tangan + bantal lempar.
  - *Meja tamu:* cangkir keramik dengan gagang *torus*, tatakan (*saucer*), permukaan kopi, dan piring camilan/kue.
  - *Properti lokal & gawai:* *sapu ijuk* (gagang kayu, kerah merah, serabut gelap ber-*bump* kasar) dan *smartphone flagship* (pulau kamera vertikal timbul, cincin lensa terpisah, bodi metalik, layar emisif).
- **Proporsi Ergonomis Sesuai Karakter:** Sesuaikan tinggi dan kedalaman furnitur dengan panjang paha/betis rig karakter agar lutut melewati tepi dudukan dan kaki menapak lantai/karpet secara natural.

## 5. Detailing Karakter, Arah Sendi & Animasi Ekspresif (*Motion Craft*)
- **Siluet & Kostum Berlapis:** Gunakan potongan busana berlapis yang mudah dibaca (garis kaus, blok pinggul/celana pendek agar area duduk solid tanpa celah, rok daster + *drape* kerudung, serta telapak kaki membulat + sandal/sepatu dengan sol dan tali terpisah).
- **Anatomi Wajah 3D/2.5D & Ekspresi Mikro:**
  - Mata membulat mengilap, perona pipi (*blush*), serta rongga mulut + lidah pada pivot terpisah.
  - Alis ramping (`<= 0.115`) dengan rotasi miring maksimal `±12°` agar tidak pernah bertabrakan/menyilang saat berpindah emosi (mis. kesal → hangat).
- **Genggaman Properti Natural (*Hand-Prop Contact*):**
  - Untuk gawai kecil pada karakter chibi tanpa jari (mis. HP), boleh diposisikan rapi di depan dada/diapit kedua lengan agar layar/bodi tetap jelas di kamera.
  - **Wajib untuk Properti Panjang / Berayun (*Sapu Ijuk*, Payung, Tongkat, Mikrofon):** **Jangan** pernah menempelkannya bebas ke `torso`! Wajib *parent* langsung ke sendi tangan/lengan bawah (`farm_L` / `farm_R` atau *empty* `hand_grip`) dengan titik tumpu (*pivot*) tepat di genggaman dan sumbu lokal terkalibrasi, sehingga saat lengan berayun, gagang tidak pernah lepas, melayang, atau menembus wajah/bahu tokoh.
  - Untuk properti besar seperti payung terbuka, posisikan di **sisi luar tokoh** agar tidak menutupi wajah siapa pun.
- **Verifikasi Arah Rotasi Sendi Lokal:** Pada sistem Z-up Blender dengan karakter menghadap `-Y` (lengan menggantung ke `-Z`):
  - Rotasi **`rx < 0`** mengayunkan lengan **ke depan dada (`-Y`)**.
  - Rotasi `rx > 0` mengayunkan lengan **ke belakang punggung (`+Y`)** (kesalahan umum!).
- **Hirarki Sendi Multi-Segmen & Prinsip Gerak Hidup (Anti-Kaku):**
  - Hindari *rig* kaku yang hanya memutar `root` dan bahu (temuan *post-mortem* `v1` vs `v2`: lengan 1-segmen + *sampling* sinus linear terasa robotik).
  - Wajib pisahkan rantai sendi: `root → pelvis → torso → head`, `upper_arm → forearm`, dan `thigh → shin`.
  - **Kurva Bezier (`AUTO_CLAMPED`):** Selalu gunakan `apply_bezier_easing()` — hindari interpolasi linear.
  - ***Phase Offset* & *Follow-Through*:** Pinggul bergerak lebih dulu, diikuti bahu/torso (*counter-rotation*), lengan, lalu kepala/rambut/dasi/rok (*secondary motion*).
  - ***Continuous Idle / Breathing*:** Karakter tidak boleh membeku saat karakter lain berbicara; beri napas halus, anggukan kecil, dan kedipan mata (`~96–108` frame dengan *offset* berbeda tiap karakter agar tidak berkedip serempak).
  - **Kontak Terkunci (*Grounded Contact*):** Saat duduk, batasi ayunan vertikal panggul (`±0,8 cm`) agar tetap menempel di bantal; saat berdiri/joget, terapkan *knee bounce* + *squash-and-stretch* sinkron **BPM asli lagu**.
- **Sinkronisasi Gerak ke Audio (Lip-Sync & Foley):**
  - Ekstrak amplop RMS asli dari MP3 VO lewat FFmpeg (`8 kHz mono f32le`) tiap 2 frame untuk menggerakkan `scale.z` / `scale.x` mulut 3D agar sinkron dengan ucapan.
  - Sinkronkan aksi properti (mis. ayunan *sapu ijuk* Ibu) ke tempo *foley* (`"sek-sek-sek"`).

## 6. Detail UI HP Flagship & Parodi Aplikasi
- Ketika cerita menampilkan layar HP, desain perangkat dan antarmuka secara autentik setara *flagship* (*bezel* tipis, *punch-hole*, *status bar* sinyal/baterai/jam, *gesture bar*, serta logo parodi vektor SVG tajam — jangan pakai *mockup* kasar atau emoji).
- Untuk keterbacaan tajam, render *insert* UI secara deterministik pada `60 fps` (HTML/CSS/SVG + Playwright `seekToTime(t)`), lalu sambungkan dari *shot* 3D *push-in* ke insert UI dan video tujuan menggunakan *xfade* halus (`0.22s`) serta *zoom-in* eksponensial (`logScale`).

## 7. Pelajaran Produksi Episode 3 (Pitfall Blender 5.x, Kontinuitas & Grading Film Look)
1. **Jebakan `transform_apply(scale=True)` di Blender 5.x:** Wajib tulis eksplisit `bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)` agar *origin* objek tidak ter-reset ke `(0, 0, 0)` (mencegah mata karakter melorot ke bawah mulut saat berkedip `scale.z`).
2. **Lubang Fisik Nyata (Bukan Stiker Hitam):** Untuk plafon/atap/dinding jebol, gunakan 4 *slab* pembingkai lubang nyata + kaso/*rafter* + serpihan pecah + langit/horizon asli di baliknya.
3. **Kontinuitas Set Progresif (`show_from` via `hide_render`):** Properti yang baru muncul di tengah cerita (kasur → kipas RGB → laci rahasia) wajib di-*keyframe* `hide_render=True` dari frame 1 sampai *beat* kemunculannya agar tidak bocor di scene awal.
4. **Properti Berongga 5 Sisi:** Laci/kotak yang terbuka memperlihatkan isi wajib dibangun dari 5 panel tipis (alas + 4 dinding + *handle*), bukan kubus pejal.
5. **Interpolasi `CONSTANT` untuk Teleportasi Antar-Set:** Saat satu karakter berpindah lokasi jauh antar-cut (`kelas → atap → bunker`), kunci `kp.interpolation = "CONSTANT"` pada `root` agar kurva Bezier tidak menyeret karakter di tengah adegan.
6. **Re-use Master `.blend` Lintas Episode (Hapus, Jangan Cuma `hide_render`):** Saat memakai ulang maket 3D episode lama untuk *outro/establishing*, **hapus objek karakter lama** (`bpy.data.objects.remove(o, do_unlink=True)`) pada file salinan karena F-curve `hide_render` lama akan memunculkannya kembali di frame berikutnya.
7. **Film-Look Color Grading (`cinetic` + JakSim Golden Hour):** `AgX - Punchy` (`exposure 0.28–0.32`, `gamma 0.96`), *split-tone* `curve_mapping` (Blue shadow `+0.022`, Red highlight `0.75 → 0.785`), `Key_Sun` miring hangat vs `Class_Fill` sejuk + lampu aksen praktis (`POINT`).
8. **Pre-Flight Wajib: Contact Sheet Semua Kamera + Raycast Audit `0 Hit`:** Render *contact sheet* berlabel seluruh kamera (`01..N`) dan pastikan `camera_raycast_audit` bernilai `0` halangan `< 1.8–2.0 m` sebelum upload ke Colab.
9. **Verifikasi EEVEE Berwarna Lengkap Per Kamera (Selain Playblast Clay):** *Playblast* `BLENDER_WORKBENCH` cepat untuk mengecek *timing*, VO, dan akting, tetapi dapat menyembunyikan potongan tepi wajah, teks papan tulis, atau bocornya properti. Wajib render **contact sheet EEVEE berwarna untuk seluruh kamera (`01..N`)** lengkap dengan *overlay* (badge pembuka, skor melayang, subtitle 2 baris) sebelum render panjang di Colab Pro.
10. **Urutan Kemunculan Properti Progresif (`show_from` Ketat):** Setiap properti bertahap wajib muncul tepat saat narasi menyebutnya. Misalnya di adegan penyamaran: tampilkan **lakban segel celah terlebih dahulu tanpa papan `PANEL SERVER`**, lalu baru munculkan papan `PANEL SERVER` (`f_fan + 45`) **setelah** kipas RGB dan router WiFi terpasang.
11. **Offset Framing Karakter Tidur Horizontal:** Saat karakter direbahkan horizontal (mis. `root` diputar `~-86°` pada sumbu Y sehingga kepala `+Z` bergeser ke `-X`), pusat kepala bergeser sekitar **`1,0 m` ke kiri dari `root.x`**. Arahkan target kamera ke titik tengah **kepala–dada** (bukan `root.x`) agar wajah dan ekspresi tidak terpotong di tepi kiri frame.
