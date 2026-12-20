const parId = id => document.getElementById(id);

const SEUIL = 0.60;

const sections = [
    ...document.querySelectorAll("#operation > section")
];

const liens = [
    ...document.querySelectorAll(".tp3-menu a")
];

let scores = [];

let modeExempleScores = false;
let modeExempleMessage = false;
let modeExempleCode = false;
let modeExempleRapport = false;


// ==========================================
// 1. NAVIGATION
// ==========================================

function afficherOperation() {

    const id = location.hash.slice(1);

    const actif = sections.find(
        section => section.id === id
    ) || sections[0];

    if (!actif) return;

    sections.forEach(section => {
        section.hidden = section !== actif;
    });

    liens.forEach(lien => {

        if (lien.hash === "#" + actif.id) {

            lien.setAttribute(
                "aria-current",
                "page"
            );

        } else {

            lien.removeAttribute("aria-current");

        }

    });

}

window.addEventListener(
    "hashchange",
    afficherOperation
);

afficherOperation();


// ==========================================
// 2. GESTION DES EVENEMENTS
// ==========================================

function evenement(id, type, action) {

    const element = parId(id);

    if (element) {

        element.addEventListener(type, action);

    } else {

        console.warn("Element introuvable :", id);

    }

}


// ==========================================
// 3. AFFICHAGE DES IMAGES IMPORTEES
// ==========================================

function afficherImages(fichiers, conteneur) {

    conteneur.replaceChildren();

    for (const fichier of fichiers) {

        if (!fichier.type.startsWith("image/")) {

            continue;

        }

        const bloc = document.createElement("div");

        bloc.style.display = "inline-block";
        bloc.style.margin = "12px";
        bloc.style.verticalAlign = "top";

        const image = document.createElement("img");

        const url = URL.createObjectURL(fichier);

        image.src = url;
        image.alt = fichier.name;

        image.style.width = "180px";
        image.style.maxWidth = "100%";
        image.style.borderRadius = "6px";
        image.style.border = "1px solid #cccccc";

        image.onload = () => {

            URL.revokeObjectURL(url);

        };

        image.onerror = () => {

            URL.revokeObjectURL(url);

            bloc.textContent = "Image illisible.";

        };

        const titre = document.createElement("p");

        titre.textContent = fichier.name;

        bloc.append(image, titre);

        conteneur.appendChild(bloc);

    }

}


evenement("trace-file", "change", event => {

    afficherImages(
        event.target.files,
        parId("trace-preview")
    );

});


evenement("suspects-files", "change", event => {

    afficherImages(
        event.target.files,
        parId("suspects-preview")
    );

});


// ==========================================
// 4. IMAGES ILLUSTRATIVES DE DEMONSTRATION
// ==========================================

