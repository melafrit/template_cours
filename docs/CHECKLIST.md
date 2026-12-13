# Checklist de production d'un cours

**Quand l'utiliser :** tout au long de la fabrication d'un cours avec ce template, de la première réunion de cadrage jusqu'à la mise en ligne. Cochez chaque case au fur et à mesure pour ne rien oublier. Chaque phase doit être validée avant de passer à la suivante.

> Conseils d'usage
> - Travaillez **phase par phase** : ne commencez pas à rédiger les chapitres tant que le cadrage et le plan ne sont pas validés.
> - Les cases marquées **🔴 bloquant** ne doivent jamais être livrées non cochées : elles conditionnent la qualité pédagogique ou la conformité juridique.
> - Dupliquez ce fichier dans le dossier de votre cours (ex. `cours-xyz/CHECKLIST.md`) et gardez-le sous Git pour suivre l'avancement.
> - Les placeholders communs du template sont rappelés en bas de page.

---

## Phase 1 · Cadrage validé

- [ ] Sujet du cours défini et formulé en une phrase claire : `{{SUJET_DU_COURS}}` 🔴
- [ ] Public cible identifié (profil, prérequis, attentes) : `{{PUBLIC_CIBLE}}`
- [ ] Niveau visé précisé (débutant / intermédiaire / avancé) : `{{NIVEAU}}`
- [ ] Durée totale et volume horaire estimés : `{{DUREE}}`
- [ ] Langue(s) décidée(s) : français seul **ou** français + anglais (`{{LANGUES}}`) 🔴
- [ ] Nombre de chapitres arrêté : `{{NB_CHAPITRES}}`
- [ ] Fil rouge (scénario continu de l'atelier) choisi et résumé : `{{FIL_ROUGE}}`
- [ ] Documents de référence rassemblés, lisibles et fiables : `{{DOCUMENTS_DE_REFERENCE}}` 🔴
- [ ] Auteur et licence(s) fixés (code MIT / contenu CC BY 4.0) : `{{AUTEUR}}`, `{{LICENCE}}`
- [ ] Contraintes recensées (techniques, légales, de marque, de temps) : `{{CONTRAINTES}}`
- [ ] Objectifs pédagogiques généraux rédigés (verbes d'action mesurables)
- [ ] **Exigence d'exactitude posée** : Claude doit analyser en détail les documents AVANT de produire, ne rien inventer, citer ses sources 🔴
- [ ] **Interdits du cours** listés dans la fiche de cadrage (sujet du TP, exemples à éviter) et contrôlés par les générateurs
- [ ] Cours créé par `nouveau_cours.py` dans un dossier à part ; sa sortie annonce les **secrets copiés en local, ignorés par Git** 🔴
- [ ] `deploiement/destination.json` au nom du cours, répertoire distant **propre au cours** 🔴
- [ ] Dépôt Git privé ; commits au nom de l'auteur, **sans** ligne `Co-Authored-By` 🔴

> ✅ **Jalon :** le cadrage est figé par écrit et relu. On ne passe au plan qu'une fois ce jalon validé.

---

## Phase 2 · Plan du cours

- [ ] Plan détaillé chapitre par chapitre généré à partir des documents de référence
- [ ] Progression pédagogique vérifiée (du simple au complexe, prérequis respectés)
- [ ] Objectifs spécifiques par chapitre formulés
- [ ] Accroche motivante prévue pour chaque chapitre
- [ ] Sections de chaque chapitre listées (elles alimenteront le sous-menu pliable de la navigation)
- [ ] Répartition des contenus médias par chapitre planifiée (podcast / slides / infographie)
- [ ] Emplacement des activités interactives décidé selon le sujet
- [ ] Couverture vérifiée : tous les objectifs du cadrage sont traités, aucun trou, aucun doublon
- [ ] Plan validé avec le commanditaire / l'équipe pédagogique 🔴

> ✅ **Jalon :** plan figé. Toute modification ultérieure du plan implique de revalider la couverture des objectifs.

---

## Phase 3 · Rédaction des chapitres

Pour **chaque** chapitre :

- [ ] Contenu rédigé à partir des seules sources de référence (rien d'inventé) 🔴
- [ ] Sources citées / traçables dans le texte ou en note
- [ ] Accroche motivante en ouverture
- [ ] Objectifs d'apprentissage affichés en début de chapitre
- [ ] Exemples concrets et cas pratiques intégrés
- [ ] Encadré « À retenir » en fin de section/chapitre
- [ ] Ton clair, direct, qui motive l'étudiant
- [ ] Ancres de sections en place (cohérentes avec le sous-menu de navigation)
- [ ] Chapitre relu en deux passes (`prompts/04_relecture_pedagogique.md`) : en expert du domaine (exactitude, sources, cohérence avec les autres chapitres), puis en étudiant débutant (clarté à la première lecture) ; orthographe et grammaire comprises 🔴
- [ ] Longueur et densité homogènes d'un chapitre à l'autre
- [ ] Chaque schéma a son **explication élément par élément**, pour un débutant 🔴
- [ ] Chaque point de contrôle explique **chaque proposition** et donne deux à quatre renvois « Pour approfondir » 🔴
- [ ] Aucune date fixe ; aucun texte ni figure recopié d'un ouvrage ; rien du sujet du TP
- [ ] Liens externes dans un nouvel onglet (`rel="noopener noreferrer"`), adresses ouvertes avant ajout
- [ ] Typographie : espaces insécables avant `: ; ? !` et dans `« »`
- [ ] L'accueil rédigé : la pastille, le titre (son mot coloré entre `<em>`), l'accroche, les quatre cartes, une phrase par section ; ses boutons déclarés dans `outils/accueil.py` ; ses capsules dans leur fiche

> ✅ **Jalon :** tous les chapitres rédigés ET relus. La relecture est bloquante : pas de chapitre « brouillon » en production.

---

## Phase 4 · Glossaire et info-bulles

- [ ] Glossaire bilingue constitué (terme + définition + exemple, FR/EN)
- [ ] Termes définis sans circularité, alignés sur les sources de référence
- [ ] Auto-surlignage des termes vérifié dans le texte des chapitres
- [ ] Info-bulles au survol testées (affichage, contenu FR/EN, lien vers la page glossaire)
- [ ] Faux positifs gênants (sigles, mots courants surlignés à tort) corrigés
- [ ] Cohérence terme ↔ usage : chaque terme du glossaire apparaît bien au moins une fois dans les chapitres

---

## Phase 5 · QCM d'évaluation (CBM)

- [ ] Banque de questions rédigée, à réponse **unique**
- [ ] Notation CBM en place : certitude Élevée +3/−3, Moyenne +2/−2, Faible +1/0
- [ ] Calcul de la note vérifié : `note/20 = score_brut ÷ (3 × nb_questions) × 20`
- [ ] **Positions des bonnes réponses équilibrées** (ex. ~25 %/25 %/25 %/25 %) 🔴
- [ ] **Distracteurs débiaisés** : la bonne réponse n'est jamais systématiquement la plus longue 🔴
- [ ] Difficulté indiquée à titre **indicatif** seulement
- [ ] Modes **Examen** et **Entraînement** testés
- [ ] Export CSV signé en **SHA-256** vérifié (intégrité, fonctionne hors-ligne) 🔴
- [ ] Page de **Correction** testée (dépôt d'un CSV → résultat correct)
- [ ] **Tableau de bord** testé (agrégation de plusieurs CSV)
- [ ] Aucune réponse fausse présentée comme vraie ; corrigé relu 🔴
- [ ] Réponses fondées sur les documents de référence (rien d'inventé)
- [ ] Chaque question explique pourquoi la bonne réponse est juste **et pourquoi chacune des autres ne l'est pas**, avec des renvois vers l'endroit exact du cours (`prompts/15_explications_quiz.md`) 🔴

> ✅ **Jalon :** équilibrage des positions, débiaisage des distracteurs et exactitude du corrigé contrôlés explicitement.

---

## Phase 6 · Flashcards de révision

- [ ] Jeu de flashcards recto/verso par chapitre
- [ ] Bascule « su / à revoir » fonctionnelle
- [ ] Persistance `localStorage` testée (l'état survit au rechargement)
- [ ] Contenu cohérent avec les chapitres et le glossaire

---

## Phase 7 · Activités interactives

- [ ] Patron(s) choisi(s) **selon le sujet** parmi : assistant de décision pas à pas, quiz-classificateur à feedback, calculateur/simulateur, checklist à score, fiches-résumés
- [ ] Logique métier de l'activité vérifiée (résultats justes, cas limites gérés)
- [ ] Feedback pédagogique clair à chaque étape
- [ ] Activité bilingue si `{{LANGUES}}` = FR + EN
- [ ] Activité reliée aux objectifs du chapitre concerné

---

## Phase 8 · Atelier « fil rouge »

- [ ] Scénario continu (`{{FIL_ROUGE}}`) décliné sur l'ensemble des chapitres
- [ ] Livrables attendus définis à chaque étape
- [ ] Templates fournis : les XLSX téléchargeables, les DOCX remis hors du site, jamais en ligne
- [ ] Corrigé formateur rédigé
- [ ] Cohérence narrative et de difficulté vérifiée d'un bout à l'autre

---

## Phase 9 · Polycopiés de synthèse

- [ ] Polycopié par chapitre généré en **DOCX** (python-docx), dans `tools/out/`, jamais publié
- [ ] Polycopié par chapitre généré en **PDF** (fpdf2)
- [ ] Mise en page relue (titres, listes, tableaux, sauts de page)
- [ ] Contenu fidèle aux chapitres (pas de divergence)
- [ ] Mentions d'auteur et de licence présentes dans les documents
- [ ] Propriétés des documents signées par l'auteur (auteur, dernier modificateur,
      description), aucune ne nomme un outil de fabrication (`outils/proprietes_documents.py`)

---

## Phase 9 bis · Le polycopié (bloc `livret`, module 02)

- [ ] Fiche du livret remplie : `outils/livret.py` (présentation de l'auteur **validée
      par lui**, pied de couverture, catégorie, année)
- [ ] **Témoin** généré (`python3 outils/generer_polycopie.py --temoin`) et **validé par
      l'auteur** avant le livret complet 🔴
- [ ] Livret de la langue racine commencé dès l'arrêt du contenu (lecture adverse corrigée,
      figures en place), pendant l'enregistrement des pistes ; celui d'une jumelle après
      sa traduction
- [ ] Livret français, puis anglais si le cours est bilingue : 0 anomalie aux contrôles
      (adresses et ancres des QR codes, règles du livret, champs, QR codes relus et
      cliquables) ; aucun schéma ni aucune image signalés absents
- [ ] Chaque page du PDF relue à l'œil (`--apercus`) : marge, QR codes, mini-sommaires,
      encadrés, schémas nets
- [ ] Publié : `python3 outils/publier_polycopie.py [--anglais]` ; `--essai` n'a plus
      rien à publier
- [ ] Page « 📘 Polycopié » vérifiée au navigateur : couverture, téléchargement, format,
      auteur ; à 1280 et 375 px, en clair et en sombre
- [ ] Le Word du livret complet versionné ; `Polycopie/temoin/`, les PDF de travail et
      `Polycopie/_cache/` ignorés

---

## Phase 10 · QCM papier imprimable (DOCX)

- [ ] Page de garde présente
- [ ] Consignes claires
- [ ] Barème CBM expliqué **avec exemples**
- [ ] Questions en **2 colonnes**
- [ ] Grille de réponses fournie
- [ ] Corrigé formateur joint
- [ ] Cohérence avec la banque de questions du QCM en ligne vérifiée
- [ ] Rendu d'impression testé (pas de question coupée entre deux pages)
- [ ] Propriétés du document signées par l'auteur, sans nom d'outil de fabrication

---

## Phase 11 · Médias et intégration NotebookLM

- [ ] Fiche de cours (DOCX) préparée pour NotebookLM
- [ ] Prompts de génération prêts (infographie / slides / podcast par chapitre)
- [ ] **Podcast** déposé par chapitre et lu dans le lecteur audio personnalisé (lecture, ±10 s, mini-lecteur flottant, pop-out, téléchargement) 🔴
- [ ] **Série de podcasts** (bloc `podcasts`, module 03) : épisodes déclarés dans
      `outils/podcasts.py`, bruts et diaporamas déposés dans `Podcasts/<langue>/`,
      publiés par `python3 outils/generer_podcasts.py` ; page Podcasts et encadrés à
      jour, visionneuse testée (×, Échap, flèches)
- [ ] **Slides PDF** déposées et affichées en popup plein écran
- [ ] **Infographie** déposée et zoomable en lightbox
- [ ] Médias nommés/rangés selon la convention du template (chemins corrects)
- [ ] Médias vérifiés pour exactitude (cohérents avec le contenu, rien d'inventé)

---

## Phase 11 bis · Les vérificateurs

- [ ] `python3 outils/verifier_i18n.py` passe : clés appariées, blocs `data-tr`
      équilibrés, titres cohérents entre le menu et les pages
- [ ] `python3 outils/verifier_contraste.py` passe : palettes lisibles en clair
      **et** en sombre
- [ ] `python3 outils/verifier_liens.py` finit sur « Aucun lien mort », renvois
      « Pour approfondir » compris (fichier et ancre)
- [ ] `python3 outils/verifier_interdits.py` ne trouve aucun interdit hors de sa
      place : sujet du TP, chiffres d'une épreuve (`outils/interdits.py`)
- [ ] `python3 outils/verifier_tirets.py` ne trouve ni tiret cadratin ni numérotation
      à zéro dans ce qui se publie (pages, scripts, libellés) ; les autres marques se
      relisent
- [ ] `python3 outils/generer_fragments.py --essai` n'a rien à faire : chaque
      chiffre des pages suit le référentiel (`outils/referentiel.py`), aucune
      valeur ne manque
- [ ] `python3 outils/seances.py` et `python3 outils/sessions.py` finissent sans
      écart : le programme est cohérent, et les dates des sessions le couvrent
- [ ] `python3 outils/glossaire_emplois.py --essai` dit « à jour » : la liste
      « Où en parle-t-on ? » du glossaire suit les pages
- [ ] Avec la série de podcasts : `python3 outils/podcasts.py` finit sur
      « 0 défaut(s) » (chaque épisode complet, chaque encadré à sa place)
- [ ] En site miroir : `python3 outils/verifier_parite.py` finit sur « 0 écart(s) »,
      et `generer_langues.py --essai`, `liens_langues.py --essai`,
      `hreflang.py --essai` n'ont rien à faire
- [ ] Le site tourne : `python3 demarrer.py`, sans erreur en console
- [ ] Aucun média référencé n'est manquant (les composants affichent leur état,
      ce qui est différent d'un lien mort)
- [ ] Le bouton des langues mène à la jumelle de chaque page, au même endroit ;
      chaque jumelle est entière dans sa langue (contenu, barre d'étapes, capsule
      audio, schéma, polycopié). En modèle `data-tr`, la bascule 🌐 traduit tout,
      puis revient

> ⚠️ Si un changement JavaScript ne semble pas prendre, **changez de port**
> plutôt que de recharger : certains navigateurs gardent le script en cache
> malgré l'en-tête `no-store` du lanceur.

---

## Phase 11 ter · Capsules audio (Eleven v4)

- [ ] Fiches de production au format exact (`prompts/14_capsules_audio.md`) : nom de fichier, script balisé, transcription
- [ ] Aucune piste enregistrée avant la lecture adverse et ses corrections, ni avant la figure de sa section : une piste décrit sa section telle qu'elle sera publiée 🔴
- [ ] Ton pédagogique, académique, professionnel et motivant ; « speaking slowly » pour les capsules explicatives
- [ ] `python3 outils/verifier_elevenlabs.py` : clé, voix, Eleven v4 disponible, quota suffisant
- [ ] Pistes de la démarche selon la couverture retenue (début de chaque section, de chaque partie du TP et de ses sections d'introduction, une par modèle), de 45 s à 3 min, au-delà de 2 min seulement si nécessaire
- [ ] **Témoin** généré (`--temoin`) et **écouté par l'auteur** sur la page avant toute série, en plusieurs versions quand un réglage reste à trancher (accent, pauses) 🔴
- [ ] Sortie du générateur : modèle `eleven_v4`, accent « strong Parisian French accent » sur les pistes françaises
- [ ] Aucune prise en quarantaine laissée sans décision ; transcriptions synchronisées ; playlist régénérée

---

## Phase 12 · Accessibilité

- [ ] Panneau de réglages présent et **persistant**
- [ ] Taille du texte ajustable (A+ / A−)
- [ ] Police « lecture adaptée » (Atkinson Hyperlegible) activable pour la dyslexie
- [ ] Lien « aller au contenu » fonctionnel
- [ ] `prefers-reduced-motion` respecté
- [ ] Contrastes de couleurs suffisants (thème via variables CSS)
- [ ] Navigation au clavier possible (focus visible, ordre logique)
- [ ] Alternatives textuelles pour images et infographies

---

## Phase 13 · Responsive et compatibilité

- [ ] Affichage testé sur mobile, tablette et bureau
- [ ] Navigation latérale et sous-menu pliable utilisables sur petit écran
- [ ] Lecteur audio, popups slides et lightbox utilisables au tactile
- [ ] **Fonctionnement hors-ligne** vérifié (aucune dépendance réseau bloquante) 🔴
- [ ] Testé sur au moins deux navigateurs récents
- [ ] Aucune erreur en console (JavaScript vanilla, pas de framework)

---

## Phase 14 · Cohérence bilingue (si FR + EN)

- [ ] Bascule de langue 🌐 fonctionnelle sur **toutes** les pages 🔴
- [ ] Blocs FR/EN présents et appariés partout (pages, navigation, QCM, ateliers, glossaire)
- [ ] Attribut `data-lang` sur `<html>` pilote bien l'affichage
- [ ] Dictionnaire i18n complet pour l'UI générée en JS (aucune chaîne oubliée)
- [ ] Aucun mélange de langues à l'écran dans une langue donnée
- [ ] Parité de contenu FR ↔ EN (rien n'est traduit à moitié ni manquant)

---

## Phase 15 · Licences et attribution

- [ ] Licence du **code** = MIT, fichier `LICENSE` présent 🔴
- [ ] Licence du **contenu et des prompts** = CC BY 4.0, mention présente 🔴
- [ ] Attribution à l'auteur (`{{AUTEUR}}`) visible (pied de page et/ou page dédiée)
- [ ] Sources tierces créditées (textes, images, polices) ; droits d'usage vérifiés
- [ ] Chaque police de `site/assets/fonts/` accompagnée de sa licence (`licences/`), toute police ajoutée comprise
- [ ] Mentions de licence reportées dans les exports (DOCX/PDF) le cas échéant

---

## Phase 15 bis · L'école (module 07)

Pour un cours donné dans une école qui tient ses séances dans Yparéo et recueille les
livrables dans l'application Livrables (`docs/GUIDE.md`, section 3 ter).

- [ ] `python3 outils/seances.py` finit sur « cohérent » : chaque chapitre placé une
      fois, chaque échéance après sa séance, chaque grille au total de sa note maximale
- [ ] Aucune date dans le contenu : les dates réelles ne sont que dans
      `outils/sessions.py`, et `python3 outils/sessions.py` finit sur « cohérentes » 🔴
- [ ] La session d'exemple du modèle est remplacée : promotion et matière écrites
      exactement comme dans l'application, la promotion au format « Année › Promotion »
- [ ] Le programme et les échéances de l'accueil suivent `seances.py`
      (`python3 outils/generer_fragments.py --essai` n'a rien à faire)
- [ ] Le cahier de texte est produit, relu et commité
      (`python3 outils/generer_cahier_de_texte.py`) ; la version avec identifiants ne
      quitte pas le poste 🔴
- [ ] Un classeur Livrables par promotion
      (`python3 outils/generer_classeur_livrables.py --session <nom>`), produit sans
      écart, son fichier de réglages relu, et les deux commités
- [ ] L'auteur a importé chaque classeur et relu l'aperçu (des créations au premier
      import, des mises à jour ensuite), puis fait les réglages à la main
- [ ] Les épreuves de chaque filière (`FILIERES`) : adresse ouverte avant d'être
      ajoutée, pastille et bouton vérifiés au navigateur, avec et sans filière choisie

---

## Phase 16 · Relecture finale et déploiement

- [ ] Lecture adverse de l'ensemble faite à sa place, après les évaluations et avant l'enregistrement des pistes (phase 7 du prompt paramétrable) : deux passes, expert du domaine puis étudiant débutant, par des relecteurs qui n'en ont rien écrit ; constats relus par `outils/verifier_constats.py`, tranchés par l'auteur, corrections faites 🔴
- [ ] Relecture globale de bout en bout (parcours étudiant complet)
- [ ] Tous les liens internes et ancres testés (aucun lien mort)
- [ ] Tous les téléchargements testés (podcasts, slides, polycopiés, templates, CSV)
- [ ] Pieds de page propres et cohérents sur toutes les pages
- [ ] Métadonnées de page renseignées (titre, description, langue)
- [ ] Versionné et committé sous Git, **après accord de l'auteur**
- [ ] `python3 deploiement/deployer.py --essai` : destination attendue, **garde-fou passé**, aucun fichier hors de `site/` 🔴
- [ ] Aucun fichier Word en ligne : `verifier_liens.py` ne signale aucun lien vers un `.docx`, et `python3 deploiement/deployer.py --essai --purge` n'en trouve aucun à supprimer 🔴
- [ ] Zones protégées (correction…) : `proteger_zones.py` lancé **avant** le premier envoi de leur contenu ; elles répondent 401 sans identifiants 🔴
- [ ] Déployé, **après un second accord de l'auteur**, et URL de production vérifiée 🔴
- [ ] Vérification post-déploiement : site accessible, médias chargés, bascule de langue OK
- [ ] Checklist archivée avec le cours comme preuve de qualité
- [ ] Prompt de reprise à jour (`docs/prompts/01-Prompt-de-reprise.md`) : état exact,
      première action

> ✅ **Jalon final :** parcours étudiant complet rejoué sur l'environnement de production, sans erreur bloquante.

---

### Placeholders communs rappelés

`{{SUJET_DU_COURS}}` · `{{PUBLIC_CIBLE}}` · `{{NIVEAU}}` · `{{DUREE}}` · `{{LANGUES}}` · `{{DOCUMENTS_DE_REFERENCE}}` · `{{FIL_ROUGE}}` · `{{NB_CHAPITRES}}` · `{{AUTEUR}}` · `{{LICENCE}}` · `{{CONTRAINTES}}`

---

*Template de site de cours · Code sous licence MIT, contenu et prompts sous licence CC BY 4.0. Auteur : Mohamed EL AFRIT.*
