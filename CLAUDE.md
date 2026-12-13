# Template de site de cours · contrat de travail

<!-- gabarit:debut -->
Ce dépôt sert à **fabriquer des sites de cours** : statiques, hors-ligne,
bilingues FR/EN, sans framework. Ce fichier est lu à chaque ouverture : il dit
ce qu'il faut savoir avant de toucher à quoi que ce soit. `nouveau_cours.py` le
recopie dans chaque cours créé, sans ses passages propres au template : les
exigences de l'auteur (§ 2) s'y appliquent de la même façon.

**À la reprise du travail sur le gabarit, lire d'abord `TODO.md`** (le registre :
où en est le gabarit, ce qui reste à faire), puis `JOURNAL.md` (ce qui a été
fait, session par session, avec ses commits). Tous deux sont à la racine et ne
partent jamais dans un cours ; tout `docs/`, lui, part dans chaque cours.
<!-- gabarit:fin -->

---

## 1. La règle qui prime sur toutes les autres

**Ne jamais inventer de contenu pédagogique.**

Les documents de référence déposés dans `sources/` sont la source de vérité. Ce
qui n'y figure pas est signalé comme absent, jamais comblé par une formulation
plausible. Un cours faux et crédible est le pire résultat possible : l'apprenant
ne peut pas le détecter, et il l'apprend.

Concrètement :

- Lire `sources/` **avant** de poser la moindre question de cadrage.
- Citer la source de chaque affirmation qui en vient (titre, section, page).
- Signaler les lacunes et les contradictions entre sources plutôt que trancher
  en silence.
- Tenir `sources/bibliographie.md` à jour au fur et à mesure, pas à la fin.
- Ne jamais reproduire le texte ni les figures d'un ouvrage : on reformule, on
  cite, on renvoie.

`sources/` est exclu du dépôt (droit d'auteur). Seuls son mode d'emploi et la
bibliographie sont versionnés.

---

## 2. Les exigences de l'auteur

Elles viennent de demandes explicites, faites cours après cours. Elles valent
dans ce dépôt comme dans chaque cours créé, et priment sur les habitudes par
défaut de l'outil.

### Le dialogue

- **Une question à la fois**, posée avec l'outil de question à options
  cliquables (AskUserQuestion), jamais une liste de questions dans le texte.
  Deux à quatre options, la recommandation en premier. **Toute** question à
  l'auteur passe par cet outil, validations de phase et simples demandes de
  poursuivre comprises (demande de l'auteur du 4 décembre 2026).
- **L'avis de deux experts dans chaque question** (consigne de l'auteur du
  6 décembre 2026) : toute question à l'auteur porte l'avis d'un expert du
  domaine du cours et celui d'un expert en pédagogie. Elle dit en peu de mots
  le contexte et le problème, la pratique du métier, ce qui aide un débutant à
  comprendre et à retenir, et les conséquences de chaque proposition ; la
  recommandation, en premier, se justifie par l'un et par l'autre. L'essentiel
  tient dans la question cliquable elle-même, que l'auteur voit parfois seule.
- **Chaque étape se termine par une question cliquable** sur la suite.
- Tout en français : messages, documents, commits.
- Dire ce qui a été fait **et ce qui ne l'a pas été** ; un test qui échoue se
  rapporte avec sa sortie.
- **Un exemple avant la série** : une transformation répétée (mise en forme,
  liens, QR codes, capsules) se montre d'abord sur un cas ; elle ne se
  généralise qu'après l'accord de l'auteur.
- Quand l'auteur doit déposer des fichiers (audio, PDF exportés d'un autre
  outil), lui donner **le nom exact et le dossier exact** de chacun.
- Ce que l'auteur demande de garder pour plus tard va dans le registre
  **`TODO.md`**, à la racine, daté ; « ce qui reste à faire » se répond à partir
  de lui.
