/* =================================================================
   page.js : l'interface du générateur (generateur/index.html).

   Chaque champ du formulaire porte data-champ (un chemin dans l'état du cours, « cours.titre ») ou data-valeur (un
   chemin dans les valeurs habituelles, « hebergement.url_base »). À chaque saisie, le prompt se refait, et le
   brouillon se garde dans ce navigateur (localStorage, une commodité : la page marche sans). Les valeurs habituelles,
   elles, vivent dans valeurs.local.js, que la page ne peut pas écrire : « Enregistrer » le télécharge, avec le cours
   en cours de saisie (« cours_prepare »), que l'on reprend ainsi sur un autre poste. Les points à vérifier
   (promotion, bloc, module, fiche module, Jour 1 proche, consigne glissée dans un champ court) s'affichent au-dessus
   du prompt, refaits eux aussi à chaque saisie. Ce que l'auteur tranche d'avance (« cadrage ») devient une habitude
   comme la pédagogie ; l'outil du TP, propre au cours, n'en devient pas une.

   Sans brouillon, la page s'ouvre sur le cours préparé de valeurs.local.js, s'il y en a un ; avec un brouillon d'un
   autre cours, un encadré propose de le charger. Un brouillon garde les valeurs retouchées dans la page tant que le
   fichier dont il est parti n'a pas changé : un valeurs.local.js remplacé (corrigé, ou venu de l'autre poste)
   reprend la main, sans quoi l'ancien brouillon masquerait la nouvelle version.

   La copie publiée (site/generateur/, écrite par outils/publier_generateur.py) porte data-publiee sur <html>.
   valeurs.local.js, qui garde l'adresse de l'auteur et ses chemins, ne se publie jamais : elle part du modèle
   (valeurs.exemple.js), et « Enregistrer » y garde les valeurs habituelles dans ce navigateur. Les éléments
   .mode-local et .mode-publiee ne s'affichent que dans leur version de la page.
   ================================================================= */
