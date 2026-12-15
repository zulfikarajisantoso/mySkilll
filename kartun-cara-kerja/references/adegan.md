# adegan — cara menentukan posisi (tanpa koordinat kamera, tanpa keyframe)

Tidak perlu menentukan banyak frame. Tulis satu entri per hal yang dibahas; engine yang menghitung kamera, posisi label, dan waktu munculnya. Semuanya dihitung dari waktu `t`, jadi hasil render selalu sama.

```js
import { adegan, titik } from '/adegan.js';
const A = adegan({ stage: S, tl, daftar: [
  { baris: 1, kata: 'baterai', fokus: [bat], arah: 'serong',
    label: [[bat, 'Baterai', 'baterai'], [led, 'LED', 'lampu']],
    redup: [casing], muncul: [panah], aliran: [jalurListrik], sorot: bat, judul: 'TEKS', aksi: (t, u) => {} },
]});
function update(t) { A.update(t); /* gerakkan benda: A.baris(t), A.mulai(n) */ }
return { shots: A.shots, update, overlay: A.overlay };
```

| Kolom | Arti |
|---|---|
| `baris` | nomor baris naskah (dimulai dari 0) |
| `kata` | kata yang diucapkan sebagai pemicu. Kamera pindah tepat saat kata itu diucapkan. Tanpa `kata`, mulai di awal baris |
| `fokus` | benda yang dibahas. Kamera otomatis mencari jarak dan sudut supaya seluruhnya masuk bingkai aman. Kalau kosong, memakai entri sebelumnya |
| `arah` | `'depan' 'serong' 'kiri' 'kanan' 'atas'` atau `[x,y,z]`. Kalau kosong, memakai entri sebelumnya |
| `jarak` | pengali jarak kamera. 1.3 = lebih jauh |
| `label` | `[[target, 'Teks', 'kata'], ...]`. Muncul saat kata itu diucapkan. Target bisa benda, `[x,y,z]`, atau `titik(benda,[lx,ly,lz])` (titik yang menempel di benda) |
| `redup` | benda yang dibuat transparan agar yang dibahas terlihat |
| `hilang` | benda yang disembunyikan di entri ini |
| `muncul` | benda yang hanya terlihat di entri ini (panah, bantuan visual) |
| `aliran` | objek `flow()` atau `waves()` yang aktif di entri ini |
| `sorot` | benda yang diberi bingkai kuning |
| `judul` | teks judul besar |
| `aksi` | fungsi `(t, u, entri)` untuk animasi khusus |

Dua entri dengan `baris` yang sama dipakai untuk memecah satu kalimat panjang (pakai `kata` pada entri kedua).

## Pemeriksaan otomatis
`python <skill>/engine/tools/render.py <proyek> --cek` menghasilkan satu gambar per entri, lalu mencetak masalah seperti:
- `fokus keluar dari bingkai aman`
- `label "X" di luar layar` atau `tidak muat`
- `kata "X" tidak ditemukan di baris N`

Lihat `stills/cek_sheet.jpg`. Ulangi sampai tertulis "semua OK".

## Bila posisi masih terasa salah
- Bagian kecil tidak terlihat jelas: kecilkan `fokus` ke bagian itu saja, atau beri `jarak: .8`.
- Terhalang casing: masukkan casing ke `redup`.
- Sudut menyembunyikan bagian: ganti `arah`.
- Visual muncul terlalu cepat atau lambat: pindahkan `kata` ke kata yang tepat. Jeda bawaan 0.12 detik sebelum kata (`lead`).
