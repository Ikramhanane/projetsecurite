# CryptoBox — TP1, TP2 et TP3

CryptoBox est un laboratoire local de cryptographie classique. Le TP1 regroupe César, la substitution et la transposition. Le TP2 ajoute Vigenère, la recherche d’une clé de longueur connue et le bonus où seul le chiffré est fourni. Le TP3 ajoute les calculs RSA jouet et les empreintes SHA-256 de textes et de fichiers. Python effectue les calculs. Le navigateur affiche le disque de César, les grilles et les résultats.

## Lancer la plateforme sous Windows

1. Placer tous les fichiers dans le même dossier `CryptoBox`.
2. Dans le dossier qui contient `app.py`, ouvrir un terminal et lancer la commande suivante.

   ```powershell
   py app.py
   ```

   <img width="946" height="439" alt="Accueil de la plateforme CryptoBox" src="https://github.com/user-attachments/assets/0fa778e9-e613-49e7-9d1e-08c75a794915" />

3. Ouvrir [CryptoBox sur cet ordinateur](http://127.0.0.1:8000). Garder le terminal ouvert pendant le TP.
4. Arrêter le serveur avec `Ctrl+C`.

Python 3.8 ou plus récent suffit. Si votre installation utilise la commande `python`, exécuter `python app.py`. Sous macOS ou Linux, utiliser `python3 app.py`. Les trois ateliers fonctionnent hors ligne. Les pages sont servies par Python, qui assemble le formulaire partagé des TP1 et TP2 et reçoit les demandes de calcul. Pour aller directement au TP3, ouvrir [RSA jouet et SHA-256](http://127.0.0.1:8000/tp3).

## Saisir un message dans les TP1 et TP2

Les lettres passent en majuscules sans accents avant le calcul. Ainsi, `é` devient `E` et `ç` devient `C`. Les ligatures françaises `œ` et `æ` deviennent `OE` et `AE`. Les espaces simples ou multiples, les retours à la ligne, les chiffres et la ponctuation sont recopiés. Les espaces de début et de fin sont également conservés lors de la copie du résultat. Les mots-clés peuvent être saisis en minuscules ou avec des accents. Après normalisation, ils doivent contenir exclusivement des lettres de A à Z.

Le bouton **Exemple** charge des données d’entraînement pour l’opération sélectionnée. **Réutiliser le texte** remet le résultat dans la zone de saisie. Pour faire un aller-retour, chiffrer le message, cliquer sur ce bouton, sélectionner **Déchiffrer** et relancer avec la même clé.

## TP1

| Atelier | Fonctionnement | Exemple |
|---|---|---|
| César | Chaque lettre se décale du même entier, modulo 26. | `BONJOUR` avec `3` donne `ERQMRXU`. |
| Force brute de César | Les 25 décalages de 1 à 25 sont testés. Le lexique et les fréquences du français classent les textes. Un fragment connu facultatif est prioritaire. | `ERQMRXU` donne la proposition `BONJOUR`, clé `3`. |
| Substitution | La clé contient une permutation des 26 lettres. La première remplace A, la deuxième B, et ainsi de suite. | `ATTAQUE` avec `QWERTYUIOPASDFGHJKLZXCVBNM` donne `QZZQJXT`. |
| Transposition | Les lettres remplissent la grille en lignes. Les colonnes sont lues dans l’ordre alphabétique du mot-clé. Les ex æquo se lisent de gauche à droite. | `RENDEZ VOUS A MIDI` avec `PORTE` donne `ESIEVM RZAN O IDUD`. |

En transposition, seuls les caractères A à Z entrent dans la grille. Les séparateurs reprennent leur place dans le texte de sortie et les X supplémentaires apparaissent à la fin. Le déchiffrement garde ces X car le vrai message peut lui-même finir par X. En César, la clé 0 reste disponible pour les opérations manuelles.

### Captures du TP1

César (chiffrer)

<img width="935" height="445" alt="Chiffrement César" src="https://github.com/user-attachments/assets/7e1ad4fa-b33f-41bb-bde4-e2243140811b" />

César (déchiffrer)

<img width="950" height="444" alt="Déchiffrement César" src="https://github.com/user-attachments/assets/18a2c35e-046c-45f7-8882-ab5ae7d1df3a" />

Force brute

<img width="952" height="445" alt="Force brute de César" src="https://github.com/user-attachments/assets/c6221ca7-bbf5-45a6-88eb-a78ddc0511a6" />

Substitution (chiffrer)

<img width="949" height="443" alt="Chiffrement par substitution" src="https://github.com/user-attachments/assets/a6d502d2-d773-4d1c-be6e-8892b1befbe5" />

Substitution (déchiffrer)

<img width="950" height="443" alt="Déchiffrement par substitution" src="https://github.com/user-attachments/assets/a9c750ce-83e4-417c-8715-6c8d6fbc249a" />

Transposition (chiffrer)

<img width="953" height="446" alt="Chiffrement par transposition" src="https://github.com/user-attachments/assets/7d9a0ffc-0d7d-4126-8acd-cae5bb5f11af" />

Transposition (déchiffrer)

<img width="947" height="447" alt="Déchiffrement par transposition" src="https://github.com/user-attachments/assets/0c71674c-8221-4ecc-bb79-e852789e7a54" />

## TP2 · Partie A et challenge 1

On numérote les lettres de 0 à 25. Pour une lettre M et la lettre K correspondante du mot-clé, le chiffré vaut `(M + K) mod 26`. L’opération inverse est `(C − K) mod 26`. L’indice de clé avance uniquement sur les lettres. Un espace ou le chiffre 9 est recopié et la lettre suivante utilise le décalage encore en attente.

| Message du cours | Clé | Chiffré attendu |
|---|---|---|
| `ATTAQUE A L AUBE` | `CLE` | `CEXCBYG L P CFFG` |
| `Rendez-vous à 14h, porte B` | `LUNE` | `CYAHPT-ISFM N 14L, AIEXP V` |
| `WACH NE9RAW` | `TP` | `PPVW GT9KPP` |
| `La clé est cachée.` | `SECRET` | `DE ECI XKX ERGAWI.` |
| `Bonjour, ça va ?` | `TP` | `UDGYHJK, RT KT ?` |

Pour le challenge 1, ouvrir **Chiffre de Vigenère → Déchiffrer**, coller le chiffré du binôme et saisir la clé fournie. Lire le flag dans le texte déchiffré. Lorsqu’il contient `BSD{…}`, le bouton **Copier le flag** recopie le premier flag complet trouvé, accolades comprises.

## TP2 · Partie B et challenge 2

1. Ouvrir **Retrouver la clé**. Saisir le texte chiffré et la longueur L donnée dans le sujet.
2. Pour analyser les fréquences, le programme garde uniquement les lettres. Pour L = 3, les positions 1, 4, 7… forment la première colonne. Les positions 2, 5, 8… forment la deuxième.
3. Dans la **méthode du cours**, chaque colonne est traitée comme un César. On suppose que sa lettre la plus fréquente est le E chiffré. Si G domine, le décalage est `(6 − 4) mod 26 = 2`. La lettre de clé est donc C. En cas d’égalité de fréquence, la première lettre par ordre alphabétique est retenue.
4. Les lettres obtenues, remises dans l’ordre des colonnes, forment la clé proposée. Ouvrir **Voir le calcul par colonne** pour suivre la reconstruction, puis **Vérifier le texte déchiffré** pour juger si le résultat est lisible.
5. Si le E domine rarement dans certaines colonnes, essayer **Profil français**. Cette option compare les 26 décalages avec les fréquences de tout l’alphabet français. Elle peut donc donner une proposition différente.

Pour le challenge 2, **la clé retrouvée est la réponse**. Le sélecteur **Format à copier** produit exactement la chaîne demandée. Par exemple, une clé d’entraînement `LUNE` se copie sous la forme `LUNE` ou `BSD{LUNE}`, selon la consigne.

Vigenère (chiffrer)

<img width="951" height="438" alt="Chiffrement Vigenère" src="https://github.com/user-attachments/assets/84720ad8-e207-4e3a-b014-02ad51b9ae44" />

Vigenère (déchiffrer)

<img width="952" height="442" alt="Déchiffrement Vigenère" src="https://github.com/user-attachments/assets/7c5fe52e-2bf7-4c3b-af17-4d542f9391de" />

Retrouver la clé

<img width="935" height="440" alt="Recherche de la clé" src="https://github.com/user-attachments/assets/f24b6f16-85c7-4e0a-8348-462b4d2767c7" />

## Bonus · La clé seule

Ouvrir **Bonus**, coller le chiffré et cliquer sur **Estimer la clé**. Pour chaque longueur candidate de 2 à 10 qui laisse au moins deux lettres par colonne, le programme estime la meilleure lettre par colonne avec le profil français. Il additionne les scores et applique une pénalité par lettre de clé pour limiter les solutions artificiellement longues. Si le motif se répète exactement, sa période minimale est retenue. Par exemple, `CLECLE` se réduit à `CLE`.

Le résultat copiable contient uniquement la clé proposée au format choisi. Aucune longueur n’est à saisir ni à remettre. Les fréquences donnent une estimation, surtout lorsque le texte est court ou contient principalement des noms propres. Les textes fournis par le bouton **Exemple** servent à s’entraîner. Les flags à remettre proviennent des sujets propres au binôme.

<img width="948" height="445" alt="Estimation de la clé" src="https://github.com/user-attachments/assets/21684b38-d133-420a-b301-23cd1097a7b2" />

## Fichiers

| Fichier | Rôle |
|---|---|
| `app.py` | Serveur local, routes des pages et API de calcul |
| `crypto.py` | Normalisation, chiffrements du TP1, Vigenère et analyse du TP2 |
| `index.html` | Page du TP1 |
| `tp2.html` | Page du TP2 |
| `atelier.html` | Formulaire, résultats et tableau des colonnes communs aux deux pages |
| `style.css` | Mise en page adaptative, couleurs et transitions |
| `atelier.js` | Navigation, opérations, exemples, affichage et copie des résultats |
| `instrument.js` | Disque et grilles animés, avec prise en compte de la préférence de mouvement réduit |
| `test_crypto.py` | Tests du TP1, vecteurs du cours, espaces et recherche de clés |
| `tp3.py` | Boucles RSA, vérifications, calcul et comparaison des empreintes, bonus du groupe 22 |
| `tp3.html`, `tp3.js` | Formulaires indépendants du TP3 et affichage des calculs |
| `test_tp3.py` | Tests RSA, texte, fichiers binaires et trois challenges du groupe 22 |
| `.gitignore` | Exclusions du dépôt |

## Vérifier le projet

Depuis le dossier du projet, exécuter les tests.

```powershell
py -m unittest -v
```

Les tests du TP3 couvrent les vecteurs du cours, les clés invalides, les fichiers vides, un fichier binaire de plusieurs blocs et les trois résultats du groupe 22. Les tests des TP1 et TP2 couvrent les exemples des deux premières séances, les deux sens de Vigenère, les positions des séparateurs, les X finaux, les clés invalides, la méthode du E, le profil français et le bonus. Le serveur écoute uniquement sur la boucle locale. Les algorithmes classiques de ces ateliers sont destinés au travail pédagogique.

## TP3 · RSA jouet et SHA-256

Depuis [la page du TP3](http://127.0.0.1:8000/tp3), choisir l’opération dans le menu. **Factoriser n** accepte un module saisi à la main. **Trouver l’inverse d** accepte directement e et φ. Chaque formulaire fonctionne indépendamment.

### A. Comment fonctionne RSA ?

RSA est un chiffrement asymétrique. Le destinataire partage la clé publique `(n, e)` qui permet de chiffrer. Il garde la clé privée `(n, d)` qui permet de déchiffrer. Le calcul `a mod n` donne le reste de la division de a par n. Dans cette version pédagogique, les petits nombres permettent de suivre chaque étape.

1. Choisir deux nombres premiers distincts p et q. La fonction `premier` essaie les diviseurs à partir de 2. Elle s’arrête lorsque le carré du diviseur dépasse le nombre testé.
2. Calculer le module `n = p × q`, puis `φ = (p − 1) × (q − 1)`. Ici, φ compte les entiers de 1 à n qui sont premiers avec n.
3. Choisir `1 < e < φ`. La fonction `verifier_e` parcourt **tous les entiers de 2 à e inclus**. Si l’un d’eux divise à la fois e et φ, elle refuse la clé. Par exemple, pour e = 15 et φ = 40, le diviseur commun 5 empêche le calcul de l’inverse.
4. La fonction `exposant_prive` essaie d = 1, 2, 3… et garde le premier qui vérifie `(e × d) % φ == 1`. Avec p = 5, q = 11 et e = 3, on obtient n = 55 et φ = 40. L’inverse est d = 27 car `3 × 27 = 81 = 2 × 40 + 1`.
5. Pour chiffrer un entier m entre 0 et n − 1, calculer `c = m^e mod n`. Pour le déchiffrer, calculer `m = c^d mod n`. La notation `^` désigne ici une puissance mathématique. Dans le code Python, la fonction `puissance_mod` part de 1 et répète exactement autant de multiplications que la valeur de l’exposant. À chaque multiplication, elle conserve le reste modulo n.

**Pourquoi retrouve-t-on le message ?** Les deux opérations successives reviennent à élever m à la puissance e × d. Comme e × d vaut 1 plus un multiple de φ, le résultat redonne m modulo p et modulo q. Les deux nombres premiers sont distincts, donc le résultat redonne aussi m modulo leur produit n. Pour m = 9, les trois multiplications modulo 55 donnent successivement 9, 26 et 14. Le déchiffrement de 14 avec d = 27 redonne 9.

**Comment chiffrer un mot ?** Dans **Chiffrer**, choisir **Mot**. Le programme associe A à 0, B à 1, …, Z à 25. Il exige n > 25 pour que ces 26 valeurs soient représentables. Le mot BSD devient 1, 18, 3. Avec e = 3 et n = 55, les blocs obtenus sont **1 2 27**. Dans **Déchiffrer**, chaque bloc est reconverti en une lettre après application de d. Les lettres répétées produisent des blocs répétés avec la même clé. Cette convention est celle du RSA jouet du TP.

**Pourquoi factoriser ?** Connaître p et q permet de recalculer φ, puis d si e est connu. Sur les petits modules du sujet, `factoriser` essaie 2, 3, 4… jusqu’au premier diviseur. Son quotient donne le second facteur. Le programme vérifie qu’il a trouvé deux nombres premiers distincts.

| Test du cours | Résultat à l’écran |
|---|---|
| Fabriquer les clés pour p = 5, q = 11, e = 3 | n = 55, φ = 40, d = 27 |
| Chiffrer 9 avec (55, 3), puis déchiffrer 14 avec (55, 27) | 14, puis 9 |
| Chiffrer BSD, puis déchiffrer ses trois blocs avec ces clés | 1 2 27, puis BSD |
| Fabriquer les clés pour p = 61, q = 53, e = 17 | n = 3233, φ = 3120, d = 2753 |
| Chiffrer 65 avec (3233, 17) | 2790 |

### B. Que calcule SHA-256 ?

SHA-256 transforme une suite d’octets de longueur variable en **256 bits**, soit 32 octets. L’écriture en hexadécimal utilise deux caractères par octet, donc l’empreinte affichée contient toujours **64 caractères**. Une même suite d’octets donne toujours la même empreinte. Modifier un seul octet change généralement de nombreux bits de l’empreinte. Retrouver une entrée quelconque à partir d’une empreinte est conçu pour être difficile.

**Texte.** Python encode le texte en UTF-8 puis appelle `hashlib.sha256`. L’application conserve les espaces, la casse et les retours à la ligne du champ. On peut effacer le champ et hacher le texte vide.

| Texte exact | SHA-256 en hexadécimal |
|---|---|
| `abc` | `ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad` |
| Vide (aucun caractère) | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `BSD` | `49d9777da612e1f4e9269fa9f93ea324a66f9dcc7722ad812de124ef3f266d93` |

**Fichier.** Dans **Empreintes de fichiers**, sélectionner un PDF, une image ou tout autre fichier. Le navigateur transmet ses octets au serveur Python local. La fonction `empreinte_fichier` lit le flux binaire par blocs d’au plus 64 Kio et appelle `update` sur la même empreinte. Le nom du fichier et sa date de modification n’entrent pas dans le calcul. Un fichier vide est valide.

**Comparaison.** Choisir le deuxième fichier, puis **Comparer les deux fichiers**. Le serveur calcule une empreinte pour chacun. Deux empreintes différentes prouvent que les contenus diffèrent. Si elles sont égales, l’application affiche « Fichiers identiques ». Une collision reste théoriquement possible. Pour un contrôle d’intégrité, l’empreinte de référence doit provenir d’une source de confiance.

Les mêmes fonctions peuvent se tester directement sur disque en Python.

```python
from tp3 import comparer_fichiers, empreinte_fichier

with open("original.bin", "rb") as fichier:
    print(empreinte_fichier(fichier))

with open("original.bin", "rb") as premier, open("copie.bin", "rb") as second:
    print(comparer_fichiers(premier, second)["identiques"])
```

![Deux fichiers dont seul le dernier octet change donnent deux empreintes différentes](captures/comparaison-fichiers.png)

### Refaire les trois challenges du groupe 22

| Question | Manipulation dans le TP3 | Résultat calculé |
|---|---|---|
| Flag RSA | **Déchiffrer → Exemple → Déchiffrer**. La page charge n = 16999, d = 14753 et les huit blocs. | `BSD{TDJFTTUC}` |
| Flag casse RSA | **Factoriser n → Exemple → Factoriser**. Pour n = 30227 et e = 19, le programme trouve p = 167, q = 181, φ = 29880, puis d = 17299. Il applique cette clé aux huit blocs. | `BSD{UKMFDDLD}` |
| Bonus | **Bonus · Quatre lettres → Rechercher le mot du groupe 22**. Python parcourt les mots de AAAA à ZZZZ et s’arrête à la première empreinte égale à celle du sujet. | `BSD{URST}` au 363 500e essai |

Le bonus exploite la contrainte de quatre majuscules. Il n’y a que 26⁴ = 456 976 candidats possibles. Pour chaque candidat, le programme calcule l’empreinte et la compare à la cible du sujet, `704f64357d63d4006558acb6d252b44823031cca86dc0386db281ec42e2a5801`.

![Factorisation de 30227 et déchiffrement des blocs du groupe 22](captures/factorisation-groupe22.png)
<img width="875" height="439" alt="image" src="https://github.com/user-attachments/assets/cdaf5e03-96fd-4890-bfd1-f4a0032164ae" />


<img width="794" height="301" alt="image" src="https://github.com/user-attachments/assets/8fa7e1a9-10a0-4387-bb5e-3899f4e35e4f" />


### B · Contrôler un texte ou un fichier

SHA-256 transforme une suite d’octets en une empreinte de 256 bits, affichée avec 64 caractères hexadécimaux. Pour le texte, Python utilise `hashlib.sha256` sur les octets UTF-8. Essayer `abc` dans les deux zones, puis modifier une lettre dans la deuxième. Une différence d’espace ou de retour à la ligne change aussi les octets.

Pour un fichier, sélectionner le premier fichier puis cliquer sur **Calculer les empreintes**. Pour comparer, sélectionner aussi un deuxième fichier. Le navigateur utilise la fonction SHA-256 standard de Web Crypto sur les octets des fichiers, y compris pour un PDF, une image ou un fichier vide. Le nom du fichier ne participe pas au calcul.

<img width="851" height="407" alt="image" src="https://github.com/user-attachments/assets/42efe34d-6367-4685-98e2-f2894050a9d4" />


### Bonus · Quatre majuscules

**Voir l’empreinte** et **Résoudre le défi** utilisent l’empreinte de démonstration intégrée. Le programme parcourt les mots de AAAA à ZZZZ et affiche le mot correspondant et le nombre d’essais.

Pour essayer la vérification :

1. Cliquer sur **Exemple** dans la section **Bonus · Le mot de quatre lettres**. Les deux champs se remplissent avec `LUNE` et son empreinte.
2. Cliquer sur **Vérifier le mot proposé**. L’application affiche **Le mot correspond.**
3. Remplacer `LUNE` par `LUNA` et cliquer à nouveau sur **Vérifier le mot proposé**. L’application affiche **Empreinte différente.**
<img width="418" height="389" alt="image" src="https://github.com/user-attachments/assets/b3557011-b849-4eb7-89c7-82c267282ea5" />

### Tests

Exécuter `py -m unittest -v` depuis le dossier du projet. Le fichier `test_tp3.py` couvre les deux exemples RSA, l’alphabet complet, les clés et blocs invalides, les empreintes de texte et le bonus de démonstration.

## TP4 - L'interro a fuite

### Fonctionnalites

- Importation et affichage de la trace.
- Importation et affichage des empreintes du carnet.
- Saisie manuelle des scores de similarite.
- Classement des scores par ordre decroissant.
- Seuil de validation strictement superieur a 0.60.
- Dechiffrement du message avec Vigenere.
- Extraction du code et generation du flag.
- Generation et telechargement du rapport Markdown.

### Comparaison des empreintes

Les scores sont calcules avec le programme OpenCV du professeur,
puis saisis dans CryptoBox.
Les scores des exemples sont fictifs.

### Le piege

Le coupable ne figure pas dans notre carnet initial.
Si aucun score ne depasse 0.60, la reponse est INCONNU.

### Tests unitaires

40 tests Python executes avec succes.
Ces tests ne couvrent pas la comparaison OpenCV ni
les interactions JavaScript dans le navigateur.

