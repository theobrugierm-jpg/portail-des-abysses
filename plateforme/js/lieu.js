// Vue d'un lieu qui a sa propre image (ex. Champirault, Combe-aux-Hêtres) : bâtiments cliquables.
const Lieu = (() => {
  const boite = document.getElementById('scene'), image = document.getElementById('sceneImage');
  let courant = null;   // id du lieu affiché

  function construire(l, base) {
    const sc = SCENES[l.id];
    image.style.setProperty('--ratio', sc.largeur / sc.hauteur);
    image.innerHTML = `<img src="${echapper(sc.image)}" alt="${echapper(l.nom)} vu de dessus" draggable="false">` +
      sc.batiments.map(b => {
        const [x, y, w, h] = b.zone, n = livresDe(l.id + '/' + b.id).length;
        return `<button class="bat${b.nomEnHaut ? ' nom-en-haut' : ''}" data-aller="${echapper(b.vers || base + '/' + b.id)}" style="left:${x}%;top:${y}%;width:${w}%;height:${h}%">` +
          `<span class="bat-nom">${echapper(b.nom)}${n ? ' 📖' : ''}</span></button>`;
      }).join('');
    courant = l.id;
  }

  image.addEventListener('click', e => {
    const b = e.target.closest('[data-aller]');
    if (b) App.aller(b.dataset.aller);
  });

  return {
    montrer(l, base, batId) {
      if (courant !== l.id) construire(l, base);
      image.querySelectorAll('.bat').forEach(b => b.classList.toggle('choisi', b.dataset.aller === base + '/' + batId));
      boite.hidden = false;
    },
    cacher() { boite.hidden = true; }
  };
})();
