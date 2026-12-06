# Le générateur de prompt de cours

Une page locale qui fabrique le **prompt de lancement** d'un nouveau cours, à coller dans Claude Code. Le prompt
renvoie au tronc (`prompts/PROMPT-Cours-parametrable.md`) et aux modules actifs (`prompts/modules/`) par leur
chemin, ce qui le garde à jour quand ils changent, et donne le bloc de paramètres du tronc, rempli. Décisions de
l'auteur du 21 et du 22 novembre 2026 (lot 8 du grand chantier). La refonte du 4 décembre 2026 y ajoute la
pédagogie et la façon de travailler de l'auteur, ce que la page déduit seule, le fil rouge lu en détail, les sujets
d'épreuve et le cours préparé. Le 5 décembre 2026, le registre d'un cours a relevé les questions que le prompt
faisait encore poser : la page les fait trancher d'avance (« Ce que vous tranchez d'avance »).

## L'ouvrir

Double-cliquez sur `generateur/index.html`, ou, depuis PowerShell :

```powershell
Start-Process "C:\projets\Cours\template_cours\generateur\index.html"
```

Sur un Mac : `open generateur/index.html`, à la racine du gabarit. La page tourne dans le navigateur, sans serveur
ni réseau ; rien ne quitte le poste. Elle ne part pas dans les cours créés. Le site de démonstration en publie une
copie, derrière un mot de passe (voir « La page publiée »).

## Sur un autre poste

1. `git pull` à la racine du gabarit, pour la dernière version de la page.
2. Copiez votre `valeurs.local.js` dans `generateur/` : Git ne le transporte pas, puisqu'il l'ignore.
3. Ouvrez `generateur/index.html`. Sans brouillon dans ce navigateur, la page s'ouvre sur le cours préparé du
   fichier, s'il y en a un.

## Vos valeurs habituelles

La page lit `generateur/valeurs.local.js` : votre nom et l'adresse des commits, votre compte GitHub, l'adresse et
le répertoire de base des cours en ligne, l'écosystème (le gabarit, les cours de référence, Livrables), vos paires
de filières et vos habitudes (palette, langues, horaires, ton, modules). Ce fichier est **ignoré par Git** ;
**aucun secret** n'y entre (ni clé, ni mot de passe, ni accès à l'hébergement).

- Absent, la page part de valeurs neutres et le dit : copiez `valeurs.exemple.js` en `valeurs.local.js`.
- Pour les changer, remplissez « Vos valeurs habituelles », puis « Enregistrer mes valeurs habituelles ». Le
  navigateur ne peut pas écrire dans ce dossier : le fichier se télécharge, et vous le placez dans `generateur/`, à
  la place de l'ancien. Les choix de « Ce que vous tranchez d'avance » et les cases de la pédagogie, de votre façon
  de travailler et des modules deviennent vos habitudes ; l'adresse, le répertoire distant, les zones, le sujet et
  l'outil du TP, les capsules et les simulateurs, propres au cours, n'en deviennent pas.

Le cours en cours de saisie se garde dans ce navigateur, comme un brouillon ; « Recommencer » le vide.

**Le cours préparé.** « Enregistrer » joint au fichier le cours en cours de saisie, sous la clé `cours_prepare`.
Sans brouillon, la page s'ouvre sur lui ; avec le brouillon d'un autre cours, un encadré propose « Charger le cours
préparé ». C'est ainsi qu'un cours rempli sur un poste se reprend sur l'autre. Un brouillon garde les valeurs
retouchées dans la page tant que `valeurs.local.js` n'a pas changé ; un fichier remplacé reprend la main.

## Un dossier de cours déjà préparé

Cochez « Le dossier existe déjà, avec ses documents » et donnez le nom du dossier des documents (`Doc_Reference` par
défaut). Le prompt demande alors de :

- n'ouvrir les documents qu'un par un, par leur chemin, sans aucune recherche dans le dossier tant que son
  `.rgignore` ne les exclut pas ;
