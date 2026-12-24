# CryptoBox — Quatre TP de cryptographie et de biométrie

**Module Bio & Sécurisation des Données · Team 22**

CryptoBox est une application locale développée en Python et JavaScript. Elle permet de suivre les calculs d’un chiffrement, de vérifier le résultat avec un exemple et de réutiliser les méthodes étudiées dans une enquête.

| TP | Question étudiée | Méthode |
|---|---|---|
| **TP1 — Chiffrements classiques** | Comment une clé transforme-t-elle les lettres ou leur ordre ? | César, substitution et transposition par colonnes |
| **TP2 — Vigenère** | Comment appliquer plusieurs décalages successifs à un même texte ? | Mot-clé répété et calculs modulo 26 |
| **TP3 — RSA et SHA-256** | Comment chiffrer avec une paire de clés et vérifier le contenu d’un fichier ? | Calculs modulaires RSA et empreintes SHA-256 |
| **TP4 — L’interro a fuité** | La trace retrouvée sur une clé USB correspond-elle à une empreinte de la promotion ? | Comparaison d’images avec OpenCV et décision par seuil |

**Résultat de l’enquête de la Team 22 : `INCONNU`.** Nous avons comparé notre trace aux **49 fiches de l’archive officielle**. Le meilleur score est **0,406704**, alors que le sujet exige un score **strictement supérieur à 0,60**. Le tableau complet figure dans la section TP4.

## 1. Installation et lancement

Ouvrir dans VS Code le dossier qui contient `app.py` et `requirements.txt`. Depuis le terminal du projet, avec l’environnement Python activé, exécuter :

```powershell
python -m pip install -r requirements.txt
python app.py
```

