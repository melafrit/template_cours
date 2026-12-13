# Registre des travaux — template_cours

> Fichier de suivi du gabarit. **À lire en premier** à la reprise du travail ; « ce qui reste à faire » se répond à
> partir de lui. Dernière mise à jour : **2026-12-13**
>
> Ce qui a été fait, session par session et avec ses commits : [`JOURNAL.md`](JOURNAL.md). Ni ce registre ni le
> journal ne partent dans un cours créé (`nouveau_cours.py` ne recopie de la racine que ce que liste `COPIER`) ; un
> cours tient son propre `TODO.md`.

## 🗺️ Le grand chantier · douze lots (cadré le 21 novembre)

Demandé par l'auteur le 21 novembre 2026, d'après l'analyse des cours EADL/ERIS, CDWFS/ASRC et d'architecture
logicielle ; cadré question par question (`JOURNAL.md`, section du 21 novembre). Chaque lot se termine par ses
contrôles, l'accord pour commiter, puis l'accord séparé pour pousser ; l'audio, l'arabe et le polycopié commencent
par un témoin.

| Sujet | Décision de l'auteur |
|---|---|
| Page d'accueil | le modèle du cours d'architecture (bandeau, quatre cartes, capsule, sections numérotées, cartes Polycopié et Podcasts) et les cartes de chapitre illustrées d'EADL, adaptés aux filières |
| Capsules | une au début de chaque section, de l'accueil et des chapitres, en plus des capsules d'accueil et d'ouverture ; par filière quand la section diffère ; une piste par langue |
| Filières | un paramètre du prompt : deux (EADL et ERIS, ou CDWFS et ASRC) ou une seule, à préciser ; la bascule d'EADL (`filiere.js`, `filiere.css`) |
| Langues | un paramètre du prompt : français, anglais, arabe, une à trois ; site miroir à N langues (`en/`, `ar/` de droite à gauche) ; le bouton FR · EN · AR garde la position de lecture |
| Démo | deux filières (EADL et ERIS) et les trois langues |
| École | `outils/seances.py`, source unique du cahier de texte Yparéo (avec ou sans accès), du classeur d'import Livrables (cinq feuilles, d'après `C:/projets/Livrables_App_Etudiants/docs/PROMPT-CLASSEUR-IA.md`) et des sections Livrables et Programme de l'accueil |
| Codex | Claude Code vérifie `codex --version`, puis lance `codex exec` lui-même (dossier dédié, aucun commit côté Codex, conversion et contrôle ensuite) ; sans Codex, la procédure d'installation et de connexion, vérifiée en ligne, puis arrêt ; le kit d'illustration des cours |
| Générateur | une page locale, jamais publiée, hors de `site/`, ouverte d'un double clic ; les valeurs habituelles dans un fichier local ignoré par git ; un prompt de lancement appuyé sur le tronc et les modules du gabarit, avec le dépôt GitHub, le répertoire et l'adresse de déploiement, et des commits au seul nom de l'auteur |
| Prompts | le tronc refondu (pièges avec parade, décisions à ne pas redemander, critères d'acceptation, nouveaux paramètres) ; les modules langues, Codex et école ; les 16 prompts numérotés relus et rangés ; sans tirets cadratins |
| Polycopié | six livrets (trois langues, deux filières), l'arabe de droite à gauche dans Word, un QR « Écouter » par section ; régénérés à la fin |
| Documentation | un README refait, un guide par nouveauté, les modèles de journal de décisions et de CHANGELOG dans chaque cours créé, un contrôle des guides en retard |
| Polices | hébergées dans le gabarit, dont une police arabe (défaut relevé : les pages chargent Google Fonts, contre le § 7) |
| Apports | la correction des QCM expliquée et ses garde-fous (biais de longueur, aucune question de l'épreuve dans l'entraînement) ; Boîte à outils et Modèles pas à pas ; bibliographie vérifiée ; vitesse audio partagée et simulateurs verrouillés |
| Mise en ligne | la démo sur `https://mohamedelafrit.com/teaching/cours_demo`, à la fin, après un essai à blanc |

Les lots, dans l'ordre validé :

- [ ] **1. Fondations** : polices locales ✅ (`a28b685`) ; la démo passée au site miroir ✅ (`59474ee`, `a008dac`)
  et le générateur qui la suit ✅ (`3f50098`), avancés du lot 4 sur décision de l'auteur ; le socle à plusieurs
  langues ✅ (`3d941a7` : le groupe « FR · EN · عربي », la liste `TPL_MIROIR`, le panneau ♿ traduit) ; la mise
  en page de droite à gauche et les outils à plusieurs langues ✅ (`737e23b`) ; le témoin arabe, le chapitre 1 ✅
  (`d301d41`, lexique `docs/LEXIQUE-ar.md`) ; la bascule de filière ✅ (`0f8a846` : `filiere.js` générique,
  `filieres.css` généré, EADL en émeraude et ERIS en prune, le menu ☰ sur téléphone) ; les paramètres
  filières et langues de `cours.json` ✅ (`f3cc344` : une, deux ou aucune filière, l'arabe après la langue
  racine, le tout écrit dans le `course-data.js` du cours créé) ; les outils à trois langues ✅ (23 novembre :
  la liste de lecture `7a9c964`, la chaîne audio `274e79d`, les liens hreflang posés dans 33 pages et retirés
  d'un cours créé `77873d8`, les libellés de `tools.js` `9298ec2`) ; la validation de `nouveau_cours.py` pour
  un cours de racine anglaise ✅ (`376208a`). Restent : l'arabe comme racine (lot 4) ; la bascule sur les pages
  du QCM, qui ne chargent pas les données du cours, et la liste de lecture par filière du cours EADL, si
  l'auteur les veut ; `xlsx.full.min.js`, que le tableau de bord du QCM charge d'un CDN, contre le § 7
  (l'héberger demande l'accord explicite de l'auteur pour le téléchargement, que le mode « enchaîne » ne donne
  pas).
- [ ] **2. Bloc école** : `seances.py`, cahier de texte Yparéo, classeur d'import Livrables, fragments Programme et
  Échéances ; pour l'accueil, les boutons des épreuves de chaque filière (`BOUTONS` de `outils/accueil.py`), la
  pastille « diplôme, bloc et module », et un cours créé qui reçoit ses boutons de `cours.json`. Décisions de
  l'auteur (22 novembre) : « avec ou sans accès » veut dire les deux (le cahier avec et sans les identifiants du
  site, et la voie de l'application Livrables, colonne Contenu de ses séances, quand l'auteur n'a pas accès à
  Yparéo) ; le programme sur l'accueil ; un seul format, la bascule de format attendant un cours qui en déclare
  deux ; les dates réelles et les promotions dans `outils/sessions.py`, versionné dans un cours, fictif dans le
  gabarit ; une version de travail obligatoire et non notée ; le programme de démonstration (deux jours, quatre
  séances) ; la carte Durée en jours. Fait : `seances.py`, `programme.py`, le programme et les échéances de
  l'accueil, un programme vide dans un cours créé (`088a1a8`) ; `sessions.py` et le cahier de texte, texte et
  Word, avec et sans identifiants, qui remplace l'ancien générateur (`0211023`) ; le classeur d'import Livrables
  (cinq feuilles, un par promotion, la colonne Contenu reprise du cahier) et, à côté, les réglages que l'import ne
  porte pas (`b4426fb`). Décision de l'auteur pour le classeur : le QCM noté de la démo en « Exercice / TP »,
  rendu par son fichier CSV, car le type « QCM » de l'application corrige une grille d'après un corrigé à lettres
  fixes. La pastille et les boutons des épreuves de l'accueil, d'après `FILIERES` de `seances.py`, sur le modèle
  du cours EADL (`7914eb8`) ; la démonstration n'en déclare aucune (décision de l'auteur). Le bloc `ecole` de
  `cours.json` (`4deb980`) : un cours créé reçoit ses boutons, les épreuves de ses filières et ses sessions ; le
  modèle porte Livrables, le QCM et une session d'exemple fictive, que le script signale (décisions de l'auteur).
  La documentation, GUIDE (section 2 ter) et CHECKLIST (phase 14 bis) (`15b456b`). Reste l'arabe, qui attend
  l'accueil arabe (lot 4). Relevé en chemin, à trancher avec l'auteur : la page du QCM demande d'envoyer le
  CSV au formateur « par e-mail », alors que les consignes du classeur demandent de le déposer dans
  l'application Livrables.
