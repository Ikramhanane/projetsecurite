import re

from crypto import vigenere_dechiffrer


SEUIL = 0.60


# ==========================================
# EXTRACTION DU CODE SECRET
# ==========================================

def extraire_code(message):

    if not isinstance(message, str):
        raise ValueError("Le message doit être du texte.")

    recherche = re.search(
        r"\bLE\s+CODE\s+EST\s+([A-Z0-9_-]+)[.!?]?\s*$",
        message.upper()
    )

    if recherche:
        return recherche.group(1)

    return ""


# ==========================================
# DECHIFFREMENT VIGENERE
# ==========================================

def dechiffrer_message(message, cle):

    if not isinstance(message, str):
        raise ValueError("Message invalide.")

    if not isinstance(cle, str):
        raise ValueError("Clé invalide.")

    if not message.strip():
        raise ValueError("Veuillez saisir un message.")

    if not cle.strip():
        raise ValueError("Veuillez saisir une clé.")

    return vigenere_dechiffrer(message, cle)


# ==========================================
# GENERATION DU FLAG
# ==========================================

def generer_flag(code):

    if not code:
        return ""

    return "BSD{" + code + "}"


# ==========================================
# CALCUL DU TP4
# ==========================================

def calcul_tp4(donnees):

    if not isinstance(donnees, dict):
        raise ValueError("Données invalides.")

    operation = donnees.get(
        "operation",
        "dechiffrer"
    )

    if operation == "dechiffrer":

        message = donnees.get("message", "")
        cle = donnees.get("cle", "")

        clair = dechiffrer_message(message, cle)

        code = extraire_code(clair)

        return {
            "resultat": clair,
            "code": code,
            "flag": generer_flag(code)
        }

    if operation == "extraire":

        message = donnees.get("message", "")

        code = extraire_code(message)

        return {
            "resultat": code,
            "code": code,
            "flag": generer_flag(code)
        }

    raise ValueError("Opération TP4 inconnue.")


# ==========================================
# EXEMPLE
# ==========================================

if __name__ == "__main__":

    donnees = {
        "operation": "dechiffrer",
        "message": "NP GQOI GDX NFRG",
        "cle": "CLE"
    }

    resultat = calcul_tp4(donnees)

    print("Message déchiffré :", resultat["resultat"])
    print("Code :", resultat["code"])
    print("Flag :", resultat["flag"])