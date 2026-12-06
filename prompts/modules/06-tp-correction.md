# Module 06 · Le TP et sa correction protégée

> **Quand l'activer.** Quand le cours fait produire un travail guidé dont les réponses ne
> doivent pas circuler : un TP pas à pas, un projet, une étude.
>
> **Paramètres.** `modules.tp` : `actif`, `sujet` ; les zones protégées se déclarent dans
> `modules.deploiement.zones_protegees`. Le prompt de lancement peut trancher en prose le
> mode de travail, la notation, l'outil du TP et son installation par chacun, et la
> rubrique « Modèles de document ».
>
> **Place.** Phase 6 du tronc, après les contenus : le cours enseigne la méthode, le TP
> l'applique à un autre objet.
>
> **Seul.** Sur un cours qui existe déjà, donnez ce fichier à Claude dans le dossier du
> cours : il commence par la section 7.

---

## 1. Ce que le module produit

- **La page du TP** : l'énoncé, les étapes, ce qui est attendu, les modèles à remplir.
- **La correction**, derrière un mot de passe : `site/correction/` pour les étudiants (quand
  l'auteur la leur ouvre), `site/correction/formateur/` pour le formateur (barème, grilles,
  corrigé commenté), avec ses capsules si le module audio est actif.
- [si le prompt de lancement la demande] **La rubrique « Modèles de document »** : une page
  du menu qui liste chaque modèle de document que le cours fait remplir, avec son usage et
  des liens vers les endroits du cours et du TP qui en parlent. Les modèles Word et Excel
  du TP s'y téléchargent, vierges. La page les présente comme semblables aux documents
  professionnels utilisés en entreprise, tirés de l'expérience de l'auteur et adaptés pour
  des raisons pédagogiques, jamais comme produits par un script (`CLAUDE.md`, § 2,
  « Le contenu ») ; avec le module audio, une piste par modèle, juste avant son bouton.

---

## 2. Le modèle

- **Le gabarit** : les zones protégées du déployeur (`deploiement/proteger_zones.py`), les
  comptes dans `docs/acces-zones.json` (secret ; modèle : `docs/acces-zones.exemple.json`),
  les interdits du cours (`outils/interdits.py`) et leur contrôle
  (`outils/verifier_interdits.py`).
- **Le cours d'architecture logicielle** (lecture seule) : la correction du TP et ses
  capsules, l'espace formateur, le contrôle des chiffres du TP (`outils/verifier_tp.py`),
  dont `verifier_interdits.py` est la version générique.
- **Le cours EADL** (lecture seule) : un projet au lieu d'un TP, trois zones protégées par
  langue, un site entièrement protégé.
- **Un cours de référence qui a la rubrique « Modèles de document »** (le prompt de
  lancement le nomme parmi les cours de référence ; lecture seule) : la page
  `site/modeles.html`, les modèles du TP générés sans réponse d'après le référentiel
  (`outils/generer_modeles.py`), leur envoi par le déployeur (`MODELES_PUBLIES`) et leur
  contrôle par `verifier_liens.py`. Le gabarit ne les a pas encore : ils se reprennent de
  ce cours, chaque reprise en décision Dnn.

---

## 3. Les décisions à faire valider

Une question à la fois. Ce que le prompt de lancement a déjà tranché ne se redemande pas :
chaque point en devient une décision Dnn.

- **Le sujet du TP** (`modules.tp.sujet`) : un autre objet que l'exemple du cours, pour que
  le cours n'en souffle rien.
- **Le mode de travail** (individuel, en groupe, ou celui de l'épreuve, lu dans le
  règlement des examens) et **la notation** (le dossier et le QCM, avec leurs poids).
- **L'outil du TP**, quand le TP en demande un, et son installation (par chaque étudiant
  sur son propre poste, ou non). Présente-le d'office : installation, prise en main,
  hébergement possible pour une démonstration.
- **Les zones** : correction étudiante, espace formateur, et qui reçoit quels identifiants.
- **Le moment où la correction s'ouvre** aux étudiants.

---

## 4. La méthode

1. **Les interdits** : le sujet du TP, ses chiffres et ses mots n'apparaissent que sur les
   pages du TP et dans la correction. Ils entrent dans `outils/interdits.py` (mots,
   nombres, cherchés aussi en toutes lettres pour les scripts audio, et motifs), avec, dans
   `PERMIS`, la page du TP et le dossier de la correction ; `outils/verifier_interdits.py`
   les cherche partout ailleurs.
2. **La page du TP** : énoncé, parties et étapes numérotées à partir de 1 (titres,
   ancres, noms des modèles et des pistes), attendus, modèles adaptés au cas. Avec le
   module audio, une piste au début de chaque partie et de chaque section d'introduction
   (`prompts/14_capsules_audio.md`). Chaque partie annonce un temps conseillé, accordé au
   temps d'atelier que le programme déclare par séance (`temps_atelier`, dans
   `outils/seances.py`, qui signale un jour plus chargé que ses séances, module 07).
   Chaque chemin de menu de l'outil du TP se vérifie sur la version installée (à l'écran,
   ou dans son code et sa traduction, en le disant) et nomme l'étape où l'on se perd (une
   rubrique repliée à l'ouverture, un bouton qui change de nom). Ces chemins vont dans le
   journal des essais de l'outil, tenu dans `docs/` dès le premier essai : la version et la
   date, le chemin vu, l'étape où l'on se perd.
3. **La correction** : réponses, corrigé commenté, barème adossé à la grille officielle.
   Chaque valeur qu'elle tire d'une grille ou d'un barème du cours (une cote, un niveau, une
   note) se justifie par le libellé qu'elle applique, et un exemple commenté suit à la
   lettre la forme que le cours enseigne (pour un risque, la cause, l'événement et la
   conséquence). Quand l'énoncé ou un modèle gagne une colonne ou un bloc, la correction le
   reçoit dans la même passe ; une colonne du modèle que la correction n'a pas se retire du
   modèle ou s'ajoute à la correction, au choix de l'auteur.
