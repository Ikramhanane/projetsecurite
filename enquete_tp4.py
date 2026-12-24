import argparse
import re
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

import cv2
import numpy as np

from tp4 import SEUIL, calcul_tp4


RACINE = Path(__file__).resolve().parent
DOSSIER = RACINE / "donnees_tp4"
TRACE = DOSSIER / "trace.png"
SUSPECTS = DOSSIER / "suspects"
RAPPORT = RACINE / "resultats_tp4.md"
ANNOTATION = RACINE / "empreinte_annotee_tp4.png"

# Nombre annoncé par le professeur dans le message accompagnant le ZIP.
NOMBRE_OFFICIEL = 49

EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}

MESSAGE_TEAM_22 = (
    "HP EVUFSWPOSZT EJDKGFE NZI VFUCUJFTG, BAF\n"
    "FFZ PANF JEWRUAAYD. DFMVB. QP ECPE RXE\n"
    "ROBALJ."
)


@dataclass
class Resultat:
    team: object
    cle: str
    fichier: Path
    score: float
    angle: int
    rectangle: tuple


def lire_image(chemin):
    """Lit une image en niveaux de gris, y compris sur un chemin accentué."""
    if not chemin.is_file():
        raise ValueError(f"Fichier introuvable : {chemin}")

    contenu = np.frombuffer(chemin.read_bytes(), dtype=np.uint8)
    if contenu.size == 0:
        raise ValueError(f"Fichier vide : {chemin.name}")

    image = cv2.imdecode(contenu, cv2.IMREAD_GRAYSCALE)
    if image is None:
        raise ValueError(f"Image illisible : {chemin.name}")
    if min(image.shape) < 4:
        raise ValueError(f"Image trop petite : {chemin.name}")

    return image


def infos_facultatives(chemin):
    """
    Le nom sert seulement à afficher la team ou à lire une clé éventuelle.
    Toute image lisible peut participer au calcul du score.
    """
    nom = chemin.stem.strip()

    # Exemples Windows : ACACIA - Copie, ACACIA - Copie (2), ACACIA (1).
    suffixe = r"(?:\s*-\s*(?:copie|copy)(?:\s*\(\d+\))?|\s*\(\d+\))$"
    while True:
        nettoye = re.sub(suffixe, "", nom, flags=re.IGNORECASE).strip()
        if nettoye == nom:
            break
        nom = nettoye

    ancienne_fiche = re.fullmatch(
        r"team[\s_-]*(\d+)[\s_-]+([a-z]+)", nom, re.IGNORECASE
    )
    if ancienne_fiche:
        return int(ancienne_fiche.group(1)), ancienne_fiche.group(2).upper()

    # Les fichiers du Drive portent par exemple les noms ACACIA et VANILLE.
    if re.fullmatch(r"[A-Za-z]+", nom):
        return None, nom.upper()

    return None, ""


