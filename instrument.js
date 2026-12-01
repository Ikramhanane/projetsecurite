// Planches du laboratoire. Le dessin s’adapte à la taille de l’écran et à la clé.
const alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
const pale = '#e8e8d0', line = '#859b80', coral = '#ff976f';
const tau = 2 * Math.PI;

export function installerInstrument(canvas) {
  const ctx = canvas.getContext('2d');
  const reduire = matchMedia('(prefers-reduced-motion: reduce)');
  let scene = { outil: 'cesar', cle: '3', inverse: false };
  let image, debut = 0;

  function texte(value, x, y, taille = 11, couleur = pale) {
    ctx.fillStyle = couleur;
    ctx.font = taille + 'px Consolas, monospace';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText(String(value), x, y);
  }

  function trait(x1, y1, x2, y2, couleur = line, epaisseur = 1) {
    ctx.strokeStyle = couleur;
    ctx.lineWidth = epaisseur;
    ctx.beginPath();
    ctx.moveTo(x1, y1);
    ctx.lineTo(x2, y2);
    ctx.stroke();
  }

  function cercle(rayon, couleur = line, epaisseur = 1) {
    ctx.strokeStyle = couleur;
    ctx.lineWidth = epaisseur;
    ctx.beginPath();
    ctx.arc(0, 0, rayon, 0, tau);
    ctx.stroke();
  }

  function lettreRadiale(lettre, position, rayon, couleur, taille) {
    ctx.save();
    ctx.rotate(position);
    texte(lettre, 0, -rayon, taille, couleur);
    ctx.restore();
  }

  function disque(progres) {
    const entier = /^[+-]?\d+$/.test(scene.cle) ? BigInt(scene.cle) : 3n;
    const pas = Number((entier % 26n + 26n) % 26n) * (scene.inverse ? -1 : 1);

    trait(-140, 0, 140, 0, '#566f59');
    trait(0, -125, 0, 125, '#566f59');

    [111, 106, 87, 82, 60, 55].forEach(r => {
      cercle(r, r === 82 ? coral : line, r === 82 ? 1.4 : .85);
    });

    for (let i = 0; i < 104; i++) {
      ctx.save();
      ctx.rotate(tau * i / 104);
      trait(0, -111, 0, i % 4 ? -108 : -104, line);
      ctx.restore();
    }

    for (let i = 0; i < 26; i++) {
      const angle = tau * i / 26;
      lettreRadiale(alphabet[i], angle, 96, pale, 12);
      lettreRadiale(
        alphabet[(26 + i + pas) % 26],
        angle + (1 - progres) * .42,
        71,
        coral,
        11
      );
    }

    ctx.fillStyle = '#233c30';
    ctx.beginPath();
    ctx.arc(0, 0, 54, 0, tau);
    ctx.fill();

    texte((pas < 0 ? '−' : '+') + String(Math.abs(pas)).padStart(2, '0'), 0, -6, 26);
    texte('DÉCALAGE', 0, 16, 8, coral);

    ctx.beginPath();
    ctx.moveTo(-4, -118);
    ctx.lineTo(4, -118);
    ctx.lineTo(0, -111);
    ctx.fillStyle = coral;
    ctx.fill();
  }

  function grille(progres) {
    const outils = {
      vigenere: ['MESSAGE', 'CLE', 'SOMME MODULO 26'],
      substitution: ['ABCDEF', 'QWERTY', 'ALPHABETS ALIGNÉS'],
      transposition: ['PORTE', 'RENDE', 'GRILLE PAR COLONNES'],
      casseur: ['G P I', 'C L E', 'DOMINANTE → CLÉ'],
      bonus: ['G P I', 'C L E', 'COLONNES DU CHIFFRÉ'],
    };

    let [source, cle, titre] = outils[scene.outil];
    const entree = scene.cle.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toUpperCase();

    if (/^[A-Z]+$/.test(entree)) {
      if (scene.outil === 'vigenere') cle = entree;
      if (scene.outil === 'substitution' && new Set(entree).size === 26 && entree.length === 26) {
        cle = entree;
      }
    }

    const pas = 35;
    const depart = -pas * (source.length - 1) / 2;

    trait(depart - 23, -78, -depart + 23, -78);
    texte(titre, 0, -92, 10, coral);

    for (let i = 0; i < source.length; i++) {
      const x = depart + i * pas;
      const bas = cle[i % cle.length];
      let resultat = '';

      if (scene.outil === 'vigenere') {
        const k = alphabet.indexOf(bas) * (scene.inverse ? -1 : 1);
        resultat = alphabet[(alphabet.indexOf(source[i]) + 26 + k) % 26];
      }

      if (scene.outil === 'transposition') resultat = 'ZVOUS'[i];

      ctx.strokeStyle = line;
      ctx.strokeRect(x - 15, -55, 30, 34);
      texte(source[i], x, -38, 17);
      trait(x, -17, x, -8, line);

      ctx.globalAlpha = .35 + .65 * progres;
      ctx.strokeStyle = coral;
      ctx.strokeRect(x - 15, -3, 30, 34);
      texte(bas, x, 14, 17, coral);

      if (resultat) texte(resultat, x, 55, 16);

      ctx.globalAlpha = 1;
    }
  }

  function peindre(instant) {
    const { width, height } = canvas.getBoundingClientRect();
    if (!width || !height || !ctx) return;

    const ratio = Math.min(devicePixelRatio || 1, 2);

    if (
      canvas.width !== Math.round(width * ratio) ||
      canvas.height !== Math.round(height * ratio)
    ) {
      canvas.width = Math.round(width * ratio);
      canvas.height = Math.round(height * ratio);
    }

    ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
    ctx.clearRect(0, 0, width, height);
    ctx.save();
    ctx.translate(width * .48, height / 2);

    const echelle = Math.min(width / 300, height / 244, 1.35);
    ctx.scale(echelle, echelle);

    const progres = reduire.matches
      ? 1
      : Math.min(1, Math.max(0, (instant - debut) / 550));

    if (scene.outil === 'cesar') disque(1 - (1 - progres) ** 3);
    else grille(progres);

    ctx.restore();

    if (progres < 1) image = requestAnimationFrame(peindre);
  }

  function actualiser(nouvelleScene) {
    scene = nouvelleScene;
    debut = performance.now();
    cancelAnimationFrame(image);
    image = requestAnimationFrame(peindre);
  }

  new ResizeObserver(() => {
    cancelAnimationFrame(image);
    image = requestAnimationFrame(peindre);
  }).observe(canvas);

  return actualiser;
}