- ne jamais ouvrir les secrets que vous nommez (« Fichiers secrets connus parmi les documents »), ni un fichier de
  configuration ou de mot de passe trouvé parmi eux (`.json`, `.env`, « mot de passe »…), et le signaler ;
- ne déplacer, renommer ni modifier aucun document ;
- créer le cours dans ce dossier avec `nouveau_cours.py --ecraser`, après un essai : les documents et
  `deploiement/config.json` restent en place, comme tout secret que le dossier a déjà, et le script dit qu'il l'a
  gardé ;
- exclure aussitôt le dossier des documents de Git et des recherches, avant `git init`.

## Vos consignes

Un champ court garde une valeur (un nom, un chemin) : il va dans le bloc de paramètres. Une phrase va dans l'une
des consignes (le fil rouge, le TP, les autres) : le prompt la reprend telle quelle sous « Ce que l'auteur a
précisé », retours à la ligne compris. Une consigne laissée dans un champ court finirait dans le YAML, où Claude la
prendrait pour une donnée ; la page la signale. Ces règles viennent du premier usage réel du générateur, le cours de
gestion de projet (MOE), le 22 novembre 2026.

## Le fil rouge et les sujets d'épreuve

Une source de fil rouge donnée par son chemin se fait lire en entier : « Analyse en détail tous les fichiers et
sous-dossiers de… », avec la partie à privilégier si vous la nommez (un bloc, un dossier). Les sujets d'épreuve
rangés parmi les documents (sujets, annexes, corrigés, rattrapages) se nomment à part, un chemin par ligne. Le
prompt les fait lire pour ce que l'épreuve attend, jamais pour leur contenu : aucun énoncé, aucune donnée n'en passe
dans le cours, et leurs mots propres vont dans `outils/interdits.py`. Il fait aussi trancher, au cadrage, la
frontière entre ce que le cours fait faire sur le fil rouge et ce que l'épreuve demandera, sauf si vous l'avez
tranchée d'avance.

## Ce que vous tranchez d'avance

