import unittest

from crypto import (
    ALPHABET,
    normaliser,
    casser_vigenere,
    estimer_cle,
    vigenere_chiffrer,
    vigenere_dechiffrer,
    cesar_chiffrer,
    cesar_dechiffrer,
    cesar_force_brute,
    proposer_cesar,
    substitution_chiffrer,
    substitution_dechiffrer,
    transposition_chiffrer,
    transposition_dechiffrer,
)


class TestCesar(unittest.TestCase):

    def test_exemple_du_tp(self):
        self.assertEqual(cesar_chiffrer("BONJOUR", 3), "ERQMRXU")
        self.assertEqual(cesar_dechiffrer("ERQMRXU", 3), "BONJOUR")

    def test_toutes_les_cles(self):
        for cle in range(26):
            chiffre = cesar_chiffrer(ALPHABET, cle)
            clair = cesar_dechiffrer(chiffre, cle)
            self.assertEqual(clair, ALPHABET)

    def test_modulo(self):
        self.assertEqual(
            cesar_chiffrer("BONJOUR", 29),
            cesar_chiffrer("BONJOUR", 3),
        )
        self.assertEqual(
            cesar_chiffrer("BONJOUR", -1),
            cesar_chiffrer("BONJOUR", 25),
        )

    def test_force_brute(self):
        candidats = cesar_force_brute("ERQMRXU")

        self.assertEqual(len(candidats), 25)
        self.assertIn({"cle": 3, "texte": "BONJOUR"}, candidats)
        self.assertEqual(
            {candidat["cle"] for candidat in candidats},
            set(range(1, 26)),
        )

    def test_proposition(self):
        proposition = proposer_cesar("ERQMRXU")

        self.assertEqual(proposition["resultat"], "BONJOUR")
        self.assertEqual(proposition["cle"], 3)
        self.assertEqual(proposition["essais"], 25)

    def test_indice(self):
        chiffre = cesar_chiffrer("RENDEZVOUSDEMAIN", 7)
        proposition = proposer_cesar(chiffre, "DEMAIN")

        self.assertEqual(proposition["cle"], 7)
        self.assertEqual(proposition["resultat"], "RENDEZVOUSDEMAIN")


class TestSubstitution(unittest.TestCase):

    def setUp(self):
        self.cle = "QWERTYUIOPASDFGHJKLZXCVBNM"

    def test_exemple_du_tp(self):
        self.assertEqual(substitution_chiffrer("ATTAQUE", self.cle), "QZZQJXT")
        self.assertEqual(substitution_dechiffrer("QZZQJXT", self.cle), "ATTAQUE")

    def test_aller_retour(self):
        chiffre = substitution_chiffrer(ALPHABET, self.cle)
        self.assertEqual(substitution_dechiffrer(chiffre, self.cle), ALPHABET)

    def test_cle_invalide(self):
        for cle in ("ABC", "A" * 26, " " + ALPHABET[:-1]):
            with self.assertRaises(ValueError):
                substitution_chiffrer("BONJOUR", cle)


class TestTransposition(unittest.TestCase):

    def test_exemple_du_tp(self):
        self.assertEqual(
            transposition_chiffrer("RENDEZVOUSAMIDI", "PORTE"),
            "ESIEVMRZANOIDUD",
        )
        self.assertEqual(
            transposition_dechiffrer("ESIEVMRZANOIDUD", "PORTE"),
            "RENDEZVOUSAMIDI",
        )

    def test_aller_retour_et_remplissage(self):
        cles = ("PORTE", "CORDE", "BANANE", "A", "MOTCLELONG")
        messages = ("A", "BONJOUR", "AXX", ALPHABET)

        for cle in cles:
            for message in messages:
                with self.subTest(cle=cle, message=message):
                    chiffre = transposition_chiffrer(message, cle)
                    nombre_x = (-len(message)) % len(cle)
                    attendu = message + "X" * nombre_x

                    self.assertEqual(
                        transposition_dechiffrer(chiffre, cle),
                        attendu,
                    )

    def test_lettres_repetees_du_mot_cle(self):
        self.assertEqual(transposition_chiffrer("ABCDEF", "ABA"), "ADCFBE")

    def test_longueur_invalide(self):
        with self.assertRaises(ValueError):
            transposition_dechiffrer("ABC", "PORTE")

    def test_cle_vide(self):
        with self.assertRaises(ValueError):
            transposition_chiffrer("BONJOUR", "")


