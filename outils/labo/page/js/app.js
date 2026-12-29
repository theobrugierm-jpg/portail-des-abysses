// Démarrage et navigation. L'adresse après # : vitrine, bibliotheque, retouches, colles, ou le nom d'un sprite.
const App = {
  surFermer: null, retour: 'vitrine',
  aller(h) { location.hash = h; },
  fenetre(...c) { this.quitte = document.activeElement; $('fen-corps').replaceChildren(...c); $('fenetre').hidden = false; ($('fen-corps').querySelector('input[type=text],input[type=search],input:not([type]),textarea,button') || $('fen-corps')).focus(); },
  fermer() { $('fenetre').hidden = true; $('fen-corps').replaceChildren(); const f = this.surFermer; this.surFermer = null; f?.(); this.quitte?.focus?.(); },
  async afficher() {
    const h = decodeURIComponent(location.hash.slice(1)) || 'vitrine', PAGES = { vitrine: () => Galerie.vitrine(), bibliotheque: () => Galerie.bibliotheque(), retouches: () => Galerie.tiroir('versions'), colles: () => Galerie.tiroir('colles') };
    if (!PAGES[h]) {
      let f = Donnees.trouver(h); if (!f && /^[vpc]-/.test(h)) { $('page').replaceChildren(el('p', { classe: 'attente' }, 'Ouverture…')); await Memoire.prete; f = Donnees.trouver(h); }
      if (!f) { dire('Ce sprite n’existe plus.'); return this.aller('vitrine'); }
      if (Atelier.ouvert) await Atelier.fermer(); try { await Atelier.ouvrir(f); } catch { dire('Image illisible, réessaie.'); this.aller(this.retour); } return;
    }
    if (Atelier.ouvert) await Atelier.fermer(); const change = this.page !== h; this.retour = this.page = h;
    for (const a of document.querySelectorAll('#tete nav a')) a.toggleAttribute('aria-current', a.hash === '#' + h);
    if (change || h !== 'vitrine') { $('page').replaceChildren(...PAGES[h]()); if (change) $('page').scrollTop = 0; }
  },
  compter() { const n = [...Memoire.tiroirs.versions.values()].length, m = Memoire.tiroirs.colles.size; $('nb-retouches').textContent = n || ''; $('nb-colles').textContent = m || ''; },
  pret() {
    const A = Atelier, note = el('textarea', { placeholder: 'Ex. remplace Elodie forme 1 partout, ou juste dans la scène du lavoir', value: A.version && Memoire.tiroirs.versions.get(A.version)?.note || '' }), etude = /inconnu|redistribuer/i.test(A.f.licence || '');
    this.fenetre(el('h2', { id: 'fen-titre' }, 'Prêt pour Claude'), el('p', { style: 'margin-top:10px' }, etude ? 'Image d’origine réservée à l’étude : je m’en inspirerai, sans mettre ses pixels dans le jeu.' : 'Je lirai ta version et ta consigne quand tu m’écriras « regarde le labo ». Je te montrerai le résultat avant de le mettre en ligne.'), el('label', { classe: 'champ' }, 'Ce que tu veux que j’en fasse', note),
      el('div', { classe: 'ligne' }, el('button', { classe: 'fort', onclick: async () => { const n = note.value.trim(); this.fermer(); if (await A.enregistrer({ statut: 'pret', note: n })) dire('C’est noté. Écris « regarde le labo » dans la discussion.'); } }, 'Envoyer'), el('button', { onclick: () => this.fermer() }, 'Annuler')));
  },
  async telecharger() {
    const A = Atelier, d = await Promise.race([window.claude?.use?.('downloads') ?? null, new Promise(r => setTimeout(() => r(null), 4000))]), n = sansAccents($('at-nom').value).replace(/[^a-z0-9]+/g, '-') || 'sprite', s = aplatir(A.fusionne(), A.l, A.h);
    const sauver = async (c, nom) => { const b = await new Promise(r => c.toBlob(r, 'image/png')); try { if (d) await d.save({ filename: nom, data: b }); else throw 0; } catch (e) { if (!e || !d) dire('Le téléchargement n’est pas possible ici.'); } };
    this.fenetre(el('h2', { id: 'fen-titre' }, 'Télécharger'), el('div', { classe: 'ligne', style: 'margin-top:14px' }, ...[1, 4, 8].filter(k => k === 1 || A.l * k <= 4096).map(k => el('button', { onclick: () => sauver(agrandir(s, k), n + (k > 1 ? '-x' + k : '') + '.png') }, k === 1 ? 'Taille réelle' : `Agrandi ×${k}`)), el('button', { onclick: () => this.fermer() }, 'Fermer')));
  },
  async demarrer() {
    Atelier.brancher(); Coller.brancher(); addEventListener('hashchange', () => this.afficher());
    $('at-retour').onclick = () => this.aller(this.retour); $('at-annuler').onclick = () => Atelier.annuler(); $('at-refaire').onclick = () => Atelier.refaire(); $('at-pret').onclick = () => this.pret(); $('at-png').onclick = () => this.telecharger();
    $('at-nom').onchange = () => { if (Atelier.version || Atelier.modifie) Atelier.salir(); }; $('at-coeur').onclick = () => { const k = Atelier.cle(); Memoire.donnerAvis(k, { coeur: !Memoire.avis(k).coeur, nom: Donnees.trouver(k)?.nom || '' }); Atelier.boutons(); };
    const v = $('at-avant'), montrer = b => { Atelier.avant = b; v.setAttribute('aria-pressed', b); Atelier.dessiner(); }; v.onpointerdown = () => montrer(true); for (const e of ['pointerup', 'pointerleave', 'blur']) v.addEventListener(e, () => montrer(false)); v.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') montrer(true); }; v.onkeyup = () => montrer(false);
    $('z-plus').onclick = () => Atelier.cran(1); $('z-moins').onclick = () => Atelier.cran(-1); $('z-ajuster').onclick = () => Atelier.ajuster();
    for (const b of document.querySelectorAll('.onglets button')) b.onclick = () => Panneaux.aller(b.dataset.o);
    $('comparer').onclick = () => Galerie.comparer(); $('plateau-vider').onclick = () => { Galerie.choix = []; Galerie.plateau(); for (const b of document.querySelectorAll('.plus[aria-pressed=true]')) b.setAttribute('aria-pressed', false); };
    $('fenetre').addEventListener('pointerdown', e => { if (e.target === $('fenetre')) this.fermer(); }); addEventListener('keydown', e => { if (e.key === 'Escape' && !$('fenetre').hidden) { e.stopImmediatePropagation(); this.fermer(); } }, true);
    let t = 0; Memoire.ecoute = () => { this.compter(); if (Atelier.ouvert) { Atelier.boutons(); return; } if (['retouches', 'colles'].includes(this.page) && $('fenetre').hidden) { clearTimeout(t); t = setTimeout(() => this.afficher(), 150); } };
    Memoire.ouvrir();
    try { await Donnees.charger(); } catch (e) { $('page').replaceChildren(el('p', { classe: 'attente' }, 'Les sprites ne se chargent pas (' + e.message + '). Recharge la page.')); return; }
    const chaud = window.claude?.hot; chaud?.snapshot?.(() => { if (Atelier.modifie) Atelier.enregistrer(); return {}; });
    this.afficher();
  }
};
App.demarrer();