4. **La protection d'abord** : `deploiement/proteger_zones.py` pose la protection en ligne
   **avant** le premier envoi de la correction ; le déployeur retient les fichiers d'une
   zone tant qu'elle n'est pas protégée.
5. **Les modèles à télécharger**, quand la rubrique « Modèles de document » est demandée :
   les modèles Word et Excel du TP se génèrent vierges, sans réponse ni formule qui calcule
   un résultat, et sans champ Nom ni Prénom (anonymat des copies, `CLAUDE.md`, § 7). Leur
   mise en ligne est une exception à la règle « Aucun fichier Word en ligne » de
   `CLAUDE.md`, que l'auteur a faite le 5 décembre 2026 : elle s'écrit dans le `CLAUDE.md`
   du cours, § 2, « La publication », avec le seul dossier qu'elle couvre
   (`site/atelier/modeles/`), et le déployeur comme `verifier_liens.py` la connaissent.
   Chaque modèle est signé par l'auteur (`CLAUDE.md`, § 2, « Le contenu ») : sa page de
   garde (Word) ou sa feuille « Lisez-moi » (Excel) et ses propriétés (auteur, dernier
   modificateur, description) portent son nom, sous la forme du pied de page du site.
   Aucune propriété ne nomme un outil de fabrication : `outils/proprietes_documents.py`
   les signe (`signer()` avant l'enregistrement, `assainir()` après) et refuse le fichier
   qui en nommerait un ; `python3 outils/proprietes_documents.py` relit les modèles écrits.
   Toute donnée chiffrée d'un modèle Excel s'écrit comme un nombre, son unité dans une
   colonne « Unité » après le libellé, un poids au format pourcentage : une cellule qui mêle
   un chiffre et son unité est du texte, où une formule rend #VALEUR! et où SOMMEPROD rend 0
   sans prévenir. Un modèle a au moins la place de la réponse de référence, et ne reprend
   pas le préfixe d'un autre document du dossier (« R1 », déjà pris par les règles d'un
   autre document).
6. **Les installations** de l'outil du TP : quand rien n'est demandé avant le Jour 1, elles
   se font en séance, au début du TP, avec le temps qu'elles prennent dans le programme.
   La page du TP en donne la procédure pas à pas, et l'auteur est prévenu du risque d'un
   téléchargement collectif sur le réseau de la salle.

---

## 5. Les pièges connus

- **Un exemple de méthode qui ressemble au sujet du TP** souffle la réponse : il porte sur
  un cas neutre.
- **Un QR code, un renvoi ou une capsule publique vers la correction** l'ouvrent à tous :
  aucun ne doit y mener depuis les pages publiques ou le livret.
- **Claude ne s'authentifie jamais sur le site en ligne** : la protection se vérifie par un
  401 sans identifiant ; l'auteur teste l'accès dans son navigateur.
- **Les fichiers d'accès** (`docs/acces-zones.json`) ne se lisent jamais : les scripts s'en
  servent.
- **Des modèles Word que le dépôt attend, et que la règle interdit en ligne.** L'application
  Livrables attend des fichiers Word et Excel, alors que `CLAUDE.md` interdit tout fichier
  Word en ligne : sans l'exception des modèles du TP (section 4), les étudiants n'ont pas
  leurs modèles de travail.
- **Un modèle présenté comme produit par un script**, ou dont les propriétés nomment la
  bibliothèque qui l'a écrit (« python-docx », « openpyxl ») : l'étudiant y lit un
  document fabriqué, là où l'auteur lui donne l'outil d'un professionnel.
- **Une numérotation qui part de zéro** (« Partie 0 ») : renuméroter après coup touche
  les ancres, les noms des modèles, les pistes et les générateurs. Tout commence à 1.
- **Une renumérotation** (des parties, des risques, des étapes) : un nombre qui suit
  « partie » peut désigner la division d'un autre document, et il ne se décale pas. La
  méthode et ce piège sont dans `prompts/16_consigne_sous_agent.md`, « Une renumérotation ».

---

## 6. Les contrôles

`verifier_interdits.py` sans écart ; aucun lien public vers la correction ; la zone
répond 401 sans identifiant, en ligne, avant que son contenu parte ; l'auteur confirme
l'accès avec les identifiants. Avec la rubrique « Modèles de document », chaque modèle s'y
télécharge, vierge et signé (propriétés relues), et `verifier_liens.py` ne signale aucun
autre fichier Word. Chaque modèle Excel calcule : une formule d'essai sur ses données rend
un nombre. La lecture adverse compare chaque modèle remis aux étudiants à la correction qui
lui répond, colonne par colonne (`prompts/04_relecture_pedagogique.md`).
`verifier_tirets.py` ne trouve aucune numérotation à zéro.

**Terminé** quand le TP est en ligne, sa correction protégée et vérifiée en 401, et que les
décisions, l'état d'avancement et `TODO.md` sont à jour.

---

## 7. Pour commencer

1. Lis la fiche du fil rouge, la grille et les modèles de `sources/`.
2. Propose le sujet du TP et ce qui le distingue de l'exemple du cours.
3. Pose les questions de cadrage, **une à une** (section 3).
4. Écris la page du TP, puis la correction ; la protection en ligne avant tout envoi.

Sur un cours qui n'a pas été créé depuis le template, les règles de son `CLAUDE.md`
s'appliquent ; à défaut, celles du § 2 du `CLAUDE.md` du template.
