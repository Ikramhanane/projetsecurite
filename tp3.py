"""Calculs pédagogiques du TP3 de CryptoBox."""
from hashlib import sha256
from itertools import product
from string import ascii_uppercase

EMPREINTE_DEFI = "704f64357d63d4006558acb6d252b44823031cca86dc0386db281ec42e2a5801"


def entier(donnees, nom, petit, grand):
    valeur = donnees.get(nom)
    if isinstance(valeur, str):
        valeur = valeur.strip()
        if not (0 < len(valeur) <= 10 and valeur.isascii() and valeur.isdecimal()):
            raise ValueError(f"{nom} doit être un entier.")
        valeur = int(valeur)
    if type(valeur) is not int or not petit <= valeur <= grand:
        raise ValueError(f"{nom} doit être compris entre {petit} et {grand}.")
    return valeur


def premier(n):
    if n < 2:
        return False
    diviseur = 2
    while diviseur * diviseur <= n:
        if n % diviseur == 0:
            return False
        diviseur += 1
    return True


def verifier_e(e, phi):
    if not 1 < e < phi:
        raise ValueError(f"Il faut 1 < e < {phi}.")
    for diviseur in range(2, e + 1):
        if e % diviseur == 0 and phi % diviseur == 0:
            raise ValueError(f"{diviseur} divise à la fois e = {e} et φ = {phi}.")


def exposant_prive(e, phi):
    verifier_e(e, phi)
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d
    raise ValueError("Aucun inverse pour cet exposant.")


def puissance_mod(base, exposant, n):
    resultat = 1
    for _ in range(exposant):
        resultat = (resultat * base) % n
    return resultat


def fabriquer_cles(p, q, e):
    if p == q or not premier(p) or not premier(q):
        raise ValueError("Choisis deux nombres premiers différents.")
    phi = (p - 1) * (q - 1)
    return dict(p=p, q=q, n=p * q, phi=phi, e=e, d=exposant_prive(e, phi))


def factoriser(n):
    """Cherche les deux facteurs premiers distincts du petit module du TP."""
    for p in range(2, n):
        if p * p > n:
            break
        if n % p == 0:
            q = n // p
            if p != q and premier(q):
                # Le premier diviseur trouvé en partant de 2 est premier.
                return {"n": n, "p": p, "q": q, "phi": (p - 1) * (q - 1)}
            break
    raise ValueError("n doit être le produit de deux nombres premiers distincts.")


def empreinte(texte):
    return sha256(texte.encode("utf-8")).hexdigest()


def empreinte_fichier(fichier, taille=None):
    """Lit un flux binaire. Avec une taille, lit exactement ce nombre d’octets."""
    h = sha256()
    bloc = 64 * 1024
    while taille is None or taille > 0:
        octets = fichier.read(bloc if taille is None else min(bloc, taille))
        if not octets:
            if taille is not None:
                raise ValueError("Transfert du fichier incomplet.")
            break
        h.update(octets)
        if taille is not None:
            taille -= len(octets)
    return h.hexdigest()


def comparer_empreintes(original, recu):
    return {"original": original, "recu": recu, "identiques": original == recu}


def comparer_fichiers(premier_fichier, second_fichier, taille_1=None, taille_2=None):
    original = empreinte_fichier(premier_fichier, taille_1)
    recu = empreinte_fichier(second_fichier, taille_2)
    return comparer_empreintes(original, recu)


def traiter_mot(donnees, chiffrer):
    n = entier(donnees, "n", 2, 999999)
    if n <= 25:
        raise ValueError("Pour un mot, il faut n > 25 afin de représenter A à Z.")
    champ = "e" if chiffrer else "d"
    exposant = entier(donnees, champ, 1, 999999)
    texte = donnees.get("message", "")
    if not isinstance(texte, str):
        raise ValueError("Saisis un mot ou une suite de blocs.")
    if len(texte) > 21000:
        raise ValueError("Limite de saisie : 21 000 caractères.")
    if chiffrer:
        mot = texte.strip()
        if not mot or not mot.isascii() or not mot.isalpha():
            raise ValueError("Le mot doit contenir uniquement des lettres A à Z.")
        valeurs = [ord(lettre) - ord("A") for lettre in mot.upper()]
    else:
        blocs = texte.replace(",", " ").split()
        if not blocs:
            raise ValueError("Saisis les blocs chiffrés séparés par des espaces.")
        valeurs = [entier({"bloc": bloc}, "bloc", 0, n - 1) for bloc in blocs]

    # Une même valeur a toujours le même résultat avec cette clé.
    calculs = {}
    for valeur in valeurs:
        if valeur not in calculs:
            calculs[valeur] = puissance_mod(valeur, exposant, n)
        if not chiffrer and calculs[valeur] > 25:
            raise ValueError("Un bloc déchiffré sort de A–Z. Vérifie la clé et les blocs.")
    sortie = [calculs[valeur] for valeur in valeurs]
    if chiffrer:
        resultat = " ".join(str(bloc) for bloc in sortie)
    else:
        resultat = "".join(chr(ord("A") + valeur) for valeur in sortie)
    return {"resultat": resultat, "entrees": valeurs, "sorties": sortie}


def calcul_tp3(donnees):
    op = donnees.get("operation")
    if op == "cles":
        return fabriquer_cles(entier(donnees, "p", 2, 997),
                              entier(donnees, "q", 2, 997),
                              entier(donnees, "e", 2, 999999))
    if op in ("chiffrer", "dechiffrer"):
        n = entier(donnees, "n", 3, 999999)
        exposant = entier(donnees, "e" if op == "chiffrer" else "d", 1, 999999)
        valeur = entier(donnees, "valeur", 0, n - 1)
        return {"resultat": puissance_mod(valeur, exposant, n)}
    if op in ("chiffrer_mot", "dechiffrer_mot"):
        return traiter_mot(donnees, op == "chiffrer_mot")
    if op == "factoriser":
        n = entier(donnees, "n", 2, 999999)
        facteurs = factoriser(n)
        if donnees.get("e") not in (None, ""):
            e = entier(donnees, "e", 2, 999999)
            facteurs.update(e=e, d=exposant_prive(e, facteurs["phi"]))
        return facteurs
    if op == "inverse":
        e = entier(donnees, "e", 2, 999999)
        phi = entier(donnees, "phi", 3, 999999)
        return {"e": e, "phi": phi, "d": exposant_prive(e, phi)}
    if op == "empreinte_texte":
        texte = donnees.get("message", "")
        if not isinstance(texte, str) or len(texte) > 10000:
            raise ValueError("Le texte peut contenir jusqu’à 10 000 caractères.")
        return {"resultat": empreinte(texte)}
    if op == "empreintes":
        textes = [donnees.get(champ) for champ in ("original", "recu")]
        if not all(isinstance(t, str) and len(t) <= 10000 for t in textes):
            raise ValueError("Chaque texte peut contenir jusqu’à 10 000 caractères.")
        avant, apres = map(empreinte, textes)
        return comparer_empreintes(avant, apres)
    if op == "voir_defi":
        return {"empreinte": EMPREINTE_DEFI}
    if op == "resoudre_defi":
        for essais, lettres in enumerate(product(ascii_uppercase, repeat=4), 1):
            mot = "".join(lettres)
            if empreinte(mot) == EMPREINTE_DEFI:
                return {"mot": mot, "essais": essais, "empreinte": EMPREINTE_DEFI}
    raise ValueError("Opération inconnue ou défi indisponible.")