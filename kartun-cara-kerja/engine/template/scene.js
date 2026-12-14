// scene.js — THEME FILE. Example: how a TV remote works. One line of script = one visual idea.
import * as M from '/mekanisme.js';

export function build({ stage: S, THREE, props: P, tl }) {
  M.studio(S, P);
  // remote lies upright facing the camera: front = +z
  const remote = new THREE.Group(); remote.position.set(0, 2, 0); S.add(remote);
  const belakang = M.rbox(1.1, 2.8, .14, '#33384a', .22); belakang.position.z = -.14;
  const pcb = M.rbox(.9, 2.45, .06, '#2f8f5b', .08); pcb.position.z = 0;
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
  const kubah = M.cyl(.13, .09, '#e9e6da'); kubah.rotation.x = Math.PI / 2; kubah.position.set(0, .41, .3); pcb.add(kubah);   // the pressed button
  const jalur = M.flow([[0, .41, .12], [-.3, .25, .12], [-.3, -.3, .12], [0, -.45, .14]], { speed: .9 });
  const keLed = M.flow([[0, -.45, .14], [.3, -.2, .12], [.3, .9, .12], [0, 1.32, .14]], { speed: 1.1, color: '#ff5a6e' });
  remote.add(jalur.group, keLed.group);
  // TV, far behind and above
  const tv = new THREE.Group(); tv.position.set(0, 5.4, -3); tv.add(M.rbox(3.2, 1.9, .2, '#22252f', .1));
  const layar = [['#3f7fd0', 0], ['#3fae6a', 1]].map(([c]) => { const l = M.rbox(2.9, 1.6, .02, c, .05, 0); l.position.z = .12; tv.add(l); return l; });
  const sensor = M.cyl(.07, .06, '#111'); sensor.rotation.x = Math.PI / 2; sensor.position.set(0, -.86, .14); tv.add(sensor); S.add(tv);
  const ir = M.waves([0, 3.4, 0], [0, 4.5, -2.85]); S.add(ir.group);

  const cam = (a, b, look, fov = 45) => [{ t: 0, pos: a, look, fov }, { t: 1, pos: b, look, fov }];
  const shots = [
    { line: 0, cam: cam([2.2, 2.6, 7.6], [.8, 2.4, 6.8], [0, 2.2, 0]), handheld: .01 },
    { line: 1, cam: cam([2.6, 2.6, 6.4], [3.4, 2.4, 5.6], [0, 1.9, 0]), handheld: .01 },
    { line: 2, cam: cam([1.4, 2.5, 3.6], [1.1, 2.4, 3.1], [0, 2.1, 0]), handheld: .005 },
    { line: 3, cam: cam([.7, 1.7, 3.6], [.4, 1.6, 2.9], [0, 1.6, 0]), handheld: .005 },
    { line: 4, cam: cam([2.2, 3.4, 4.2], [1.8, 3.5, 3.8], [0, 3.1, 0]), handheld: .01 },
    { line: 5, cam: cam([1.5, 3.8, 8.5], [0, 4, 7.6], [0, 3.8, -1.5], 50), handheld: .01 },
  ];
  function update(t, { line }) {
    const i = line ? line.i : -1, L = tl.lines, since = n => M.sejak(tl, n, t);
    const buka = t < L[5].start ? since(1) : 1 - since(5);                 // open the casing, close at the end
    M.explode([[depan, [-1.25, 0, .3]], [belakang, [0, 0, -.7]]], buka);
    tombol.forEach(b => { b.userData.z ??= b.position.z; });
    M.explode(tombol.map(b => [b, [-1.25, 0, .3]]), buka);
    M.ghost(depan, i === 2 || i === 3 ? .25 : 1);
    tombol.forEach(b => M.ghost(b, i === 2 || i === 3 ? .15 : 1));
    kubah.visible = i === 2;
    kubah.position.z = .3 - .2 * M.clamp(Math.sin(since(2) * Math.PI * .5) * 1.2);   // goes down, touches, then current flows
    jalur.update(t, (i === 2 && since(2) >= 1) || i === 3); keLed.update(t, i === 3 || i === 4);
    ir.update(t, i === 4 || i === 5);
    M.ghost(led, i === 4 && Math.sin(t * 25) < 0 ? .3 : 1);
    const ganti = i === 5 && since(5) >= 1 && t > L[5].start + 1.4;
    layar[0].visible = !ganti; layar[1].visible = ganti;
  }
  function overlay(c, t, { line }) {
    const i = line ? line.i : -1, u = n => M.sejak(tl, n, t, .3), cm = S.camera;
    M.judul(c, 'CARA KERJA REMOTE', i === 0 ? 1 : 0);
    if (i === 1) { M.label(c, cm, chip, 'Papan sirkuit', [800, 560], u(1)); M.label(c, cm, bat[1], 'Baterai', [820, 1250], u(1)); M.label(c, cm, led, 'LED', [760, 340], u(1)); }
    if (i === 2) M.label(c, cm, kontak, 'Kontak tombol', [760, 420], u(2));
    if (i === 3) M.label(c, cm, chip, 'Chip', [820, 640], u(3));
    if (i === 4) M.label(c, cm, led, 'Inframerah', [790, 1180], u(4));
    if (i === 5) M.label(c, cm, sensor, 'Sensor', [820, 1150], u(5));
  }
  return { shots, update, overlay };
}
