"""Algorithmes de cryptographie classique utilisés dans les deux ateliers."""

from collections import Counter
from math import log
from string import ascii_uppercase
from unicodedata import category, normalize

ALPHABET = ascii_uppercase


def normaliser(texte):
    """Unifie les lettres latines. Les espaces et la ponctuation restent en place."""
    if not isinstance(texte, str) or not texte:
        raise ValueError("Saisissez un message.")

    caracteres = []

    for caractere in normalize("NFC", texte):
        decompose = normalize("NFD", caractere)
        base = decompose[0].upper()

        if (
            base in ALPHABET
            and len(base) == 1
            and all(category(c) == "Mn" for c in decompose[1:])
        ):
            caracteres.append(base)
        elif caractere in "œŒæÆ":
            caracteres.append("OE" if caractere in "œŒ" else "AE")
        else:
            caracteres.append(caractere)

    return "".join(caracteres)


def mot_cle(cle):
    if not isinstance(cle, str) or not cle:
        raise ValueError("Saisissez un mot-clé.")

    cle = normaliser(cle)

    if any(c not in ALPHABET for c in cle):
        raise ValueError("Le mot-clé doit contenir uniquement des lettres de A à Z.")

    return cle


def lettres_seules(texte):
    return "".join(c for c in texte if c in ALPHABET)


def cesar_chiffrer(message, cle):
    decalage = int(cle) % 26
    rotation = ALPHABET[decalage:] + ALPHABET[:decalage]
    return normaliser(message).translate(str.maketrans(ALPHABET, rotation))


def cesar_dechiffrer(message, cle):
    return cesar_chiffrer(message, -int(cle))


def cesar_force_brute(message):
    message = normaliser(message)

    if not lettres_seules(message):
        raise ValueError("Ajoutez au moins une lettre pour tester les clés.")

    return [
        {"cle": cle, "texte": cesar_dechiffrer(message, cle)}
        for cle in range(1, 26)
    ]


# Petit lexique pédagogique, à enrichir.
MOTS_CONNUS = {
    "BONJOUR",
    "SALUT",
    "MERCI",
    "ATTAQUE",
    "MESSAGE",
    "SECRET",
    "SECURITE",
    "CRYPTOGRAPHIE",
    "ORDINATEUR",
    "PROGRAMMATION",
    "PYTHON",
    "RENDEZVOUS",
    "BRAVO",
    "FELICITATIONS",
}

# Fréquences approximatives des lettres en français, dans l'ordre A à Z.
FREQUENCES = (
    8.15, 0.97, 3.15, 3.73, 17.39, 1.12, 0.97,
    0.85, 7.31, 0.45, 0.02, 5.69, 2.87, 7.12,
    5.28, 2.80, 1.21, 6.64, 8.14, 7.22, 6.38,
    1.64, 0.03, 0.41, 0.28, 0.15,
)


def score_francais(message):
    """Un score élevé indique un candidat plus plausible."""
    message = lettres_seules(message)
    longueur = len(message)
    ecart = 0

    for lettre, frequence in zip(ALPHABET, FREQUENCES):
        attendu = longueur * frequence / 100
        observe = message.count(lettre)
        ecart += (observe - attendu) ** 2 / attendu

    bonus_mots = sum(
        len(mot) ** 2
        for mot in MOTS_CONNUS
        if mot in message
    )

    mot_exact = message in MOTS_CONNUS
    return mot_exact, bonus_mots, -ecart


def proposer_cesar(message, indice=""):
    """Teste les 25 clés. L'indice est un fragment connu du texte clair."""
    candidats = cesar_force_brute(message)

    if indice:
        indice = normaliser(indice)

    def classement(candidat):
        texte = candidat["texte"]
        contient_indice = bool(indice and indice in texte)
        return contient_indice, *score_francais(texte)

    meilleur = max(candidats, key=classement)

    if indice:
        correspondances = sum(
            indice in candidat["texte"]
            for candidat in candidats
        )

        if correspondances == 1:
            note = (
                "Un seul candidat contient votre indice. "
                "Vérifiez néanmoins le sens du message."
            )
        elif correspondances == 0:
            note = (
                "Aucun candidat ne contient votre indice. "
                "La proposition repose sur un classement linguistique."
            )
        else:
            note = (
                "Plusieurs candidats contiennent votre indice. "
                "La proposition reste incertaine."
            )
    else:
        note = (
            "Proposition automatique non garantie, surtout pour "
            "un mot court, un nom propre ou des lettres aléatoires."
        )

    return {
        "resultat": meilleur["texte"],
        "cle": meilleur["cle"],
        "essais": 25,
        "note": note,
    }


def verifier_cle_substitution(cle):
    cle = mot_cle(cle)

    if len(cle) != 26 or set(cle) != set(ALPHABET):
        raise ValueError(
            "L’alphabet de substitution doit contenir chacune des 26 lettres "
            "une seule fois."
        )

    return cle


def substitution_chiffrer(message, cle):
    alphabet_secret = verifier_cle_substitution(cle)
    return normaliser(message).translate(str.maketrans(ALPHABET, alphabet_secret))


