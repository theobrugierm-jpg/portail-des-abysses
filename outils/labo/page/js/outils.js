// Petites fonctions partagées : fabriquer des éléments, lire et peindre des pixels, convertir des couleurs.
// Un sprite en mémoire = { l, h, d } : largeur, hauteur, et un nombre par pixel (0 = vide) dans un Uint32Array.
const $ = id => document.getElementById(id);
function el(type, plus = {}, ...dedans) {
  const e = document.createElement(type);
  for (const [k, v] of Object.entries(plus)) {
    if (k.startsWith('on')) e.addEventListener(k.slice(2), v);
    else if (k === 'classe') e.className = v;
    else if (k === 'style') e.style.cssText = v;
    else if (k in e && k !== 'list') e[k] = v; else e.setAttribute(k, v);
  }
  e.append(...dedans.filter(x => x != null && x !== false));
  return e;
}
const remplir = (e, ...dedans) => e.replaceChildren(...dedans.filter(x => x != null && x !== false));
let minuteurMessage = 0;
function dire(t) { $('message').textContent = t; clearTimeout(minuteurMessage); minuteurMessage = setTimeout(() => $('message').textContent = '', 4500); }
const sansAccents = t => t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();

// ---------- pixels ----------
const rvba = n => [n & 255, n >>> 8 & 255, n >>> 16 & 255, n >>> 24];
const nombre = (r, v, b, a = 255) => (r | v << 8 | b << 16 | a << 24) >>> 0;
const hexa = n => '#' + rvba(n).slice(0, 3).map(v => v.toString(16).padStart(2, '0')).join('');
const deHexa = h => nombre(...[1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)));
const nouveau = (l, h) => ({ l, h, d: new Uint32Array(l * h) });
function toileDe(s) {
  const c = document.createElement('canvas'); c.width = s.l; c.height = s.h;
  c.getContext('2d').putImageData(new ImageData(new Uint8ClampedArray(s.d.buffer, s.d.byteOffset, s.d.length * 4), s.l, s.h), 0, 0);
  return c;
}
function pixelsDeToile(c) {
  const i = c.getContext('2d', { willReadFrequently: true }).getImageData(0, 0, c.width, c.height), d = new Uint32Array(i.data.buffer);
  for (let k = 0; k < d.length; k++) if (d[k] >>> 24 === 0) d[k] = 0;
  return { l: c.width, h: c.height, d };
}
async function pixelsDeBlob(blob, max = 0) {
  const b = await createImageBitmap(blob, { premultiplyAlpha: 'none', colorSpaceConversion: 'none' });
  if (max && Math.max(b.width, b.height) > max) throw new Error('Image trop grande (plus de ' + max + ' pixels de côté)');
  const c = document.createElement('canvas'); c.width = b.width; c.height = b.height;
  c.getContext('2d', { willReadFrequently: true }).drawImage(b, 0, 0); b.close();
  return pixelsDeToile(c);
}
function blobDeBase64(t) { const s = atob(t), o = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) o[i] = s.charCodeAt(i); return new Blob([o], { type: 'image/png' }); }
const pixelsDeBase64 = t => pixelsDeBlob(blobDeBase64(t));
const base64De = s => toileDe(s).toDataURL('image/png').split(',')[1];
function agrandir(s, n) { const c = document.createElement('canvas'); c.width = s.l * n; c.height = s.h * n; const x = c.getContext('2d'); x.imageSmoothingEnabled = false; x.drawImage(toileDe(s), 0, 0, c.width, c.height); return c; }
function fondre(dessous, dessus) {             // un pixel posé sur un autre
  const a = dessus >>> 24; if (a === 255 || !dessous) return a ? dessus : dessous; if (!a) return dessous;
  const p = rvba(dessus), q = rvba(dessous), t = a / 255, u = q[3] / 255 * (1 - t), o = t + u;
  return nombre(...[0, 1, 2].map(i => Math.round((p[i] * t + q[i] * u) / o)), Math.round(o * 255));
}
function aplatir(calques, l, h) {
  const s = nouveau(l, h);
  for (const c of calques) if (c.vu) for (let i = 0; i < s.d.length; i++) if (c.d[i]) s.d[i] = fondre(s.d[i], c.d[i]);
  return s;
}
function cadre(s) {                            // plus petit rectangle qui contient tout ce qui est dessiné
  let x0 = s.l, y0 = s.h, x1 = -1, y1 = -1;
  for (let y = 0, i = 0; y < s.h; y++) for (let x = 0; x < s.l; x++, i++) if (s.d[i]) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
  return x1 < 0 ? null : { x: x0, y: y0, l: x1 - x0 + 1, h: y1 - y0 + 1 };
}
function couper(s, r) { const o = nouveau(r.l, r.h); for (let y = 0; y < r.h; y++) for (let x = 0; x < r.l; x++) { const u = x + r.x, v = y + r.y; if (u >= 0 && v >= 0 && u < s.l && v < s.h) o.d[y * r.l + x] = s.d[v * s.l + u]; } return o; }
const rogner = s => { const c = cadre(s); return c ? couper(s, c) : s; };
function vue(s, mode) {                        // 'gris' ou 'silhouette', pour juger les valeurs et la forme
  if (!mode || mode === 'normal') return s;
  return { l: s.l, h: s.h, d: s.d.map(n => { if (!n) return 0; if (mode === 'silhouette') return n >>> 24 > 127 ? nombre(20, 16, 26) : 0; const [r, v, b, a] = rvba(n), g = Math.round(.299 * r + .587 * v + .114 * b); return nombre(g, g, g, a); }) };
}
function compter(s) { const m = new Map(); for (const n of s.d) if (n) m.set(n, (m.get(n) || 0) + 1); return m; }

