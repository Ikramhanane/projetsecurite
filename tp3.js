const formulaires = [...document.querySelectorAll("#operation form")];
const liens = [...document.querySelectorAll(".tp3-menu a")];

async function envoyer(url, corps, entetes) {
  const reponse = await fetch(url, {method: "POST", headers: entetes, body: corps});
  const donnees = await reponse.json();
  if (!reponse.ok) throw new Error(donnees.erreur || "Le calcul a échoué.");
  return donnees;
}

function calcul(operation, champs = {}) {
  return envoyer("/api/calcul", JSON.stringify({algorithme: "tp3", operation, ...champs}),
                 {"Content-Type": "application/json"});
}

function afficherOperation() {
  const id = location.hash.slice(1);
  const actif = formulaires.find(formulaire => formulaire.id === id) || formulaires[0];
  for (const formulaire of formulaires) formulaire.hidden = formulaire !== actif;
  for (const lien of liens) {
    if (lien.hash === "#" + actif.id) lien.setAttribute("aria-current", "page");
    else lien.removeAttribute("aria-current");
  }
}

function resultatCles(k) {
  return [
    `n = ${k.p} × ${k.q} = ${k.n}`,
    `φ = (${k.p} − 1) × (${k.q} − 1) = ${k.phi}`,
    `d = ${k.d}   →   (${k.e} × ${k.d}) mod ${k.phi} = 1`,
    `Clé publique (n, e) = (${k.n}, ${k.e})`,
    `Clé privée (n, d) = (${k.n}, ${k.d})`
  ].join("\n");
}

async function factorisation(champs) {
  const blocs = champs.message.trim();
  if (blocs && !champs.e) throw new Error("Ajoutez e pour déchiffrer les blocs.");
  const k = await calcul("factoriser", {n: champs.n, e: champs.e});
  if (k.d === undefined) {
    return `n = ${k.n} = ${k.p} × ${k.q}\np = ${k.p}, q = ${k.q}\nφ = ${k.phi}`;
  }
  let resultat = resultatCles(k);
  if (blocs) {
    const lecture = await calcul("dechiffrer_mot", {n: k.n, d: k.d, message: blocs});
    resultat += `\nValeurs des lettres : ${lecture.sorties.join(" ")}\nMot déchiffré : ${lecture.resultat}`;
  }
  return resultat;
}

async function transformer(operation, champs) {
  const chiffrement = operation === "chiffrer";
  if (champs.format === "nombre") {
    const r = await calcul(operation, {...champs, valeur: champs.message});
    const exposant = chiffrement ? champs.e : champs.d;
    return `${champs.message.trim()}^${exposant} mod ${champs.n} = ${r.resultat}`;
  }
  const r = await calcul(operation + "_mot", champs);
  if (chiffrement) {
    return `Mot : ${champs.message.trim().toUpperCase()}\nValeurs des lettres : ${r.entrees.join(" ")}\nBlocs chiffrés : ${r.resultat}`;
  }
  return `Blocs : ${r.entrees.join(" ")}\nValeurs des lettres : ${r.sorties.join(" ")}\nMot déchiffré : ${r.resultat}`;
}

function comparaison(r, etiquetteA, etiquetteB, objet) {
  const bilan = r.identiques ? `${objet} identiques.` : `${objet} différents.`;
  return `${etiquetteA} : ${r.original}\n${etiquetteB} : ${r.recu}\n${bilan}`;
}

async function traiterFichiers(formulaire, action) {
  const premier = formulaire.elements.premier.files[0];
  if (!premier) throw new Error("Choisissez le premier fichier.");
  const entetes = {"Content-Type": "application/octet-stream"};
  if (action !== "comparer") {
    const r = await envoyer("/api/fichier", premier, entetes);
    return `${premier.name}\nSHA-256 : ${r.empreinte}`;
  }
  const second = formulaire.elements.second.files[0];
  if (!second) throw new Error("Choisissez aussi le deuxième fichier.");
  // Le serveur lit d’abord premier.size octets, puis les octets du second fichier.
  entetes["X-Taille-Premier"] = String(premier.size);
  const r = await envoyer("/api/comparer-fichiers", new Blob([premier, second]), entetes);
  return comparaison(r, premier.name, second.name, "Fichiers");
}

