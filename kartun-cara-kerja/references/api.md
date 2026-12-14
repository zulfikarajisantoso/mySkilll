# API untuk scene.js

`build({ stage, THREE, props: P, cast, tl, project })` → `{ shots, update?, overlay? }`

## Stage
- `stage.light({sky, ground, sun, sunPos:[x,y,z], hemi, sunI})` — cahaya. Matahari rendah dari samping = suasana sore.
- `stage.fog(color, near, far)` — haze; samakan warnanya dengan bagian bawah langit.
- `stage.add(obj)` → mengembalikan obj (atur `.position.set()`, `.rotation`).
- `stage.onUpdate(fn(t))` — untuk properti beranimasi (asap, kipas, air).
Satuan meter, +y ke atas. Karakter tinggi ±1.75. Trotoar setinggi 0.25 → karakter di atasnya `y = .25`.

## Properti (`P.*`, semua mengembalikan Group)
Alam: `sky({top,mid,bottom})`, `cloud({seed,size})`, `ground({size,color})`, `tree({seed,h,crown,color})`, `palm({seed,h})`, `bush({seed,s})`
Sawah: `sawah({w,d,stage:'tanah'|'tunas'|'hijau'|'kuning',seed})`, `pematang({len,w})`, `jerami({r})`, `orangSawah()`
Bangunan: `rumah({w,d,h,wall,roof})`, `warung({w,color})`, `tembokBata({len,h})`, `pagarSeng({len,h})`
Jalan: `jalan({len,w})` (sepanjang sumbu z), `trotoar({len,w})` (kanstin hitam-putih), `tiangListrik({h})`, `kabel([[x,y,z],...], sag)`, `papanNama({text,color})`
Benda: `ban({r})`, `kompresor()`, `bangku()`, `payung({r,color,h})`, `meja({w,d,h})`, `motor({color})`, `gerobak({color})`
Animasi: `asap({n,rise,spread,size,seed})` → `{group, update}`; `stage.add(a.group); stage.onUpdate(a.update)`
Helper membuat properti baru (di props.js): `mesh(geometry, color, {pos,rot,scale,mat})`, `mat(color)`, `ink(group, tebal)`, `rng(seed)`, `PAL` (palet warna).

## Karakter (project.json → `characters.<id>`)
```json
{ "kulit": "#d99a62",
  "topi": "peci | rambut | rambutPanjang | jilbab | caping | helm | botak",
  "warnaTopi": "#141414",
  "baju": { "motif": "batik | kotak | garis | bunga | polos", "warna": "#1f6b6b", "aksen": "#e2b93b", "kancing": true },
  "celana": "#1c2340", "kumis": false, "kacamata": false, "gendut": false,
  "tinggi": 1.75, "ekspresi": "datar", "lengan": 0.18, "gestur": 1 }
```
Di scene.js: `cast.<id>.at(x,y,z)`, `cast.<id>.set({...})`.
State yang bisa di-set per frame di `update()`:
- `ekspresi`: `datar` (cuek, kelopak setengah), `cemas`, `senang`, `kaget`, `marah`, `sedih`, `bingung`
- `lihat`: -1 (ke kiri layar) … 1 (ke kanan layar) — arahkan ke lawan bicara
- `keringat`: true/false
- `lenganL` / `lenganR`: sudut radian (0 = menggantung, 1.5 = horizontal, 2.6 = ke atas). Set `cast.x._armLock = true` agar gestur bicara otomatis tidak menimpa (mis. menunjuk, melambai).
Mulut, kedip, dan anggukan kecil saat bicara berjalan otomatis.

## Shots
```js
{ line: 3,            // atau line:[3,4], atau start/end dalam detik
  cam: [ {t:0, pos:[x,y,z], look:[x,y,z], fov:50}, {t:1, pos:[...], look:[...]} ],
  handheld: .04,      // goyangan halus kamera (0 = tripod)
  ease: t=>t }        // opsional; default easeInOut
```
Shot pertama selalu mulai di 0, shot terakhir sampai akhir video.

## update(t, { line, shot, cast })
`line.i` = indeks baris yang sedang diucapkan (atau `null` saat jeda). Pakai untuk ekspresi, gerak properti, atau memindahkan karakter (`cast.joko.group.position.x = ...`).

## overlay(ctx, t)
Gambar 2D tambahan di atas video (kanvas 1080×1920): judul, emoji, teks efek ("BRUK!").
