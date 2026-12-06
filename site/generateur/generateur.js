/* =================================================================
   generateur.js : le générateur du prompt de lancement d'un cours (lot 8).

   Une page locale, ouverte d'un double clic (file://), hors de site/ et jamais recopiée dans un cours ; sa copie
   publiée (site/generateur/, outils/publier_generateur.py) vit dans une zone protégée par mot de passe du site de
   démonstration (décision de l'auteur du 23 novembre 2026). Elle lit les valeurs habituelles de l'auteur dans
   valeurs.local.js (ignoré par Git, sans aucun secret) et fabrique le prompt de lancement : il renvoie au tronc et
   aux modules du gabarit par leur chemin, pour rester à jour quand ils changent, avec le bloc de paramètres du tronc
   rempli (décisions de l'auteur du 21 et du 22 novembre 2026). Un dossier de cours déjà préparé garde ses documents
   en place, exclus de Git et des recherches.

   Le premier usage réel (le cours de gestion de projet MOE, 22 novembre 2026) a fixé le reste. Les chemins Windows
   passent aux barres obliques et deviennent relatifs au dossier du cours. Les consignes de l'auteur vont en prose,
   jamais dans les valeurs du YAML, où Claude les aurait prises pour des données. Les secrets connus se nomment. Les
   incohérences (promotion, bloc, module) et un Jour 1 proche s'annoncent dans la page et dans le prompt.

   La refonte du 4 décembre 2026 reprend ce que ce cours a appris ensuite. La pédagogie que l'auteur veut
   (orientation pratique, page du fil rouge, modèles et guides pas à pas, schémas des processus, labo, corrections
   à deux niveaux, relecture adverse) et sa façon de travailler (séries enchaînées après le témoin, synchronisation
   pour son autre poste, aucun mot coupé, débit naturel des capsules) passent en prose dans le prompt, cochées
   d'après ses habitudes : un nouveau projet Claude Code ne connaît pas encore ses préférences. Le prompt déduit ce
   qui peut l'être (le répertoire distant d'après l'adresse publique, le dépôt d'après une adresse GitHub, le RNCP,
   le bloc, le module et le titre d'après le nom de la fiche module), fait lire en détail le dossier du fil rouge,
   et traite les sujets d'épreuve comme une source d'attentes, jamais de contenu. Un cours préparé (cours_prepare,
   dans valeurs.local.js) ouvre la page déjà remplie, sur ce poste comme sur un autre.

   Le registre du cours suivant (5 décembre 2026) a relevé les questions que le prompt faisait encore poser. La page
   les fait trancher d'avance : ce qui doit être prêt pour le Jour 1, le travail demandé avant, le cas des exemples
   et des mini-exercices, la frontière avec l'épreuve, le mode de travail et la notation, l'outil du TP, les sources
   sans ouvrage fourni, les informations d'école données plus tard, le format du QCM papier et le moteur de
   l'entraînement. Rempli, un choix remplace dans le prompt la question ou le point à trancher qu'il règle, et passe
   sous « Ce que l'auteur a déjà tranché » ; vide, la question reste, comme avant.

   Le report du 6 décembre 2026 (consignes M7 à M11 de ce registre) ajoute deux rappels de la façon de travailler, le
   prompt de reprise et la signature des documents remis aux étudiants, et trois choix de l'audio : la couverture des
   pistes qui accompagnent la démarche, leur calendrier et leur durée. Les phases du tronc se comptent désormais de 1
   à 15, et son étape zéro s'appelle l'amorçage : aucune numérotation ne commence à zéro.

   Le report suivant, le même jour (Q28 à Q63 sauf Q32, et M12 à M15 du même registre), fait de la relecture
   adverse une lecture en deux passes, placée avant l'audio, ajoute l'avis de deux experts dans chaque question,
   fait remettre le prompt de report par la session du cours elle-même, et coche le polycopié par défaut : le
   livret de la langue racine commence dès l'arrêt du contenu.

   construirePrompt() et verifications() sont des fonctions pures : node peut les tester sans navigateur.
   ================================================================= */
