// Contrôle des marches de l'aventure : de combien de pixels le pied posé glisse-t-il sur le sol ? Lit tableau.js et les gestes, sans navigateur.
// Usage : node outils/aventure/controle_pas.js [révision git, par exemple origin/main]      Viser moins d'un pixel par pas.
// Ne compte que les marches dont la foulée est connue  et dont le point de départ est écrit (`de`).
const { execSync } = require('child_process'), fs = require('fs'), path = require('path'), R = path.join(__dirname, '../..'), rev = process.argv[2];
const lire = f => rev ? execSync(`git -C "${R}" show ${rev}:${f}`, { encoding: 'utf8', maxBuffer: 1e8 }) : fs.readFileSync(path.join(R, f), 'utf8');
const js = lire('plateforme/js/tableau.js'), code = js.slice(js.indexOf('  // Point atteint sur un trajet'), js.indexOf('  function tracerGeste'));
const etude = new Function(`const RECIT = { gestes: {}, foulees: {}, decors: {}, persos: {}, films: {}, objets: {}, etapes: {}, chapitres: {} }, FILMS = {};
  const GESTES = g => Object.assign(RECIT.gestes, g), ETAPE = () => {}, CHAPITRE = () => {}, AVENTURE = a => { for (const k in a) Object.assign(RECIT[k] = RECIT[k] || {}, a[k]); };
  ${lire('plateforme/aventures/gestes.js')}\n;${lire('plateforme/aventures/chapitre-1.js')}\n${code}; return { RECIT, situer };`)();
// place du pied posé (depuis le milieu du corps) selon l'avancée du cycle, pour chaque dessin
const FOULEE = { 'elodie-marche': 34, 'elodie-marche-nue': 34, 'elodie-bottes': 34, 'lisa-marche': 34, 'christine-marche': rev ? 12 : 28, 'christine-marche-levraut': rev ? 12 : 28 };
const L = []; let pire = 0;
for (const [id, g0] of Object.entries(etude.RECIT.gestes)) {
  const F = FOULEE[g0.img]; if (!F || !g0.pas || g0.pas.length < 6 || !g0.a || !g0.de) continue;
  const g = { ...g0, foulee: etude.RECIT.foulees[g0.img] }, num = p => [p[0] === 'gauche' ? -48 : p[0] === 'droite' ? 368 : p[0], p[1]]; g.a = num(g.a); g.de = num(g.de);
  if (g.vitesse) g.t = Math.hypot(g.a[0] - g.de[0], g.a[1] - g.de[1]) / g.vitesse * 1000;
  // chemin parcouru par le corps pendant qu'un pied reste posé (une demi-foulée), moins ce que le pied recule sur le dessin
  let glisse = [], debut = null, avant = null, parcouru = 0, x0 = null;
  for (let t = 0; t < g.t; t += 4) {
    const e = etude.situer(g, t), k = g.pas.indexOf(e.n), moitie = Math.floor(k / (g.pas.length / 2)); if (x0) parcouru += Math.hypot(e.x - x0[0], e.y - x0[1]); x0 = [e.x, e.y];
    if (avant !== null && moitie !== avant) { if (debut !== null) glisse.push(Math.abs(parcouru - debut - F / 2)); debut = parcouru; } avant = moitie;
  }
  if (!glisse.length) continue; const m = glisse.reduce((a, b) => a + b) / glisse.length; pire = Math.max(pire, m); L.push([id, g.img, m]);
}
for (const [id, img, m] of L.sort((a, b) => b[2] - a[2])) console.log(id.padEnd(24), img.padEnd(26), m.toFixed(1).padStart(5), 'px par pas');
console.log(L.length, 'marches, moyenne', (L.reduce((s, l) => s + l[2], 0) / L.length).toFixed(1), 'px, pire', pire.toFixed(1), 'px');