class TestConventions(unittest.TestCase):

    def test_espaces_et_accents(self):
        message = "  Déjà  14h !\nÇa va ?  "

        for chiffrer, dechiffrer, cle in (
            (cesar_chiffrer, cesar_dechiffrer, -3),
            (substitution_chiffrer, substitution_dechiffrer, ALPHABET[::-1]),
            (vigenere_chiffrer, vigenere_dechiffrer, "Clé"),
            (transposition_chiffrer, transposition_dechiffrer, "A"),
        ):
            with self.subTest(chiffrer=chiffrer):
                resultat = chiffrer(message, cle)

                self.assertEqual(
                    dechiffrer(resultat, cle),
                    "  DEJA  14H !\nCA VA ?  ",
                )

                for i, c in enumerate(message):
                    if not c.isalpha():
                        self.assertEqual(resultat[i], c)

    def test_indice_avec_espaces(self):
        chiffre = cesar_chiffrer("À demain matin !", 11)
        self.assertEqual(proposer_cesar(chiffre, "demain matin")["cle"], 11)

    def test_transposition_separateurs_et_vrai_x(self):
        message = "  Prix !  "
        chiffre = transposition_chiffrer(message, "PORTE")
        self.assertEqual(
            transposition_dechiffrer(chiffre, "PORTE"),
            "  PRIX !  X",
        )

    def test_separateurs_sans_lettres(self):
        self.assertEqual(vigenere_chiffrer(" 14!\n", "CLE"), " 14!\n")
        self.assertEqual(cesar_chiffrer("   ", 3), "   ")

        with self.assertRaises(ValueError):
            proposer_cesar("123 ?")

    def test_message_vide_et_cles_invalides(self):
        with self.assertRaises(ValueError):
            cesar_chiffrer("", 3)

        for cle in ("", "C L E", "CL1"):
            with self.assertRaises(ValueError):
                vigenere_chiffrer("ABC", cle)

    def test_accents_decomposes(self):
        self.assertEqual(
            normaliser("E\u0301té, œuf et cœur."),
            "ETE, OEUF ET COEUR.",
        )


class TestVigenere(unittest.TestCase):

    def test_vecteurs_du_cours(self):
        cas = [
            ("ATTAQUE A L AUBE", "CLE", "CEXCBYG L P CFFG"),
            ("Rendez-vous à 14h, porte B", "LUNE", "CYAHPT-ISFM N 14L, AIEXP V"),
            ("WACH NE9RAW", "TP", "PPVW GT9KPP"),
            ("La clé est cachée.", "SECRET", "DE ECI XKX ERGAWI."),
            ("Bonjour, ça va ?", "TP", "UDGYHJK, RT KT ?"),
        ]

        for clair, cle, chiffre in cas:
            with self.subTest(clair=clair):
                self.assertEqual(vigenere_chiffrer(clair, cle), chiffre)
                self.assertEqual(vigenere_dechiffrer(chiffre, cle), normaliser(clair))

    def test_casseur_et_bonus(self):
        texte = (
            "Au début du printemps, les familles se retrouvent sur la place du village. "
            "Les musiciens préparent leurs instruments pendant que les enfants répètent "
            "une chanson apprise à l’école. Derrière les tables, les bénévoles disposent "
            "le pain et les assiettes pour le repas. Chacun raconte une histoire et "
            "les nouvelles des voyageurs sont accueillies avec de grands sourires. "
            "Le soir, une lumière douce éclaire encore les fenêtres des maisons. "
        )

        for cle in ("MER", "LUNE", "ORANGE", "BIBLIOTHEQ"):
            with self.subTest(cle=cle):
                chiffre = vigenere_chiffrer(texte, cle)
                connu = casser_vigenere(chiffre, len(cle), "profil")

                self.assertEqual(connu["cle"], cle)
                self.assertEqual(connu["resultat"], normaliser(texte))
                self.assertEqual(estimer_cle(chiffre), cle)

    def test_methode_prof_et_bonus_periode(self):
        # Chaque colonne a E comme dominante. E + Z redescend à D.
        texte = ("EEE ES ETE. " * 40) + "Elle rentre chez elle."
        chiffre = vigenere_chiffrer(texte, "CLE")
        analyse = casser_vigenere(chiffre, 3)

        self.assertEqual(analyse["cle"], "CLE")
        self.assertEqual(
            [c["dominante"] for c in analyse["colonnes"]],
            list("GPI"),
        )
        self.assertEqual(
            casser_vigenere(vigenere_chiffrer("EEETE", "Z"), 1)["cle"],
            "Z",
        )
        self.assertEqual(
            estimer_cle(vigenere_chiffrer(texte, "CLECLE")),
            "CLE",
        )

    def test_longueur_invalide(self):
        for longueur in (-1, 0, 3, True, 1.5):
            with self.assertRaises(ValueError):
                casser_vigenere("A ! B", longueur)

        with self.assertRaises(ValueError):
            estimer_cle("123. ?")


if __name__ == "__main__":
    unittest.main()