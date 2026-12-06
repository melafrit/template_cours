// essai_generateur.js : le contrôle du générateur de prompt, sans navigateur.
//
//     node generateur/essai_generateur.js
//
// Il part des valeurs neutres de valeurs.exemple.js, pour tourner sur tout poste, et vérifie ce que le prompt doit
// dire dans huit cas : un dossier déjà préparé avec deux filières et des illustrations ; un dossier neuf avec une
// jumelle anglaise ; des valeurs absentes ; la saisie du premier usage réel (le cours MOE, 22 novembre 2026), avec
// ses chemins Windows, ses consignes et ses incohérences ; un Jour 1 lointain ; puis, depuis la refonte du
// 4 décembre 2026, un cours déduit de sa fiche module (fil rouge en dossier, sujets d'épreuve, adresse, dépôt,
// pédagogie, préférences) ; une fiche qui contredit les champs ; un cours préparé avec les préférences de l'auteur.
// Depuis le registre du 5 décembre 2026, trois cas de plus : ce que l'auteur tranche d'avance, laissé vide (les
// questions du cadrage restent) puis rempli (chacune disparaît, et le prompt dit ce qui est tranché) ; des habitudes
// partielles et un brouillon ancien, complétés ; et les choix de la page, qui ont chacun leur consigne. Le report du
// 6 décembre (M7 à M11) y ajoute ses contrôles : les rappels du prompt de reprise et de la signature, cochés par défaut,
// le registre reporté par un prompt de report, les trois choix de l'audio (seulement avec son module, jamais dans le
// YAML), et aucun prompt qui numérote à partir de zéro (« phase 0 », « étape zéro »). Le report suivant (M12 à M15)
// y ajoute les siens : l'avis des deux experts, coché par défaut, la relecture adverse en deux passes avant l'audio,
// le prompt de report remis par la session du cours, le polycopié actif par défaut (sauf habitude contraire), son
// livret de la langue racine dès l'arrêt du contenu, et la lecture adverse et les figures avant chaque piste.
// Code 1 au premier écart. À relancer après toute retouche de generateur.js (CLAUDE.md, § 6).
'use strict';
const path = require('path');
const fs = require('fs');
const G = require(path.join(__dirname, 'generateur.js'));
const fenetre = {};
new Function('window', fs.readFileSync(path.join(__dirname, 'valeurs.exemple.js'), 'utf8'))(fenetre);
const V = fenetre.VALEURS_HABITUELLES;
const AUJ = new Date(2026, 10, 22);
const ecarts = [];
function exiger(condition, message) { if (!condition) ecarts.push(message); }
function yamlDe(p) { const m = p.match(/~~~yaml\n([\s\S]*?)\n~~~/); return m ? m[1] : ''; }
function horsYaml(p) { return p.replace(/~~~yaml\n[\s\S]*?\n~~~/, ''); }

// 1. Un dossier préparé, deux filières, des illustrations.
const e1 = G.etatInitial(V, AUJ);
e1.cours.titre = 'Gestion de projet (MOE)';
e1.dossier.chemin = 'C:\\projets\\Cours\\Cours_Essai_MOE';
e1.filieres = G.filieresDeLaPaire(V, 'CDWFS et ASRC', 'fr');
e1.modules.complements.illustrations = true;
const p1 = G.construirePrompt(e1, V, AUJ);
exiger(/prompts\/PROMPT-Cours-parametrable\.md/.test(p1), 'le tronc n\'est pas cité');
exiger(/prompts\/modules\/10-codex\.md/.test(p1), 'le module Codex manque, illustrations cochées');
exiger(/codex --version/.test(p1), 'la vérification de Codex manque');
exiger(!/01-langues\.md/.test(p1), 'le module des langues est cité pour un cours en une langue');
exiger(/aucune recherche dans ce dossier tant que son \.rgignore n'exclut pas Doc_Reference\//.test(p1),
       'la garde avant recherche manque');
