import unittest
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import cv2
import numpy as np

from crypto import classique, vigenere
from tp3 import cles, empreinte_flux, rsa
from tp4 import enquete


class TestsCryptoBox(unittest.TestCase):
    def test_classiques(self):
        exemples = [
            ("cesar", "3"),
            ("substitution", "QWERTYUIOPASDFGHJKLZXCVBNM"),
            ("transposition", "CLE"),
        ]

        for algo, cle in exemples:
            with self.subTest(algo=algo):
                texte = "LE TEST!"
                chiffre = classique(algo, texte, cle, 1)
                self.assertEqual(classique(algo, chiffre, cle, -1), texte)

        self.assertEqual(classique("cesar", "BONJOUR", "3", 1), "ERQMRXU")

    def test_vigenere(self):
        self.assertEqual(
            vigenere("ATTAQUE A L’AUBE", "CLE", 1),
            "CEXCBYG L P’CFFG",
        )

        texte = "A 14H,\nICI."
        self.assertEqual(vigenere(vigenere(texte, "TP", 1), "TP", -1), texte)

    def test_rsa(self):
        self.assertEqual(cles(11, 13, 7), (143, 120, 103))

        chiffre = rsa("LUNE", 143, 7, "chiffrer")
        self.assertEqual(rsa(chiffre, 143, 103, "dechiffrer"), "LUNE")

        with self.assertRaises(ValueError):
            rsa("LUNE", 25, 7, "chiffrer")

    def test_fichier(self):
        donnees = bytes(range(256)) * 400

        self.assertEqual(
            empreinte_flux(BytesIO(donnees), len(donnees)),
            sha256(donnees).hexdigest(),
        )

    def test_carnet(self):
        with TemporaryDirectory() as dossier:
            chemin = Path(dossier)
            (chemin / "suspects").mkdir()
            rng = np.random.default_rng(22)

            for f in ("trace.png", "suspects/team1_TEST.png"):
                image = rng.integers(0, 256, (240, 240), dtype=np.uint8)
                cv2.imwrite(str(chemin / f), image)

            with patch("tp4.DOS", chemin):
                self.assertIn("Enquête en cours", enquete())
                self.assertIn("INCONNU", enquete(True))