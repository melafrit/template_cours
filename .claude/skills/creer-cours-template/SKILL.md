---
name: creer-cours-template
description: Orchestre la création d'un cours en ligne complet à partir du template (site statique, hors-ligne, français ou bilingue FR/EN), en suivant le prompt paramétrable de l'auteur. À déclencher quand l'utilisateur veut créer / générer / construire un NOUVEAU cours ou site de cours, ou démarrer un projet de cours. Mots-clés FR (« créer un cours », « générer un cours », « nouveau cours », « site de cours », « concevoir un cours en ligne », « fabriquer un cours »). Keywords EN (« create / build / generate a course », « new course website », « design an online course », « course site from template »). Point d'entrée du pipeline ; renvoie vers les 4 skills domaine (i18n, QCM CBM, glossaire/flashcards/activités, supports imprimables).
---

# Créer un cours à partir du template

Skill **orchestrateur** : point d'entrée pour fabriquer, avec ce dépôt, un **site de cours
complet, pédagogique, hors-ligne et statique** (HTML/CSS/JS vanilla, aucun framework). La
méthode complète (paramètres, règles, amorçage, phases et jalons) est dans
**`prompts/PROMPT-Cours-parametrable.md`**, le tronc commun ; chaque option (bilingue,
polycopié, podcasts NotebookLM, audio, évaluations, TP, Yparéo et Livrables, déploiement,
compléments) a son **module** dans `prompts/modules/`, lu avant sa phase s'il est actif.
Cette skill déroule le tronc et ses modules.

## Quand l'utiliser

Dès que l'utilisateur veut **démarrer un projet de cours** ou **générer un nouveau cours**
depuis ce template. C'est le premier réflexe : on passe par cette skill avant toute autre.

## Les exigences de l'auteur · à appliquer sans qu'il les rappelle

Elles sont détaillées dans `CLAUDE.md` (§ 2). L'essentiel :

- **Questions une à une**, avec l'outil de question à options cliquables
  (AskUserQuestion), jamais une liste dans le texte ; recommandation en premier ;
  **chaque étape finit par une question cliquable** sur la suite.
- **L'avis de deux experts dans chaque question** : un expert du domaine du cours et un
  expert en pédagogie ; le contexte en peu de mots, la pratique du métier, ce qui aide un
  débutant, les conséquences de chaque proposition ; la recommandation se justifie par
  l'un et par l'autre, et l'essentiel tient dans la question cliquable.
- **Commits** au seul nom de **Mohamed Amine EL AFRIT `<elafrit.mohamed@gmail.com>`**,
  **jamais** de trailer `Co-Authored-By` ni de mention d'un outil ou d'une IA ; `git add`
  par chemins explicites ; **demander avant de commiter et pousser**, puis avant de
  **mettre en ligne**.
- **Secrets** (`outils/elevenlabs.json`, `deploiement/config.json`, `docs/acces.json`,
  `docs/acces-zones.json`) : jamais ouverts, affichés ni demandés ; recopiés tels quels
  du template vers le cours par `nouveau_cours.py`.
- **Ne rien inventer**, citer, signaler les lacunes ; ne jamais reproduire le texte ni les
  figures d'un ouvrage ; aucune date fixe dans le contenu ; rien ne souffle une réponse.
- **Quiz** : chaque proposition expliquée, deux à quatre renvois « Pour approfondir »
  (`prompts/15_explications_quiz.md`). **Schémas** expliqués élément par élément.
  **Liens externes** dans un nouvel onglet, vérifiés avant ajout.
- **Audio** : Eleven v4, accent parisien marqué, ton pédagogique et posé, **témoin
  d'abord** (`prompts/14_capsules_audio.md`).
- **Le gabarit se modifie dans sa propre session** : un cours ne le modifie ni ne le
  commite jamais ; ce qu'il lui reporte part dans un prompt de report (`docs/prompts/`),
  que la session du cours remet elle-même à la session du gabarit liée à la sienne, ou
  en crée une ; l'auteur ne le colle que si l'outil ne permet pas de le remettre.
- **Le prompt de reprise** (`docs/prompts/01-Prompt-de-reprise.md`) se tient à jour ; la
  session qui s'arrête crée la suivante, lui transmet ce prompt et dit ce qu'elle a transmis.
- **La lecture adverse, en deux passes** : en expert du domaine, pour des informations
  justes et à jour, puis en étudiant débutant, pour tout comprendre à la première lecture ;
  par des relecteurs qui n'ont pas écrit les passages, dont les constats vont à l'auteur
  avant toute correction (`prompts/04_relecture_pedagogique.md`,
  `prompts/16_consigne_sous_agent.md`, `outils/verifier_constats.py`).

## Déroulé

### 1. Les paramètres · Phase 1

Lire le bloc de paramètres fourni (section 3 du prompt paramétrable). Pour chaque
paramètre vide qui ne se déduit pas des sources, **une question à la fois**. Récapituler
ce qui est fourni, déduit et encore ouvert. **STOP.**

