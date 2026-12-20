import unittest

from crypto import (
    vigenere_chiffrer,
    vigenere_dechiffrer
)

from tp4 import (
    extraire_code,
    generer_flag,
    calcul_tp4
)


class TestProjet(unittest.TestCase):

    def test_tp4_dechiffrement(self):

        self.assertEqual(
            vigenere_dechiffrer(
                "NP GQOI GDX NFRG",
                "CLE"
            ),
            "LE CODE EST LUNE"
        )

    def test_tp4_chiffrement(self):

        self.assertEqual(
            vigenere_chiffrer(
                "LE CODE EST LUNE",
                "CLE"
            ),
            "NP GQOI GDX NFRG"
        )

    def test_tp4_aller_retour(self):

        message = "LE CODE EST SOLEIL."
        cle = "SECRET"

        chiffre = vigenere_chiffrer(
            message,
            cle
        )

        clair = vigenere_dechiffrer(
            chiffre,
            cle
        )

        self.assertEqual(clair, message)

    def test_tp4_cle_invalide(self):

        with self.assertRaises(ValueError):

            vigenere_dechiffrer(
                "BONJOUR",
                ""
            )

    def test_tp4_ponctuation(self):

        message = "LE CODE EST LUNE !"
        cle = "TEST"

        chiffre = vigenere_chiffrer(
            message,
            cle
        )

        clair = vigenere_dechiffrer(
            chiffre,
            cle
        )

        self.assertEqual(clair, message)

    def test_tp4_extraction_code(self):

        self.assertEqual(
            extraire_code("LE CODE EST LUNE."),
            "LUNE"
        )

    def test_tp4_code_absent(self):

        self.assertEqual(
            extraire_code("BONJOUR"),
            ""
        )

    def test_tp4_flag(self):

        self.assertEqual(
            generer_flag("LUNE"),
            "BSD{LUNE}"
        )

    def test_tp4_calcul_complet(self):

        resultat = calcul_tp4({
            "operation": "dechiffrer",
            "message": "NP GQOI GDX NFRG",
            "cle": "CLE"
        })

        self.assertEqual(
            resultat["resultat"],
            "LE CODE EST LUNE"
        )

        self.assertEqual(
            resultat["code"],
            "LUNE"
        )

        self.assertEqual(
            resultat["flag"],
            "BSD{LUNE}"
        )

    def test_tp4_operation_invalide(self):

        with self.assertRaises(ValueError):

            calcul_tp4({
                "operation": "inconnue"
            })


if __name__ == "__main__":

    unittest.main()