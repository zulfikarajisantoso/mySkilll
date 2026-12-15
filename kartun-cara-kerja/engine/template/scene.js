// scene.js — THEME FILE. Example: how a TV remote works.
// You never write camera coordinates or label positions: list per line of script WHAT is being discussed (adegan),
// and animate the object itself in update(). Camera, labels and timing follow automatically.
import * as M from '/mekanisme.js';
import { adegan, titik } from '/adegan.js';

export function build({ stage: S, THREE, props: P, tl }) {
  M.studio(S, P);
  const remote = new THREE.Group(); remote.position.set(0, 2, 0); S.add(remote);   // front faces +z
  const belakang = M.rbox(1.1, 2.8, .14, '#33384a', .22); belakang.position.z = -.14;
  const pcb = M.rbox(.9, 2.45, .06, '#2f8f5b', .08);
  const depan = M.rbox(1.1, 2.8, .14, '#4a5168', .22); depan.position.z = .16;
  remote.add(belakang, pcb, depan);
  const tombol = [];
  for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) {
    const b = M.cyl(.11, .1, r === 0 && c === 1 ? '#e5484d' : '#e9e6da'); b.rotation.x = Math.PI / 2;
    b.position.set((c - 1) * .3, .75 - r * .34, .27); remote.add(b); tombol.push(b);
  }
  const chip = M.rbox(.34, .34, .08, '#16161c', .03); chip.position.set(0, -.45, .07); pcb.add(chip);
  const bat = [-.17, .17].map(x => { const b = M.cyl(.1, .7, '#e8a923'); b.position.set(x, -.92, .11); pcb.add(b); return b; });
  const led = M.cyl(.09, .2, '#ff5a6e'); led.position.set(0, 1.32, .06); pcb.add(led);
  const kontak = M.cyl(.1, .03, '#d8a13a'); kontak.rotation.x = Math.PI / 2; kontak.position.set(0, .41, .05); pcb.add(kontak);
  const kubah = M.cyl(.13, .09, '#e9e6da'); kubah.rotation.x = Math.PI / 2; kubah.position.set(0, .41, .3); pcb.add(kubah);
  const jalur = M.flow([[0, .41, .12], [-.3, .25, .12], [-.3, -.3, .12], [0, -.45, .14]], { speed: .9 });
  const keLed = M.flow([[0, -.45, .14], [.3, -.2, .12], [.3, .9, .12], [0, 1.32, .14]], { speed: 1.1, color: '#ff5a6e' });
  remote.add(jalur.group, keLed.group);
  const tv = new THREE.Group(); tv.position.set(0, 5.4, -3); tv.add(M.rbox(3.2, 1.9, .2, '#22252f', .1));
  const layar = ['#3f7fd0', '#3fae6a'].map(c => { const l = M.rbox(2.9, 1.6, .02, c, .05, 0); l.position.z = .12; tv.add(l); return l; });
  const sensor = M.cyl(.07, .06, '#111'); sensor.rotation.x = Math.PI / 2; sensor.position.set(0, -.86, .14); tv.add(sensor); S.add(tv);
  const ir = M.waves([0, 3.4, 0], [0, 4.5, -2.85]); S.add(ir.group);

  // ---- what is discussed, per line. `kata` = spoken keyword that triggers it (label/camera appear exactly then) ----
  const A = adegan({ stage: S, tl, daftar: [
    { baris: 0, fokus: [remote], arah: 'serong', judul: 'CARA KERJA REMOTE' },
    { baris: 1, kata: 'dalamnya', fokus: [pcb], arah: [.25, .1, 1],
      label: [[titik(pcb, [.28, -.05, .05]), 'Papan sirkuit', 'sirkuit'], [bat[1], 'Baterai', 'baterai'], [led, 'LED', 'lampu']] },
    { baris: 2, fokus: [pcb], redup: [depan, ...tombol], muncul: [kubah], label: [[kontak, 'Kontak tombol', 'tersambung']], aliran: [jalur], sorot: kontak },
    { baris: 3, fokus: [kontak, chip], redup: [depan, ...tombol], label: [[chip, 'Chip', 'chip']], aliran: [jalur, keLed] },
    { baris: 4, fokus: [led, chip], label: [[led, 'Inframerah', 'inframerah']], aliran: [keLed, ir] },
    { baris: 5, fokus: [tv, remote], arah: 'depan', label: [[sensor, 'Sensor', 'sensor']], aliran: [ir] },
  ] });

  function update(t) {
    A.update(t);
    const b = A.baris(t), buka = M.clamp((t - A.mulai(1)) / .8) * (1 - M.clamp((t - A.mulai(5)) / .8));
    M.explode([[depan, [-1.25, 0, .3]], [belakang, [0, 0, -.7]], ...tombol.map(o => [o, [-1.25, 0, .3]])], buka);
    kubah.position.z = .3 - .2 * M.clamp(Math.sin(M.clamp((t - A.mulai(2)) / .8) * Math.PI * .5) * 1.2);
    M.ghost(led, b === 4 && Math.sin(t * 25) < 0 ? .3 : 1);
    const ganti = t > A.mulai(5) + 1.4; layar[0].visible = !ganti; layar[1].visible = ganti;
  }
  return { shots: A.shots, update, overlay: A.overlay };
}