(function () {
  'use strict';
  var G = window.GENERATEUR;
  var CLE = 'generateur-cours:brouillon';
  var PUBLIEE = document.documentElement.hasAttribute('data-publiee');
  var CLE_VALEURS = 'generateur-cours:valeurs';
  function valeursGardees() {
    if (!PUBLIEE) return null;
    try { return JSON.parse(window.localStorage.getItem(CLE_VALEURS) || 'null'); } catch (e) { return null; }
  }
  function valeursDuFichier() { return valeursGardees() || window.VALEURS_HABITUELLES || null; }
  function valeursDeDepart() { return G.valeurs(valeursDuFichier()); }
  // L'empreinte des valeurs dont la page est partie, gardée avec le brouillon.
  var SOURCE = JSON.stringify(valeursDuFichier());
  var V = valeursDeDepart();
  var brouillon = lireBrouillon();
  var etat = G.completer(brouillon || G.coursPrepare(V, new Date()) || G.etatInitial(V, new Date()), V, new Date());

  function lireBrouillon() {
    try {
      var b = JSON.parse(window.localStorage.getItem(CLE) || 'null');
      if (!b || !b.etat) return null;
      if (b.valeurs && b.source === SOURCE) V = G.valeurs(b.valeurs);
      return b.etat;
    } catch (e) { return null; }
  }
  function garderBrouillon() {
    try {
      window.localStorage.setItem(CLE, JSON.stringify({ etat: etat, valeurs: V, source: SOURCE }));
    } catch (e) { /* sans stockage */ }
  }
  function copie(o) { return o == null ? o : JSON.parse(JSON.stringify(o)); }

  function lire(o, chemin) {
    return chemin.split('.').reduce(function (x, k) { return x == null ? undefined : x[k]; }, o);
  }
  function ecrire(o, chemin, v) {
    var ks = chemin.split('.');
    for (var i = 0; i < ks.length - 1; i++) {
      if (o[ks[i]] == null) o[ks[i]] = /^\d+$/.test(ks[i + 1]) ? [] : {};
      o = o[ks[i]];
    }
    o[ks[ks.length - 1]] = v;
  }

  // ---------------------------------------------------------------- les filières
  function options() {
    var l = [{ v: '', t: 'Aucune filière' }];
    Object.keys(V.filieres || {}).forEach(function (paire) {
      var membres = V.filieres[paire] || [];
      if (membres.length > 1) l.push({ v: paire, t: paire });
      membres.forEach(function (f) { l.push({ v: paire + '|' + f.id, t: f.code + ' seule' }); });
    });
    return l;
  }
  function choisirFilieres(valeur) {
    etat.paire = valeur;
    if (!valeur) { etat.filieres = []; return; }
    var morceaux = valeur.split('|');
    var toutes = G.filieresDeLaPaire(V, morceaux[0], etat.cours.racine);
    etat.filieres = morceaux[1] ? toutes.filter(function (f) { return f.id === morceaux[1]; }) : toutes;
  }
  var CHAMPS_FILIERE = [
    ['code', 'Sigle'], ['nom', 'Titre RNCP'], ['court', 'Nom court'], ['rncp', 'RNCP'], ['palette', 'Palette'],
    ['epreuve', 'Épreuve (EC…)'], ['bloc', 'Bloc'], ['module', 'Module (FM…)'],
    ['page_epreuves', 'Page des épreuves (https://…)'],
    ['fiche_module', 'Fiche module (chemin ; son nom donne le RNCP, le bloc et le module)'],
    ['grille', "Grille d'évaluation (chemin)"], ['promotion_app', 'Promotion exacte (Année › Promotion)'],
    ['matiere_app', 'Matière exacte dans Livrables'], ['fil_rouge', 'Projet fil rouge de la filière (en quelques mots)']
  ];
  function dessinerFilieres() {
    var boite = document.getElementById('filieres');
    boite.innerHTML = '';
    etat.filieres.forEach(function (f, i) {
      var carte = document.createElement('fieldset');
      carte.className = 'filiere';
      var titre = document.createElement('legend');
      titre.textContent = 'Filière ' + (f.code || f.id);
      carte.appendChild(titre);
      CHAMPS_FILIERE.forEach(function (c) {
        var lab = document.createElement('label');
        lab.textContent = c[1];
        var champ;
        if (c[0] === 'palette') {
          champ = document.createElement('select');
          [''].concat(G.PALETTES).forEach(function (p) {
            var o = document.createElement('option');
            o.value = p;
            o.textContent = p || 'à choisir';
            champ.appendChild(o);
          });
        } else {
          champ = document.createElement('input');
          champ.type = 'text';
        }
        champ.setAttribute('data-champ', 'filieres.' + i + '.' + c[0]);
        lab.appendChild(champ);
        carte.appendChild(lab);
      });
      boite.appendChild(carte);
    });
    relier(boite);
    remplir(boite);
  }

  // ---------------------------------------------------------------- le formulaire
  function remplir(portee) {
    (portee || document).querySelectorAll('[data-champ],[data-valeur]').forEach(function (el) {
      var champ = el.getAttribute('data-champ'), cible = champ ? etat : V;
      var chemin = champ || el.getAttribute('data-valeur');
      var v = lire(cible, chemin);
      if (el.type === 'checkbox') el.checked = !!v;
      else if (el.getAttribute('data-liste') === 'lignes') el.value = (v || []).join('\n');
      else el.value = v == null ? '' : v;
    });
  }
  function relier(portee) {
    (portee || document).querySelectorAll('[data-champ],[data-valeur]').forEach(function (el) {
      if (el.dataset.relie) return;
      el.dataset.relie = '1';
      el.addEventListener(el.type === 'checkbox' || el.tagName === 'SELECT' ? 'change' : 'input', function () {
        var champ = el.getAttribute('data-champ'), cible = champ ? etat : V;
        var chemin = champ || el.getAttribute('data-valeur');
        var v = el.type === 'checkbox' ? el.checked
          : el.getAttribute('data-liste') === 'lignes' ? el.value.split('\n').map(function (x) { return x.trim(); }).filter(Boolean)
          : el.value;
        ecrire(cible, chemin, v);
        if (chemin === 'cours.racine' && etat.paire) { choisirFilieres(etat.paire); dessinerFilieres(); }
        rafraichir();
      });
    });
  }

  // Les valeurs déduites (titre, module et bloc d'après la fiche module, slug, dépôt, adresse, répertoire)
  // s'affichent en indication tant que le champ est vide.
  function indications() {
    var p = G.parametres(etat, V);
    var ind = {
      'cours.titre': p.cours.titre, 'cours.slug': p.cours.slug, 'cours.code_module': p.cours.code_module,
      'cours.bloc': p.cours.bloc, 'git.depot': p.git.depot,
      'modules.deploiement.url': p.modules.deploiement.url,
      'modules.deploiement.repertoire_distant': p.modules.deploiement.repertoire_distant
    };
    p.filieres.forEach(function (f, i) {
      ['rncp', 'bloc', 'module'].forEach(function (k) { ind['filieres.' + i + '.' + k] = f[k]; });
    });
    Object.keys(ind).forEach(function (k) {
      var el = document.querySelector('[data-champ="' + k + '"]');
      if (el) el.placeholder = ind[k] ? 'déduit : ' + ind[k] : '';
    });
  }

  function rafraichir() {
    var maintenant = new Date();
    document.getElementById('prompt').value = G.construirePrompt(etat, V, maintenant);
    var points = G.verifications(etat, V, maintenant).filter(function (x) { return x.page; });
    var boite = document.getElementById('points'), ul = boite.querySelector('ul');
    ul.innerHTML = '';
    points.forEach(function (x) {
      var li = document.createElement('li');
      li.textContent = x.page;
      ul.appendChild(li);
    });
    boite.hidden = !points.length;
    indications();
    garderBrouillon();
  }

  // L'encadré du cours préparé : visible quand un autre cours occupe la page (un brouillon, ou « Recommencer »).
  function montrerPrepare(visible) {
    var prep = G.coursPrepare(V, new Date());
    var boite = document.getElementById('prepare');
    boite.hidden = !(visible && prep);
    if (prep) document.getElementById('prepare-titre').textContent = prep.cours.titre || G.nomDuDossier(prep.dossier.chemin);
  }
  function memeCours(a, b) {
    return !!a && !!b && a.cours.titre === b.cours.titre && String(a.dossier.chemin) === String(b.dossier.chemin);
  }

  function annoncer(t) {
    var m = document.getElementById('message');
    m.textContent = t;
    window.setTimeout(function () { if (m.textContent === t) m.textContent = ''; }, 5000);
  }

  function telecharger(nom, texte, type) {
    var lien = document.createElement('a');
    lien.href = URL.createObjectURL(new Blob([texte], { type: type + ';charset=utf-8' }));
    lien.download = nom;
    document.body.appendChild(lien);
    lien.click();
    window.setTimeout(function () { URL.revokeObjectURL(lien.href); lien.remove(); }, 0);
  }

  function copier() {
    var zone = document.getElementById('prompt'), texte = zone.value;
    var repli = function () {
      zone.focus();
      zone.select();
      try { document.execCommand('copy'); annoncer('Prompt copié.'); }
      catch (e) { annoncer('Copie impossible : sélectionnez le texte et copiez-le à la main.'); }
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(texte).then(function () { annoncer('Prompt copié.'); }, repli);
    } else {
      repli();
    }
  }

  // Les habitudes que l'on garde d'un cours à l'autre, prises dans le formulaire, et le cours en cours de saisie.
  function valeursAEnregistrer() {
    var h = Object.assign({}, V.habitudes, {
      palette: etat.cours.palette, horaires: etat.cours.horaires, ton: etat.cours.ton,
      langues: G.parametres(etat, V).cours.langues, modules: copie(etat.modules), cadrage: copie(etat.cadrage),
      pedagogie: copie(etat.pedagogie), preferences: copie(etat.preferences)
    });
    // Ce qui n'appartient qu'à ce cours ne devient pas une habitude.
    var m = h.modules;
    m.deploiement = Object.assign({}, m.deploiement, { url: '', repertoire_distant: '', zones_protegees: '' });
    m.tp = Object.assign({}, m.tp, { sujet: '', outil: '' });
    m.audio = Object.assign({}, m.audio, { capsules: '' });
    m.complements = Object.assign({}, m.complements, { simulateurs: '' });
    var r = Object.assign({}, V, { habitudes: h, ecosysteme: etat.ecosysteme, dossier_documents: etat.dossier.documents });
    if (etat.cours.titre) r.cours_prepare = copie(etat);
    return r;
  }

  function demarrer() {
    document.querySelectorAll('.mode-local').forEach(function (el) { el.hidden = PUBLIEE; });
    document.querySelectorAll('.mode-publiee').forEach(function (el) { el.hidden = !PUBLIEE; });
    if (PUBLIEE) document.getElementById('valeurs-modele').hidden = !!valeursGardees();
    else if (!window.VALEURS_HABITUELLES) document.getElementById('sans-valeurs').hidden = false;
    var sel = document.getElementById('paire');
    options().forEach(function (o) {
      var el = document.createElement('option');
      el.value = o.v;
      el.textContent = o.t;
      sel.appendChild(el);
    });
    sel.value = etat.paire || '';
    sel.addEventListener('change', function () { choisirFilieres(sel.value); dessinerFilieres(); rafraichir(); });
    relier();
    remplir();
    dessinerFilieres();
    montrerPrepare(!!brouillon && !memeCours(etat, G.coursPrepare(V, new Date())));
    document.getElementById('charger-prepare').addEventListener('click', function () {
      var prep = G.coursPrepare(V, new Date());
      if (!prep) return;
      etat = prep;
      sel.value = etat.paire || '';
      remplir();
      dessinerFilieres();
      rafraichir();
      montrerPrepare(false);
      annoncer('Cours préparé chargé : ' + (etat.cours.titre || 'sans titre') + '.');
    });
    document.getElementById('copier').addEventListener('click', copier);
    document.getElementById('telecharger').addEventListener('click', function () {
      var nom = 'prompt-lancement-' + (G.parametres(etat, V).cours.slug || 'cours') + '.md';
      telecharger(nom, document.getElementById('prompt').value + '\n', 'text/markdown');
      annoncer('Prompt téléchargé : ' + nom + '.');
    });
    document.getElementById('enregistrer').addEventListener('click', function () {
      if (PUBLIEE) {
        try {
          window.localStorage.setItem(CLE_VALEURS, JSON.stringify(valeursAEnregistrer()));
          document.getElementById('valeurs-modele').hidden = true;
          annoncer('Valeurs habituelles gardées dans ce navigateur : la page en repartira, même après « Recommencer ».');
        } catch (e) {
          annoncer('Ce navigateur ne garde rien, en navigation privée par exemple : vos valeurs valent pour cette visite seulement.');
        }
        return;
      }
      telecharger('valeurs.local.js', G.fichierValeurs(valeursAEnregistrer()), 'text/javascript');
      annoncer('valeurs.local.js téléchargé, avec ce cours : placez-le dans le dossier generateur/, à la place de l\'ancien, sur chaque poste.');
    });
    document.getElementById('recommencer').addEventListener('click', function () {
      try { window.localStorage.removeItem(CLE); } catch (e) { /* sans stockage */ }
      V = valeursDeDepart();
      etat = G.etatInitial(V, new Date());
      sel.value = '';
      remplir();
      dessinerFilieres();
      rafraichir();
      montrerPrepare(true);
      annoncer('Brouillon vidé : la page repart de vos valeurs habituelles.');
    });
    rafraichir();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', demarrer);
  else demarrer();
})();
