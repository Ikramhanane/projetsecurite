"""Calculs pédagogiques du TP3 de CryptoBox."""
from hashlib import sha256
from itertools import product
from math import gcd, isqrt
from string import ascii_lowercase

EMPREINTE_DEFI = "5c7f259c35a05f39074787588eeae82c2a277ce7c8111a9d3de4f2b2b2db37d1"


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
    return n >= 2 and all(n % k for k in range(2, isqrt(n) + 1))


def fabriquer_cles(p, q, e):
    if p == q or not premier(p) or not premier(q):
        raise ValueError("Choisis deux nombres premiers différents.")
    phi = (p - 1) * (q - 1)
    if not 1 < e < phi or gcd(e, phi) != 1:
        raise ValueError(f"Il faut 1 < e < {phi} et PGCD(e, {phi}) = 1.")
    return dict(p=p, q=q, n=p*q, phi=phi, e=e, d=pow(e, -1, phi))


def empreinte(texte):
    return sha256(texte.encode("utf-8")).hexdigest()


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
        return {"resultat": pow(valeur, exposant, n)}
    if op == "factoriser":
        n = entier(donnees, "n", 6, 999999)
        e = entier(donnees, "e", 2, 999999)
        for p in range(2, isqrt(n) + 1):
            if n % p == 0:
                return fabriquer_cles(p, n // p, e)
        raise ValueError("Ce module ne possède pas deux facteurs premiers distincts.")
    if op == "empreintes":
        textes = [donnees.get(champ) for champ in ("original", "recu")]
        if not all(isinstance(t, str) and len(t) <= 10000 for t in textes):
            raise ValueError("Chaque texte peut contenir jusqu’à 10 000 caractères.")
        avant, apres = map(empreinte, textes)
        return {"original": avant, "recu": apres, "identiques": avant == apres}
    if op == "voir_defi":
        return {"empreinte": EMPREINTE_DEFI}
    if op == "resoudre_defi":
        for essais, lettres in enumerate(product(ascii_lowercase, repeat=4), 1):
            mot = "".join(lettres)
            if empreinte(mot) == EMPREINTE_DEFI:
                return {"mot": mot, "essais": essais, "empreinte": EMPREINTE_DEFI}
    raise ValueError("Opération inconnue ou défi indisponible.")