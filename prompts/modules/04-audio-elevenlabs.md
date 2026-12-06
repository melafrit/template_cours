# Module 04 · L'audio : les capsules du cours, à la voix clonée de l'auteur

> **Quand l'activer.** Presque toujours : une capsule d'ouverture par chapitre, une par
> schéma ou par fiche, le TP pas à pas, « ce qui est attendu ». L'étudiant entend l'auteur
> lui présenter ce qu'il va lire. Depuis le 5 décembre 2026, des pistes accompagnent aussi
> sa démarche, au début de chaque section, de chaque partie du TP et devant chaque modèle
> de document (CLAUDE.md, § 2, « L'audio »).
>
> **Paramètres.** `modules.audio` : `actif`, `capsules` (les familles de capsules
> retenues). La couverture des pistes, leur calendrier et leur durée se tranchent au
> cadrage, ou d'avance dans le générateur de prompt (« Ce que l'auteur a déjà tranché »).
>
> **Place.** Phase 9 du tronc. Les textes sont stables une fois la lecture adverse passée et
> ses corrections faites (phase 7), et chaque section a sa figure (module 10) avant
> l'enregistrement de sa piste : une piste décrit sa section telle qu'elle sera publiée, et
> une correction faite après l'enregistrement oblige à le refaire. L'audio anglais vient avec
> le module 01, en phase 10.
>
> **Seul.** Sur un cours qui existe déjà, donnez ce fichier à Claude dans le dossier du
> cours : il commence par la section 7.

---

## 1. Ce que le module produit

Des **capsules audio** dites par la **voix clonée de l'auteur** (ElevenLabs, **Eleven
v4**), avec leur **transcription** sous chaque lecteur, et la **playlist** de tout le cours.
Une fiche de production par famille de capsules, dans `docs/prompts/Capsules_*.md`, est la
**source unique** : le script dit à la voix et la transcription affichée en découlent.

---

## 2. Ce qui est fixé (CLAUDE.md, § 2)

- **Eleven v4** pour toutes les pistes, la voix clonée de l'auteur (`outils/elevenlabs.json`,
  secret : le générateur le lit, Claude jamais).
- **L'accent** : « strong Parisian French accent » pour les pistes françaises, ajouté par le
  générateur aux balises de jeu ; pour les pistes anglaises, l'accent retenu avec le module
  01 (sur le cours de référence : *clear, well-articulated, professional General American
  accent*).
- **Le ton** : pédagogique, académique, professionnel et motivant, au vouvoiement ; une
  lecture posée, « speaking slowly » dans les balises des capsules explicatives.
- **La forme d'une capsule explicative** : elle définit la notion, lit l'exemple élément par
  élément, relie aux autres pièces, finit par le piège et la phrase à retenir.
