"""Serveur local de CryptoBox. Lancement : python app.py"""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

from tp3 import calcul_tp3, comparer_fichiers, empreinte_fichier
from tp4 import calcul_tp4

from crypto import (
    casser_vigenere,
    cesar_chiffrer,
    cesar_dechiffrer,
    estimer_cle,
    proposer_cesar,
    substitution_chiffrer,
    substitution_dechiffrer,
    transposition_chiffrer,
    transposition_dechiffrer,
    vigenere_chiffrer,
    vigenere_dechiffrer,
)

DOSSIER = Path(__file__).resolve().parent

PAGES = {
    "/": "index.html",
    "/tp1": "index.html",
    "/index.html": "index.html",
    "/tp3": "tp3.html",
    "/tp3.html": "tp3.html",
    "/tp2": "tp2.html",
    "/tp2.html": "tp2.html",
    "/tp4": "tp4.html",
    "/tp4.html": "tp4.html",
}

ASSETS = {
    "/style.css": "text/css",
    "/atelier.js": "text/javascript",
    "/instrument.js": "text/javascript",
    "/tp3.js": "text/javascript",
    "/tp4.js": "text/javascript",
}

TRANSFORMATIONS = {
    "cesar": (cesar_chiffrer, cesar_dechiffrer),
    "substitution": (
        substitution_chiffrer,
        substitution_dechiffrer
    ),
    "transposition": (
        transposition_chiffrer,
        transposition_dechiffrer
    ),
    "vigenere": (
        vigenere_chiffrer,
        vigenere_dechiffrer
    ),
}


def executer_calcul(donnees):

    if not isinstance(donnees, dict):
        raise ValueError(
            "La demande doit être un objet JSON."
        )

    for champ in (
        "algorithme",
        "operation",
        "message",
        "cle",
        "indice",
        "methode"
    ):
        if not isinstance(donnees.get(champ, ""), str):
            raise ValueError(
                "Les champs de saisie doivent être du texte."
            )

    algo = donnees.get("algorithme")

    if algo == "tp3":
        return calcul_tp3(donnees)

    if algo == "tp4":
        return calcul_tp4(donnees)

    op = donnees.get("operation")
    message = donnees.get("message", "")
    cle = donnees.get("cle", "")
    indice = donnees.get("indice", "")

    limite_message = 10000 if op == "chiffrer" else 21000

    if (
        len(message) > limite_message
        or len(indice) > 10000
        or len(cle) > 1000
    ):
        raise ValueError(
            f"Limites de saisie : {limite_message} caractères "
            "pour le texte, 1 000 pour la clé et "
            "10 000 pour l’indice."
        )

    if algo == "cesar" and op == "brute":
        return proposer_cesar(message, indice)

    if algo == "vigenere" and op == "casser":

        longueur = donnees.get("longueur")

        if (
            isinstance(longueur, str)
            and longueur.isascii()
            and longueur.isdecimal()
        ):
            longueur = int(longueur)

        return casser_vigenere(
            message,
            longueur,
            donnees.get("methode", "dominante")
        )

    if algo == "vigenere" and op == "bonus":
        return {
            "resultat": estimer_cle(message)
        }

    if (
        algo not in TRANSFORMATIONS
        or op not in {"chiffrer", "dechiffrer"}
    ):
        raise ValueError(
            "Cette opération est indisponible "
            "pour cet algorithme."
        )

    if algo == "cesar":

        try:
            cle = int(cle)

        except ValueError:
            raise ValueError(
                "La clé de César doit être un entier."
            ) from None

    chiffrer, dechiffrer = TRANSFORMATIONS[algo]

    transformer = (
        chiffrer if op == "chiffrer"
        else dechiffrer
    )

    reponse = {
        "resultat": transformer(message, cle)
    }

    if algo == "cesar":
        reponse["cle"] = cle % 26

    if algo == "transposition":
        reponse["note"] = (
            "Les X de remplissage sont conservés "
            "au déchiffrement."
        )

    return reponse


class Application(BaseHTTPRequestHandler):

    def envoyer(self, contenu, type_mime, statut=200):

        self.send_response(statut)

        self.send_header(
            "Content-Type",
            type_mime + "; charset=utf-8"
        )

        self.send_header(
            "Content-Length",
            str(len(contenu))
        )

        self.send_header(
            "Cache-Control",
            "no-store"
        )

        self.end_headers()

        self.wfile.write(contenu)

    def envoyer_json(self, objet, statut=200):

        self.envoyer(
            json.dumps(objet).encode("utf-8"),
            "application/json",
            statut
        )

    def do_GET(self):

        chemin = urlsplit(self.path).path

        if chemin in PAGES:

            page = (
                DOSSIER / PAGES[chemin]
            ).read_text(encoding="utf-8")

            atelier = (
                DOSSIER / "atelier.html"
            ).read_text(encoding="utf-8")

            self.envoyer(
                page.replace(
                    "<!-- ATELIER -->",
                    atelier
                ).encode("utf-8"),
                "text/html",
            )

        elif chemin in ASSETS:

            self.envoyer(
                (DOSSIER / chemin[1:]).read_bytes(),
                ASSETS[chemin]
            )

        elif chemin == "/favicon.ico":

            self.send_response(204)
            self.end_headers()

        else:

            self.send_error(404)

    def recevoir_fichiers(self, longueur):

        if (
            self.headers.get_content_type()
            != "application/octet-stream"
        ):
            raise ValueError(
                "Le fichier doit être envoyé en binaire."
            )

        if longueur < 0:
            raise ValueError(
                "Taille du fichier manquante ou incorrecte."
            )

        if self.path == "/api/fichier":

            return {
                "empreinte": empreinte_fichier(
                    self.rfile,
                    longueur
                )
            }

        taille_1 = int(
            self.headers.get("X-Taille-Premier", "-1")
        )

        if not 0 <= taille_1 <= longueur:
            raise ValueError(
                "Taille du premier fichier incorrecte."
            )

        return comparer_fichiers(
            self.rfile,
            self.rfile,
            taille_1,
            longueur - taille_1
        )

    def do_POST(self):

        if self.path not in {
            "/api/calcul",
            "/api/fichier",
            "/api/comparer-fichiers"
        }:

            self.send_error(404)
            return

        try:

            longueur = int(
                self.headers.get("Content-Length", "-1")
            )

            if self.path != "/api/calcul":

                self.envoyer_json(
                    self.recevoir_fichiers(longueur)
                )

                return

            if not 0 < longueur <= 300000:

                self.envoyer_json(
                    {
                        "erreur":
                        "Demande vide ou trop volumineuse."
                    },
                    413
                )

                return

            demande = json.loads(
                self.rfile.read(longueur).decode("utf-8")
            )

            self.envoyer_json(
                executer_calcul(demande)
            )

        except (ValueError, RecursionError) as erreur:

            self.envoyer_json(
                {"erreur": str(erreur)},
                400
            )


if __name__ == "__main__":

    try:

        serveur = ThreadingHTTPServer(
            ("127.0.0.1", 8000),
            Application
        )

    except OSError as erreur:

        raise SystemExit(
            "Ouverture du serveur impossible "
            f"sur le port 8000 : {erreur}"
        )

    print(
        "CryptoBox | http://127.0.0.1:8000 "
        "| Ctrl+C pour arrêter."
    )

    with serveur:

        try:

            serveur.serve_forever()

        except KeyboardInterrupt:

            pass