// ---------- couleurs (OKLCH : clarté, vivacité, teinte, réglées comme l'œil les voit) ----------
const lin = v => (v /= 255) <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4;
const delin = v => Math.round(255 * Math.min(1, Math.max(0, v <= .0031308 ? 12.92 * v : 1.055 * v ** (1 / 2.4) - .055)));
function versLch(n) {
  const [r, g, b] = rvba(n).slice(0, 3).map(lin);
  const L = Math.cbrt(.4122214708 * r + .5363325363 * g + .0514459929 * b), M = Math.cbrt(.2119034982 * r + .6806995451 * g + .1073969566 * b), S = Math.cbrt(.0883024619 * r + .2817188376 * g + .6299787005 * b);
  const a = 1.9779984951 * L - 2.428592205 * M + .4505937099 * S, c = .0259040371 * L + .7827717662 * M - .808675766 * S;
  return [.2104542553 * L + .793617785 * M - .0040720468 * S, Math.hypot(a, c), (Math.atan2(c, a) * 180 / Math.PI + 360) % 360];
}
function lineaires(l, c, t) {
  const a = c * Math.cos(t * Math.PI / 180), b = c * Math.sin(t * Math.PI / 180);
  const L = (l + .3963377774 * a + .2158037573 * b) ** 3, M = (l - .1055613458 * a - .0638541728 * b) ** 3, S = (l - .0894841775 * a - 1.291485548 * b) ** 3;
  return [4.0767416621 * L - 3.3077115913 * M + .2309699292 * S, -1.2684380046 * L + 2.6097574011 * M - .3413193965 * S, -.0041960863 * L - .7034186147 * M + 1.707614701 * S];
}
function deLch(l, c, t, alpha = 255) {         // une teinte impossible à afficher perd un peu de vivacité, pas sa teinte
  l = Math.min(1, Math.max(0, l)); let v = lineaires(l, c, t);
  for (let i = 0; i < 24 && v.some(x => x < -.002 || x > 1.002); i++) { c *= .9; v = lineaires(l, c, t); }
  return nombre(...v.map(delin), alpha);
}
// Range les couleurs par matière : les gris ensemble, le reste par teintes voisines, du sombre au clair.
function matieres(compte) {
  const tous = [...compte.keys()].map(n => { const [l, c, t] = versLch(n); return { n, l, c, t, nb: compte.get(n) }; });
  // La peau partage sa teinte avec le cuir et le bois : on la reconnaît à ses tons clairs, puis à ses ombres plus roses et plus vives.
  const claire = k => k.l > .82 && k.t > 35 && k.t < 90 && k.c > .035 && k.c < .11, ombre = k => k.l > .36 && k.l <= .84 && k.t > 26 && k.t < 52 && k.c > .085 && k.c < .15;
  const peau = tous.some(claire) ? tous.filter(k => claire(k) || ombre(k)) : [];
  const gris = tous.filter(k => k.c < .025 || k.l < .12), vifs = tous.filter(k => !gris.includes(k) && !peau.includes(k)).sort((a, b) => a.t - b.t), g = [];
  for (const k of vifs) { const d = g.at(-1); if (d && k.t - d.at(-1).t < 9 && k.t - d[0].t < 42) d.push(k); else g.push([k]); }
  if (g.length > 1 && g[0][0].t + 360 - g.at(-1).at(-1).t < 9) g[0].push(...g.pop());
  if (gris.length) g.push(gris); if (peau.length) g.push(peau);
  return g.map(m => m.sort((a, b) => a.l - b.l)).sort((a, b) => b.reduce((s, k) => s + k.nb, 0) - a.reduce((s, k) => s + k.nb, 0));
}