### 2. Les sources et la conception · Phase 2

- **Les documents de référence** : ceux que l'auteur fournit (un dossier préparé, comme
  `Doc_Reference/`, ou le `sources/` d'un cours déjà créé). Ils ne sont jamais versionnés
  (droit d'auteur) ; `sources/bibliographie.md`, lui, l'est et se complète au fil de l'eau.
- **Lire tous les documents AVANT** la moindre question de fond.
- Conduire le cadrage comme `prompts/01_cadrage_maitre.md` le prescrit : analyse
  documentaire, questions une à une, **langues tranchées tôt** (une à trois ; chaque
  jumelle double la rédaction et l'audio de sa page), activités adaptées au sujet.
- Proposer la conception (section « Concevoir le cours » du prompt paramétrable), présenter
  un récapitulatif et attendre un « oui » clair. **STOP.**

### 3. L'amorçage mécanique (Phase 3)

```
cp cours.exemple.json cours.json      # Claude le remplit d'après les paramètres
python3 nouveau_cours.py --essai      # montré à l'auteur
python3 nouveau_cours.py              # crée le cours dans un dossier à part
```

Le script met en place l'arborescence, la charte, la navigation, les squelettes de
chapitres, les outils et le déployeur ; il écrit `CLAUDE.md` et
`deploiement/destination.json` ; il recopie en local les secrets communs. Il ne rédige
**aucun** contenu.

Vérifier dans sa sortie : secrets « copiés en local, ignorés par Git », destination au nom
du cours, chapitre vitrine conservé (`site/chapitres/_modele.html`). Puis initialiser le
dépôt Git du cours (privé), et le journal : `docs/01-Decisions-de-conception.md`,
`docs/02-Etat-d-avancement.md`, avec le prompt de reprise que le script a créé à remplir.

### 4. La production · Phases 3 à 15

Suivre les phases du prompt paramétrable, avec leurs jalons : référentiel du cas,
squelette, chapitres (STOP après le premier, chacun relu en deux passes), TP et correction
protégée, évaluations expliquées, puis la lecture adverse de l'ensemble (STOP, ses
constats à l'auteur, ses corrections avant l'audio), compléments et illustrations, audio
(fiches écrites pendant les figures, témoin, STOP, série ; chaque piste après la figure de
sa section), langues jumelles, polycopié (le livret de la langue racine dès l'arrêt du
contenu, pendant l'audio ; celui d'une jumelle après sa traduction), podcasts, Yparéo et
Livrables, déploiement, documentation de reprise.

> Détail des phases ↔ fichiers `prompts/` : voir `references/workflow.md`.

## Conventions imposées par le template

- **Langues** : le site miroir, chaque page dans une seule langue et ses jumelles sous `en/`
  et `ar/`, écrites une fois la racine stable (module 01) ; libellés des moteurs via `T()`
  (`ui-labels.js`), contenu des composants dans `TEXTES`. Les blocs `data-tr` restent ceux
  des cours qui les ont déjà. → `docs/I18N.md` et skill **`cours-bilingue-i18n`**.
- **Hors-ligne & statique** : HTML/CSS/JS vanilla ; tout fonctionne sans serveur. →
  `docs/ARCHITECTURE.md` §5.
- **Copier depuis `_modele.html`** plutôt qu'écrire de mémoire. **Ordre d'inclusion des
  scripts** strict. → `references/arborescence.md`.
- **Vérifier** : `outils/verifier_i18n.py`, `verifier_contraste.py`, `verifier_liens.py`
  (renvois compris), et le navigateur (clair, sombre, 1280 et 375 px, console vide).
- **Publier** : `deploiement/deployer.py --essai` d'abord ; la destination vient de
  `destination.json` ; le garde-fou refuse le dossier d'un autre cours.

Skills domaine à mobiliser selon la tâche :

- **`cours-bilingue-i18n`** : conventions des langues (blocs `data-tr` des cours qui les ont, TPLI18N, formes de données).
- **`cours-qcm-cbm`** : banque QCM à notation CBM (`questions.js` + `corrections.js`).
- **`cours-glossaire-flashcards-activites`** : glossaire, flashcards, activités.
- **`cours-supports-imprimables`** : polycopiés et QCM papier.

Docs de référence du dépôt : `CLAUDE.md`, `prompts/PROMPT-Cours-parametrable.md` et
`prompts/modules/`, `docs/ARCHITECTURE.md`, `docs/I18N.md`, `docs/GUIDE.md`, `docs/CHECKLIST.md`,
`deploiement/LISEZMOI.md` et `prompts/00_README_prompts.md`.

## Fichiers de référence joints

- `references/workflow.md` : les phases mappées aux fichiers `prompts/` réels + tableau des
  placeholders communs.
- `references/arborescence.md` : carte condensée de `site/`, ordre d'inclusion des
  scripts, recettes rapides (chapitre, QCM, glossaire, activité).

> Template de site de cours · **Mohamed Amine EL AFRIT** · code MIT, contenu & prompts CC BY 4.0.
