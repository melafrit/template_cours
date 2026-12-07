# -*- coding: utf-8 -*-
"""La fiche du polycopié du cours (module 02) : ce que le livret ne peut pas tirer du site.

Le titre, le sous-titre et l'auteur viennent de site/assets/js/course-data.js, sauf à les remplacer ici ; les
chapitres aussi. Le reste se décide avec l'auteur, une question à la fois (prompts/modules/02-polycopie.md) :

  pied_couverture  le pied de la page de garde (le cursus, le bloc), dans les deux langues
  categorie        la catégorie des propriétés du Word et du PDF
  mots_cles        les mots-clés des propriétés du Word et du PDF, dans les deux langues ; à défaut, le titre
  annee            l'année du copyright : la seule date imprimée dans le livret
  presentation     « À propos de l'auteur », validée par l'auteur et imprimée mot pour mot ; le livret refuse de
                   s'écrire dans une langue où elle manque
  fiction          la phrase des mentions légales qui dit le cas fictif, s'il y en a un
  copyright        la mention de droits, dans les deux langues, où {annee} et {auteur} se remplacent ; à défaut,
                   « © {annee} {auteur}. Tous droits réservés. » Un cours qui publie son contenu sous une licence (le
                   pied de ses pages) la dit ici et dans « usage », pour que le livret n'accorde pas moins que le site
  usage            la phrase des mentions sur l'usage permis du livret, dans les deux langues ; à défaut, celle des
                   libellés (l'usage personnel et pédagogique, toute autre diffusion soumise à l'accord de l'auteur)
  adresses         {langue : {domaine : (nom dans le texte, légende du QR code)}} : aucune adresse ne s'imprime, un
                   lien dont le texte est une adresse prend ce nom, et son QR code va dans la marge
  produits         les noms qui ont la forme d'une adresse et restent écrits : un produit (« draw.io »), un nom de
                   fichier que la règle des adresses prendrait pour un domaine (« demarrer.sh »)
  minuscules       les noms qui gardent leur minuscule initiale en vedette (glossaire, index, marge)
  temoin           les numéros des chapitres du témoin (generer_polycopie.py --temoin) ; quand le cours a des
                   exercices corrigés, l'un d'eux au moins y figure
  corrections      {langue : [résumés]} : le texte du résumé (<summary>) des encadrés repliés qui portent la
                   correction d'un exercice (« Voir la correction »). Aucune réponse ne s'imprime : le livret écrit à
                   leur place une ligne qui invite à chercher d'abord sur papier, et un QR code « CORRIGÉ EN LIGNE »
                   mène à la section de l'exercice. À défaut, aucun encadré replié n'est une correction
  sections_en_page {langue : [textes]} : une section de niveau 2 dont le titre contient l'un de ces textes commence
                   une page. Elle sert à une synthèse dont la grande figure déborde dans la marge, que Word
                   privait de place pour ses QR codes en bas d'une page déjà chargée. À défaut, aucune
  parties          les pages du site qui suivent les chapitres dans le livret, jamais dans le témoin (une étude de
                   cas, le sujet d'un TP sans sa correction protégée) : chacune s'ouvre par une page de partie, au
                   libellé de son badge sur le site, avec un mini-sommaire « DANS CETTE PARTIE ». À défaut, aucune
  edition          la mention d'édition, dans les deux langues (« Deuxième édition ») : un livret qui remplace le
                   précédent sous le même nom le dit ; la page Polycopié du site affiche la même ; à défaut,
                   « Première édition »
  site_texte       la phrase des mentions qui présente le site (à défaut, celle des libellés)
  couleurs         la palette du site, si elle n'est pas le bleu nuit et le doré du gabarit : primaire, primaire_fonce,
                   accent, accent_fonce (et, au besoin, encre, ardoise, filet, fond_primaire, fond_accent, fond_gris,
                   fond_piege, brique), en hexadécimal ; vérifier le contraste sur blanc (polycopie.gabarit.contraste)
  site_protege     True si tout le site demande des identifiants : les QR codes du site se vérifient alors dans le
                   dépôt (la chaîne ne s'authentifie jamais), et les mentions disent où trouver ses identifiants
  acces            où l'étudiant trouve ses identifiants (« repris dans le cahier de texte »), dans les deux
                   langues, jamais les identifiants eux-mêmes ; à défaut, la phrase des libellés
  verifiees_a_la_main
                   {adresse : (date de la lecture AAAA-MM-JJ, titre de la page lue)} : les adresses hors du site que
                   la chaîne ne peut pas lire (refusées aux robots, et à Chrome sans interface), lues à la main dans
                   un navigateur ; le contrôle des QR codes les accepte 90 jours (polycopie/qr.py,
                   VALIDITE_A_LA_MAIN), puis refuse le livret jusqu'à une nouvelle lecture, qui met à jour la date
                   et le titre

La démonstration : la présentation de l'auteur dit ce qu'elle doit devenir ; nouveau_cours.py la vide pour un cours
créé, que l'auteur remplit avant le premier livret.
"""

LIVRET = dict(
    titre=None,                       # None : le titre du cours (course-data.js)
    sous_titre=None,                  # None : son sous-titre
    pied_couverture={"fr": "Cours de démonstration · Template de site de cours",
                     "en": "Demo course · Course website template"},
    categorie={"fr": "Template de site de cours", "en": "Course website template"},
    annee=2026,
    presentation={
        "fr": ("Ce texte présente l'auteur du cours : son parcours, ce qu'il enseigne et ce qui l'a conduit à écrire "
               "ce cours. Dans un cours créé depuis le gabarit, l'auteur l'écrit et le valide dans outils/livret.py ; "
               "le livret l'imprime alors mot pour mot."),
        "en": ("This text introduces the author of the course: their background, what they teach, and what led them "
               "to write this course. In a course created from the template, the author writes and approves it in "
               "outils/livret.py; the course book then prints it word for word."),
    },
    fiction={"fr": "", "en": ""},
    copyright={"fr": "", "en": ""},   # vide : « Tous droits réservés » des libellés
    usage={"fr": "", "en": ""},
    adresses={"fr": {}, "en": {}},
    produits=(),
    minuscules=(),
    temoin=["1"],
    # Le résumé des encadrés repliés qui portent une correction : le livret ne les imprime pas.
    corrections={"fr": ["Voir la correction"], "en": ["See the answer"]},
    sections_en_page={"fr": [], "en": []},
    parties=[],
)