- [x] **3. Page d'accueil**, avec les fiches de ses capsules de section. Redemandée par l'auteur le
  21 novembre, avec un troisième modèle, le cours de veille technologique (`Cours_EADL_Veille_Techno`), et
  traitée avant le bloc école. L'accueil ✅ (`0910118` : français et anglais, `outils/accueil.py`, couleurs du
  bandeau contrôlées, accueil des cours créés) ; ses capsules ✅, en français (`93728b3`) et en anglais
  (`0d3d1df`) : chaque fois le témoin puis les huit autres textes validés, deux fiches
  (`docs/prompts/Capsules_accueil.md`, `Capsules_accueil_en.md`), transcriptions reportées dans les pages par
  `synchroniser_capsules.py`. Ce qui en dépend ailleurs : l'enregistrement des dix-huit pistes et leur place dans
  la liste de lecture (lot 9) ; l'accueil arabe (lot 4) ; les illustrations des cartes (lot 5) ; les boutons des
  épreuves et la pastille (lot 2, faits : `7914eb8`). Relevés en chemin (la
  faute « police lecture adaptée » est corrigée sur décision de l'auteur, `0d10e75`) : l'espace insécable devant
  « : », posée sur l'accueil et dans ses transcriptions, absente des autres pages ; le lien de l'auteur, en pied
  de chaque page, qui mène à « # » ; le texte d'exemple de `public.parcours` (`cours.exemple.json`), qui porte
  un tiret cadratin, et son commentaire, qui le dit affiché sur l'accueil alors qu'aucune page ne l'affiche.
- [ ] **4. Démo en trois langues** : le passage au site miroir est fait (avancé au lot 1, `59474ee`), et le
  chapitre 1 est en arabe (le témoin, `d301d41`) ; la transcription arabe de sa capsule est dans la fiche des
  capsules (`274e79d`). Restent : la relecture de ce témoin par un lecteur arabophone, avec les quatre mots
  d'interface entrés au lexique le 23 novembre (Oui, Non ; Question ; Score, Résultat ; Recommencer, `9298ec2`)
  et le nom de la rubrique du générateur de prompt (« مولّد الموجّهات », `e4c3ee7`), et l'exercice corrigé de la
  section 3 (« تمرين: جعل الهدف قابلًا للتحقّق », `93c6993`) ; les quinze autres pages en
  arabe ; les fiches des capsules de section des chapitres.
- [ ] **5. Codex** : le kit, puis les illustrations des cartes de chapitre et de l'accueil ; le schéma arabe du
  chapitre 1 (`chapitre-1-schema-1-trois-decisions.ar.webp`, la première décision à droite, comme ses points).
- [ ] **6. Apports** : correction des QCM et garde-fous, Boîte à outils, Modèles pas à pas, bibliographie, petits
  moteurs. Ajouts du 22 novembre (lot 7) : la fenêtre « Où en parle-t-on ? » du cours d'architecture logicielle
  (badge, fenêtre, surlignage à l'arrivée, flashcards et QCM comptés), à porter dans le gabarit (décision de
  l'auteur ; le prompt 06b la décrit comme référence) ; la note du QCM face à une banque modifiée après la session
  (le maximum suit `corrections.js`, la réponse à une question retirée compte comme une erreur), à trancher.
- [x] **7. Prompts** : tronc, modules, bibliothèque. Fait : le tronc refondu (`16b0418`), avec ses pièges et leur
  parade (section 6, témoin validé), les critères d'acceptation (2.5), les décisions déjà prises, les nouveaux
  paramètres (langues, épreuves des filières, bloc école), sans tiret cadratin. Les modules (`63de114`) :
  `01-langues.md` (renommé, l'arabe compris, témoin validé), `10-codex.md` (nouveau, procédure vérifiée en
  ligne), le 07 relu, aucun tiret cadratin dans les dix. Les dix-sept prompts numérotés (`da73639`) : le 03 en
  témoin, puis la série par cinq agents, contrôlée ; réalignés sur le gabarit, sans tiret cadratin. Les relevés du
  lot sont plus bas, dans « Ouvert, dans le gabarit » ; ses quatre points à décider sont tranchés (`ab70c18`).
- [x] **8. Générateur de prompt** (`632e9b8`) : la page `generateur/index.html`, ouverte d'un double clic, jamais
  publiée ; les valeurs habituelles dans `generateur/valeurs.local.js`, ignoré par Git ; le prompt renvoie au tronc
  et aux modules actifs par leur chemin, avec le bloc de paramètres rempli ; un dossier déjà préparé garde ses
  documents en place, exclus de Git et des recherches ; le contrôle `node generateur/essai_generateur.js`. Premier
  usage, le cours MOE (22 novembre 2026) : cinq défauts corrigés (`bba8c23`), dont les consignes en prose, les
  chemins relatifs au dossier du cours et l'encadré « À vérifier ». Refait le 4 décembre 2026 (`81746ae`) avec la
  pédagogie et la façon de travailler de l'auteur, les déductions, les sujets d'épreuve et le cours préparé.
- [ ] **9. Enregistrement audio** : `verifier_elevenlabs.py` d'abord, témoins, séries, quota suivi au registre ;
  la capsule arabe du chapitre 1 (`chapitre-1-capsule-ar.mp3`, nom déjà appelé par la page), qui attend son
  script, puis sa voix (`voix_id_ar`, la voix et l'accent de l'arabe étant à décider avec l'auteur, module 01,
  section 4), sans laquelle `generer_audio.py` la laisse en attente, jamais avec l'accent parisien (`274e79d`) ;
  les dix-huit capsules de l'accueil, textes validés (témoins `accueil-capsule-fr.mp3` et
  `accueil-capsule-en.mp3`), et leur place dans la liste de lecture (`generer_playlist.py` n'indexe que les
  chapitres). `generer_audio.py` voit ces dix-huit capsules depuis le 23 novembre (l'accueil les déclare dans une
  liste, `src: V + '…'`, qu'il ne lisait pas) : 18 pistes, 19 317 caractères, chacune avec son script.
- [ ] **10. Polycopié** : six livrets, témoin d'abord.
- [ ] **11. Documentation** et son contrôle. `GUIDE.md`, `CHECKLIST.md`, `ARCHITECTURE.md` et le skill bilingue
  décrivent encore la bascule 🌐 comme celle de la démo.
- [ ] **12. Mise en ligne** de la démo : la première ✅ le 22 novembre, à la demande de l'auteur, sur
  `https://mohamedelafrit.com/teaching/cours_demo/` (120 fichiers, sans purge ; `destination.json` gardé local,
  exclu par `.git/info/exclude` ; essai à blanc comparé à Git ; 19 adresses à 200 et console vide en ligne). La
  deuxième ✅ le 23 novembre, à la demande de l'auteur (70 fichiers, 1,6 Mo, dont les 33 pages aux liens hreflang ;
  l'essai à blanc égal à la liste de Git depuis `048652a` ; les 65 pages, scripts et feuilles de style répondent 200
  avec les octets du dépôt). Les six fiches Word retirées du dépôt ✅ retirées du serveur le même jour, à la
  demande de l'auteur (`--purge` après son essai à blanc ; 404 en ligne). La rubrique « Générateur de prompt » ✅ le
  même jour, derrière son mot de passe (5 fichiers ; 401 sans
  identifiant). Restent : un nouvel envoi après chaque lot (essai à blanc, accord) ; la question des zones protégées
  pour le corrigé du QCM et le tableau de bord, en accès libre comme sur GitHub (la mécanique des zones est
  désormais en place).

## 📍 Où en est le gabarit (1er novembre)

| Élément | État |
|---|---|
| Site de démonstration | ✅ trois chapitres en site miroir depuis le 21 novembre (le français à la racine, l'anglais sous `en/`), sept composants RDCX, QCM, glossaire, flashcards, activités, atelier |
| Méthode | ✅ prompt paramétrable : un tronc et neuf modules (`prompts/modules/`) ; exigences de l'auteur au § 2 de `CLAUDE.md` |
| Bilingue | ✅ site miroir `en/` (décision du 25 octobre), outillé, seul modèle que crée `nouveau_cours.py` depuis le 21 novembre ; `data-tr` décrit pour les cours qui l'ont déjà ; les libellés écrits en dur relevés par les cours passent par `ui-labels.js` (183 clés) |
| Outils repris du cours d'architecture logicielle | ✅ **tous** : site miroir, interdits, référentiel et fragments, « Où en parle-t-on ? », page Podcasts, polycopié |
| Corrections des cours de veille et d'avant-projet | ✅ les corrections génériques, en quatre lots et un correctif (31 octobre et 1er novembre) ; leurs nouveautés attendent la décision de l'auteur (ci-dessous) |
| `nouveau_cours.py` | ✅ blocs `podcasts` et `livret` inactifs par défaut (`livret` demande `glossaire`) ; chaque page d'un cours créé garde son sous-titre ; la liste des médias repart vide ; les filières et les langues de `cours.json` (21 novembre) |
| Contrôles | ✅ dix (`CLAUDE.md` § 6) : les neuf lançables verts ; le dixième, `verifier_tirets.py` (ajouté le 6 novembre), rouge sur le gabarit lui-même — le lot « gabarit sans tirets » reste à faire. Plus ceux du site miroir, de la série de podcasts et du polycopié |

## 🆕 Dernières entrées

> ### 🆕 13 décembre · le cahier de texte et le classeur d'import, versionnés dans chaque cours
> M22 du registre d'un cours : le `.gitignore` n'exclut plus, du cahier, que `docs/acces.json` et la version à
> identifiants ; le `.gitattributes` garde au cahier en texte et aux réglages du classeur leurs fins de ligne Windows
> sur chaque poste (`ab66ab8`). L'exclusion locale des documents de la démonstration attend le dossier principal
> (« Ouvert », ci-dessous).
> ### 🆕 13 décembre · le titre des encadrés, lisible dans les deux thèmes
> Q104 et Q105 du registre d'un cours : le titre d'un encadré a sa propre teinte dans chaque thème (`--text-info`
> et ses quatre voisines, `main.css`), à 5 pour 1 au moins sur le fond de l'encadré, et `verifier_contraste.py` la
> mesure sur chaque surface du site (`4b8b322`). Les autres défauts de contraste attendent l'auteur (« Ouvert »,
> ci-dessous).
> ### 🆕 7 décembre · le polycopié d'un cours, neuf points reportés
> Le registre d'un cours (Q100, Q101, Q103 et les points « polycopié » de son § 4) : la chaîne du livret ajoute les
> parties après les chapitres (`parties`), n'imprime plus une correction repliée (`corrections`, un QR code
> « CORRIGÉ EN LIGNE » à sa place), dit la licence du cours (`copyright`, `usage`), range la marge en deux passes et
> refuse un livret dont un QR code sort de la marge (`qr_dans_la_marge`). La démonstration reçoit un exercice corrigé
> au chapitre 1, en trois langues (`93c6993`). Deux relevés attendent l'accord de l'auteur (« Ouvert », ci-dessous).
> ### 🆕 7 décembre · l'encodage de deux générateurs, et une date précisée
> `outils/generer_nav_sections.py` et `outils/generer_medias.py` écrivent en UTF-8, même quand un tube lit leur
> sortie sous Windows (`b6d9010`). Le registre dit quels cours ont un `CLAUDE.md` décalé, ceux créés entre
> le 14 octobre et le 7 décembre. Cinq autres scripts, relevés en chemin, attendent l'accord de l'auteur
> (« Ouvert », ci-dessous).
> ### 🆕 7 décembre · les numéros du `CLAUDE.md` d'un cours, gardés
> Un cours créé garde les numéros de sections du gabarit : son § 3, « Reprendre le travail sur ce cours », remplace
> celui du gabarit, et les renvois « CLAUDE.md, § 4 » du tronc et des outils y mènent à la bonne section
> (`8580e8b`). Le défaut relevé en chemin, l'encodage de deux générateurs dans un tube, est corrigé le même jour
> (`b6d9010`).
> ### 🆕 6 décembre · le Word du livret, versionné
> Q102 du registre d'un cours : `CLAUDE.md` dit que la règle « Aucun fichier Word en ligne » ne parle pas de Git, et
> que seul le Word de chaque livret complet est versionné ; le tronc en fait un critère du polycopié
> (`aa32599`). Le défaut relevé en chemin, la numérotation du `CLAUDE.md` d'un cours, est corrigé le 7 décembre
> (`8580e8b`).
> ### 🆕 6 décembre · la lecture adverse, l'avis des deux experts et le polycopié par défaut
> Le troisième report du registre d'un cours (réponses Q28 à Q63 sauf Q32, consignes M12 à M15, six pièges) : la
> lecture adverse en deux passes, jalon de la phase 7 avant l'audio, avec sa consigne de sous-agent
> (`prompts/16_consigne_sous_agent.md`) et le contrôle de ses constats (`outils/verifier_constats.py`) ; l'avis d'un
> expert du domaine et d'un expert en pédagogie dans chaque question ; le prompt de report que la session du cours
> remet elle-même ; le polycopié actif par défaut ; la bonne réponse sous 110 % de la plus longue des mauvaises ;
> des renvois « Pour approfondir » dans trois moteurs de plus ; les cartes « Ressources » du sommaire écrites par un
> fragment ; `--essai` dans chaque générateur, et une option inconnue refusée ; le contrôle de charge des journées
> (`662f397`). Le reste attend l'accord de l'auteur (« Ouvert », ci-dessous).
> ### 🆕 6 décembre · cinq consignes reportées d'un cours
> Le registre d'un cours a demandé cinq règles, que le gabarit porte désormais : le gabarit se modifie dans sa
> propre session, par un prompt de report ; le prompt de reprise, que `nouveau_cours.py` crée à remplir ; les
> documents remis aux étudiants signés par l'auteur, propriétés comprises (`outils/proprietes_documents.py`) ; les
> pistes audio qui accompagnent la démarche ; aucune numérotation à zéro, les phases du tronc allant de 1 à 15
> (`e424317`). Les points relevés en chemin attendent l'accord de l'auteur (« Ouvert », ci-dessous).
> ### 🆕 5 décembre · ce que l'auteur tranche d'avance
> Le registre d'un cours a relevé les questions que le prompt de lancement faisait encore poser. Le générateur les
> fait trancher d'avance (le Jour 1 et le travail avant, les exemples, la frontière avec l'épreuve, le mode de
> travail et la notation, les sources, le QCM papier et l'entraînement, l'outil du TP) ; le tronc, les modules 05 et
> 06 et `CLAUDE.md` portent les règles nouvelles, dont le registre pour le gabarit, que `nouveau_cours.py` crée vide.
> Un secret que le cours a déjà n'est plus remplacé, et `tester_nouveau_cours.py` le rejoue (`9ef9946`). Le code à
> reprendre du cours attend l'accord de l'auteur (« Ouvert », ci-dessous).
> ### 🆕 4 décembre · le générateur de prompt refait
> La pédagogie et la façon de travailler de l'auteur passent en prose dans le prompt. La page déduit le titre, le
> module, le bloc et le RNCP de la fiche module, le répertoire distant de l'adresse et le dépôt de son adresse
> GitHub ; le fil rouge se lit en détail, les sujets d'épreuve pour leurs attentes seulement. « Enregistrer » joint
> le cours préparé (`cours_prepare`), que la page rouvre sur un autre poste (`81746ae`). La rubrique en ligne
> attend sa mise en ligne.
> ### 🆕 4 décembre · la lecture à la main du contrôle des QR codes
> Repris d'un cours : une adresse que la chaîne ne peut pas lire (un site qui refuse les robots, et Chrome sans
> interface) s'inscrit, datée, dans la fiche du livret (`outils/livret.py`, « verifiees_a_la_main ») ; le contrôle
> des QR codes l'accepte 90 jours, en le signalant (`cd9234d`).
> ### 🆕 23 novembre · aucun fichier Word en ligne
> Décision de l'auteur : un `.docx` reste sur le poste, et aucune page ne le propose. Les six fiches Word de la démo
> sont retirées du serveur ; le déployeur n'envoie plus aucun `.docx`, et la purge a son essai à blanc (`133336d`).
> ### 🆕 23 novembre · la démo en ligne, et la rubrique du générateur de prompt
> La démo est en ligne dans son état du jour (70 fichiers, contrôlés en ligne). La rubrique « Générateur de prompt »
> est prête (`e4c3ee7`) : une copie publiée du générateur (`site/generateur/`), son entrée de menu et sa zone
> protégée. Elle est en ligne le jour même, derrière le compte que l'auteur a choisi : 401 sans identifiant.
> ### 🆕 23 novembre · le code sans tirets
> Les chaînes du code (`69f3230`), puis les commentaires et docstrings (`ed03a7e`, 269 lignes dans 65 fichiers,
> un témoin puis quatre missions contrôlées) n'ont plus de tiret ; restent ceux que le code cherche ou traite.
> Juste avant, trois relevés du registre : `generer_audio.py` voit les capsules de l'accueil (`7ac54ec`), le menu
> annonce la page courante (`6301cfc`), les pluriels du glossaire ont leur info-bulle (`8808d11`).
> ### 🆕 23 novembre · les outils à trois langues
> La liste de lecture, la synchronisation des capsules et le générateur de pistes savent l'arabe (`7a9c964`,
> `274e79d`) ; les liens hreflang nomment toutes les langues d'une page, posés dans 33 pages et retirés d'un cours
> créé (`77873d8`) ; les libellés de `tools.js` vivent dans `ui-labels.js` (`9298ec2`) ; un cours de racine
> anglaise n'a plus à porter de titres français (`376208a`) ; `cours.exemple.json` sans tiret (`11e4b42`).
> ### 🆕 23 novembre · les documents à jour et sans tirets
> `CLAUDE.md`, `docs/`, les skills et les textes qu'écrit `nouveau_cours.py` n'ont plus de tiret cadratin
> (`7b8a1ef`, `b7ced50`) ; le GUIDE, ARCHITECTURE, les skills et la CHECKLIST décrivent le gabarit tel
> qu'il est (`d3eeddc`) ; les fautes relevées, à part (`094d453`, `782131c`). Depuis le 22 novembre au soir,
> l'auteur a demandé d'enchaîner sans valider : l'option recommandée est retenue à chaque décision. Puis les
> messages des outils (`09f459a`), le mode d'emploi de l'oral (`2370e9c`) et la fiche des capsules (`f305154`).
> ### 🆕 22 novembre · lot S4, le QCM sans tirets
> Le site publié ne compte plus aucun tiret cadratin : `verifier_tirets.py` est vert. Les cases vides du QCM
> disent « aucune » ou « n.d. ». `1df056e`, puis la faute « encouragez-les » à part (`0b18516`).
> ### 🆕 22 novembre · lot 7, les quatre points tranchés
> Le prompt 08 sert le script du QCM papier ; le 06b s'aligne sur le gabarit, la fenêtre du cours d'architecture
> attend le lot 6 ; les fiches de synthèse sans tiret et sans DOCX publié ; la signature du QCM éprouvée par un
> essai, ses mises en garde corrigées. `ab70c18`.
> ### 🆕 22 novembre · le générateur après son premier usage
> Des champs de consignes en prose, les chemins nettoyés et relatifs au dossier du cours, les secrets nommés,
> un encadré « À vérifier » (promotion, bloc, module, Jour 1 proche). `bba8c23`.
> ### 🆕 22 novembre · lot 8, le générateur de prompt
> Double-cliquez sur `generateur/index.html` : la page fabrique le prompt de lancement d'un cours, avec vos
> valeurs habituelles. `632e9b8`.
> ### 🆕 22 novembre · lot 7 terminé, les prompts numérotés
> Les dix-sept prompts réalignés sur le gabarit et sans tiret cadratin ; le module 01 corrigé sur deux points.
> `da73639`. Prochain : le générateur de prompt (lot 8), dont le cadrage a commencé.
> ### 🆕 22 novembre · lot 7, les modules
> Le module 01 devient `01-langues.md` (français, anglais, arabe) ; le module 10, Codex, est créé ; le 07
> est relu ; plus aucun tiret cadratin dans les dix modules. `63de114`. Restent les prompts numérotés.
> ### 🆕 22 novembre · lot 7, le tronc refondu
> Le prompt paramétrable a ses pièges et leur parade, ses critères d'acceptation, ses décisions déjà prises et
> ses nouveaux paramètres, sans tiret cadratin. `16b0418`. Restent les modules et les prompts numérotés ; le
> générateur de prompt suivra.
> ### 🆕 22 novembre · lot 2, la documentation
> Le GUIDE décrit l'école pas à pas (section 2 ter) et la CHECKLIST lui consacre une phase (14 bis).
> `15b456b`. Le lot 2 est fait, hors l'arabe, qui attend le lot 4.
> ### 🆕 22 novembre · lot 2, le bloc école de cours.json
> Un cours créé reçoit de `cours.json` ses boutons (Livrables, QCM), les épreuves de ses filières et ses
> sessions (promotion, matière, dates réelles). Le modèle porte une session d'exemple fictive, que le script
> signale. `4deb980`. Restent la documentation (GUIDE, CHECKLIST) et l'arabe.
> ### 🆕 22 novembre · lot 2, la pastille et les boutons des épreuves
> Une filière qui prépare l'épreuve d'un bloc la déclare dans `FILIERES` (`outils/seances.py`) : l'accueil
> ajoute à sa pastille « EADL, Bloc 1, module FM04 » et un bouton vers la page de ses épreuves. La démo n'en
> déclare aucune. `7914eb8`. Reste le bloc `ecole` de `cours.json`.
> ### 🆕 22 novembre · lot 2, le classeur Livrables
> `outils/generer_classeur_livrables.py` écrit le classeur d'import (cinq feuilles, un par promotion) et, à
> côté, les réglages que l'import ne porte pas, relus dans le guide et le code de l'application. Le QCM noté
> de la démo passe en « Exercice / TP ». `b4426fb`. Restent les boutons des épreuves, la pastille et le bloc
> `ecole`.
> ### 🆕 22 novembre · lot 2, le cahier de texte Yparéo
> `outils/sessions.py` porte les seules dates du dépôt ; `outils/generer_cahier_de_texte.py` écrit le cahier
> en texte et en Word, avec et sans les identifiants du site, et remplace l'ancien générateur. `0211023`.
> Reste le classeur Livrables.
> ### 🆕 22 novembre · lot 2, le programme sur l'accueil
> `outils/seances.py`, source unique du bloc école et sans aucune date, porte les séances, le travail et les
> livrables ; l'accueil en tire son programme, ses échéances et la durée en jours. Sept décisions de l'auteur,
> dont le programme de démonstration. `088a1a8`. Restent le cahier de texte et le classeur Livrables.
> ### 🆕 22 novembre · la démo en ligne
> Sur `https://mohamedelafrit.com/teaching/cours_demo/`, à la demande de l'auteur : essai à blanc d'abord,
> 120 fichiers envoyés sans purge, contrôlés en ligne. En chemin, un mot de passe cité en exemple dans un
> commentaire du générateur de cahier de texte, public depuis août, remplacé par un exemple neutre (`0ac89d7`).
> ### 🆕 21 novembre · lot 3 terminé, les capsules anglaises de l'accueil
> Les neuf capsules traduites des textes français validés, témoin d'abord, dans les formulations anglaises
> de la démonstration, et reportées dans `en/index.html`. Le lot 3 est fermé ; ce qui en dépend passe aux
> lots 2, 4, 5 et 9. `0d3d1df`. Détail : `JOURNAL.md`, section du 21 novembre.
> ### 🆕 21 novembre · lot 3, les capsules de l'accueil
> Neuf textes en français, le témoin d'abord, tous validés par l'auteur : la bienvenue, une capsule par
> filière, une par section. `synchroniser_capsules.py` reporte leurs transcriptions dans l'accueil. Restent
> l'anglais et l'enregistrement. `93728b3` ; la faute « police lecture adaptée », `0d10e75`.
> ### 🆕 21 novembre · lot 3, la page d'accueil
> Celle des cours d'architecture et d'avant-projet : un bandeau sombre, ses boutons et ses cartes, les
> capsules d'accueil et de section, les cartes des chapitres, un bouton flottant. Ses couleurs restent lisibles
> dans chaque palette et pour chaque filière ; un cours créé reçoit la même structure, à rédiger. `0910118`.
> Détail : `JOURNAL.md`, section du 21 novembre.
> ### 🆕 21 novembre · lot 1, les filières et les langues d'un cours
> `cours.json` déclare les filières d'un cours (une, deux ou aucune) et ses langues (le français, l'anglais,
> l'arabe après la langue racine) ; `nouveau_cours.py` les valide et les écrit dans le `course-data.js` du
> cours créé, titres et libellés arabes compris. `f3cc344`. Détail : `JOURNAL.md`, section du 21 novembre.
> ### 🆕 21 novembre · lot 1, la bascule de filière
> Celle du cours EADL, rendue générique : les filières se déclarent dans `course-data.js`, `filiere.js` pose
> la bascule (le menu ☰ sur téléphone) et le bandeau, `filieres.css` (généré) masque l'autre filière ; EADL en
> émeraude, ERIS en prune ; un témoin dans « Le fil rouge » du chapitre 1, en trois langues. `0f8a846`. Détail :
> `JOURNAL.md`, section du 21 novembre.
> ### 🆕 21 novembre · lot 1, le témoin arabe et la mise en page de droite à gauche
> Le chapitre 1 existe en arabe, page retournée, interface et glossaire en arabe, d'après le lexique arrêté par
> l'auteur (`docs/LEXIQUE-ar.md`). La feuille de style suit le sens de lecture, sans rien changer au français ;
> les outils savent l'arabe ; une capsule ou un schéma attendu ne provoque plus d'erreur 404. `737e23b`,
> `d301d41`. Détail : `JOURNAL.md`, section du 21 novembre.
> ### 🆕 21 novembre · lot 1, le socle à plusieurs langues
> Le site miroir connaît trois langues : la liste `TPL_MIROIR` (la langue racine, puis les pages de chaque
> dossier de langue), le groupe « FR · EN · عربي » de l'en-tête (décisions de l'auteur), `dir="rtl"` pour l'arabe,
> et le panneau ♿ enfin traduit. `3d941a7`. Détail : `JOURNAL.md`, section du 21 novembre.
> ### 🆕 21 novembre · lot 1, la démo en site miroir, et le générateur qui la suit
> Décisions de l'auteur : convertir la démo avant le témoin arabe, et un générateur qui ne crée plus que des cours
> en site miroir. Les 16 pages ont leur jumelle anglaise sous `en/` (0 écart de parité, titres et descriptions
> traduits) ; `nouveau_cours.py` fait naître chaque page dans la langue racine, et corrige quatre défauts plus
> anciens (les squelettes s'annonçaient « Chapitre 1 : Cadrer son cours »). `59474ee`, `a008dac`, `3f50098`.
> Détail : `JOURNAL.md`, section du 21 novembre.
> ### 🆕 21 novembre · lot 1, les polices hébergées avec le site
> Les pages ne chargent plus rien de Google : 16 fichiers woff2 et leurs six licences OFL dans `site/assets/fonts/`,
> déclarés dans `fonts.css`, dont deux polices arabes pour la suite du lot. `demarrer.py` sert les woff2 et les WebP
> avec leur type. `a28b685`. Détail : `JOURNAL.md`, section du 21 novembre.
> ### 🆕 21 novembre · les objectifs toujours affichés, une seule copie du gabarit, le grand chantier cadré
> L'en-tête de chapitre pliable est retiré : les objectifs restent toujours affichés (`7591b19`). Le gabarit n'a
> plus qu'une copie de travail, `C:\projets\Cours\template_cours`, où les secrets de l'autre copie sont rangés sans
> être ouverts ; le chemin du prompt est corrigé (`95afe78`). Puis le cadrage, question par question, d'un chantier
> en douze lots (ci-dessus). Détail : `JOURNAL.md`, section du 21 novembre.
> ### 🆕 21 novembre · le gabarit sans tirets, lot S3 : les pages de ressources
> 104 tirets retirés des neuf pages de ressources, ponctuation seule ; le sous-titre du cours corrigé dans
> `course-data.js`, d'où la page du polycopié le reprend. 175 → 69 dans `site/`. `617017d`. Détail : `JOURNAL.md`,
> section du 21 novembre.
> ### 🆕 21 novembre · le gabarit sans tirets, lot S2 : les chapitres 2 et 3
> 74 tirets retirés de `02-structurer.html` et `03-multimedia.html` avec les choix du témoin ; les transcriptions des
> capsules enregistrées ne changent que de ponctuation, dans la fiche. 249 → 175 dans `site/`. `14a944c`. Détail :
> `JOURNAL.md`, section du 21 novembre.
> ### 🆕 21 novembre · le gabarit sans tirets, lot S1 : les moteurs partagés
> `ui-labels.js`, `interactions.js`, `podcasts.js`, `media.js`, `quiz.js` et le séparateur des points de schéma du
> livret, sans tiret : 290 → 249 dans `site/`. Les choix du cours de veille EADL (D36), validés par l'auteur sur le
> tableau des remplacements. `e8ea658`. Détail : `JOURNAL.md`, section du 21 novembre.
> ### 🆕 21 novembre · le prompt 15 sans tiret, `--ecraser` prudent
> Le prompt 15 ne prescrit plus le tiret cadratin pour une incise (virgules ou parenthèses ; renvois « § 3 · Titre »),
> et `nouveau_cours.py --ecraser` garde en place les fichiers locaux d'un cours (secrets, carnets d'envoi,
> destination, quarantaine), qu'il supprimait. `a1a6a45`, `ad2c4a7`. Détail : `JOURNAL.md`, section du 21 novembre.
> ### 🆕 21 novembre · deux correctifs repris du cours de veille EADL
> Le texte posé sur les fonds primaires reste lisible en thème sombre (`--on-primary`, `--primary-hover` ; vérificateur
> de contraste qui suit les `var()`), et le cahier de texte se produit sans identifiants (`--sans-acces --site
> ADRESSE`). `8a7d0db`, `7710d98`. Détail : `JOURNAL.md`, section du 21 novembre.
> ### 🆕 7 novembre — le gabarit sans tirets : le témoin (chapitre 1) et le plan de la série
> Le chapitre vitrine (`01-cadrage.html`, recopié en `_modele.html`) réécrit sans tiret cadratin, de 47 à 0 ; style
> validé par l'auteur (incise → virgule / parenthèses / deux-points ; renvoi « Source — Titre » → « · » ; titres de
> contrôle → deux-points). Deux sources corrigées nettoient tous les chapitres (podcast, « Où en parle-t-on ? ») : le
> total `site/` tombe de 375 à 290. Correctif au passage : `synchroniser_capsules` garde les fins de ligne. `ea1cc23`,
> `55d362a`. Le reste de la série : voir « Le gabarit sans tirets ». Détail : `JOURNAL.md`, section du 7 novembre.
> ### 🆕 7 novembre — la chaîne du polycopié sans tirets du chrome, les capsules à venir (lot fc09f26)
> Repris en générique du cours d'avant-projet (`fc09f26`, D55/D56) : le chrome du livret sans tirets (puces « ◦ » et
> « • », `couper_titre` « Libellé : sujet », mentions, copyright, marge, TOC, index, couverture, capitales qui
> gardent l'accent) et les capsules à venir (QR code à l'adresse prévue, sans durée ; « capsules à venir : N »).
> Témoin avant/après : 17 → 12 tirets, les 5 du chrome `fc09f26` retirés. `9fc7dbc`. Détail : `JOURNAL.md`, section
> du 7 novembre.
> ### 🆕 6 novembre : les exigences nées dans le cours d'étude d'avant-projet (lot « règles »)
> Au § 2 de `CLAUDE.md` : ni tirets cadratins ni marques de texte généré (« Le contenu ») ; un texte enregistré ne
> change pas sans réenregistrer sa piste, sauf la ponctuation de sa transcription, le nom d'une piste fixé avant son
> enregistrement, le quota épuisé au registre (« L'audio ») ; les banques d'une épreuve traitées comme des secrets
> (« Les secrets ») ; la liste de l'essai à blanc comparée à git, `--purge` jamais sans accord (« La publication »).
> Le dixième contrôle, `outils/verifier_tirets.py`, au § 6, à la checklist et au tronc du prompt. Détail :
> `JOURNAL.md`, section du 6 novembre.
> ### 🆕 6 novembre — le menu au clavier et les durées insécables (lot 6)
> Deux corrections génériques de plus, reprises du cours de veille : le menu latéral s'annonce (`aria-expanded`,
> `aria-controls`) et se ferme au clavier (Échap rend le focus au bouton) ; les durées des fragments passent en
> espaces insécables (`6e6179c`). Détail : `JOURNAL.md`, section du 6 novembre.
> ### 🆕 31 octobre et 1er novembre — les corrections des cours de veille et d'avant-projet
> Ce que deux cours créés depuis le gabarit ont corrigé en production, repris en générique, un lot par commit : les
> scénarios sans boutons, « [object Object] », le menu d'une page de QCM, les listes à puce (`9141009`) ; les
> libellés écrits en dur des moteurs (`150f25d`) ; l'info-bulle du glossaire en bulle fixe ou en bandeau, et ses
> homonymes (`518df86`) ; plus d'erreur 404 en console (`0732822`) ; dans le livret, de vraies espaces insécables et
> plus aucune réponse soufflée (`9125f33`). Détail : `JOURNAL.md`, section du 31 octobre et du 1er novembre.
> ### 🆕 26 octobre — le polycopié, puis sept correctifs
> La chaîne du polycopié du cours de référence, en générique et bilingue (`797e08a`, `31fb7d1`, `4443c55`) : livret
> Word et PDF tiré des pages du site, QR codes cliquables, page « 📘 Polycopié », publication dans `site/livret/`,
> livret de démonstration publié, bloc `livret`. Puis : la page des fiches orpheline, le menu du prompt, le nom
> « Fiches de synthèse », le renvoi au polycopié retiré d'un cours sans livret, les sous-titres écrasés dans un cours
> créé, la fenêtre de la fiche bilingue (`6d413b1` à `28b19c8`). Détail : `JOURNAL.md`, section des 25 et
> 26 octobre, § 6 et 7.
> ### 🆕 25 octobre — la remise à niveau sur les cours de production
> Sécurité (`.rgignore`, hôte masqué), règles de production dans `CLAUDE.md`, licences ; le prompt en tronc et
> modules ; le site miroir par défaut et ses outils ; les interdits ; le référentiel et ses fragments ; « Où en
> parle-t-on ? » ; la page Podcasts ; le libellé du bouton ♿. Détail : `JOURNAL.md`, section des 25 et 26 octobre,
> § 1 à 5.

