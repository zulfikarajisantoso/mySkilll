---
name: kartun-cara-kerja
description: Membuat visual video vertikal 9:16 "bagaimana cara kerja ..." (remote, lift, kulkas, AC, ATM, keran, mesin) bergaya kartun toon 3D bergaris tinta, seluruhnya dengan kode, disinkronkan ke voice-over dan naskah yang diunggah pengguna. Gunakan setiap kali pengguna minta video cara kerja suatu benda, video edukasi mekanisme, mengunggah voice-over + naskah untuk dibuatkan visualnya, atau menjalankan /kartun-cara-kerja. Skill ini hanya mengurus visual, tanpa menulis naskah, membuat suara, atau sound effect.
---

# /kartun-cara-kerja

Masukan dari pengguna: **naskah** dan **file voice-over**. Keluaran: MP4 1080×1920 berisi visual yang mengikuti suara.

Batas tugas: naskah dan suara milik pengguna. Jangan menulis ulang naskah, membuat suara, menambah musik atau sound effect, kecuali diminta. Kalau naskah berisi fakta teknis yang keliru, beri tahu sekali, lalu ikuti keputusan pengguna.

## Langkah
1. **Cek masukan.** Butuh naskah (teks) dan voice (wav/mp3/m4a). Kalau salah satu belum ada, minta dulu.
2. **Setup.** `pip install -r requirements.txt && python -m playwright install chromium` (butuh ffmpeg).
3. **Proyek.** `cp -r <skill>/engine/template <proyek>`, taruh voice di `<proyek>/audio/`, set `"voice"` di project.json, ubah `title`, lalu `python <skill>/engine/tools/naskah.py <proyek> naskah.txt`.
4. **Timing.** Di dalam folder proyek: `python <skill>/engine/tools/align.py`. Kalau model whisper tidak bisa diunduh, timing diperkirakan dari jeda suara: sampaikan ke pengguna bahwa caption bisa sedikit meleset.
5. **Storyboard.** Baca `references/visual.md`. Untuk tiap baris tentukan: apa yang dibahas, apa yang bergerak, label apa. Pahami mekanismenya dengan benar dulu (cari referensi bila ragu).
6. **scene.js.** Tulis ulang dengan `adegan` (lihat `references/adegan.md`). Jangan menulis koordinat kamera atau posisi label: cukup sebutkan `fokus`, `label` dengan `kata` pemicu, dan benda yang `redup`. Contoh remote di template adalah polanya.
7. **Cek otomatis.** `python <skill>/engine/tools/render.py <proyek> --cek`. Perbaiki semua masalah yang dicetak, lalu lihat `stills/cek_sheet.jpg` dan pastikan setiap bagian yang disebut suara terlihat jelas di tengah layar tanpa menunggu suara.
8. **Render.** `python <skill>/engine/tools/render.py <proyek> --resume`, ulangi sampai path MP4 tercetak. Di mesin tanpa GPU tambahkan `GL=swiftshader`.
9. **Serahkan** MP4.