def preparer_centres(trace):
    """Prépare les 41 orientations du programme du professeur."""
    t = cv2.resize(trace, None, fx=0.5, fy=0.5)
    h, w = t.shape
    centres = []

    for angle in range(-60, 61, 3):
        matrice = cv2.getRotationMatrix2D((w / 2, h / 2), angle, 1)
        tournee = cv2.warpAffine(
            t, matrice, (w, h), borderMode=cv2.BORDER_REPLICATE
        )
        centre = tournee[h // 4:3 * h // 4, w // 4:3 * w // 4]

        if centre.size == 0 or centre.min() == centre.max():
            raise ValueError(
                "Le centre de la trace est vide ou uniforme. "
                "Vérifie donnees_tp4/trace.png."
            )
        centres.append((angle, centre.copy()))

    return centres


def comparer(centres, chemin, team=None, cle=""):
    """Retourne le meilleur score et sa position sur l'image originale."""
    empreinte = lire_image(chemin)
    e = cv2.resize(empreinte, None, fx=0.5, fy=0.5)
    meilleur = None

    for angle, centre in centres:
        h, w = centre.shape
        if h > e.shape[0] or w > e.shape[1]:
            raise ValueError(f"Empreinte trop petite : {chemin.name}")

        correlations = cv2.matchTemplate(e, centre, cv2.TM_CCOEFF_NORMED)
        _, maximum, _, position = cv2.minMaxLoc(correlations)

        if meilleur is None or maximum > meilleur.score:
            x, y = position
            rectangle = (
                2 * x,
                2 * y,
                min(2 * (x + w) - 1, empreinte.shape[1] - 1),
                min(2 * (y + h) - 1, empreinte.shape[0] - 1),
            )
            meilleur = Resultat(team, cle, chemin, maximum, angle, rectangle)

    return meilleur


def charger_suspects():
    """Regroupe les fichiers qui ont exactement les mêmes pixels en gris."""
    if not SUSPECTS.is_dir():
        raise ValueError(f"Dossier introuvable : {SUSPECTS}")

    groupes = defaultdict(list)

    for chemin in sorted(SUSPECTS.iterdir(), key=lambda p: p.name.casefold()):
        if chemin.is_file() and chemin.suffix.lower() in EXTENSIONS:
            image = lire_image(chemin)
            signature = (image.shape, image.tobytes())
            groupes[signature].append(chemin)

    if not groupes:
        raise ValueError(f"Aucune image trouvée dans {SUSPECTS}")

    return list(groupes.values())


def fiche_du_groupe(fichiers):
    """Garde les informations connues sans inventer de numéro de team."""
    infos = [infos_facultatives(f) for f in fichiers]
    teams = sorted({team for team, _ in infos if team is not None})
    cles = sorted({cle for _, cle in infos if cle})

    team = teams[0] if len(teams) == 1 else None
    cle = cles[0] if len(cles) == 1 else ""

    # Privilégie le nom qui précise la team lorsqu'il existe.
    principal = next(
        (f for f in fichiers if infos_facultatives(f)[0] is not None),
        fichiers[0],
    )
    return principal, team, cle


def annoter(resultat):
    gris = lire_image(resultat.fichier)
    couleur = cv2.cvtColor(gris, cv2.COLOR_GRAY2BGR)
    x1, y1, x2, y2 = resultat.rectangle
    epaisseur = max(2, round(min(gris.shape) / 150))
    cv2.rectangle(couleur, (x1, y1), (x2, y2), (0, 0, 255), epaisseur)

    succes, png = cv2.imencode(".png", couleur)
    if not succes:
        raise ValueError("Impossible de créer l’image annotée.")
    ANNOTATION.write_bytes(png.tobytes())


def score_fr(score):
    return f"{score:.6f}".replace(".", ",")


def noms_affiches(fichiers):
    return ", ".join(f.name.replace("|", r"\|") for f in fichiers)


def chercher_faux_jumeau(classement, identifiant):
    """Accepte un numéro de team, une clé ou le nom exact d'un fichier."""
    valeur = identifiant.strip().casefold()
    trouves = []

    for resultat, fichiers in classement:
        noms = {f.name.casefold() for f in fichiers}
        noms.update(f.stem.casefold() for f in fichiers)
        if resultat.team is not None:
            noms.add(str(resultat.team))
        if resultat.cle:
            noms.add(resultat.cle.casefold())
        if valeur in noms:
            trouves.append(resultat)

    if len(trouves) != 1:
        raise ValueError(
            "Pour --faux-jumeau, indique le nom exact d'un fichier du classement."
        )
    return trouves[0]


def produire_rapport(classement, complet, cle_confirmee, faux_jumeau):
    premier, _ = classement[0]
    total_fichiers = sum(len(fichiers) for _, fichiers in classement)
    total_distinct = len(classement)

    lignes = [
        "## TP4 · L’interro a fuité — Team 22",
        "",
        "### Méthode",
        "",
        "Les images sont chargées en niveaux de gris et réduites de moitié. "
        "La trace est tournée de −60° à +60° par pas de 3°. Pour chaque "
        "rotation, son centre est recherché dans l’empreinte complète avec "
        "`TM_CCOEFF_NORMED`. Le meilleur score est conservé.",
        "",
        "**Seuil : score strictement supérieur à 0,60.** "
        "La décision est prise avant l’arrondi.",
        "",
        f"- Fichiers image lus : {total_fichiers}",
        f"- Empreintes distinctes comparées : {total_distinct}",
        f"- Copies identiques regroupées : {total_fichiers - total_distinct}",
        "",
        "| Rang | Fichier(s) | Team connue | Score | Seuil dépassé |",
        "|---:|---|---|---:|:---:|",
    ]

    for rang, (r, fichiers) in enumerate(classement, start=1):
        team = str(r.team) if r.team is not None else "—"
        depasse = "Oui" if r.score > SEUIL else "Non"
        lignes.append(
            f"| {rang} | {noms_affiches(fichiers)} | {team} "
            f"| {score_fr(r.score)} | {depasse} |"
        )

    lignes.extend([
        "",
        "### Conclusion",
        "",
        f"Meilleur résultat : **{premier.fichier.name}**, "
        f"score **{score_fr(premier.score)}**.",
    ])

    if premier.score <= SEUIL:
        if complet and total_distinct == NOMBRE_OFFICIEL:
            lignes.extend([
                "",
                "**Piège rencontré : faux doigt.** Les 49 empreintes "
                "distinctes du carnet déclaré complet ont été comparées. "
                "Même la meilleure correspondance reste sous le seuil "
                "ou égale au seuil. Aucune clé n’est retenue.",
                "",
                "**Réponse à saisir : `INCONNU`.**",
            ])
        else:
            lignes.append(
                "\n**Résultat provisoire.** Aucun score ne dépasse 0,60 "
                "dans le dossier analysé."
            )
            if complet:
                lignes.append(
                    f"Le professeur annonce {NOMBRE_OFFICIEL} fiches. "
                    f"Le dossier donne {total_distinct} images distinctes. "
                    "Vérifier les fichiers et les éventuels doublons "
                    "avec la liste officielle avant de répondre."
                )
            else:
                lignes.append(
                    "Une fois les 49 fiches officielles vérifiées, "
                    "relancer avec `--complet`."
                )
        return lignes

    if len(classement) > 1 and classement[1][0].score == premier.score:
        lignes.append(
            "\n**Égalité au meilleur score.** Vérifier les fiches "
            "ex æquo avant de retenir une clé."
        )
        return lignes

    annoter(premier)
    lignes.extend([
        "",
        "### Zone de correspondance",
        "",
        f"Rotation retenue : {premier.angle}°. Le cadre rouge situe "
        "le centre de la trace sur l’empreinte complète.",
        "",
        "![Zone de correspondance](empreinte_annotee_tp4.png)",
    ])

    cle = cle_confirmee or premier.cle
    if cle:
        resultat = calcul_tp4({
            "operation": "dechiffrer",
            "message": MESSAGE_TEAM_22,
            "cle": cle,
        })
        lignes.extend([
            "",
            f"Clé utilisée : `{cle}`.",
            "",
            "```text",
            resultat["resultat"],
            "```",
        ])
        if resultat["code"]:
            lignes.append(f"\n**Réponse à saisir : `{resultat['code']}`.**")
        else:
            lignes.append(
                "\nLe message obtenu ne se termine pas par « LE CODE EST … ». "
                "Vérifier la clé dans la légende officielle du fichier retenu."
            )
    else:
        lignes.append(
            "\nLa clé du fichier retenu doit être confirmée dans le carnet. "
            "Relancer avec `--cle` suivi de la clé fournie sur sa fiche."
        )

    if faux_jumeau:
        autre = chercher_faux_jumeau(classement, faux_jumeau)
        if autre.fichier == premier.fichier:
            raise ValueError("Le faux jumeau doit être une autre empreinte.")
        lignes.append(
            f"\n**Faux jumeau observé :** {autre.fichier.name} ressemble "
            f"visuellement à la trace mais obtient {score_fr(autre.score)}, "
            f"contre {score_fr(premier.score)} pour {premier.fichier.name}."
        )

    return lignes


def main():
    parser = argparse.ArgumentParser(
        description="Comparer la trace de la Team 22 aux empreintes du dossier."
    )
    parser.add_argument(
        "--complet",
        action="store_true",
        help="Indique que le dossier contient la base officielle du professeur.",
    )
    parser.add_argument(
        "--cle",
        help="Clé inscrite sur la fiche gagnante si son nom ne donne pas la clé.",
    )
    parser.add_argument(
        "--faux-jumeau",
        help="Nom de fichier, clé ou numéro du faux jumeau observé.",
    )
    args = parser.parse_args()

    cle_confirmee = (args.cle or "").strip().upper()
    if cle_confirmee and not re.fullmatch(r"[A-Z]+", cle_confirmee):
        raise ValueError("La clé fournie avec --cle doit contenir des lettres A à Z.")

    centres = preparer_centres(lire_image(TRACE))
    groupes = charger_suspects()
    classement = []

    for fichiers in groupes:
        principal, team, cle = fiche_du_groupe(fichiers)
        resultat = comparer(centres, principal, team, cle)
        classement.append((resultat, fichiers))
        print(f"{principal.name} : {score_fr(resultat.score)}")

        if len(fichiers) > 1:
            print("  Même empreinte dans : " + noms_affiches(fichiers))

    classement.sort(key=lambda ligne: (-ligne[0].score, ligne[0].fichier.name))
    lignes = produire_rapport(
        classement, args.complet, cle_confirmee, args.faux_jumeau
    )
    texte = "\n".join(lignes) + "\n"
    RAPPORT.write_text(texte, encoding="utf-8")

    print(f"\nEmpreintes distinctes comparées : {len(classement)}")
    print(texte.split("### Conclusion\n", 1)[1].strip())
    print(f"\nRapport enregistré : {RAPPORT.name}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, cv2.error) as erreur:
        print(f"Erreur : {erreur}", file=sys.stderr)
        sys.exit(1)