exiger(/ajoute Doc_Reference\/ au \.gitignore et au\s+\.rgignore/.test(p1), 'l\'exclusion des documents manque');
exiger(/Tout fichier de configuration ou de mot de passe trouvé parmi les documents \(\.json, \.env,\s+« mot de passe »/
       .test(p1), 'la règle des fichiers de configuration et de mot de passe manque');
exiger(!/Ces fichiers sont des secrets|Ce fichier est un secret/.test(p1), 'des secrets nommés sans qu\'aucun soit saisi');
exiger(/--essai --ecraser/.test(p1), 'l\'essai avant --ecraser manque');
exiger(/slug: "gestion-de-projet-moe"/.test(p1), 'l\'identifiant n\'est pas déduit du titre');
exiger(/depot: "compte\/Cours_Essai_MOE"/.test(p1), 'le dépôt n\'est pas déduit du dossier');
exiger(/groupe_mixte: true/.test(p1), 'deux filières sans groupe mixte');
exiger(/rncp: "39608"/.test(p1) && /rncp: "39611"/.test(p1), 'les filières habituelles ne sont pas reprises');
exiger(/co_auteur: false/.test(p1), 'la règle des commits au seul nom de l\'auteur manque');
exiger(!/Ce que l'auteur a précisé/.test(p1), 'une section de précisions sans rien à préciser');

// 2. Un dossier neuf, une jumelle anglaise, sans illustrations ; le dossier n'a pas encore son nom.
const e2 = G.etatInitial(V, AUJ);
e2.cours.titre = 'Cours d\'essai';
e2.cours.jumelles.en = true;
e2.dossier.existe = false;
const p2 = G.construirePrompt(e2, V, AUJ);
exiger(/prompts\/modules\/01-langues\.md/.test(p2), 'le module des langues manque avec une jumelle');
exiger(/langues: \["fr", "en"\]/.test(p2), 'les langues ne listent pas la racine puis la jumelle');
exiger(/sources\//.test(p2), 'un dossier neuf ne renvoie pas à sources/');
exiger(/parmi sources\/ \(\.json/.test(p2), 'la règle des secrets manque pour sources/');
exiger(!/10-codex/.test(p2), 'le module Codex est cité sans illustrations');
exiger(/Le dossier du cours : \(à préciser\)\./.test(p2), 'le dossier de base est pris pour le dossier du cours');
exiger(/depot: ""/.test(p2), 'un dépôt est déduit du dossier de base');

// 3. Sans valeurs : la page doit encore produire un prompt complet.
const p3 = G.construirePrompt(G.etatInitial(undefined, AUJ), undefined, AUJ);
exiger(/~~~yaml[\s\S]*~~~/.test(p3), 'sans valeurs, le bloc de paramètres manque');

// 4. Le premier usage réel : chemins Windows (entre guillemets ou non), consignes en prose, deux secrets, une
//    promotion sans « Année › Promotion », un module différent, « Bloc 04 », un Jour 1 le lendemain, un TP sur le
//    fil rouge, et une consigne restée dans un champ court.
const D = 'C:\\projets\\Cours\\Cours_Essai_MOE';
const e4 = G.etatInitial(V, AUJ);
Object.assign(e4.cours, { titre: 'Gestion de projet (MOE)', code_module: 'M02', bloc: 'Bloc 4',
                          dates: '2026-11-23, 2026-12-14' });
e4.dossier.chemin = '"' + D + '\\"';
e4.dossier.secrets = D + '\\Doc_Reference\\elevenlabs.json\n"' + D + '\\Doc_Reference\\Templates\\Mot de passe.txt"';
e4.filieres = G.filieresDeLaPaire(V, 'CDWFS et ASRC', 'fr');
Object.assign(e4.filieres[0], { bloc: 'Bloc 04', module: 'FM02', promotion_app: '2027',
  fiche_module: D + '\\Doc_Reference\\CDWFS\\Fiche FM02.docx',
  grille: '"' + D + '\\Doc_Reference\\CDWFS\\Grille EC08.docx" ; "' + D + '\\Doc_Reference\\CDWFS\\Grille EC09.docx"',
  fil_rouge: 'Novaria Signal' });
Object.assign(e4.filieres[1], { bloc: 'Bloc 04', module: 'FM02', promotion_app: '2026-2027 \u203a ASRC B3',
  page_epreuves: 'https://example.org/epreuves/' });
e4.fil_rouge.source = 'analyser tous les documents et sous-dossiers de "' + D + '\\Doc_Reference\\Fil rouge\\Fil Rouge CDWFS" ' +
  'puis, pour ASRC, la transcription de la réunion de "' + D + '\\Doc_Reference\\Fil rouge\\Fil rouge ASRC"';
e4.consignes.fil_rouge = 'Pour CDWFS, analyse ' + D + '\\Doc_Reference\\Fil rouge\\Fil Rouge CDWFS\\.\nPour ASRC, adapte ce projet.';
e4.consignes.tp = 'Il suit la démarche de ' + D + '\\Doc_Reference\\Fil rouge\\Modele de TP\\, adaptée au fil rouge de chaque filière.';
e4.modules.tp.actif = true;
const p4 = G.construirePrompt(e4, V, AUJ);
const y4 = yamlDe(p4);
const v4 = G.verifications(e4, V, AUJ).map(x => x.page).filter(Boolean).join('\n');
exiger(/Le dossier du cours : C:\/projets\/Cours\/Cours_Essai_MOE\./.test(p4), 'le dossier n\'est pas nettoyé (guillemets, barres)');
exiger(/fiche_module: "Doc_Reference\/CDWFS\/Fiche FM02\.docx"/.test(y4), 'la fiche module n\'est pas relative au dossier');
exiger(/grille: "Doc_Reference\/CDWFS\/Grille EC08\.docx ; Doc_Reference\/CDWFS\/Grille EC09\.docx"/.test(y4),
       'les grilles entre guillemets ne sont pas nettoyées');
exiger(/Ces fichiers sont des secrets, à ne jamais ouvrir, afficher ni citer : Doc_Reference\/elevenlabs\.json et Doc_Reference\/Templates\/Mot de passe\.txt\./
       .test(p4), 'les deux secrets ne sont pas nommés');
exiger(/promotion_app: ""/.test(y4) && /promotion_app: "2026-2027 \u203a ASRC B3"/.test(y4),
       'une promotion sans « Année › Promotion » reste dans le YAML, ou une promotion juste en sort');
exiger(/L'auteur a indiqué « 2027 » \(CDWFS\), alors que/.test(p4), 'la promotion à préciser n\'est pas demandée');
exiger(/Le module du cours \(« M02 »\) et celui des filières CDWFS et ASRC \(« FM02 »\) diffèrent/.test(p4),
       'l\'écart de module n\'est pas signalé, ou pas groupé');
exiger(!/Le bloc du cours/.test(p4), '« Bloc 4 » et « Bloc 04 » sont pris pour deux blocs');
exiger(!/Bloc 04/.test(p4) && (y4.match(/bloc: "Bloc 4"/g) || []).length === 3, '« Bloc 04 » n\'est pas écrit « Bloc 4 »');
exiger(/Le Jour 1 a lieu le lundi 23 novembre 2026, le Jour 2 le lundi 14 décembre 2026\./.test(p4),
       'le calendrier d\'un Jour 1 proche manque');
exiger(/Un point à trancher au cadrage\. Le TP s'applique au fil rouge/.test(p4), 'le TP sur le fil rouge n\'est pas signalé');
exiger(/La page des épreuves s'ouvre et se vérifie/.test(p4), 'la vérification de la page des épreuves manque');
const ordre = ['Le calendrier.', 'Le fil rouge.', 'Le TP.', 'Un point à trancher', 'Les promotions'].map(x => p4.indexOf(x));
exiger(ordre.every((x, i) => x > 0 && (i === 0 || x > ordre[i - 1])), 'les précisions ne suivent pas leur ordre : ' + ordre);
exiger(/   - Le fil rouge\. Pour CDWFS, analyse Doc_Reference\/Fil rouge\/Fil Rouge CDWFS\/\.\n     Pour ASRC, adapte ce projet\./
       .test(p4), 'la consigne ne garde pas son retour à la ligne, ou son chemin n\'est pas relatif');
exiger(!/Pour ASRC, adapte ce projet/.test(y4), 'une consigne est passée dans le YAML');
exiger(/projet_par_filiere:\n    cdwfs: "Novaria Signal"/.test(y4), 'le projet par filière manque');
exiger(/« Sa source » ressemble à une consigne/.test(v4), 'la consigne restée dans un champ court n\'est pas signalée');
exiger(/Promotion à préciser/.test(v4) && /Le Jour 1 a lieu demain/.test(v4) && /« Bloc 0N »/.test(v4),
       'la page ne signale pas la promotion, le Jour 1 ou « Bloc 0N »');
exiger(!/\\/.test(horsYaml(p4)) && !/[A-Z]:\/projets\/Cours\/Cours_Essai_MOE\//i.test(p4),
       'un chemin reste absolu ou garde un antislash');

// 5. Un Jour 1 lointain, une date mal écrite : pas d'urgence dans le prompt, un signalement dans la page.
const e5 = G.etatInitial(V, AUJ);
e5.cours.dates = '2027-03-01';
exiger(!/Le calendrier\./.test(G.construirePrompt(e5, V, AUJ)), 'un Jour 1 lointain est annoncé comme urgent');
e5.cours.dates = '01/03/2027';
exiger(G.verifications(e5, V, AUJ).some(x => /AAAA-MM-JJ/.test(x.page || '')), 'une date mal écrite n\'est pas signalée');

// 6. Un cours d'une seule filière, déduit de sa fiche module (titre, module, bloc, RNCP), avec un fil rouge en dossier
//    et sa partie à privilégier, des sujets d'épreuve, une adresse sous l'adresse de base, un dépôt donné par son
//    adresse GitHub, un site entièrement protégé et des cours de référence avec ce qu'ils apportent.
const D6 = 'C:\\projets\\Cours\\Cours_Essai_Fiche';
const e6 = G.etatInitial(V, AUJ);
e6.dossier.chemin = D6;
e6.filieres = G.filieresDeLaPaire(V, 'EADL et ERIS', 'fr').filter(f => f.id === 'eris');
e6.filieres[0].rncp = '';
e6.filieres[0].fiche_module = '"' + D6 + '\\Doc_Reference\\ERIS\\RNCP39781BC02FM03 - Module d\'essai.docx"';
e6.fil_rouge.nom = 'Hôpital fictif';
e6.fil_rouge.source = D6 + '\\Doc_Reference\\Kit fil rouge\\';
e6.fil_rouge.partie = 'le bloc 2 (dossier 02 - Bloc 2)';
e6.fil_rouge.epreuves = D6 + '\\Doc_Reference\\Kit fil rouge\\02 - Bloc 2\\Sujets\n' +
                        '"' + D6 + '\\Doc_Reference\\Kit fil rouge\\02 - Bloc 2\\Corriges"';
e6.modules.deploiement.url = 'https://example.org/teaching/ecole/07-module/essai';
e6.modules.deploiement.site_protege = true;
e6.git.depot = 'https://github.com/compte/Cours_Essai_Fiche.git';
e6.ecosysteme.cours_de_reference = ['C:\\projets\\Cours\\Cours_Ref : labo interactif, modèles pas à pas',
                                    'C:/projets/Cours/Cours_Sans_Apport'];
const p6 = G.construirePrompt(e6, V, AUJ);
const y6 = yamlDe(p6);
const v6 = G.verifications(e6, V, AUJ).map(x => x.page).filter(Boolean).join('\n');
exiger(/titre: "Module d'essai"/.test(y6) && /slug: "module-d-essai"/.test(y6),
       'le titre et l\'identifiant ne se déduisent pas de la fiche module');
exiger(/code_module: "FM03"/.test(y6) && /\n    module: "FM03"/.test(y6) && /rncp: "39781"/.test(y6) &&
       (y6.match(/bloc: "Bloc 2"/g) || []).length === 2, 'le module, le bloc ou le RNCP ne se déduisent pas de la fiche');
exiger(/url: "https:\/\/example\.org\/teaching\/ecole\/07-module\/essai\/"/.test(y6), 'l\'adresse ne reçoit pas sa barre oblique');
exiger(/repertoire_distant: "\/chemin\/vers\/teaching\/ecole\/07-module\/essai"/.test(y6),
       'le répertoire distant ne se déduit pas de l\'adresse');
exiger(/site_protege: true/.test(y6), 'le site protégé ne passe pas dans le YAML');
exiger(/depot: "compte\/Cours_Essai_Fiche"/.test(y6), 'l\'adresse GitHub ne devient pas « compte/nom »');
exiger(/   - Le fil rouge\. Analyse en détail tous les fichiers et sous-dossiers de Doc_Reference\/Kit fil rouge\/, en te concentrant sur le bloc 2 \(dossier 02 - Bloc 2\)\./
       .test(p6), 'la lecture en détail du dossier du fil rouge manque');
exiger(/   - Les sujets d'épreuve\. Les documents de l'épreuve \(sujets, annexes, corrigés\) sont dans Doc_Reference\/Kit fil rouge\/02 - Bloc 2\/Sujets et Doc_Reference\/Kit fil rouge\/02 - Bloc 2\/Corriges\./
       .test(p6), 'les sujets d\'épreuve ne sont pas nommés, ou pas nettoyés');
exiger(/jamais pour en reprendre le contenu/.test(p6) && /vont dans outils\/interdits\.py dès le cadrage/.test(p6),
       'la règle des sujets d\'épreuve manque');
exiger(/Propose à l'auteur la frontière entre ce que le cours fait faire sur le fil rouge/.test(p6) &&
       /Des sujets d'épreuve sont parmi les documents/.test(v6), 'la frontière avec l\'épreuve n\'est pas à trancher');
exiger(/et ce que chacun apporte\. Cours_Ref : labo interactif, modèles pas à pas\./.test(p6) && !/Cours_Sans_Apport :/.test(p6),
       'l\'apport des cours de référence ne passe pas en prose');
exiger(/cours_de_reference: \["C:\/projets\/Cours\/Cours_Ref", "C:\/projets\/Cours\/Cours_Sans_Apport"\]/.test(y6),
       'le YAML des cours de référence garde leur apport');
const ordre6 = ['Le fil rouge.', 'Les sujets d\'épreuve.', 'Les cours de référence', 'Un point à trancher', 'La pédagogie que veut',
                'La façon de travailler', '~~~yaml'].map(x => p6.indexOf(x));
exiger(ordre6.every((x, i) => x > 0 && (i === 0 || x > ordre6[i - 1])), 'les sections ne suivent pas leur ordre : ' + ordre6);
['L\'orientation pratique.', 'La page du fil rouge.', 'Les modèles et les outils.', 'Les schémas des processus.', 'Le labo.',
 'Les corrections expliquées.', 'La relecture adverse.'].forEach(function (t) {
  exiger(p6.indexOf('   - ' + t) > 0, 'la pédagogie « ' + t + ' » manque');
});
exiger(/Une série \(chapitres/.test(p6) && /La question de fin d'étape/.test(p6) && /Aucun mot coupé/.test(p6) &&
       /débit naturel/.test(p6), 'une préférence cochée par défaut manque');
exiger(!/commite à son seul nom/.test(p6) && !/mets en ligne sans/.test(p6),
       'un accord (pousser, mettre en ligne) figure sans être coché');
const fixes = p6.slice(p6.indexOf('La pédagogie que veut'), p6.indexOf('~~~yaml')).split('\n');
exiger(fixes.every(l => l.length <= 104), 'une ligne de la pédagogie ou des préférences dépasse 104 caractères');

// 7. Une fiche module que contredit un champ, une adresse hors de l'adresse de base, un dépôt sans compte.
const e7 = G.etatInitial(V, AUJ);
e7.dossier.chemin = D6;
e7.filieres = G.filieresDeLaPaire(V, 'EADL et ERIS', 'fr').filter(f => f.id === 'eris');
Object.assign(e7.filieres[0], { fiche_module: 'Doc_Reference/ERIS/RNCP39781BC02FM03 - Module d\'essai.docx',
                                module: 'FM04', bloc: 'Bloc 2' });
e7.modules.deploiement.url = 'https://ailleurs.example.net/cours/essai/';
e7.git.depot = 'Cours_Essai_Fiche';
const p7 = G.construirePrompt(e7, V, AUJ);
const y7 = yamlDe(p7);
const v7 = G.verifications(e7, V, AUJ).map(x => x.page).filter(Boolean).join('\n');
exiger(/La fiche module de ERIS indique « FM03 », le champ Module dit « FM04 »/.test(v7) &&
       /indique « FM03 », et le champ Module dit « FM04 » : demande à l'auteur lequel est juste/.test(p7),
       'une fiche qui contredit le module saisi n\'est pas signalée');
exiger(!/le champ Bloc dit/.test(v7), 'un bloc conforme à la fiche est signalé');
exiger(/\n    module: "FM04"/.test(y7), 'la fiche prime sur le champ saisi');
exiger(/url: "https:\/\/ailleurs\.example\.net\/cours\/essai\/"/.test(y7) && /repertoire_distant: ""/.test(y7) &&
       /Le répertoire distant ne se déduit pas de l'adresse publique/.test(p7),
       'une adresse hors de la base donne un répertoire, ou ne le fait pas demander');
exiger(/Le dépôt GitHub s'écrit/.test(v7), 'un dépôt sans compte n\'est pas signalé');

// 8. Un cours préparé dans les valeurs, avec les habitudes de l'auteur (les deux accords cochés, l'audio inactif).
const V8 = Object.assign({}, V, {
  habitudes: Object.assign({}, V.habitudes, { preferences: { synchroniser: true, mise_en_ligne: true },
                                              modules: { audio: { actif: false } } }),
  cours_prepare: { cours: { titre: 'Cours préparé' }, dossier: { chemin: D6 }, fil_rouge: { nom: 'Cas' } }
});
const prep = G.coursPrepare(V8, AUJ);
exiger(prep && prep.cours.titre === 'Cours préparé' && prep.cours.horaires && prep.modules.evaluations &&
       prep.pedagogie.pratique === true, 'le cours préparé n\'est pas complété comme un brouillon');
exiger(G.coursPrepare(V, AUJ) === null, 'un cours préparé apparaît sans « cours_prepare »');
const p8 = G.construirePrompt(prep, V8, AUJ);
exiger(/commite à son seul nom et pousse sur le dépôt privé/.test(p8) &&
       /C'est un accord durable de l'auteur, qui remplace pour ce dépôt privé/.test(p8), 'la synchronisation cochée manque');
exiger(/mets en ligne sans\s+redemander/.test(p8), 'la mise en ligne cochée manque');
exiger(/Une série \(chapitres/.test(p8), 'une préférence par défaut se perd quand les habitudes en cochent d\'autres');
exiger(!/débit naturel/.test(p8) && !/04-audio/.test(p8), 'la préférence de l\'audio figure sans le module audio');
exiger(/"cours_prepare"/.test(G.fichierValeurs(V8)), 'le fichier des valeurs perd le cours préparé');
exiger(G.normaliserDepot('git@github.com:compte/nom.git') === 'compte/nom' &&
       G.separerApport('"C:\\x\\y" : un apport').chemin === 'C:/x/y' && G.separerApport('C:/x/y').apport === '',
       'la forme des dépôts ou des cours de référence se lit mal');

// 9. Ce que l'auteur tranche d'avance, laissé vide : un Jour 1 proche, un TP sur le fil rouge, des sujets d'épreuve,
//    un QCM papier. Les trois questions du cadrage restent, rien n'est donné pour tranché, et le QCM papier garde les
//    valeurs du tronc.
const D9 = 'C:\\projets\\Cours\\Cours_Essai_Tranche';
function etat9() {
  const e = G.etatInitial(V, AUJ);
  e.cours.titre = 'Cours tranché';
  e.cours.dates = '2026-11-23, 2026-11-24, 2026-11-25';
  e.dossier.chemin = D9;
  e.filieres = G.filieresDeLaPaire(V, 'CDWFS et ASRC', 'fr').filter(f => f.id === 'cdwfs');
  e.fil_rouge.epreuves = D9 + '\\Doc_Reference\\Sujets';
  e.modules.tp.actif = true;
  e.modules.tp.sujet = 'une partie du fil rouge';
  e.modules.evaluations.qcm_papier = true;
  return e;
}
const e9 = etat9();
const p9 = G.construirePrompt(e9, V, AUJ);
const v9 = G.verifications(e9, V, AUJ).map(x => x.page).filter(Boolean).join('\n');
exiger(/Le Jour 1 a lieu le lundi 23 novembre 2026, le Jour 2 le mardi 24 novembre 2026, le Jour 3 le mercredi 25 novembre 2026\. Demande d'abord à l'auteur ce qui doit être prêt pour le Jour 1\./
       .test(p9), 'vide, « Prêt pour le Jour 1 » ne laisse pas sa question');
exiger(/Un point à trancher au cadrage\. Le TP s'applique au fil rouge/.test(p9),
       'vide, « Exemples et mini-exercices » ne laisse pas son point à trancher');
exiger(/Un point à trancher au cadrage\. Propose à l'auteur la frontière/.test(p9),
       'vide, « Frontière avec l\'épreuve » ne laisse pas son point à trancher');
exiger(/le prompt fait d'abord demander ce qui doit être prêt/.test(v9) && /fait trancher la frontière/.test(v9),
       'vide, la page n\'annonce plus les questions du cadrage');
exiger(!/Ce que l'auteur a déjà tranché/.test(p9), 'une section des points tranchés sans rien de tranché');
exiger(/\n    qcm_papier:\n      actif: true\n      questions: 0\n      propositions: 4\n      certitude: ""\n      un_par_filiere: false\n/
       .test(yamlDe(p9)), 'vide, le QCM papier ne garde pas les valeurs du tronc');
exiger(!/Un cours général\./.test(p9) && !/La rubrique « Modèles de document »/.test(p9),
       'une pédagogie qui engage la conception figure sans être cochée');
exiger(/Toute question à l'auteur passe par l'outil/.test(p9) && /docs\/Registre-pour-le-gabarit\.md/.test(p9) &&
       /Chaque compte rendu situe le travail/.test(p9) && /La documentation de reprise/.test(p9),
       'un rappel coché dans les valeurs neutres manque');
exiger(!/Les phases du tronc s'enchaînent/.test(p9),
       'un accord durable (enchaîner les phases) figure dans les valeurs neutres');
// Le report du 6 décembre 2026 (M7 à M11) : le prompt de reprise et la signature des documents, cochés par défaut ;
// le registre qui passe au gabarit par un prompt de report ; aucun choix de l'audio tranché dans les valeurs neutres.
const t9 = horsYaml(p9).replace(/\n {5}/g, ' ');
exiger(/Le prompt de reprise, règle de CLAUDE\.md\. docs\/prompts\/01-Prompt-de-reprise\.md/.test(t9) &&
       /La session qui s'arrête crée elle-même la suivante quand l'outil le permet/.test(t9),
       'le rappel du prompt de reprise manque dans les valeurs neutres');
exiger(/sont signés du nom de cours\.auteur, celui du pied de page du site/.test(t9) &&
       /aucune propriété ne nomme un outil de fabrication/.test(t9),
       'le rappel de la signature des documents manque dans les valeurs neutres');
exiger(/Ils passent au gabarit par un prompt de report écrit dans docs\/prompts\//.test(t9) &&
       /la session du cours ne modifie ni ne commite jamais le gabarit/.test(t9) &&
       /ceux des phases 1 et 2 s'y reportent dès sa création, à l'amorçage/.test(t9),
       'le rappel du registre ne dit pas le report par un prompt, ni les phases 1 et 2');
// Le report suivant (M12 à M15) : la session du cours remet elle-même le prompt de report ; l'avis des deux
// experts est coché par défaut ; la relecture adverse se fait en deux passes, avant l'audio ; le polycopié est actif.
exiger(/La session du cours le remet elle-même à la session du gabarit liée à la sienne, ou en crée une/.test(t9) &&
       /l'auteur ne le colle que si l'outil ne permet pas de le remettre/.test(t9) &&
       /note au registre les hachages des commits du report/.test(t9) && !/que l'auteur colle dans une session/.test(t9),
       'le rappel du registre fait encore coller le prompt de report par l\'auteur (M15)');
exiger(/L'avis de deux experts dans chaque question, règle de CLAUDE\.md\./.test(t9) &&
       /un expert du domaine de ce cours et celui d'un expert en pédagogie/.test(t9) &&
       /la recommandation, en premier, se justifie par l'un et par l'autre/.test(t9),
       'l\'avis des deux experts manque dans les valeurs neutres (M13)');
exiger(/La relecture adverse\. Après les évaluations et avant l'écriture des pistes audio/.test(t9) &&
       /en deux passes : d'abord en expert du domaine/.test(t9) && /puis en étudiant débutant/.test(t9) &&
       /Leurs constats reviennent à l'auteur avant toute correction/.test(t9),
       'la relecture adverse ne se fait pas en deux passes avant l\'audio (M12, Q57)');
exiger(e9.modules.polycopie.actif === true && /prompts\/modules\/02-polycopie\.md/.test(p9) &&
       /\nmodules:\n  polycopie:\n    actif: true\n/.test(yamlDe(p9)),
       'le polycopié n\'est pas actif dans les valeurs neutres (M14)');
const V9b = Object.assign({}, V, { habitudes: Object.assign({}, V.habitudes, { modules: { polycopie: { actif: false } } }) });
exiger(!/02-polycopie\.md/.test(G.construirePrompt(G.etatInitial(V9b, AUJ), V9b, AUJ)),
       'une habitude sans polycopié ne le retire pas du prompt');
exiger(!/La couverture de l'audio|Le calendrier de l'audio|La durée des pistes/.test(p9),
       'un choix de l\'audio figure sans être tranché');

// 10. Les mêmes, tranchés : chaque choix rempli retire sa question et passe, en prose, sous « Ce que l'auteur a déjà
//     tranché », entre les précisions et la pédagogie ; le QCM papier remplit son YAML, le reste n'y passe pas.
const e10 = etat9();
Object.assign(e10.cadrage, { pret_jour1: 'langue_racine', avant_jour1: 'aucun', exemples: 'fil_rouge_hors_tp',
  frontiere: 'livrables_du_domaine', travail: 'individuel', notation: 'rapport 50 %, QCM papier 50 %.',
  sources: 'sites officiels du domaine, vérifiés en ligne', plus_tard: true });
Object.assign(e10.modules.tp, { outil: 'Outil fictif', chacun_installe: true });
Object.assign(e10.modules.evaluations.papier, { questions: '20', propositions: '4', reponse_unique: true, duree: '40',
  moment: 'au début du dernier jour', certitude: '+1/0, +2/\u22121, +3/\u22122',
  note: 'proportionnelle, arrondie au dixième', repartition: 'chapitres_lourds' });
e10.modules.evaluations.moteur_entrainement = 'bareme_papier';
Object.assign(e10.modules.audio, { couverture: 'demarche', calendrier: 'au_fil', duree_pistes: 'regle' });
Object.assign(e10.pedagogie, { general: true, modeles_document: true });
e10.preferences.phases = true;
const p10 = G.construirePrompt(e10, V, AUJ);
const y10 = yamlDe(p10);
const v10 = G.verifications(e10, V, AUJ).map(x => x.page).filter(Boolean).join('\n');
exiger(!/Demande d'abord à l'auteur ce qui doit être prêt/.test(p10) &&
       /   - Le calendrier\. Le Jour 1 a lieu le lundi 23 novembre 2026, le Jour 2 le mardi 24 novembre 2026, le Jour 3 le mercredi 25 novembre 2026\.\n/
         .test(p10), 'rempli, « Prêt pour le Jour 1 » laisse sa question, ou le calendrier se perd');
exiger(!/Un point à trancher/.test(p10), 'rempli, un point à trancher reste (exemples ou frontière)');
exiger(/ce qui doit être prêt est déjà tranché/.test(v10) && /la frontière avec l'épreuve est déjà tranchée/.test(v10) &&
       !/Le TP porte sur le fil rouge/.test(v10), 'rempli, la page annonce encore une question du cadrage');
const t10 = horsYaml(p10).replace(/\n {5}/g, ' ');
['Ce qui doit être prêt pour le Jour 1 : tout le cours dans la langue racine',
 'Le travail avant le Jour 1 : aucun. Aucune page ni aucun message',
 'Les exemples commentés et les illustrations portent sur une partie du fil rouge que le TP ne traite pas',
 'Le cours et le TP ne font produire que les livrables du domaine du module',
 'Le mode de travail : individuel.',
 'L\'outil du TP : Outil fictif, que chaque étudiant installe sur son propre poste.',
 'La notation : rapport 50 %, QCM papier 50 %.',
 'Le QCM papier : 20 questions, 4 propositions par question, une seule bonne réponse, 40 minutes, au début du dernier ' +
   'jour. Barème de certitude +1/0, +2/\u22121, +3/\u22122. Note sur 20 proportionnelle, arrondie au dixième. ' +
   'Répartition entre les chapitres : une question de plus aux chapitres les plus lourds du TP ; le QCM blanc de ' +
   'l\'entraînement suit la même.',
 'Le QCM d\'entraînement note au barème du QCM papier, avec trois modes',
 'Les sources, quand aucun ouvrage n\'est fourni : sites officiels du domaine, vérifiés en ligne. Chaque affirmation ' +
   'du cours garde une source vérifiée (règle 3 du tronc).',
 'L\'auteur donnera la promotion exacte de l\'application Livrables, la matière exacte et la page des épreuves plus tard',
 'La couverture de l\'audio : la règle de CLAUDE.md. Une piste au début de chaque section de chapitre, de chaque ' +
   'partie du TP et de chacune de ses sections d\'introduction, et une par modèle de document',
 'Le calendrier de l\'audio : le témoin d\'abord, puis les pistes au fil des jours',
 'La durée des pistes : la règle de CLAUDE.md. Chacune se dose selon le contenu, de 45 secondes à 3 minutes',
 'Un cours général.', 'La rubrique « Modèles de document ».'].forEach(function (t) {
  exiger(t10.indexOf(t) > 0, 'rempli, le prompt ne dit pas : « ' + t.slice(0, 70) + ' »');
});
exiger(/Les phases du tronc s'enchaînent dans leur ordre/.test(t10) &&
       /C'est un accord durable de l'auteur, qui remplace entre deux phases la question de fin d'étape/.test(t10),
       'cochée, la case des phases ne donne pas son accord durable');
exiger(/\n    qcm_papier:\n      actif: true\n      questions: 20\n      propositions: 4\n      certitude: "\+1\/0, \+2\/\u22121, \+3\/\u22122"\n/
       .test(y10), 'rempli, le QCM papier ne passe pas dans le YAML');
exiger(!/Outil fictif|langue_racine|bareme_papier|rapport 50|plus_tard|demarche|au_fil|duree_pistes|couverture/.test(y10),
       'un choix tranché est passé dans le YAML');
exiger(!/Les capsules, le polycopié/.test(t10) && !/Le polycopié et les traductions suivent/.test(t10) &&
       /Le polycopié de la langue racine se fait dès l'arrêt du contenu, pendant l'enregistrement des pistes, sans retarder la mise en ligne ; les traductions suivent, après la session\./.test(t10),
       '« Prêt pour le Jour 1 » règle encore le moment des capsules, ou met le polycopié après la session (Q62)');
exiger(/Le calendrier de l'audio : le témoin d'abord, puis les pistes au fil des jours, chacune prête avant le jour qui l'emploie\. Une piste s'enregistre après la lecture adverse du contenu qu'elle décrit et ses corrections, et après les figures de sa section\./.test(t10),
       'le calendrier de l\'audio ne place pas la lecture adverse et les figures avant chaque piste (Q57, Q61)');
// Sans le module audio, ses choix ne passent pas dans le prompt.
const e10c = etat9();
e10c.modules.audio.actif = false;
Object.assign(e10c.modules.audio, { couverture: 'demarche', calendrier: 'avant', duree_pistes: 'regle' });
exiger(!/La couverture de l'audio|Le calendrier de l'audio|La durée des pistes/.test(G.construirePrompt(e10c, V, AUJ)),
       'un choix de l\'audio passe dans le prompt sans le module audio');
const ordre10 = ['Ce que l\'auteur a précisé', 'Ce que l\'auteur a déjà tranché', 'La pédagogie que veut',
                 'La façon de travailler', '~~~yaml'].map(x => p10.indexOf(x));
exiger(ordre10.every((x, i) => x > 0 && (i === 0 || x > ordre10[i - 1])), 'les sections ne suivent pas leur ordre : ' + ordre10);
exiger(p10.slice(p10.indexOf('Ce que l\'auteur a déjà tranché'), p10.indexOf('~~~yaml')).split('\n').every(l => l.length <= 104),
       'une ligne des points tranchés dépasse 104 caractères');
// Les informations d'école déjà données ne sont pas annoncées pour plus tard ; le nombre de propositions seul, qui a
// une valeur par défaut, ne dit pas le QCM papier tranché ; l'outil sans son nom garde l'installation par chacun.
const e10b = etat9();
e10b.cadrage.plus_tard = true;
Object.assign(e10b.filieres[0], { promotion_app: '2026-2027 \u203a Promotion', matiere_app: 'Matière',
                                  page_epreuves: 'https://example.org/' });
e10b.modules.evaluations.papier.propositions = 5;
e10b.modules.tp.chacun_installe = true;
const p10b = G.construirePrompt(e10b, V, AUJ).replace(/\n {5}/g, ' ');
exiger(!/Les informations d'école/.test(p10b), 'des informations d\'école déjà données sont annoncées pour plus tard');
exiger(!/Le QCM papier :/.test(p10b), 'le nombre de propositions seul fait dire le QCM papier tranché');
exiger(/L'outil du TP, que le cadrage précise, s'installe sur le poste de chaque étudiant\./.test(p10b),
       'l\'installation de l\'outil par chacun se perd quand l\'outil n\'est pas nommé');

// 11. Des habitudes partielles se complètent des valeurs par défaut (le cadrage, et le QCM papier fusionné en
//     profondeur) ; un brouillon d'avant le 5 décembre 2026 reçoit les champs nouveaux ; chaque menu de la page a ses
//     consignes, et chaque case du générateur sa place dans la page.
const V11 = Object.assign({}, V, { habitudes: Object.assign({}, V.habitudes, {
  cadrage: { frontiere: 'livrables_du_domaine' }, modules: { evaluations: { papier: { questions: 20 } } } }) });
const e11 = G.etatInitial(V11, AUJ);
exiger(e11.cadrage.frontiere === 'livrables_du_domaine' && e11.cadrage.pret_jour1 === '' &&
       e11.modules.evaluations.papier.questions === 20 && e11.modules.evaluations.papier.propositions === 4 &&
       e11.modules.evaluations.qcm_entrainement === true && e11.modules.evaluations.moteur_entrainement === '',
       'des habitudes partielles ne se complètent pas des valeurs par défaut');
const ancien = JSON.parse(JSON.stringify(e1));
delete ancien.cadrage;
delete ancien.modules.evaluations.papier;
delete ancien.modules.tp.outil;
ancien.modules.audio = { actif: true, capsules: '' };
delete ancien.preferences.prompt_reprise;
delete ancien.preferences.avis_expert;
const c11 = G.completer(ancien, V, AUJ);
exiger(c11.cadrage && c11.cadrage.pret_jour1 === '' && c11.cadrage.plus_tard === false && c11.modules.evaluations.papier &&
       c11.modules.evaluations.papier.propositions === 4 && c11.modules.tp.outil === '' &&
       c11.modules.audio.couverture === '' && c11.modules.audio.duree_pistes === '' &&
       c11.preferences.prompt_reprise === true && c11.preferences.avis_expert === true,
       'un brouillon ancien ne reçoit pas les champs nouveaux');
const page = fs.readFileSync(path.join(__dirname, 'index.html'), 'utf8');
const menus = [...page.matchAll(/<select data-champ="([^"]+)">([\s\S]*?)<\/select>/g)]
  .map(m => ({ cle: m[1].split('.').pop(), valeurs: [...m[2].matchAll(/<option value="([^"]*)">/g)].map(o => o[1]).filter(Boolean) }))
  .filter(s => G.CHOIX[s.cle]);
exiger(menus.length === Object.keys(G.CHOIX).length, 'un choix n\'a pas son menu dans la page : ' + menus.map(s => s.cle));
menus.forEach(function (s) {
  exiger(s.valeurs.join() === Object.keys(G.CHOIX[s.cle]).join(),
         'le menu « ' + s.cle + ' » et ses consignes diffèrent : ' + s.valeurs + ' / ' + Object.keys(G.CHOIX[s.cle]));
});
exiger(Object.keys(G.DEFAUTS.habitudes.cadrage).every(k => page.indexOf('data-champ="cadrage.' + k + '"') > 0) &&
       G.PEDAGOGIE.concat(G.PREFERENCES).every(x => page.indexOf('.' + x.cle + '"') > 0),
       'une case ou un champ du générateur manque dans la page');

[p1, p2, p3, p4, p6, p7, p8, p9, p10].forEach(function (p, i) {
  exiger(!/[\u2014]| \u2013 /.test(p), 'prompt ' + (i + 1) + ' : un tiret cadratin ou demi-cadratin');
  exiger(!/\\/.test(p), 'prompt ' + (i + 1) + ' : un antislash (les chemins s\'écrivent avec des barres obliques)');
  exiger(!/\bphases? 0\b|[ée]tape z[ée]ro/i.test(p), 'prompt ' + (i + 1) + ' : une numérotation qui commence à zéro');
});

if (ecarts.length) {
  ecarts.forEach(function (e) { console.log('  \u2717 ' + e); });
  console.log('Générateur : ' + ecarts.length + ' écart(s)');
  process.exit(1);
}
console.log('Générateur : 11 cas, aucun écart');
