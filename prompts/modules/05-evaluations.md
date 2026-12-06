# Module 05 · Les évaluations : QCM en ligne, papier et d'entraînement, et leur correction publique

> **Quand l'activer.** Dès que le cours se conclut par une évaluation, ou prépare une
> épreuve. Les points de contrôle, eux, valent pour tout cours.
>
> **Paramètres.** `modules.evaluations` : `qcm_en_ligne`, `qcm_papier`,
> `qcm_entrainement`, `correction_publique`, `points_de_controle`. Le prompt de
> lancement peut trancher en prose le format du QCM papier, sa répartition entre les
> chapitres et le moteur de l'entraînement.
>
> **Place.** Phase 7 du tronc, après les contenus et le TP.
>
> **Seul.** Sur un cours qui existe déjà, donnez ce fichier à Claude dans le dossier du
> cours : il commence par la section 7.

---

## 1. Ce que le module produit

- Des **points de contrôle** expliqués, un par section importante.
- [si actif] Le **QCM en ligne** noté (`prompts/07_qcm_banque.md`) : notation CBM (degré de
  certitude), correction signée et tableau de bord du formateur, par le moteur du gabarit.
- [si actif] Le **QCM papier** : livrets, corrigé commenté, grille. Soit la version
  imprimée du QCM en ligne (`prompts/08_qcm_papier.md`, qui fait lancer
  `tools/generate_qcm_papier.py`), soit une épreuve à banque privée, sur le modèle du
  cours CDWFS.
- [si actif] Le **QCM d'entraînement** : des questions **différentes** du QCM noté, même
  barème.
- [si actif] La page publique **« ✅ Correction des QCM »**, juste après « 🏋️ QCM
  d'entraînement » dans le menu : chaque question à choix du cours (entraînement et points
  de contrôle), sa réponse et ses explications à deux niveaux, rapide puis détaillée pour
  un débutant, pour réviser.

**Toujours**, quelle que soit la forme : chaque proposition expliquée (pourquoi la bonne
réponse est juste, pourquoi chacune des autres ne l'est pas), et deux à quatre renvois
« Pour approfondir » vers l'endroit exact du cours ou une référence externe vérifiée
(`prompts/15_explications_quiz.md`). Ce n'est pas une option.

---

## 2. Le modèle

- **Le moteur du gabarit** : `site/QCM/` (QCM, entraînement, correction, tableau de bord),
  `questions.js` et `corrections.js` (mêmes `id`), `tools/generate_qcm_papier.py`.
- **La correction publique**, sur le cours d'architecture logicielle (lecture seule) :
  `QCM/correction-des-qcm.html` et sa jumelle anglaise, écrites par
  `outils/generer_qcm_formateur.py` (476 questions et leurs explications pour grand
  débutant), décisions D96 (la page devient publique) et D107 (sa version anglaise).
- **Le QCM papier à certitude** (Leclercq), une épreuve à banque privée, sur le cours CDWFS
  (lecture seule) : `outils/qcm/`, avec ses banques par filière, son audit des biais et sa
  grille. Ses banques (`banque_*.py`) sont des secrets, à ne jamais ouvrir.
- **Le QCM d'entraînement au barème du QCM papier** (choix de l'auteur, 5 décembre 2026,
  quand le papier note au barème de certitude) : le moteur vient du cours d'architecture
  logicielle ; un cours qui l'a porté depuis (le prompt de lancement le nomme parmi les
  cours de référence) le range dans `site/QCM/qcm-entrainement.js` et `.css`, avec ses
  générateurs `outils/qcm/generer_entrainement.py` et `outils/qcm/generer_correction.py`.
  Il a trois modes : une série express, une série de révision et un QCM blanc, passé dans
  le temps et aux quotas de l'épreuve, arrêté à la fin du temps. Le gabarit ne l'a pas
  encore (son moteur note en CBM) : il se reprend de ce cours, et la reprise est une
  décision Dnn.

---

## 3. Les décisions à faire valider

