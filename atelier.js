import { installerInstrument } from './instrument.js';

const parId = id => document.getElementById(id);
const instrument = installerInstrument(parId('instrument'));
const tp1 = document.body.dataset.tp === '01';

const operations = {
  chiffrer: ['Chiffrer', 'Chiffrer le message'],
  dechiffrer: ['Déchiffrer', 'Déchiffrer le message'],
  brute: ['Force brute', 'Tester les 25 clés'],
  casser: ['Longueur connue', 'Retrouver la clé'],
  bonus: ['Longueur inconnue', 'Estimer la clé'],
};

const outils = {
  cesar: {
    titre: 'Chiffre de César',
    description: 'Décalez chaque lettre du message d’un même nombre de positions dans l’alphabet.',
    ops: ['chiffrer', 'dechiffrer', 'brute'],
    etiquette: 'Clé de décalage',
    cle: '3',
    aide: 'Un entier positif ou négatif, ramené modulo 26.',
    clair: 'BONJOUR LE MONDE !',
    chiffre: 'ERQMRXU OH PRQGH !',
    principe: 'Avec une clé de 3, A devient D. Après Z, le décalage reprend au début de l’alphabet.',
    formule: 'A → D     B → E     C → F',
    figure: 'Disque de César',
  },

  substitution: {
    titre: 'Substitution',
    description: 'Remplacez chaque lettre par celle qui occupe la même position dans un alphabet secret.',
    ops: ['chiffrer', 'dechiffrer'],
    etiquette: 'Alphabet de substitution',
    cle: 'QWERTYUIOPASDFGHJKLZXCVBNM',
    aide: 'Saisissez les 26 lettres de l’alphabet, chacune une seule fois.',
    clair: 'ATTAQUE A MIDI',
    chiffre: 'QZZQJXT Q DORO',
    principe: 'Alignez A à Z avec l’alphabet de la clé. Une même lettre est toujours remplacée par le même symbole.',
    formule: 'ABCDEF…  →  QWERTY…',
    figure: 'Table de substitution',
  },

  transposition: {
    titre: 'Transposition',
    description: 'Disposez le message en lignes, puis lisez les colonnes dans l’ordre alphabétique du mot-clé.',
    ops: ['chiffrer', 'dechiffrer'],
    etiquette: 'Mot-clé des colonnes',
    cle: 'PORTE',
    aide: 'Les lettres répétées dans la clé sont classées de gauche à droite.',
    clair: 'RENDEZ VOUS A MIDI',
    chiffre: 'ESIEVM RZAN O IDUD',
    principe: 'Seules les lettres entrent dans la grille. Les séparateurs gardent leur place. La dernière ligne est complétée avec des X si nécessaire.',
    formule: 'PORTE  →  colonnes 5, 2, 1, 3, 4',
    figure: 'Grille d’exemple',
  },

  vigenere: {
    titre: 'Chiffre de Vigenère',
    description: 'Faites varier le décalage à chaque lettre en suivant un mot-clé répété.',
    ops: ['chiffrer', 'dechiffrer'],
    etiquette: 'Mot-clé de Vigenère',
    cle: 'LUNE',
    aide: 'Saisissez un mot composé de lettres. A vaut 0, B vaut 1, jusqu’à Z qui vaut 25.',
    clair: 'Rendez-vous à 14h, porte B',
    chiffre: 'CYAHPT-ISFM N 14L, AIEXP V',
    principe: 'Les accents sont retirés et les lettres passent en majuscules. Le mot-clé avance uniquement lorsqu’une lettre du message est traitée.',
    formule: 'C = (M + K) mod 26',
    figure: 'Clé répétée',
  },

  casseur: {
    titre: 'Retrouver la clé',
    description: 'Reconstituez une clé de Vigenère à partir d’un texte français et de la longueur donnée.',
    ops: ['casser'],
    principe: 'Répartissez les lettres entre les colonnes. Dans chaque colonne, supposez que la lettre dominante correspond à un E du texte clair.',
    formule: 'Décalage = (dominante − E) mod 26',
    figure: 'Exemple de colonnes',
  },

  bonus: {
    titre: 'Longueur inconnue',
    description: 'Retrouvez la clé de Vigenère à partir du texte chiffré seul.',
    ops: ['bonus'],
    principe: 'Plusieurs longueurs sont comparées à partir des fréquences du français. Sur un texte court ou atypique, la clé proposée peut être incorrecte.',
    formule: 'Réponse à rendre : KEY ou BSD{KEY}',
    figure: 'Exemple de colonnes',
  },
};

