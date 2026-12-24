/* ════════════════════════════════════════════════════════════════════
   MLDEV · a viagem do "m" (24/12/2026)
   O símbolo do logótipo, modelado em Blender em três fitas (ml.glb),
   sai do topo da página e acompanha o scroll no site todo:
   passa por trás dos cartões, some-se, volta noutra secção e muda de forma.
   A tela fica ENTRE o fundo das secções e o conteúdo: por isso o "m" passa
   por trás dos cartões e nunca tapa texto nem botões. Se cruzar texto sem
   fundo, a tela fica quase transparente (LEGIVEL) para se ler bem.
   Coreografia: quadrosInicio() na página inicial, quadrosGerais() nas outras.
   Cada quadro: y = scroll da página; x, v = posição no ecrã (0 = centro, em
   frações da largura e da altura); w = largura do "m" (fração do ecrã);
   rx, ry, rz = rotação; leque = fitas em leque; sep = fitas separadas;
   anc = 1 centra o arco em vez do "m"; o = visibilidade.
   Com "reduzir movimento", poupança de dados ou sem WebGL nada disto corre.
   ════════════════════════════════════════════════════════════════════ */
(function () {
  'use strict';
  var C = window.MLDEV_VIAGEM, doc = document, root = doc.documentElement;
  if (!C) return;
  var $ = function (s, c) { return (c || doc).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || doc).querySelectorAll(s)); };
  var W = 1, H = 1, TAU = Math.PI * 2, LEGIVEL = .15, movel = false;
  var limita = function (v, a, b) { return v < a ? a : v > b ? b : v; };
  var suave = function (t) { return t * t * (3 - 2 * t); };

  /* ── 1. Camadas: fundo das secções (0) < tela do "m" (1) < conteúdo (2) ── */
  function camadas() {
    $$('main > *').forEach(function (s) {
      var cs = getComputedStyle(s);
      if (cs.isolation === 'isolate') s.style.isolation = 'auto';
      if (cs.zIndex !== 'auto') s.style.zIndex = 'auto';
      $$(':scope > *', s).forEach(function (f) {
        if (f.tagName === 'DIALOG' || f.classList.contains('v-vh')) return;
        var c = getComputedStyle(f), z = parseInt(c.zIndex, 10);
        if (c.position === 'static') f.style.position = 'relative';
        if (z < 0) f.style.zIndex = '0'; else if (isNaN(z) || z < 2) f.style.zIndex = '2';
      });
    });
  }

  /* ── 2. Modelo e luzes ── */
  function leGlb(buf, THREE) {
    var dv = new DataView(buf), n = dv.getUint32(12, true), j = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 20, n))), base = 28 + n;
    var le = function (i) {
      var a = j.accessors[i], b = j.bufferViews[a.bufferView], por = { SCALAR: 1, VEC2: 2, VEC3: 3 }[a.type], de = base + (b.byteOffset || 0) + (a.byteOffset || 0);
      return new THREE.BufferAttribute(a.componentType === 5123 ? new Uint16Array(buf.slice(de, de + a.count * por * 2)) : new Float32Array(buf.slice(de, de + a.count * por * 4)), por);
    };
    var g = {};
    j.nodes.forEach(function (no) {
      var p = j.meshes[no.mesh].primitives[0], geo = new THREE.BufferGeometry();
      geo.setAttribute('position', le(p.attributes.POSITION)); geo.setAttribute('normal', le(p.attributes.NORMAL)); geo.setAttribute('uv', le(p.attributes.TEXCOORD_0)); geo.setIndex(le(p.indices));
      g[no.name] = geo;
    });
    return ['fita_esquerda', 'fita_meio', 'fita_direita'].map(function (k) { return g[k]; });
  }
  /* Estúdio de luz: painéis nas cores do logótipo, só para os reflexos */
  function estudio(THREE, renderer) {
    var s = new THREE.Scene(), painel = function (cor, forca, x, y, z, l, a) {
      var g = new THREE.BufferGeometry(); l /= 2; a /= 2;
      g.setAttribute('position', new THREE.BufferAttribute(new Float32Array([-l, -a, 0, l, -a, 0, l, a, 0, -l, a, 0]), 3)); g.setIndex([0, 1, 2, 0, 2, 3]);
      var m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: new THREE.Color(cor).multiplyScalar(forca), side: 2 }));
      m.position.set(x, y, z); m.lookAt(0, 0, 0); s.add(m);
    };
    s.background = new THREE.Color(0x0a1230);
    painel(0xffffff, 9, -2, 6, 4, 6, 1.6);
    painel(0xffffff, 5, 5, 4, -5, 5, 1.2);
    painel(0x64e9ff, 6, 7, 0, 3, 1.4, 7);
    painel(0x2262ec, 7, -7, -1, 2, 1.6, 7);
    painel(0x56cbfb, 3, 0, -6, 4, 7, 1.4);
    painel(0x103ce7, 5, 0, 0, -8, 9, 4);
    var p = new THREE.PMREMGenerator(renderer), t = p.fromScene(s, .03).texture; p.dispose(); return t;
  }

  /* ── 3. Motor ── */
  var M = null; /* { renderer, cena, cam, raiz, inclina, gira, fitas, tela } */
  function monta(THREE, buf, img) {
    var tela = doc.createElement('canvas'); tela.className = 'v-viagem'; tela.setAttribute('aria-hidden', 'true');
    var renderer = new THREE.WebGLRenderer({ canvas: tela, antialias: true, alpha: true, powerPreference: 'high-performance' });
    renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.toneMapping = THREE.NoToneMapping; renderer.setClearColor(0, 0);
    var cena = new THREE.Scene(), cam = new THREE.PerspectiveCamera(28, 1, .5, 80);
    cam.position.z = 5 / Math.tan(14 * Math.PI / 180);
    cena.environment = estudio(THREE, renderer);
    var tex = new THREE.CanvasTexture(img); tex.colorSpace = THREE.SRGBColorSpace; tex.flipY = false; tex.anisotropy = Math.min(8, renderer.capabilities.getMaxAnisotropy()); tex.needsUpdate = true;
    var mat = new THREE.MeshPhysicalMaterial({ map: tex, emissive: 0xffffff, emissiveMap: tex, emissiveIntensity: .5, metalness: .18, roughness: .24, clearcoat: 1, clearcoatRoughness: .07, envMapIntensity: 1.05 });
    var raiz = new THREE.Group(), inclina = new THREE.Group(), gira = new THREE.Group(), fitas = [];
    cena.add(raiz); raiz.add(inclina); inclina.add(gira);
    leGlb(buf, THREE).forEach(function (g) {
      g.computeBoundingBox(); var c = g.boundingBox.getCenter(new THREE.Vector3()); g.translate(-c.x, -c.y, -c.z);
      var leque = new THREE.Group(), m = new THREE.Mesh(g, mat); m.position.copy(c); leque.add(m); gira.add(leque); fitas.push({ leque: leque, m: m, c: c });
    });
    M = { THREE: THREE, renderer: renderer, cena: cena, cam: cam, raiz: raiz, inclina: inclina, gira: gira, fitas: fitas, tela: tela, mat: mat };
    doc.body.appendChild(tela);
  }
  /* Para onde vai cada fita quando o "m" se desmonta */
  var LONGE = [{ x: -1.15, y: .55, z: .9, rx: .5, ry: -1.1, rz: .55 }, { x: .1, y: -.75, z: -1.1, rx: -.7, ry: .9, rz: -.35 }, { x: 1.2, y: .5, z: .5, rx: .35, ry: 1.3, rz: -.6 }];
  var ARCO = { x: .315, y: .16 }; /* centro do segundo arco, por onde se passa */
  function aplica(e, extra) {
    var upp = 10 / H, esc = e.w * W * upp / 2.684;
    M.raiz.position.set(e.x * W * upp, -e.v * H * upp, 0);
    M.raiz.scale.set(esc, esc, esc);
    M.inclina.rotation.set(e.rx + extra.my, extra.mx, e.rz);
    M.gira.rotation.y = e.ry;
    M.gira.position.set(-ARCO.x * e.anc, -ARCO.y * e.anc, 0);
    M.fitas.forEach(function (f, i) {
      var l = LONGE[i], s = e.sep;
      f.leque.rotation.y = (i - 1) * (e.leque + extra.leque);
      f.m.position.set(f.c.x + l.x * s, f.c.y + l.y * s + extra.boia[i] * s, f.c.z + l.z * s);
      f.m.rotation.set(l.rx * s, l.ry * s, l.rz * s);
      f.m.scale.z = extra.fundo;
    });
  }
  function tamanho() {
    W = root.clientWidth; H = window.innerHeight; movel = W < 861;
    if (!M) return;
    M.renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, movel ? 2 : 1.6)); M.renderer.setSize(W, H, false);
    M.cam.aspect = W / H; M.cam.updateProjectionMatrix();
  }

  /* ── 4. Coreografia ── */
  var P = ['x', 'v', 'w', 'rx', 'ry', 'rz', 'leque', 'sep', 'anc', 'prof', 'o', 'frente'];
  var PADRAO = { x: 0, v: 0, w: .3, rx: .12, ry: 0, rz: 0, leque: 0, sep: 0, anc: 0, prof: 1, o: 1, frente: 0 };
  var quadros = [];
  function r(el) { /* posição no documento */
    if (typeof el === 'string') el = $(el);
    if (!el) return null;
    var b = el.getBoundingClientRect(), y = window.scrollY;
    return { t: b.top + y, l: b.left, r: b.right, b: b.bottom + y, w: b.width, h: b.height, cx: b.left + b.width / 2, cy: b.top + y + b.height / 2 };
  }
  /* Largura do texto a sério (um título em bloco ocupa a linha toda) */
  function rTexto(el) {
    if (!el) return null;
    var f = doc.createRange(), w = doc.createTreeWalker(el, NodeFilter.SHOW_TEXT), n, l = 1e9, d = -1e9, c = r(el);
    while ((n = w.nextNode())) {
      if (!n.nodeValue.trim()) continue;
      f.selectNodeContents(n); Array.prototype.forEach.call(f.getClientRects(), function (b) { if (b.width > 2) { l = Math.min(l, b.left); d = Math.max(d, b.right); } });
    }
    if (d > l) { c.l = l; c.r = d; c.w = d - l; c.cx = (l + d) / 2; }
    return c;
  }
  var fx = function (px) { return (px - W / 2) / W; }; /* px do ecrã → fração a partir do centro */
  /* O "m" lê-se de frente: a rotação abranda de frente e passa depressa pelas costas. ry dos quadros = ângulo que se vê */
  var COSTAS = .82, mostraRy = function (a) { return a - COSTAS * Math.sin(a); };
  function dentroRy(v) { var a = v, i; for (i = 0; i < 40; i++) a = v + COSTAS * Math.sin(a); return a; }
  function lista() {
    var q = [];
    q.junta = function (y, o) { var k = {}; P.forEach(function (p) { k[p] = o[p] === undefined ? PADRAO[p] : o[p]; }); k.ry = dentroRy(k.ry); k.lin = !!o.lin; k.y = y; q.push(k); return k; };
    return q;
  }
  /* Ao lado de um título, no maior espaço livre; se não couber (telemóvel), por cima dele. dv = desvio na altura */
  function aoLado(t, larg, prefere, sec) {
    var fimDir = W;
    if (sec) $$('p, a, li, table', sec).forEach(function (o) { var b = r(o); if (b.w && b.l > t.r && b.t < t.b + 60 && b.b > t.t - 60) fimDir = Math.min(fimDir, b.l); });
    var esq = t.l, dir = fimDir - t.r, lado = prefere || (dir >= esq ? 1 : -1), livre = lado > 0 ? dir : esq;
    if (livre > W * .24 && !movel) { var w = Math.min(larg, livre / W * .74); return { x: lado > 0 ? fx(t.r + livre / 2) : fx(livre / 2), w: w, dv: 0, lado: lado }; }
    var w2 = movel ? .4 : Math.min(larg, .2);
    return { x: lado * (movel ? .2 : .3), w: w2, dv: -(t.h / 2 + .33 * w2 * W + 16) / H, lado: lado };
  }

  function quadrosInicio() {
    var q = lista(), S, T, a, i;
    /* Topo: no sítio do logótipo. Depois vai ao centro, cresce e passa-se por dentro do arco */
    var h = r('[data-v-logo3d]'), pas = r('.v-passagem');
    var topo = { x: fx(h.cx), v: (h.cy - H / 2) / H, w: h.w * .74 / W, rx: .18, ry: -.52, rz: .04 };
    q.junta(0, topo);
    var arco = (movel ? .74 : .31) / .188, y0 = pas.t;
    q.junta(y0 - .1 * H, { x: movel ? .02 : topo.x * .8, v: movel ? .22 : -.01, w: movel ? .86 : topo.w * 1.14, rx: .12, ry: -.22, prof: 1.5 }); /* espera que o texto do topo saia */
    q.junta(y0 + .32 * H, { x: 0, v: 0, w: arco, rx: 0, ry: 0, anc: 1, prof: 2.6 });
    q.junta(y0 + .74 * H, { x: 0, v: 0, w: arco * 1.14, rx: 0, ry: 0, anc: 1, prof: 2.6 });
    q.junta(y0 + 1.18 * H, { x: 0, v: 0, w: arco * 6.5, rx: 0, ry: 0, anc: 1, prof: 1 });
    q.junta(y0 + 1.25 * H, { x: 0, v: 0, w: arco * 7.5, rx: 0, ry: 0, anc: 1, o: 0 });
    /* Serviços: volta em peças, monta-se entre o título e o texto e some-se por trás dos cartões */
    S = r('.v-cartoes'); T = rTexto($('#servicos-titulo')); var tx = r('.v-servicos-sec .v-cabeca__texto');
    var meio = !movel && tx.l - T.r > W * .16 ? { x: fx((T.r + tx.l) / 2), w: Math.min(.22, (tx.l - T.r) / W * .8) } : aoLado(T, .2, 1, $('.v-servicos-sec'));
    meio.dv = meio.dv || 0;
    q.junta(T.cy - 1.12 * H, { x: meio.x + .12, v: .75, w: meio.w * .8, ry: -TAU * .8, rx: .5, sep: 1, o: 0 });
    q.junta(T.cy - .98 * H, { x: meio.x + .1, v: .62, w: meio.w * .85, ry: -TAU * .7, rx: .45, sep: .9 });
    q.junta(T.cy - .52 * H, { x: meio.x, v: meio.dv, w: meio.w, ry: -.45 });
    q.junta(T.cy - .28 * H, { x: meio.x, v: meio.dv, w: meio.w, ry: -.2 });
    q.junta(S.t + .1 * H, { x: -.05, v: .02, w: .3, ry: 1.6, leque: .5 });
    q.junta(S.b - .95 * H, { x: .3, v: .1, w: movel ? .5 : .2, ry: TAU * .6, leque: .3 });
    /* Clientes e apps: aparece à direita dos títulos e cresce por trás da parede de ecrãs */
    if ($('#clientes-titulo')) { T = rTexto($('#clientes-titulo')); a = aoLado(T, .17, 1); q.junta(T.cy - .5 * H, { x: a.x + (movel ? 0 : .06), v: a.dv, w: a.w, ry: TAU - .5 }); }
    if ($('#apps-titulo')) {
      T = rTexto($('#apps-titulo')); a = aoLado(T, .3, 1);
      q.junta(T.cy - .55 * H, { x: a.x, v: a.dv, w: a.w, ry: TAU - .35, rx: .16 });
      S = r('.v-apps__palco');
      q.junta(S.t + .05 * H, { x: 0, v: 0, w: movel ? 1.1 : .66, ry: TAU * 1.5, leque: .7 });
      q.junta(S.b - 1 * H, { x: 0, v: 0, w: movel ? 1.3 : .8, ry: TAU * 2, leque: 0 });
      q.junta(S.b - .35 * H, { x: movel ? .42 : .1, v: .02, w: movel ? .5 : .2, ry: TAU * 2 + .5 });
    }
    /* Do pedido ao sistema a funcionar: o "m" chega em peças e monta-se passo a passo, por trás dos ecrãs */
    var hist = $('[data-v-historia-fixo]');
    if (hist) {
      var espaco = hist.parentNode.classList.contains('pin-spacer') ? hist.parentNode : hist, F = r(espaco), dur = H * (W > 1080 ? 3.4 : 3.8), fb = hist.getBoundingClientRect(), ini = F.t;
      if (window.ScrollTrigger) window.ScrollTrigger.getAll().forEach(function (x) { if (x.pin === hist) { ini = x.start; dur = x.end - x.start; } });
      q.junta(ini - 1.75 * H, { x: 0, v: -.2, w: movel ? .9 : .46, ry: TAU * 2 + .4, sep: .1 });
      q.junta(ini - .8 * H, { x: 0, v: -.22, w: movel ? .8 : .4, ry: TAU * 3 - .5, sep: .6, leque: .3 });
      var sep = [.95, .42, .26, 0], larg = movel ? [.66, .8, 1.05, 1.02] : [.27, .32, .47, .33], giro = [TAU * 3 - .2, TAU * 3 - .1, TAU * 3 + .15, TAU * 4 - .3];
      for (i = 0; i < 4; i++) {
        var e = $('.v-cena--' + i + ' .v-portatil, .v-cena--' + i + ' > .v-iphone', hist); if (!e) continue;
        var eb = e.getBoundingClientRect(), cx = fx(eb.left + eb.width / 2), cv = (eb.top - fb.top + eb.height / 2 - H / 2) / H; if (!movel) cx += [0, .025, 0, -.02][i];
        if (i === 3 && !movel) { /* se não couber entre o texto e os prazos, fica completo por cima dos prazos */
          var tt = rTexto($('[data-v-passo="3"] .v-passo__titulo', hist)), kp = $('.v-kpis', hist), kb = kp && kp.getBoundingClientRect();
          if (kb && kb.width && (eb.width > W * .19 || kb.left - tt.r < W * .36)) { var cimo = kb.top - fb.top; larg[3] = Math.min(.22, (cimo - 70) * .86 / .66 / W); cx = fx(kb.left + larg[3] * W * .5); cv = ((70 + cimo) / 2 - H / 2) / H; }
        }
        if (i === 3 && movel) { /* completo, no espaço entre o texto e o ecrã */
          var tp = $('[data-v-passo="3"] > p', hist).getBoundingClientRect(), y1 = tp.bottom - fb.top, y2 = eb.top - fb.top;
          if (y2 - y1 > 70) { cx = 0; cv = ((y1 + y2) / 2 - H / 2) / H; larg[3] = Math.min(.62, (y2 - y1) * .82 / .66 / W); }
        }
        q.junta(ini + dur * Math.max(0, i + .05) / 4, { x: cx, v: cv, w: larg[i], sep: sep[i], ry: giro[i], rx: .14 });
        q.junta(ini + dur * (i + (i === 3 ? .97 : .5)) / 4, { x: cx, v: cv, w: larg[i] * 1.04, sep: sep[i] * .92, ry: giro[i] + .22, rx: .1 });
      }
    }
    /* Websites: sai por baixo da imagem grande, ao lado do título, e volta a sumir-se por trás das filas */
    if ($('#sites-titulo')) {
      T = rTexto($('#sites-titulo')); a = aoLado(T, .24, 1); S = r('.v-sites__filas');
      q.junta(T.cy - .95 * H, { x: a.x, v: .05, w: a.w, ry: TAU * 4.4, leque: .5 });
      q.junta(T.cy - .5 * H, { x: a.x, v: a.dv, w: a.w, ry: TAU * 5 - .45 });
      q.junta(S.cy - .5 * H, { x: -.1, v: 0, w: movel ? .6 : .3, ry: TAU * 5.5, leque: .4 });
    }
    /* Comparação: desarrumado do lado da empresa típica, montado do lado da MLDEV */
    S = r('.v-versus'); var col = r('.v-versus__colunas');
    if (S && S.h > H * 2) {
      var margem = col.l, dv = S.h - H, xe = margem > W * .12 ? fx(margem * .5) : fx(margem), lw = Math.min(.2, Math.max(.13, margem / W * .92));
      var vv = 0;
      if (margem <= W * .12) { var tv = r('#versus-titulo'), fv = r('.v-versus__fixo'); xe = -.34; lw = .13; vv = (tv.cy - fv.t - H / 2) / H; }
      q.junta(S.t - .1 * H, { x: xe + .015, v: vv + .02, w: lw * .8, sep: .5, ry: TAU * 6 - .6, rx: .3 });
      q.junta(S.t + dv * .3, { x: xe + .015, v: vv, w: lw * .8, sep: .42, ry: TAU * 6 + .3, rx: .1 });
      q.junta(S.t + dv * .48, { x: 0, v: -.08, w: lw * 1.2, sep: .35, ry: TAU * 6.5 });
      q.junta(S.t + dv * .64, { x: -xe, v: vv, w: lw, ry: TAU * 7 - .4 });
      q.junta(S.t + dv * .97, { x: -xe, v: vv, w: lw, ry: TAU * 7 + .3 });
    } else if (S) { T = rTexto($('#versus-titulo')); a = aoLado(T, .2, 1); q.junta(T.cy - .5 * H, { x: a.x, v: a.dv, w: a.w, ry: TAU * 7 - .4 }); q.junta(S.b - .9 * H, { x: -.1, v: .1, w: .6, ry: TAU * 7.5 }); }
    /* Globo: o "m" anda à volta dele, umas vezes à frente e outras por trás */
    S = r('.v-equipa');
    if (S && S.h > H * 2) {
      var de = S.h - H, raio = movel ? .4 : Math.min(.37, .62 * H / W), n = 12, pb = movel ? .2 : .09;
      q.junta(S.t + de * .3, { x: -.62, v: -.06, w: pb, ry: TAU * 8 - .5, o: 0 }); /* só depois de o globo mostrar Portugal de perto */
      for (i = 0; i <= n; i++) {
        var ang = Math.PI * (1 + i * .25), perto = (1 - Math.sin(ang)) / 2; /* 1 = à frente do globo */
        q.junta(S.t + de * (.372 + i * .0155), { x: Math.cos(ang) * raio, v: (perto - .5) * .36, w: pb * (.7 + perto * .8), ry: TAU * 8 + Math.cos(ang) * .75, rx: .16, rz: -.1, frente: perto > .5 ? 1 : 0, lin: true });
      }
      q.junta(S.t + de * .6, { x: .64, v: -.1, w: pb, ry: TAU * 8 + .6, o: 0 });
      q.junta(S.t + de * .97, { x: -.5, v: .3, w: .2, ry: TAU * 9, o: 0 });
    }
    /* Quem constrói e testemunhos: atravessa por trás das fotografias e dos cartões */
    S = r('.v-fundadores');
    if (S) { q.junta(S.t - .3 * H, { x: -.36, v: .1, w: movel ? .5 : .2, ry: TAU * 9 + .5 }); q.junta(S.cy - .52 * H, { x: -.03, v: 0, w: movel ? 1 : .36, ry: TAU * 10 - .3 }); q.junta(S.b - .7 * H, { x: .36, v: 0, w: movel ? .5 : .2, ry: TAU * 11 - .5 }); }
    S = r('.v-opinioes');
    if (S) q.junta(S.cy - .45 * H, { x: -.1, v: .1, w: movel ? .8 : .34, ry: TAU * 11.6, leque: .6 });
    fecho(q, TAU * 12);
    return q;
  }

  /* Fim da página: fica de frente, atrás do vidro do formulário, e sobe com ele */
  function fecho(q, volta) {
    var z = r('.v-contacto .v-form') || r('.v-contactos__form'), s = r('.v-contacto');
    if (!z || !s) return;
    var w = Math.min(movel ? 1.5 : .72, 1350 / W), fim = doc.documentElement.scrollHeight - H, cm = z.t + (movel ? .5 * z.h : .33 * w * W + 24);
    var em = function (y) { return (cm - y - H / 2) / H; }, y1 = Math.min(s.t - .1 * H, fim - 60);
    q.junta(s.t - .8 * H, { x: 0, v: .75, w: w * .45, ry: volta - 1.9, sep: .6, leque: .5, o: 0 });
    q.junta(y1, { x: 0, v: em(y1), w: w, ry: volta - .25, rx: .04, o: .62, lin: true });
    q.junta(fim, { x: 0, v: em(fim), w: w, ry: volta + .1, rx: .04, o: .55 });
  }

  function quadrosGerais() {
    var q = lista(), cab = $('.v-cab, .v-caso, .v-erro'), volta = 0, lado = 1;
    var grande = $('[data-v-logo3d]'), palco = cab && $('.v-cab__palco', cab), t = cab && rTexto($('h1', cab)), a, c = cab && r(cab);
    if (grande) { var g = r(grande); q.junta(0, { x: fx(g.cx), v: (g.cy - H / 2) / H, w: Math.min(.44, g.w * .8 / W), rx: .18, ry: -.52, rz: .04 }); }
    else if (palco) { var p = r(palco); q.junta(0, { x: fx(p.cx), v: (p.cy - H / 2) / H - (movel ? 0 : .02), w: p.w / W * 1.12, rx: .1, ry: -.35 }); }
    else if (t) { a = aoLado(t, .34, 1); q.junta(0, { x: movel ? .3 : a.x, v: movel ? (t.t - 38 - H / 2) / H : (t.cy - H / 2) / H + .07, w: movel ? .3 : a.w * .94, rx: .16, ry: -.5, rz: .04 }); }
    if (c) q.junta(c.b - .45 * H, { x: .1, v: -.05, w: movel ? .7 : .3, ry: TAU * .5, leque: .6 });
    $$('main > .v-sec, main > nav.v-sec, main > .v-numeros').forEach(function (s) {
      var h2 = $('h2:not(.v-vh), h1', s), S = r(s); if (!S.h) return;
      volta += 1; var base = volta * TAU;
      var coluna = W > 1080 && ($('.v-passos__cabeca, .v-faq__cabeca', s) || (s.classList.contains('v-intro') && h2));
      if (coluna) { /* título à esquerda e conteúdo à direita: fica por baixo do título, a dar uma volta enquanto se lê */
        var K = r(coluna), cw = Math.min(.21, K.w * .66 / W), preso = coluna !== h2, y0 = preso ? S.t + parseFloat(getComputedStyle(s).paddingTop) - 120 : K.cy - .45 * H;
        var vc = ((preso ? 120 + K.h : .45 * H + K.h / 2) + 44 + cw * W * .33 - H / 2) / H, y9 = Math.max(y0 + 60, preso ? S.b - 1.02 * H : y0 + .35 * H), xc = fx(K.l + cw * W * .52);
        q.junta(y0, { x: xc, v: vc, w: cw, ry: base - .4, rx: .14 });
        q.junta(y9, { x: xc, v: preso ? vc : vc - .3, w: cw, ry: preso ? base + TAU - .4 : base + .2, rx: .14, lin: false });
        if (preso) volta += 1; lado = 1; return;
      }
      if (h2 && !s.classList.contains('v-numeros')) {
        var T = rTexto(h2), centro = Math.abs(T.cx - W / 2) < W * .06; a = aoLado(T, .24, centro ? lado : 0, s); lado = -a.lado;
        q.junta(T.cy - .52 * H, { x: a.x, v: a.dv, w: a.w, ry: base - .45 * a.lado, rx: .14 });
        q.junta(T.cy - .3 * H, { x: a.x, v: a.dv + .02, w: a.w, ry: base - .15 * a.lado, rx: .1 });
      } else { q.junta(S.t - .3 * H, { x: .3 * lado, v: .1, w: movel ? .5 : .18, ry: base }); }
      if (S.h > H * .9) q.junta(S.t + S.h * .62 - .5 * H, { x: -.12 * lado, v: 0, w: movel ? .7 : .32, ry: base + Math.PI, leque: .6 });
    });
    fecho(q, (volta + 1) * TAU);
    if (q.length < 2) q.junta(doc.documentElement.scrollHeight, q[0] || PADRAO);
    return q;
  }

  function alvoEm(y) {
    var n = quadros.length, i, a, b, t, o = {};
    if (y <= quadros[0].y) return quadros[0];
    if (y >= quadros[n - 1].y) return quadros[n - 1];
    for (i = 1; i < n; i++) if (y < quadros[i].y) break;
    a = quadros[i - 1]; b = quadros[i]; t = limita((y - a.y) / Math.max(1, b.y - a.y), 0, 1); if (!a.lin) t = suave(t);
    P.forEach(function (p) { o[p] = p === 'w' ? Math.exp(Math.log(a.w) + (Math.log(b.w) - Math.log(a.w)) * t) : p === 'frente' ? (t < .5 ? a.frente : b.frente) : a[p] + (b[p] - a[p]) * t; });
    return o;
  }

  /* ── 5. Legibilidade: textos que não têm fundo próprio ── */
  var textos = [], perto = new Set(), vigia = null;
  var nTextos = -1;
  function juntaTextos() {
    var nos = $('main').getElementsByTagName('*').length;
    if (Math.abs(nos - nTextos) < 30 && textos.every(function (e) { return e.isConnected; })) { perto.forEach(larguraTexto); return; }
    nTextos = nos;
    if (vigia) vigia.disconnect(); perto.clear(); textos = [];
    var w = doc.createTreeWalker($('main'), NodeFilter.SHOW_TEXT), n, vistos = new Set();
    while ((n = w.nextNode())) {
      if (!n.nodeValue.trim()) continue;
      var e = n.parentElement; e = e.closest('[data-v-linhas], [data-v-acende]') || e; if (vistos.has(e)) continue; vistos.add(e);
      if (e.closest('script, style, dialog, .v-vh, .v-passagem, .v-form, .v-sites__legenda')) continue;
      var opaco = false, x = e;
      while (x && x.parentElement && x.parentElement.id !== 'conteudo') {
        var cs = getComputedStyle(x), m = cs.backgroundColor.match(/[\d.]+/g) || [], al = m.length > 3 ? +m[3] : (m.length === 3 ? 1 : 0);
        if ((al >= .75 || (/gradient|url/.test(cs.backgroundImage) && cs.backgroundClip !== 'text' && x !== e))) { opaco = true; break; }
        x = x.parentElement;
      }
      if (!opaco) textos.push(e);
    }
    $$('.v-clientes .v-desfile img').forEach(function (i) { textos.push(i); });
    vigia = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { perto.add(e.target); larguraTexto(e.target); } else perto.delete(e.target); }); });
    textos.forEach(function (e) { vigia.observe(e); });
  }
  function larguraTexto(e) { if (e.tagName === 'IMG') return; var c = rTexto(e), l = e.getBoundingClientRect().left; e._ml = [c.l - l, c.r - l]; }
  function cruzaTexto(e) {
    var lm = e.w * W * (.5 + e.sep * .35), am = e.w * W * .32 * (1 + e.sep * .4), cx = W / 2 + e.x * W, cy = H / 2 + e.v * H, soma = 0;
    var L = cx - lm * .94, R = cx + lm * .94, T = cy - am * .95, B = cy + am * .95, area = Math.min(W * H, 4 * lm * am) * .035;
    perto.forEach(function (el) {
      var b = el.getBoundingClientRect(), m = el._ml || [0, b.width], x = Math.min(R, b.left + m[1]) - Math.max(L, b.left + m[0]), y = Math.min(B, b.bottom) - Math.max(T, b.top);
      if (x > 4 && y > 4 && (!el.checkVisibility || el.checkVisibility({ opacityProperty: true, visibilityProperty: true }))) soma += x * y / Math.min(area, (m[1] - m[0]) * b.height * .25);
    });
    return limita(soma, 0, 1);
  }

  /* ── 6. Ciclo ── */
  var atual = null, antes = 0, yAnt = 0, vel = 0, mx = 0, my = 0, mxA = 0, myA = 0, leg = 1, legAlvo = 1, tLeg = 0, entrou = 0, limpa = true, frase = null, pas = null, acao = 0, par = false;
  function passo(t) {
    requestAnimationFrame(passo);
    if (doc.hidden || !quadros.length) { antes = t; return; }
    if (window.scrollY !== yAnt) acao = t; else if (entrou === 1 && t - acao > 2500 && (par = !par)) return; /* em repouso, metade dos fotogramas */
    var dt = limita((t - antes) / 1000, .001, .05), y = window.scrollY; antes = t;
    var a = alvoEm(y), k = 1 - Math.exp(-dt * 8), i;
    if (!atual) { atual = {}; P.forEach(function (p) { atual[p] = a[p]; }); yAnt = y; }
    if (Math.abs(y - yAnt) > H * 2.5) P.forEach(function (p) { if (p !== 'ry') atual[p] = a[p]; }); /* salto (âncora): não atravessa a página toda */
    P.forEach(function (p) { atual[p] = p === 'frente' ? a[p] : p === 'w' ? atual.w * Math.pow(a.w / atual.w, k) : atual[p] + (a[p] - atual[p]) * k; });
    vel += (((y - yAnt) / dt / H) - vel) * (1 - Math.exp(-dt * 6)); yAnt = y;
    mxA += (mx - mxA) * (1 - Math.exp(-dt * 4)); myA += (my - myA) * (1 - Math.exp(-dt * 4));
    if (!root.classList.contains('pl')) entrou = Math.min(1, entrou + dt / 1.7);
    var ent = 1 - Math.pow(1 - entrou, 4), s = t / 1000;
    if (t - tLeg > 110) { tLeg = t; legAlvo = 1 + (LEGIVEL - 1) * cruzaTexto(atual); }
    leg += (legAlvo - leg) * (1 - Math.exp(-dt * 9));
    if (frase) { var f = (y - pas.t) / H, fo = f < .6 ? limita((f - .2) / .16, 0, 1) : limita((.98 - f) / .16, 0, 1); frase.style.opacity = fo.toFixed(3); frase.style.transform = 'scale(' + (.9 + limita(f, 0, 1.2) * .2).toFixed(4) + ')'; }
    var op = atual.o * leg * ent, meia = atual.w * W * (.6 + atual.sep * .5), fora = Math.abs(atual.x) * W - W / 2 > meia || Math.abs(atual.v) * H - H / 2 > meia;
    if (op < .012 || fora) { if (!limpa) { M.renderer.clear(); M.tela.style.opacity = 0; limpa = true; } return; }
    limpa = false;
    var e = {}; P.forEach(function (p) { e[p] = atual[p]; });
    e.sep = atual.sep + (1 - ent) * 1.3; e.ry = mostraRy(atual.ry); e.ry += Math.sin(s * .6) * .07 - (1 - ent) * 2.4;
    var calma = 1 - atual.anc; /* dentro do arco não abana */
    aplica(e, { mx: mxA * .34 * calma, my: myA * .2 * calma + Math.sin(s * .5) * .03 * calma, leque: limita(vel * .11, -.7, .7) * calma, fundo: atual.prof + Math.min(2.6, Math.abs(vel) * .32) * calma, boia: [Math.sin(s * .9) * .06, Math.sin(s * .8 + 2) * .06, Math.sin(s + 4) * .06] });
    M.tela.style.opacity = op.toFixed(3); M.tela.style.zIndex = atual.frente > .5 ? 3 : 1;
    M.renderer.render(M.cena, M.cam);
  }
  function mede() {
    if (!M) return;
    var larg = M.tela.clientWidth, alt = M.tela.clientHeight;
    if (larg !== W || Math.abs(alt - H) > 1) { W = larg; H = alt; movel = W < 861; M.renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, movel ? 2 : 1.6)); M.renderer.setSize(W, H, false); M.cam.aspect = W / H; M.cam.updateProjectionMatrix(); }
    pas = r('.v-passagem'); frase = $('.v-passagem__frase');
    quadros = ($('.v-passagem') ? quadrosInicio() : quadrosGerais()).sort(function (a, b) { return a.y - b.y; });
    juntaTextos();
  }

  /* ── 7. Arranque ── */
  function desiste() { root.classList.remove('viagem', 'viagem-on'); if (window.ScrollTrigger) window.ScrollTrigger.refresh(); }
  if (!root.classList.contains('viagem')) return; /* a classe é posta no <head> só quando há WebGL e movimento */
  camadas();
  if (!window.mldevQuando3d) { desiste(); return; }
  var modelo = fetch(C.modelo).then(function (x) { if (!x.ok) throw 0; return x.arrayBuffer(); });
  var cor = new Image(); cor.crossOrigin = 'anonymous'; cor.src = C.cor;
  window.mldevQuando3d(function () {
    Promise.all([modelo, cor.decode()]).then(function (d) {
      if (!root.classList.contains('viagem')) return; /* o v3.js já tinha desistido de esperar */
      monta(window.MLDEV_VENDOR3D.THREE, d[0], cor); W = 0; mede();
      M.renderer.compile(M.cena, M.cam); aplica(quadros[0], { mx: 0, my: 0, leque: 0, fundo: 1, boia: [0, 0, 0] }); M.renderer.render(M.cena, M.cam);
      root.classList.add('viagem-on');
      var tr; window.addEventListener('resize', function () { if (M.tela.clientWidth === W && Math.abs(M.tela.clientHeight - H) < 2) return; clearTimeout(tr); tr = setTimeout(mede, 220); });
      if (window.ScrollTrigger) window.ScrollTrigger.addEventListener('refresh', function () { clearTimeout(tr); tr = setTimeout(mede, 60); });
      /* Conteúdo que muda de altura (perguntas que abrem, filtros dos projetos) */
      var altM = $('main').offsetHeight;
      if (window.ResizeObserver) new ResizeObserver(function () { var h = $('main').offsetHeight; if (Math.abs(h - altM) > 40) { altM = h; clearTimeout(tr); tr = setTimeout(mede, 350); } }).observe($('main'));
      if (window.matchMedia('(hover: hover)').matches) window.addEventListener('pointermove', function (e) { mx = e.clientX / W - .5; my = e.clientY / H - .5; acao = performance.now(); }, { passive: true });
      requestAnimationFrame(passo);
    }).catch(desiste);
  });
  window.MLDEVViagem = { quadros: function () { return quadros; }, atual: function () { return atual; }, leg: function () { return leg; }, mede: mede };
})();
