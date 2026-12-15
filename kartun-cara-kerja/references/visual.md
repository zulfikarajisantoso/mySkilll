# Pola visual "cara kerja"

## Alur per naskah
Hook (benda utuh + judul) → dibongkar (explode/ghost) → pemicu (tombol/sensor) → aliran (listrik/data/tenaga) → hasil → benda utuh lagi.
Ikuti naskah pengguna; pola ini hanya untuk memilih visual tiap baris.

## Aturan
- Satu baris = satu ide. Posisi kamera dan label diatur `adegan` (`references/adegan.md`), jangan ditulis manual. Pasang `kata` pada label supaya muncul tepat saat kata itu diucapkan.
- Gerak benda memakai `A.mulai(n)` atau `M.sejak`, jangan detik tetap.
- Warna per subsistem, konsisten sepanjang video: sumber daya kuning, kontrol hitam/hijau, penggerak biru, sinyal merah.
- Maksimal 3 label sekaligus. Label di y 300–1350; y 1430–1630 untuk caption.
- Bagian yang dibahas di tengah layar dan besar; yang lain di-`ghost(.25)`.
- Kamera pelan, handheld ≤ .01.
- Sebab harus terlihat sebelum akibat: tombol turun → sinyal jalan → motor berputar → benda bergerak.

## Helper (`import * as M from '/mekanisme.js'`)
`adegan` (lihat adegan.md), `studio`, `rbox`, `cyl`, `ghost(obj,alpha)`, `explode([[obj,[dx,dy,dz]]],u)`, `flow(points)`, `waves(a,b)`, `sejak(tl,i,t,dur)`, `judul(ctx,text,u)`, `label(ctx,camera,target,text,[x,y],u)`.

## Ide per tema
- **Lift:** potongan gedung (dinding depan ghost), kabin, kabel baja, katrol + motor di atas, beban penyeimbang bergerak berlawanan, pintu geser, rem pengaman di rel.
- **Kulkas / AC:** pipa loop dengan `flow` berganti warna (panas merah, dingin biru), kompresor, katup, kipas.
- **Keran / pompa:** dinding pipa ghost, `flow` air, piston atau impeller berputar.
- **ATM / mesin jual:** explode per modul, barang mengikuti jalur.

## Presenter (opsional)
Karakter kepala bulat bisa dipakai di hook/penutup: tambahkan di `characters` dan set `speaker` baris itu ke id-nya agar mulutnya bergerak.