// Texte d’entraînement local, distinct des sujets personnalisés du binôme.
const exempleAnalyse = 'WY ZICWEIOC, YID YYIGYF WP LRXCIHZPHG HPPNRE FRW RLNROYF JPHRXCYF HP FN FTVYMZNUIBOR. YYY RRDYVKYUAXP FRYC JEIDYAXP OAI WYGXCY NRNCRRYY, EIELBYGYR IYNEI WYF TLARW O’OA PTPEI OY ISJUTID. YAWPGOPP, CYW PMFETYAX OY PSXJEIYXEI WY EINCG IE XR VPWBRYUVXCY YID PVPWUTID KHI WY ISJUTIFL N XCUIICMRW. WY CVPGVIC JNWDUTI OYPVTN HRP JRXTNR JPLZI ALRW OY YE CCIMPLR. PP MRGZHQ VLWBREY HRP JESXYAEOY RR QIEIE, YAXCY YID BRXCYF IE FRW ACRVCYF GZOIICNRW OY ZSFMFI. L GRWFLR UFY YI EYKXP MR TCYPMDY, YID YYIGYF HPMFMYYAX WY PLPGVR DOE YYY SIFCYPP YG GZGCECYAX WYHVD CQIPM. HRP XRVYCRVP JUVLMR PPM ZIYY IICM YE DYEVP XH NLLQMY. MBYD OAI PHIIWICTP PRVEY, HRP HBYGYYPP YAMRGR EENRRO FRW WYPXPOEW.';

let outil;
let operation;
let donnees = null;
let requete = null;

const message = parId('message');
const cle = parId('key');
const format = parId('format');

function montrer(id, visible) {
  parId(id).hidden = !visible;
}

function champ(groupe, id, visible, obligatoire = false) {
  montrer(groupe, visible);
  parId(id).disabled = !visible;
  parId(id).required = visible && obligatoire;
}

function animer(element) {
  element.classList.remove('reveal');
  void element.offsetWidth;
  element.classList.add('reveal');
}

function dessiner() {
  instrument({
    outil,
    cle: cle.value,
    inverse: operation === 'dechiffrer',
  });
}

function compteur() {
  parId('counter').textContent =
    Array.from(message.value).length.toLocaleString('fr-FR') +
    ' / ' +
    message.maxLength.toLocaleString('fr-FR');
}

function invalider() {
  requete?.abort();
  requete = null;
  donnees = null;

  montrer('answer', false);
  montrer('idle', true);
  montrer('error', false);

  for (const id of ['result-actions', 'verify', 'columns', 'flag-box']) {
    montrer(id, false);
  }

  parId('rows').replaceChildren();
  parId('recovered').textContent = '';
  parId('flag').textContent = '';
  parId('copy').disabled = true;
  parId('copy').textContent = 'Copier';
  parId('copy-flag').textContent = 'Copier le flag';
  parId('submit').disabled = false;
  parId('action').textContent = operations[operation][1];
  parId('status').textContent = '';

  compteur();
}

function estAnalyse() {
  return outil === 'casseur' || outil === 'bonus';
}