Une question à la fois. Ce que le prompt de lancement a déjà tranché (le format du QCM
papier, sa répartition, le moteur de l'entraînement) ne se redemande pas : chaque point en
devient une décision Dnn.

- **Le nombre de questions** de chaque QCM, et leur répartition par chapitre et par
  difficulté.
- **La notation** (CBM pour le QCM en ligne ; pour le papier, propositions, une seule
  bonne réponse ou non, barème de certitude, et la conversion des points en note sur 20,
  par exemple proportionnelle, arrondie au demi-point, jamais négative), d'après le
  règlement et la grille de l'épreuve.
- **Le moteur du QCM d'entraînement** : celui du gabarit, noté en CBM, ou celui qui note
  au barème du QCM papier (section 2). Un entraînement doit noter comme l'épreuve.
- **La forme du QCM papier** : la version imprimée du QCM en ligne (prompt 08), ou une
  épreuve à banque privée (modèle CDWFS) ?
- **Un QCM papier par filière**, ou un seul ?
- **La correction publique** : toutes les questions à choix du cours, entraînement et
  points de contrôle, à deux niveaux d'explication (choix de l'auteur, 5 décembre 2026) ;
  jamais le QCM papier de l'épreuve, jamais la correction du TP. Seul ce qui s'y ajoute
  (chapitres, fiches) se demande.

---

## 4. La méthode

- **QCM en ligne** : réponse unique, positions de la bonne réponse équilibrées,
  distracteurs débiaisés (même registre ; la bonne réponse sous 110 % de la plus longue
  des mauvaises, en caractères, selon prompts/15_explications_quiz.md), explications complètes.
- **QCM papier** : imprimé du QCM en ligne, il passe par le prompt 08 et le script du
  gabarit, sans nouveau script. Épreuve à banque privée, il suit le modèle CDWFS (mélange
  déterministe, audit des biais de position et de longueur, livret, corrigé commenté,
  grille), sa banque exclue des recherches par le `.rgignore` dès sa création. **STOP** :
  l'auteur relit les livrets. Son format se fixe d'abord : nombre de questions,
  propositions, une seule bonne réponse ou non, durée, moment, barème de certitude et note
  sur 20. Le YAML en porte le nombre et le barème (`qcm_papier.questions`,
  `qcm_papier.certitude`, écrit « +1/0, +2/−1, +3/−2 » : par niveau de certitude, les
  points d'une réponse juste, puis ceux d'une réponse fausse).
- **QCM d'entraînement** : questions différentes du noté, même barème, chaque proposition
  expliquée. Son QCM blanc suit la répartition du QCM papier entre les chapitres.
- **Correction publique** : générée d'après les questions telles que les pages les
  écrivent, chacune à deux niveaux d'explication, rapide puis détaillée pour un débutant ;
  textes adressés aux étudiants (« Pour réviser »).

---

## 5. Les pièges connus

- **Une explication qui ne traite que la bonne réponse** n'apprend rien à celui qui s'est
  trompé : chaque proposition fausse a la sienne.
- **Une question du QCM noté reprise à l'entraînement** fausse la note.
- **Un entraînement qui note autrement que l'épreuve** (le CBM du gabarit retire 3 points
  pour une erreur sûre, quand un barème de certitude « +1/0, +2/−1, +3/−2 » en retire 2)
  apprend à l'étudiant un autre calcul du risque : le moteur suit le barème du papier
  (section 2).
- **Le QCM papier de l'épreuve ne va jamais sur le site**, ni sa banque dans un dépôt
  public.
- **Les identifiants des questions** doivent correspondre entre questions et corrections.

---

## 6. Les contrôles

Positions et longueurs équilibrées (audit) ; chaque proposition expliquée, deux à quatre
renvois qui mènent quelque part (`verifier_liens.py`) ; questions et corrections alignées ;
au navigateur, passer le QCM, exporter, corriger, ouvrir le tableau de bord, console vide.

**Terminé** quand chaque évaluation retenue est en ligne (ou imprimée, pour le papier),
expliquée et relue, et que la correction publique reprend chaque question à choix du
site, à deux niveaux d'explication.

---

## 7. Pour commencer

1. Lis le règlement, la grille de l'épreuve et les contenus du cours.
2. Fais l'inventaire des questions existantes (points de contrôle, quiz, banques).
3. Pose les questions de cadrage, **une à une** (section 3).
4. Écris un lot témoin de questions expliquées, fais-le valider, puis la série.

Sur un cours qui n'a pas été créé depuis le template, les règles de son `CLAUDE.md`
s'appliquent ; à défaut, celles du § 2 du `CLAUDE.md` du template.
