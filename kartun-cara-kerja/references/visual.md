# Pola visual "cara kerja"

## Alur per naskah
Hook (benda utuh + judul) → dibongkar (explode/ghost) → pemicu (tombol/sensor) → aliran (listrik/data/tenaga) → hasil → benda utuh lagi.
Ikuti naskah pengguna; pola ini hanya untuk memilih visual tiap baris.

## Aturan
- Satu baris = satu ide = satu shot. Gerak dimulai saat barisnya diucapkan (`M.sejak`), jangan memakai detik tetap.
- Hook 0–2 detik: tampilkan benda besar hampir memenuhi layar dan hasil kerjanya lebih dulu (mis. TV menyala, lift membuka, air keluar). Judul atau pertanyaan pendek menyusul; jangan buka dengan benda diam.
- Ganti bahasa visual tiap 2–4 detik: cut ke detail, zoom lalu settle, top-down jalur, potongan melintang, X-ray, diagram panah, atau kembali ke benda utuh. Jangan memakai dua shot berurutan dengan komposisi dan gerak kamera sama.
- Untuk bagian internal, wajib gunakan cutaway/penampang: casing atau dinding depan disembunyikan/di-`ghost(.25)` agar komponen dan hubungan antarbagian terlihat. `explode` boleh dipakai sebagai pelengkap, bukan pengganti penampang.
- Warna per subsistem, konsisten sepanjang video: sumber daya kuning, kontrol hitam/hijau, penggerak biru, sinyal merah.
- Maksimal 3 label sekaligus. Label di y 300–1350; y 1430–1630 untuk caption.
- Bagian yang dibahas di tengah layar dan besar; yang lain di-`ghost(.25)`.
- Kamera pelan, handheld ≤ .01.
- Sebab harus terlihat sebelum akibat: tombol turun → sinyal jalan → motor berputar → benda bergerak.

## Helper (`import * as M from '/mekanisme.js'`)
`studio`, `rbox`, `cyl`, `ghost(obj,alpha)`, `explode([[obj,[dx,dy,dz]]],u)`, `flow(points)`, `waves(a,b)`, `sejak(tl,i,t,dur)`, `judul(ctx,text,u)`, `label(ctx,camera,target,text,[x,y],u)`.

## Ide per tema
- **Lift:** potongan gedung (dinding depan ghost), kabin, kabel baja, katrol + motor di atas, beban penyeimbang bergerak berlawanan, pintu geser, rem pengaman di rel.
- **Kulkas / AC:** pipa loop dengan `flow` berganti warna (panas merah, dingin biru), kompresor, katup, kipas.
- **Keran / pompa:** dinding pipa ghost, `flow` air, piston atau impeller berputar.
- **ATM / mesin jual:** explode per modul, barang mengikuti jalur.

## Presenter (opsional)
Karakter kepala bulat bisa dipakai di hook/penutup: tambahkan di `characters` dan set `speaker` baris itu ke id-nya agar mulutnya bergerak.