async function executer(formulaire, action) {
  const champs = Object.fromEntries(new FormData(formulaire));
  switch (formulaire.id) {
    case "cles":
      return resultatCles(await calcul("cles", champs));
    case "factoriser":
      return factorisation(champs);
    case "inverse": {
      const r = await calcul("inverse", champs);
      return `d = ${r.d}\nVérification : (${r.e} × ${r.d}) mod ${r.phi} = 1`;
    }
    case "chiffrer":
    case "dechiffrer":
      return transformer(formulaire.id, champs);
    case "texte": {
      if (action === "comparer") {
        const r = await calcul("empreintes", champs);
        return comparaison(r, "Premier texte", "Deuxième texte", "Textes");
      }
      const r = await calcul("empreinte_texte", {message: champs.original});
      return "SHA-256 : " + r.resultat;
    }
    case "fichiers":
      return traiterFichiers(formulaire, action);
    case "bonus": {
      if (action === "verifier") {
        if (!/^[A-Z]{4}$/.test(champs.candidat)) throw new Error("Entrez quatre lettres de A à Z.");
        const r = await calcul("empreinte_texte", {message: champs.candidat});
        const cible = (await calcul("voir_defi")).empreinte;
        return `SHA-256 : ${r.resultat}\n` + (r.resultat === cible ? "Le mot correspond." : "Empreinte différente.");
      }
      const r = await calcul("resoudre_defi");
      return `Mot retrouvé : ${r.mot}\nEssais : ${r.essais}\nSHA-256 : ${r.empreinte}`;
    }
  }
}

for (const formulaire of formulaires) {
  const sortie = formulaire.querySelector("output");
  formulaire.addEventListener("input", () => { sortie.textContent = ""; });
  formulaire.addEventListener("submit", async (event) => {
    event.preventDefault();
    const boutons = [...formulaire.querySelectorAll("button")];
    const action = event.submitter?.value;
    for (const bouton of boutons) bouton.disabled = true;
    sortie.removeAttribute("data-erreur");
    sortie.textContent = "Calcul en cours…";
    try {
      sortie.textContent = await executer(formulaire, action);
    } catch (erreur) {
      sortie.setAttribute("data-erreur", "");
      sortie.textContent = erreur.message;
    } finally {
      for (const bouton of boutons) bouton.disabled = false;
    }
  });
}

for (const id of ["chiffrer", "dechiffrer"]) {
  const formulaire = document.getElementById(id);
  const champs = formulaire.elements;
  const valeurs = {mot: champs.message.value, nombre: id === "chiffrer" ? "9" : "14"};
  let precedent = "mot";
  champs.format.addEventListener("change", () => {
    const format = champs.format.value;
    valeurs[precedent] = champs.message.value;
    champs.message.value = valeurs[format];
    precedent = format;
    const titre = format === "nombre" ? "Nombre à " + id : (id === "chiffrer" ? "Mot à chiffrer" : "Blocs chiffrés du mot");
    formulaire.querySelector(".etiquette-message").textContent = titre;
  });
}

document.querySelector('[data-exemple="public"]').onclick = () => {
  const f = document.getElementById("factoriser");
  f.elements.n.value = "30227";
  f.elements.e.value = "19";
  f.elements.message.value = "5415 10994 22435 15829 3090 3090 20740 3090";
  f.querySelector("details").open = true;
  f.querySelector("output").textContent = "";
};

document.querySelector('[data-exemple="prive"]').onclick = () => {
  const f = document.getElementById("dechiffrer");
  f.elements.n.value = "16999";
  f.elements.d.value = "14753";
  if (f.elements.format.value !== "mot") {
    f.elements.format.value = "mot";
    f.elements.format.dispatchEvent(new Event("change"));
  }
  f.elements.message.value = "16986 15759 7690 7556 16986 16986 13065 12079";
  f.querySelector("output").textContent = "";
};

window.addEventListener("hashchange", afficherOperation);
afficherOperation();
const bonus = document.getElementById("bonus");
try {
  bonus.elements.cible.value = (await calcul("voir_defi")).empreinte;
} catch (erreur) {
  bonus.querySelector("output").textContent = erreur.message;
}