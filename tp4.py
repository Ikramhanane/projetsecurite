"""Module de déchiffrement du TP4 de CryptoBox."""

import re

from crypto import vigenere_dechiffrer

SEUIL = 0.60


def dechiffrer_message(message, cle):

    if not message.strip():
        raise ValueError("Saisissez le message chiffré.")

    if not cle.strip():
        raise ValueError("Saisissez la clé de Vigenère.")

    if len(message) > 21000:
        raise ValueError("Le message est trop long.")

    cle = cle.strip().upper()

    clair = vigenere_dechiffrer(message, cle)

    recherche = re.search(
        r"\bLE\s+CODE\s+EST\s+([A-Z0-9_-]+)[.!?]?\s*$",
        clair
    )

    code = recherche.group(1) if recherche else ""

    return {
        "resultat": clair,
        "code": code
    }


def calcul_tp4(donnees):

    operation = donnees.get("operation")

    if operation == "dechiffrer":

        return dechiffrer_message(
            donnees.get("message", ""),
            donnees.get("cle", "")
        )

    raise ValueError("Opération TP4 inconnue.")