function interfaceOperation() {
  const config = outils[outil];
  const analyse = estAnalyse();
  const brute = operation === 'brute';
  const enc = operation === 'chiffrer';

  parId('operations').replaceChildren();

  for (const nom of config.ops) {
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.textContent = operations[nom][0];
    btn.setAttribute('aria-pressed', String(nom === operation));

    btn.addEventListener('click', () => {
      operation = nom;
      interfaceOperation();
    });

    parId('operations').append(btn);
  }

  montrer('operations', config.ops.length > 1);
  parId('form').classList.toggle('single-mode', config.ops.length === 1);
  parId('result-title').textContent = analyse ? 'Clé proposée' : 'Résultat';

  parId('empty-text').textContent = analyse
    ? 'La clé proposée apparaîtra ici.'
    : (enc ? 'Le texte chiffré apparaîtra ici.' : 'Le texte déchiffré apparaîtra ici.');

  parId('message-label').textContent = enc ? 'Message clair' : 'Message chiffré';
  message.maxLength = enc ? 10000 : 21000;

  message.placeholder = enc
    ? 'Écrivez votre message ici…'
    : 'Collez le texte chiffré ici…';

  if (!analyse) {
    parId('key-label').textContent = config.etiquette;
    parId('key-help').textContent = config.aide;
    cle.placeholder = 'Ex. ' + config.cle;
  }

  champ('key-group', 'key', !analyse && !brute, true);
  champ('length-group', 'length', outil === 'casseur', true);
  champ('method-group', 'method', outil === 'casseur');
  champ('hint-group', 'hint', brute);

  montrer('bonus-help', outil === 'bonus');
  montrer('format-group', analyse);

  parId('principle').textContent = config.principe;
  let formule = config.formule;

  if (brute) {
    parId('principle').textContent =
      'Les 25 décalages de 1 à 25 sont comparés. Un fragment connu peut aider à choisir le texte clair parmi les candidats.';
    formule = 'Clés testées = 1 … 25';
  }

  if (outil === 'casseur' && parId('method').value === 'profil') {
    parId('principle').textContent =
      'Pour chaque colonne, on compare les 26 décalages aux fréquences des lettres françaises. Le décalage le plus vraisemblable fournit une lettre de clé.';
    formule = '26 décalages comparés par colonne';
  }

  if (outil === 'vigenere' && operation === 'dechiffrer') {
    formule = 'M = (C − K) mod 26';
  }

  parId('formula').textContent = formule;

  invalider();
  dessiner();
}

function naviguer() {
  const demande = location.hash.slice(1);
  const disponibles = tp1
    ? ['cesar', 'substitution', 'transposition']
    : ['vigenere', 'casseur', 'bonus'];

  const nouveau = disponibles.includes(demande) ? demande : disponibles[0];
  if (nouveau === outil) return;

  outil = nouveau;
  operation = outils[outil].ops[0];

  const config = outils[outil];
  parId('title').textContent = config.titre;
  document.title = config.titre + ' · CryptoBox';
  parId('description').textContent = config.description;

  parId('plate-label').textContent =
    'FIG. ' +
    String(Object.keys(outils).indexOf(outil) + 1).padStart(2, '0') +
    ' / ' +
    config.figure.toUpperCase();

  document.querySelectorAll('nav [data-tool]').forEach(lien => {
    if (disponibles.includes(lien.dataset.tool)) {
      lien.href = '#' + lien.dataset.tool;
    }

    if (lien.dataset.tool === outil) {
      lien.setAttribute('aria-current', 'page');
    } else {
      lien.removeAttribute('aria-current');
    }
  });

  cle.value = outil === 'cesar' ? '3' : '';
  parId('method').value = 'dominante';
  parId('hint').value = '';
  parId('length').value = '';

  interfaceOperation();
  animer(document.querySelector('.hero-text'));
}

function valeurCopie() {
  if (!donnees) return '';
  if (!estAnalyse()) return donnees.resultat;

  const key = outil === 'bonus' ? donnees.resultat : donnees.cle;
  return format.value === 'bsd' ? 'BSD{' + key + '}' : key;
}

function erreur(texte) {
  parId('error').textContent = texte;
  montrer('error', true);
}