def substitution_dechiffrer(message, cle):
    alphabet_secret = verifier_cle_substitution(cle)
    return normaliser(message).translate(str.maketrans(alphabet_secret, ALPHABET))


def ordre_colonnes(cle):
    cle = mot_cle(cle)
    # Le tri stable conserve l'ordre gauche-droite des lettres identiques.
    return sorted(range(len(cle)), key=cle.__getitem__)


def replacer_lettres(modele, lettres):
    """Replace les lettres dans les positions A–Z, puis ajoute le remplissage."""
    flux = iter(lettres)
    return "".join(next(flux) if c in ALPHABET else c for c in modele) + "".join(flux)


def transposition_chiffrer(message, cle):
    message = normaliser(message)
    ordre = ordre_colonnes(cle)
    largeur = len(ordre)
    lettres = lettres_seules(message)

    grille = lettres + "X" * (-len(lettres) % largeur)
    chiffre = "".join(grille[i::largeur] for i in ordre)

    return replacer_lettres(message, chiffre)


def transposition_dechiffrer(message, cle):
    message = normaliser(message)
    ordre = ordre_colonnes(cle)
    lettres = lettres_seules(message)

    if len(lettres) % len(ordre):
        raise ValueError(
            "Le nombre de lettres du chiffré doit être un multiple "
            "de la longueur du mot-clé."
        )

    hauteur = len(lettres) // len(ordre)
    colonnes = [""] * len(ordre)

    for rang, colonne in enumerate(ordre):
        colonnes[colonne] = lettres[rang * hauteur:(rang + 1) * hauteur]

    clair = "".join("".join(ligne) for ligne in zip(*colonnes))
    return replacer_lettres(message, clair)


def _vigenere(message, cle, sens):
    decalages = [ALPHABET.index(c) for c in mot_cle(cle)]
    rang = 0
    resultat = []

    for c in normaliser(message):
        if c in ALPHABET:
            k = decalages[rang % len(decalages)]
            c = ALPHABET[(ALPHABET.index(c) + sens * k) % 26]
            rang += 1

        resultat.append(c)

    return "".join(resultat)


def vigenere_chiffrer(message, cle):
    return _vigenere(message, cle, 1)


def vigenere_dechiffrer(message, cle):
    return _vigenere(message, cle, -1)


# Log-probabilités utilisées par le profil français et par le bonus.
LOG_FR = tuple(log(f / sum(FREQUENCES)) for f in FREQUENCES)


def analyser_colonnes(lettres, longueur, methode):
    details = []
    vraisemblance = 0.0

    for position in range(longueur):
        colonne = lettres[position::longueur]
        comptes = Counter(colonne)
        dominante = max(ALPHABET, key=lambda c: comptes[c])
        effectifs = [(ALPHABET.index(c), n) for c, n in comptes.items()]

        def score(decalage):
            return sum(
                n * LOG_FR[(i - decalage) % 26]
                for i, n in effectifs
            )

        if methode == "dominante":
            decalage = (ALPHABET.index(dominante) - ALPHABET.index("E")) % 26
        else:
            decalage = max(range(26), key=score)

        vraisemblance += score(decalage)

        details.append({
            "colonne": position + 1,
            "extrait": colonne[:12],
            "effectif": len(colonne),
            "dominante": dominante,
            "decalage": decalage,
            "lettre": ALPHABET[decalage],
        })

    return "".join(d["lettre"] for d in details), details, vraisemblance


def casser_vigenere(message, longueur, methode="dominante"):
    message = normaliser(message)
    lettres = lettres_seules(message)

    if type(longueur) is not int or not 1 <= longueur <= len(lettres):
        raise ValueError(
            "La longueur doit être comprise entre 1 et le nombre de lettres du message."
        )

    if methode not in {"dominante", "profil"}:
        raise ValueError("Méthode d’analyse inconnue.")

    cle, details, _ = analyser_colonnes(lettres, longueur, methode)

    return {
        "cle": cle,
        "resultat": vigenere_dechiffrer(message, cle),
        "colonnes": details,
        "note": "Clé estimée. Vérifiez que le texte déchiffré est lisible.",
    }


def motif_minimal(cle):
    for taille in range(1, len(cle) + 1):
        motif = cle[:taille]
        if motif * (len(cle) // taille) == cle:
            return motif


def estimer_cle(message):
    """Cherche parmi les longueurs 2 à 10 et renvoie uniquement la clé proposée."""
    lettres = lettres_seules(normaliser(message))

    if len(lettres) < 4:
        raise ValueError(
            "Le bonus demande au moins quatre lettres. "
            "Utilisez de préférence un long texte français."
        )

    meilleur_score = float("-inf")
    meilleure_cle = ""

    for longueur in range(2, min(10, len(lettres) // 2) + 1):
        cle, _, score = analyser_colonnes(lettres, longueur, "profil")

        # Une lettre de clé libre représente 26 choix.
        score -= longueur * log(26)

        if score > meilleur_score:
            meilleur_score, meilleure_cle = score, cle

    return motif_minimal(meilleure_cle)