function creerImageExemple(titre, variante = 0) {

    const bloc = document.createElement("div");

    bloc.style.display = "inline-block";
    bloc.style.margin = "12px";
    bloc.style.verticalAlign = "top";

    const canvas = document.createElement("canvas");

    canvas.width = 180;
    canvas.height = 220;

    canvas.style.width = "180px";
    canvas.style.maxWidth = "100%";
    canvas.style.border = "1px solid #cccccc";
    canvas.style.borderRadius = "6px";

    const ctx = canvas.getContext("2d");

    ctx.fillStyle = "#f5f5f5";

    ctx.fillRect(0, 0, 180, 220);

    ctx.save();

    ctx.beginPath();
    ctx.rect(8, 8, 164, 174);
    ctx.clip();

    ctx.translate(90, 90);

    if (variante === 0) {

        ctx.translate(35, -25);
        ctx.rotate(-0.45);

    } else {

        ctx.rotate((variante - 3) * 0.12);

    }

    ctx.strokeStyle = "#303030";
    ctx.lineWidth = 1.6;
    ctx.lineCap = "round";

    // Motifs illustratifs pour tester
    // uniquement l'affichage.

    for (let i = 1; i <= 15; i++) {

        const rayon = i * 5;

        ctx.beginPath();

        for (
            let angle = 0;
            angle <= Math.PI * 2 + 0.04;
            angle += 0.04
        ) {

            const deformation =
                1 + 0.08 *
                Math.sin(angle * 3 + variante);

            const x =
                rayon *
                Math.cos(angle) *
                deformation;

            const y =
                rayon *
                1.35 *
                Math.sin(angle);

            if (angle === 0) {

                ctx.moveTo(x, y);

            } else {

                ctx.lineTo(x, y);

            }

        }

        ctx.closePath();

        ctx.stroke();

    }

    ctx.restore();

    // Illustration d'une trace incomplete.

    if (variante === 0) {

        ctx.fillStyle = "#f5f5f5";

        ctx.fillRect(0, 0, 42, 182);

        ctx.beginPath();

        ctx.ellipse(
            105, 70,
            18, 12,
            0, 0, Math.PI * 2
        );

        ctx.fill();

        ctx.beginPath();

        ctx.ellipse(
            135, 140,
            13, 18,
            0, 0, Math.PI * 2
        );

        ctx.fill();

    }

    ctx.fillStyle = "#ffffff";

    ctx.fillRect(0, 182, 180, 38);

    ctx.fillStyle = "#333333";

    ctx.font = "11px Arial";

    ctx.textAlign = "center";

    ctx.fillText(

        variante === 0
            ? "TRACE PARTIELLE"
            : "MOTIF ILLUSTRATIF",

        90,
        197

    );

    ctx.font = "10px Arial";

    ctx.fillText(
        "DEMONSTRATION",
        90,
        211
    );

    const texte = document.createElement("p");

    texte.textContent = titre;

    bloc.append(canvas, texte);

    return bloc;

}


// ==========================================
// 5. EXEMPLE DE LA TRACE
// ==========================================

evenement("example-trace", "click", () => {

    parId("trace-file").value = "";

    const conteneur = parId("trace-preview");

    conteneur.replaceChildren();

    conteneur.appendChild(

        creerImageExemple(
            "Trace de demonstration",
            0
        )

    );

    const note = document.createElement("p");

    note.textContent =
        "Illustration de demonstration.";

    conteneur.appendChild(note);

});


// ==========================================
// 6. EXEMPLE DU CARNET
// ==========================================

evenement("example-suspects", "click", () => {

    parId("suspects-files").value = "";

    const conteneur = parId("suspects-preview");

    conteneur.replaceChildren();

    const exemples = [

        "Fiche A — CLE",

        "Fiche B — TEST",

        "Fiche C — DEMO",

        "Fiche D — LUNE",

        "Fiche E — SOLEIL"

    ];

    exemples.forEach((titre, index) => {

        conteneur.appendChild(

            creerImageExemple(
                titre,
                index + 1
            )

        );

    });

    const note = document.createElement("p");

    note.textContent =
        "Carnet fictif de demonstration.";

    conteneur.appendChild(note);

});


// ==========================================
// 7. EFFACER LES IMAGES
// ==========================================

evenement("clear-images", "click", () => {

    parId("trace-file").value = "";

    parId("suspects-files").value = "";

    parId("trace-preview").replaceChildren();

    parId("suspects-preview").replaceChildren();

});


// ==========================================
// 8. TABLEAU DES SCORES
// ==========================================

function afficherScores() {

    const tableau = parId("score-table");

    tableau.replaceChildren();

    scores.sort(
        (a, b) => b.score - a.score
    );

    parId("score-mode").textContent =

        modeExempleScores

            ? "Mode Exemple : scores fictifs."

            : scores.length > 0

                ? "Scores saisis par l'utilisateur."

                : "";

    for (const ligne of scores) {

        const tr = document.createElement("tr");

        const depasse = ligne.score > SEUIL;

        const valeurs = [

            ligne.team,

            ligne.cle,

            String(ligne.score),

            depasse ? "Oui" : "Non"

        ];

        valeurs.forEach((valeur, index) => {

            const td = document.createElement("td");

            td.textContent = valeur;

            td.style.padding = "12px";

            td.style.textAlign = "center";

            td.style.borderBottom =
                "1px solid #dddddd";

            if (index === 3) {

                td.style.color = depasse
                    ? "#176b40"
                    : "#a52a2a";

                td.style.fontWeight = "bold";

            }

            tr.appendChild(td);

        });

        tableau.appendChild(tr);

    }

    analyserScores();

}