Le registre d'un cours (5 décembre 2026) a relevé les questions que le prompt faisait encore poser au cadrage. Cette
section les tranche avant le lancement. Un choix rempli retire la question qu'il règle, qu'elle vienne du prompt
(« Demande d'abord… », un « point à trancher au cadrage ») ou du cadrage du tronc, et passe sous « Ce que l'auteur a
déjà tranché, à ne pas lui redemander », dont chaque point devient une décision Dnn. Laissé « à demander au
cadrage », un choix garde la question, comme avant.

| Choix | La question qu'il retire |
|---|---|
| Prêt pour le Jour 1 | « Demande d'abord à l'auteur ce qui doit être prêt pour le Jour 1 », quand le Jour 1 est proche ; le calendrier reste |
| Travail demandé avant le Jour 1 | la question du travail préalable ; « aucun » fait faire les installations en séance |
| Exemples et mini-exercices | le point à trancher sur la méthode montrée sans les réponses du TP |
| Frontière avec l'épreuve | le point à trancher sur la frontière, quand des sujets d'épreuve sont parmi les documents |
| Mode de travail, Notation | les questions du cadrage sur le travail individuel ou en groupe, et sur les poids du dossier et du QCM |
| Sources quand aucun ouvrage n'est fourni | la question des sources ; chaque affirmation garde une source vérifiée |
| Promotion, matière et page des épreuves données plus tard | leur demande au cadrage ; le prompt en fait tenir le rappel dans `TODO.md`, pour celles qui manquent encore |

Les modules en tranchent d'autres : le format du QCM papier (questions, propositions, une seule bonne réponse,
durée, moment, barème de certitude, note sur 20), sa répartition entre les chapitres et le moteur du QCM
d'entraînement (évaluations), l'outil du TP et son installation par chaque étudiant (TP), et, avec le module audio,
les pistes qui accompagnent la démarche (report du 6 décembre 2026) : leur couverture (la règle de `CLAUDE.md`,
ou une exception décidée pour le cours), leur calendrier (avant la session, au fil des jours, après) et leur
durée (la règle de 45 secondes à 3 minutes, ou une fourchette plus courte). Le nombre de questions et
le barème passent aussi dans le YAML (`qcm_papier`) ; le reste passe en prose. Le moteur au barème du QCM papier et
la rubrique « Modèles de document » se reprennent d'un cours de référence qui les a : le gabarit ne les a pas
encore. Le polycopié (module 02) est coché dans les valeurs neutres depuis le 6 décembre 2026 (décision de
l'auteur) : il ne se décoche que pour un cours sans livret, et demande le glossaire. Avec « tout le cours dans la
langue racine » pour le Jour 1, son livret se fait dès l'arrêt du contenu, pendant l'enregistrement des pistes.

## La pédagogie et votre façon de travailler

Deux sections de cases, cochées d'après vos habitudes, passent en prose dans le prompt. Elles portent ce que les
cours précédents ont appris, et qu'un nouveau projet Claude Code ne sait pas encore.

- **La pédagogie** : le cours général (titres et démarche sans le nom du cas, exemples et TP sur le fil rouge),
  l'orientation pratique (théorie brève, exemple, mini-exercice corrigé, application au fil rouge), la page du fil
  rouge sans l'énoncé de l'épreuve, les modèles avec leurs guides pas à pas et leurs outils (Excel, Word), la
  rubrique « Modèles de document » (les modèles Word et Excel du TP s'y téléchargent, vierges), les schémas des
  processus appliqués au fil rouge, le labo, les corrections à deux niveaux, la relecture adverse (en deux passes,
  expert du domaine puis étudiant débutant, avant l'écriture des pistes audio). Le cours général
  et la rubrique engagent la conception : les valeurs neutres les laissent décochés.
- **La façon de travailler** : la série qui va jusqu'au bout après son témoin, les phases du tronc enchaînées sans
  demander la suite, chaque compte rendu situé dans les phases, toute question par l'outil à options cliquables, la
  question de fin d'étape écrite aussi en clair, aucun mot coupé, le débit naturel des capsules et le crédit
  ElevenLabs mesuré avant une série, la documentation de reprise tenue dès la phase 3, le registre pour le gabarit
  et son report par un prompt, que la session du cours remet elle-même à une session du gabarit (l'auteur ne le
  colle que si l'outil ne permet pas de le remettre), jamais par une modification faite depuis le cours. Depuis
  le report du 6 décembre 2026, deux rappels de plus, cochés dans les valeurs neutres : le prompt de reprise
  (`docs/prompts/01-Prompt-de-reprise.md`, tenu à jour ; la session qui s'arrête crée la suivante et lui
  transmet ce prompt) et la signature des documents remis aux étudiants (le nom de l'auteur, celui du pied de page
  du site, dans leur texte et leurs propriétés, sans nom d'outil de fabrication). Le second report du même jour
  (consignes M12 à M15) en coche un troisième : l'avis d'un expert du domaine du cours et d'un expert en pédagogie
  dans chaque question, la recommandation en premier, justifiée par l'un et par l'autre.
  Trois cases valent accord durable, et remplacent la question que CLAUDE.md fait poser : l'enchaînement des phases
  du tronc sans demander la suite, le commit et le push après chaque production (pour l'autre poste), la mise en
  ligne après chaque étape publiable. Les valeurs neutres les laissent décochées.

## Ce que la page déduit

Un champ vide reçoit, en indication grisée, la valeur que le prompt prendra :

- le **titre**, le **module**, le **bloc** et le **RNCP**, d'après le nom de la fiche module d'une filière
  (« RNCP12345BC02FM03 - Titre du module.docx » donne 12345, Bloc 2, FM03 et le titre) ; le cours les reprend
  quand toutes ses filières s'accordent ;
- l'**identifiant** (slug), d'après le titre ;
- le **répertoire distant**, d'après l'adresse publique : sous l'adresse de base, le même chemin sous le répertoire
  de base ; hors d'elle, rien ne se déduit, et Claude le demandera ;
- le **dépôt**, d'après le dossier du cours, ou d'après son adresse GitHub collée telle quelle (`compte/nom`).

Les cours de référence se notent avec ce qu'ils apportent (« chemin : labo, modèles pas à pas… ») : le YAML garde
le chemin, et l'apport passe en prose.

## Les chemins

Collez-les tels quels, même entre guillemets, comme les donne « Copier en tant que chemin » dans l'Explorateur. Le
prompt les écrit avec des barres obliques, sans guillemets, et relatifs au dossier du cours quand ils s'y trouvent
(`Doc_Reference/…`). Tant que le champ du dossier ne contient que le dossier de base des cours, le prompt dit le
dossier « à préciser ». Les fichiers de verrou d'Office (`~$…`) sont à ignorer, et le prompt le dit.

## Les points à vérifier

Au-dessus du prompt, un encadré signale ce qui demande votre regard : une promotion qui n'a pas la forme
« Année › Promotion » de l'application Livrables, un bloc ou un module qui diffère entre le cours et ses filières,
« Bloc 04 » (le prompt écrit « Bloc 4 »), une date mal écrite, un Jour 1 à moins de deux semaines, un TP qui porte
sur le fil rouge, une consigne restée dans un champ court, une fiche module dont le nom contredit le RNCP, le bloc
ou le module saisis, des sujets d'épreuve parmi les documents, une adresse publique hors de l'adresse de base, un
dépôt sans compte. Ceux qui demandent une décision passent aussi dans le prompt, et Claude vous les pose au
cadrage, sauf ceux que vous avez tranchés d'avance : l'encadré dit alors qu'ils le sont. Une promotion mal écrite ne
part pas dans le YAML.

## Ce que la page ne fait pas

Elle ne crée pas le cours et n'écrit pas `cours.json` : c'est Claude qui le fait, à l'amorçage du tronc, après le
cadrage. Elle ne remplit pas les livrables : ils se construisent au cadrage, d'après les documents ; un champ libre
permet d'en noter ce qui est déjà connu.

## La page publiée

Le site de démonstration du gabarit publie une copie de la page dans sa rubrique « Générateur de prompt », derrière un
mot de passe (décision de l'auteur du 23 novembre 2026). `outils/publier_generateur.py` l'écrit dans
`site/generateur/` : la page, ses deux scripts et le modèle des valeurs. Ne la modifiez jamais à la main ; retouchez
`generateur/`, puis relancez l'outil (`--essai` dit si la copie suit).

- **Vos valeurs habituelles ne se publient jamais.** `valeurs.local.js` est ignoré par Git, où qu'il soit. La copie
  part du modèle (`valeurs.exemple.js`), et « Enregistrer mes valeurs habituelles » les garde dans le navigateur,
  jamais sur le serveur.
- **La zone.** « generateur/ » figure dans `zones_protegees` de `deploiement/destination.json` et dans
  `docs/acces-zones.json`, avec le compte qui y entre. `deploiement/proteger_zones.py` pose la protection avant que
  le déployeur publie la copie (`deploiement/LISEZMOI.md`).
- **Aucun cours créé ne la reçoit.** `nouveau_cours.py` retire `site/generateur/` et l'outil qui l'écrit.

## Les fichiers

| Fichier | Rôle |
|---|---|
| `index.html` | la page et son formulaire |
| `generateur.js` | la fabrication du prompt, une fonction pure que node peut tester |
| `page.js` | l'interface : les champs, le brouillon, les boutons |
| `valeurs.exemple.js` | le modèle des valeurs habituelles, versionné, aux valeurs neutres |
| `valeurs.local.js` | vos valeurs et le cours préparé, locaux et ignorés par Git |
| `essai_generateur.js` | le contrôle, sans navigateur : `node generateur/essai_generateur.js`, à relancer après toute retouche |
| `../site/generateur/` | la copie publiée, écrite par `outils/publier_generateur.py`, jamais à la main |
