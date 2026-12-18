import hashlib
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from app import executer_calcul
from tp3 import comparer_fichiers, empreinte_fichier


def calcul(op, **champs):
    return executer_calcul({"algorithme": "tp3", "operation": op, **champs})


class TestTP3(unittest.TestCase):
    def test_exemples_du_cours(self):
        for p, q, e, d, message, chiffre in [
            (5, 11, 3, 27, 9, 14), (61, 53, 17, 2753, 65, 2790)
        ]:
            with self.subTest(p=p):
                n = p * q
                self.assertEqual(calcul("cles", p=p, q=q, e=e)["d"], d)
                self.assertEqual(calcul("chiffrer", n=n, e=e, valeur=message)["resultat"], chiffre)
                self.assertEqual(calcul("dechiffrer", n=n, d=d, valeur=chiffre)["resultat"], message)
                self.assertEqual(calcul("factoriser", n=n, e=e)["d"], d)

    def test_alphabet_complet(self):
        mot = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        chiffre = calcul("chiffrer_mot", n=55, e=3, message=mot)["resultat"]
        self.assertEqual(calcul("dechiffrer_mot", n=55, d=27, message=chiffre)["resultat"], mot)

    def test_entrees_invalides(self):
        for op, champs in [
            ("cles", dict(p=5, q=5, e=3)), ("cles", dict(p=8, q=11, e=3)),
            ("cles", dict(p=5, q=11, e=10)), ("factoriser", dict(n=53, e=3)),
            ("chiffrer", dict(n=55, e=3, valeur=55)),
            ("chiffrer_mot", dict(n=15, e=3, message="A")),
            ("dechiffrer_mot", dict(n=55, d=27, message="55"))
        ]:
            with self.subTest(op=op, champs=champs), self.assertRaises(ValueError):
                calcul(op, **champs)

    def test_sha256(self):
        attendu = "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
        r = calcul("empreintes", original="abc", recu="abc")
        self.assertEqual(r["original"], attendu)
        self.assertTrue(r["identiques"])
        self.assertFalse(calcul("empreintes", original="été", recu="été ")["identiques"])

    def test_cle_et_inverse_du_cours(self):
        self.assertEqual(calcul("cles", p=5, q=11, e=3),
                         dict(p=5, q=11, n=55, phi=40, e=3, d=27))
        self.assertEqual(calcul("inverse", e=3, phi=40)["d"], 27)
        self.assertEqual(calcul("chiffrer_mot", n=55, e=3, message="BSD")["resultat"], "1 2 27")

    def test_controles_du_module(self):
        for module in (15, 25):
            with self.subTest(n=module), self.assertRaisesRegex(ValueError, "n > 25"):
                calcul("chiffrer_mot", n=module, e=3, message="BSD")
        for n in (7, 25, 30):
            with self.subTest(n=n), self.assertRaises(ValueError):
                calcul("factoriser", n=n)
        with self.assertRaisesRegex(ValueError, "5 divise"):
            calcul("inverse", phi=40, e=15)
        with self.assertRaises(ValueError):
            calcul("dechiffrer_mot", n=55, d=1, message="26")

    def test_sha256_vecteurs_du_sujet(self):
        exemples = [
            ("", "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"),
            ("abc", "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"),
            ("BSD", "49d9777da612e1f4e9269fa9f93ea324a66f9dcc7722ad812de124ef3f266d93"),
        ]
        for texte, attendu in exemples:
            with self.subTest(texte=texte):
                self.assertEqual(calcul("empreinte_texte", message=texte)["resultat"], attendu)

    def test_fichiers_binaires(self):
        with TemporaryDirectory() as dossier:
            a = Path(dossier) / "original.bin"
            b = Path(dossier) / "copie.bin"
            octets = bytes(range(256)) * 300
            for contenu in (b"", octets):
                a.write_bytes(contenu)
                b.write_bytes(contenu)
                with a.open("rb") as premier, b.open("rb") as second:
                    r = comparer_fichiers(premier, second)
                    self.assertTrue(r["identiques"])
                    self.assertEqual(r["original"], hashlib.sha256(contenu).hexdigest())
            b.write_bytes(octets[:-1] + b"X")
            with a.open("rb") as premier, b.open("rb") as second:
                self.assertFalse(comparer_fichiers(premier, second)["identiques"])
            with a.open("rb") as premier, self.assertRaisesRegex(ValueError, "incomplet"):
                empreinte_fichier(premier, len(octets) + 1)

    def test_groupe22_cle_privee(self):
        r = calcul("dechiffrer_mot", n=16999, d=14753,
                   message="16986 15759 7690 7556 16986 16986 13065 12079")
        self.assertEqual(r["resultat"], "TDJFTTUC")

    def test_groupe22_cle_publique(self):
        facteurs = calcul("factoriser", n=30227)
        self.assertEqual(facteurs, dict(n=30227, p=167, q=181, phi=29880))
        k = calcul("factoriser", n=30227, e=19)
        self.assertEqual(k["d"], 17299)
        r = calcul("dechiffrer_mot", n=k["n"], d=k["d"],
                   message="5415 10994 22435 15829 3090 3090 20740 3090")
        self.assertEqual(r["resultat"], "UKMFDDLD")

    def test_bonus_groupe22(self):
        cible = "704f64357d63d4006558acb6d252b44823031cca86dc0386db281ec42e2a5801"
        self.assertEqual(calcul("voir_defi")["empreinte"], cible)
        resultat = calcul("resoudre_defi")
        self.assertEqual(resultat["mot"], "URST")
        self.assertEqual(resultat["essais"], 363500)
        self.assertEqual(hashlib.sha256(resultat["mot"].encode()).hexdigest(), cible)


if __name__ == "__main__":
    unittest.main()