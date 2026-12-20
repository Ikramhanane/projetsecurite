import unittest

from crypto import (
    vigenere_chiffrer,
    vigenere_dechiffrer
)


class TestProjet(unittest.TestCase):

    # Test du dechiffrement du TP4

    def test_tp4_dechiffrement(self):

        resultat = vigenere_dechiffrer(
            "NP GQOI GDX NFRG",
            "CLE"
        )

        self.assertEqual(
            resultat,
            "LE CODE EST LUNE"
        )

    # Test du chiffrement

    def test_tp4_chiffrement(self):

        resultat = vigenere_chiffrer(
            "LE CODE EST LUNE",
            "CLE"
        )

        self.assertEqual(
            resultat,
            "NP GQOI GDX NFRG"
        )

    # Test chiffrement et dechiffrement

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

        self.assertEqual(
            clair,
            message
        )

    # Test avec une cle invalide

    def test_tp4_cle_invalide(self):

        with self.assertRaises(ValueError):

            vigenere_dechiffrer(
                "BONJOUR",
                ""
            )

    # Test des espaces et de la ponctuation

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

        self.assertEqual(
            clair,
            message
        )


if __name__ == "__main__":

    unittest.main()