function afficher() {
  parId('result').textContent = valeurCopie();

  const infos = [];

  if (outil === 'cesar') infos.push('Clé ' + donnees.cle);
  if (donnees.essais) infos.push(donnees.essais + ' essais');
  if (donnees.note) infos.push(donnees.note);

  parId('meta').textContent = infos.join(' · ');

  montrer('idle', false);
  montrer('answer', true);
  montrer('result-actions', outil !== 'bonus');

  parId('copy').disabled = false;

  if (outil === 'casseur') {
    montrer('verify', true);
    montrer('columns', true);

    parId('verify').open = false;
    parId('columns').open = false;
    parId('recovered').textContent = donnees.resultat;

    const lignes = document.createDocumentFragment();

    for (const c of donnees.colonnes) {
      const tr = document.createElement('tr');

      for (const v of [c.colonne, c.extrait, c.dominante, c.decalage, c.lettre]) {
        const td = document.createElement('td');
        td.textContent = v;
        tr.append(td);
      }

      lignes.append(tr);
    }

    parId('rows').replaceChildren(lignes);
  }

  if (outil === 'vigenere' && operation === 'dechiffrer') {
    const flag = donnees.resultat.match(/BSD\{[^{}\r\n]+\}/);

    if (flag) {
      parId('flag').textContent = flag[0];
      montrer('flag-box', true);
    }
  }

  animer(parId('answer'));
  parId('status').textContent = 'Calcul terminé.';
}

parId('form').addEventListener('submit', async event => {
  event.preventDefault();
  invalider();

  const controle = new AbortController();
  requete = controle;

  parId('submit').disabled = true;
  parId('action').textContent = 'Calcul en cours…';

  try {
    const reponse = await fetch('/api/calcul', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      signal: controle.signal,
      body: JSON.stringify({
        algorithme: estAnalyse() ? 'vigenere' : outil,
        operation,
        message: message.value,
        cle: cle.value,
        indice: parId('hint').value,
        longueur: parId('length').value,
        methode: parId('method').value,
      }),
    });

    const objet = await reponse.json();

    if (requete !== controle) return;
    if (!reponse.ok) throw new Error(objet.erreur || 'Calcul impossible.');

    donnees = objet;
    afficher();
  } catch (e) {
    if (requete === controle) {
      erreur(
        e instanceof TypeError
          ? 'Connexion impossible. Vérifiez que le serveur Python est lancé.'
          : e.message
      );
    }
  } finally {
    if (requete === controle) {
      requete = null;
      parId('submit').disabled = false;
      parId('action').textContent = operations[operation][1];
    }
  }
});

for (const id of ['message', 'key', 'hint', 'length']) {
  parId(id).addEventListener('input', () => {
    invalider();
    if (id === 'key') dessiner();
  });
}

parId('method').addEventListener('change', interfaceOperation);

format.addEventListener('change', () => {
  if (donnees) {
    parId('result').textContent = valeurCopie();
    parId('copy').textContent = 'Copier';
  }
});

parId('example').addEventListener('click', () => {
  const c = outils[outil];

  message.value = estAnalyse()
    ? exempleAnalyse
    : (operation === 'chiffrer' ? c.clair : c.chiffre);

  cle.value = c.cle || '';
  parId('hint').value = '';

  if (outil === 'casseur') parId('length').value = '4';

  invalider();
  dessiner();
});

parId('clear').addEventListener('click', () => {
  for (const id of ['message', 'key', 'hint', 'length']) {
    parId(id).value = '';
  }

  invalider();
  dessiner();
  message.focus();
});

parId('reuse').addEventListener('click', () => {
  message.value = donnees.resultat;
  invalider();
  message.focus();
});

async function copier(texte, bouton) {
  try {
    await navigator.clipboard.writeText(texte);
    bouton.textContent = 'Copié';
    parId('status').textContent = 'Texte copié.';
  } catch {
    erreur('Sélectionnez le résultat et utilisez Ctrl+C ou la commande Copier de votre appareil.');
  }
}

parId('copy').addEventListener('click', () => {
  copier(valeurCopie(), parId('copy'));
});

parId('copy-flag').addEventListener('click', () => {
  copier(parId('flag').textContent, parId('copy-flag'));
});

parId('guide-button').addEventListener('click', () => {
  parId('guide').showModal();
});

parId('close-guide').addEventListener('click', () => {
  parId('guide').close();
});

window.addEventListener('hashchange', naviguer);
naviguer();