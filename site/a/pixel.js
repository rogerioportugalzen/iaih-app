/* Pixel vivo v0.3 — boneco do Iaih em código, sem dependências.
   Uso no site:   const p = Pixel.criar(elemento);  p.vivo();  p.expressao('desconfiado');
   Uso no vídeo:  p.tocar(roteiro, t)  desenha o instante t (segundos), sempre igual.            */
(function (G) {
  'use strict';
  const N = '#1C2126', W = 15;
  const CORES = { casco: '#F7F6F2', destaque: '#FF8A3D', olho: '#29E0F0', visor: '#101418', junta: '#2E3840', colar: '#17D4E3', sombra: '#C4C6C6' };
  const MENINA = { destaque: '#69C2EE' };
  let seq = 0;
  const p = (d, f, w, s) => `<path d="${d}" fill="${f || 'none'}" stroke="${s || N}" stroke-width="${w == null ? W : w}" stroke-linecap="round" stroke-linejoin="round"/>`;
  const v = k => `var(--px-${k})`;
  const c = (x, y, r, f, w) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${f}" stroke="${N}" stroke-width="${w == null ? W : w}"/>`;

  /* ---------- peças (medidas do desenho oficial) ---------- */
  const TRONCO =
    p('M382 1112 C376 1140 372 1166 392 1182 C420 1240 450 1246 500 1246 C550 1246 580 1240 608 1182 C628 1166 624 1140 618 1112Z', v('casco')) +
    p('M382 1116 C430 1132 570 1132 618 1116 C622 1132 600 1140 584 1142 C566 1146 566 1170 540 1172 H460 C434 1170 434 1146 416 1142 C400 1140 378 1132 382 1116Z', v('destaque'), 10) +
    p('M312 806 C350 784 420 774 500 774 C580 774 650 784 688 806 C704 850 704 940 698 1000 C692 1060 676 1096 636 1102 C560 1112 440 1112 364 1102 C324 1096 308 1060 302 1000 C296 940 296 850 312 806Z', v('casco')) +
    `<rect x="372" y="877" width="256" height="176" rx="36" fill="${v('destaque')}" stroke="${N}" stroke-width="11"/>` +
    `<ellipse cx="500" cy="793" rx="121" ry="35" fill="${v('colar')}" stroke="${N}" stroke-width="10"/><ellipse cx="500" cy="791" rx="106" ry="25" fill="${v('casco')}"/><ellipse cx="500" cy="787" rx="97" ry="18" fill="${v('colar')}"/>` +
    `<path d="M414 742 V790 C440 806 560 806 586 790 V742Z" fill="${N}"/>`;
  const CABECA =
    p('M212 434 C176 444 160 486 159 532 C160 590 180 630 220 640Z', v('destaque')) + p('M788 434 C824 444 840 486 841 532 C840 590 820 630 780 640Z', v('destaque')) +
    p('M500 257 C615 257 703 292 757 372 C786 418 795 468 794 520 C793 590 780 650 726 698 C672 742 590 753 500 753 C410 753 328 742 274 698 C220 650 207 590 206 520 C205 468 214 418 243 372 C297 292 385 257 500 257Z', v('casco')) +
    p('M279 326 L290 414 M721 326 L710 414 M311 684 L316 728 M689 684 L684 728', 'none', 5) +
    p('M412 266 V292 C420 316 580 316 588 292 V266Z', v('destaque'), 12) + `<ellipse cx="500" cy="264" rx="88" ry="20" fill="${v('destaque')}" stroke="${N}" stroke-width="11"/>`;
  const ANTENA = s => { const X = x => s < 0 ? x : 1000 - x; return `<path d="M${X(465)} 254 L${X(408)} 180" stroke="${N}" stroke-width="37" stroke-linecap="round"/><path d="M${X(464)} 252 L${X(410)} 182" stroke="${v('casco')}" stroke-width="17" stroke-linecap="round"/>` + c(X(388), 155, 28, v('destaque'), 11); };
  const VISOR = `<rect x="248" y="393" width="504" height="300" rx="138" fill="${v('visor')}" stroke="${N}" stroke-width="12"/>`;

  /* braço esquerdo de quem olha, apontando para baixo; o direito é o espelho */
  const OMBRO = p('M306 812 C250 800 200 836 184 900 C178 926 180 940 194 942 C226 930 262 948 284 930 C304 912 306 850 306 812Z', v('casco')) + p('M206 868 C192 886 186 906 184 924 C196 924 208 924 214 920 C224 908 230 896 224 886Z', v('destaque'), 8);
  const BRACO = p('M196 930 C180 966 170 1004 166 1046 C186 1062 218 1066 238 1052 C254 1014 268 986 276 950 C262 930 220 924 196 930Z', v('casco'));
  const JUNTA = c(202, 1062, 42, v('junta'), 12);
  const ANTE = p('M150 1086 C130 1132 114 1176 104 1230 C140 1246 176 1250 212 1240 C224 1190 230 1140 234 1098 C210 1078 176 1072 150 1086Z', v('casco')) + p('M142 1106 C128 1136 118 1164 112 1186 C112 1196 122 1194 126 1186 C134 1160 144 1132 148 1110Z', v('destaque'), 8);
  const PUNHO = p('M100 1222 C136 1214 178 1220 214 1236 L212 1270 C172 1254 134 1250 96 1262Z', v('destaque'));
  /* mãos: origem no punho (0,0), dedos para baixo (+y); polegar do lado do corpo (+x) */
  const dedo = (x, y, a, l, g) => `<g transform="translate(${x} ${y}) rotate(${a})">` + p(`M${-g} 0 C${-g - 2} ${l * .5} ${-g + 2} ${l - g} ${-g + 4} ${l - g * .6} C${-g * .4} ${l + g * .5} ${g * .4} ${l + g * .5} ${g - 4} ${l - g * .6} C${g - 2} ${l - g} ${g + 2} ${l * .5} ${g} 0Z`, v('casco'), 12) + p(`M${-g + 1} ${l * .52} Q0 ${l * .52 + 8} ${g - 1} ${l * .52}`, 'none', 8) + '</g>';
  const PALMA = p('M-50 -6 C-62 30 -60 74 -46 102 C-20 118 24 116 44 98 C58 70 58 26 50 -6 C20 6 -20 6 -50 -6Z', v('casco'), 13);
  const MAOS = {
    solta: dedo(-28, 88, 8, 70, 19) + dedo(6, 94, -6, 66, 19) + PALMA + dedo(40, 40, -34, 78, 18),
    aberta: dedo(-34, 84, 22, 92, 19) + dedo(4, 94, 0, 98, 19) + dedo(36, 82, -22, 88, 18) + PALMA + dedo(44, 34, -66, 82, 18),
    aponta: dedo(-28, 86, 4, 128, 20) + PALMA + p('M-6 72 C-8 116 34 120 34 84Z M28 70 C30 108 60 106 56 74Z', v('casco'), 11) + p('M50 28 C64 52 44 66 14 64 C-10 62 -18 78 0 84 C34 94 66 80 66 44Z', v('casco'), 11),
    queixo: dedo(-22, 88, -14, 64, 19) + dedo(12, 90, -30, 60, 18) + PALMA + dedo(44, 36, -30, 84, 18),
    joia: PALMA + p('M-46 60 C-20 56 20 58 44 60 M-44 82 C-18 78 18 80 42 82', 'none', 8) + dedo(44, 18, -104, 84, 20)
  };

  /* ---------- olhos de LED: cada expressão é um mapa de pontos ---------- */
  const O = {
    feliz: ['.......', '.XXXXX.', 'XX...XX', 'X.....X', '.......', '.......', '.......'],
    normal: ['..XXX..', '.XXXXX.', 'XXXooXX', 'XXXooXX', 'XXXXXXX', '.XXXXX.', '..XXX..'],
    surpreso: ['..XXX..', '.XXXXX.', 'XXoooXX', 'XXoooXX', 'XXoooXX', '.XXXXX.', '..XXX..'],
    apertado: ['.......', '.......', 'XXXXXXX', 'XXXooXX', '.XXXXX.', '.......', '.......'],
    fechado: ['.......', '.......', '.......', 'XXXXXXX', '.......', '.......', '.......'],
    estrela: ['...X...', '...X...', 'XXXXXXX', '.XXXXX.', '..XXX..', '.XX.XX.', '.X...X.'],
    coracao: ['.......', '.XX.XX.', 'XXXXXXX', 'XXXXXXX', '.XXXXX.', '..XXX..', '...X...'],
    engrenagem: ['....XXX....', '.XX.XXX.XX.', '.XXXXXXXXX.', '..XXXXXXX..', 'XXXX...XXXX', 'XXXX...XXXX', 'XXXX...XXXX', '..XXXXXXX..', '.XXXXXXXXX.', '.XX.XXX.XX.', '....XXX....'],
    lupa: ['.XXX...', 'X...X..', 'X...X..', 'X...X..', '.XXXX..', '....XX.', '.....XX'],
    lampada: ['...XXXXX...', '..XXXXXXX..', '.XXX...XXX.', '.XX.....XX.', '.XX.X.X.XX.', '.XXX.X.XXX.', '..XX.X.XX..', '...X.X.X...', '...XXXXX...', '...........', '....XXX....'],
    cadeado: ['..XXX..', '.X...X.', '.X...X.', 'XXXXXXX', 'XXX.XXX', 'XXX.XXX', 'XXXXXXX'],
    duvida: ['.XXXXX.', 'XX...XX', '....XX.', '...XX..', '...X...', '.......', '...X...']
  };
  /* símbolos grandes, no meio do visor */
  const SIMB = ['engrenagem', 'lupa', 'lampada', 'cadeado', 'coracao', 'estrela', 'duvida'];
  /* olho esq, olho dir, altura e giro das sobrancelhas (null = sem) */
  const EXP = {
    feliz: ['feliz', 'feliz', null, null], normal: ['normal', 'normal', [0, 0], [0, 0]],
    surpreso: ['surpreso', 'surpreso', [-16, -6], [-16, 6]], desconfiado: ['apertado', 'normal', [18, 13], [-16, 5]],
    pensativo: ['normal', 'apertado', [-14, -6], [16, -10]], firme: ['apertado', 'apertado', [16, 12], [16, -12]],
    estrela: ['estrela', 'estrela', null, null], coracao: ['coracao', 'coracao', null, null], duvida: ['duvida', 'normal', null, [-14, 5]], fechado: ['fechado', 'fechado', null, null]
  };
  const Q = 15, f = n => (+n).toFixed(2);
  function mapa(n, cx) {
    let s = ''; const m = O[n].length, q = Q * 7 / m; O[n].forEach((l, j) => [...l].forEach((k, i) => { if (k === 'X') s += `M${f(cx + (i - m / 2) * q)} ${f((j - m / 2) * q)}h${f(q + .6)}v${f(q + .6)}h${f(-q - .6)}z`; }));
    return `<path d="${s}" fill="${v('olho')}"/>`;
  }
  const SOB = `<path d="M-46 -7h30v-7h32v7h30v13h-30v-7h-32v7h-30z" fill="${v('olho')}"/>`;

  /* ---------- pose ---------- */
  const BASE = { x: 0, y: 0, giro: 0, cab: 0, cabx: 0, caby: 0, olhx: 0, olhy: 0, voz: 0, pisca: 0, ant: 0, oe: 4, ce: 0, me: 0, od: 4, cd: 0, md: 0, exp: 'normal', simb: '', maoe: 'solta', maod: 'solta' };

  function criar(alvo, op) {
    op = op || {}; const id = 'px' + (++seq), cores = Object.assign({}, CORES, op.cores || {});
    const braco = l => `<g data-p="b${l}">${BRACO}</g><g data-p="s${l}">${OMBRO}</g><g data-p="b2${l}"><g data-p="a${l}">${ANTE}<g data-p="m${l}"></g>${PUNHO}</g>${JUNTA}</g>`;
    alvo.innerHTML = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${op.janela || '-60 60 1120 1060'}" role="img" aria-label="Pixel, o robô do Iaih" style="${Object.entries(cores).map(([k, x]) => `--px-${k}:${x}`).join(';')};display:block;width:100%;height:100%;overflow:${op.solto ? 'visible' : 'hidden'}"><defs><filter id="${id}g" x="-40%" y="-60%" width="180%" height="220%"><feGaussianBlur stdDeviation="9"/></filter><clipPath id="${id}v"><rect x="254" y="399" width="492" height="288" rx="132"/></clipPath></defs>
<g data-p="tudo">${TRONCO}<g data-p="cab"><g data-p="ante">${ANTENA(-1)}</g><g data-p="antd">${ANTENA(1)}</g>${CABECA}${VISOR}<g clip-path="url(#${id}v)"><g data-p="brilho" filter="url(#${id}g)" opacity=".7"></g><g data-p="olhos"></g><path d="M330 420 C300 440 276 474 270 520" fill="none" stroke="#fff" stroke-opacity=".16" stroke-width="12" stroke-linecap="round"/></g></g>
<g data-p="E">${braco('e')}</g><g transform="matrix(-1 0 0 1 1000 0)"><g data-p="D">${braco('d')}</g></g></g></svg>`;
    const $ = {}; alvo.querySelectorAll('[data-p]').forEach(e => $[e.dataset.p] = e);
    const svg = alvo.firstElementChild; let ult = {}, vivoRAF = 0;

    function pose(o) {
      const s = Object.assign({}, BASE, o), e = EXP[s.exp] || EXP.normal;
      $.tudo.setAttribute('transform', `translate(${f(s.x)} ${f(s.y)}) rotate(${f(s.giro)} 500 1240)`);
      $.cab.setAttribute('transform', `translate(${f(s.cabx)} ${f(s.caby)}) rotate(${f(s.cab)} 500 770)`);
      $.ante.setAttribute('transform', `rotate(${f(s.ant)} 465 262)`); $.antd.setAttribute('transform', `rotate(${f(s.ant)} 535 262)`);
      for (const l of ['e', 'd']) {
        const m = s['mao' + l]; if (ult['m' + l] !== m) { $['m' + l].innerHTML = /aberta|aponta|joia/.test(m) ? `<g transform="scale(-1 1)">${MAOS[m]}</g>` : MAOS[m]; ult['m' + l] = m; }
        for (const b of ['b', 'b2']) $[b + l].setAttribute('transform', `rotate(${f(s['o' + l])} 244 884)`);
        $['s' + l].setAttribute('transform', `rotate(${f(s['o' + l] * .22)} 262 880)`);
        $['a' + l].setAttribute('transform', `rotate(${f(s['c' + l])} 202 1062)`);
        $['m' + l].setAttribute('transform', `translate(153 1250) rotate(${f(8 + s['m' + l])})`);
      }
      /* fala só com os olhos: a voz abre, estica e acende o LED */
      const ab = Math.max(.08, 1 - s.pisca) * (1 + .2 * s.voz), lg = 1 + .05 * s.voz + .10 * s.pisca;
      let h = '';
      if (s.simb) h = `<g transform="scale(${f(1.95 * lg)} ${f(1.95 * ab)})">${mapa(s.simb, 0)}</g>`;
      else [[e[0], e[2], -122], [e[1], e[3], 122]].forEach(([n, b, x]) => {
        h += `<g transform="translate(${x} 0) scale(${f(lg * 1.24)} ${f(ab * 1.24)})">${mapa(n, 0)}</g>`;
        if (b) h += `<g transform="translate(${x} ${f(-100 + b[0] - 16 * s.voz + 14 * s.pisca)}) rotate(${b[1]}) scale(1.2)">${SOB}</g>`;
      });
      const g = `<g transform="translate(${f(500 + s.olhx)} ${f((s.simb ? 543 : 566) + s.olhy)})">${h}</g>`;
      $.olhos.innerHTML = g; $.brilho.innerHTML = g; $.brilho.setAttribute('opacity', f(.5 + .5 * s.voz));
      return s;
    }

    /* vida própria: respira, pisca, olha para o cursor (site) */
    const alvoOlhar = { x: 0, y: 0 }, est = { exp: op.exp || 'normal', ate: 0, x: 0, y: 0, prox: 2, gesto: null, g0: 0 };
    let toque = -9; const mover = ev => { toque = performance.now() / 1000; const r = svg.getBoundingClientRect(); alvoOlhar.x = Math.max(-1, Math.min(1, (ev.clientX - r.left - r.width / 2) / (innerWidth * .4))); alvoOlhar.y = Math.max(-1, Math.min(1, (ev.clientY - r.top - r.height * .45) / (innerHeight * .4))); };
    function vivo() {
      if (vivoRAF) return api; const calmo = G.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
      addEventListener('pointermove', mover, { passive: true });
      if (calmo) { pose({ exp: est.exp }); return api; }
      const passo = ms => {
        vivoRAF = requestAnimationFrame(passo); if (document.hidden) return; const t = ms / 1000;
        if (t - toque > 4) { alvoOlhar.x = Math.sin(t * .55) * Math.sin(t * .23) * .9; alvoOlhar.y = Math.sin(t * .41) * .35; } est.x += (alvoOlhar.x - est.x) * .09; est.y += (alvoOlhar.y - est.y) * .09;
        if (t > est.prox + .2) est.prox = t + 2 + Math.random() * 3; const k = t > est.prox ? Math.sin((t - est.prox) / .2 * Math.PI) : 0;
        if (est.ate && t > est.ate) { est.exp = op.exp || 'normal'; est.ate = 0; est.gesto = null; }
        let q = { exp: est.exp, pisca: Math.max(0, k), olhx: est.x * 58, olhy: est.y * 34, cab: est.x * 7 + Math.sin(t * .9) * 1.5, caby: Math.sin(t * 1.8) * 4, ant: Math.sin(t * 2.3) * 4 - est.x * 6, y: Math.sin(t * 1.8) * 3, oe: 5 + Math.sin(t * 1.3) * 2, od: 5 + Math.sin(t * 1.3 + 1) * 2 };
        if (est.gesto === 'acena') { if (!est.g0) est.g0 = t; const r = Math.min(1, (t - est.g0) / .35, est.ate ? Math.max(0, (est.ate - t) / .35) : 1); q.od = 5 + r * 38; q.cd = r * (112 + Math.sin((t - est.g0) * 11) * 16); q.maod = 'aberta'; } else est.g0 = 0;
        pose(q);
      }; vivoRAF = requestAnimationFrame(passo); return api;
    }
    function parar() { cancelAnimationFrame(vivoRAF); vivoRAF = 0; removeEventListener('pointermove', mover); return api; }
    function expressao(n, seg) { est.exp = n; est.ate = seg ? performance.now() / 1000 + seg : 0; if (!vivoRAF) pose({ exp: n }); return api; }
    function acenar() { est.gesto = 'acena'; est.g0 = 0; est.exp = 'feliz'; est.ate = performance.now() / 1000 + 2.2; return api; }

    /* roteiro: lista de {t, d, ...pose}; volume: lista a 30 por segundo de 0 a 1 */
    function tocar(R, t) {
      let s = Object.assign({}, BASE), troca = -9, ex = null;
      R.pose.forEach(k => {
        if (t < k.t) return; const d = k.d || .45, u = Math.min(1, (t - k.t) / d), e = k.salto ? 1 + 2.2 * Math.pow(u - 1, 3) + 1.2 * Math.pow(u - 1, 2) : u * u * (3 - 2 * u);
        for (const n in k) if (n !== 't' && n !== 'd' && n !== 'salto') { if (n === 'simb') { if (k.simb !== s.simb) troca = k.t; s.simb = k.simb; } else if (typeof k[n] === 'number') s[n] += (k[n] - s[n]) * e; else { if (n === 'exp' && k[n] !== ex) { ex = k[n]; troca = k.t; } s[n] = k[n]; } }
      });
      const vo = i => R.volume[Math.max(0, Math.min(R.volume.length - 1, i))] || 0, i = t * 30, a = vo(Math.floor(i)), b = vo(Math.floor(i) + 1);
      s.voz = a + (b - a) * (i % 1);
      let k = 0; (R.piscar || []).concat(troca > 0 ? [troca - .02] : []).forEach(q => { const w = (t - q) / .2; if (w > 0 && w < 1) k = Math.max(k, Math.sin(w * Math.PI)); }); s.pisca = k;
      s.cab += Math.sin(t * 2.1) * 1.6 + s.voz * 1.2; s.caby += Math.sin(t * 2.6) * 3 - s.voz * 7; s.y += Math.sin(t * 2.6) * 3; s.ant += Math.sin(t * 5.2) * 3 + s.voz * 5 - s.cab * .5;
      (R.acena || []).forEach(q => { if (t > q.t && t < q.t + q.d) { const w = Math.min(1, (t - q.t) / .25, (q.t + q.d - t) / .25); s[q.lado === 'e' ? 'ce' : 'cd'] += Math.sin((t - q.t) * 13) * 17 * w; } });
      s.oe += Math.sin(t * 1.9) * 1.6; s.od += Math.sin(t * 1.9 + 1.2) * 1.6;
      return pose(s);
    }
    pose({ exp: est.exp }); const api = { svg, pose, vivo, parar, expressao, acenar, tocar }; return api;
  }
  G.Pixel = { criar, EXPRESSOES: Object.keys(EXP), MAOS: Object.keys(MAOS), SIMBOLOS: SIMB, CORES, MENINA, versao: '0.3' };
})(typeof window !== 'undefined' ? window : globalThis);