// ==========================================
// 9. ANALYSE DES SCORES
// ==========================================

function analyserScores() {

    const resultat = parId("score-result");

    resultat.textContent = "";

    resultat.style.whiteSpace = "pre-wrap";

    if (scores.length === 0) {

        resultat.textContent =
            "Aucun score disponible.";

        return;

    }

    const maximum = Math.max(

        ...scores.map(ligne => ligne.score)

    );

    const nombre = scores.filter(

        ligne => ligne.score > SEUIL

    ).length;

    resultat.textContent =

        "Nombre de scores : " +
        scores.length +

        "\nScore maximal : " +
        maximum +

        "\nSeuil utilise : " +
        SEUIL.toFixed(2) +

        "\nNombre de scores depassant le seuil : " +
        nombre;

    if (nombre === 0) {

        resultat.textContent +=

            "\nAucun score ne depasse le seuil.";

        resultat.textContent +=

            "\nVerifiez que le carnet est complet " +
            "avant de conclure.";

    }

    if (modeExempleScores) {

        resultat.textContent +=

            "\nResultats fictifs de demonstration.";

    }

}


// ==========================================
// 10. AJOUTER UN SCORE
// ==========================================

evenement("score-form", "submit", event => {

    event.preventDefault();

    const team = parId("team").value.trim();

    const cle = parId("key").value
        .trim()
        .toUpperCase();

    const valeur = parId("score").value;

    const score = Number(valeur);

    if (!team || !/^[A-Z]+$/.test(cle)) {

        alert(
            "Veuillez saisir une team et une cle valide."
        );

        return;

    }

    if (

        valeur === "" ||

        !Number.isFinite(score) ||

        score < -1 ||

        score > 1

    ) {

        alert(
            "Le score doit etre compris entre -1 et 1."
        );

        return;

    }

    if (modeExempleScores) {

        scores = [];

        modeExempleScores = false;

    }

    scores = scores.filter(

        ligne => ligne.team !== team

    );

    scores.push({

        team: team,

        cle: cle,

        score: score

    });

    afficherScores();

    event.target.reset();

});


// ==========================================
// 11. EXEMPLE DES SCORES
// ==========================================

evenement("example-scores", "click", () => {

    if (

        scores.length > 0 &&

        !modeExempleScores &&

        !confirm("Remplacer les scores actuels ?")

    ) {

        return;

    }

    modeExempleScores = true;

    scores = [

        {
            team: "Fiche A",
            cle: "CLE",
            score: 0.85
        },

        {
            team: "Fiche B",
            cle: "TEST",
            score: 0.54
        },

        {
            team: "Fiche C",
            cle: "DEMO",
            score: 0.42
        },

        {
            team: "Fiche D",
            cle: "LUNE",
            score: 0.31
        },

        {
            team: "Fiche E",
            cle: "SOLEIL",
            score: 0.18
        }

    ];

    afficherScores();

});


// ==========================================
// 12. EFFACER LES SCORES
// ==========================================

evenement("clear-scores", "click", () => {

    scores = [];

    modeExempleScores = false;

    afficherScores();

});


// ==========================================
// 13. NORMALISATION
// ==========================================

function normaliser(texte) {

    return texte

        .toUpperCase()

        .replace(/Œ/g, "OE")

        .replace(/Æ/g, "AE")

        .normalize("NFD")

        .replace(/[\u0300-\u036f]/g, "");

}


// ==========================================
// 14. DECHIFFREMENT VIGENERE
// ==========================================

function vigenereDechiffrer(message, cle) {

    message = normaliser(message);

    cle = normaliser(cle).trim();

    if (!/^[A-Z]+$/.test(cle)) {

        throw new Error(
            "La cle doit contenir uniquement des lettres."
        );

    }

    let resultat = "";

    let indice = 0;

    for (const caractere of message) {

        if (caractere >= "A" && caractere <= "Z") {

            const c =
                caractere.charCodeAt(0) - 65;

            const k =

                cle.charCodeAt(
                    indice % cle.length
                ) - 65;

            const m = (c - k + 26) % 26;

            resultat += String.fromCharCode(
                m + 65
            );

            indice++;

        } else {

            resultat += caractere;

        }

    }

    return resultat;

}


