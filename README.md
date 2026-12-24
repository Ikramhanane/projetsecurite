# CryptoBox â€” TP1, TP2 et TP3

CryptoBox est un laboratoire local de cryptographie classique. Le TP1 regroupe CÃ©sar, la substitution et la transposition. Le TP2 ajoute VigenÃ¨re, la recherche dâ€™une clÃ© de longueur connue et le bonus oÃ¹ seul le chiffrÃ© est fourni. Le TP3 ajoute les calculs RSA jouet et les empreintes SHA-256 de textes et de fichiers. Python effectue les calculs. Le navigateur affiche le disque de CÃ©sar, les grilles et les rÃ©sultats.

## Lancer la plateforme sous Windows

1. Placer tous les fichiers dans le mÃªme dossier `CryptoBox`.
2. Dans le dossier qui contient `app.py`, ouvrir un terminal et lancer la commande suivante.

   ```powershell
   py app.py
   ```

   <img width="946" height="439" alt="Accueil de la plateforme CryptoBox" src="https://github.com/user-attachments/assets/0fa778e9-e613-49e7-9d1e-08c75a794915" />

3. Ouvrir [CryptoBox sur cet ordinateur](http://127.0.0.1:8000). Garder le terminal ouvert pendant le TP.
4. ArrÃªter le serveur avec `Ctrl+C`.

Python 3.8 ou plus rÃ©cent suffit. Si votre installation utilise la commande `python`, exÃ©cuter `python app.py`. Sous macOS ou Linux, utiliser `python3 app.py`. Les trois ateliers fonctionnent hors ligne. Les pages sont servies par Python, qui assemble le formulaire partagÃ© des TP1 et TP2 et reÃ§oit les demandes de calcul. Pour aller directement au TP3, ouvrir [RSA jouet et SHA-256](http://127.0.0.1:8000/tp3).

## Saisir un message dans les TP1 et TP2

Les lettres passent en majuscules sans accents avant le calcul. Ainsi, `Ã©` devient `E` et `Ã§` devient `C`. Les ligatures franÃ§aises `Å“` et `Ã¦` deviennent `OE` et `AE`. Les espaces simples ou multiples, les retours Ã  la ligne, les chiffres et la ponctuation sont recopiÃ©s. Les espaces de dÃ©but et de fin sont Ã©galement conservÃ©s lors de la copie du rÃ©sultat. Les mots-clÃ©s peuvent Ãªtre saisis en minuscules ou avec des accents. AprÃ¨s normalisation, ils doivent contenir exclusivement des lettres de A Ã  Z.

Le bouton **Exemple** charge des donnÃ©es dâ€™entraÃ®nement pour lâ€™opÃ©ration sÃ©lectionnÃ©e. **RÃ©utiliser le texte** remet le rÃ©sultat dans la zone de saisie. Pour faire un aller-retour, chiffrer le message, cliquer sur ce bouton, sÃ©lectionner **DÃ©chiffrer** et relancer avec la mÃªme clÃ©.

## TP1

| Atelier | Fonctionnement | Exemple |
|---|---|---|
| CÃ©sar | Chaque lettre se dÃ©cale du mÃªme entier, modulo 26. | `BONJOUR` avec `3` donne `ERQMRXU`. |
| Force brute de CÃ©sar | Les 25 dÃ©calages de 1 Ã  25 sont testÃ©s. Le lexique et les frÃ©quences du franÃ§ais classent les textes. Un fragment connu facultatif est prioritaire. | `ERQMRXU` donne la proposition `BONJOUR`, clÃ© `3`. |
| Substitution | La clÃ© contient une permutation des 26 lettres. La premiÃ¨re remplace A, la deuxiÃ¨me B, et ainsi de suite. | `ATTAQUE` avec `QWERTYUIOPASDFGHJKLZXCVBNM` donne `QZZQJXT`. |
| Transposition | Les lettres remplissent la grille en lignes. Les colonnes sont lues dans lâ€™ordre alphabÃ©tique du mot-clÃ©. Les ex Ã¦quo se lisent de gauche Ã  droite. | `RENDEZ VOUS A MIDI` avec `PORTE` donne `ESIEVM RZAN O IDUD`. |

En transposition, seuls les caractÃ¨res A Ã  Z entrent dans la grille. Les sÃ©parateurs reprennent leur place dans le texte de sortie et les X supplÃ©mentaires apparaissent Ã  la fin. Le dÃ©chiffrement garde ces X car le vrai message peut lui-mÃªme finir par X. En CÃ©sar, la clÃ© 0 reste disponible pour les opÃ©rations manuelles.

### Captures du TP1

CÃ©sar (chiffrer)

<img width="935" height="445" alt="Chiffrement CÃ©sar" src="https://github.com/user-attachments/assets/7e1ad4fa-b33f-41bb-bde4-e2243140811b" />

CÃ©sar (dÃ©chiffrer)

<img width="950" height="444" alt="DÃ©chiffrement CÃ©sar" src="https://github.com/user-attachments/assets/18a2c35e-046c-45f7-8882-ab5ae7d1df3a" />

Force brute

<img width="952" height="445" alt="Force brute de CÃ©sar" src="https://github.com/user-attachments/assets/c6221ca7-bbf5-45a6-88eb-a78ddc0511a6" />

Substitution (chiffrer)

<img width="949" height="443" alt="Chiffrement par substitution" src="https://github.com/user-attachments/assets/a6d502d2-d773-4d1c-be6e-8892b1befbe5" />

Substitution (dÃ©chiffrer)

<img width="950" height="443" alt="DÃ©chiffrement par substitution" src="https://github.com/user-attachments/assets/a9c750ce-83e4-417c-8715-6c8d6fbc249a" />

Transposition (chiffrer)

<img width="953" height="446" alt="Chiffrement par transposition" src="https://github.com/user-attachments/assets/7d9a0ffc-0d7d-4126-8acd-cae5bb5f11af" />

Transposition (dÃ©chiffrer)

<img width="947" height="447" alt="DÃ©chiffrement par transposition" src="https://github.com/user-attachments/assets/0c71674c-8221-4ecc-bb79-e852789e7a54" />

## TP2 Â· Partie A et challenge 1

On numÃ©rote les lettres de 0 Ã  25. Pour une lettre M et la lettre K correspondante du mot-clÃ©, le chiffrÃ© vaut `(M + K) mod 26`. Lâ€™opÃ©ration inverse est `(C âˆ’ K) mod 26`. Lâ€™indice de clÃ© avance uniquement sur les lettres. Un espace ou le chiffre 9 est recopiÃ© et la lettre suivante utilise le dÃ©calage encore en attente.

| Message du cours | ClÃ© | ChiffrÃ© attendu |
|---|---|---|
| `ATTAQUE A L AUBE` | `CLE` | `CEXCBYG L P CFFG` |
| `Rendez-vous Ã  14h, porte B` | `LUNE` | `CYAHPT-ISFM N 14L, AIEXP V` |
| `WACH NE9RAW` | `TP` | `PPVW GT9KPP` |
| `La clÃ© est cachÃ©e.` | `SECRET` | `DE ECI XKX ERGAWI.` |
| `Bonjour, Ã§a va ?` | `TP` | `UDGYHJK, RT KT ?` |

Pour le challenge 1, ouvrir **Chiffre de VigenÃ¨re â†’ DÃ©chiffrer**, coller le chiffrÃ© du binÃ´me et saisir la clÃ© fournie. Lire le flag dans le texte dÃ©chiffrÃ©. Lorsquâ€™il contient `BSD{â€¦}`, le bouton **Copier le flag** recopie le premier flag complet trouvÃ©, accolades comprises.

## TP2 Â· Partie B et challenge 2

1. Ouvrir **Retrouver la clÃ©**. Saisir le texte chiffrÃ© et la longueur L donnÃ©e dans le sujet.
2. Pour analyser les frÃ©quences, le programme garde uniquement les lettres. Pour L = 3, les positions 1, 4, 7â€¦ forment la premiÃ¨re colonne. Les positions 2, 5, 8â€¦ forment la deuxiÃ¨me.
3. Dans la **mÃ©thode du cours**, chaque colonne est traitÃ©e comme un CÃ©sar. On suppose que sa lettre la plus frÃ©quente est le E chiffrÃ©. Si G domine, le dÃ©calage est `(6 âˆ’ 4) mod 26 = 2`. La lettre de clÃ© est donc C. En cas dâ€™Ã©galitÃ© de frÃ©quence, la premiÃ¨re lettre par ordre alphabÃ©tique est retenue.
4. Les lettres obtenues, remises dans lâ€™ordre des colonnes, forment la clÃ© proposÃ©e. Ouvrir **Voir le calcul par colonne** pour suivre la reconstruction, puis **VÃ©rifier le texte dÃ©chiffrÃ©** pour juger si le rÃ©sultat est lisible.
5. Si le E domine rarement dans certaines colonnes, essayer **Profil franÃ§ais**. Cette option compare les 26 dÃ©calages avec les frÃ©quences de tout lâ€™alphabet franÃ§ais. Elle peut donc donner une proposition diffÃ©rente.

Pour le challenge 2, **la clÃ© retrouvÃ©e est la rÃ©ponse**. Le sÃ©lecteur **Format Ã  copier** produit exactement la chaÃ®ne demandÃ©e. Par exemple, une clÃ© dâ€™entraÃ®nement `LUNE` se copie sous la forme `LUNE` ou `BSD{LUNE}`, selon la consigne.

VigenÃ¨re (chiffrer)

<img width="951" height="438" alt="Chiffrement VigenÃ¨re" src="https://github.com/user-attachments/assets/84720ad8-e207-4e3a-b014-02ad51b9ae44" />

VigenÃ¨re (dÃ©chiffrer)

<img width="952" height="442" alt="DÃ©chiffrement VigenÃ¨re" src="https://github.com/user-attachments/assets/7c5fe52e-2bf7-4c3b-af17-4d542f9391de" />

Retrouver la clÃ©

<img width="935" height="440" alt="Recherche de la clÃ©" src="https://github.com/user-attachments/assets/f24b6f16-85c7-4e0a-8348-462b4d2767c7" />

## Bonus Â· La clÃ© seule

Ouvrir **Bonus**, coller le chiffrÃ© et cliquer sur **Estimer la clÃ©**. Pour chaque longueur candidate de 2 Ã  10 qui laisse au moins deux lettres par colonne, le programme estime la meilleure lettre par colonne avec le profil franÃ§ais. Il additionne les scores et applique une pÃ©nalitÃ© par lettre de clÃ© pour limiter les solutions artificiellement longues. Si le motif se rÃ©pÃ¨te exactement, sa pÃ©riode minimale est retenue. Par exemple, `CLECLE` se rÃ©duit Ã  `CLE`.

Le rÃ©sultat copiable contient uniquement la clÃ© proposÃ©e au format choisi. Aucune longueur nâ€™est Ã  saisir ni Ã  remettre. Les frÃ©quences donnent une estimation, surtout lorsque le texte est court ou contient principalement des noms propres. Les textes fournis par le bouton **Exemple** servent Ã  sâ€™entraÃ®ner. Les flags Ã  remettre proviennent des sujets propres au binÃ´me.

<img width="948" height="445" alt="Estimation de la clÃ©" src="https://github.com/user-attachments/assets/21684b38-d133-420a-b301-23cd1097a7b2" />

## Fichiers

| Fichier | RÃ´le |
|---|---|
| `app.py` | Serveur local, routes des pages et API de calcul |
| `crypto.py` | Normalisation, chiffrements du TP1, VigenÃ¨re et analyse du TP2 |
| `index.html` | Page du TP1 |
| `tp2.html` | Page du TP2 |
| `atelier.html` | Formulaire, rÃ©sultats et tableau des colonnes communs aux deux pages |
| `style.css` | Mise en page adaptative, couleurs et transitions |
| `atelier.js` | Navigation, opÃ©rations, exemples, affichage et copie des rÃ©sultats |
| `instrument.js` | Disque et grilles animÃ©s, avec prise en compte de la prÃ©fÃ©rence de mouvement rÃ©duit |
| `test_crypto.py` | Tests du TP1, vecteurs du cours, espaces et recherche de clÃ©s |
| `tp3.py` | Boucles RSA, vÃ©rifications, calcul et comparaison des empreintes, bonus du groupe 22 |
| `tp3.html`, `tp3.js` | Formulaires indÃ©pendants du TP3 et affichage des calculs |
| `test_tp3.py` | Tests RSA, texte, fichiers binaires et trois challenges du groupe 22 |
| `.gitignore` | Exclusions du dÃ©pÃ´t |

## VÃ©rifier le projet

Depuis le dossier du projet, exÃ©cuter les tests.

```powershell
py -m unittest -v
```

Les tests du TP3 couvrent les vecteurs du cours, les clÃ©s invalides, les fichiers vides, un fichier binaire de plusieurs blocs et les trois rÃ©sultats du groupe 22. Les tests des TP1 et TP2 couvrent les exemples des deux premiÃ¨res sÃ©ances, les deux sens de VigenÃ¨re, les positions des sÃ©parateurs, les X finaux, les clÃ©s invalides, la mÃ©thode du E, le profil franÃ§ais et le bonus. Le serveur Ã©coute uniquement sur la boucle locale. Les algorithmes classiques de ces ateliers sont destinÃ©s au travail pÃ©dagogique.

## TP3 Â· RSA jouet et SHA-256

Depuis [la page du TP3](http://127.0.0.1:8000/tp3), choisir lâ€™opÃ©ration dans le menu. **Factoriser n** accepte un module saisi Ã  la main. **Trouver lâ€™inverse d** accepte directement e et Ï†. Chaque formulaire fonctionne indÃ©pendamment.

### A. Comment fonctionne RSA ?

RSA est un chiffrement asymÃ©trique. Le destinataire partage la clÃ© publique `(n, e)` qui permet de chiffrer. Il garde la clÃ© privÃ©e `(n, d)` qui permet de dÃ©chiffrer. Le calcul `a mod n` donne le reste de la division de a par n. Dans cette version pÃ©dagogique, les petits nombres permettent de suivre chaque Ã©tape.

1. Choisir deux nombres premiers distincts p et q. La fonction `premier` essaie les diviseurs Ã  partir de 2. Elle sâ€™arrÃªte lorsque le carrÃ© du diviseur dÃ©passe le nombre testÃ©.
2. Calculer le module `n = p Ã— q`, puis `Ï† = (p âˆ’ 1) Ã— (q âˆ’ 1)`. Ici, Ï† compte les entiers de 1 Ã  n qui sont premiers avec n.
3. Choisir `1 < e < Ï†`. La fonction `verifier_e` parcourt **tous les entiers de 2 Ã  e inclus**. Si lâ€™un dâ€™eux divise Ã  la fois e et Ï†, elle refuse la clÃ©. Par exemple, pour e = 15 et Ï† = 40, le diviseur commun 5 empÃªche le calcul de lâ€™inverse.
4. La fonction `exposant_prive` essaie d = 1, 2, 3â€¦ et garde le premier qui vÃ©rifie `(e Ã— d) % Ï† == 1`. Avec p = 5, q = 11 et e = 3, on obtient n = 55 et Ï† = 40. Lâ€™inverse est d = 27 car `3 Ã— 27 = 81 = 2 Ã— 40 + 1`.
5. Pour chiffrer un entier m entre 0 et n âˆ’ 1, calculer `c = m^e mod n`. Pour le dÃ©chiffrer, calculer `m = c^d mod n`. La notation `^` dÃ©signe ici une puissance mathÃ©matique. Dans le code Python, la fonction `puissance_mod` part de 1 et rÃ©pÃ¨te exactement autant de multiplications que la valeur de lâ€™exposant. Ã€ chaque multiplication, elle conserve le reste modulo n.

**Pourquoi retrouve-t-on le message ?** Les deux opÃ©rations successives reviennent Ã  Ã©lever m Ã  la puissance e Ã— d. Comme e Ã— d vaut 1 plus un multiple de Ï†, le rÃ©sultat redonne m modulo p et modulo q. Les deux nombres premiers sont distincts, donc le rÃ©sultat redonne aussi m modulo leur produit n. Pour m = 9, les trois multiplications modulo 55 donnent successivement 9, 26 et 14. Le dÃ©chiffrement de 14 avec d = 27 redonne 9.

**Comment chiffrer un mot ?** Dans **Chiffrer**, choisir **Mot**. Le programme associe A Ã  0, B Ã  1, â€¦, Z Ã  25. Il exige n > 25 pour que ces 26 valeurs soient reprÃ©sentables. Le mot BSD devient 1, 18, 3. Avec e = 3 et n = 55, les blocs obtenus sont **1 2 27**. Dans **DÃ©chiffrer**, chaque bloc est reconverti en une lettre aprÃ¨s application de d. Les lettres rÃ©pÃ©tÃ©es produisent des blocs rÃ©pÃ©tÃ©s avec la mÃªme clÃ©. Cette convention est celle du RSA jouet du TP.

**Pourquoi factoriser ?** ConnaÃ®tre p et q permet de recalculer Ï†, puis d si e est connu. Sur les petits modules du sujet, `factoriser` essaie 2, 3, 4â€¦ jusquâ€™au premier diviseur. Son quotient donne le second facteur. Le programme vÃ©rifie quâ€™il a trouvÃ© deux nombres premiers distincts.

| Test du cours | RÃ©sultat Ã  lâ€™Ã©cran |
|---|---|
| Fabriquer les clÃ©s pour p = 5, q = 11, e = 3 | n = 55, Ï† = 40, d = 27 |
| Chiffrer 9 avec (55, 3), puis dÃ©chiffrer 14 avec (55, 27) | 14, puis 9 |
| Chiffrer BSD, puis dÃ©chiffrer ses trois blocs avec ces clÃ©s | 1 2 27, puis BSD |
| Fabriquer les clÃ©s pour p = 61, q = 53, e = 17 | n = 3233, Ï† = 3120, d = 2753 |
| Chiffrer 65 avec (3233, 17) | 2790 |

### B. Que calcule SHA-256 ?

SHA-256 transforme une suite dâ€™octets de longueur variable en **256 bits**, soit 32 octets. Lâ€™Ã©criture en hexadÃ©cimal utilise deux caractÃ¨res par octet, donc lâ€™empreinte affichÃ©e contient toujours **64 caractÃ¨res**. Une mÃªme suite dâ€™octets donne toujours la mÃªme empreinte. Modifier un seul octet change gÃ©nÃ©ralement de nombreux bits de lâ€™empreinte. Retrouver une entrÃ©e quelconque Ã  partir dâ€™une empreinte est conÃ§u pour Ãªtre difficile.

**Texte.** Python encode le texte en UTF-8 puis appelle `hashlib.sha256`. Lâ€™application conserve les espaces, la casse et les retours Ã  la ligne du champ. On peut effacer le champ et hacher le texte vide.

| Texte exact | SHA-256 en hexadÃ©cimal |
|---|---|
| `abc` | `ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad` |
| Vide (aucun caractÃ¨re) | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `BSD` | `49d9777da612e1f4e9269fa9f93ea324a66f9dcc7722ad812de124ef3f266d93` |

**Fichier.** Dans **Empreintes de fichiers**, sÃ©lectionner un PDF, une image ou tout autre fichier. Le navigateur transmet ses octets au serveur Python local. La fonction `empreinte_fichier` lit le flux binaire par blocs dâ€™au plus 64 Kio et appelle `update` sur la mÃªme empreinte. Le nom du fichier et sa date de modification nâ€™entrent pas dans le calcul. Un fichier vide est valide.

**Comparaison.** Choisir le deuxiÃ¨me fichier, puis **Comparer les deux fichiers**. Le serveur calcule une empreinte pour chacun. Deux empreintes diffÃ©rentes prouvent que les contenus diffÃ¨rent. Si elles sont Ã©gales, lâ€™application affiche Â« Fichiers identiques Â». Une collision reste thÃ©oriquement possible. Pour un contrÃ´le dâ€™intÃ©gritÃ©, lâ€™empreinte de rÃ©fÃ©rence doit provenir dâ€™une source de confiance.

Les mÃªmes fonctions peuvent se tester directement sur disque en Python.

```python
from tp3 import comparer_fichiers, empreinte_fichier

with open("original.bin", "rb") as fichier:
    print(empreinte_fichier(fichier))

with open("original.bin", "rb") as premier, open("copie.bin", "rb") as second:
    print(comparer_fichiers(premier, second)["identiques"])
```

![Deux fichiers dont seul le dernier octet change donnent deux empreintes diffÃ©rentes](captures/comparaison-fichiers.png)

### Refaire les trois challenges du groupe 22

| Question | Manipulation dans le TP3 | RÃ©sultat calculÃ© |
|---|---|---|
| Flag RSA | **DÃ©chiffrer â†’ Exemple â†’ DÃ©chiffrer**. La page charge n = 16999, d = 14753 et les huit blocs. | `BSD{TDJFTTUC}` |
| Flag casse RSA | **Factoriser n â†’ Exemple â†’ Factoriser**. Pour n = 30227 et e = 19, le programme trouve p = 167, q = 181, Ï† = 29880, puis d = 17299. Il applique cette clÃ© aux huit blocs. | `BSD{UKMFDDLD}` |
| Bonus | **Bonus Â· Quatre lettres â†’ Rechercher le mot du groupe 22**. Python parcourt les mots de AAAA Ã  ZZZZ et sâ€™arrÃªte Ã  la premiÃ¨re empreinte Ã©gale Ã  celle du sujet. | `BSD{URST}` au 363 500e essai |

Le bonus exploite la contrainte de quatre majuscules. Il nâ€™y a que 26â´ = 456 976 candidats possibles. Pour chaque candidat, le programme calcule lâ€™empreinte et la compare Ã  la cible du sujet, `704f64357d63d4006558acb6d252b44823031cca86dc0386db281ec42e2a5801`.

![Factorisation de 30227 et dÃ©chiffrement des blocs du groupe 22](captures/factorisation-groupe22.png)
<img width="875" height="439" alt="image" src="https://github.com/user-attachments/assets/cdaf5e03-96fd-4890-bfd1-f4a0032164ae" />


<img width="794" height="301" alt="image" src="https://github.com/user-attachments/assets/8fa7e1a9-10a0-4387-bb5e-3899f4e35e4f" />


### B Â· ContrÃ´ler un texte ou un fichier

SHA-256 transforme une suite dâ€™octets en une empreinte de 256 bits, affichÃ©e avec 64 caractÃ¨res hexadÃ©cimaux. Pour le texte, Python utilise `hashlib.sha256` sur les octets UTF-8. Essayer `abc` dans les deux zones, puis modifier une lettre dans la deuxiÃ¨me. Une diffÃ©rence dâ€™espace ou de retour Ã  la ligne change aussi les octets.

Pour un fichier, sÃ©lectionner le premier fichier puis cliquer sur **Calculer les empreintes**. Pour comparer, sÃ©lectionner aussi un deuxiÃ¨me fichier. Le navigateur utilise la fonction SHA-256 standard de Web Crypto sur les octets des fichiers, y compris pour un PDF, une image ou un fichier vide. Le nom du fichier ne participe pas au calcul.

<img width="851" height="407" alt="image" src="https://github.com/user-attachments/assets/42efe34d-6367-4685-98e2-f2894050a9d4" />


### Bonus Â· Quatre majuscules

**Voir lâ€™empreinte** et **RÃ©soudre le dÃ©fi** utilisent lâ€™empreinte de dÃ©monstration intÃ©grÃ©e. Le programme parcourt les mots de AAAA Ã  ZZZZ et affiche le mot correspondant et le nombre dâ€™essais.

Pour essayer la vÃ©rification :

1. Cliquer sur **Exemple** dans la section **Bonus Â· Le mot de quatre lettres**. Les deux champs se remplissent avec `LUNE` et son empreinte.
2. Cliquer sur **VÃ©rifier le mot proposÃ©**. Lâ€™application affiche **Le mot correspond.**
3. Remplacer `LUNE` par `LUNA` et cliquer Ã  nouveau sur **VÃ©rifier le mot proposÃ©**. Lâ€™application affiche **Empreinte diffÃ©rente.**
<img width="418" height="389" alt="image" src="https://github.com/user-attachments/assets/b3557011-b849-4eb7-89c7-82c267282ea5" />

### Tests

ExÃ©cuter `py -m unittest -v` depuis le dossier du projet. Le fichier `test_tp3.py` couvre les deux exemples RSA, lâ€™alphabet complet, les clÃ©s et blocs invalides, les empreintes de texte et le bonus de dÃ©monstration.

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

45 tests Python executes avec succes.
Ces tests ne couvrent pas la comparaison OpenCV ni
les interactions JavaScript dans le navigateur.



### Ameliorations du module TP4

- Dechiffrement Vigenere avec le module crypto.py.
- Extraction automatique du code secret.
- Generation du flag BSD{CODE}.
- Verification des messages et des cles invalides.
- Gestion des operations invalides.
- Ajout de cinq tests unitaires supplementaires.

### Resultats des tests

- Nombre total de tests : 45.
- Tests reussis : 45.
- Tests echoues : 0.
- Taux de reussite : 100 %.

### Limites

La comparaison OpenCV reste externe a la plateforme.
Les scores reels de l'enquete doivent etre renseignes.
Les exemples sont fictifs.
Les tests Python ne couvrent pas les interactions JavaScript.


## Résultats officiels du TP4 — Team 22

Nous avons comparé la trace de la Team 22 aux 49 fiches de l’archive officielle. Le seuil fixé par le professeur est strictement supérieur à 0,60. La décision est prise avant l’arrondi des scores.

| Rang | Fiche officielle | Score | Seuil dépassé |
|---:|---|---:|:---:|
| 1 | CERISIER.png | 0,406704 | Non |
| 2 | PLATANE.png | 0,398427 | Non |
| 3 | PIVOINE.png | 0,376281 | Non |
| 4 | MUSCADE.png | 0,364176 | Non |
| 5 | FUSAIN.png | 0,349659 | Non |
| 6 | MENTHE.png | 0,335783 | Non |
| 7 | TAMARIN.png | 0,334607 | Non |
| 8 | ORCHIDEE.png | 0,330369 | Non |
| 9 | BAMBOU.png | 0,323245 | Non |
| 10 | ANIS.png | 0,317192 | Non |
| 11 | ACACIA.png | 0,311666 | Non |
| 12 | SAFRAN.png | 0,311064 | Non |
| 13 | SEQUOIA.png | 0,307039 | Non |
| 14 | POIVRIER.png | 0,298523 | Non |
| 15 | AMANDE.png | 0,298032 | Non |
| 16 | BASILIC.png | 0,290154 | Non |
| 17 | ERABLE.png | 0,289322 | Non |
| 18 | NOYER.png | 0,286895 | Non |
| 19 | CHENE.png | 0,282205 | Non |
| 20 | VANILLE.png | 0,280451 | Non |
| 21 | MYRTILLE.png | 0,280048 | Non |
| 22 | PIMENT.png | 0,275870 | Non |
| 23 | BOULEAU.png | 0,274127 | Non |
| 24 | COTON.png | 0,273466 | Non |
| 25 | JASMIN.png | 0,272681 | Non |
| 26 | LAVANDE.png | 0,270770 | Non |
| 27 | GINGEMBRE.png | 0,270385 | Non |
| 28 | ORANGER.png | 0,266133 | Non |
| 29 | ROMARIN.png | 0,264628 | Non |
| 30 | MIMOSA.png | 0,263379 | Non |
| 31 | MELEZE.png | 0,258910 | Non |
| 32 | FIGUIER.png | 0,258517 | Non |
| 33 | NOISETTE.png | 0,257516 | Non |
| 34 | HETRE.png | 0,254418 | Non |
| 35 | CORIANDRE.png | 0,248025 | Non |
| 36 | CANNELLE.png | 0,247997 | Non |
| 37 | SAPIN.png | 0,246654 | Non |
| 38 | OLIVIER.png | 0,240635 | Non |
| 39 | CYPRES.png | 0,239386 | Non |
| 40 | CUMIN.png | 0,232204 | Non |
| 41 | TULIPE.png | 0,222303 | Non |
| 42 | PECHER.png | 0,220633 | Non |
| 43 | EBENE.png | 0,220552 | Non |
| 44 | PEUPLIER.png | 0,220491 | Non |
| 45 | CITRON.png | 0,220313 | Non |
| 46 | GLYCINE.png | 0,215971 | Non |
| 47 | FRAMBOISE.png | 0,215880 | Non |
| 48 | TILLEUL.png | 0,211816 | Non |
| 49 | LILAS.png | 0,190363 | Non |

**Piège rencontré : faux doigt.** Le meilleur score est 0,406704 pour CERISIER.png. Aucune des 49 fiches ne dépasse 0,60. Aucune clé de Vigenère n’est retenue. Notre réponse est **INCONNU**.
