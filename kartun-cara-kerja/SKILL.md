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
5. **Storyboard.** Baca `references/visual.md`. Untuk tiap baris tentukan: apa yang terlihat, apa yang bergerak, label apa. Pahami mekanismenya dengan benar dulu (cari referensi bila ragu).
6. **scene.js.** Tulis ulang. Contoh remote di template adalah pola yang dipakai; helper ada di `engine/web/mekanisme.js`, properti lama di `references/api.md`. Pastikan hook 0–2 detik menampilkan hasil kerja lebih dulu, variasi visual muncul tiap 2–4 detik, dan mekanisme internal memakai cutaway/penampang.
7. **Cek gambar.** `python <skill>/engine/tools/render.py <proyek> --stills 1,5,9` (satu titik per baris). Lihat hasilnya dan perbaiki sampai mekanismenya terbaca tanpa suara. Pastikan benda tidak diam terlalu lama, penampang memperlihatkan hubungan antarbagian, dan visual tetap terbaca di layar ponsel.
8. **Render.** `python <skill>/engine/tools/render.py <proyek> --resume`, ulangi sampai path MP4 tercetak. Di mesin tanpa GPU tambahkan `GL=swiftshader`.
9. **Serahkan** MP4.