// ==========================================
// 15. EXTRACTION DU CODE
// ==========================================

function extraireCode(message) {

    const recherche = normaliser(message)

        .trim()

        .match(

            /\bLE\s+CODE\s+EST\s+([A-Z0-9_-]+)[.!?]?\s*$/

        );

    return recherche ? recherche[1] : "";

}


function afficherCode(code) {

    parId("code").textContent = code;

    parId("flag").textContent =
        "BSD{" + code + "}";

    parId("reponse").value = code;

}


function effacerResultats() {

    parId("resultat").textContent = "";

    parId("clair").value = "";

    parId("code").textContent = "";

    parId("flag").textContent = "";

    parId("reponse").value = "";

}


// ==========================================
// 16. BOUTON DECHIFFRER
// ==========================================

evenement("decrypt-form", "submit", event => {

    event.preventDefault();

    effacerResultats();

    try {

        const message = parId("message").value;

        const cle = parId("cle").value;

        if (!message.trim()) {

            throw new Error(
                "Veuillez saisir un message."
            );

        }

        const resultat = vigenereDechiffrer(

            message,

            cle

        );

        parId("resultat").textContent = resultat;

        parId("clair").value = resultat;

        modeExempleCode = modeExempleMessage;

        const code = extraireCode(resultat);

        if (code) {

            afficherCode(code);

        }

    } catch (erreur) {

        parId("resultat").textContent =
            erreur.message;

    }

});


// ==========================================
// 17. EXEMPLE VIGENERE
// ==========================================

evenement("example", "click", () => {

    modeExempleMessage = true;

    modeExempleCode = false;

    parId("message").value =
        "NP GQOI GDX NFRG";

    parId("cle").value = "CLE";

    effacerResultats();

});


["message", "cle"].forEach(id => {

    evenement(id, "input", () => {

        modeExempleMessage = false;

        modeExempleCode = false;

        effacerResultats();

    });

});


// ==========================================
// 18. EFFACER LE DECHIFFREMENT
// ==========================================

evenement("clear-decrypt", "click", () => {

    modeExempleMessage = false;

    modeExempleCode = false;

    parId("message").value = "";

    parId("cle").value = "";

    effacerResultats();

});


// ==========================================
// 19. BOUTON EXTRAIRE LE CODE
// ==========================================

evenement("extract-code", "click", () => {

    const message = parId("clair").value;

    const code = extraireCode(message);

    if (code) {

        afficherCode(code);

    } else {

        parId("code").textContent =
            "Aucun code trouve.";

        parId("flag").textContent = "";

        parId("reponse").value = "";

    }

});


evenement("clair", "input", () => {

    modeExempleCode = false;

    parId("code").textContent = "";

    parId("flag").textContent = "";

    parId("reponse").value = "";

});


// ==========================================
// 20. EXEMPLE EXTRACTION DU CODE
// ==========================================

evenement("example-code", "click", () => {

    modeExempleCode = true;

    parId("clair").value =
        "LE CODE EST LUNE.";

    parId("code").textContent = "";

    parId("flag").textContent = "";

    parId("reponse").value = "";

});


// ==========================================
// 21. COPIER LE CODE
// ==========================================

evenement("copy-code", "click", async () => {

    const code = parId("code").textContent;

    if (!/^[A-Z0-9_-]+$/.test(code)) {

        alert("Aucun code valide a copier.");

        return;

    }

    try {

        await navigator.clipboard.writeText(code);

        alert("Code copie : " + code);

    } catch {

        alert(
            "Copiez manuellement le code affiche."
        );

    }

});


// ==========================================
// 22. GENERATION DU RAPPORT
// ==========================================