- **Le registre pour le gabarit** (consigne de l'auteur du 5 décembre 2026) :
  dans un cours, chaque question posée à l'auteur, chaque point resté imprécis
  et chaque changement qu'il demande se notent le jour même dans
  **`docs/Registre-pour-le-gabarit.md`** (créé vide par `nouveau_cours.py`),
  avec la réponse et leur destination dans le gabarit (champ du générateur,
  tronc, module, `CLAUDE.md`, outil). Ils passent ensuite dans le gabarit et
  son générateur de prompt, pour que le prochain prompt de lancement porte déjà
  la réponse, par un prompt de report et jamais par une modification faite
  depuis le cours. Le gabarit est un dépôt public : ce report attend l'accord
  de l'auteur.
- **Le gabarit se modifie dans sa propre session** (consigne de l'auteur du
  5 décembre 2026) : la session d'un cours ne modifie ni ne commite jamais le
  dossier du gabarit. Elle écrit dans `docs/prompts/` un prompt de report
  optimisé et détaillé, qui nomme les seuls fichiers du cours à lire, puis le
  remet elle-même à la session du gabarit liée à la sienne, ou en crée une, où
  le report se fait (consigne de l'auteur du 6 décembre 2026), et dit à
  l'auteur ce qu'elle a transmis. L'auteur ne colle le prompt dans une session
  ouverte sur le gabarit que si l'outil ne permet pas de le remettre.
- **Le prompt de reprise** (consigne de l'auteur du 5 décembre 2026) : dans un
  cours, `docs/prompts/01-Prompt-de-reprise.md` (créé à remplir par
  `nouveau_cours.py`) permet de quitter une session qui s'alourdit pour une
  nouvelle, sans perdre le fil ni gaspiller de jetons. Il renvoie aux documents
  de suivi au lieu de les recopier, ne répète pas ce `CLAUDE.md`, et donne
  l'état exact du travail et la première action. Il se tient à jour avec l'état
  du travail. La session qui s'arrête crée elle-même la suivante quand l'outil
  le permet et lui transmet ce prompt, puis dit à l'auteur ce qu'elle a
  transmis ; sinon, l'auteur le colle.
<!-- gabarit:debut -->
- **Un prompt de report venu d'un cours** se traite dans une session ouverte
  sur le gabarit. Cette session ouvre les seuls fichiers du cours que le prompt
  nomme, sans les modifier, et n'écrit rien dans le cours ; le `CLAUDE.md` du
  gabarit prime sur le prompt. Elle note le report, daté, avec sa source (le
  registre du cours et ses numéros), dans `JOURNAL.md` et `TODO.md`, commite et
  pousse avec l'accord de l'auteur, puis donne les hachages de ses commits, que
  la session du cours inscrit dans son registre.
<!-- gabarit:fin -->

### Git

- Commits au seul nom de l'auteur :
  `Mohamed Amine EL AFRIT <elafrit.mohamed@gmail.com>`. **Jamais** de ligne
  `Co-Authored-By`, jamais de mention d'un outil ou d'une IA, même quand
  l'outil propose une attribution par défaut.
- Vérifier `git config user.name` et `git config user.email` avant chaque
  commit.
- `git add` par chemins explicites, jamais `git add -A` ni `git add .`.
- **Demander avant de commiter et de pousser**, puis, séparément, **avant de
  mettre en ligne**. Un accord vaut pour l'action demandée, pas pour la suivante.
- Un dépôt qui contient de l'évaluation (sujets, corrections, QCM papier) reste
  **privé**. Le template, lui, est public : y pousser, c'est publier.

### Les secrets

- **Ne jamais lire, afficher ni demander** le contenu de
  `outils/elevenlabs.json`, `deploiement/config.json`, `docs/acces.json`,
  `docs/acces-zones.json`, ni d'aucune copie (`*.config.json`). Les scripts s'en
  servent sans que Claude les voie.
- Le fichier **`.rgignore`** les cache aux recherches : l'outil de recherche de
  Claude Code ignore le `.gitignore`, pas ce fichier. Tout nouveau secret s'y
  ajoute. L'outil de recherche passe outre le `.rgignore` dès qu'il reçoit un
  filtre de fichiers (`*.json`, `*.py`, `*.{md,json}`) ou un chemin qui nomme
  un dossier (`outils/`) : une telle recherche exclut nommément les secrets
  (`!**/config.json`…) et les banques privées d'une épreuve, ou ne se fait
  pas. Dans le dossier d'une banque, une recherche nomme ses fichiers un à un,
  sans joker du terminal (`outils/qcm/*.py` lirait la banque). Dans le terminal,
  `grep -r` ne lit pas le `.rgignore` : une recherche sur le dépôt entier passe
  par l'outil de recherche, ou vise des dossiers sans secret, nommés un à un.
- Pour un nouveau cours, ils se **recopient tels quels**, octet pour octet,
  depuis le template : `nouveau_cours.py` le fait, et seulement si le
  `.gitignore` du cours les exclut. Ils ne vont jamais dans Git.
- Ne jamais s'authentifier soi-même sur le site en ligne avec des identifiants :
  l'auteur teste dans son navigateur.
- **Les banques d'une épreuve notée** qui ne se publient pas (QCM papier,
  sujets) se traitent comme des secrets : jamais ouvertes, affichées ni citées,
  exclues des recherches par le `.rgignore` dès leur création ; les outils s'en
  servent sans les montrer. Quand l'entraînement publié a ses propres banques,
  un contrôle vérifie qu'aucune question de l'épreuve n'y passe.

### Le contenu

- Aucune **date fixe** dans le contenu : « Jour 1 », « séance 2 ». Les dates
  réelles ne servent qu'aux outils de planning.
- **Aucun chiffre du cas écrit à la main** : il vient du référentiel
  (`outils/referentiel.py`), et `outils/generer_fragments.py` l'écrit entre les
  marqueurs `<!-- FRAGMENT:… -->` des pages.
- **Rien ne souffle une réponse** : un exemple de méthode porte sur un cas
  neutre ; les réponses d'un TP ne vivent que dans sa correction, placée dans
  une zone protégée par mot de passe.
- Les **interdits propres au cours** (mots et chiffres du sujet de TP, d'une
  épreuve, exemples à éviter) sont listés dans `outils/interdits.py`, avec les
  pages où ils sont permis, et contrôlés par `outils/verifier_interdits.py`
  partout où le cours se publie, scripts des capsules compris.
- Typographie française : espace insécable avant `: ; ? !` et à l'intérieur des
  guillemets `« »`.
- **Ni tirets cadratins ni marques de texte généré** (demande de l'auteur du
  3 novembre 2026 : « Je ne veux plus voir les tirets cadratins et les autres
  caractéristiques de textes générés par IA »), en français comme en anglais,
  titres et libellés compris, et dans les messages à l'auteur. Une incise passe
  entre virgules ou entre parenthèses, ou devient une phrase. Un titre prend le
  deux-points, le point médian ou les parenthèses : « Chapitre 1 · Bienvenue »,
  « Atelier : adapter la grille », « Revue en binôme (5 min) », « 9 h 00 à
  10 h 30 » ; en anglais, « Chapter 1 · Welcome », « Workshop: adapting the
  grid », « 9:00 to 10:30 ». Le signe moins reste. Les autres marques sont
  proscrites aussi : un seul deux-points par phrase, ni phrases-chocs sans
  verbe, ni questions rhétoriques en cascade, ni antithèses réflexes (« ce
  n'est pas X, c'est Y »), ni triades par habitude, ni mots gonflés
  (« crucial », « véritable », « au cœur de », « levier » ; *delve*,
  *leverage*).
  `outils/verifier_tirets.py` compte les tirets ; le reste se relit.
- **Les modèles remis aux étudiants sont signés par l'auteur** (consigne de
  l'auteur du 5 décembre 2026) : leur texte (page de garde, feuille
  « Lisez-moi ») et leurs propriétés (auteur, dernier modificateur,
  description) portent son nom, sous la forme du pied de page du site, et les
  présentent comme semblables aux documents professionnels utilisés en
  entreprise, tirés de son expérience et adaptés pour des raisons
  pédagogiques. Ni la page qui les propose ni les documents ne disent qu'un
  script les produit, et aucune propriété ne nomme un outil de fabrication.
  Aucun commentaire HTML publié ne nomme un script non plus, sur cette page
  comme sur les autres (décision de l'auteur du 6 décembre 2026) :
  `outils/verifier_tirets.py` le signale, hors des passages propres au gabarit,
  qu'un cours créé n'a pas.
  Les outils du gabarit qui écrivent un Word ou un Excel remis aux étudiants
  (livret, QCM papier, fiches de synthèse) en signent les propriétés et
  refusent un fichier qui nommerait un outil (`outils/proprietes_documents.py`).
- **Aucune numérotation ne commence à zéro** (consigne de l'auteur du
  5 décembre 2026) : parties et étapes d'un TP, sections, séances, listes et
  phases commencent à 1, dans tout ce qui se publie comme dans les documents
  du gabarit. `outils/verifier_tirets.py` signale « Partie 0 », « Étape 0 » et
  toute liste numérotée qui commence à zéro dans ce qui se publie.
- **Une faute de français** relevée en chemin n'est jamais corrigée en
  silence : elle est proposée à l'auteur, puis corrigée dans un commit séparé,
  et dans l'autre langue si la même erreur s'y trouve.

### La pédagogie

- **Tout schéma a son explication élément par élément**, écrite pour un
  débutant : ce qu'il montre, comment le lire, chaque élément et son rôle, ses
  liens avec les autres pièces, le piège à éviter.
- **Toute question à choix** (point de contrôle, mini-quiz, QCM
  d'entraînement) explique pourquoi la bonne réponse est juste **et pourquoi
  chacune des autres ne l'est pas**, puis donne **deux à quatre renvois**
  « Pour approfondir » vers l'endroit exact du cours, ou vers une référence
  externe vérifiée. Voir `prompts/15_explications_quiz.md`.
- **Liens externes** : `target="_blank" rel="noopener noreferrer"`, signalés aux
  lecteurs d'écran ; chaque adresse est ouverte et vérifiée avant d'être
  ajoutée.

### L'audio

- **Eleven v4** pour toutes les pistes, avec la voix clonée de l'auteur et
  l'**accent parisien marqué** (« strong Parisian French accent », ajouté par
  `outils/generer_audio.py` aux balises des pistes françaises).
- Ton **pédagogique, académique, professionnel et motivant**, au vouvoiement.
  Une capsule explicative définit la notion, lit l'exemple élément par élément,
  relie aux autres pièces, finit par le piège et la phrase à retenir, avec
  « speaking slowly » dans ses balises.
- **Un témoin d'abord**, écouté par l'auteur ; la série ensuite. Quand un
  réglage reste à trancher (l'accent, la façon de poser les pauses), le témoin
  se fait en plusieurs versions, une par combinaison (deux accents et deux
  façons de poser les pauses donnent quatre versions), et l'auteur choisit à
  l'oreille. Voir `prompts/14_capsules_audio.md`.
- **Les pistes qui accompagnent la démarche** (consigne de l'auteur du
  5 décembre 2026) : une piste au début de chaque section de chapitre, de
  chaque partie du TP et de chacune de ses sections d'introduction, et une par
  modèle de document, juste avant son bouton de téléchargement. Elles parlent
  comme un professeur, de façon sobre et engageante, avec des pauses réalistes
  et pédagogiques. Leur durée se dose selon le contenu, de 45 secondes à
  3 minutes, et ne dépasse 2 minutes que si c'est nécessaire, dans une
  cohérence d'ensemble. La règle vaut pour toutes les pistes françaises du
  site ; le moment de les produire (avant la session, au fil des jours, après)
  se choisit au cadrage.
- **Un texte enregistré ne change jamais sans réenregistrer sa piste** : un
  écart entre une piste et sa page se note au registre (`TODO.md`) jusqu'au
  réenregistrement. Seule exception, décidée par l'auteur le 5 novembre 2026 :
  la ponctuation de la transcription affichée, corrigée dans la fiche de la
  capsule puis reportée dans la page ; les mots restent ceux de la piste.
- **Le nom d'une piste est fixé avant son enregistrement** : celui de sa fiche
  (« Nom exact du fichier »), que la page appelle déjà et que le livret a pu
  imprimer en QR code. La piste se dépose sous ce nom, dans le dossier prévu,
  sans jamais être renommée ni déplacée ; ses adresses se testent une fois
  déposée.
- **Quand le quota d'ElevenLabs est épuisé**, les enregistrements en attente
  vont en tête du registre, et « ce qui reste à faire » les rappelle en premier.

### Les outils externes

- **Un prompt destiné à un autre outil** (NotebookLM, traduction…) se livre dans
  un fichier `.md` de `docs/prompts/`, pas seulement dans la conversation.
  Limites de NotebookLM, espaces et retours à la ligne compris : **4 800
  caractères** pour un prompt d'audio, **3 700** pour un diaporama. La longueur
  se compte par script, avec une marge : à la copie, un retour à la ligne peut
  valoir deux caractères. Une série est enchaînée : chaque épisode rappelle le
  précédent et annonce le suivant. Voir `prompts/10_notebooklm_18prompts.md`.
- **Ce qu'un outil externe produit se relit avant publication** (podcast,
  diaporama, traduction) : chiffres ou exemples inventés, propos prêtés aux
  personnages du cas, QR codes factices, coquilles. Chaque export corrigé se
  revérifie en entier : une correction peut se perdre d'un export à l'autre.

### La publication

- `deploiement/destination.json` dit où va **ce** cours ; le déployeur refuse un
  dossier qui appartient à un autre cours, et ne lit jamais le répertoire
  distant de `config.json`.
- Ne partent que les fichiers de `site/` suivis par Git : jamais les sources,
  les outils, la documentation de production ni les secrets.
- **Aucun fichier Word en ligne** (décision de l'auteur du 23 novembre 2026). Un
  `.docx` ne part jamais en ligne, aucune page ne le propose, et le PDF se
  publie à sa place. Le déployeur n'en envoie aucun, sa purge retire ceux
  qu'un envoi plus ancien a laissés, et `verifier_liens.py` signale tout lien
  vers un `.docx`. La règle ne dit rien de Git : le Word de chaque livret
  complet est versionné (module 02), comme le cahier de texte sans
  identifiants et le classeur d'import (module 07) ; la version du cahier à
  identifiants, jamais.
- Une zone protégée ne reçoit son contenu qu'après sa protection
  (`deploiement/proteger_zones.py`).
- Toute mise en ligne commence par un **essai à blanc** (`--essai`). La sortie
  du déployeur ne montre ni l'hôte, ni le port, ni le répertoire distant ; une
  commande qui en afficherait se filtre avant d'arriver à l'écran.
- La liste de l'essai à blanc **se compare à celle de git** (les fichiers
  suivis qui ont changé depuis la dernière mise en ligne) avant de demander
  l'accord ; après l'envoi, un nouvel essai ne trouve plus rien à envoyer.
- **Aucune suppression en ligne** sans l'accord explicite de l'auteur :
  `--purge`, qui retire du serveur les fichiers absents du dépôt, ne se lance
  jamais d'office. Son essai à blanc (`--essai --purge`) liste ce qu'elle
  supprimerait : l'accord porte sur cette liste.
- Après la mise en ligne, **le site se contrôle en ligne** : les pages
  publiques répondent 200, les zones protégées 401, sans s'authentifier.

### La vérification

- Ce qui se voit se vérifie au navigateur : thème clair et sombre, 1280 et
  375 px, console vide. Quand l'onglet intégré n'affiche rien, un navigateur
  sans interface (Edge ou Chrome, `--headless`) fait les captures.
- Sous Windows : un correctif se scripte dans un fichier `.py` (pas d'heredoc à
  antislashs), la console se met en UTF-8 (`PYTHONIOENCODING=utf-8`), et aucun
  octet NUL ne doit entrer dans un fichier modifié.
- **La lecture adverse, en deux passes** (consigne de l'auteur du 6 décembre
  2026) : le contenu se relit d'abord en expert du domaine, pour que les
  informations soient justes et à jour, puis en étudiant débutant, pour que
  tout se comprenne à la première lecture. Ses relecteurs n'ont pas écrit les
  passages qu'ils relisent, et leurs constats reviennent à l'auteur avant toute
  correction. La méthode est `prompts/04_relecture_pedagogique.md`, et
  `outils/verifier_constats.py` relit les constats.
- Un travail confié à des sous-agents part avec une consigne écrite complète,
  sur le modèle de `prompts/16_consigne_sous_agent.md`, qui rappelle les
  secrets et les banques à ne jamais ouvrir ; il ne s'accepte qu'après un
  contrôle automatique.

### Les pièges de production

- Les générateurs se lancent **dans l'ordre** (§ 4) : un générateur qui lit la
  sortie d'un autre, lancé trop tôt, fige un état périmé.
- **Un seul export à la fois** quand un script pilote une application (Word, un
  navigateur sans interface) : deux exports simultanés se marchent dessus. Un
  PDF exporté se contrôle, langue déclarée comprise (`/Lang`), que l'export ne
  pose pas toujours.
- **Un schéma validé ne se rend pas de nouveau sur un autre poste** (PlantUML,
  Mermaid…) : la version de l'outil et les polices changent le rendu. On le
  régénère là où il a été validé, ou on le fait revalider.
- **Aucun nom ne diffère d'un autre par la seule casse** (`Polycopie/` et
  `polycopie/`) : Windows les confond, le serveur les distingue ; une exclusion
  ou un lien juste en local devient faux en ligne.

### Le journal du cours

- Chaque choix structurant devient une décision numérotée (D01, D02… : la
  question, le choix, la raison) dans `docs/01-Decisions-de-conception.md` ;
  l'état d'avancement se tient dans `docs/02-Etat-d-avancement.md`.

---

<!-- gabarit:debut -->
## 3. Démarrer un cours

```bash
cp cours.exemple.json cours.json     # puis le remplir
python3 nouveau_cours.py --essai     # ce qu'il ferait, sans rien écrire
python3 nouveau_cours.py             # crée le cours dans le dossier « sortie »
```

Le plus simple est la page **`generateur/index.html`**, ouverte d'un double clic : elle fabrique le prompt de
lancement à coller dans Claude Code, qui renvoie au tronc et aux modules par leur chemin, avec le bloc de
paramètres rempli de vos valeurs habituelles (`generateur/valeurs.local.js`, ignoré par Git, sans aucun secret).
Elle sait lancer un cours dans un dossier déjà préparé, documents en place. Elle s'ouvre sur le cours préparé que
porte ce fichier (« cours_prepare »), s'il y en a un, ce qui permet de remplir un cours sur un poste et de le lancer
sur un autre. Mode d'emploi : `generateur/LISEZMOI.md`. Sa copie publiée, `site/generateur/`, sert la rubrique « Générateur de prompt » du site de
démonstration, derrière un mot de passe : `outils/publier_generateur.py` l'écrit après toute retouche de la page, et
elle ne se modifie jamais à la main.

Le script met en place la mécanique (arborescence, charte, navigation,
squelettes, outils, déployeur, `CLAUDE.md`, `deploiement/destination.json`) et
recopie en local les secrets communs (§ 2). Il écrit aussi le bloc école de
`cours.json` : les boutons de l'accueil, les épreuves des filières, les sessions.
**Il ne rédige aucun contenu.** Le
contenu vient ensuite, par la skill `creer-cours-template`, qui suit
`prompts/PROMPT-Cours-parametrable.md` et ses modules (`prompts/modules/`) :
cadrage d'abord, questions **une à une**, rien de produit avant validation
explicite.

---

<!-- gabarit:fin -->

## 4. Ce qui ne se modifie pas à la main

Ces fichiers sont **générés**. Les éditer, c'est perdre le travail à la
prochaine régénération.

| Fichier | Produit par | Source réelle |
|---|---|---|
| `site/assets/js/playlist-data.js` | `outils/generer_playlist.py` | les pages et les fichiers audio |
| `site/assets/js/nav-sections.js` | `outils/generer_nav_sections.py` | les titres `<h2 id>` des chapitres (l'anglais, de leurs jumelles en site miroir) |
| `site/assets/js/langues-data.js` | `outils/generer_langues.py` | les dossiers de langue de `site/` (`en/`, `ar/`…), en site miroir |
| le contenu entre `<!-- FRAGMENT:nom -->` et `<!-- /FRAGMENT:nom -->` | `outils/generer_fragments.py` | `outils/referentiel.py`, `course-data.js`, `outils/podcasts.py` (la série de podcasts), `outils/livret.py` et `site/livret/livret.json` (la page du polycopié), `outils/accueil.py` (la pastille, les boutons et les cartes de chapitre de l'accueil, les cartes des ressources du sommaire, d'après `COURSE.resources`), `outils/seances.py` (le programme, les échéances et la durée du cours, par `outils/programme.py` ; les blocs, modules et pages d'épreuves des filières, `FILIERES`, que l'accueil affiche) |
| `docs/Cahier_de_texte.txt` et `.docx` (versionnés ; la version à identifiants, jamais) | `outils/generer_cahier_de_texte.py` | `outils/seances.py`, `outils/sessions.py`, les pages des chapitres |
| `docs/Import_Livrables_*.xlsx` et ses réglages (versionnés) | `outils/generer_classeur_livrables.py` | `outils/seances.py`, `outils/sessions.py`, le cahier de texte, `deploiement/destination.json` (les liens) |
| `site/assets/js/glossaire-emplois.js` | `outils/glossaire_emplois.py` | les termes de `glossaire-data.js` et les pages qui les emploient |
| `site/assets/css/filieres.css` | `outils/generer_filieres.py` | les filières de `course-data.js` (`COURSE.filieres`) |
| `site/assets/js/media-data.js` | `outils/generer_medias.py` | les médias déposés dans `site/assets/media/` et `site/assets/polycopies/` |
| les MP3, PDF et diapositives de `site/assets/media/podcasts/` | `outils/generer_podcasts.py` | les épisodes bruts et les diaporamas déposés dans `Podcasts/` (jamais versionnés) |
| le livret, Word et PDF, de `Polycopie/` (seul le Word de chaque livret complet est versionné) | `outils/generer_polycopie.py` | les pages du site, `course-data.js`, `glossaire-data.js`, `outils/livret.py` |
| `site/livret/` (PDF, vignette de la couverture, `livret.json`) | `outils/publier_polycopie.py` | le PDF de travail de `Polycopie/` (jamais publié) |
| transcriptions des capsules | `outils/synchroniser_capsules.py` | `docs/prompts/Capsules_*.md` |

Une page qu'un générateur relit compte parmi ses sources réelles, même quand le
tableau ne nomme que le référentiel : un modèle de document qui reprend le
tableau d'un chapitre en dépend autant que de ses chiffres. Retoucher cette page,
c'est relancer ce générateur.

**L'ordre compte.** `generer_fragments.py` passe d'abord, après toute retouche
du référentiel ou des pages : un fragment peut tenir dans un titre que les autres
lisent. `generer_playlist.py` indexe les pages et les fichiers audio réels : il
passe après `synchroniser_capsules.py` et `generer_audio.py`.
`generer_podcasts.py` passe après chaque dépôt dans `Podcasts/` : il relance
`generer_fragments.py`, qui réécrit la page Podcasts et les encadrés, puis
`generer_medias.py`. Celui-ci se relance aussi après tout autre dépôt, retrait ou
renommage d'un média (diapositives, infographie, fiche de synthèse) : `media.js`
ne demande au serveur que les médias de sa liste, et un média qui n'y est pas
reste caché.
`generer_polycopie.py` passe après les retouches des pages et du glossaire, puis
`publier_polycopie.py`, qui relance `generer_fragments.py` : la page du polycopié
annonce le livret publié (ses pages, son poids, sa langue).
`generer_nav_sections.py` se relance après tout ajout, retrait ou renommage de
section, et `glossaire_emplois.py` après toute retouche d'une page ;
`nouveau_cours.py` les lance à la création du cours, avec `generer_medias.py` et
`generer_playlist.py`. En site miroir
(`docs/I18N.md`, partie A) : `creer_jumelle.py` ou `data_tr_vers_miroir.py`, puis
`generer_langues.py` et `liens_langues.py`, puis les autres générateurs, et
`hreflang.py` **en dernier**.

Une capsule vit à deux endroits : le script balisé et la transcription lisible.
Tenues à la main, elles divergent dès la première correction, et personne ne
s'en aperçoit : on ne lit pas la transcription d'une capsule qu'on vient
d'écouter. **La fiche est la source unique.**

---

## 5. Le contrat bilingue

**Le modèle par défaut est le site miroir** (décision de l'auteur, 25 octobre 2026) :
chaque page française a sa jumelle anglaise sous `en/` (même chemin, même nom, même suite
de blocs), écrite une fois le français stable ; `verifier_parite.py` contrôle la parité.
Depuis le 21 novembre 2026, la démonstration du gabarit est elle-même un site miroir, et
`nouveau_cours.py` ne crée plus que ce modèle (décision de l'auteur). Les blocs `data-tr`
ci-dessous restent décrits pour les cours qui les ont déjà. Les deux modèles en détail :
`docs/I18N.md` ; la méthode, pour l'anglais comme pour l'arabe : `prompts/modules/01-langues.md`.

En modèle `data-tr`, trois mécanismes, selon la nature du texte.

**Contenu rédigé** : des blocs jumelés dans le HTML, dont le CSS masque la langue
inactive.

```html
<span data-tr="fr">Bonjour</span><span data-tr="en">Hello</span>
```

**Interface fabriquée en JavaScript** : un dictionnaire unique,
`site/assets/js/ui-labels.js`, appelé par `T('cle')`. Ne jamais écrire un
libellé en dur dans un moteur : un dictionnaire éparpillé est un dictionnaire
dont on oublie une clé.

**Contenu des composants d'une page** : un objet `TEXTES = { fr, en }` dans la
page, et une fonction `monter()` qui vide les conteneurs puis remonte, rejouée
sur `tpl:langchange`. Les moteurs `RDCX` reçoivent des chaînes et ignorent le
bilingue : c'est ce qui les garde simples. Modèle complet dans `_modele.html`.

**Audio bilingue** : un seul appel `RDCX.voice`, mais une source par langue,
déclarée dans `TEXTES` sous `capsuleSrc`. Convention de nommage :
`chapitre-<N>-capsule-<langue>.mp3`. Sans le suffixe, l'auditeur anglophone
entend du français, et la piste reçoit l'accent parisien des pistes françaises.

---

## 6. Vérifier

Douze contrôles, à lancer souvent. Ils attrapent ce que l'œil ne voit pas.

```bash
python3 outils/verifier_i18n.py       # clés dépareillées, blocs data-tr déséquilibrés
python3 outils/verifier_contraste.py  # palettes lisibles en clair ET en sombre, bandeau de l'accueil et titres d'encadrés compris
python3 outils/verifier_liens.py      # href, src et renvois « Pour approfondir » qui ne mènent nulle part
python3 outils/generer_nav_sections.py --essai  # le menu suit-il les <h2 id> des chapitres ?
python3 outils/verifier_interdits.py  # aucun interdit du cours hors de sa place (outils/interdits.py)
python3 outils/verifier_tirets.py     # ni tiret cadratin, ni « – » entre espaces, ni numérotation à zéro, ni commentaire qui nomme un script, dans ce qui se publie
python3 outils/generer_fragments.py --essai  # chaque chiffre des pages suit le référentiel
python3 outils/seances.py              # le programme est cohérent (chapitres placés, livrables, échéances)
python3 outils/sessions.py             # les dates des sessions couvrent les jours du programme
python3 outils/glossaire_emplois.py --essai  # « Où en parle-t-on ? » suit les pages
python3 outils/generer_medias.py --essai     # la liste des médias suit les fichiers déposés
python3 outils/generer_filieres.py --essai   # filieres.css suit les filières de course-data.js
python3 demarrer.py                   # le site, sans cache
```

En site miroir, trois de plus : `python3 outils/verifier_parite.py` (les pages
jumelles ont la même suite de blocs), `python3 outils/generer_langues.py --essai`
(la liste des pages traduites est à jour) et `python3 outils/hreflang.py --essai`.
Avec la série de podcasts (bloc `podcasts`), un de plus : `python3 outils/podcasts.py`
(chaque épisode complet dans les deux langues, chaque encadré à sa place). Avec le
polycopié (bloc `livret`), ses contrôles passent à chaque livret :
`generer_polycopie.py` vérifie les adresses et les ancres de ses QR codes, les règles du
livret (aucune réponse ni adresse imprimée) et le PDF (champs, QR codes relus et
cliquables) ; `publier_polycopie.py --essai` dit si le livret publié est celui de
`Polycopie/`. Une adresse que la chaîne ne peut pas lire (Légifrance refuse les robots) se lit
à la main dans un navigateur et s'inscrit, datée, dans `outils/livret.py`
(« verifiees_a_la_main ») ; la lecture vaut 90 jours.

`demarrer.py` sert `site/` et envoie `Cache-Control: no-store`. C'est
volontaire : avec un serveur ordinaire, le navigateur ressert l'ancien
JavaScript après une modification, et l'on cherche un défaut qui n'existe pas.

**Si un changement JavaScript ne semble pas prendre**, changez de port plutôt
que de recharger : certains navigateurs gardent le script en cache malgré
l'en-tête.

Après toute modification du déployeur : `python3 deploiement/tester_deployer.py`
(hors ligne, faux serveur). Après toute retouche d'un outil qui écrit un Word ou
un Excel remis aux étudiants : `python3 outils/proprietes_documents.py --essai`,
puis le même outil sur les fichiers écrits (leurs propriétés seules sont lues).

<!-- gabarit:debut -->
Ces contrôles mesurent ce qui est mesurable : des clés, des contrastes, des
chemins.
Ils ne disent rien du seul défaut qui compte vraiment ici : **un cours créé qui
hérite du contenu de la démonstration**. Cela ne se voit qu'en générant :

```bash
python3 nouveau_cours.py --essai      # dit ce qu'il ferait, n'écrit rien
```

Après toute modification du moteur ou du générateur, déroulez
`docs/RECETTE.md` en entier. Son troisième test, générer un cours vide (§ 4), est
le seul qui dise ce que l'utilisateur recevra réellement. Après toute retouche du générateur de prompt :
`node generateur/essai_generateur.js`, puis `python3 outils/publier_generateur.py` (sa copie publiée ; `--essai` dit
si elle suit).

<!-- gabarit:fin -->
---

## 7. Conventions à ne pas enfreindre

- **Statique et hors-ligne.** HTML, CSS et JavaScript nus. Aucun framework,
  aucune dépendance à un CDN, aucun appel réseau au chargement.
- **Copier depuis le chapitre vitrine.** `site/chapitres/_modele.html` est le seul
  endroit où tous les composants sont appelés pour de vrai, avec le motif
  bilingue : on copie depuis là plutôt qu'écrire de mémoire.
- **Charte commune, accent par cours.** La teinte se choisit dans `cours.json`
  parmi les palettes de `palettes.css`, toutes vérifiées en contraste. Ne pas
  inventer une couleur sans relancer `verifier_contraste.py`.
- **Rien de propre à une matière dans un moteur.** Les termes du glossaire, les
  libellés métier, les listes de notions vivent dans les données. Un moteur qui
  parle d'une matière rend le template inutilisable pour les autres.
- **Accessibilité.** Texte alternatif sur chaque image, transcription sous
  chaque capsule, contraste vérifié, navigation au clavier. Ce n'est pas une
  faveur faite à une minorité : cela rend la ressource utilisable dans plus de
  situations.
- **Jamais de secret dans le dépôt.** Clé API ElevenLabs, accès à
  l'hébergement, mots de passe des zones protégées, documents sous droits : tous
  exclus par `.gitignore`. L'historique Git ne s'efface pas.
- **Ne jamais attribuer le contenu à une IA.** Le cours est signé par son
  auteur.
- **Anonymat des copies.** Si le cours produit des livrables étudiants, aucun
  nom ni prénom : ni dans le texte, ni dans le nom de fichier, ni dans les
  métadonnées.

---

## 8. Où chercher le détail

| Question | Fichier |
|---|---|
| Créer un cours de bout en bout, avec ses paramètres | `prompts/PROMPT-Cours-parametrable.md` |
| Ajouter une option : anglais, polycopié, podcasts, audio… | `prompts/modules/` (un fichier par option, utilisable seul) |
| Comment fabriquer un cours, pas à pas | `docs/GUIDE.md` |
| Rôle de chaque fichier et de chaque moteur | `docs/ARCHITECTURE.md` |
| Le bilingue en profondeur | `docs/I18N.md` |
| Les pratiques et leurs raisons | `docs/BONNES_PRATIQUES.md` |
| Ce qu'il reste à faire avant de livrer | `docs/CHECKLIST.md` |
| Vérifier que le gabarit lui-même fonctionne | `docs/RECETTE.md` |
| Écrire les capsules audio (Eleven v4) | `prompts/14_capsules_audio.md` |
| Expliquer chaque proposition d'un quiz | `prompts/15_explications_quiz.md` |
| Relire en deux passes, rendre des constats | `prompts/04_relecture_pedagogique.md` |
| Confier un travail à un sous-agent | `prompts/16_consigne_sous_agent.md` |
| Publier, protéger une zone | `deploiement/LISEZMOI.md` |
| Les prompts de production | `prompts/` |
| Les skills et le pipeline | `.claude/skills/README.md` |

---

## 9. Comment travailler ici

- **Vérifier plutôt qu'affirmer.** Ce dépôt fournit des vérificateurs : les
  lancer coûte quelques secondes et évite des heures.
- **Une modification, une vérification.** Un moteur retouché se teste au
  navigateur, pas seulement à la relecture.
- **Dire ce qui a été fait et ce qui ne l'a pas été.** Un travail annoncé
  terminé qui ne l'est pas coûte plus cher qu'un travail annoncé partiel.
- **Les commentaires expliquent le pourquoi**, pas le comment. Le code dit déjà
  ce qu'il fait ; ce qu'il ne dit pas, c'est le piège qu'on a rencontré et la
  raison du choix.