Ouvrir [la plateforme CryptoBox](http://127.0.0.1:8000/) dans le navigateur. Le terminal reste ouvert pendant l’utilisation. Pour arrêter le serveur, appuyer sur **Ctrl + C**.

| Commande | Utilité |
|---|---|
| `python app.py` | Démarrer le serveur et accéder aux quatre TP. |
| `python -m unittest -v` | Exécuter les tests unitaires Python et afficher le résultat de chaque test. |
| `python enquete_tp4.py` | Comparer la trace aux empreintes du dossier local `donnees_tp4/suspects/`. |

![Accueil de la plateforme CryptoBox](https://github.com/user-attachments/assets/0fa778e9-e613-49e7-9d1e-08c75a794915)

## 2. TP1 — Les chiffrements classiques

### 2.1. Comment nous préparons le texte

Avant de calculer, nous utilisons un alphabet commun de 26 lettres. Les lettres passent en majuscules et les accents sont normalisés : `é` devient `E` et `ç` devient `C`. Les lettres de `A` à `Z` correspondent aux nombres de `0` à `25`.

La plateforme accepte aussi les espaces, les chiffres et la ponctuation. Cela permet de saisir une phrase entière et de conserver ses séparateurs à l’affichage. Après un chiffrement suivi d’un déchiffrement, on retrouve le texte normalisé : `Bonjour !` revient sous la forme `BONJOUR !`.

### 2.2. César — un même décalage pour chaque lettre

La clé de César est un entier `k`. Pour une lettre de valeur `M`, nous calculons :

- **Chiffrement :** `C = (M + k) mod 26`.
- **Déchiffrement avec la clé :** `M = (C − k) mod 26`.

Le modulo 26 permet de revenir au début de l’alphabet. Par exemple, avec une clé de `3`, la lettre `Z`, de valeur `25`, donne `(25 + 3) mod 26 = 2`, soit `C`.

**Exemple du projet : `BONJOUR`, clé `3`.**

| Lettre | B | O | N | J | O | U | R |
|---|---:|---:|---:|---:|---:|---:|---:|
| Valeur initiale | 1 | 14 | 13 | 9 | 14 | 20 | 17 |
| Valeur après décalage | 4 | 17 | 16 | 12 | 17 | 23 | 20 |
| Lettre obtenue | E | R | Q | M | R | X | U |

Le message chiffré est **`ERQMRXU`**. Pour vérifier la première lettre dans le sens inverse, `(4 − 3) mod 26 = 1` redonne `B`.

### 2.3. Substitution — une correspondance entre deux alphabets

La clé est une permutation des 26 lettres. La lettre située à la première position de la clé remplace `A`, la deuxième remplace `B`, et ainsi de suite. Chaque lettre doit apparaître une seule fois dans la clé pour que la correspondance soit réversible.

| Alphabet | Contenu |
|---|---|
| Alphabet de départ | `ABCDEFGHIJKLMNOPQRSTUVWXYZ` |
| Alphabet de remplacement | `QWERTYUIOPASDFGHJKLZXCVBNM` |

Avec cette clé, `A` devient `Q`, `T` devient `Z`, `Q` devient `J`, `U` devient `X` et `E` devient `T`. En appliquant ces remplacements au mot `ATTAQUE`, on obtient **`QZZQJXT`**.

Pour déchiffrer, on repère chaque caractère reçu dans l’alphabet de remplacement. Sa position donne la lettre correspondante dans l’alphabet de départ. Ainsi, `Z` se trouve à la position associée à `T`.

### 2.4. Transposition — écrire en lignes et lire en colonnes

Le mot-clé détermine le nombre de colonnes. Nous remplissons la grille de gauche à droite, puis nous lisons ses colonnes dans l’ordre alphabétique des lettres du mot-clé.

**Exemple :** message `ABCDEF`, clé `BAC`.

| B | A | C |
|:---:|:---:|:---:|
| A | B | C |
| D | E | F |

1. La colonne marquée `A` donne `BE`.
2. La colonne marquée `B` donne `AD`.
3. La colonne marquée `C` donne `CF`.

Le résultat est **`BEADCF`**. Pour retrouver le message, on replace ces blocs dans les colonnes correspondantes, puis on relit les lignes : `ABC`, puis `DEF`.

Lorsque la dernière ligne est incomplète, le programme peut ajouter des `X`. Ces caractères sont conservés au déchiffrement, car un texte original peut lui-même se terminer par `X`. Si le mot-clé contient deux lettres identiques, leur position de gauche à droite détermine leur ordre de lecture.

<details>
<summary>Voir les captures du TP1</summary>

![César — chiffrement](https://github.com/user-attachments/assets/7e1ad4fa-b33f-41bb-bde4-e2243140811b)

![César — déchiffrement](https://github.com/user-attachments/assets/18a2c35e-046c-45f7-8882-ab5ae7d1df3a)

![Atelier complémentaire de César](https://github.com/user-attachments/assets/c6221ca7-bbf5-45a6-88eb-a78ddc0511a6)

![Substitution — chiffrement](https://github.com/user-attachments/assets/a6d502d2-d773-4d1c-be6e-8892b1befbe5)

![Substitution — déchiffrement](https://github.com/user-attachments/assets/a9c750ce-83e4-417c-8715-6c8d6fbc249a)

![Transposition — chiffrement](https://github.com/user-attachments/assets/7d9a0ffc-0d7d-4126-8acd-cae5bb5f11af)

![Transposition — déchiffrement](https://github.com/user-attachments/assets/0c71674c-8221-4ecc-bb79-e852789e7a54)

</details>

## 3. TP2 — Le chiffre de Vigenère

### 3.1. Comment intervient la clé ?

Dans Vigenère, le décalage dépend de la lettre courante du mot-clé. Avec la clé `CLE`, les décalages sont successivement `2`, `11` et `4`. Une fois la dernière lettre utilisée, on reprend au début de la clé.

Pour une lettre `M` du message et la valeur `K` de la lettre de clé correspondante :

- **Chiffrer :** `C = (M + K) mod 26`.
- **Déchiffrer avec la clé :** `M = (C − K) mod 26`.

### 3.2. Calcul complet sur le mot `ATTAQUE`

| Position | Message | Clé | Calcul du chiffrement | Résultat |
|---:|:---:|:---:|---|:---:|
| 1 | A = 0 | C = 2 | `(0 + 2) mod 26 = 2` | C |
| 2 | T = 19 | L = 11 | `(19 + 11) mod 26 = 4` | E |
| 3 | T = 19 | E = 4 | `(19 + 4) mod 26 = 23` | X |
| 4 | A = 0 | C = 2 | `(0 + 2) mod 26 = 2` | C |
| 5 | Q = 16 | L = 11 | `(16 + 11) mod 26 = 1` | B |
| 6 | U = 20 | E = 4 | `(20 + 4) mod 26 = 24` | Y |
| 7 | E = 4 | C = 2 | `(4 + 2) mod 26 = 6` | G |

**Résultat : `CEXCBYG`.** Les deux `T` consécutifs donnent ici `E` puis `X`, car ils sont associés à deux lettres de clé différentes. Pour vérifier le deuxième caractère dans l’autre sens, `(4 − 11) mod 26 = 19` redonne bien `T`.

### 3.3. Espaces, chiffres et retours à la ligne

**La clé avance uniquement sur les lettres.** Un espace, un chiffre ou un signe de ponctuation est recopié sans consommer de lettre du mot-clé. Le caractère alphabétique suivant utilise la position de clé restée en attente.

| Texte saisi | Clé | Résultat attendu |
|---|---|---|
| `ATTAQUE A L AUBE` | `CLE` | `CEXCBYG L P CFFG` |
| `WACH NE9RAW` | `TP` | `PPVW GT9KPP` |
| `Bonjour, ça va ?` | `TP` | `UDGYHJK, RT KT ?` |

Nous vérifions le module de deux façons. La comparaison avec une valeur attendue contrôle le calcul lettre par lettre. L’aller-retour vérifie ensuite que chiffrement et déchiffrement utilisent la même convention. Cette gestion des séparateurs est réutilisée au TP4 pour le message présenté sur plusieurs lignes.

<details>
<summary>Voir les captures du TP2</summary>

![Vigenère — chiffrement](https://github.com/user-attachments/assets/84720ad8-e207-4e3a-b014-02ad51b9ae44)

![Vigenère — déchiffrement](https://github.com/user-attachments/assets/7c5fe52e-2bf7-4c3b-af17-4d542f9391de)

![Deuxième atelier du TP2](https://github.com/user-attachments/assets/f24b6f16-85c7-4e0a-8348-462b4d2767c7)

![Atelier bonus du TP2](https://github.com/user-attachments/assets/21684b38-d133-420a-b301-23cd1097a7b2)

</details>

## 4. TP3 — RSA et SHA-256

### 4.1. RSA — vérifier une paire de clés

Le TP utilise de petits nombres pour permettre une vérification à la main. Dans l’exemple du cours, les nombres premiers fournis sont `p = 5` et `q = 11`.

| Quantité | Calcul | Valeur |
|---|---|---:|
| Module `n` | `5 × 11` | 55 |
| `φ(n)` | `(5 − 1) × (11 − 1)` | 40 |
| Exposant public fourni `e` | Valeur de l’exemple | 3 |
| Exposant privé de l’exemple `d` | `3 × 27 = 81 = 2 × 40 + 1` | 27 |

La dernière ligne vérifie que `e × d` donne un reste de `1` modulo `φ(n)`. Avec la convention d’écriture du projet, la clé publique est `(n, e) = (55, 3)` et la clé privée de l’exemple est `(n, d) = (55, 27)`.

### 4.2. RSA — chiffrer un entier et vérifier le retour

Le chiffrement d’un entier `m` est donné par `c = mᵉ mod n`. Le programme pédagogique effectue les multiplications et conserve le reste modulo `n` à chaque étape.

Pour `m = 9`, `e = 3` et `n = 55` :

1. Après la première multiplication : `9 mod 55 = 9`.
2. Après la deuxième : `9 × 9 mod 55 = 81 mod 55 = 26`.
3. Après la troisième : `26 × 9 mod 55 = 234 mod 55 = 14`.

Le bloc chiffré est **`14`**. Le déchiffrement avec la clé privée fournie calcule `14²⁷ mod 55` et redonne **`9`**.

### 4.3. RSA — passer d’un entier à un mot

Chaque lettre devient un entier de `0` à `25`. Le module `n` doit donc être supérieur à `25`. Pour le mot `BSD`, nous obtenons les valeurs `1`, `18` et `3`.

| Lettre | Valeur | Calcul avec `(55, 3)` | Bloc |
|:---:|---:|---|---:|
| B | 1 | `1³ mod 55` | 1 |
| S | 18 | `18³ mod 55` | 2 |
| D | 3 | `3³ mod 55` | 27 |

Le mot `BSD` donne **`1 2 27`**. L’opération inverse applique la clé privée à chaque bloc, puis convertit les trois entiers retrouvés en lettres.

### 4.4. SHA-256 — vérifier le contenu d’un texte ou d’un fichier

SHA-256 transforme une suite d’octets en une empreinte numérique de **256 bits**. Cela représente `256 / 8 = 32` octets. Deux caractères hexadécimaux représentent un octet : l’affichage final contient donc **64 caractères hexadécimaux**.

- **Texte.** Le calcul porte sur les octets UTF-8 du texte saisi. Un espace ou un retour à la ligne supplémentaire fait partie de l’entrée.
- **Fichier.** Le calcul porte sur les octets du contenu binaire. Renommer un fichier en conservant exactement ses octets conserve son empreinte.
- **Comparaison.** Nous calculons une empreinte pour chaque fichier. Deux empreintes différentes prouvent que les contenus diffèrent.

Pour vérifier l’outil, saisir `abc` sans espace ni retour à la ligne. L’empreinte attendue est :

```text
ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
```

**Pourquoi changer de méthode au TP4 ?** Deux prises de vue du même doigt peuvent différer par leur rotation, leur cadrage ou leur flou. Leurs octets peuvent donc être différents, même si les motifs visibles correspondent. Le TP4 mesure cette ressemblance dans l’image avec OpenCV.

<details>
<summary>Voir les captures du TP3</summary>

![Comparaison des empreintes de deux fichiers](captures/comparaison-fichiers.png)

![Exercice RSA du groupe 22](captures/factorisation-groupe22.png)

![Premier exercice du groupe 22](https://github.com/user-attachments/assets/cdaf5e03-96fd-4890-bfd1-f4a0032164ae)

![Deuxième capture du groupe 22](https://github.com/user-attachments/assets/8fa7e1a9-10a0-4387-bb5e-3899f4e35e4f)

![Contrôle d’un texte ou d’un fichier](https://github.com/user-attachments/assets/42efe34d-6367-4685-98e2-f2894050a9d4)

![Atelier bonus du TP3](https://github.com/user-attachments/assets/b3557011-b849-4eb7-89c7-82c267282ea5)

</details>

## 5. TP4 — Enquête « L’interro a fuité »

### 5.1. La mission de la Team 22

Une trace digitale partielle a été relevée sur une clé USB. Notre équipe doit déterminer si cette trace appartient à l’une des équipes de la promotion. Le sujet fournit également un message chiffré avec Vigenère. La clé associée à une empreinte ne peut être retenue qu’après validation de la correspondance biométrique.

Nous gardons **la même trace** pendant toute l’enquête. Ce sont les empreintes complètes auxquelles elle est comparée qui changent.

| Donnée | Rôle dans notre enquête |
|---|---|
| `trace.png` | Trace inconnue attribuée à notre groupe pour l’enquête. Elle sert de référence à chaque comparaison. |
| `PECHER.png` | Empreinte complète de la Team 22 dans le carnet. Elle est testée comme toutes les autres fiches. |
| Carnet initial | Cinq empreintes permettant de commencer les comparaisons. |
| Archive officielle du professeur | Base finale de 49 fiches servant à établir la réponse de la Team 22. |

### 5.2. Comment nous avons constitué la base

Nous avons d’abord testé les cinq fiches du carnet initial. Nous avons ensuite ajouté les empreintes échangées entre équipes. Le dossier partagé contenait des copies : une même image pouvait apparaître sous le nom de sa clé et sous un nom contenant le numéro de team.

Le programme local compare les pixels en niveaux de gris pour regrouper les copies identiques. Cette première comparaison a produit **47 images distinctes**. Après réception du ZIP du professeur, nous avons effectué le calcul final **directement sur les 49 fiches de l’archive officielle**, en conservant une ligne par fiche. Les résultats présentés ci-dessous proviennent exclusivement de cette dernière exécution.

### 5.3. Comment OpenCV calcule le score d’une fiche

1. **Charger les images en niveaux de gris.** Chaque pixel est représenté par une intensité. Les crêtes et les sillons du doigt forment le motif à comparer.
2. **Réduire les dimensions de moitié.** Nous appliquons `fx = 0.5` et `fy = 0.5` aux deux images. La trace et l’empreinte gardent ainsi la même échelle relative.
3. **Faire tourner la trace.** Les angles vont de `−60°` à `+60°` inclus, par pas de `3°`. Le nombre d’orientations est `(60 − (−60)) / 3 + 1 = 41`.
4. **Extraire le centre de la trace tournée.** Pour une trace de hauteur `h` et de largeur `w`, la région conservée est `r[h//4:3*h//4, w//4:3*w//4]`. Nous limitons ainsi l’influence du fond gris de la clé USB et des bords.
5. **Chercher ce centre dans l’empreinte complète.** `cv2.matchTemplate` déplace la région centrale sur l’image du suspect. La méthode `cv2.TM_CCOEFF_NORMED` mesure, à chaque position, la corrélation entre les variations d’intensité des deux régions.
6. **Conserver le meilleur score.** Pour chaque angle, nous gardons la meilleure position. Parmi les 41 orientations, nous retenons ensuite le maximum obtenu pour cette fiche.

Pour **49 fiches**, cela représente **49 × 41 = 2 009 recherches de motif**. Chaque recherche examine plusieurs positions possibles et le tableau final conserve **un seul score par fiche**.

### 5.4. Pourquoi utiliser le seuil de 0,60 ?

Le seuil est fixé par le professeur pour ce jeu de données. Nous appliquons la règle à la valeur calculée avant l’arrondi d’affichage.

| Résultat du calcul | Décision |
|---|---|
| Le meilleur score dépasse strictement `0,60`. | Retenir la fiche correspondante et utiliser la clé indiquée pour lire le message. |
| Le meilleur score est inférieur ou égal à `0,60` après comparaison des 49 fiches. | Conclure au faux doigt et répondre `INCONNU`. |

Le classement indique **quelle fiche ressemble le plus à la trace parmi celles testées**. Le seuil permet de décider **si cette ressemblance suffit pour retenir la fiche**. La valeur obtenue est un score de corrélation ; elle ne s’interprète pas comme une probabilité de culpabilité.

### 5.5. Tableau de comparaison des 49 fiches officielles

| Rang | Fiche officielle | Score maximal | Dépasse 0,60 ? |
|---:|---|---:|:---:|
| 1 | `CERISIER.png` | **0,406704** | Non |
| 2 | `PLATANE.png` | 0,398427 | Non |
| 3 | `PIVOINE.png` | 0,376281 | Non |
| 4 | `MUSCADE.png` | 0,364176 | Non |
| 5 | `FUSAIN.png` | 0,349659 | Non |
| 6 | `MENTHE.png` | 0,335783 | Non |
| 7 | `TAMARIN.png` | 0,334607 | Non |
| 8 | `ORCHIDEE.png` | 0,330369 | Non |
| 9 | `BAMBOU.png` | 0,323245 | Non |
| 10 | `ANIS.png` | 0,317192 | Non |
| 11 | `ACACIA.png` | 0,311666 | Non |
| 12 | `SAFRAN.png` | 0,311064 | Non |
| 13 | `SEQUOIA.png` | 0,307039 | Non |
| 14 | `POIVRIER.png` | 0,298523 | Non |
| 15 | `AMANDE.png` | 0,298032 | Non |
| 16 | `BASILIC.png` | 0,290154 | Non |
| 17 | `ERABLE.png` | 0,289322 | Non |
| 18 | `NOYER.png` | 0,286895 | Non |
| 19 | `CHENE.png` | 0,282205 | Non |
| 20 | `VANILLE.png` | 0,280451 | Non |
| 21 | `MYRTILLE.png` | 0,280048 | Non |
| 22 | `PIMENT.png` | 0,275870 | Non |
| 23 | `BOULEAU.png` | 0,274127 | Non |
| 24 | `COTON.png` | 0,273466 | Non |
| 25 | `JASMIN.png` | 0,272681 | Non |
| 26 | `LAVANDE.png` | 0,270770 | Non |
| 27 | `GINGEMBRE.png` | 0,270385 | Non |
| 28 | `ORANGER.png` | 0,266133 | Non |
| 29 | `ROMARIN.png` | 0,264628 | Non |
| 30 | `MIMOSA.png` | 0,263379 | Non |
| 31 | `MELEZE.png` | 0,258910 | Non |
| 32 | `FIGUIER.png` | 0,257516 | Non |
| 33 | `NOISETTE.png` | 0,257516 | Non |
| 34 | `HETRE.png` | 0,254418 | Non |
| 35 | `CORIANDRE.png` | 0,248025 | Non |
| 36 | `CANNELLE.png` | 0,247997 | Non |
| 37 | `SAPIN.png` | 0,246654 | Non |
| 38 | `OLIVIER.png` | 0,240635 | Non |
| 39 | `CYPRES.png` | 0,239386 | Non |
| 40 | `CUMIN.png` | 0,232204 | Non |
| 41 | `TULIPE.png` | 0,222303 | Non |
| 42 | `PECHER.png` | 0,220633 | Non |
| 43 | `EBENE.png` | 0,220552 | Non |
| 44 | `PEUPLIER.png` | 0,220491 | Non |
| 45 | `CITRON.png` | 0,220313 | Non |
| 46 | `GLYCINE.png` | 0,215971 | Non |
| 47 | `FRAMBOISE.png` | 0,215880 | Non |
| 48 | `TILLEUL.png` | 0,211816 | Non |
| 49 | `LILAS.png` | 0,190363 | Non |

### 5.6. Piège rencontré et conclusion

**Nous avons rencontré le faux doigt.** La fiche `CERISIER.png`, associée à la Team 23 dans notre carnet initial, arrive en tête avec `0,406704`. La fiche `PLATANE.png` arrive deuxième avec `0,398427`. Leur classement ne suffit pas pour choisir une clé : toutes les deux restent sous le seuil.

L’écart entre le seuil et le maximum mesuré est :

```text
0,600000 − 0,406704 = 0,193296
```

Puisque le **meilleur** résultat est inférieur au seuil, aucune autre fiche du classement ne peut le dépasser. Nous avons donc comparé les 49 fiches sans obtenir de correspondance acceptée.

| Élément demandé | Résultat de la Team 22 |
|---|---|
| Fiches officielles comparées | **49** |
| Meilleure fiche | `CERISIER.png` |
| Meilleur score | **0,406704** |
| Fiches au-dessus du seuil | **0 sur 49** |
| Piège identifié | **Faux doigt** |
| Clé retenue pour le message | Aucune |
| **Réponse à « Enquête ; Le code »** | **`INCONNU`** |

Le déchiffrement et l’extraction du code sont disponibles dans le module TP4 lorsqu’une fiche est retenue. Dans notre enquête, la règle du sujet conduit directement à `INCONNU`. L’annotation bonus concerne une empreinte identifiée ; aucune des 49 fiches ne fournit ici de zone pouvant être présentée comme celle du coupable.

[Consulter le rapport de comparaison](resultats_tp4.md)

### 5.7. Retrouver les étapes dans la plateforme

1. Dans **Trace et carnet**, sélectionner `trace.png`, puis les images du carnet.
2. Exécuter la comparaison Python pour obtenir les mesures.
3. Dans **Tableau des scores**, reporter les résultats et vérifier le maximum ainsi que le nombre de fiches qui dépassent le seuil.
4. Dans **Rapport de l’enquête**, consulter les données saisies et l’explication du piège.

Les boutons **Exemple** servent à découvrir l’interface avec des données de démonstration. Le tableau du présent README reprend les valeurs mesurées lors de l’exécution sur le ZIP officiel.

## 6. Organisation du projet

| Fichier ou dossier | Rôle |
|---|---|
| `app.py` | Serveur local et communication entre les pages et les modules Python. |
| `crypto.py` | Normalisation du texte et opérations de cryptographie classique. |
| `index.html`, `tp2.html`, `atelier.html` | Accueil et formulaires des deux premiers TP. |
| `atelier.js`, `instrument.js`, `style.css` | Interactions, affichage des calculs et présentation de la plateforme. |
| `tp3.py`, `tp3.html`, `tp3.js` | Calculs et interface du TP3. |
| `tp4.py` | Déchiffrement avec une clé fournie, extraction du code et formatage du flag. |
| `tp4.html`, `tp4.js` | Affichage de la trace, du carnet, des scores et du rapport dans le navigateur. |
| `enquete_tp4.py` | Comparaison OpenCV des images locales, classement et génération d’un rapport. |
| `resultats_tp4.md` | Rapport final de la Team 22 contenant les 49 scores officiels. |
| `donnees_tp4/` | Dossier de travail local contenant la trace et les empreintes du carnet. |
| `test_crypto.py`, `test_tp3.py`, `test_projet.py` | Tests unitaires des différents modules. |
| `requirements.txt` | Dépendances Python du projet. |

## 7. Tests et vérifications

```powershell
python -m unittest -v
```

**Dernière exécution complète consignée : 45 tests réussis.**

| Vérification | Éléments contrôlés |
|---|---|
| TP1 et TP2 | Exemples du cours, normalisation, espaces, ponctuation, clés invalides et opérations inverses. |
| TP3 | Calculs RSA pédagogiques, représentation des lettres, empreintes de textes et de fichiers binaires. |
| Module TP4 | Déchiffrement avec une clé fournie, extraction du code, format du flag et traitement des entrées invalides. |
| Enquête OpenCV | Exécution séparée sur les **49 fiches officielles**, classement et vérification du seuil. |
| Interface | Chargement de la trace, sélection des empreintes et affichage des scores dans le navigateur. |

Les **45 tests unitaires** vérifient les fonctions du programme. Les **49 comparaisons d’images** constituent l’expérience réalisée sur les données du professeur. C’est cette expérience qui établit la réponse finale de la Team 22 : **`INCONNU`**.