## 🛠️ Ouvert — dans le gabarit

**Le report de M22** (13 décembre 2026, `ab66ab8`, le cahier de texte et le classeur d'import versionnés, remis
par la session principale d'un cours dans son prompt 07) : la règle est dans le `.gitignore`, le `.gitattributes`,
`CLAUDE.md`, les deux générateurs, le module 07, le générateur de prompt, la CHECKLIST, le GUIDE et le tronc. Reste :

- **L'exclusion locale des documents d'école de la démonstration** (décision de l'auteur du 13 décembre). Dans le
  dossier principal, `.git/info/exclude` reçoit `docs/Cahier_de_texte.txt`, `docs/Cahier_de_texte.docx` et
  `docs/Import_Livrables_*`, sous la ligne de `deploiement/destination.json`, dont le classeur tire ses liens. Un
  garde-fou a empêché la session du report, ouverte dans un arbre de travail séparé, d'écrire dans ce dossier. Sans
  cet ajout, les quatre fichiers de la démonstration y apparaîtront comme non suivis.

**Le report du polycopié d'un cours** (7 décembre 2026, `93c6993`, Q100, Q101, Q103 et les points « polycopié » du
§ 4 de son registre, remis par la session du polycopié de ce cours dans son prompt 05) : les neuf points sont dans
la chaîne, la fiche et le module 02, et la démonstration a son exercice corrigé. Restent, relevés en chemin, chacun
avec l'accord de l'auteur :

- **La licence de la démonstration** : le pied de ses pages dit « MIT · CC BY 4.0 », et sa fiche
  (`outils/livret.py`) garde « Tous droits réservés » par défaut, la contradiction que Q100 a relevée dans le cours.
  Lui donner la mention CC BY 4.0 (`copyright`, `usage`), un texte juridique, demande l'accord de l'auteur sur sa
  formulation.
- **`site/chapitres/_modele.html`**, que `CLAUDE.md` (§ 5 et § 7) donne pour le chapitre vitrine où copier les
  composants, n'est pas dans le dépôt, et aucun commit ne l'a jamais contenu. Le créer, ou dire que le chapitre 1
  joue ce rôle, se décide avec l'auteur.

**Le report de Q102** (6 décembre 2026, `aa32599`, le Word du livret versionné, remis par la session du
polycopié d'un cours) : la précision est dans `CLAUDE.md` et le tronc. Les deux défauts relevés depuis sont corrigés
le 7 décembre, la numérotation du `CLAUDE.md` d'un cours (`8580e8b`) et l'encodage de
`outils/generer_nav_sections.py` et `outils/generer_medias.py` dans un tube (`b6d9010`). Reste, relevé en
chemin, à reprendre avec l'accord de l'auteur :

- **Cinq autres scripts écrivent un texte accentué sans régler leur sortie**, d'après un examen automatique de leur
  code (les appels `print`, `sys.exit` et `write` de chaque script suivi) : `deploiement/proteger_zones.py`,
  `docs/generate_questions_oral.py`, `outils/convertir_schemas.py`, `outils/generer_favicon.py` et
  `outils/generer_schemas_demo.py`. Leur sortie, lue par un tube sous Windows, prendrait l'encodage local, comme
  celle des deux générateurs avant `b6d9010` ; aucun n'a été lancé pour le vérifier. La correction serait
  la même, au lancement direct de chacun.

**Le report du 6 décembre 2026, suite** (`662f397`, réponses Q28 à Q63 sauf Q32, consignes M12 à M15 et six
pièges du registre d'un cours) : ses règles sont dans le gabarit, et ses leçons pour des pièces déjà ouvertes
s'inscrivent plus bas, à leur place. Restent, relevés en chemin, chacun avec l'accord de l'auteur :

- **Le classificateur de `tools.js`** n'a toujours qu'un champ `why`, sans renvois « Pour approfondir » : la
  révélation, le scénario et la chasse à l'erreur en ont reçu (`approfondir`), lui non, sur décision de l'auteur
  (relevé du lot 7, plus bas).
- **Les chapitres 2 et 3 de la démonstration** : la chasse à l'erreur du chapitre 2, la révélation et le scénario du
  chapitre 3 n'ont pas encore leurs renvois « Pour approfondir », que la règle demande depuis le 6 décembre ; seule la
  vitrine (chapitre 1, et sa jumelle anglaise) les porte.
- **Le bloc final d'un scénario** (`RDCX.branch`) affiche un encadré vide quand le scénario n'a ni `conclusion` ni
  `approfondir` à son niveau, comme celui du chapitre 1 de la démonstration.
- **Le bouton du thème des pages anglaises** porte `aria-label="Thème"` dans les douze pages de `site/en/`, et
  aucun script ne le traduit : un lecteur d'écran l'annonce en français.
- **`outils/generer_schemas_demo.py` part dans chaque cours créé** : lancé sans `--essai`, il y dessinerait les
  schémas de la démonstration dans `site/assets/media/schemas/`.
- **Les squelettes de chapitres** d'un cours créé disent, dans leur texte visible, qu'ils viennent de
  `nouveau_cours.py` (`AVERTISSEMENT_SQUELETTE`), alors qu'une page publiée ne nomme aucun script.
- **« Glossaire bilingue »**, le libellé que `nouveau_cours.py` donne à la carte et au menu du glossaire, reste tel
  quel dans un cours en français seul : juste si son glossaire garde les termes anglais, à changer sinon.

**Le report du 6 décembre 2026** (`e424317`, consignes M7 à M11 et réponses Q20 à Q27 du registre d'un cours) : les
cinq règles sont dans le gabarit. Restent, chacun avec l'accord de l'auteur :

- **L'accent et les pauses des pistes (Q25, Q26)** : ils attendent le témoin en plusieurs versions du cours. Le choix
  de l'auteur se reportera ensuite (`ACCENT_V4` de `outils/generer_audio.py`, la façon de poser les pauses dans
  `prompts/14_capsules_audio.md`).
- **Les transcriptions des nouvelles pistes** : `outils/synchroniser_capsules.py` ne reporte que les ouvertures de
  chapitre et l'accueil. Les pistes de section, de partie du TP et de modèle se reportent depuis leur fiche, sans
  outil, et une fiche corrigée peut s'écarter de sa page sans que rien ne le signale.
- **Les noms qui commencent à `00`** : `prompts/00_README_prompts.md`, et, dans un cours, `docs/00-Lisez-moi.md`
  que le tronc demande et `docs/prompts/00-Prompt-de-lancement.md` que le générateur fait écrire. Ce sont des rangs
  de classement plus que des numérotations, que la règle ne distingue pas ; les renommer touche les renvois des
  documents et des cours existants. À trancher.
- **`tools/generate_qcm_papier.py` ne lit pas la banque de la démonstration** : `load_data` échoue sur
  `site/QCM/corrections.js` (JSONDecodeError, ligne 52, colonne 62), déjà à `93636e6`. La signature de ses
  documents a été essayée avec une banque d'essai.
- **Le nom de l'auteur écrit dans le code** : le pied de page des fiches de synthèse (`LABELS` de
  `tools/generate_polycopies.py`). Leurs propriétés le lisent déjà dans `course-data.js`.
- **Des commentaires sans accents** dans `nouveau_cours.py` (« demonstration », « retire de tout cours cree »,
  « a faire »…) : la correction est à proposer à l'auteur, puis à faire dans un commit séparé (`CLAUDE.md`, § 2).
- **`nouveau_cours.py --essai` affiche le répertoire distant du cours** (ligne « publication » de son bilan), qu'une
  commande doit filtrer avant l'écran (`CLAUDE.md`, § 2, « La publication »).
- **Le README** porte 90 tirets cadratins, contre la règle de `CLAUDE.md`.

**Le report du registre d'un cours** (5 décembre 2026, `9ef9946`) : les réponses sont dans le générateur, le tronc,
les modules et `CLAUDE.md`. Restent les pièces de code et les points relevés en chemin, chacun à reprendre avec
l'accord de l'auteur :

- **Le QCM d'entraînement au barème du QCM papier**, que le module 05 annonce comme une reprise : le moteur à trois
  modes (série express, série de révision, QCM blanc aux quotas et dans le temps de l'épreuve), ses styles et ses
  deux générateurs (l'entraînement, la correction publique à deux niveaux). Le moteur du gabarit note en CBM.
- **La rubrique « Modèles de document »**, que le module 06 annonce comme une reprise : la page du menu, la
  génération des modèles vierges d'après le référentiel, leur envoi par le déployeur (`MODELES_PUBLIES`) et
  l'exception de `verifier_liens.py` pour leur dossier. Le report du 6 décembre (`662f397`) y ajoute deux
  leçons. Le générateur des modèles écrit toute donnée chiffrée comme un nombre, l'unité dans une colonne « Unité »
  ou dans le format de la cellule, et un contrôle refuse un modèle Excel dont une cellule de données mêle un
  chiffre et son unité, où une formule rendrait #VALEUR! (Q53 ; dans le cours, `generer_modeles.py`,
  `avec_unite()` et `controle_nombres()`) ; les identifiants d'un modèle ne reprennent pas le préfixe d'un autre
  document du dossier (des risques numérotés 1, 2, 3, et non R1 comme les règles). Un contrôle compare chaque
  modèle à la correction qui lui répond, colonne par colonne (Q59, Q63), dont le module 06 pose déjà la règle.
- **Le QCM papier** : son moteur (ordre des questions, lettre des bonnes réponses, note), ses documents Word, son
  audit des biais et le contrôle des banques entre elles vivent dans des cours ; `tools/generate_qcm_papier.py` et
  des documents du gabarit renvoient encore aux fichiers du QCM en ligne. La rédaction des questions par lots (un
  témoin validé, un lot par chapitre écrit par un sous-agent, un contrôle automatique de chaque lot, une relecture
  indépendante dont le rapport ne cite aucun texte de question, puis la fusion par un script) a sa place dans le
  module 05, avec ses outils.
- **Des contrôles valables pour tout cours** : `typo_fr.py` (les espaces insécables d'une page, dont l'espace fine
  entre un nombre et « % » et dans un montant) et `verifier_composants.py` (chaque question des chapitres expliquée,
  chaque renvoi vivant). `verifier_interdits.py` lit tout le texte des pages, blocs `<style>` compris, où un nombre
  interdit tombe par hasard : un cours a cessé de lire ces blocs, ne compte plus un nombre collé à une lettre ni la
  tranche d'un nombre plus grand, et tolère le reste occurrence par occurrence (`TOLERES`). Les termes que les
  chapitres ajoutent au glossaire (trois au plus par chapitre, un pluriel ou un sigle écrit dans `GLOSSARY_CURATED`
  et rattaché par `GLOSSARY_ALIASES`) n'ont pas de règle dans le tronc. Le report du 6 décembre (`662f397`) y
  ajoute trois leçons. `verifier_composants.py` tient la règle de la longueur (Q56) : dans chaque question à choix
  d'un chapitre, lue telle que la page l'appelle, chaque étape d'un scénario comprise, la bonne réponse reste sous
  110 % de la plus longue des mauvaises, en caractères, balises retirées (`ECART_MAX`, `longueur()`, `appels_de()`,
  `equilibre()`) ; les prompts 07, 08, 13 et 15, le module 05 et la skill du QCM la demandent déjà. `typo_fr.py`
  doit lire à travers les commentaires des fragments, car l'espace ordinaire entre la fin d'un fragment et un « % »
  (`<!-- /FRAGMENT:… --> %`) lui échappait. Un contrôle signalerait deux épingles d'un schéma plus proches que leur
  diamètre à 375 px (2,25 rem sous 768 px, `interactions.css`), où le schéma réduit rapproche leurs centres.
- **Un modèle de guide de maintenance** dans chaque cours créé : le tronc le demande dès la phase 3, sans modèle.
- **Les pages et les styles** : l'étiquette des exemples, peu contrastée sur le bandeau (`components.css`) ; les
  squelettes de chapitres, qui portent tous les identifiants `ch1-sN` ; le schéma publié en WebP et son PNG de
  travail hors de `site/` (`generer_schemas.py`) ; une enveloppe accessible pour les tableaux qu'écrivent les
  fragments ; la grille d'un livrable écrite par un fragment tiré de `seances.py`. S'y ajoute un générateur de
  graphiques chiffrés sur le modèle de `generer_schemas.py`, qui trace les données du référentiel (Q60 ; le
  module 10 distingue désormais les deux familles de figures). Il attend le cadrage des figures du cours qui l'a
  demandé (report du 6 décembre, `662f397`).
- **Le contraste des éléments du gabarit**, mesuré au navigateur sous le seuil AA dans les deux thèmes : le menu
  latéral, le pied de page, les boutons des cartes de révision, les libellés « Précédent » et « Suivant », les
  libellés discrets des composants. Les titres des encadrés sont corrigés le 13 décembre (`4b8b322`, Q104 et Q105
  d'un cours), et `verifier_contraste.py` les mesure avec les palettes et le bandeau ; le reste attend l'auteur.
- **Les pages hors menu qui arrivent dans chaque cours** : `chapitres/_modele.html`, `activites.html`,
  `polycopies.html` (qui demande des PDF absents, en 404) et `QCM/` (sans espaces insécables) ; leur sort se tranche
  à la création. Réponse d'un cours (Q53, 6 décembre) : les pages de démonstration qu'il n'a pas choisies
  (`activites.html`, `polycopies.html`) quittent son dépôt, et la vitrine `chapitres/_modele.html` y reste pour la
  maintenance, exclue de l'envoi par `deploiement/destination.json`. La leçon pour la création : ne garder que les
  pages choisies, et exclure la vitrine de l'envoi d'emblée. **Les fichiers que la création laisse** :
  `DEMARRER-ICI.md`, dépassé, et
  `docs/generate_questions_oral.py` avec `docs/Questions_oral.xlsx`.
- **La licence** : `LICENSE-CONTENT.md` dit CC BY 4.0 quand le pied des pages annonce CC BY-NC-SA 4.0 ; un champ
  « Licence du contenu » au générateur, et la licence d'un cas tiré d'un kit d'école.
- **`CLAUDE.md`, § 5** ne nomme pas `tester_nouveau_cours.py`, que la RECETTE décrit.
- **La copie en ligne du générateur** : `site/generateur/` est réécrite, pas publiée ; la rubrique en ligne garde
  l'ancienne copie tant que l'auteur n'en demande pas la mise en ligne.

- ✅ **La rubrique « Générateur de prompt » est en ligne** (23 novembre, `e4c3ee7`). L'auteur a donné son compte, que
  `docs/acces-zones.json` garde en local ; la protection est posée et relue, puis la copie et l'entrée du menu sont
  parties (5 fichiers). Sans identifiant, la rubrique répond 401, et ses `.htaccess` et `.htpasswd` 403. Reste
  l'essai de connexion, que l'auteur fait dans son navigateur.

**Relevés du lot 7** (22 novembre 2026, par les agents qui ont relu les prompts, vérifiés dans le code) :

- ✅ Les documents qui décrivaient l'ancien fonctionnement sont à jour (`d3eeddc`, 23 novembre) : le GUIDE (le
  cadrage ouvert par le prompt 01, les options cliquables, le site miroir, les seize prompts), ARCHITECTURE (le
  site miroir, l'arborescence réelle, l'API de `i18n.js`), les skills (l'ordre du tronc, `GLOSSARY_CURATED` et
  `GLOSSARY_ALIASES`, les six mécanismes) et la CHECKLIST.
- ✅ `generer_audio.py` sait l'arabe (`274e79d`) : il parcourt `ar/`, reconnaît la langue d'une piste d'après
  `ACCENTS`, et laisse une piste arabe en attente de sa voix.
- ✅ Les libellés de `tools.js` sont dans `ui-labels.js`, en trois langues (`9298ec2`). Reste : son classificateur
  n'a qu'un champ `why`, sans renvois « Pour approfondir » (lot 6).
- ✅ `glossaire-data.js` (23 novembre) : les pluriels des alias entrent dans `GLOSSARY_CURATED`, si bien que
  « flashcards » et « objectifs pédagogiques » ont leur info-bulle sur les pages françaises, comme leurs pluriels sur
  les pages anglaises ; les commentaires disent ce que fait chaque liste.
- ✅ `navigation.js` annonce la page courante (`aria-current="page"`) dans le menu : chapitres, ressources et accueil,
  jumelles comprises (23 novembre). Reste : le gabarit n'a pas de fil d'Ariane.
- ✅ Le dossier des modèles de l'atelier : le gabarit n'en livre aucun ; un cours qui en fabrique les range dans
  `site/atelier/templates/` (prompt 11, GUIDE, ARCHITECTURE ; `d3eeddc`).
- **Les autres marques de texte généré**, relevées par les agents du lot des documents et non corrigées (elles se
  relisent, avec l'auteur) : des antithèses (`CLAUDE.md` § 7 « Ce n'est pas une faveur faite à une minorité » ;
  BONNES_PRATIQUES § 8, § 9, § 19 ; RECETTE, fin ; `docs/generate_questions_oral.py`, « ce n'est pas une limite,
  c'est une formule de politesse » ; la fiche des capsules, lignes 22 et 29), des phrases sans verbe et des
  capitales d'insistance (GUIDE « UNE seule question », « VÉRIFIER AU NAVIGATEUR » ; I18N « Le piège le plus
  discret. »), des mots gonflés (« Le principe fondamental », « (incontournable) », « le cœur du cours »), « C'est
  voulu » trois fois dans RECETTE, « Règle absolue » et « Règle d'or » dans les skills.
- **Relevés du lot des commentaires** (23 novembre, par les agents, non corrigés) :
  - des commentaires anciens écrits sans accents (`interactions.js`, `media.js`, `navigation.js`, `playlist.js`,
    `.gitignore`, `demarrer.py`, `deployer.py`, `nouveau_cours.py`, `generer_audio.py`, `verifier_i18n.py`), fautes
    à proposer à l'auteur puis à corriger dans un commit à part ;
  - ✅ les passages périmés, corrigés le jour même : `ui-labels.js` (le repli sur le français, décrit pour
    l'anglais seul), `i18n.js` (« bilingue FR/EN », et un contrat qui montrait un dictionnaire par moteur),
    `interactions.css` (un `overflow: hidden` retiré depuis), `components.css` (« les 60 pastilles ») et
    `verifier_liens.py` (« aucun des deux autres vérificateurs ») ;
  - ✅ les tournures, corrigées à part le jour même : `main.css` (un participe sans sujet, « se résolvait
    contre », calque de l'anglais), `polycopie/ooxml.py` (« pour que ») et `glossaire_emplois.py` (deux deux-points
    dans une phrase) ;
  - des antithèses et des phrases-chocs à relire avec l'auteur, dans `ui-labels.js`, `interactions.js`,
    `interactions.css`, `components.css`, `.gitignore`, `nouveau_cours.py`, `deployer.py`, `generer_audio.py`,
    `verifier_liens.py` et `verifier_contraste.py`.
- **Le schéma 1 du chapitre 1** (`chapitre-1-schema-1-trois-decisions`, WebP français et anglais) affiche encore un
  tiret dans son sous-titre. Sa source est corrigée (`generer_schemas_demo.py`, `69f3230`) ; l'image reste à
  régénérer là où elle a été validée, ou à faire revalider par l'auteur. Le 6 décembre, `--essai`, nouveau, le
  confirme sans rien écrire : les deux images du schéma 1 « changeraient », et celles du chapitre 3 sortent
  identiques à l'octet près. Ce poste rend donc comme celui de leur validation, et la régénération peut s'y faire,
  avec l'accord de l'auteur.
- **Les MP3 des podcasts publiés** gardent l'ancien titre de série dans leur tag « album » (avec un tiret) jusqu'à
  leur prochaine génération par `generer_podcasts.py` (`69f3230`).
- ✅ **`docs/generate_questions_oral.py`** : sa feuille « Mode d'emploi », venue d'un autre cours, est générique
  (`2370e9c`, 23 novembre) ; le commentaire en double est retiré.
- ✅ **Les messages des outils** n'ont plus de tiret : 36, dans 19 outils (`09f459a`), puis les chaînes qui restaient
  dans le code (`69f3230`) ; l'état d'un générateur s'écrit « …, à jour ».
- ✅ **Les commentaires et docstrings du code** n'ont plus de tiret (`ed03a7e`, 23 novembre) : 269 lignes dans
  65 fichiers, site, QCM, outils, déployeur et réglages. Restent, volontairement, les tirets que le code cherche ou
  traite (`verifier_tirets.py`, `seances.py`, le rendu du livret, le classeur).
- **La fiche des capsules** (`docs/prompts/Capsules_du_cours_demo.md`) : les transcriptions des deux podcasts sont
  sans tiret (`f305154`, ponctuation seule) ; ses lignes 23 et 24 décrivent encore le contrôle de la v3 ; les scripts
  enregistrés gardent leurs tirets jusqu'au réenregistrement.
- Les pieds de page des skills signent « Mohamed EL AFRIT », sauf `creer-cours-template` (« Mohamed Amine EL
  AFRIT ») ; ARCHITECTURE, ligne 324, porte deux deux-points dans une phrase.
- **Les fiches de synthèse en PDF** coupent un mot en gras en fin de ligne : « contrainte » puis « s matérielles »
  (fiche du chapitre 1, section 1 ; `tools/generate_polycopies.py`). Relevé le 22 novembre, non corrigé.
- **`tools/generate_qcm_papier.py`** ne connaît que le français et l'anglais (le prompt 08 le dit) ; ses fichiers
  reprennent les tirets que la banque de la démo garde encore (lot S4).
- ✅ **Aucun fichier Word en ligne** (23 novembre, `133336d`, décision de l'auteur). Les six DOCX des fiches de la
  démo, restés sur le serveur après `ab70c18`, en sont retirés (`--purge` après son essai à blanc, qui ne listait
  qu'eux ; 404 en ligne). Le déployeur n'envoie plus aucun `.docx`, et `verifier_liens.py` signale un lien vers l'un
  d'eux.

**Le gabarit sans tirets** (D55, en cours) : réécrire sans tiret cadratin tout ce que l'apprenant lit. Le témoin
(chapitre 1, `ea1cc23`) est fait et son style validé. Depuis le 22 novembre (`1df056e`), `outils/verifier_tirets.py`
est vert : **aucun tiret dans `site/`**. Les cinq lots, faits (style du témoin, régénération des fichiers générés,
`verifier_tirets` à 0 par lot) :

- ✅ **S1 · les moteurs partagés** (fait le 21 novembre, `e8ea658`) : `ui-labels.js` (26), `interactions.js` (6), `podcasts.js` (6), `media.js` (2),
  `quiz.js` (1). Priorité : leur chrome s'injecte dans toutes les pages (« Before reading — … », le séparateur
  « titre — texte » des points de schéma). S'y rattache, pour le livret, `outils/polycopie/rendu.py` (ligne 977, le
  même séparateur de points de schéma).
- ✅ **S2 · les chapitres** (fait le 21 novembre, `14a944c`) : `02-structurer.html` (37), `03-multimedia.html` (37), sur le modèle du témoin.
- ✅ **S3 · les pages de ressources** (fait le 21 novembre, `617017d`) : `atelier` (40), `activites` (15), `about` (10), `polycopie` (10), `cours` (9),
  `index` (6), `glossaire` (5), `polycopies` (5), `podcasts` (4).
- ✅ **S4 · le QCM** (fait le 22 novembre, `1df056e`) : les pages d'examen, de correction, du tableau de bord et
  d'entraînement avec leurs jumelles, la banque, `qcm-core.js`, le squelette du QCM de `nouveau_cours.py` ; 61 tirets.
  Les cases vides disent « aucune » ou « none », « n.d. » ou « n/a ». La signature des CSV n'en dépend pas (essai du
  22 novembre, `ab70c18`). En chemin, la faute « encouragez à assumer » devient « encouragez-les » (`0b18516`).
- ✅ **S5 · les données** : `course-data.js` au lot S3 (`617017d`), `flashcards-data.js` avec le lot S4 (`1df056e`).

Puis, hors du champ de `verifier_tirets.py` (il ne lit que `site/`, html/js/css) : `prompts/` est fait au lot 7
(aucun tiret, `da73639`) ; `CLAUDE.md`, `docs/`, les skills et les textes qu'écrit `nouveau_cours.py` le 23 novembre
(`7b8a1ef`, `b7ced50`). Restent les exceptions voulues (les scripts enregistrés de la fiche des capsules) et ce qui
est noté plus haut (messages des outils, commentaires de `nouveau_cours.py`).

Les deux défauts de `media.js` relevés le 26 octobre sont réglés : les fenêtres des diapositives et de l'infographie
parlent la langue de la page (`150f25d`), et `media.js` ne demande plus que les médias déposés (`0732822`).

À proposer à l'auteur, puis à corriger dans un commit séparé (`CLAUDE.md` § 2, jamais en silence) :

- `site/assets/js/ui-labels.js`, `nav.reinitialiserConfirme` : « Réinitialiser votre progression (chapitres
  terminés) ? » a une espace ordinaire avant le point d'interrogation, là où il faut une insécable.
- Même fichier, en anglais, `controle.placeholder` : « even unsure » pour « even if unsure ».

Relevés le 1er novembre :

- **L'info-bulle du glossaire et la liste de lecture ne suivent pas la bascule de langue d'une page `data-tr`** :
  `glossaire-tooltip.js` lit la langue une fois, au chargement (sa définition reste dans cette langue), et
  `playlist.js` garde ses libellés ; aucun des deux n'écoute `tpl:langchange`. Sans effet en site miroir, où chaque
  page a sa langue ; visible dans la démonstration, qui est en `data-tr`.
- **`verifier_i18n.py` ne reconnaît que l'appel `T('clé')`** : 58 clés passent pour « jamais appelées » (43 au
  26 octobre). 36 sont appelées autrement (le `t(clé, défaut)` de `media.js`, une clé passée en variable ou à une
  fonction d'aide), 6 sont construites par `compteur()` (`erreurs.compte1`…) ; 16 restent à démêler, construites ou
  mortes (`etapes.termine`, `flash.acquis`, `flash.compteARevoir`…). Apprendre ces chemins au contrôle, puis retirer
  les clés mortes avec l'accord de l'auteur.
- **Les titres d'onglet d'un cours monolingue** restent bilingues sur les pages de ressources (« Glossaire —
  Glossary », « Sommaire du cours — Course contents ») : `nouveau_cours.py` ne doit garder que la langue du cours
  (relevé le 26 octobre).

Relayés par le cours de veille (3 novembre), vérifiés sur place le 6 novembre. Les deux premiers sont faits (lot 6,
`6e6179c`) ; les trois autres restent à proposer avant de corriger :

- ✅ **Le menu latéral s'annonce et se ferme au clavier** (`navigation.js`) : `aria-expanded` (vrai sur grand écran,
  sur téléphone seulement quand la colonne est ouverte), `aria-controls`, et Échap qui referme et rend le focus au
  bouton — fait au lot 6, vérifié au navigateur. Cours de veille, `1277986`.
- ✅ **Les durées des fragments sont insécables** (`generer_fragments.py`, `duree()`) : l'insécable entre le nombre
  et l'unité et avant les minutes — fait au lot 6. Cours de veille, `165f574`.
- **Le livret coupe les dates « AAAA-MM-JJ »** : le modèle de date porte des traits d'union insécables, et dans une
  colonne étroite Word coupait au milieu (« AAAA-MM-J », puis « J »). Rendre ordinaires les tirets de ce seul modèle
  dans le livret (`polycopie/rendu.py` : `MODELE_DATE`, `TIRET_INSECABLE`) et comparer les deux tirets à l'identique
  dans `polycopie/controles.py` (`_norm`). Cours de veille, D49, `bcc373f` — à vérifier à la reprise.
- **Un fragment peut vivre dans un bloc d'une autre langue** : `generer_fragments.py`, `contextes()`, pourrait suivre
  aussi l'attribut `lang` d'un élément (une copie modèle en anglais dans une page française), plus seulement
  `data-tr` ; le `lang` de `<html>` reste ignoré, à dessein. Cours de veille, D51, `553f2b1` — à vérifier à la
  reprise.
- **« Où en parle-t-on ? » ne lit ni les exercices ni les corrections** : `glossaire_emplois.py` ne compte pas un
  terme employé seulement dans les données d'un exercice (script de page) ou dans une page de correction ; il paraît
  alors inemployé. À documenter, ou à corriger, avant d'arbitrer un terme. Cours de veille, relevé le 1er novembre.

Un point relayé le 3 novembre ne demande rien : l'accord du bilan d'un QCM d'entraînement. Le gabarit n'a pas ce
moteur, et son propre bilan (`qcm-core.js`, `entrainement.html`, dashboard) ne pose aucun mot pluriel après un nombre
(vérifié le 6 novembre). Si ce défaut apparaît un jour, le motif est celui des compteurs `x.compte1` / `x.compteN`.

Plus mineurs :

- `deploiement/destination.exemple.json` donne pour adresse d'exemple `https://exemple.org/…`, un domaine qui
  n'est pas réservé : passer à `example.org`, comme le livret.

## 🧩 Candidats repris des cours, à décider avec l'auteur

**Le 21 novembre, l'auteur a retenu dans le grand chantier** (ci-dessus) : les filières, les illustrations par Codex,
l'école (séances, Yparéo, Livrables), la Boîte à outils, les Modèles pas à pas, la correction des QCM et ses
garde-fous, la bibliographie, la vitesse audio partagée et les simulateurs verrouillés. Les autres candidats restent
ci-dessous.

Relevés le 31 octobre dans le cours de veille technologique (`C:\projets\Cours\Cours_CDWFS_ASRC_Veille_Techno`) et
le cours d'étude d'avant-projet (`C:\projets\Cours\Cours_EADL_ERIS_Etude_Avant_Projet`). Ce sont des nouveautés, pas
des défauts : chacune demande l'accord de l'auteur et, le plus souvent, un bloc de `nouveau_cours.py`.

Pour le site :

- **Un bloc « filières »**, pour un cours suivi par deux publics : la bascule de filière (`filiere.js`,
  `filiere.css`) ; tant que l'apprenant n'a pas choisi, les deux versions s'affichent.
- **L'indice de longueur dans les chapitres** : les contrôles du gabarit le mesurent dans les banques de QCM, pas dans
  les points de contrôle ni dans les scénarios (`RDCX.checkpoint`, `RDCX.branch`) ; le cours de veille le fait
  (`generer_correction_qcm.py`, `indice_chapitres`, sa décision D42). Depuis le 6 décembre (`662f397`), la
  règle est écrite pour toute question à choix (la bonne réponse sous 110 % de la plus longue des mauvaises, en
  caractères, prompt 15) ; le contrôle reste à reprendre, du cours de veille ou d'un autre cours (« Ouvert », les
  contrôles valables pour tout cours).
- **Les illustrations** : un emplacement réservé tant que l'image n'est pas produite (`.illu`, « Illustration à
  venir », cours de veille) ; des cartes de chapitre illustrées (cours d'avant-projet).
- **Un bouton « Copier »** sous les prompts donnés à l'apprenant (`copier.js`, cours de veille).
- **Des titres sans `&nbsp;` dans la liste de lecture.** ✅ `generer_playlist.py --essai` est fait le 6 décembre
  (`662f397`) : appelé ainsi, l'outil n'écrit plus rien, et il refuse une option inconnue.
- **La page du glossaire** du cours de veille (`glossaire-page.js`, `glossaire.css`) et ses sections dans le menu de
  gauche (`data-menu-sections`).
- **Les durées de lecture calculées** (D54, `165f574`) : `outils/durees_lecture.py` compte les mots des
  `content-section` des chapitres français (hors scripts, boutons, `sr-only`, SVG et blocs d'une autre filière),
  150 mots/min, arrondi, au moins 1 min, puis `referentiel.DUREES = durees()`. Le gabarit écrit `DUREES` à la main
  (`{"1": 30, …}`) et `nouveau_cours.py` le vide pour un cours créé. Les noms de filière (`only-cdwfs`, `only-asrc`)
  sont propres au cours — à lire dans la configuration, ou à retirer si le gabarit n'a pas de filières.

Nouveaux générateurs, repris du cours de veille (2 et 3 novembre), à décider :

- **Des corrigés en composants** (D51, D52) : `outils/corriges_composants.py` rend des blocs Markdown structurés
  (en-tête, encadré du dépôt, sommaire, l'essentiel, journal, source notée critère par critère, synthèse d'IA triée,
  étapes, document, diapositive 16:9, question du jury…) ; `outils/publier_corrections_livrables.py` les publie dans
  une zone protégée (fragments remplis, typographie française hors `lang="en"`) ; `corriges.css` n'emploie que la
  charte. Leçon générique déjà bonne à savoir : une page hors gabarit qui masque du texte avec `.sr-only` doit porter
  la règle elle-même, `interactions.css` n'y étant pas chargé (`publier_correction_eb.py`, `6516128`). Candidat à un
  bloc « corrigés ».
- **Les modèles des livrables** (D22, D53, `7963aac`) : `outils/generer_modeles.py` et `outils/modeles_fr.py`
  fabriquent les modèles Word et Excel en français et en anglais, contrôlés (intitulés exacts, aucun nom, propriétés
  vides, pas de mode de compatibilité) ; `--livrable` ne refabrique qu'un livrable, car refabriquer change les dates
  internes et renverrait tous les fichiers au serveur. Le gabarit n'a pas de générateur de modèles. Candidat à un
  bloc « modèles ».

Pour le polycopié (la fiche du cours de veille, `outils/livret.py`, en montre les clés) :

- un glossaire réduit aux termes que le livret emploie (`glossaire`) ; les pages du cas et des livrables autour des
  chapitres (`parties`) ; des phrases qui ne valent qu'à l'écran (`ecran_seul`) ; un livret par filière
  (`filieres`) ;
- une présentation de l'auteur proposée, que seul le témoin imprime tant qu'elle n'est pas validée
  (`presentation_a_valider`) ;
- de nouveaux types d'encadrés, des pages de notes, des QR codes vers les réponses des points de contrôle et vers
  les flashcards ;
- les interdits du cours contrôlés dans le texte du livret (`controles.regles`, ses `motifs`) — le module 02 promet
  déjà ce contrôle —, et des contrôles du PDF.

Relevés le 6 novembre dans le cours d'étude d'avant-projet, après le lot « règles » (`JOURNAL.md`) :

- ✅ **La chaîne du polycopié** — fait au lot `9fc7dbc` (7 novembre, cf. `JOURNAL.md`) : les capsules à venir (D56),
  `couper_titre` « Libellé : sujet », les capitales qui gardent l'accent, les puces « ◦ » au second niveau, et les
  libellés du livret (mentions, copyright, marge, TOC, index, couverture) sans tirets. Restent, au lot « gabarit sans
  tirets », le chrome que `fc09f26` ne touchait pas (légende de podcast, puces de schéma) et le corps des pages.
- **Les outils** : le report des transcriptions par la ponctuation seule, qui refuse si un mot change ; la liste de
  l'essai à blanc reconstituée depuis git ; le relevé des tirets des banques du QCM, remis à l'auteur.
- **L'évaluation** : des banques d'entraînement distinctes de celles de l'épreuve, comparées automatiquement (le
  module 05 tire aujourd'hui le QCM papier de la banque publiée du site).
- **Les blocs** : la correction protégée par filière, avec une capsule par partie ; la bibliographie publiée et
  vérifiée ; la Boîte à outils (fiches méthode, quiz, modèles, capsules) ; les modèles pas à pas (captures annotées) ;
  la méthode des séries par lots (témoin, lots confiés à des agents, intégration, recette, mise en ligne).

Non repris :

- Les exclusions plancher du déployeur du cours d'avant-projet (`*.md`, prises archivées) : sans objet dans le
  gabarit, qui ne suit aucun `.md` sous `site/` et range ses témoins audio dans `outils/quarantaine/` ; le déployeur
  n'envoie déjà que les fichiers de `site/` suivis par Git.
- Le correctif anglais de `lecture.py` (le rapport de section) : il porte sur un composant propre au cours.

Gardés en note, pour le jour où ces générateurs viendraient au gabarit (il n'a ni l'un ni l'autre) : les livrets
papier sur deux colonnes (D56 du cours de veille, `generer_evaluations_papier.py`) et la marque `{fr:…}` des QCM
anglais, rendue `<span lang="fr">` (`qcm/qcm_commun.py`).

## 🔗 Ouvert — dans les cours créés depuis le gabarit (hors de ce dépôt)

- **Tout cours créé avant le 6 décembre** compte les phases du tronc de 0 à 14 et parle d'« étape zéro » : sa
  phase N est la phase N + 1 du tronc actuel, et son étape zéro, l'amorçage. Il n'a ni le prompt de reprise créé à
  remplir, ni les cinq règles reportées le 6 décembre dans son `CLAUDE.md`, ni la signature des documents dans ses
  outils ; elles s'y reportent à la main, avec l'accord de l'auteur.
- **Tout cours créé avec le polycopié avant le 7 décembre** (`93c6993`) a la chaîne du livret d'avant ce report :
  ni `parties`, ni `corrections`, ni `copyright` et `usage`, ni le contrôle de la marge. Une correction repliée de
  ses pages s'y imprime. La chaîne se recopie depuis le gabarit (module 02, section 8), sa fiche gardée et
  complétée, avec l'accord de l'auteur. Le cours dont vient le report a déjà ces retouches dans la sienne.
- **Tout cours créé avant le 13 décembre** (`4b8b322`) écrit le titre de ses encadrés dans leur couleur, sous
  4,5 pour 1 sur leur fond, sauf le repère juridique en thème clair. Les trois retouches (`main.css`,
  `components.css`, `outils/verifier_contraste.py`) s'y reportent à la main, avec l'accord de l'auteur. Le cours
  dont vient le report les a déjà.
- **Le cahier de texte et le classeur d'import d'un cours créé avant le 13 décembre** (`ab66ab8`) restent hors de
  Git. Son `.gitignore` et son `.gitattributes` se reprennent du gabarit, avec l'accord de l'auteur, puis
  `git add --renormalize` passe sur les deux fichiers texte s'ils ont été versionnés sans la règle. Le cours dont
  vient le report l'a déjà fait.
- **Tout cours créé avant le report de Q102** (`aa32599`) garde « Un `.docx` reste sur le poste » dans son
  `CLAUDE.md`, sans dire que le Word du livret complet est versionné : les deux précisions s'y reportent à la main,
  avec l'accord de l'auteur.
- **Tout cours créé entre le 14 octobre et le 7 décembre** (`8580e8b`) a un `CLAUDE.md` renuméroté, dont le § 3
  s'intitule « Ce qui ne se modifie pas à la main » : ses renvois « CLAUDE.md, § 4 », « § 6 » ou « § 7 » mènent une
  section trop loin. Son § 3 se remplace à la main par « Reprendre le travail sur ce cours », et les sections
  suivantes reprennent les numéros du gabarit, avec l'accord de l'auteur. Un cours créé avant le 14 octobre n'a pas
  ce décalage : aucune section de `CLAUDE.md` n'était alors réservée au gabarit.
- **Cours de gestion de projet (MOE), CDWFS et ASRC** (`C:\projets\Cours\Cours_CDWFS_ASRC_Gestion_de_Projet_MOE`,
  préparé par l'auteur) : `Doc_Reference/` contient deux secrets parmi les documents, jamais ouverts,
  `elevenlabs.json` et `Templates/Mot de passe.txt`. À retirer de `Doc_Reference/` par l'auteur (le cours recevra
  sa propre copie du fichier `elevenlabs.json`, celle du gabarit) ; d'ici là, le prompt de lancement les nomme. Le
  gabarit n'exclut de Git que `sources/` : le prompt du générateur fait exclure `Doc_Reference/` avant `git init`.
  Créé le 22 novembre à 22 h 13, avant les quatre points du lot 7 (`ab70c18`) : il a les anciens prompts 08 et 06b,
  `tools/generate_qcm_papier.py` et `tools/generate_polycopies.py` à tirets, des DOCX de fiches publiés ; ni les
  documents ni les skills à jour du 23 novembre (`7b8a1ef`, `d3eeddc`, `782131c`). À reprendre si l'auteur le veut.
- **Cours d'étude d'avant-projet CDWFS et ASRC** (`C:\projets\Cours\Cours_CDWFS_ASRC_Etude_Avant_Projet`) : son
  `.rgignore` n'exclut ni `outils/qcm/banque_cdwfs.py` ni `banque_asrc.py`, probablement les banques de l'épreuve
  d'après leur nom (jamais ouvertes ; le dépôt est privé). À ajouter dans ce cours, avec l'accord de l'auteur
  (CLAUDE.md, § 2).
- **Cours de veille technologique** (`C:\projets\Cours\Cours_CDWFS_ASRC_Veille_Techno`) : sa liste « Remontées pour le
  gabarit » (`TODO.md`) peut se mettre à jour — dix de ses treize remontées sont dans le gabarit ; restent la bascule
  de filière, les titres sans `&nbsp;` de la liste de lecture (son `--essai` est fait le 6 décembre) et l'indice de
  longueur, candidats ci-dessus. Dans son dépôt, avec l'accord de l'auteur.
- **Cours UML · C4 · BPMN · EPC** (`C:\projets\Cours\Cours_UML_C4_EPC_BPMN`, en blocs `data-tr`) : le libellé du
  bouton ♿ (`site/assets/js/accessibility.js`, ligne 69 : correctif `299c203`) ; les sous-titres de ses pages
  activités, atelier, sommaire, glossaire, fiches et de son chapitre 3, écrasés par celui du cours à sa création
  (`c81717f`) ; le passage au site miroir, une fois son français stable.
- **Cours CDWFS** : le seuil d'apparition des sections longues (`animations.js`, `threshold: 0.08` ; correctif
  `f80bd8b`, relevé le 25 octobre) ; un correctif a été lancé le 26 octobre dans une autre session : à vérifier.
- **Cours d'architecture logicielle** (le cours de référence) : deux commentaires de sa chaîne du polycopié à
  corriger ; son registre (`TODO.md`) les détaille.
- **Cours d'étude d'avant-projet** (`C:\projets\Cours\Cours_EADL_ERIS_Etude_Avant_Projet`) : son mode d'emploi de
  l'import (`import-application/README.md`, réglage 2) fait cocher « facultatif » sur les versions de travail
  pour les sortir de la moyenne. Dans l'application, cette case (« Livrable bonus, facultatif ») les rend non dues,
  et un étudiant qui ne les rend pas sort du compteur des manquants ; la moyenne, elle, ne compte que les
  livrables notés (relevé le 22 novembre dans le guide et le code de l'application). À proposer à l'auteur, dans
  son dépôt.
- **Tout cours créé avant le 25 octobre** n'a ni les outils du site miroir, ni les interdits, ni les fragments, ni
  « Où en parle-t-on ? », ni la page Podcasts, ni le polycopié : chaque module (`prompts/modules/`) dit comment les
  ajouter à un cours existant. **Tout cours créé avant le 1er novembre** n'a pas les corrections des lots 1 à 4 ni
  la liste des médias : `JOURNAL.md` les détaille fichier par fichier.

## ❓ À décider avec l'auteur

L'ordre de la suite, la recette complète et la relecture de la documentation sont tranchés par le grand chantier
(lots 11 et 12). Restent :

- la voix et l'accent des pistes arabes, que rien ne fixe encore (`prompts/modules/01-langues.md`, section 4) : à
  trancher avant l'enregistrement de la capsule arabe du chapitre 1 (lot 9) ;
- le répertoire distant de la démo, au lot 12 (l'adresse publique est décidée) ;
- la typographie française des pages : une espace ordinaire précède souvent le deux-points, qui peut alors commencer
  une ligne à 375 px (relevé au chapitre 1) ; à proposer avant de corriger (§ 2) ;
- les modèles de l'atelier (prompt 11) : depuis le 23 novembre, les DOCX se remettent hors du site et les XLSX
  restent téléchargeables, la décision ne visant que les fichiers Word ; à étendre aux XLSX si l'auteur le souhaite ;
- à faire par l'auteur : supprimer la seconde copie `C:\projets\template_cours`, qui ne garde plus que deux anciens
  fichiers ElevenLabs et un cache de polycopié.

## 📌 Conventions

Celles du § 2 de `CLAUDE.md`, en particulier : commits au seul nom de l'auteur, sans mention d'outil ; une question à
la fois, cliquable, la recommandation d'abord ; accord avant de commiter et de pousser — **ce dépôt est public** :
pousser, c'est publier ; secrets jamais lus ; un exemple avant toute série.
