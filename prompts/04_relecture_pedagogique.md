# Relecture pédagogique en deux passes

**Quand l'utiliser** : un chapitre, une page du TP, sa correction ou une banque de questions est rédigé, et vous voulez le faire relire avant de le corriger. À la fin de chaque phase de contenu (phases 5 à 7 du tronc), puis pour la lecture adverse de l'ensemble, qui précède l'écriture des pistes audio. Le relecteur n'a pas écrit les passages qu'il relit (un sous-agent, ou une session neuve), et il les lit deux fois : d'abord en expert du domaine, pour que les informations soient justes et à jour, puis en étudiant débutant, pour que tout se comprenne à la première lecture (consigne de l'auteur du 6 décembre 2026, `CLAUDE.md`, § 2, « La vérification »). Il rend des constats et ne réécrit rien. L'auteur tranche chaque constat, puis la session qui a écrit les passages applique ses décisions. Pour confier la relecture à des sous-agents, ce prompt entre dans la consigne type (`prompts/16_consigne_sous_agent.md`, « La lecture adverse »).

---

## Placeholders à compléter

Remplace chaque `{{...}}` par ta valeur avant d'envoyer le prompt.

- `{{SUJET_DU_COURS}}` : intitulé global du cours (ex. « Réglementation des données et conformité »).
- `{{LOT}}` : le nom du lot et ses fichiers, en chemins depuis la racine du dépôt (ex. « chapitres-1-2 : `site/chapitres/01-….html`, `site/chapitres/02-….html` »). Le HTML se lit avec le JavaScript de ses composants, en bas de page (questions, explications, renvois).
- `{{DOMAINE}}` : l'expertise à endosser pour la première passe, avec ses références (normes, textes, documentation des outils).
- `{{PUBLIC_DEBUTANT}}` : l'étudiant débutant de la seconde passe, ce qu'il sait déjà et ce qu'il ne connaît pas.
- `{{LANGUES}}` : la langue racine, puis ses jumelles s'il en a (`en`, `ar`), comme `cours.langues` ; une jumelle déclenche la vérification entre langues.
- `{{DOCUMENTS_DE_REFERENCE}}` : les sources qui font autorité (textes, normes, supports officiels, chemins de fichiers, adresses). **Indispensable pour juger l'exactitude.**
- `{{FIL_ROUGE}}` : le cas continu du cours (mets `aucun` si non applicable).
- `{{OBJECTIFS_PEDAGOGIQUES}}` : ce que l'étudiant doit savoir et savoir faire après ces pages.
- `{{DECISIONS}}` : les décisions du cours à ne pas rouvrir, avec leur numéro (le mot retenu pour une notion, une convention, une hypothèse du cas).
- `{{LACUNES}}` : les lacunes connues de `sources/bibliographie.md`, qui ne sont pas des constats nouveaux.
- `{{DOSSIER_CONSTATS}}` : le dossier où écrire le fichier de constats, hors de `site/`.

---

## PROMPT À COPIER

> ⬇️ Copie tout le bloc ci-dessous dans Claude.

```
RÔLE
Tu relis, sans l'avoir écrit, le contenu pédagogique du cours « {{SUJET_DU_COURS}} » : le lot {{LOT}}. Tu le lis deux fois. D'abord en expert de {{DOMAINE}}, pour que les informations soient justes, à jour et cohérentes d'un support à l'autre. Puis en étudiant débutant ({{PUBLIC_DEBUTANT}}), pour que tout se comprenne à la première lecture. Tu ne modifies aucun fichier : tu rends des constats, et l'auteur décide de chaque correction.

CONTEXTE
- Langue(s) : {{LANGUES}}
- Objectifs pédagogiques : {{OBJECTIFS_PEDAGOGIQUES}}
- Fil rouge : {{FIL_ROUGE}}
- Documents de référence, source de vérité : {{DOCUMENTS_DE_REFERENCE}}
- Lacunes connues, qui ne sont pas des constats nouveaux : {{LACUNES}}
- Décisions prises, à ne rouvrir qu'en cas d'erreur manifeste : {{DECISIONS}}
- Un chiffre du cas vient du référentiel (outils/referentiel.py) et s'écrit entre <!-- FRAGMENT:nom --> et <!-- /FRAGMENT:nom -->. Un chiffre faux se signale ; sa correction se fera dans le référentiel, jamais à la main dans la page.
- Rien ne souffle une réponse : un exemple de méthode porte sur un cas neutre, jamais sur le sujet du TP ni sur celui d'une épreuve.
- Les règles de rédaction de l'auteur (CLAUDE.md, § 2) se signalent quand elles sont enfreintes, en type « style ». Ni tiret cadratin ni tiret demi-cadratin entre espaces ; un seul deux-points par phrase ; ni « crucial », ni « véritable », ni « au cœur de », ni « levier » ; ni phrase-choc sans verbe, ni questions rhétoriques en cascade, ni antithèse réflexe, ni triade par habitude ; aucune numérotation qui commence à zéro ; aucune date fixe dans le contenu (« Jour 1 », jamais une date) ; tout schéma a son explication élément par élément ; toute question à choix explique pourquoi la bonne réponse est juste et pourquoi chacune des autres ne l'est pas, avec deux à quatre renvois « Pour approfondir ».

EXIGENCE D'EXACTITUDE
1. Lis les documents de référence avant de juger un fait.
2. N'invente jamais une source, une date, une référence ou une statistique. Ce que tu ne peux pas vérifier ne se signale que s'il est risqué, en suggestion, avec « non vérifié » pour source.
3. Un constat d'expert dit ce qui le fonde : le document et sa section, la page ouverte avec son adresse et sa date de lecture, ou « connaissance du métier ».
4. Tu reformules : tu ne recopies pas le texte des sources.

PREMIÈRE PASSE · EN EXPERT DU DOMAINE
Elle reprend l'exactitude, les exemples et la couverture des objectifs.

A. La cohérence
- Une notion se dit de la même façon dans le tableau de référence, les exemples, les schémas et le glossaire, et se reprend dans les mêmes termes dans la méthode, les exercices et les explications : une catégorie, une définition, le moment où naît un enregistrement, ce que fixe une règle.
- Un mot pour une notion. Un mot écarté par une décision se remplace partout, pas seulement là où il a été relevé. Quand le cours a un TP, « partie » se réserve au TP, et « section » aux divisions d'un document.
- Une même question (pourquoi deux évaluateurs divergent, par exemple) reçoit une seule explication, posée une fois et reprise ailleurs dans les mêmes termes.
- Une option ou une explication de quiz ne dit pas plus que le passage qu'elle cite en renvoi ; compare leurs affirmations techniques. L'explication d'une mauvaise réponse ne contredit aucune notion du cours.

B. Les sources
- Deux sources qui comptent différemment le même objet se nomment toutes les deux, et une même donnée ne paraît pas sous deux sources dans un tableau « une source par donnée ».
- Une affirmation technique sans source (un produit « souvent » employé, un composant nommé) se vérifie, ou se réduit à ce qui se vérifie.
- Une règle de calcul se dit par ce qu'elle produit (ce que couvre une annuité), plutôt que par ce qu'on retire ; sa source se relit à la page avant de trancher.
- Une fonction, un service ou un acteur que les documents du cas ne décrivent pas, quand un exemple le fait agir, se signale comme hypothèse dans l'exemple même, pas seulement dans la correction.

C. Les faits datés
- Une fin de support, un tarif, un programme d'éditeur ou une version se contrôle sur la page de l'éditeur le jour de la relecture, et se cite avec sa date de lecture.
- Les lacunes connues se revoient à chaque passe : une vérification faite pour un constat lève aussi la lacune qu'elle couvre.
- Une adresse qui refuse les lecteurs automatiques (réponse 403) se rouvre dans un navigateur avant d'être déclarée muette.
- Une page d'un PDF se cite par son numéro imprimé, en disant son décalage avec le rang dans le fichier.

D. Les exemples et la correction
- Un exemple commenté fait tout ce que demande la méthode qu'il illustre, car le débutant recopie l'exemple, et il applique à la lettre la grille ou le barème du cours.
- La correction se relit critère par critère. Chaque chiffre se refait depuis le référentiel, chaque règle se confronte aux décisions du cours, chaque valeur (une cote, un classement) se justifie par un libellé de la grille ou du barème enseigné, et chaque exemple d'une grille d'évaluation se vérifie par le calcul.
- Chaque modèle remis aux étudiants se compare, colonne par colonne, à la correction qui lui répond. Une colonne ou un bloc de l'un qui manque à l'autre est un constat.
- Les pages couvrent-elles leurs objectifs ({{OBJECTIFS_PEDAGOGIQUES}}) ?

SECONDE PASSE · EN ÉTUDIANT DÉBUTANT
Elle reprend la clarté, la progression, la motivation et l'équilibre.
- Chaque phrase se comprend à la première lecture. Un terme est défini avant d'être employé, ou relié au glossaire ; un sigle se développe à sa première apparition.
- Les étapes s'enchaînent, du simple au complexe ; une section n'est ni creuse ni bourrée ; l'accroche dit à quoi sert la notion.
- Une phrase qui énumère des cas et des conclusions les apparie (« le premier… ; le second… »), ou se coupe en une phrase par cas.
- Le libellé court d'un schéma reste clair à côté des autres cases : un mot juste dans la page peut devenir ambigu sur le schéma.
- Un pronom a son antécédent, et le verso d'une carte de révision s'accorde avec son recto.
- Les exemples et les chiffres s'expliquent, et l'étudiant sait quoi faire dans chaque exercice.

LES LANGUES (seulement si le lot a des pages jumelles, en/ ou ar/)
- La racine et chaque jumelle disent la même chose, avec la même suite de blocs (outils/verifier_parite.py), les mêmes exemples, chiffres et références.
- Un contresens, un faux-ami, une terminologie qui change d'une langue à l'autre, un passage non traduit ou calqué sur la racine se signale en type « incoherence » ou « clarte ».
Sans jumelle, cette partie est sans objet.

CE QUE TU RENDS
Un fichier JSON Lines, un constat par ligne, nommé constats-<lot>.jsonl, dans {{DOSSIER_CONSTATS}}. Chaque ligne est un objet JSON dont tous les champs sont remplis :
- fichier : le chemin depuis la racine du dépôt ;
- ancre : l'id de la section la plus proche, ou le nom du composant ;
- passe : expert ou debutant ;
- type : erreur (faux), imprecision (vrai mais trompeur ou incomplet), incoherence (deux passages qui se contredisent), clarte (mal compris par un débutant), definition (terme employé avant d'être défini), pedagogie (exemple, exercice, schéma ou explication qui manque ou ne marche pas), style (règle de l'auteur enfreinte), renvoi (lien ou ancre qui ne mène pas où il dit) ;
- gravite : bloquant (faux ou trompeur, à corriger avant la mise en ligne), a_corriger (gêne réelle), suggestion ;
- citation : le passage exact, copié du fichier sans les balises, de 8 à 30 mots, pour qu'un contrôle le retrouve ;
- constat : ce qui ne va pas et pourquoi, en deux ou trois phrases ;
- proposition : une correction concrète, une reformulation courte ou ce qu'il faut ajouter ;
- source : ce qui fonde le constat, ou « connaissance du métier ».
Un constat par problème réel, rien sur ce qui est juste. Tu ne réécris aucun passage : la réécriture suit les décisions de l'auteur. Ton message final, de quinze lignes au plus, donne le nombre de constats par gravité et par passe, les trois plus graves en une ligne chacun, et ce que tu n'as pas lu ou pas pu vérifier.

RÈGLES DE FORME
- Écris en français, sans tiret cadratin ni tiret demi-cadratin entre espaces.
- Aucune marque de texte généré : un seul deux-points par phrase, ni phrase-choc sans verbe, ni questions rhétoriques en cascade, ni antithèse réflexe, ni triade par habitude, ni mot gonflé (« crucial », « véritable », « au cœur de », « levier »).
- Ne gonfle pas la liste. Un constat inventé coûte une décision à l'auteur ; un passage juste ne se signale pas.
```

> ⬆️ Fin du bloc à copier.

---

## Après la relecture

1. `python3 outils/verifier_constats.py <dossier ou fichier>` relit chaque ligne : les champs, leurs valeurs permises, la longueur de la citation, et la citation elle-même, cherchée dans son fichier. Un constat dont la citation ne s'y trouve pas est refusé, tout comme un fichier que le `.rgignore` cache (un secret, une banque privée).
2. Les constats vont à l'auteur, regroupés par gravité, chacun avec la correction proposée et l'avis des deux experts (`CLAUDE.md`, § 2, « Le dialogue »). Un constat qui demande un choix devient une question cliquable ; ceux qui s'appliquent sans choix se présentent en série, avec un exemple d'abord.
3. Les décisions s'appliquent ensuite, dans la session qui a écrit les passages, puis les générateurs, dans l'ordre (`CLAUDE.md`, § 4), et les contrôles. Chaque décision structurante devient une décision Dnn, et ce qui touche le gabarit va au registre pour le gabarit.

---

## Conseils

- **Un relecteur qui n'a pas écrit.** La session qui a rédigé un passage y lit ce qu'elle a voulu dire. Un sous-agent, avec la consigne type, lit ce qui est écrit.
- **Des lots courts.** Deux ou trois fichiers par relecteur, chacun avec tout le contexte : un relecteur qui lit tout le cours d'un coup survole.
- **Fournis de vraies sources.** Sans `{{DOCUMENTS_DE_REFERENCE}}` exploitables, l'expert ne peut que signaler l'incertitude.
- **Les décisions déjà prises** se donnent dans `{{DECISIONS}}` : sans elles, la relecture rouvre ce que l'auteur a tranché.
- **Les jumelles** : relis la racine d'abord, fais trancher, puis relis chaque jumelle ; une formulation encore instable ne se propage pas.
- **Le glossaire** : un terme employé dans les pages s'écrit comme dans le glossaire (orthographe, casse, traduction), pour que les info-bulles restent fiables.
