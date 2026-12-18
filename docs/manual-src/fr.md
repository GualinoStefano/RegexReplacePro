# RegexReplace Pro : manuel d'utilisation

{{LANGUAGES}}

Ce manuel explique pas à pas comment utiliser le programme. Les boutons et les menus portent les noms que le
programme affiche dans cette langue. Pour la liste des fonctions, les téléchargements et la compilation depuis
les sources, voir le [README](../README.md).

## Sommaire

1. [Installation et démarrage](#s1)
2. [La fenêtre principale](#s2)
3. [La première recherche](#s3)
4. [Options de recherche](#s4)
5. [Choisir les fichiers](#s5)
6. [Lire les résultats](#s6)
7. [Remplacer](#s7)
8. [Annuler et copies de sauvegarde](#s8)
9. [Expressions régulières](#s9)
10. [Remplacement multiple](#s10)
11. [Modifier les fichiers](#s11)
12. [Recherches enregistrées et historique](#s12)
13. [Exporter les résultats](#s13)
14. [Paramètres](#s14)
15. [Ligne de commande](#s15)
16. [Raccourcis clavier](#s16)
17. [Questions et problèmes](#s17)

---

<a name="s1"></a>

## 1. Installation et démarrage

Téléchargez le fichier pour votre système depuis la page
[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases).

- **Windows, programme d'installation** (`…-setup.exe`) : lancez-le, choisissez la langue et l'installation pour
  vous seul (sans mot de passe administrateur) ou pour tous les utilisateurs. Une icône sur le bureau est possible.
- **Windows, portable** (`…-windows-x64.zip`) : décompressez-le où vous voulez, même sur une clé USB, et lancez
  `RegexReplacePro.exe`. Les paramètres sont conservés dans `settings.dat`, à côté du programme.
- **Linux** : rendez le fichier `.AppImage` exécutable (`chmod +x`) et double-cliquez dessus.
- **macOS** : ouvrez le `.dmg` et faites glisser l'app dans *Applications*. La première fois, faites un clic droit
  et choisissez *Ouvrir*.

Sous Windows, le programme est signé avec un certificat personnel ; Windows peut donc signaler un *éditeur
inconnu*. Si SmartScreen apparaît, cliquez sur *Informations complémentaires → Exécuter quand même*.

La langue du programme se change à tout moment dans *{{&View}} → {{Language}}*.

**Rechercher depuis l'Explorateur de fichiers (Windows).** Dans *{{&Tools}} → {{Settings…}} → {{General}}*, cochez
*{{Explorer menu}}*. Vous pourrez ensuite faire un clic droit sur n'importe quel dossier et choisir
*{{Search here with RegexReplace Pro}}*.

**Mises à jour.** Le programme vous prévient quand une nouvelle version sort : voir le [chapitre 14](#s14).

<a name="s2"></a>

## 2. La fenêtre principale

![Fenêtre principale](screenshots/main.png)

De haut en bas :

| Élément | À quoi il sert |
|---|---|
| **{{Find}}** | Le texte ou l'expression régulière à chercher. |
| **{{Replace}}** | Le texte de remplacement. Laissez-le vide pour supprimer ce qui est trouvé. |
| **{{In folder}}** | Le dossier où chercher. Tapez-le, choisissez-le avec *{{Browse…}}* ou faites-y glisser un dossier de l'Explorateur. |
| **{{Files}}** | Masques de fichiers : les fichiers à parcourir, par exemple `*.py;*.js`. Vide signifie tous les fichiers. |
| **{{Exclude}}** | Dossiers à ignorer, par exemple `.git;node_modules`. |
| Boutons d'option | *{{Ignore case}}*, *{{Whole word}}*, *{{Regex}}*, *{{Dot all}}*, *{{Subfolders}}*, *{{Archives}}*, *{{Office}}*, *{{PDF}}* (voir le [chapitre 4](#s4)). |
| **{{Search}}**, **{{Replace all}}**, **{{Replace in checked}}** | Les trois commandes principales. |
| Liste des résultats (à gauche) | Chaque fichier trouvé, avec ses lignes en dessous. |
| **{{Filter results…}}** | Une zone au-dessus de la liste qui masque les résultats qui ne vous intéressent pas. |
| Aperçu (à droite) | Le fichier sélectionné, avec les numéros de ligne et les occurrences surlignées. |
| Barre d'état (en bas) | Progression, temps écoulé, nombre de fichiers et d'occurrences, bouton *{{Stop}}*. |

À côté des champs se trouvent de petits boutons :

- **horloge** : les dernières saisies de ce champ ;
- **étoile** : *{{Saved searches}}* ([chapitre 12](#s12)) ;
- **.\*?** : *{{Regex helper}}* ([chapitre 9](#s9)) ;
- **A→B** : *{{Multiple replace}}* ([chapitre 10](#s10)) ;
- **{{Filters}}** : seulement les fichiers d'une certaine date ou taille ([chapitre 5](#s5)).

Vous pouvez faire glisser la ligne entre les résultats et l'aperçu pour les redimensionner. **F4** masque ou
affiche l'aperçu (*{{&View}} → {{Preview panel}}*).

<a name="s3"></a>

## 3. La première recherche

1. Dans **{{Find}}**, tapez le mot à chercher, par exemple `TODO`.
2. Dans **{{In folder}}**, choisissez le dossier de votre projet.
3. Dans **{{Files}}**, tapez `*.txt` (ou laissez vide pour parcourir tous les fichiers).
4. Appuyez sur **Entrée** ou cliquez sur **{{Search}}**.

Les résultats apparaissent pendant la recherche. **Échap** (ou *{{Stop}}*) l'arrête. Cliquez sur une ligne à
gauche et l'aperçu à droite la montre dans son fichier ; **F3** et **Maj+F3** passent à l'occurrence suivante et
précédente.

*{{Search}}* ne modifie jamais rien : vous pouvez chercher autant de fois que vous voulez sans risque.

<a name="s4"></a>

## 4. Options de recherche

| Option | Signification |
|---|---|
| **{{Ignore case}}** | `Nom`, `nom` et `NOM` sont identiques. |
| **{{Whole word}}** | Trouve `cat` mais pas `category`. Uniquement en recherche de texte simple ; dans une regex, utilisez `\b`. |
| **{{Regex}}** | *{{Find}}* est une expression régulière (syntaxe Python) au lieu d'un texte simple. |
| **{{Dot all}}** | Avec *{{Regex}}*, le point `.` correspond aussi aux sauts de ligne : une occurrence peut couvrir plusieurs lignes. |
| **{{Subfolders}}** | Parcourt aussi les dossiers contenus dans le dossier choisi. |
| **{{Archives}}** | Cherche aussi dans les `.zip`, `.tar`, `.tar.gz`, `.tgz` et `.tar.bz2`, et peut y remplacer. |
| **{{Office}}** | Cherche aussi dans les documents Word, Excel, PowerPoint et LibreOffice. **Recherche seule.** |
| **{{PDF}}** | Cherche aussi dans les fichiers PDF. **Recherche seule.** |

Les documents *{{Office}}* et *{{PDF}}* sont parcourus même s'ils ne sont pas dans le masque de fichiers, mais ils
ne sont **jamais modifiés** : les remplacements les ignorent, et le programme le signale.

<a name="s5"></a>

## 5. Choisir les fichiers

**Masques de fichiers** (*{{Files}}*). Un ou plusieurs modèles séparés par `;`, appliqués au nom du fichier :

| Masque | Fichiers parcourus |
|---|---|
| *(vide)* | tous les fichiers |
| `*.py` | fichiers Python |
| `*.html;*.css;*.js` | pages web, styles et scripts |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` vaut un caractère) |

**{{Exclude}}.** Noms des dossiers à ignorer, séparés par `;`, avec `*` et `?` autorisés. Par défaut sont ignorés
`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` et `.vs`.

Bouton **{{Filters}}** :

- **{{Modified in the last (days)}}** : seulement les fichiers récents ;
- **{{Size at least}} / {{Size at most}}** : seulement les fichiers d'une certaine taille ;
- **{{Skip what .gitignore excludes}}** : pour les programmeurs, suit les fichiers `.gitignore` du projet.
- **{{File also contains}} / {{File does not contain}}** : cherche seulement dans les fichiers qui contiennent aussi, ou ne contiennent pas, un autre texte ; dans les archives, cela vaut pour chaque fichier contenu.

Les filtres restent actifs jusqu'à ce que vous les effaciez (*{{Reset}}*). Tant qu'ils excluent des fichiers, le
bouton *{{Filters}}* est mis en évidence : vous savez toujours qu'ils sont actifs.

<a name="s6"></a>

## 6. Lire les résultats

Chaque fichier de la liste indique son nombre d'occurrences ; ouvrez-le pour voir les lignes. Le résumé au-dessus
de la liste donne les totaux.

**L'aperçu** montre tout le fichier avec les numéros de ligne, son encodage et son type de fin de ligne, et chaque
occurrence surlignée. Quand *{{Replace}}* est rempli, une zone sous l'aperçu montre la ligne sélectionnée avant (−)
et après (+) la modification : vous vérifiez le résultat avant de toucher le moindre fichier.

**{{Filter results…}}** (la zone au-dessus de la liste, **Ctrl+Maj+F**). Pendant la saisie, seuls restent visibles
les fichiers et les lignes qui contiennent ce texte :

- il regarde le chemin du fichier et le texte des lignes de résultat ;
- il ignore les majuscules et minuscules et prend le texte à la lettre (pas de regex : `.py` signifie « .py ») ;
- quand le nom d'un fichier correspond, toutes ses lignes restent visibles ;
- la **×** de la zone, ou l'effacement du texte, réaffiche tout.

Exemples : avec des milliers de résultats, tapez `\test\` pour ne voir que les fichiers des dossiers *test*, ou
`import` pour ne voir que les lignes contenant « import ».

> **Important.** Le filtre ne change que **ce que vous voyez**. Il ne change pas ce qui est remplacé :
> *{{Replace all}}* remplace dans tous les fichiers trouvés, et *{{Replace in checked}}* dans tous les fichiers
> cochés, y compris ceux que le filtre masque. Pour exclure un fichier, décochez-le et utilisez
> *{{Replace in checked}}*.

**Menu du clic droit** de la liste : *{{Open in editor}}*, *{{Copy lines}}*, *{{Copy file path}}*,
*{{Check selected}}*, *{{Uncheck selected}}*, *{{Check all}}*, *{{Uncheck all}}*, *{{Expand all}}*,
*{{Collapse all}}*.

**Résultats très volumineux.** Au plus 300 lignes par fichier et 100 000 lignes au total sont listées ; au-delà,
les occurrences sont seulement comptées (le résumé l'indique). Les remplacements et les rapports incluent toujours
toutes les occurrences.

<a name="s7"></a>

## 7. Remplacer

Il y a deux façons :

- **{{Replace all}}** (Ctrl+Maj+R) : recherche de nouveau et remplace **dans tous les fichiers trouvés**, cochés
  ou non.
- **{{Replace in checked}}** : remplace seulement ce qui est coché dans les résultats. Chaque fichier et chaque
  ligne a sa propre case : décochez ce qui doit rester tel quel. La **barre d'espace** coche ou décoche les lignes
  sélectionnées.

**{{Replace preview}}.** Avant toute écriture, une fenêtre montre les modifications fichier par fichier. Elle est
utilisée par *{{Replace all}}*, *{{Replace in checked}}* et *{{Multiple replace}}* ; *{{Replace all}}* lance d'abord une
recherche. Pour chaque fichier, vous voyez chaque ligne telle qu'elle est (−, occurrence en rouge) et telle qu'elle
deviendra (+, remplacement en vert). L'en-tête indique le chemin, le numéro du fichier sur le total et combien de
fichiers sont déjà confirmés ; la fenêtre indique aussi si des copies de sauvegarde seront faites.

- **{{Replace in this file}}** (Entrée) : confirme ce fichier et affiche le suivant ;
- **{{Skip this file}}** : laisse ce fichier inchangé ;
- **{{Replace in all remaining files}}** : confirme ce fichier et tous les suivants ;
- **{{Cancel}}** : ne remplace rien. Si des fichiers sont déjà confirmés, le programme demande d'abord : *{{Replace}}*
  (seulement ces fichiers), *{{Replace nothing}}* ou *{{Cancel}}* (retour à l'aperçu).

Rien n'est écrit avant la fin. Les documents *{{Office}}* et *{{PDF}}* ne sont pas affichés, car ils ne sont jamais
modifiés. Décochez *{{Show this preview before every replace}}* pour désactiver l'aperçu, et réactivez-le dans
*{{&Tools}} → {{Settings…}} → {{General}} → {{Replace preview}}*. Sans aperçu, le programme demande seulement une
confirmation et indique si des copies de sauvegarde seront faites.

Méthode conseillée :

1. remplissez *{{Find}}* et *{{Replace}}* et cliquez sur **{{Search}}** ;
2. regardez les résultats et la zone avant/après sous l'aperçu ;
3. décochez ce qui ne doit pas changer ;
4. cliquez sur **{{Replace all}}** ou **{{Replace in checked}}** et vérifiez chaque fichier dans la fenêtre d'aperçu.

Si vous modifiez *{{Find}}* ou les options après la recherche, *{{Replace in checked}}* vous demande de chercher à
nouveau : il ne remplace jamais autre chose que ce que vous avez coché. Un fichier modifié par un autre programme
après la recherche n'est pas touché.

Les fichiers sont enregistrés dans leur encodage d'origine et avec leurs fins de ligne d'origine (Windows ou Unix).

<a name="s8"></a>

## 8. Annuler et copies de sauvegarde

- **Annuler** (Ctrl+Z, ou *{{&Search}} → {{&Undo last replace}}*) restaure les fichiers modifiés par le dernier
  remplacement.
- **{{Replacement history}}** (Ctrl+Shift+Z): {{The originals of the files modified by the last replacements are kept here: you can restore them even after closing the program.}} Si certains fichiers ont été modifiés ensuite, le programme vous avertit et vous pouvez les laisser tels quels. Le nombre de remplacements conservés se règle dans *{{&Tools}} → {{Settings…}} → {{General}} → {{Replacement history}}*.
- **Copies de sauvegarde** : dans *{{&Tools}} → {{Settings…}} → {{General}} → {{Backup folder}}*, choisissez un
  dossier. Chaque fichier y est copié, avec sa structure de dossiers, avant d'être modifié. Ces copies restent
  après la fermeture du programme.

Pour un travail important, définissez un dossier de sauvegarde ou utilisez un gestionnaire de versions comme Git.

<a name="s9"></a>

## 9. Expressions régulières

Activez **{{Regex}}** pour utiliser les expressions régulières (syntaxe `re` de Python). Quelques exemples :

| Expression | Trouve |
|---|---|
| `colou?r` | `color` et `colour` |
| `\d+` | un ou plusieurs chiffres |
| `\bv\d+\.\d+` | des versions comme `v1.2`, `v10.0` |
| `^\s*#` | les lignes qui commencent par `#` (commentaires) |
| `\w+@\w+\.\w+` | des adresses e-mail simples |
| `(\d{2})/(\d{2})/(\d{4})` | des dates comme `31/12/2026`, avec trois groupes |

**Remplacement avec des groupes.** Dans *{{Replace}}*, `\1` est **l'occurrence entière**, et `\2`, `\3`, … sont les
groupes entre parenthèses de votre expression, dans l'ordre. Exemple : pour transformer `31/12/2026` en
`2026-12-31` :

- {{Find}} : `(\d{2})/(\d{2})/(\d{4})`
- {{Replace}} : `\4-\3-\2`

`\n` dans le remplacement est un saut de ligne. Sans *{{Regex}}*, le remplacement est utilisé tel qu'il a été tapé.

| {{Replace}} | |
|---|---|
| `\U` | {{from here to \E: uppercase}} |
| `\L` | {{from here to \E: lowercase}} |
| `\E` | {{end of \U or \L}} |
| `\u` | {{next letter uppercase}} |
| `\l` | {{next letter lowercase}} |
| `\i` | {{counter: 1, 2, 3… (restarts in each file)}} |
| `\i{001}` | {{counter with leading zeros: 001, 002…}} |
| `\i{10,5}` | {{counter from 10, adding 5 each time}} |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**{{Regex helper}}** (**F2** ou le bouton *.\*?*). Explique votre expression morceau par morceau, permet de
l'essayer sur votre propre texte et montre le résultat du remplacement avant de toucher le moindre fichier. À
gauche se trouvent des modèles prêts à l'emploi pour les adresses e-mail, URL, dates, nombres et plus encore.

![Assistant regex](screenshots/regex-helper.png)

**{{Regex tutorial}}** (**F1**, *{{&Help}} → {{Regex tutorial}}*). Onze courtes leçons, des bases aux remplacements
avec des groupes. Chaque exemple s'ouvre dans l'assistant regex d'un seul clic.

<a name="s10"></a>

## 10. Remplacement multiple

Bouton **A→B** (ou **Ctrl+M**) : *{{Multiple replace}}*. Une liste de paires chercher → remplacer, appliquées
ensemble en une seule passe.

- Chaque ligne a ses propres options *{{Regex}}*, *{{Ignore case}}* et *{{Whole word}}*.
- Toutes les lignes travaillent sur le texte d'origine : `A→B` et `B→A` échangent vraiment deux mots.
- Quand deux lignes trouvent du texte qui se chevauche, celle qui commence en premier gagne, puis la plus longue.
- Vous pouvez coller des lignes depuis Excel, ou importer et exporter la liste en CSV (*{{Import…}}*,
  *{{Export…}}*).
- **{{Search}}** montre ce qui changerait ; **{{Replace all}}** applique la liste.

Exemple : traduire trois libellés dans tout un site web en une fois :

| {{Find}} | {{Replace}} |
|---|---|
| `Home` | `Accueil` |
| `Contact us` | `Contact` |
| `Search` | `Rechercher` |

<a name="s11"></a>

## 11. Modifier les fichiers

- **Double-clic sur une ligne de résultat** : le fichier s'ouvre dans votre éditeur à cette ligne (Notepad++ y va
  directement). Choisissez l'éditeur dans *{{&Tools}} → {{Settings…}} → {{General}} → {{External editor}}* ; sans
  éditeur, l'éditeur de texte par défaut est utilisé.
- **Double-clic dans l'aperçu** (ou *{{Edit here}}*) : un éditeur rapide s'ouvre avec 30 lignes autour de la ligne
  cliquée. **Ctrl+S** enregistre, **Échap** ferme. Il conserve l'encodage et les fins de ligne du fichier, et ne
  touche pas au fichier si un autre programme l'a modifié entre-temps.

<a name="s12"></a>

## 12. Recherches enregistrées et historique

**{{Saved searches}}** (bouton étoile, **Ctrl+S** pour enregistrer, **Ctrl+O** pour ouvrir). Elles conservent le
texte cherché, le remplacement, le dossier, les masques, les options et les filtres sous le nom de votre choix. En
ouvrir une remplit les champs sans lancer la recherche, pour que vous puissiez d'abord les vérifier.

**{{History}}.** Chaque champ retient vos dernières saisies (jusqu'à 100). Cliquez sur le bouton horloge pour les
voir, ou commencez à taper pour obtenir des suggestions. Dans *{{&Tools}} → {{History…}}* (**Ctrl+H**), vous pouvez
les modifier, les réordonner, les supprimer ou les vider.

<a name="s13"></a>

## 13. Exporter les résultats

*{{&File}} → {{Export results…}}* (**Ctrl+E**). Le format suit l'extension choisie :

- **Excel** (`.xlsx`) : occurrences surlignées et avec filtres, plus des feuilles avec les fichiers, les paramètres
  de recherche et les éventuelles erreurs ;
- **HTML** : une seule page pour n'importe quel navigateur, avec des chemins cliquables ;
- **CSV**, **JSON** ou **texte**, pour d'autres programmes.

Le rapport contient toujours toutes les occurrences, même au-delà des 300 lignes par fichier affichées dans la liste.

<a name="s14"></a>

## 14. Paramètres

*{{&Tools}} → {{Settings…}}* (**Ctrl+,**). Chaque modification s'applique immédiatement.

- **{{General}}** : *{{External editor}}*, *{{Backup folder}}*, *{{Replacement history}}*, *{{Theme}}*, *{{Language}}*, *{{Search cache}}*,
  *{{Search processes}}*, *{{Explorer menu}}*, *{{Updates}}*.
- **{{Encoding}}** : les fichiers sont d'abord lus en UTF-8 ; en cas d'échec, l'encodage est détecté
  automatiquement, ou le programme essaie dans l'ordre les encodages préférés. Ne les changez que si certains
  fichiers affichent des caractères erronés.
- **{{History}}** : les listes des saisies passées de chaque champ.

**Thèmes et langues.** *{{&View}} → {{Theme}}* propose plus de 70 thèmes clairs et sombres (le survol en donne un
aperçu) ; *{{&View}} → {{Language}}* propose 47 langues. Les deux peuvent suivre Windows (*{{Same as Windows}}*).

**Mises à jour.** Au démarrage, au plus une fois par jour, le programme demande à GitHub quelle est la dernière
Release ; il n'envoie que le nom et la version du programme, aucune donnée personnelle. Si la Release est plus
récente, un message propose *{{Download}}* (ouvre la page de la Release dans le navigateur : rien n'est téléchargé ni
installé automatiquement), *{{Skip this version}}* (plus d'avis automatiques pour cette version) et *{{Later}}*.
*{{&Help}} → {{Check for updates…}}* vérifie tout de suite et indique toujours le résultat. Dans
*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*, *{{Check for updates at startup}}* active ou désactive la
vérification automatique, et *{{Check now}}* vérifie tout de suite.

**Passer à un autre PC.** *{{&Tools}} → {{Export settings…}}* enregistre tout (historique, recherches enregistrées,
options) dans un fichier ; *{{&Tools}} → {{Import settings…}}* le charge sur l'autre PC.

**Emplacement des paramètres :** `%APPDATA%\RegexReplacePro` (Windows avec installation), à côté du programme
(version portable), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*{{&Tools}} → {{Open settings folder}}* l'ouvre.

<a name="s15"></a>

## 15. Ligne de commande

`rdr` utilise le même moteur que la fenêtre, pour les scripts et les tâches planifiées. `rdr --help` liste toutes
les options.

    rdr "TODO" C:\projet -m "*.py;*.js"                   recherche
    rdr -E "\bv\d+\.\d+" . -o versions.xlsx                recherche regex, avec un rapport Excel
    rdr "ancien" . -r "nouveau"                            montre ce qui changerait
    rdr "ancien" . -r "nouveau" --apply --backup D:\copies remplace, en gardant des copies des originaux
    rdr --saved "Nom" -o rapport.csv                       lance une recherche enregistrée dans le programme

**Sans `--apply`, rien n'est modifié.** Les remplacements faits en ligne de commande ne peuvent pas être annulés
depuis la fenêtre : utilisez `--backup`. Codes de sortie : 0 trouvé, 1 rien trouvé, 2 erreurs.

<a name="s16"></a>

## 16. Raccourcis clavier

| Touche | Action |
|---|---|
| Entrée (dans les champs) / Ctrl+Entrée | {{Search}} |
| Échap | {{Stop}} |
| F3 / Maj+F3 | {{Next match}} / {{Previous match}} |
| Ctrl+F | {{Find field}} |
| Ctrl+Maj+F | {{Filter results}} |
| Ctrl+Maj+R | {{Replace &all}} |
| Ctrl+Z | {{&Undo last replace}} |
| Ctrl+Shift+Z | {{Replacement history}} |
| Ctrl+M | {{Multiple replace}} |
| Ctrl+S / Ctrl+O | {{Save this search…}} / {{Saved searches}} |
| Ctrl+E | {{Export results…}} |
| Ctrl+H | {{History…}} |
| Ctrl+, | {{Settings…}} |
| F1 | {{Regex tutorial}} |
| F2 | {{Regex helper}} |
| F4 | {{Preview panel}} |
| Entrée ({{Replace preview}}) | {{Replace in this file}} |
| Barre d'espace | {{Check selected}} / {{Uncheck selected}} |
| Ctrl+Q | {{E&xit}} |

<a name="s17"></a>

## 17. Questions et problèmes

**Un fichier attendu n'est pas dans les résultats.** Vérifiez le masque de fichiers, le champ *{{Exclude}}*,
l'option *{{Subfolders}}* et le bouton *{{Filters}}* (mis en évidence quand il est actif). Vérifiez aussi que
*{{Filter results…}}* est vide.

**Les fichiers Word, Excel ou PDF n'ont pas changé.** Ils sont en recherche seule : le programme ne les modifie
jamais.

**Caractères bizarres dans l'aperçu.** Le fichier utilise un encodage inhabituel : réglez-le dans
*{{&Tools}} → {{Settings…}} → {{Encoding}}*.

**« Expression non valide ».** Avec *{{Regex}}* activé, des caractères comme `( ) [ ] . * + ? \ |` ont un sens
particulier. Pour les chercher tels quels, placez `\` devant (`\.` trouve un point) ou désactivez *{{Regex}}*.

**La première recherche est lente.** En général, l'antivirus analyse chaque fichier à son ouverture. Les
recherches suivantes dans le même dossier sont bien plus rapides grâce au cache de recherche.

**J'ai remplacé quelque chose par erreur.** Appuyez sur **Ctrl+Z** (*{{Replacement history}}*: Ctrl+Shift+Z), ou reprenez les fichiers dans le dossier de sauvegarde.

**Une nouvelle version est sortie mais le programme ne le dit pas.** Vérifiez que
*{{Check for updates at startup}}* est activé (*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*), ou utilisez
*{{&Help}} → {{Check for updates…}}*. La vérification a besoin d'un accès à internet vers github.com.

**Signaler un problème ou une idée :** ouvrez une [issue](https://github.com/GualinoStefano/RegexReplacePro/issues)
sur GitHub.

---

RegexReplace Pro est un logiciel libre (GNU GPL 3.0). S'il vous est utile, vous pouvez soutenir son développement
par un [don](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
