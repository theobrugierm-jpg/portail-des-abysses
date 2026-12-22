// Livres : registre des textes, mise en forme et lecture page par page.
const LIVRES = {};
function LIVRE(l) { LIVRES[l.id] = l; }

// Livres rattachés à un lieu ('reliquaire') ou à un bâtiment ('champirault/taverne')
function livresDe(cle) { return Object.values(LIVRES).filter(l => l.lieux.includes(cle)); }

function echapper(s) {
  return String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
}
// **gras** et *italique* dans une ligne déjà échappée
function enLigne(s) {
  return echapper(s).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/\*(.+?)\*/g, '<i>$1</i>');
}
// Texte d'un livre -> HTML : paragraphes, ## titres, ---, [[image: chemin | légende | objet]]
function miseEnForme(corps) {
  return corps.trim().split(/\n\s*\n/).map(b => {
    b = b.trim();
    const img = b.match(/^\[\[image:\s*([^|\]]+?)\s*(?:\|\s*([^|\]]*?)\s*)?(?:\|\s*(\w+)\s*)?\]\]$/);
    if (img) {
      return `<figure class="fig-${echapper(img[3] || 'scene')}"><img src="${echapper(img[1])}" alt="${echapper(img[2] || '')}">` +
        (img[2] ? `<figcaption>${enLigne(img[2])}</figcaption>` : '') + '</figure>';
    }
    if (b === '---') return '<hr>';
    if (b.startsWith('## ')) return `<h3>${enLigne(b.slice(3))}</h3>`;
    return `<p>${enLigne(b).replace(/\n/g, '<br>')}</p>`;
  }).join('');
}

// ---------- lecture ----------
const Livre = {
  page: 0, total: 1,
  ouvrir(id) {
    const l = LIVRES[id]; if (!l) return;
    const el = document.getElementById('livreTexte');
    el.innerHTML = `<header class="livre-entete"><div class="livre-statut">${echapper(l.statut || '')}</div>` +
      `<h2 id="livreTitre">${echapper(l.titre)}</h2>` +
      (l.sousTitre ? `<div class="livre-sous">${echapper(l.sousTitre)}</div>` : '') +
      (l.auteur ? `<div class="livre-auteur">écrit par ${echapper(l.auteur)}</div>` : '') + '</header>' +
      miseEnForme(l.corps);
    document.getElementById('livre').hidden = false;
    this.page = 0;
    // on attend les images pour compter les pages
    const imgs = [...el.querySelectorAll('img')];
    Promise.all(imgs.map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; }))).then(() => this.mesurer());
    this.mesurer();
    document.getElementById('livreFermer').focus();
  },
  fermer() { document.getElementById('livre').hidden = true; },
  ouvert() { return !document.getElementById('livre').hidden; },
  // le texte est rangé en colonnes (une ou deux pages visibles) ; on fait défiler d'une double page
  ecart() { return parseFloat(getComputedStyle(document.getElementById('livreTexte')).columnGap) || 0; },
  pas() { return document.getElementById('livrePages').clientWidth + this.ecart(); },
  mesurer() {
    const p = document.getElementById('livrePages');
    this.total = Math.max(1, Math.ceil((p.scrollWidth + this.ecart() - 4) / this.pas()));
    this.aller(Math.min(this.page, this.total - 1));
  },
  aller(n) {
    this.page = Math.max(0, Math.min(this.total - 1, n));
    const p = document.getElementById('livrePages');
    p.scrollLeft = this.page * this.pas();
    const deux = window.matchMedia('(min-width: 900px)').matches;
    const a = deux ? this.page * 2 + 1 : this.page + 1;
    document.getElementById('livreNum').textContent = deux ? `pages ${a}-${a + 1}` : `page ${a}`;
    document.getElementById('livrePrec').disabled = this.page === 0;
    document.getElementById('livreSuiv').disabled = this.page >= this.total - 1;
  }
};

document.getElementById('livreFermer').addEventListener('click', () => App.fermerLivre());
document.getElementById('livrePrec').addEventListener('click', () => Livre.aller(Livre.page - 1));
document.getElementById('livreSuiv').addEventListener('click', () => Livre.aller(Livre.page + 1));
document.getElementById('livre').addEventListener('click', e => { if (e.target.id === 'livre') App.fermerLivre(); });
window.addEventListener('resize', () => { if (Livre.ouvert()) Livre.mesurer(); });

// Tous les livres d'un lieu, y compris ceux de ses bâtiments
function livresSous(cle) {
  return Object.values(LIVRES).filter(b => b.lieux.some(k => k === cle || k.startsWith(cle + '/')));
}
function livresDuLieu(l) { return livresSous(l.id); }

// glisser du doigt pour tourner les pages (téléphone)
(() => {
  let x0 = null;
  const p = document.getElementById('livrePages');
  p.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; }, { passive: true });
  p.addEventListener('touchend', e => {
    if (x0 === null) return;
    const dx = e.changedTouches[0].clientX - x0; x0 = null;
    if (Math.abs(dx) > 40) Livre.aller(Livre.page + (dx < 0 ? 1 : -1));
  });
})();