(function (racine) {
  'use strict';

  var PALETTES = ['marine', 'emeraude', 'prune', 'ardoise', 'bordeaux'];

  // Les modules du gabarit, dans l'ordre de prompts/modules/.
  var MODULES = [
    { cle: 'langues', fichier: '01-langues.md' },
    { cle: 'polycopie', fichier: '02-polycopie.md' },
    { cle: 'podcasts', fichier: '03-podcasts-notebooklm.md' },
    { cle: 'audio', fichier: '04-audio-elevenlabs.md' },
    { cle: 'evaluations', fichier: '05-evaluations.md' },
    { cle: 'tp', fichier: '06-tp-correction.md' },
    { cle: 'ecole', fichier: '07-ypareo-livrables.md' },
    { cle: 'deploiement', fichier: '08-deploiement.md' },
    { cle: 'complements', fichier: '09-complements.md' },
    { cle: 'codex', fichier: '10-codex.md' }
  ];

  // La pédagogie que l'auteur demande d'un cours à l'autre (cours de gestion de projet, novembre et décembre 2026 :
  // étude de cas, modèles pas à pas, labo, correction des QCM à deux niveaux, relecture adverse ; puis, le
  // 5 décembre, le cours général et la rubrique des modèles). Chaque case cochée devient une consigne en prose ; aucune
  // ne contient de chemin à espaces, ce qui permet de la plier à la largeur du prompt.
  var PEDAGOGIE = [
    { cle: 'general', texte: 'Un cours général. Les titres des chapitres et la démarche restent généraux, sans le ' +
      'nom du cas : le cours enseigne le domaine et ses bonnes pratiques, valables hors du fil rouge. Les exemples ' +
      'et les illustrations viennent du fil rouge, et le TP s\'y applique.' },
    { cle: 'pratique', texte: 'L\'orientation pratique. Chaque partie suit le même pas : l\'essentiel de la ' +
      'théorie, en bref ; un exemple commenté ; un mini-exercice corrigé en détail, sur un cas voisin ; puis ' +
      'l\'application au fil rouge, avec un modèle, un outil ou une méthode de professionnel, dont la correction ne ' +
      'vit que dans la zone protégée. La rédaction reste humaine et progressive. Chaque notion part de ce que ' +
      'l\'étudiant sait déjà, et un débutant suit sans décrocher.' },
    { cle: 'page_fil_rouge', texte: 'La page du fil rouge. Elle décrit le cas en détail, son contexte et ce qui est ' +
      'demandé à l\'étudiant, puis ce que l\'épreuve certifiante évaluera (compétences, livrables, critères, format), ' +
      'sans jamais en donner l\'énoncé ni les données.' },
    { cle: 'modeles', texte: 'Les modèles et les outils. Chaque livrable a son modèle professionnel et son guide pas ' +
      'à pas (captures repérées, capsule) ; quand il se calcule, un outil téléchargeable l\'accompagne (classeur ' +
      'Excel, fiche Word), relu comme une page du cours.' },
    { cle: 'modeles_document', texte: 'La rubrique « Modèles de document ». Une page du menu liste chaque modèle de ' +
      'document que le cours fait remplir, avec son usage et des liens vers les endroits du cours et du TP qui en ' +
      'parlent. Les modèles Word et Excel du TP s\'y téléchargent, vierges, sans réponse ni formule qui calcule un ' +
      'résultat : c\'est l\'exception que l\'auteur a faite le 5 décembre 2026 à la règle « Aucun fichier Word en ' +
      'ligne » de CLAUDE.md, à écrire dans le CLAUDE.md du cours. La page, la génération des modèles et leur envoi ' +
      'par le déployeur se reprennent d\'un cours de référence qui les a (module 06).' },
    { cle: 'schemas', texte: 'Les schémas des processus. Les processus du domaine et leurs bonnes pratiques se ' +
      'dessinent appliqués au fil rouge, et chacun s\'explique élément par élément pour un débutant.' },
    { cle: 'labo', texte: 'Le labo. Là où une notion se calcule ou se manipule, un simulateur ou un labo interactif ' +
      'la fait pratiquer, avec ses scénarios et ses capsules ; ses chiffres viennent du référentiel.' },
    { cle: 'explications', texte: 'Les corrections expliquées. Chaque question à choix a deux niveaux ' +
      'd\'explication, rapide puis détaillée pour un débutant, et chaque mini-exercice a sa correction pas à pas.' },
    { cle: 'relecture', texte: 'La relecture adverse. Après les évaluations et avant l\'écriture des pistes ' +
      'audio, des relecteurs qui n\'ont pas écrit les passages relisent l\'ensemble (chapitres, TP, correction, ' +
      'évaluations) en deux passes : d\'abord en expert du domaine, pour que les informations soient justes et à ' +
      'jour, puis en étudiant débutant, pour que tout se comprenne à la première lecture. Ils cherchent aussi les ' +
      'règles qui se contredisent d\'un support à l\'autre (chapitre, fiche, modèle, TP). Leurs constats ' +
      'reviennent à l\'auteur avant toute correction (prompts/04_relecture_pedagogique.md).' }
  ];

  // Sa façon de travailler, que les mémoires d'un projet gardaient et qu'un nouveau projet ignore. Une préférence
  // liée à un module ne vaut que s'il est actif. Quatre du 5 décembre 2026 (situer, question_outil, reprise,
  // registre) rappellent des règles que le tronc et CLAUDE.md portent désormais, comme les deux du report du
  // 6 décembre (prompt_reprise, signature) et celle du report suivant (avis_expert, M13). La cinquième du
  // 5 décembre (phases) est un accord durable, comme synchroniser et mise_en_ligne : elle remplace une question
  // que CLAUDE.md fait poser.
  var PREFERENCES = [
    { cle: 'enchainer', texte: 'Une série (chapitres, capsules, pages, traductions) commence par un témoin validé, ' +
      'puis va jusqu\'au bout sans question entre ses éléments, avec un seul compte rendu et une seule question à ' +
      'la fin. Une question ne se pose que pour une décision qui ne se déduit ni des documents ni des décisions ' +
      'déjà prises.' },
    { cle: 'phases', texte: 'Les phases du tronc s\'enchaînent dans leur ordre, sans demander par quoi continuer : ' +
      'seuls les STOP et les témoins attendent l\'accord de l\'auteur. Un point ouvert va dans TODO.md et se ' +
      'tranche à la phase qui l\'attend. C\'est un accord durable de l\'auteur, qui remplace entre deux phases ' +
      'la question de fin d\'étape que CLAUDE.md fait poser.' },
    { cle: 'situer', texte: 'Chaque compte rendu situe le travail dans les phases du tronc (la phase faite, celle ' +
      'en cours, la suivante), dès la phase 1, et docs/02-Etat-d-avancement.md en tient la liste dès sa création, à ' +
      'l\'amorçage.' },
    { cle: 'synchroniser', texte: 'L\'auteur travaille sur deux postes. Après chaque production (page, outil, ' +
      'livret, audio, registre), commite à son seul nom et pousse sur le dépôt privé, sans attendre la fin de la ' +
      'série, et dis que c\'est poussé. C\'est un accord durable de l\'auteur, qui remplace pour ce dépôt privé la ' +
      'question avant chaque commit et chaque push. Ce que Git exclut exprès (cahiers de texte avec identifiants, ' +
      'imports Livrables, témoins audio) n\'y va jamais : envoie-le à l\'auteur à chaque régénération.' },
    { cle: 'mise_en_ligne', module: 'deploiement', texte: 'Après chaque étape publiable, mets en ligne sans ' +
      'redemander. C\'est un accord durable de l\'auteur, qui remplace la question avant chaque mise en ligne ; ' +
      'l\'essai à blanc, sa comparaison avec git, le nouvel essai à zéro et le contrôle en ligne restent ' +
      'obligatoires. Aucune suppression en ligne ni --purge sans son accord explicite.' },
    { cle: 'question_outil', texte: 'Toute question à l\'auteur passe par l\'outil de question à options ' +
      'cliquables, ta recommandation en premier, validations de phase et simples demandes de poursuivre comprises ; ' +
      'aucune ne se pose seulement dans le texte.' },
    { cle: 'avis_expert', texte: 'L\'avis de deux experts dans chaque question, règle de CLAUDE.md. Toute ' +
      'question à l\'auteur porte l\'avis d\'un expert du domaine de ce cours et celui d\'un expert en ' +
      'pédagogie, deux rôles que tu endosses. Elle dit en peu de mots le contexte et le problème, la pratique du ' +
      'métier, ce qui aide un débutant à comprendre et à retenir, et les conséquences de chaque proposition ; la ' +
      'recommandation, en premier, se justifie par l\'un et par l\'autre. L\'essentiel tient dans la question ' +
      'cliquable, que l\'auteur voit parfois seule.' },
    { cle: 'question_repetee', texte: 'L\'auteur suit parfois le travail depuis un autre appareil, où les boutons ' +
      'ne s\'affichent pas toujours. La question de fin d\'étape s\'écrit donc aussi en clair dans le message.' },
    { cle: 'mot_coupe', texte: 'Aucun mot coupé en fin de ligne, dans le livret comme dans les documents. Ni ' +
      'césure (Word, CSS) ni mot composé coupé (trait d\'union insécable U+2011 dans le livret), et chaque PDF se ' +
      'contrôle.' },
    { cle: 'signature', texte: 'Les documents remis aux étudiants (modèles, fiches, livret, QCM papier) sont signés ' +
      'du nom de cours.auteur, celui du pied de page du site : leur texte et leurs propriétés (auteur, dernier ' +
      'modificateur, description) portent ce nom. Les modèles se présentent en outre comme semblables aux ' +
      'documents professionnels utilisés en entreprise, tirés de l\'expérience de l\'auteur et adaptés pour des ' +
      'raisons pédagogiques. Rien de publié ne dit qu\'un script les produit, et aucune propriété ne nomme un outil ' +
      'de fabrication (règle de CLAUDE.md, outils/proprietes_documents.py).' },
    { cle: 'debit_audio', module: 'audio', texte: 'Les capsules gardent le débit naturel d\'Eleven v4, sans ' +
      'ralentissement après coup (choix de l\'auteur, après l\'écoute d\'un témoin en trois versions). Avant une ' +
      'série, mesure le crédit ElevenLabs restant sans rien afficher de la configuration.' },
    { cle: 'reprise', texte: 'La documentation de reprise (README.md, guide de maintenance, index des documents dans ' +
      'docs/00-Lisez-moi.md) s\'écrit dès la phase 3 et se tient à jour à chaque phase : un repreneur relance et ' +
      'fait évoluer le cours sans l\'auteur.' },
    { cle: 'prompt_reprise', texte: 'Le prompt de reprise, règle de CLAUDE.md. docs/prompts/01-Prompt-de-reprise.md, ' +
      'que nouveau_cours.py crée à remplir, se remplit dès l\'amorçage et se tient à jour avec l\'état du travail, ' +
      'aux moments convenus au cadrage. Il renvoie aux documents de suivi sans les recopier, ne répète pas ' +
      'CLAUDE.md, et donne l\'état exact du travail et la première action. La session qui s\'arrête crée elle-même ' +
      'la suivante quand l\'outil le permet, lui transmet ce prompt, puis dit à l\'auteur ce qu\'elle a transmis.' },
    { cle: 'registre', texte: 'Le registre pour le gabarit, règle de CLAUDE.md. Chaque question posée à l\'auteur, ' +
      'chaque point resté imprécis et chaque changement qu\'il demande se notent le jour même dans ' +
      'docs/Registre-pour-le-gabarit.md, avec la réponse et leur destination dans le gabarit ; ceux des phases 1 ' +
      'et 2 s\'y reportent dès sa création, à l\'amorçage. Ils passent au gabarit par un prompt de report écrit ' +
      'dans docs/prompts/, optimisé et détaillé, qui nomme les seuls fichiers du cours à lire. La session du cours ' +
      'le remet elle-même à la session du gabarit liée à la sienne, ou en crée une, où le report se fait, puis ' +
      'dit à l\'auteur ce qu\'elle a transmis ; l\'auteur ne le colle que si l\'outil ne permet pas de le ' +
      'remettre. Le gabarit se modifie dans sa propre session : la session du cours ne modifie ni ne commite ' +
      'jamais le gabarit, et note au registre les hachages des commits du report.' }
  ];

  // Ce que l'auteur tranche d'avance, au lieu de se le faire demander au cadrage (registre d'un cours, 5 décembre
  // 2026). Chaque valeur d'un choix de la page (index.html) a ici sa consigne pour le prompt ; un choix vide garde la
  // question. La répartition du QCM papier n'est qu'un morceau de phrase, repris dans la consigne du QCM papier.
  var CHOIX = {
    pret_jour1: {
      jour1: 'Ce qui doit être prêt pour le Jour 1 : le Jour 1 complet ; les jours suivants se préparent ensuite.',
      langue_racine: 'Ce qui doit être prêt pour le Jour 1 : tout le cours dans la langue racine (chapitres, TP, ' +
        'modèles, outils et QCM de tous les jours), en ligne dès le Jour 1. Le polycopié de la langue racine se ' +
        'fait dès l\'arrêt du contenu, pendant l\'enregistrement des pistes, sans retarder la mise en ligne ; les ' +
        'traductions suivent, après la session.',
      minimum: 'Ce qui doit être prêt pour le Jour 1 : le strict nécessaire du Jour 1.'
    },
    avant_jour1: {
      aucun: 'Le travail avant le Jour 1 : aucun. Aucune page ni aucun message ne demande quoi que ce soit aux ' +
        'étudiants avant le Jour 1 ; les installations se font en séance, au début du TP, avec le temps qu\'elles ' +
        'prennent. Signale à l\'auteur le risque d\'un téléchargement collectif sur le réseau de la salle.',
      installation: 'Le travail avant le Jour 1 : une installation, décrite pas à pas sur le site avec ce qu\'elle ' +
        'demande au poste de l\'étudiant.',
      lecture: 'Le travail avant le Jour 1 : une lecture, que l\'accueil du site désigne.'
    },
    exemples: {
      fil_rouge_hors_tp: 'Les exemples et les mini-exercices. Les exemples commentés et les illustrations portent ' +
        'sur une partie du fil rouge que le TP ne traite pas, et aucun ne donne un résultat du TP ; les ' +
        'mini-exercices portent sur un cas voisin fictif, du même secteur ; le TP, sur sa propre partie du fil ' +
        'rouge. Le cours montre ainsi la méthode sans souffler les réponses du TP.',
      cas_voisin: 'Les exemples et les mini-exercices portent tous sur un cas voisin fictif, du même secteur que le ' +
        'fil rouge ; seul le TP s\'applique au fil rouge.',
      hors_secteur: 'Les exemples et les mini-exercices portent sur un cas hors du secteur du fil rouge ; seul le ' +
        'TP s\'applique au fil rouge.'
    },
    frontiere: {
      livrables_du_domaine: 'La frontière avec l\'épreuve. Le cours et le TP ne font produire que les livrables du ' +
        'domaine du module, et aucun objet de l\'épreuve ; ils évitent aussi les scénarios des autres épreuves, ' +
        'pour qu\'aucun exercice n\'en résolve une d\'avance. La page du fil rouge s\'en tient à la grille publique ' +
        'et au format de l\'épreuve.',
      plus_large: 'La frontière avec l\'épreuve, plus large que les livrables du domaine. Le cours peut aussi faire ' +
        'travailler, sur le fil rouge, des objets voisins de ceux de l\'épreuve, sans en reprendre l\'énoncé ni les ' +
        'données, et sans qu\'aucun exercice ne la résolve d\'avance.',
      plus_stricte: 'La frontière avec l\'épreuve, plus stricte que les livrables du domaine. Rien de ce que ' +
        'l\'épreuve demandera ne se travaille sur le fil rouge : le cours en entraîne la méthode sur un autre cas.'
    },
    travail: {
      individuel: 'Le mode de travail : individuel. Chaque étudiant produit seul ses livrables, du TP au dossier.',
      groupe: 'Le mode de travail : en groupe. La taille des groupes et le partage du travail se décident au ' +
        'cadrage.',
      epreuve: 'Le mode de travail : celui de l\'épreuve, individuel ou en groupe, lu dans le règlement des examens.'
    },
    repartition: {
      chapitres_lourds: 'une question de plus aux chapitres les plus lourds du TP',
      criteres: 'au poids des critères de l\'épreuve',
      egale: 'à parts égales entre les chapitres'
    },
    moteur_entrainement: {
      bareme_papier: 'Le QCM d\'entraînement note au barème du QCM papier, avec trois modes : une série express, une ' +
        'série de révision et un QCM blanc, passé dans le temps et aux quotas de l\'épreuve, arrêté à la fin du ' +
        'temps. Ce moteur, que le gabarit n\'a pas encore (le sien note en CBM), se reprend d\'un cours de ' +
        'référence qui l\'a (module 05).',
      cbm_gabarit: 'Le QCM d\'entraînement garde le moteur du gabarit, noté en CBM.'
    },
    // L'audio (report du 6 décembre 2026) : la couverture des pistes qui accompagnent la démarche, leur calendrier et
    // leur durée. La règle de CLAUDE.md est la première valeur de la couverture et de la durée ; une autre valeur est
    // une exception que l'auteur décide pour ce cours.
    couverture: {
      demarche: 'La couverture de l\'audio : la règle de CLAUDE.md. Une piste au début de chaque section de ' +
        'chapitre, de chaque partie du TP et de chacune de ses sections d\'introduction, et une par modèle de ' +
        'document, juste avant son bouton de téléchargement.',
      sans_modeles: 'La couverture de l\'audio : une piste au début de chaque section de chapitre, de chaque partie ' +
        'du TP et de chacune de ses sections d\'introduction, sans piste de modèle. C\'est une exception à la règle ' +
        'de CLAUDE.md, décidée par l\'auteur pour ce cours.',
      ouvertures: 'La couverture de l\'audio : une capsule d\'ouverture par chapitre et par partie du TP, sans piste ' +
        'de section ni de modèle. C\'est une exception à la règle de CLAUDE.md, décidée par l\'auteur pour ce cours.'
    },
    calendrier: {
      avant: 'Le calendrier de l\'audio : toutes les pistes avant la session. Le témoin d\'abord, puis la série ' +
        'entière, avant le Jour 1. Une piste s\'enregistre après la lecture adverse du contenu qu\'elle décrit et ' +
        'ses corrections, et après les figures de sa section.',
      au_fil: 'Le calendrier de l\'audio : le témoin d\'abord, puis les pistes au fil des jours, chacune prête avant ' +
        'le jour qui l\'emploie. Une piste s\'enregistre après la lecture adverse du contenu qu\'elle décrit et ' +
        'ses corrections, et après les figures de sa section.',
      apres: 'Le calendrier de l\'audio : après la session, une fois les textes des pages stables (lecture ' +
        'adverse et corrections faites) et les figures en place.'
    },
    duree_pistes: {
      regle: 'La durée des pistes : la règle de CLAUDE.md. Chacune se dose selon le contenu, de 45 secondes à ' +
        '3 minutes, et ne dépasse 2 minutes que si c\'est nécessaire, dans une cohérence d\'ensemble.',
      une_a_deux: 'La durée des pistes : de 1 à 2 minutes, et de 45 secondes à 1 minute pour une piste de modèle.',
      courtes: 'La durée des pistes : de 45 secondes à 1 minute 15, pour des pistes brèves.'
    }
  };

  var JOURS = ['dimanche', 'lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi', 'samedi'];
  var MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre',
              'novembre', 'décembre'];

  // Un Jour 1 à moins de deux semaines : le prompt fait d'abord demander ce qui doit être prêt, sauf si « Prêt pour le
  // Jour 1 » le tranche.
  var JOURS_AVANT_URGENCE = 14;

  // Sans valeurs.local.js : des valeurs neutres, pour que la page s'ouvre quand même. La pédagogie et les
  // préférences qui ne touchent qu'à la qualité sont cochées ; celles qui valent accord (enchaîner les phases,
  // pousser, mettre en ligne sans redemander) attendent les habitudes de l'auteur, comme le cours général et la rubrique des modèles, qui
  // engagent la conception. Rien n'y est tranché d'avance (cadrage vide) : le prompt pose les questions du cadrage.
  var DEFAUTS = {
    auteur: 'Prénom NOM',
    email: 'prenom.nom@exemple.fr',
    github: 'compte',
    hebergement: { url_base: 'https://example.org/teaching/', repertoire_base: '/chemin/vers/teaching/' },
    dossier_cours_base: 'C:/projets/Cours/',
    dossier_documents: 'Doc_Reference',
    ecosysteme: { gabarit_technique: 'C:/projets/Cours/template_cours', cours_de_reference: [], app_livrables: '',
                  doc_import_app: '', epreuves_reelles: '' },
    filieres: {},
    habitudes: {
      palette: 'marine', langues: ['fr'], horaires: { matin: '09:00-12:30', apres_midi: '13:30-17:00' },
      ton: "vouvoiement chaleureux, registre d'un collègue expérimenté ; peu d'écrit, beaucoup de pratique",
      modules: {},
      cadrage: { pret_jour1: '', avant_jour1: '', exemples: '', frontiere: '', travail: '', notation: '',
                 sources: '', plus_tard: false },
      pedagogie: { general: false, pratique: true, page_fil_rouge: true, modeles: true, modeles_document: false,
                   schemas: true, labo: true, explications: true, relecture: true },
      preferences: { enchainer: true, phases: false, situer: true, synchroniser: false, mise_en_ligne: false,
                     question_outil: true, avis_expert: true, question_repetee: true, mot_coupe: true, signature: true,
                     debit_audio: true, reprise: true, prompt_reprise: true, registre: true }
    }
  };

  // ---------------------------------------------------------------- petits outils
  function copie(o) { return o == null ? o : JSON.parse(JSON.stringify(o)); }
  function sansAccents(s) { return String(s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }
  function fabriquerSlug(s) {
    return sansAccents(s).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
  }
  function anneeScolaire(d) {
    var y = d.getFullYear();
    return d.getMonth() >= 7 ? y + '-' + (y + 1) : (y - 1) + '-' + y;
  }
  function barres(chemin) { return String(chemin == null ? '' : chemin).replace(/\\/g, '/'); }
  // « Copier en tant que chemin », dans l'Explorateur, met le chemin entre guillemets ; Windows les interdit dans un
  // nom de fichier : un champ de chemin peut les perdre sans risque.
  function chemin(s) { return barres(s).replace(/"/g, '').trim(); }
  function nomDuDossier(s) { return chemin(s).replace(/\/+$/, '').split('/').pop(); }
  function joindre(base, suite) {
    base = String(base || '');
    if (!base) return suite;
    return base.replace(/\/*$/, '/') + String(suite || '').replace(/^\/+/, '');
  }
  function liste(texte) {
    if (Array.isArray(texte)) return texte.map(function (x) { return String(x).trim(); }).filter(Boolean);
    return String(texte || '').split(/[,\n;]/).map(function (x) { return x.trim(); }).filter(Boolean);
  }
  function lignes(texte) {
    if (Array.isArray(texte)) return texte.map(function (x) { return String(x).trim(); }).filter(Boolean);
    return String(texte || '').split('\n').map(function (x) { return x.trim(); }).filter(Boolean);
  }
  function enumerer(l) { return l.length < 2 ? l.join('') : l.slice(0, -1).join(', ') + ' et ' + l[l.length - 1]; }
  function texteDans(d, langue) {
    if (d && typeof d === 'object') return d[langue] || d.fr || '';
    return d || '';
  }
  function echapper(s) { return s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }
  function fusion(base, ajout) {
    if (!ajout || typeof ajout !== 'object' || Array.isArray(ajout)) return ajout === undefined ? base : ajout;
    var r = Array.isArray(base) ? base.slice() : Object.assign({}, base);
    Object.keys(ajout).forEach(function (k) {
      r[k] = base && typeof base[k] === 'object' && !Array.isArray(base[k]) ? fusion(base[k], ajout[k]) : ajout[k];
    });
    return r;
  }

  // Un chemin Windows prend des barres obliques ; un chemin pris dans le dossier du cours lui devient relatif, où
  // qu'il soit dans le texte. Le dossier cité seul reste entier : « ./ » se lirait mal dans une phrase.
  function relatif(s, dossier) {
    var t = barres(s);
    var d = barres(dossier).replace(/\/+$/, '');
    if (!t || !d) return t;
    return t.replace(new RegExp(echapper(d) + '/(?![\\s"\'\u00bb,;:)]|\\.(?:\\s|$)|$)', 'gi'), '');
  }
  function memeChemin(a, b) {
    var n = function (x) { return chemin(x).replace(/\/+$/, '').toLowerCase(); };
    return !!a && n(a) === n(b);
  }
  // Le champ part du dossier de base des cours : tant qu'il n'a pas reçu le nom du dossier, le cours n'en a pas.
  function dossierDuCours(etat, V) {
    var d = chemin((etat.dossier || {}).chemin).replace(/\/+$/, '');
    return d && !memeChemin(d, V.dossier_cours_base) ? d : '';
  }

  // « Bloc 04 » s'écrit « Bloc 4 », comme sur la pastille de l'accueil.
  function normaliserBloc(s) { return String(s || '').replace(/\b(bloc)\s+0+(\d)/gi, '$1 $2'); }
  function numero(s) { var m = String(s || '').match(/(\d+)/); return m ? String(Number(m[1])) : ''; }

  function dateLongue(iso) {
    var m = String(iso || '').match(/^(\d{4})-(\d{2})-(\d{2})$/);
    if (!m) return iso;
    var d = new Date(Number(m[1]), Number(m[2]) - 1, Number(m[3]));
    return JOURS[d.getDay()] + ' ' + Number(m[3]) + ' ' + MOIS[d.getMonth()] + ' ' + m[1];
  }

  // ---------------------------------------------------------------- ce qui se déduit
  // L'adresse d'un dépôt (https://github.com/compte/nom, avec ou sans .git, ou git@github.com:compte/nom.git)
  // devient « compte/nom », la forme du YAML.
  function normaliserDepot(s) {
    var t = String(s || '').trim().replace(/\/+$/, '').replace(/\.git$/i, '');
    var m = t.match(/github\.com[:\/]+([^\/\s]+)\/([^\/\s?#]+)/i);
    return m ? m[1] + '/' + m[2] : t;
  }

  // Une adresse de site finit par une barre oblique, sauf quand elle désigne un fichier.
  function adresseDeSite(s) {
    var t = String(s || '').trim();
    return t && !/\/$/.test(t) && !/\.[a-z0-9]{2,5}$/i.test(t) ? t + '/' : t;
  }

  // Une adresse publique prise sous l'adresse de base des cours garde son chemin sous le répertoire de base :
  // https://…/teaching/ecole/cours/ donne <répertoire de base>/ecole/cours. Hors de la base, rien ne se déduit.
  function repertoireDeLAdresse(url, V) {
    var base = adresseDeSite(V.hebergement.url_base), u = adresseDeSite(url);
    if (!u || !base || u.toLowerCase().indexOf(base.toLowerCase()) !== 0) return '';
    var suite = u.slice(base.length).replace(/\/+$/, '');
    return suite && V.hebergement.repertoire_base ? joindre(V.hebergement.repertoire_base, suite).replace(/\/+$/, '') : '';
  }

  // Le nom d'une fiche module dit son RNCP, son bloc, son module et son titre :
  // « RNCP12345BC02FM03 - Titre du module.docx » donne 12345, Bloc 2, FM03 et « Titre du module ».
  function deduireFiche(s) {
    var nom = chemin(s).split(/\s*;\s*/)[0].split('/').pop().replace(/\.[a-z0-9]{2,5}$/i, '');
    var m = nom.match(/RNCP\s*(\d{4,6})\s*[-_ ]?\s*BC\s*(\d+)\s*[-_ ]?\s*FM\s*(\d+)/i);
    if (!m) return {};
    var titre = nom.slice(m.index + m[0].length).replace(/^[\s\-_:\u00b7]+/, '').trim();
    return { rncp: m[1], bloc: 'Bloc ' + Number(m[2]), module: 'FM' + m[3], titre: titre };
  }

  // Une source de fil rouge qui ressemble à un chemin (courte, avec une barre oblique, ou d'un seul mot) se fait
  // lire en détail ; une phrase reste une consigne, que la page signale.
  function estChemin(s) {
    s = String(s || '').trim();
    return !!s && s.length <= 100 && (/\//.test(s) || !/\s/.test(s));
  }
  function estFichier(s) { return /\.[a-z0-9]{2,5}$/i.test(String(s || '').trim()); }

  // « chemin : ce qu'il apporte ». Le deux-points d'un lecteur Windows (C:/) n'a pas d'espace devant lui.
  function separerApport(ligne) {
    var t = String(ligne || '');
    var m = t.match(/^(.*?)[\s\u00a0\u202f]+:[\s\u00a0\u202f]+(.+)$/);
    return m ? { chemin: chemin(m[1]), apport: m[2].trim() } : { chemin: chemin(t), apport: '' };
  }

  // ---------------------------------------------------------------- les valeurs et l'état
  function valeurs(v) {
    var V = copie(DEFAUTS);
    v = v || {};
    Object.keys(v).forEach(function (k) {
      if (v[k] && typeof v[k] === 'object' && !Array.isArray(v[k]) && V[k] && typeof V[k] === 'object') {
        V[k] = Object.assign({}, V[k], copie(v[k]));
      } else {
        V[k] = copie(v[k]);
      }
    });
    var h = copie(v.habitudes || {});
    V.habitudes = Object.assign(copie(DEFAUTS.habitudes), h);
    V.habitudes.cadrage = Object.assign(copie(DEFAUTS.habitudes.cadrage), h.cadrage || {});
    V.habitudes.pedagogie = Object.assign(copie(DEFAUTS.habitudes.pedagogie), h.pedagogie || {});
    V.habitudes.preferences = Object.assign(copie(DEFAUTS.habitudes.preferences), h.preferences || {});
    return V;
  }

  // Les modules et leurs réglages par défaut : ceux du tronc, puis les habitudes de l'auteur, fusionnées en
  // profondeur (une habitude qui ne donne que le nombre de questions du QCM papier garde ses autres réglages).
  // Le polycopié est actif par défaut (décision de l'auteur du 6 décembre 2026, M14) : il ne se retire que sur sa
  // décision, notée au cadrage, et demande le glossaire, que nouveau_cours.py exige avec lui.
  function modulesParDefaut(habitudes) {
    var m = {
      polycopie: { actif: true },
      podcasts: { actif: false, episodes: 0, diaporamas: true },
      audio: { actif: true, capsules: '', couverture: '', calendrier: '', duree_pistes: '' },
      evaluations: { qcm_en_ligne: true, qcm_papier: false, qcm_entrainement: true, correction_publique: true,
                     points_de_controle: true,
                     papier: { questions: 0, propositions: 4, reponse_unique: false, duree: 0, moment: '',
                               certitude: '', note: '', repartition: '' },
                     moteur_entrainement: '' },
      tp: { actif: false, sujet: '', outil: '', chacun_installe: false },
      ecole: { ypareo: true, livrables_app: true, bouton_qcm: true },
      deploiement: { actif: true, url: '', repertoire_distant: '', zones_protegees: '', site_protege: false },
      complements: { schemas: true, illustrations: false, simulateurs: '', glossaire: true, boite_a_outils: false,
                     fiches_memo: false }
    };
    var h = (habitudes && habitudes.modules) || {};
    Object.keys(h).forEach(function (k) { m[k] = fusion(m[k] || {}, copie(h[k])); });
    return m;
  }

  function etatInitial(v, maintenant) {
    var V = valeurs(v);
    var h = V.habitudes;
    var langues = h.langues && h.langues.length ? h.langues : ['fr'];
    return {
      cours: {
        titre: '', slug: '', code_module: '', bloc: '', annee: anneeScolaire(maintenant || new Date()),
        palette: h.palette || 'marine', racine: langues[0],
        jumelles: { en: langues.indexOf('en') > 0, ar: langues.indexOf('ar') > 0 },
        public: '', formats: '', format_impose: '', dates: '',
        horaires: copie(h.horaires), ton: h.ton
      },
      dossier: { chemin: barres(V.dossier_cours_base), documents: V.dossier_documents || 'Doc_Reference', existe: true,
                 secrets: '' },
      paire: '',
      filieres: [],
      fil_rouge: { nom: '', source: '', partie: '', epreuves: '' },
      consignes: { fil_rouge: '', tp: '', autres: '' },
      interdits: '',
      livrables: '',
      cadrage: copie(h.cadrage),
      pedagogie: copie(h.pedagogie),
      preferences: copie(h.preferences),
      modules: modulesParDefaut(h),
      ecosysteme: copie(V.ecosysteme),
      git: { depot: '' }
    };
  }

  // Un brouillon d'une version plus ancienne de la page reçoit les champs qui lui manquent.
  function completer(etat, v, maintenant) { return fusion(etatInitial(v, maintenant), etat || {}); }

  // Le cours préparé de valeurs.local.js (« cours_prepare »), complété comme un brouillon ; null sans lui.
  function coursPrepare(v, maintenant) {
    var V = valeurs(v);
    return V.cours_prepare && typeof V.cours_prepare === 'object' ? completer(V.cours_prepare, v, maintenant) : null;
  }

  // Une paire habituelle (« CDWFS et ASRC ») devient des filières à compléter pour ce cours.
  function filieresDeLaPaire(v, paire, langue) {
    var V = valeurs(v);
    return ((V.filieres || {})[paire] || []).map(function (f) {
      return {
        id: f.id || '', code: f.code || '', nom: texteDans(f.nom, langue), court: texteDans(f.court, langue),
        rncp: f.rncp || '', palette: f.palette || '', epreuve: '', bloc: '', module: '', page_epreuves: '',
        fiche_module: '', grille: '', promotion_app: '', matiere_app: '', fil_rouge: ''
      };
    });
  }

  // L'application Livrables nomme ses promotions « Année › Promotion » ; un autre nom ne s'y retrouverait pas.
  function promotionValide(p) { return /\S \u203a \S/.test(String(p || '')); }

  // ---------------------------------------------------------------- les points à vérifier
  // Chacun a son texte pour la page (court) et, quand Claude doit agir, sa consigne pour le prompt.
  function verifications(etat, v, maintenant) {
    etat = completer(etat, v, maintenant);
    var V = valeurs(v);
    var r = [];
    var c = etat.cours, fs = etat.filieres || [];
    var dossier = dossierDuCours(etat, V);
    var nom = function (f) { return f.code || f.id; };
    // Un choix tranché d'avance (« Ce que vous tranchez d'avance ») retire la question qu'il règle.
    var tranche = function (cle) { return !!(CHOIX[cle] || {})[(etat.cadrage || {})[cle]]; };

    var dates = liste(c.dates);
    if (dates.length) {
      var m = dates[0].match(/^(\d{4})-(\d{2})-(\d{2})$/);
      if (!m) {
        r.push({ page: 'La date « ' + dates[0] + ' » ne suit pas la forme AAAA-MM-JJ.' });
      } else {
        var auj = maintenant || new Date();
        var ecart = Math.round((new Date(Number(m[1]), Number(m[2]) - 1, Number(m[3])) -
                                new Date(auj.getFullYear(), auj.getMonth(), auj.getDate())) / 86400000);
        if (ecart >= 0 && ecart <= JOURS_AVANT_URGENCE) {
          var suite = dates.slice(1).map(function (d, i) { return 'le Jour ' + (i + 2) + ' le ' + dateLongue(d); });
          var pret = tranche('pret_jour1');
          r.push({
            page: 'Le Jour 1 a lieu ' + (ecart === 0 ? 'aujourd\'hui' : ecart === 1 ? 'demain' : 'dans ' + ecart + ' jours') +
                  (pret ? ' : ce qui doit être prêt est déjà tranché.' : ' : le prompt fait d\'abord demander ce qui doit être prêt.'),
            prompt: 'Le calendrier. Le Jour 1 a lieu le ' + dateLongue(dates[0]) + (suite.length ? ', ' + suite.join(', ') : '') +
                    '.' + (pret ? '' : ' Demande d\'abord à l\'auteur ce qui doit être prêt pour le Jour 1.'),
            calendrier: true
          });
        }
      }
    }

    var tp = etat.modules.tp || {};
    if (tp.actif && !tranche('exemples') && /fil rouge/i.test(String(tp.sujet || '') + ' ' + String(etat.consignes.tp || ''))) {
      r.push({ page: 'Le TP porte sur le fil rouge : le prompt fait trancher comment le cours montre la méthode sans souffler les réponses.',
               prompt: 'Un point à trancher au cadrage. Le TP s\'applique au fil rouge du cours, alors que, selon ' +
                       'CLAUDE.md, rien ne souffle une réponse. Propose à l\'auteur comment le cours montre la méthode ' +
                       'sans donner les réponses du TP.' });
    }

    // Des sujets d'épreuve parmi les documents : lus pour leurs attentes, ils posent la frontière avec le fil rouge.
    if (lignes(etat.fil_rouge.epreuves).length && tranche('frontiere')) {
      r.push({ page: 'Des sujets d\'épreuve sont parmi les documents : le prompt les fait lire pour leurs attentes seulement ; la frontière avec l\'épreuve est déjà tranchée.' });
    } else if (lignes(etat.fil_rouge.epreuves).length) {
      r.push({ page: 'Des sujets d\'épreuve sont parmi les documents : le prompt les fait lire pour leurs attentes seulement, et fait trancher la frontière entre le fil rouge et l\'épreuve.',
               prompt: 'Un point à trancher au cadrage. Propose à l\'auteur la frontière entre ce que le cours fait ' +
                       'faire sur le fil rouge et ce que l\'épreuve demandera, pour qu\'aucun exercice ne la résolve ' +
                       'd\'avance.' });
    }

    var mauvaises = fs.filter(function (f) { return f.promotion_app && !promotionValide(f.promotion_app); });
    if (mauvaises.length) {
      var dites = mauvaises.map(function (f) { return '« ' + f.promotion_app + ' » (' + nom(f) + ')'; });
      r.push({
        page: 'Promotion à préciser : ' + enumerer(dites) + '. L\'application attend « Année › Promotion », tel que sa liste l\'écrit.',
        prompt: 'Les promotions de l\'application Livrables. L\'auteur a indiqué ' + enumerer(dites) + ', alors que ' +
                'l\'application attend le nom exact « Année › Promotion » de sa liste : demande-le pour chaque ' +
                'filière avant d\'écrire le bloc école.'
      });
    }

    // Le bloc et le module du cours contre ceux des filières : une ligne par valeur différente, filières groupées.
    var ecarts = function (champ, duCours, egaux) {
      var groupes = {};
      fs.forEach(function (f) {
        var val = String(f[champ] || '').trim();
        if (val && String(duCours || '').trim() && !egaux(val, duCours)) (groupes[val] = groupes[val] || []).push(nom(f));
      });
      Object.keys(groupes).forEach(function (val) {
        var qui = groupes[val].length > 1 ? 'des filières ' + enumerer(groupes[val]) : 'de la filière ' + groupes[val][0];
        r.push({ page: 'Le ' + champ + ' du cours (« ' + duCours + ' ») diffère de celui ' + qui + ' (« ' + val + ' »).',
                 prompt: 'Le ' + champ + ' du cours (« ' + duCours + ' ») et celui ' + qui + ' (« ' + val + ' ») ' +
                         'diffèrent : demande à l\'auteur si c\'est voulu, et sinon lequel garder.' });
      });
    };
    ecarts('bloc', c.bloc, function (a, b) { return numero(a) === numero(b); });
    ecarts('module', c.code_module, function (a, b) { return a.toUpperCase() === String(b).trim().toUpperCase(); });
    if (/\bbloc\s+0\d/i.test([c.bloc].concat(fs.map(function (f) { return f.bloc; })).join(' '))) {
      r.push({ page: '« Bloc 0N » s\'écrit « Bloc N » dans le prompt, comme sur la pastille de l\'accueil.' });
    }

    // Le nom de la fiche module contre les champs saisis : l'un des deux se trompe.
    fs.forEach(function (f) {
      var lu = deduireFiche(f.fiche_module);
      [['RNCP', 'rncp', function (a, b) { return a === String(b).replace(/\D/g, ''); }],
       ['Bloc', 'bloc', function (a, b) { return numero(a) === numero(b); }],
       ['Module', 'module', function (a, b) { return a.toUpperCase() === String(b).replace(/\s+/g, '').toUpperCase(); }]]
        .forEach(function (x) {
          var saisi = String(f[x[1]] || '').trim();
          if (lu[x[1]] && saisi && !x[2](lu[x[1]], saisi)) {
            r.push({ page: 'La fiche module de ' + nom(f) + ' indique « ' + lu[x[1]] + ' », le champ ' + x[0] + ' dit « ' + saisi + ' ».',
                     prompt: 'Le nom de la fiche module de la filière ' + nom(f) + ' indique « ' + lu[x[1]] + ' », et le ' +
                             'champ ' + x[0] + ' dit « ' + saisi + ' » : demande à l\'auteur lequel est juste.' });
          }
        });
    });

    // Une phrase dans un champ court finirait dans le YAML, où Claude la prendrait pour une donnée.
    var longs = [['Fil rouge', etat.fil_rouge.nom], ['Sa source', etat.fil_rouge.source],
                 ['Partie du fil rouge', etat.fil_rouge.partie], ['Sujet du TP', tp.actif ? tp.sujet : '']]
      .concat(fs.map(function (f) { return ['Projet fil rouge de ' + nom(f), f.fil_rouge]; }))
      .filter(function (x) { return relatif(x[1], dossier).length > 100; })
      .map(function (x) { return '« ' + x[0] + ' »'; });
    if (longs.length) {
      r.push({ page: (longs.length > 1 ? 'Les champs ' + enumerer(longs) + ' ressemblent à des consignes : écrivez-les'
                                       : 'Le champ ' + longs[0] + ' ressemble à une consigne : écrivez-la') +
                     ' plutôt dans les consignes, en prose ; le YAML ne garde que des valeurs.' });
    }

    // Une adresse publique hors de l'adresse de base : le répertoire distant ne s'en déduit pas.
    var dep = etat.modules.deploiement || {};
    if (dep.actif && String(dep.url || '').trim() && !String(dep.repertoire_distant || '').trim() &&
        !repertoireDeLAdresse(dep.url, V)) {
      r.push({ page: 'L\'adresse publique ne part pas de l\'adresse de base des cours : saisissez le répertoire distant, ou Claude le demandera.',
               prompt: 'Le répertoire distant ne se déduit pas de l\'adresse publique : demande-le à l\'auteur avant ' +
                       'd\'écrire deploiement/destination.json.' });
    }

    var depot = normaliserDepot(etat.git.depot);
    if (depot && !/^[^\/\s]+\/[^\/\s]+$/.test(depot)) {
      r.push({ page: 'Le dépôt GitHub s\'écrit « compte/nom », ou se colle avec son adresse.' });
    }

    if (fs.some(function (f) { return f.page_epreuves; })) {
      r.push({ prompt: 'La page des épreuves s\'ouvre et se vérifie avant d\'être ajoutée.' });
    }
    return r;
  }

  // ---------------------------------------------------------------- le YAML du bloc de paramètres
  function chaine(s) { return '"' + String(s == null ? '' : s).replace(/\\/g, '\\\\').replace(/"/g, '\\"') + '"'; }
  function scalaire(x) {
    if (typeof x === 'boolean') return x ? 'true' : 'false';
    if (typeof x === 'number') return String(x);
    return chaine(x);
  }
  function enLigne(x) {
    if (Array.isArray(x)) return '[' + x.map(enLigne).join(', ') + ']';
    if (x && typeof x === 'object') {
      return '{' + Object.keys(x).map(function (k) { return k + ': ' + enLigne(x[k]); }).join(', ') + '}';
    }
    return scalaire(x);
  }
  function yaml(x, retrait) {
    retrait = retrait || '';
    var sortie = [];
    Object.keys(x).forEach(function (k) {
      var v = x[k];
      if (Array.isArray(v) && v.length && v[0] && typeof v[0] === 'object') {
        sortie.push(retrait + k + ':');
        v.forEach(function (el) {
          var corps = yaml(el, retrait + '    ').split('\n');
          sortie.push(retrait + '  - ' + corps[0].replace(/^\s+/, ''));
          corps.slice(1).forEach(function (l) { sortie.push(l); });
        });
      } else if (v && typeof v === 'object' && !Array.isArray(v) && Object.keys(v).length) {
        sortie.push(retrait + k + ':');
        sortie.push(yaml(v, retrait + '  '));
      } else {
        sortie.push(retrait + k + ': ' + enLigne(v));
      }
    });
    return sortie.join('\n');
  }

  // ---------------------------------------------------------------- les paramètres, puis le prompt
  function langues(c) {
    var l = [c.racine || 'fr'];
    ['en', 'ar'].forEach(function (x) { if (c.jumelles && c.jumelles[x] && l.indexOf(x) < 0) l.push(x); });
    return l;
  }

  function parametres(etat, v) {
    var V = valeurs(v);
    var c = etat.cours, m = etat.modules;
    var dossier = dossierDuCours(etat, V);
    var r = function (s) { return relatif(s, dossier); };
    var rc = function (s) { return relatif(chemin(s), dossier); };
    // Ce que disent les noms des fiches modules remplit les champs restés vides : ceux de chaque filière, et ceux du
    // cours quand toutes ses filières s'accordent.
    var lus = etat.filieres.map(function (f) { return deduireFiche(f.fiche_module); });
    var commun = function (cle) {
      var vals = etat.filieres.map(function (f, i) {
        return normaliserBloc(String((cle !== 'titre' && f[cle]) || lus[i][cle] || '').trim());
      }).filter(Boolean);
      var memes = vals.every(function (x) { return x.toUpperCase() === vals[0].toUpperCase(); });
      return vals.length && memes ? vals[0] : '';
    };
    var titre = c.titre || commun('titre');
    var slug = c.slug || fabriquerSlug(titre);
    var calendrier = {};
    liste(c.dates).forEach(function (d, i) { calendrier['jour_' + (i + 1)] = d; });
    var dep = m.deploiement || {};
    var adresse = adresseDeSite(dep.url);
    var papier = m.evaluations.papier || {};
    var projets = {};
    etat.filieres.forEach(function (f) { if (f.fil_rouge) projets[f.id] = r(f.fil_rouge); });
    return {
      cours: {
        titre: titre, slug: slug, auteur: V.auteur, code_module: c.code_module || commun('module'),
        bloc: normaliserBloc(c.bloc || commun('bloc')), annee: c.annee, palette: c.palette, langues: langues(c),
        public: c.public, formats: liste(c.formats), format_impose: c.format_impose, calendrier: calendrier,
        horaires: c.horaires, ton: c.ton
      },
      filieres: etat.filieres.map(function (f, i) {
        return { id: f.id, code: f.code, nom: f.nom, court: f.court, rncp: f.rncp || lus[i].rncp || '',
                 palette: f.palette, competences: [], epreuve: f.epreuve,
                 bloc: normaliserBloc(f.bloc || lus[i].bloc || ''), module: f.module || lus[i].module || '',
                 page_epreuves: f.page_epreuves, fiche_module: rc(f.fiche_module), grille: rc(f.grille),
                 promotion_app: promotionValide(f.promotion_app) ? f.promotion_app : '',
                 matiere_app: f.matiere_app };
      }),
      groupe_mixte: etat.filieres.length > 1,
      fil_rouge: { nom: etat.fil_rouge.nom, source: rc(etat.fil_rouge.source), projet_par_filiere: projets,
                   referentiel: 'outils/referentiel.py' },
      interdits: liste(etat.interdits),
      livrables: [],
      malus_version_de_travail: 0,
      modules: {
        polycopie: { actif: !!m.polycopie.actif },
        podcasts: { actif: !!m.podcasts.actif, episodes: Number(m.podcasts.episodes) || 0,
                    diaporamas: !!m.podcasts.diaporamas },
        audio: { actif: !!m.audio.actif, capsules: liste(m.audio.capsules) },
        evaluations: {
          qcm_en_ligne: { actif: !!m.evaluations.qcm_en_ligne, notation: 'CBM', questions: 0 },
          // Le format du QCM papier tranché d'avance remplit ses valeurs ; le reste de ce format passe en prose.
          qcm_papier: { actif: !!m.evaluations.qcm_papier, questions: Number(papier.questions) || 0,
                        propositions: Number(papier.propositions) || 4, certitude: String(papier.certitude || '').trim(),
                        un_par_filiere: false },
          qcm_entrainement: { actif: !!m.evaluations.qcm_entrainement, questions_par_filiere: 0 },
          correction_publique: !!m.evaluations.correction_publique,
          points_de_controle: !!m.evaluations.points_de_controle
        },
        tp: { actif: !!m.tp.actif, sujet: r(m.tp.sujet || '') },
        ecole: { ypareo: !!m.ecole.ypareo, livrables_app: !!m.ecole.livrables_app, bouton_qcm: !!m.ecole.bouton_qcm },
        deploiement: {
          actif: !!dep.actif,
          url: adresse || (slug ? joindre(V.hebergement.url_base, slug + '/') : ''),
          // Une adresse saisie donne son répertoire ; sans adresse, les deux suivent l'identifiant du cours.
          repertoire_distant: String(dep.repertoire_distant || '').trim() ||
            (adresse ? repertoireDeLAdresse(adresse, V) : (slug ? joindre(V.hebergement.repertoire_base, slug) : '')),
          zones_protegees: liste(dep.zones_protegees), site_protege: !!dep.site_protege
        },
        complements: {
          schemas: { actif: !!m.complements.schemas, capsule_par_schema: false },
          illustrations: { actif: !!m.complements.illustrations, outil: 'Codex' },
          simulateurs: liste(m.complements.simulateurs), glossaire: !!m.complements.glossaire,
          boite_a_outils: { actif: !!m.complements.boite_a_outils, fiches: 0 },
          fiches_memo: !!m.complements.fiches_memo, encarts_plus_loin: []
        }
      },
      ecosysteme: {
        gabarit_technique: chemin(etat.ecosysteme.gabarit_technique),
        cours_de_reference: (etat.ecosysteme.cours_de_reference || []).map(function (x) { return separerApport(x).chemin; })
          .filter(Boolean),
        app_livrables: etat.ecosysteme.app_livrables || '',
        doc_import_app: chemin(etat.ecosysteme.doc_import_app),
        epreuves_reelles: chemin(etat.ecosysteme.epreuves_reelles)
      },
      git: {
        depot: normaliserDepot(etat.git.depot) || (V.github && dossier ? V.github + '/' + nomDuDossier(dossier) : ''),
        prive: true,
        auteur: V.auteur + ' <' + V.email + '>',
        co_auteur: false
      }
    };
  }

  // Les modules à lire, d'après les paramètres : un module inactif ne se lit pas.
  function modulesActifs(p) {
    var m = p.modules, c = m.complements;
    var actif = {
      langues: p.cours.langues.length > 1,
      polycopie: m.polycopie.actif,
      podcasts: m.podcasts.actif,
      audio: m.audio.actif,
      evaluations: m.evaluations.qcm_en_ligne.actif || m.evaluations.qcm_papier.actif ||
                   m.evaluations.qcm_entrainement.actif || m.evaluations.points_de_controle,
      tp: m.tp.actif,
      ecole: m.ecole.ypareo || m.ecole.livrables_app,
      deploiement: m.deploiement.actif,
      complements: c.schemas.actif || c.illustrations.actif || c.simulateurs.length > 0 || c.glossaire ||
                   c.boite_a_outils.actif || c.fiches_memo,
      codex: c.illustrations.actif
    };
    return MODULES.filter(function (x) { return actif[x.cle]; });
  }

  // Une consigne de l'auteur garde ses retours à la ligne, en suite de l'élément de liste qui la porte.
  function element(L, texte) {
    var ls = lignes(texte);
    if (!ls.length) return;
    L.push('   - ' + ls[0]);
    ls.slice(1).forEach(function (l) { L.push('     ' + l); });
  }

  // Une consigne fixe (pédagogie, façon de travailler, points tranchés) se plie à la largeur des lignes fixes du
  // prompt ; elle ne contient aucun chemin à espaces, qu'un pli couperait.
  function puce(L, texte) {
    var ligne = '   -';
    String(texte).split(' ').forEach(function (mot) {
      if ((ligne + ' ' + mot).length > 104 && ligne !== '   -') { L.push(ligne); ligne = '    '; }
      ligne += ' ' + mot;
    });
    L.push(ligne);
  }

  // Ce que l'auteur a tranché d'avance, dans l'ordre du cadrage : une consigne par point rempli, rien pour un point
  // vide (sa question reste, dans les précisions ou dans le tronc). Une valeur saisie perd son point final, que la
  // phrase remet.
  function tranches(etat, p, r) {
    var t = etat.cadrage || {}, m = etat.modules, l = [];
    var valeur = function (x) { return r(String(x == null ? '' : x).trim()).replace(/[\s.]+$/, ''); };
    var choix = function (cle, v) { var x = (CHOIX[cle] || {})[v]; if (x) l.push(x); };
    choix('pret_jour1', t.pret_jour1);
    choix('avant_jour1', t.avant_jour1);
    choix('exemples', t.exemples);
    choix('frontiere', t.frontiere);
    choix('travail', t.travail);

    var tp = m.tp || {}, outil = valeur(tp.outil);
    if (p.modules.tp.actif && outil) {
      l.push('L\'outil du TP : ' + outil + (tp.chacun_installe ? ', que chaque étudiant installe sur son propre poste.' : '.'));
    } else if (p.modules.tp.actif && tp.chacun_installe) {
      l.push('L\'outil du TP, que le cadrage précise, s\'installe sur le poste de chaque étudiant.');
    }
    if (valeur(t.notation)) l.push('La notation : ' + valeur(t.notation) + '.');

    // Le QCM papier : son format, son barème, sa note, sa répartition. Le nombre de propositions seul, qui a une
    // valeur par défaut, ne suffit pas à le dire tranché.
    var pa = (m.evaluations || {}).papier || {}, ev = p.modules.evaluations;
    var rep = (CHOIX.repartition || {})[pa.repartition];
    if (ev.qcm_papier.actif && (Number(pa.questions) || pa.reponse_unique || Number(pa.duree) || valeur(pa.moment) ||
                                valeur(pa.certitude) || valeur(pa.note) || rep)) {
      var forme = [];
      if (Number(pa.questions)) forme.push(Number(pa.questions) + ' questions');
      if (Number(pa.propositions)) forme.push(Number(pa.propositions) + ' propositions par question');
      if (pa.reponse_unique) forme.push('une seule bonne réponse');
      if (Number(pa.duree)) forme.push(Number(pa.duree) + ' minutes');
      if (valeur(pa.moment)) forme.push(valeur(pa.moment));
      var q = ['Le QCM papier' + (forme.length ? ' : ' + forme.join(', ') : '') + '.'];
      if (valeur(pa.certitude)) q.push('Barème de certitude ' + valeur(pa.certitude) + '.');
      if (valeur(pa.note)) q.push('Note sur 20 ' + valeur(pa.note) + '.');
      if (rep) {
        q.push('Répartition entre les chapitres : ' + rep +
               (ev.qcm_entrainement.actif ? ' ; le QCM blanc de l\'entraînement suit la même.' : '.'));
      }
      l.push(q.join(' '));
    }
    if (ev.qcm_entrainement.actif) choix('moteur_entrainement', (m.evaluations || {}).moteur_entrainement);
    if (p.modules.audio.actif) {
      var au = m.audio || {};
      choix('couverture', au.couverture);
      choix('calendrier', au.calendrier);
      choix('duree_pistes', au.duree_pistes);
    }

    if (valeur(t.sources)) {
      l.push('Les sources, quand aucun ouvrage n\'est fourni : ' + valeur(t.sources) + '. Chaque affirmation du cours ' +
             'garde une source vérifiée (règle 3 du tronc).');
    }

    // Les informations d'école que l'auteur donnera plus tard : seules celles qui manquent encore.
    if (t.plus_tard) {
      var fs = etat.filieres || [];
      var manque = [['promotion_app', 'la promotion exacte de l\'application Livrables'], ['matiere_app', 'la matière exacte'],
                    ['page_epreuves', 'la page des épreuves']]
        .filter(function (x) { return !fs.length || fs.some(function (f) { return !String(f[x[0]] || '').trim(); }); })
        .map(function (x) { return x[1]; });
      if (manque.length) {
        l.push('Les informations d\'école. L\'auteur donnera ' + enumerer(manque) + ' plus tard : ne les demande pas ' +
               'au cadrage, et tiens-en le rappel dans TODO.md jusqu\'à leur arrivée.');
      }
    }
    return l;
  }

  function construirePrompt(etat, v, maintenant) {
    etat = completer(etat, v, maintenant);
    var V = valeurs(v);
    var p = parametres(etat, v);
    var gabarit = p.ecosysteme.gabarit_technique || 'le gabarit';
    var dossier = dossierDuCours(etat, V);
    var r = function (s) { return relatif(s, dossier); };
    var rc = function (s) { return relatif(chemin(s), dossier); };
    var docs = rc(etat.dossier.documents).replace(/^\/+|\/+$/g, '') || 'Doc_Reference';
    var actifs = modulesActifs(p);
    var L = [], n = 0;
    var etape = function () { n += 1; return n + '. '; };
    L.push('Crée un nouveau cours avec le template de cours, en suivant son prompt paramétrable.');
    L.push('');
    L.push(etape() + 'Lis d\'abord, dans ' + gabarit + ' :');
    L.push('   - CLAUDE.md, dont les exigences de l\'auteur (§ 2) valent pour ce cours ;');
    L.push('   - prompts/PROMPT-Cours-parametrable.md, le tronc, en entier ;');
    if (actifs.length) {
      L.push('   - les modules actifs, chacun avant sa phase : ' +
             actifs.map(function (x) { return 'prompts/modules/' + x.fichier; }).join(', ') + '.');
    }
    L.push('');
    L.push(etape() + 'Le dossier du cours : ' + (dossier || '(à préciser)') + '.');
    var secrets = lignes(etat.dossier.secrets).map(rc);
    var regleSecrets = function (lieu) {
      if (secrets.length) {
        L.push('   - ' + (secrets.length > 1 ? 'Ces fichiers sont des secrets' : 'Ce fichier est un secret') +
               ', à ne jamais ouvrir, afficher ni citer : ' + enumerer(secrets) + '.');
      }
      L.push('   - Tout fichier de configuration ou de mot de passe trouvé parmi ' + lieu + ' (.json, .env,');
      L.push('     « mot de passe », identifiants, clés) est un secret : ne l\'ouvre pas, et signale-le à l\'auteur.');
      L.push('     Si un modèle protégé doit être déverrouillé, demande-le à l\'auteur.');
    };
    if (etat.dossier.existe) {
      L.push('   Il existe déjà, et ses documents de référence sont dans ' + docs + '/.');
      L.push('   - Ne lance aucune recherche dans ce dossier tant que son .rgignore n\'exclut pas ' + docs + '/ :');
      L.push('     ouvre les documents un par un, par leur chemin.');
      regleSecrets('les documents');
      L.push('   - Ne déplace, ne renomme et ne modifie aucun document. Les fichiers de verrou d\'Office (~$…) ne');
      L.push('     sont pas des documents : ignore-les.');
      L.push('   - Lis tous les documents, en profondeur, avant la moindre question de cadrage. Les ouvrages se');
      L.push('     reformulent et se citent, sans jamais en reproduire le texte ni les figures.');
      L.push('   - À l\'amorçage, écris cours.json dans le gabarit, avec « sortie » sur ce dossier, puis lance à la');
      L.push('     racine du gabarit python3 nouveau_cours.py --essai --ecraser, et enfin --ecraser : les documents');
      L.push('     et deploiement/config.json restent en place.');
      L.push('   - Aussitôt après, avant git init et avant toute recherche, ajoute ' + docs + '/ au .gitignore et au');
      L.push('     .rgignore du cours : les ouvrages y sont sous droits, et rien n\'en part dans Git.');
    } else {
      L.push('   Il n\'existe pas encore : nouveau_cours.py le crée. L\'auteur dépose ensuite les documents dans');
      L.push('   sources/, que Git ignore ; lis-les tous, en profondeur, avant la moindre question de cadrage.');
      regleSecrets('sources/');
      L.push('   - Les fichiers de verrou d\'Office (~$…) ne sont pas des documents : ignore-les.');
    }
    L.push('   - Une fois le cours créé, garde ce prompt dans docs/prompts/00-Prompt-de-lancement.md.');
    if (p.modules.complements.illustrations.actif) {
      L.push('');
      L.push(etape() + 'Les illustrations se font avec Codex : vérifie codex --version et codex login status. Sans Codex,');
      L.push('   donne la procédure du module 10 et arrête-toi avant les illustrations.');
    }

    // Le calendrier d'abord, puis le fil rouge et les épreuves, les consignes de l'auteur, enfin les points relevés.
    var verif = verifications(etat, v, maintenant).filter(function (x) { return x.prompt; });
    var cons = etat.consignes, fr = etat.fil_rouge;
    var precisions = verif.filter(function (x) { return x.calendrier; }).map(function (x) { return x.prompt; });

    // Le dossier du fil rouge se lit en entier, la partie choisie d'abord ; les consignes de l'auteur suivent.
    var source = rc(fr.source), partie = r(String(fr.partie || '').trim()), morceaux = [];
    if (source && estChemin(source)) {
      morceaux.push((estFichier(source) ? 'Lis en détail ' + source
                                        : 'Analyse en détail tous les fichiers et sous-dossiers de ' + source) +
                    (partie ? ', en te concentrant sur ' + partie : '') + '.');
    } else if (partie) {
      morceaux.push('Concentre-toi sur ' + partie + '.');
    }
    if (String(cons.fil_rouge || '').trim()) morceaux.push(r(cons.fil_rouge).trim());
    if (morceaux.length) precisions.push('Le fil rouge. ' + morceaux.join(' '));

    var epreuves = lignes(fr.epreuves).map(rc);
    if (epreuves.length) {
      precisions.push('Les sujets d\'épreuve. Les documents de l\'épreuve (sujets, annexes, corrigés) sont dans ' +
        enumerer(epreuves) + '. Lis-les pour savoir ce que ' +
        'l\'épreuve attend (compétences, livrables, critères, format), jamais pour en reprendre le contenu : aucun ' +
        'énoncé, aucune donnée, aucun chiffre ni aucune figure n\'en passe dans le cours. Leurs mots propres (noms ' +
        'du cas, des entreprises, des personnes) vont dans outils/interdits.py dès le cadrage. La règle de CLAUDE.md ' +
        'sur les banques d\'épreuve vise celles que le cours produit ; ces sujets-ci, l\'auteur te demande de les ' +
        'lire pour leurs attentes.');
    }

    [['Le TP. ', cons.tp], ['Les livrables déjà connus, à structurer au cadrage. ', etat.livrables]]
      .forEach(function (x) { if (String(x[1] || '').trim()) precisions.push(x[0] + r(x[1]).trim()); });

    var references = (etat.ecosysteme.cours_de_reference || []).map(separerApport)
      .filter(function (x) { return x.chemin && x.apport; });
    // Une phrase par cours : un apport peut porter ses propres parenthèses et son propre deux-points.
    if (references.length) {
      precisions.push('Les cours de référence, à lire sans jamais les modifier, et ce que chacun apporte. ' +
        references.map(function (x) {
          return nomDuDossier(x.chemin) + ' : ' + x.apport.replace(/[\s.]+$/, '') + '.';
        }).join(' '));
    }

    if (String(cons.autres || '').trim()) precisions.push('Autres consignes. ' + r(cons.autres).trim());
    verif.filter(function (x) { return !x.calendrier; }).forEach(function (x) { precisions.push(x.prompt); });
    if (precisions.length) {
      L.push('');
      L.push(etape() + 'Ce que l\'auteur a précisé, à appliquer au cadrage :');
      precisions.forEach(function (x) { element(L, x); });
    }

    var deja = tranches(etat, p, r);
    if (deja.length) {
      L.push('');
      L.push(etape() + 'Ce que l\'auteur a déjà tranché, à ne pas lui redemander. Chaque point devient une décision');
      L.push('   Dnn dès la phase 1 :');
      deja.forEach(function (x) { puce(L, x); });
    }

    var pedagogie = PEDAGOGIE.filter(function (x) { return (etat.pedagogie || {})[x.cle]; });
    if (pedagogie.length) {
      L.push('');
      L.push(etape() + 'La pédagogie que veut l\'auteur, pour chaque chapitre. Elle entre dans la note de conception');
      L.push('   (phase 2), chaque choix en décision Dnn :');
      pedagogie.forEach(function (x) { puce(L, x.texte); });
    }

    var preferences = PREFERENCES.filter(function (x) {
      return (etat.preferences || {})[x.cle] && (!x.module || (p.modules[x.module] || {}).actif);
    });
    if (preferences.length) {
      L.push('');
      L.push(etape() + 'La façon de travailler de l\'auteur, qui complète CLAUDE.md :');
      preferences.forEach(function (x) { puce(L, x.texte); });
    }

    L.push('');
    L.push(etape() + 'Applique le tronc avec ces PARAMÈTRES. Un champ vide se déduit des documents');
    L.push('   ou se demande, une question à la fois.');
    L.push('');
    L.push('~~~yaml');
    L.push(yaml(p));
    L.push('~~~');
    L.push('');
    L.push('Commence par la phase 1 : ce qui est fourni, ce que tu déduis, ce qui reste ouvert, puis les questions');
    L.push('une à une, avec l\'outil de question à options cliquables.');
    return L.join('\n');
  }

  // Le fichier valeurs.local.js, d'après les valeurs actuelles : la page ne peut pas l'écrire elle-même.
  function fichierValeurs(v) {
    var V = valeurs(v);
    return '/* valeurs.local.js : les valeurs habituelles du générateur, et le cours préparé s\'il y en a un\n' +
           '   (« cours_prepare »). Fichier local, ignoré par Git, jamais publié ; aucun secret, aucun mot de passe.\n' +
           '   Écrit par la page du générateur. */\n' +
           'window.VALEURS_HABITUELLES = ' + JSON.stringify(V, null, 2) + ';\n';
  }

  var API = {
    PALETTES: PALETTES, MODULES: MODULES, PEDAGOGIE: PEDAGOGIE, PREFERENCES: PREFERENCES, CHOIX: CHOIX, DEFAUTS: DEFAUTS,
    valeurs: valeurs, etatInitial: etatInitial, completer: completer, coursPrepare: coursPrepare,
    filieresDeLaPaire: filieresDeLaPaire, parametres: parametres, modulesActifs: modulesActifs,
    verifications: verifications, construirePrompt: construirePrompt, fichierValeurs: fichierValeurs,
    fabriquerSlug: fabriquerSlug, nomDuDossier: nomDuDossier, relatif: relatif, promotionValide: promotionValide,
    deduireFiche: deduireFiche, normaliserDepot: normaliserDepot, repertoireDeLAdresse: repertoireDeLAdresse,
    separerApport: separerApport
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = API;
  else racine.GENERATEUR = API;
})(this);