function genererRapport() {

    const demonstration =

        modeExempleScores ||

        modeExempleMessage ||

        modeExempleCode ||

        modeExempleRapport;

    let rapport =
        "## TP4 — L'interro a fuite\n\n";

    if (demonstration) {

        rapport +=

            "> RAPPORT DE DEMONSTRATION : " +

            "les donnees fictives ne constituent pas " +

            "les resultats reels de l'enquete.\n\n";

    }

    rapport += "### Objectif\n\n";

    rapport +=

        "Exploiter les scores de comparaison " +

        "et dechiffrer le message de Vigenere.\n\n";

    rapport += "### Tableau des scores\n\n";

    rapport += "Seuil utilise : 0,60.\n\n";

    rapport +=

        "| Team | Cle | Score | Seuil depasse |\n";

    rapport +=

        "|---|---|---:|---|\n";

    for (const ligne of scores) {

        const team = ligne.team.replace(

            /[|\r\n]/g,

            " "

        );

        rapport +=

            `| ${team} | ` +

            `${ligne.cle} | ` +

            `${ligne.score} | ` +

            `${ligne.score > SEUIL ? "Oui" : "Non"} |\n`;

    }

    rapport += "\n### Analyse des scores\n\n";

    if (scores.length > 0) {

        const maximum = Math.max(

            ...scores.map(ligne => ligne.score)

        );

        const nombre = scores.filter(

            ligne => ligne.score > SEUIL

        ).length;

        rapport +=

            "- Nombre de scores : " +

            scores.length + "\n";

        rapport +=

            "- Score maximal : " +

            maximum + "\n";

        rapport +=

            "- Seuil utilise : 0,60\n";

        rapport +=

            "- Nombre de scores depassant le seuil : " +

            nombre + "\n";

    } else {

        rapport +=

            "Aucun score disponible.\n";

    }

    rapport +=

        "\n### Dechiffrement de Vigenere\n\n";

    rapport +=

        "**Message chiffre :**\n\n" +

        parId("message").value +

        "\n\n";

    rapport +=

        "**Cle utilisee :** " +

        parId("cle").value +

        "\n\n";

    rapport +=

        "**Message clair :**\n\n" +

        parId("clair").value +

        "\n\n";

    rapport +=

        "### Piege rencontre\n\n";

    rapport +=

        (parId("piege").value || "A completer") +

        "\n\n";

    rapport +=

        "### Explication du piege\n\n";

    rapport +=

        (parId("explication").value || "A completer") +

        "\n\n";

    rapport +=

        "### Reponse finale\n\n";

    rapport +=

        (parId("reponse").value || "A completer") +

        "\n\n";

    parId("rapport-text").value = rapport;

    return rapport;

}


// ==========================================
// 23. EXEMPLE DU RAPPORT
// ==========================================

evenement("example-report", "click", () => {

    modeExempleRapport = true;

    parId("piege").value = "Faux jumeau";

    parId("explication").value =

        "Exemple pedagogique : le seuil utilise " +

        "est strictement superieur a 0,60. " +

        "Les scores de demonstration sont fictifs.";

    parId("reponse").value = "LUNE";

    genererRapport();

});


// ==========================================
// 24. BOUTON GENERER LE RAPPORT
// ==========================================

evenement("generate", "click", () => {

    genererRapport();

});


// ==========================================
// 25. TELECHARGEMENT DU RAPPORT
// ==========================================

evenement("download", "click", () => {

    const rapport = genererRapport();

    const fichier = new Blob(

        [rapport],

        {

            type: "text/markdown;charset=utf-8"

        }

    );

    const url = URL.createObjectURL(fichier);

    const lien = document.createElement("a");

    lien.href = url;

    const demonstration =

        modeExempleScores ||

        modeExempleMessage ||

        modeExempleCode ||

        modeExempleRapport;

    lien.download = demonstration

        ? "exemple_rapport_tp4.md"

        : "rapport_tp4.md";

    document.body.appendChild(lien);

    lien.click();

    lien.remove();

    setTimeout(

        () => URL.revokeObjectURL(url),

        1000

    );

});


// ==========================================
// 26. EFFACER LE RAPPORT
// ==========================================

evenement("clear-report", "click", () => {

    modeExempleRapport = false;

    parId("piege").value = "";

    parId("explication").value = "";

    parId("reponse").value = "";

    parId("rapport-text").value = "";

});


// ==========================================
// 27. INITIALISATION
// ==========================================

afficherScores();

console.log("TP4 initialise correctement.");