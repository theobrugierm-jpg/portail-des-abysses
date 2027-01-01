// Menu du jeu : l'accueil (#/) et les parties sauvegardées de l'aventure (#/aventure).
// Les parties elles-mêmes sont lues, gardées et supprimées par aventure.js.
const Menu = (() => {
  const boite = document.getElementById('menu'), corps = document.getElementById('menuCorps'), fond = document.getElementById('menuFond');
  let ecran = '', aSupprimer = 0;      // aSupprimer = numéro de la partie dont on demande confirmation

  const VILLAGE = 'plateforme/img/lieux/combe-aux-hetres';
  function accueil() {
    return '<h1 class="menu-titre">Varennes</h1><div class="menu-choix">' +
      `<a class="menu-carte" href="#/aventure"><span class="menu-image"><canvas data-decor="clairiere-aube" data-qui="Elodie,Lisa" width="160" height="90"></canvas></span>` +
      '<b>L’Aventure d’Elodie</b><small>Une histoire où tes choix comptent</small></a>' +
      '<a class="menu-carte" href="#/monde"><span class="menu-image"><img src="plateforme/img/carte-varennes-v6.png" alt=""></span>' +
      '<b>Exploration du monde</b><small>La carte du continent, ses lieux et ses récits</small></a></div>' +
      '<p class="menu-bas"><a class="menu-archive" href="#/credits">Crédits</a></p>';
  }

  const quand = t => t ? new Date(t).toLocaleDateString('fr-FR', { day: 'numeric', month: 'long' }) + ' à ' + new Date(t).toLocaleTimeString('fr-FR', { hour: '2-digit', minute: '2-digit' }) : '';
  function duree(ms) {
    const m = Math.round((ms || 0) / 60000), h = Math.floor(m / 60);
    return h ? `${h} h ${String(m % 60).padStart(2, '0')}` : m ? m + ' min' : 'moins d’une minute';
  }
  function partie(s) {
    const titre = `<span class="slot-num">Partie ${s.n}</span>`;
    if (s.n === aSupprimer) return `<article class="slot slot-confirme" role="alertdialog" aria-labelledby="slotQuestion"><p id="slotQuestion"><b>Supprimer la partie ${s.n} ?</b>Elle sera perdue pour de bon.</p>` +
      `<div class="av-boutons"><button data-menu="garder">Garder</button><button data-menu="effacer" class="danger">Supprimer</button></div></article>`;
    if (s.vide) return `<article class="slot slot-vide"><a class="slot-jouer" href="#/aventure/${s.n}">${titre}<span class="slot-plus" aria-hidden="true">+</span><b>Nouvelle partie</b></a></article>`;
    const croix = `<button class="slot-croix" data-menu="demander" data-n="${s.n}" aria-label="Supprimer la partie ${s.n}" title="Supprimer cette partie">✕</button>`;
    if (s.illisible) return `<article class="slot slot-vide">${croix}<div class="slot-jouer">${titre}<b>Partie illisible</b><small>Elle ne peut plus être ouverte.</small></div></article>`;
    return `<article class="slot">${croix}<a class="slot-jouer" href="#/aventure/${s.n}">${titre}` +
      `<span class="menu-image" data-lumiere="${echapper(RECIT.decors[s.decor].lumiere || '')}"><canvas data-decor="${echapper(s.decor)}" data-qui="Elodie" width="160" height="90"></canvas></span>` +
      `<b>${echapper(s.fini ? s.chapitre.nom + ' terminé' : s.titre)}</b><small>${echapper(s.chapitre.nom)} : ${echapper(s.chapitre.titre)}</small>` +
      `<small>${duree(s.temps)} de jeu · ${s.choix} choix</small>${s.quand ? `<small>${quand(s.quand)}</small>` : ''}` +
      `<span class="slot-objets">${s.objets.map(o => `<img src="${echapper(o.img)}" alt="${echapper(o.nom)}" title="${echapper(o.nom)}">`).join('')}</span></a></article>`;
  }
  function parties() {
    return '<h1 class="menu-titre petit">L’Aventure d’Elodie</h1><p class="menu-sous">Choisis une partie. Elle se sauvegarde toute seule pendant que tu joues.</p>' +
      (Aventure.peutGarder() ? '' : '<p class="menu-alerte">Ton navigateur bloque les sauvegardes : ta partie sera perdue en quittant la page.</p>') +
      `<div class="menu-slots">${Aventure.parties().map(partie).join('')}</div><p class="menu-bas"><button class="menu-archive" data-menu="intro">▶ Revoir l’introduction</button><a class="menu-retour" href="#/">← Menu principal</a></p>`;
  }

  // Auteurs à citer : obligatoire pour les musiques (licence CC BY 4.0). Tout nouvel emprunt CC BY s'ajoute ici.
  function credits() {
    const lien = (url, nom) => `<a href="${url}" target="_blank" rel="noopener">${nom}</a>`;
    return '<h1 class="menu-titre petit">Crédits</h1><div class="menu-credits">' +
      '<h2>Histoire et univers</h2><p>Théo</p>' +
      `<h2>Musique</h2><p>« A Town in the Hills », « Battle! », « Campfire Stories », « Farewell Waltz », « Leaving Shore » et « Sunrise Over the Ruins », par <b>Lulle Music</b>, ` +
      `tirées de ${lien('https://store.godotengine.org/asset/lulle-music/emotional-and-cinematic-music-pack-for-rpgs/', 'Emotional and Cinematic Music Pack for RPGs')}, ` +
      `licence ${lien('https://creativecommons.org/licenses/by/4.0/deed.fr', 'CC BY 4.0')}. Volume et format modifiés.</p>` +
      `<h2>Sons</h2><p>« RPG Audio » de ${lien('https://kenney.nl', 'Kenney')} (CC0), des sons de ${lien('https://pixabay.com/sound-effects/', 'Pixabay')} retravaillés, et des sons fabriqués pour le jeu.</p></div><a class="menu-retour" href="#/">← Menu principal</a>`;
  }

  // Petite image d'un décor de l'aventure, avec ses personnages posés au sol
  const charger = src => new Promise(ok => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => ok(null); i.src = src; });
  async function vignette(toile) {
    const d = RECIT.decors[toile.dataset.decor], fondImage = await charger(d.image); if (!fondImage) return;
    const c = toile.getContext('2d'), W = fondImage.naturalWidth, H = fondImage.naturalHeight;
    if (d.lieu === 'diner' || W > 400 || (d.dedans && !d.film)) {       // gros plan déjà complet, ou village entier : on montre toute l'image
      const l = Math.min(W, H * 16 / 9), h = l * 9 / 16; toile.width = Math.min(480, Math.round(l)); toile.height = Math.round(toile.width * 9 / 16);
      const c2 = toile.getContext('2d'); c2.drawImage(fondImage, (W - l) / 2, (H - h) / 2, l, h, 0, 0, toile.width, toile.height); return;
    }
    const places = d.places || {}, qui = toile.dataset.qui.split(',').map(n => ({ n, ...RECIT.persos[n], ...(d.poses || {})[n], place: places[n] || [W / 2, (d.bas || 150) - 12] }));
    const images = await Promise.all(qui.map(q => charger(q.img)));
    const milieu = qui.reduce((s, q) => s + q.place[0], 0) / qui.length, sol = Math.max(...qui.map(q => q.place[1]));
    const x = Math.round(Math.max(0, Math.min(W - 160, milieu - 80))), y = Math.round(Math.max(0, Math.min(H - 90, sol - 78)));
    c.imageSmoothingEnabled = false; c.drawImage(fondImage, -x, -y);
    qui.forEach((q, i) => { const im = images[i]; if (!im) return;
      const cote = im.naturalWidth / (q.images || 1);
      c.save(); c.translate(q.place[0] - x, q.place[1] - y); if (q.n !== 'Elodie') c.scale(-1, 1); c.drawImage(im, 0, 0, cote, im.naturalHeight, -32, -(q.pied || 63), 64, 64); c.restore(); });
  }

  function dessiner(cible) {
    corps.innerHTML = ({ parties, credits }[ecran] || accueil)();
    corps.querySelectorAll('canvas').forEach(vignette);
    const recente = ecran === 'parties' && Aventure.parties().filter(s => s.quand).sort((a, b) => b.quand - a.quand)[0];
    const f = corps.querySelector(cible || (recente ? `a[href="#/aventure/${recente.n}"]` : 'a'));
    if (f) f.focus({ preventScroll: true });
  }
  corps.addEventListener('click', e => {
    const b = e.target.closest('[data-menu]'); if (!b) return;
    if (b.dataset.menu === 'intro') { Ouverture.jouer(() => b.focus({ preventScroll: true })); return; }
    const n = aSupprimer;
    if (b.dataset.menu === 'demander') { aSupprimer = +b.dataset.n; dessiner('[data-menu=garder]'); }
    else { if (b.dataset.menu === 'effacer') Aventure.supprimer(n); aSupprimer = 0; dessiner(`a[href="#/aventure/${n}"], [data-n="${n}"]`); }
  });
  // au clavier : flèches pour passer d'un choix à l'autre, Entrée pour valider, Échap pour revenir
  document.addEventListener('keydown', e => {
    if (boite.hidden) return;
    if (e.key === 'Escape') { if (aSupprimer) corps.querySelector('[data-menu=garder]').click(); else if (ecran !== 'accueil') location.hash = '#/'; return; }
    const pas = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key]; if (!pas) return;
    e.preventDefault();
    const l = [...corps.querySelectorAll(aSupprimer ? '.slot-confirme button' : 'a, button')], i = l.indexOf(document.activeElement);
    l[(i + pas + l.length) % l.length].focus();
  });

  return {
    montrer(quoi) {
      if (!fond.firstChild) fond.innerHTML = `<source srcset="${VILLAGE}-animee.webp" type="image/webp" media="(prefers-reduced-motion: no-preference)"><img src="${VILLAGE}.png" alt="" draggable="false">`;
      ecran = quoi; aSupprimer = 0; boite.hidden = false; document.body.classList.add('au-menu'); boite.scrollTop = 0; dessiner();
    },
    cacher() { boite.hidden = true; document.body.classList.remove('au-menu'); }
  };
})();