- **Les pistes qui accompagnent la démarche** (consigne de l'auteur du 5 décembre 2026) :
  une au début de chaque section de chapitre, de chaque partie du TP et de chacune de ses
  sections d'introduction, et une par modèle de document, juste avant son bouton de
  téléchargement. Elles parlent comme un professeur, de façon sobre et engageante, avec
  des pauses réalistes et pédagogiques. La règle vaut pour toutes les pistes françaises
  du site.
- **La durée** se dose selon le contenu, de 45 secondes à 3 minutes, et ne dépasse
  2 minutes que si c'est nécessaire, dans une cohérence d'ensemble entre les pistes et
  avec les pages.
- **Un témoin d'abord**, écouté par l'auteur sur la page, la série ensuite. Quand un
  réglage reste à trancher (l'accent, la façon de poser les pauses), le témoin se fait en
  plusieurs versions, une par combinaison (deux accents et deux façons de poser les pauses
  donnent quatre versions), et l'auteur choisit à l'oreille. Voir
  `prompts/14_capsules_audio.md`.

---

## 3. Les décisions à faire valider

Une question à la fois.

- **Les familles de capsules** (`modules.audio.capsules`) : accueil, ouverture de chapitre,
  une par schéma, une par fiche, TP pas à pas, « ce qui est attendu »…
- **La couverture des pistes de la démarche** : par défaut, la règle de `CLAUDE.md`
  (sections, parties du TP et leurs sections d'introduction, modèles) ; une exception se
  décide avec l'auteur et devient une décision Dnn.
- **Le calendrier** : toutes les pistes avant la session, au fil des jours (chacune prête
  avant le jour qui l'emploie), ou après la session.
- **La durée visée** de chaque piste, dans la règle de 45 secondes à 3 minutes (le
  contrôle qualité déduit la fenêtre de chaque piste de ses mots).
- **Le témoin** : quelle capsule, sur quelle page, et ses versions quand un réglage reste
  à trancher.

Le prompt de lancement peut donner la couverture, le calendrier et la durée pour déjà
tranchés : ils ne se redemandent pas.

---

## 4. La méthode

1. **Les fiches** (`prompts/14_capsules_audio.md`) : une par famille, dans
   `docs/prompts/Capsules_*.md`, avec les marqueurs exacts « **Nom exact du fichier :** »,
   « **▶️ Script ElevenLabs** », « **📄 Transcription affichée sur la page** ». Le nom du
   fichier attendu par la page sert de clé : `chapitre-<N>-capsule-<langue>.mp3`, avec le
   suffixe de langue (sans lui, l'auditeur anglophone entend du français). Les pistes de
   la démarche ont leurs patrons de fiche dans le même guide (section de chapitre, partie
   du TP ou section d'introduction, modèle de document), numérotées à partir de 1 comme
   tout le cours. Les fiches s'écrivent pendant que se font les figures ; l'enregistrement
   d'une piste attend la figure de sa section, dont la piste peut parler.
2. **Les contrôles d'abord** : `outils/verifier_elevenlabs.py` (clé, voix, modèle v4,
   quota), puis `outils/generer_audio.py --essai` (ce qui serait généré, sans dépenser).
3. **Le témoin** : `generer_audio.py --temoin --limite 1` produit une prise à côté, dans
   `outils/quarantaine/temoins/`, sans rien déposer ni remplacer. L'auteur l'écoute. **STOP.**
   Tant qu'aucun témoin n'existe pour le modèle, une série est refusée. Un témoin en
   plusieurs versions garde le même texte, pour que l'oreille compare le seul réglage :
   une version par accent avec `--accent` (une autre formulation de l'accent), et la
   version aux silences posés au montage, que le générateur ne fait pas, à part, sur une
   copie de la prise.
4. **La série**, chapitre par chapitre (`--chapitre N`). Le générateur contrôle chaque prise
   (débit de 105 à 190 mots par minute en v4, durée déduite des mots, silences de 3,6 s au
   plus) et met en quarantaine ce qui sort des clous, avec la raison ; il n'écrase rien
   sans `--force`. Une prise trop rapide : une reprise, puis « speaking slowly ».
5. **Après la série** : `outils/synchroniser_capsules.py` (les transcriptions des pages,
   d'après les fiches), puis `outils/generer_playlist.py` (l'index de toutes les pistes).

---

## 5. Les pièges connus

- **Un texte enregistré ne se change jamais sans réenregistrer la piste** : la
  transcription et le son divergeraient sans que personne l'entende. Un écart se note dans
  `TODO.md`.
- **Une capsule partie en ligne à 67 mots par minute au lieu de 145** : le même texte étiré
  sur le double du temps, faute d'un réglage. D'où le contrôle de chaque prise.
- **La ligne qui affiche l'identifiant de voix** se filtre de toute sortie montrée.
- **L'ordre des générateurs** : la playlist indexe les fichiers audio réels, elle passe
  après la génération et la synchronisation (CLAUDE.md, § 4).

---

## 6. Les contrôles

Chaque capsule attendue par une page existe, au bon nom, et chaque section, partie du TP
et modèle a sa piste selon la couverture retenue ; sa transcription est celle de la
fiche ; la playlist est régénérée ; aucune prise en quarantaine n'est restée sans
décision ; au navigateur, chaque lecteur joue, le mini-lecteur suit, la console est vide.

**Terminé** quand chaque capsule retenue est en ligne, écoutée au moins en témoin par
l'auteur, et que les fiches, l'état d'avancement et `TODO.md` sont à jour.

---

## 7. Pour commencer

1. Lis les fiches existantes de `docs/prompts/` et `prompts/14_capsules_audio.md`.
2. Fais l'inventaire des capsules que les pages réclament, des pistes que la couverture
   demande, et de celles qui existent.
3. Pose les questions de cadrage, **une à une** (section 3).
4. Écris la fiche d'une famille, lance les contrôles, puis le témoin ; attends l'écoute de
   l'auteur avant toute série.

Sur un cours qui n'a pas été créé depuis le template, les règles de son `CLAUDE.md`
s'appliquent ; à défaut, celles du § 2 du `CLAUDE.md` du template.
