# Prompt : capsules audio en Eleven v4

> **Quand l'utiliser.** Pour écrire, ou réécrire, les capsules audio d'un cours :
> ouverture de chapitre, début de chaque section, de l'accueil comme des chapitres
> (décision de l'auteur du 21 novembre 2026), présentation d'un schéma, d'une fiche,
> d'un TP, « ce qui est attendu ». Le prompt produit une **fiche de production** au
> format que lit `outils/generer_audio.py` ; la génération, elle, se lance ensuite,
> témoin d'abord. Il couvre aussi les pistes qui accompagnent la démarche (consigne de
> l'auteur du 5 décembre 2026) : le début de chaque partie du TP et de ses sections
> d'introduction, et une piste par modèle de document.

---

## Ce qui est fixé une fois pour toutes

Ces choix ont été faits par l'auteur, à l'écoute de témoins. Ils ne se rediscutent
pas d'une capsule à l'autre.

| Réglage | Valeur | Où il vit |
|---|---|---|
| Modèle | **Eleven v4** | imposé par `outils/generer_audio.py` (`--modele` seulement pour un essai) |
| Voix | le clone vocal de l'auteur | `outils/elevenlabs.json` (local, jamais lu ni affiché) |
| Accent | **« strong Parisian French accent »** sur les pistes françaises | ajouté par le générateur à chaque balise, **jamais écrit dans les scripts** |
| Pistes anglaises | sans accent ajouté par défaut (le clone a déjà le sien), ou l'accent retenu avec le module 01 ; `voix_id_en` pour une autre voix | `ACCENTS` dans le générateur, que la configuration peut surcharger |
| Pistes arabes | sans accent ajouté ; une voix choisie pour l'arabe, obligatoire (`voix_id_ar`), sans quoi la piste attend | `ACCENTS` et `VOIX_PROPRE` dans le générateur ; la voix et l'accent se décident avec le module 01 |
| Ton | pédagogique, académique, professionnel, motivant ; au vouvoiement | ce prompt |
| Rythme | posé ; « speaking slowly » dans les balises d'une capsule explicative | les scripts |
| Contrôle | débit 105 à 190 mots/min en v4, silence ≤ 3,6 s, fenêtre de durée déduite des mots | le générateur, avant tout dépôt |

**Pourquoi l'accent marqué.** Sur deux témoins, la formulation « natural Parisian French
accent » ne s'entendait pas assez ; l'auteur a retenu la formulation marquée. Toutes les
pistes françaises la portent depuis.

**Pourquoi un témoin.** Une série se paie d'avance et s'écoute après : une voix mal réglée
gâche toutes les pistes à la fois. Le générateur refuse une série tant qu'aucun témoin
n'existe pour le modèle (`--serie` pour passer outre, sciemment).

---

## Le format de la fiche : ce que lisent les outils

Une fiche par famille de capsules, dans `docs/prompts/Capsules_<famille>.md` ; une fiche
anglaise se range à côté (`Capsules_accueil_en.md` dans le gabarit), jamais dans un
sous-dossier, que les outils ne lisent pas. Pour chaque capsule, **ces marqueurs
exactement** :

````markdown
## Capsule 3 · Le diagramme de composants

**Emplacement.** Page des schémas, conteneur `voix-sch-composants`.

- **Nom exact du fichier :** `schema-composants-fr.mp3`
- **Emplacement exact :** `site/assets/media/voix/schema-composants-fr.mp3`
- **Durée visée :** ≈ 1 min 30 (… mots parlés)

- [ ] Témoin écouté et validé par l'auteur
- [ ] Capsule générée, contrôlée et déposée

**▶️ Script ElevenLabs**

```
[confident, warm, speaking slowly] Premier paragraphe…

[measured, speaking slowly] Deuxième paragraphe…
```

**📄 Transcription affichée sur la page**

```
Le même texte, sans les balises, avec l'orthographe d'affichage.
```
````

- Le **nom du fichier** est celui que réclame la page (`RDCX.voice`, ou `capsuleSrc` dans
  l'objet `TEXTES`, une piste par langue) : c'est la clé. Chaque piste porte le suffixe de
  sa langue (`chapitre-<N>-capsule-<langue>.mp3` pour une ouverture de chapitre) : sans lui,
  le générateur la prend pour une piste française, accent parisien compris.
- La **transcription** d'une capsule d'ouverture de chapitre ou de l'accueil se recopie
  dans la page par `outils/synchroniser_capsules.py`, avec sa **durée visée** ; celle d'un
  autre genre (schéma, TP) se reporte avec l'outil de sa page. La fiche reste la source
  unique : on ne corrige jamais la transcription dans le HTML.
- Une capsule au format inhabituel peut déclarer sa fenêtre :
  « tolérance 1 min 30 → 2 min 40 ». Le débit et les silences restent contrôlés.

---

## Les pistes qui accompagnent la démarche

La règle de `CLAUDE.md` (§ 2, « L'audio ») : une piste au début de chaque section de
chapitre, de chaque partie du TP et de chacune de ses sections d'introduction, et une par
modèle de document, juste avant son bouton de téléchargement. Elle vaut pour toutes les
pistes françaises du site.

- **Le ton** : celui d'un professeur qui accompagne, sobre et engageant. La piste dit ce
  que l'étudiant va faire, comment s'y prendre et ce qu'il saura faire ensuite ; elle ne
  lit pas la page.
- **Les pauses** : réalistes et pédagogiques, après une consigne, avant une notion
  nouvelle, avant la phrase à retenir. Elles se posent par la ponctuation et les
  paragraphes, ou par des silences ajoutés au montage ; le choix se fait à l'oreille.
- **La durée** : dosée selon le contenu, de 45 secondes à 3 minutes, au-delà de 2 minutes
  seulement si c'est nécessaire, dans une cohérence d'ensemble entre les pistes (une piste
  de modèle, qui rappelle à quoi il sert, reste courte).
- **Les noms** : fixés avant l'enregistrement et numérotés à partir de 1, comme tout le
  cours, par exemple `chapitre-1-section-2-fr.mp3`, `tp-partie-1-fr.mp3`,
  `tp-contexte-fr.mp3`, `modele-<nom>-fr.mp3`.
- **Le témoin en plusieurs versions** : quand un réglage reste à trancher (l'accent, la
  façon de poser les pauses), une version par combinaison, sur le même texte. Deux accents
  et deux façons de poser les pauses donnent quatre versions ; l'auteur choisit à
  l'oreille, et le choix devient une décision Dnn. Une version d'accent se produit avec
  `--accent` ; une version aux silences de montage se prépare à part, sur une copie de la
  prise, sans dépasser le silence que le contrôle tolère.
- **La transcription** de ces pistes se reporte sous leur lecteur depuis la fiche, qui
  reste la source unique : `outils/synchroniser_capsules.py` ne reporte que les
  ouvertures de chapitre et l'accueil.

Les trois patrons, aux marqueurs exacts que lisent les outils. Une section de chapitre :

````markdown
## Chapitre 1, section 2 · <titre de la section>

**Emplacement.** Chapitre 1, en tête de la section 2, conteneur `voix-ch1-s2`.

- **Nom exact du fichier :** `chapitre-1-section-2-fr.mp3`
- **Emplacement exact :** `site/assets/media/voix/chapitre-1-section-2-fr.mp3`
- **Durée visée :** ≈ 1 min 15 (… mots parlés)

- [ ] Témoin écouté et validé par l'auteur
- [ ] Piste générée, contrôlée et déposée

**▶️ Script ElevenLabs**

```
[warm, engaged] Ce que la section va vous apprendre, et pourquoi maintenant…

[measured, speaking slowly] Comment la parcourir : ce que vous allez lire, dans quel ordre.

[encouraging] Ce que vous saurez faire ensuite, et le lien avec le TP.
```

**📄 Transcription affichée sur la page**

```
Le même texte, sans les balises, avec l'orthographe d'affichage.
```
````

Une partie du TP, ou une de ses sections d'introduction (`tp-contexte-fr.mp3`…) :

````markdown
## TP, partie 1 · <titre de la partie>

**Emplacement.** Page du TP, en tête de la partie 1, conteneur `voix-tp-partie-1`.

- **Nom exact du fichier :** `tp-partie-1-fr.mp3`
- **Emplacement exact :** `site/assets/media/voix/tp-partie-1-fr.mp3`
- **Durée visée :** ≈ 1 min 30 (… mots parlés)

- [ ] Témoin écouté et validé par l'auteur
- [ ] Piste générée, contrôlée et déposée

**▶️ Script ElevenLabs**

```
[confident, warm] Ce que cette partie vous fait produire, et pour qui…

[measured, speaking slowly] Les étapes, dans l'ordre, et le document à ouvrir.

[serious, measured] Le piège le plus fréquent.

[encouraging] Ce qui est attendu à la fin de la partie.
```

**📄 Transcription affichée sur la page**

```
Le même texte, sans les balises, avec l'orthographe d'affichage.
```
````

Un modèle de document, juste avant son bouton de téléchargement :

````markdown
## Modèle · <nom du modèle>

**Emplacement.** Page des modèles de document, avant le bouton du modèle, conteneur
`voix-modele-<nom>`.

- **Nom exact du fichier :** `modele-<nom>-fr.mp3`
- **Emplacement exact :** `site/assets/media/voix/modele-<nom>-fr.mp3`
- **Durée visée :** ≈ 50 s (… mots parlés)

- [ ] Témoin écouté et validé par l'auteur
- [ ] Piste générée, contrôlée et déposée

**▶️ Script ElevenLabs**

```
[warm, engaged] À quoi sert ce modèle, et à quel moment du TP il s'ouvre.

[measured] Comment le remplir, rubrique après rubrique…

[encouraging] Où le cours en parle, pour aller plus loin.
```

**📄 Transcription affichée sur la page**

```
Le même texte, sans les balises, avec l'orthographe d'affichage.
```
````

---

## PROMPT À COPIER

```
Tu écris les scripts audio de capsules pour le cours {{TITRE_DU_COURS}}, lus par la voix
clonée de l'auteur en Eleven v4. Tu produis une fiche de production au format exact décrit
dans prompts/14_capsules_audio.md.

CAPSULES À ÉCRIRE : {{LISTE_DES_CAPSULES}} (pour chacune : la page, le conteneur, le nom
exact du fichier, ce qu'elle doit faire comprendre).

SOURCES : le contenu de la page ou du schéma concerné, et les documents de sources/. Tu
n'inventes aucun fait, aucun chiffre, aucun exemple : tu reformules pour l'oreille ce que
le cours dit déjà. Les interdits du cours s'appliquent : {{INTERDITS_DU_COURS}}.

LE TON. Professionnel et académique : des définitions exactes, le vocabulaire du métier, un
raisonnement articulé. Motivant et engageant : on s'adresse à l'étudiant, on lui montre
l'enjeu (son métier, son TP, l'épreuve) et on lui donne envie d'aller plus loin.
Pédagogique : une progression claire, un exemple concret, la nuance qui fait la
différence, une phrase à retenir. Au vouvoiement, toujours. Pas de familiarité, pas
d'emphase creuse.

LE PLAN D'UNE CAPSULE EXPLICATIVE (schéma, notion, fiche) :
1. L'accroche : un enjeu professionnel, un constat ou une question.
2. La définition, précise.
3. La lecture de l'exemple ÉLÉMENT PAR ÉLÉMENT : chaque partie, son rôle, comment la lire.
4. Les liens avec les autres pièces du cours.
5. Le piège le plus fréquent.
6. La phrase à retenir.
Une capsule d'ouverture de chapitre, plus courte, situe : ce que le chapitre permet de
faire, pourquoi maintenant, comment il s'articule avec le TP.

UNE PISTE QUI ACCOMPAGNE LA DÉMARCHE (section, partie du TP, modèle) : parle comme un
professeur qui accompagne, de façon sobre et engageante. Dis ce que l'étudiant va faire,
comment s'y prendre et ce qu'il saura faire ensuite, sans lire la page. Place des pauses
réalistes et pédagogiques, après une consigne et avant une notion nouvelle. Une piste de
modèle rappelle à quoi il sert et quand l'ouvrir.

LA MISE EN VOIX (Eleven v4) :
- Une balise de jeu en anglais au début de chaque paragraphe, courte et professionnelle :
  [confident, warm], [measured], [thoughtful], [engaged], [curious], [serious, measured],
  [encouraging], [warm, encouraging]. Une seconde balise est permise une fois, devant la
  chute d'un paragraphe. Pas de balise ludique, pas de [emphasis], plus de [pause] : la v4
  rythme par la ponctuation.
- Capsule explicative : « speaking slowly » dans chaque balise
  ([thoughtful, speaking slowly]) ; l'auteur veut une lecture posée.
- N'écris JAMAIS l'accent dans les balises : le générateur ajoute « strong Parisian French
  accent » aux pistes françaises.
- Deux à quatre points de suspension « … » par script, aux respirations utiles ; des
  phrases courtes ; un paragraphe par idée.
- Ni tiret cadratin ni tiret demi-cadratin entre espaces, dans le script comme dans la
  transcription : une incise passe entre virgules, ou devient une phrase.
- Écrire pour l'oreille : nombres en lettres (« quatre mille places ») ; sigles épelés
  pointés quand ils s'épellent (« T.P. », « A.P.I. ») ; mots étrangers écrits comme ils se
  prononcent si besoin. La TRANSCRIPTION, elle, garde l'orthographe d'affichage (« TP »,
  « 4 000 »).

LA LONGUEUR : {{DUREE_VISEE}}, à inscrire dans la ligne « Durée visée » de chaque capsule.
Pour une piste qui accompagne la démarche, de 45 secondes à 3 minutes, au-delà de
2 minutes seulement si c'est nécessaire, dans une cohérence d'ensemble.
Compte les mots parlés, balises exclues : environ 160 à 175 mots par minute en v4 avec
« speaking slowly », 175 à 190 sans.

VARIER : chaque capsule a sa propre accroche ; le lien au métier, au TP ou à l'épreuve ne
revient pas sous la même formule d'une capsule à l'autre.

LIVRE : la fiche complète (en-tête « À lire avant de générer », récapitulatif des fichiers
avec durée visée, puis une section par capsule avec les marqueurs exacts). Indique laquelle
servira de TÉMOIN : celle qui exerce le plus la voix (la plus longue, la plus dense).
```

---

## Ensuite : générer

```bash
python3 outils/verifier_elevenlabs.py                       # clé, voix, Eleven v4, quota
python3 outils/generer_audio.py --essai                     # ce qui partirait, et le coût
python3 outils/generer_audio.py --fichier <témoin>.mp3 --temoin   # le témoin, à côté
```

**STOP. L'auteur écoute le témoin** (`outils/quarantaine/temoins/eleven_v4/`). Puis :

```bash
python3 outils/generer_audio.py --chapitre 1                # la série, chapitre par chapitre
python3 outils/synchroniser_capsules.py                     # transcriptions dans les pages
python3 outils/generer_playlist.py                          # index de la playlist
```

- Une prise **rejetée** attend dans `outils/quarantaine/` avec sa raison : on l'écoute ; si
  elle convient, on la déplace à la main, sinon on corrige le script et on régénère.
- Une prise **trop rapide** (plus de 190 mots/min) se reprend une fois ; si elle le reste,
  « speaking slowly » s'ajoute à chaque balise de son script.
- Rien n'est écrasé sans `--force` ; une piste remplacée se garde hors du site
  (`archives/`, jamais publié) si l'auteur veut pouvoir comparer.

## Conseils

- Faites écouter le témoin **sur le lecteur de la page**, pas seulement dans un lecteur
  audio : c'est là qu'on entend si la capsule colle à ce qu'on voit.
- Une capsule par schéma vaut mieux qu'une longue capsule qui les survole tous.
- Si la voix ou le modèle changent, réécoutez un témoin avant de régénérer quoi que ce soit.
