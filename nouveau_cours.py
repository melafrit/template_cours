#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fabrique un nouveau cours à partir de ce template.

    cp cours.exemple.json cours.json      # puis remplissez-le
    python3 nouveau_cours.py              # crée le cours dans le dossier « sortie »

    python3 nouveau_cours.py --essai      # dit ce qu'il ferait, sans rien écrire
    python3 nouveau_cours.py --config autre.json --sortie ../ailleurs
    python3 nouveau_cours.py --ecraser    # accepte un dossier de sortie non vide, dont il garde
                                          # les fichiers locaux (secrets, carnets, destination)

CE QUE FAIT CE SCRIPT, et ce qu'il ne fait pas.

Il met en place la MÉCANIQUE : l'arborescence, la charte, la navigation, les
squelettes de chapitres, les outils, la documentation. Il ne rédige AUCUN
contenu pédagogique. Le contenu s'écrit ensuite, avec la skill
« creer-cours-template », qui commence par lire vos documents de référence
déposés dans sources/ et vous pose ses questions de cadrage une à une.

Cette séparation est volontaire. Un script qui inventerait des chapitres
produirait un cours générique, et un cours générique ne sert personne.

LE CHAPITRE VITRINE EST CONSERVÉ, sous le nom `_modele.html`. Il n'apparaît
pas dans la navigation, l'underscore le signale, mais il reste consultable
et surtout copiable : c'est le seul endroit où l'on voit les sept composants
appelés pour de vrai, avec le motif bilingue à recopier.
"""

import argparse
import datetime
import fnmatch
import importlib.util
import io
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse

RACINE = os.path.dirname(os.path.abspath(__file__))
CONFIG_DEFAUT = os.path.join(RACINE, "cours.json")

# La console Windows n'est pas en UTF-8 par défaut : sans cela, les accents des
# messages sortent en charabia. Sans effet sur macOS et Linux.
for flux in (sys.stdout, sys.stderr):
    try:
        flux.reconfigure(encoding="utf-8")
    except Exception:
        pass
MODELE = os.path.join(RACINE, "cours.exemple.json")

PALETTES = ("marine", "emeraude", "prune", "ardoise", "bordeaux")

# Ce qui est copié tel quel dans le nouveau cours. CLAUDE.md suit à part
# (contrat_du_cours) : ses passages propres au template en sont retirés, et
# son § 3 devient celui du cours (SECTIONS_DU_COURS).
COPIER = ["site", "outils", "prompts", "docs", ".claude", "deploiement", "tools",
          "demarrer.py", "demarrer.bat", "demarrer.command",
          ".gitattributes", ".gitignore", ".editorconfig",
          ".rgignore",      # cache les secrets aux recherches (Grep ignore le .gitignore, pas ce fichier)
          "LICENSE", "LICENSE-CONTENT.md"]

# Jamais recopié avec l'arborescence : secrets, carnets d'envoi, sorties
# régénérables, réglages locaux. Les deux secrets utiles à un nouveau cours
# suivent à part, octet pour octet et sans être ouverts (SECRETS_LOCAUX).
REGENERABLES = ("__pycache__", "*.pyc", "_tmp*", "out", "manifeste.json.tmp")
# Ce qui appartient au cours et que le template ne fournit jamais : --ecraser le laisse en place (garder_locaux). Le
# registre pour le gabarit (REGISTRE) en fait partie : versionné avec le cours, il n'est tenu que par lui. De même les
# prompts du cours, numérotés dans docs/prompts/ (le prompt de lancement, le prompt de reprise PROMPT_REPRISE, les
# prompts de report au gabarit) : un dossier déjà préparé les garde, même avec --ecraser.
LOCAUX = ("elevenlabs.json", "*.config.json", "config.json", "manifeste.json", "known_hosts", "destination.json",
          "quarantaine", "acces.json", "acces-zones.json", "Cahier_de_texte*.docx", "Cahier_de_texte*.txt",
          "Import_Livrables*", "settings.local.json", "Registre-pour-le-gabarit.md", "[0-9][0-9]-Prompt-de-*.md")
NE_PAS_COPIER = shutil.ignore_patterns(*(REGENERABLES + LOCAUX))

# Les secrets qui servent à tous les cours de l'auteur (la clé ElevenLabs et sa
# voix, les accès à l'hébergement) se recopient tels quels dans le nouveau
# cours, en local : jamais ouverts, jamais affichés, et seulement si le
# .gitignore du cours les exclut. Un secret que le dossier du cours a déjà reste
# le sien, jamais remplacé (copier_secrets). La destination, elle, est propre à
# chaque cours : deploiement/destination.json, écrit d'après le bloc « publication ».
# (chemin, bloc qui le rend utile, motifs du .gitignore qui doivent l'exclure)
SECRETS_LOCAUX = [
    ("outils/elevenlabs.json", None, ("**/elevenlabs.json", "outils/elevenlabs.json")),
    ("deploiement/config.json", "deploiement", ("deploiement/config.json",)),
]

# Racines d'hébergement : un cours ne s'y publie jamais (voir deploiement/deployer.py).
RACINES_HEBERGEMENT = ("/", "/www", "/htdocs", "/public_html")

# Le registre pour le gabarit (CLAUDE.md, § 2, « Le dialogue ») : chaque question posée à l'auteur, sa réponse et sa
# destination dans le gabarit, pour que le prompt de lancement suivant la porte déjà. Créé vide, jamais remplacé.
REGISTRE = "docs/Registre-pour-le-gabarit.md"

# Le prompt de reprise (CLAUDE.md, § 2, « Le dialogue ») : un modèle à remplir, créé avec le cours, jamais remplacé.
# Une nouvelle session reprend le travail à partir de lui, sans relire tout le suivi.
PROMPT_REPRISE = "docs/prompts/01-Prompt-de-reprise.md"

# Les passages du CLAUDE.md propres au template, retirés du contrat d'un cours créé.
BLOC_GABARIT = re.compile(r"\n?<!-- gabarit:debut -->.*?<!-- gabarit:fin -->\n?", re.S)

# Une section numérotée propre au template laisse sa place, dans un cours, à une section du cours sous le même numéro.
# Le tronc, les modules et les outils, recopiés dans le cours, renvoient à « CLAUDE.md, § 4 » ou « § 6 » : renuméroter
# les sections du cours, comme on le faisait, les envoyait une section trop loin (relevé du 6 décembre 2026).
SECTIONS_DU_COURS = {3: """## 3. Reprendre le travail sur ce cours

À la reprise du travail, le prompt de reprise (`%s`)
se lit en premier : il dit où en est le travail et par quoi reprendre, et renvoie
aux documents de suivi, dont on ne lit que les passages utiles. `TODO.md` tient
ce qui reste à faire, `docs/02-Etat-d-avancement.md` les phases du tronc, et
`docs/01-Decisions-de-conception.md` les décisions Dnn ;
`%s` garde ce qui partira dans le gabarit. Tant
qu'il reste à remplir, le travail suit le tronc
(`prompts/PROMPT-Cours-parametrable.md`) depuis sa première phase.
""" % (PROMPT_REPRISE, REGISTRE)}

# Les passages des pages qui renvoient au polycopié complet, retirés d'un cours sans bloc « livret ».
BLOC_LIVRET = re.compile(r"<!-- livret:debut -->.*?<!-- livret:fin -->", re.S)

# Les liens hreflang de la démonstration (outils/hreflang.py), retirés de chaque page d'un cours créé : ils annoncent
# les adresses de la démonstration. Le cours pose les siens, sous son adresse, quand ses pages ont des jumelles.
BLOC_HREFLANG = re.compile(r"[ \t]*<!-- hreflang\b[^>]*-->.*?<!-- /hreflang -->[ \t]*(?:\r?\n)?", re.S)

# Pages et dossiers retirés quand le bloc correspondant est à false.
BLOCS = {
    "qcm":                 ["site/QCM"],
    "glossaire":           ["site/glossaire.html", "site/assets/js/glossaire-data.js",
                            "site/assets/js/glossaire-tooltip.js", "site/assets/js/glossaire-emplois.js",
                            "outils/glossaire_emplois.py"],
    "flashcards":          ["site/assets/js/flashcards.js", "site/assets/js/flashcards-data.js"],
    "activites":           ["site/activites.html"],
    "polycopies":          ["site/polycopies.html", "site/assets/polycopies", "tools/generate_polycopies.py"],
    "atelier":             ["site/atelier", "site/atelier.html"],
    "documents_formateur": ["outils/generer_cahier_de_texte.py",
                            "docs/generate_questions_oral.py"],
    "deploiement":         ["deploiement"],
    "podcasts":            ["site/podcasts.html", "site/assets/js/podcasts.js", "outils/podcasts.py",
                            "outils/generer_podcasts.py"],
    "livret":              ["site/polycopie.html", "site/livret", "outils/generer_polycopie.py",
                            "outils/publier_polycopie.py", "outils/polycopie", "outils/livret.py"],
}

# Un bloc absent de cours.json est actif, sauf ceux-ci : la série de podcasts (module 03) et le polycopié (module
# 02) ne s'ajoutent que demandés, sans quoi un cours créé avec un ancien cours.json gagnerait une page vide dans son
# menu. Le polycopié est demandé par défaut depuis le 6 décembre 2026 (décision de l'auteur) : cours.exemple.json
# écrit « livret »: true, et seul un ancien cours.json, qui n'a pas la clé, s'en passe.
BLOCS_INACTIFS_PAR_DEFAUT = {"podcasts", "livret"}


def bloc_actif(c, cle):
    """Vrai si le bloc cle est actif pour le cours c (cours.json, « blocs »)."""
    return bool((c.get("blocs") or {}).get(cle, cle not in BLOCS_INACTIFS_PAR_DEFAUT))


# Le générateur ne fabrique que des cours en site miroir (décision de l'auteur du 21 novembre 2026). Chaque page
# naît dans la langue racine du cours, la première de « langues » ; les autres langues viennent ensuite, page par
# page, en jumelles (outils/creer_jumelle.py), une fois la racine stable. La démonstration a ses pages françaises à
# la racine et leurs jumelles anglaises sous en/ : un cours anglais part de celles-ci.
RACINES = ("fr", "en")
DOSSIERS_LANGUE = ("en", "ar")      # les jumelles de la démonstration : jamais recopiées dans un cours

# Le gabarit seul, retiré de tout cours créé, même avec --avec-demo : la copie publiée du générateur de prompt, une
# zone protégée du site de démonstration, et l'outil qui l'écrit, sans objet hors du gabarit (generateur/ n'est pas
# recopié). Le menu d'un cours vient de sa propre liste (course-data.js), sans la rubrique.
GABARIT_SEUL = ("site/generateur", "outils/publier_generateur.py")


def racine(c):
    """La langue racine du cours : la première de « langues »."""
    return (c.get("langues") or ["fr"])[0]


def texte(d, lg):
    """Le texte de d ({fr, en, …}) dans la langue lg ; à défaut en français, puis dans la première langue qui l'a (un
    cours de racine anglaise peut n'écrire ses titres qu'en anglais)."""
    d = d or {}
    return str(d.get(lg) or d.get("fr") or next((v for v in d.values() if v), ""))


def att(s):
    """Un texte utilisable dans un attribut HTML."""
    return str(s).replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def h(s):
    """Un texte utilisable dans le corps d'une page."""
    return str(s).replace("&", "&amp;").replace("<", "&lt;")


# L'encadré « Le podcast du chapitre » du chapitre vitrine : il mène à l'épisode de la démonstration, qu'un cours créé
# n'a pas. Le modèle et les squelettes gardent, à sa place, un repère si le cours a une série.
ENCADRE_PODCAST = re.compile(r"[ \t]*<!-- L'encadré « Le podcast du chapitre »[^\n]*-->\n"
                             r"[ \t]*<!-- FRAGMENT:podcast-\d+ -->.*?<!-- /FRAGMENT:podcast-\d+ -->\n", re.S)
REPERE_PODCAST = ("      <!-- Ici, l'encadré « Le podcast du chapitre », si un épisode de la série accompagne ce "
                  "chapitre : prompts/modules/03-podcasts-notebooklm.md (fragment podcast-N). -->\n")


# Contenu de DEMONSTRATION, retire de tout cours cree, sauf --avec-demo.
# Le squelette de chapitre etait deja vide ; ces fichiers-la ne l'etaient pas.
# Pages propres au TEMPLATE, retirees de tout cours cree : elles parlent du
# template lui-meme, pas de la matiere enseignee.
DEMO_FICHIERS = [
    "site/about.html",
]

DEMO_DOSSIERS = [
    "site/assets/media/voix",
    "site/assets/media/schemas",
    "site/assets/media/podcasts",
    "site/assets/media/infographies",
    "site/assets/media/slides",
    "site/assets/polycopies",
    "site/livret",
]

SQUELETTE_QCM_QUESTIONS = """/* =================================================================
   questions.js · Banque de questions BILINGUE (FR/EN)
   FICHIER À REMPLIR. Deux exemples montrent la forme attendue.

   Règles à tenir : une question porte sur ce que le chapitre enseigne
   RÉELLEMENT ; les positions des bonnes réponses sont équilibrées ; les
   distracteurs sont plausibles. Voir corrections.js pour la clé.
   ================================================================= */
window.QCM_QUESTIONS = {
  meta: {
    titre: { fr: 'QCM · %(titre_fr)s', en: 'Quiz · %(titre_en)s' },
    formation: { fr: '%(titre_fr)s', en: '%(titre_en)s' },
    annee_academique: '',
    auteur: '%(auteur)s',
    nombre_questions: 2,
    note_sur: 20
  },
  questions: [
    {
      id: 'Q01', chapitre: 1, difficulte: 'vert',
      enonce: { fr: 'Première question ?', en: 'First question?' },
      propositions: [
        { fr: 'Proposition A', en: 'Option A' },
        { fr: 'Proposition B', en: 'Option B' },
        { fr: 'Proposition C', en: 'Option C' },
        { fr: 'Proposition D', en: 'Option D' }
      ]
    },
    {
      id: 'Q02', chapitre: 1, difficulte: 'jaune',
      enonce: { fr: 'Deuxième question ?', en: 'Second question?' },
      propositions: [
        { fr: 'Proposition A', en: 'Option A' },
        { fr: 'Proposition B', en: 'Option B' },
        { fr: 'Proposition C', en: 'Option C' },
        { fr: 'Proposition D', en: 'Option D' }
      ]
    }
  ]
};
"""

SQUELETTE_QCM_CORRECTIONS = """/* =================================================================
   corrections.js · Clé de correction BILINGUE (FR/EN)
   FICHIER À REMPLIR. Les identifiants doivent CORRESPONDRE à questions.js.

   L'explication est la partie utile : dire pourquoi les autres propositions
   étaient crédibles, et où le raisonnement dérape.
   ================================================================= */
window.QCM_CORRECTIONS = {
  corrections: [
    {
      id: 'Q01', chapitre: 1, difficulte: 'vert', bonne_reponse_index: 0,
      explication: {
        fr: 'Pourquoi A est juste, et pourquoi les autres ne le sont pas.',
        en: 'Why A is right, and why the others are not.'
      }
    },
    {
      id: 'Q02', chapitre: 1, difficulte: 'jaune', bonne_reponse_index: 1,
      explication: {
        fr: "L'explication de la deuxième question.",
        en: 'The explanation for the second question.'
      }
    }
  ]
};
"""

SQUELETTE_FLASHCARDS = """/* =================================================================
   flashcards-data.js · Cartes de révision, par chapitre
   FICHIER À REMPLIR. Une carte pose une question, pas une définition :
   « Qu'est-ce qui distingue X de Y ? » se révise ; « X : définition »
   se relit sans rien apprendre.
   ================================================================= */
window.RDC_FLASHCARDS = {
  "1": [
    { front: { fr: 'Question de révision ?', en: 'Revision question?' },
      back:  { fr: 'La réponse, en une phrase.', en: 'The answer, in one sentence.' },
      ref:   'Chapitre 1' }
  ]
};
"""

SQUELETTE_GLOSSAIRE = """/* =================================================================
   glossaire-data.js · Glossaire BILINGUE
   FICHIER À REMPLIR. GLOSSARY_CURATED liste les termes rendus interactifs
   dans les chapitres : au-delà d'une quinzaine, la page se couvre de
   pointillés et plus personne ne clique. La recherche porte sur le mot
   entier : un pluriel employé par les pages s'y écrit aussi, et
   GLOSSARY_ALIASES le rattache à son entrée.
   ================================================================= */
window.GLOSSARY = [
  { fr: "terme à définir", en: "term to define",
    def: { fr: "La définition, en une ou deux phrases.",
           en: "The definition, in one or two sentences." },
    ex:  { fr: "Un exemple concret.", en: "A concrete example." } }
];

window.GLOSSARY_CURATED = ["terme à définir"];

window.GLOSSARY_ALIASES = {};
"""

SQUELETTE_PLAYLIST = """/* =================================================================
   playlist-data.js · index des pistes audio
   FICHIER GÉNÉRÉ (ne pas modifier à la main) :
       python3 outils/generer_playlist.py
   ================================================================= */
window.RDC_PLAYLIST = {};
"""

SQUELETTE_POLYCOPIES = {
    "1": {
        "title": {"fr": "Titre du chapitre", "en": "Chapter title"},
        "subtitle": {"fr": "Polycopié de synthèse", "en": "Summary handout"},
        "blocks": [
            ["p", {"fr": "Introduction du polycopié, à rédiger.",
                   "en": "Handout introduction, to be written."}],
            ["h2", {"fr": "1. Première partie", "en": "1. First part"}],
            ["p", {"fr": "Le contenu de la première partie. Le gras s'écrit avec "
                         "des **astérisques**.",
                   "en": "The content of the first part. Bold uses **asterisks**."}],
            ["takeaways", [{"fr": "Ce qu'il faut retenir.",
                            "en": "What to remember."}]],
        ],
    }
}


def renommer_identite(sortie, c):
    """Substitue l'identite du cours creee a celle de la demonstration.

    Titre de l'onglet, meta-description, auteur des metadonnees, badge et pied
    de page : rien de tout cela n'est dans le corps du texte, donc rien de tout
    cela n'etait purge. Un cours de cybersecurite s'annoncait « Concevoir un
    cours en ligne » dans la barre d'onglets du navigateur.
    """
    lg = racine(c)
    tfr = texte(c["titre"], "fr")
    ten = texte(c["titre"], "en")
    titre = texte(c["titre"], lg)
    st = texte(c.get("sous_titre"), lg)
    auteur = c["auteur"]

    # Le nom court de l'en-tête et son pictogramme : « Concevoir un cours » et
    # « Ce » restaient en tête de chaque page d'un cours créé. Par défaut, la
    # partie du titre qui précède le deux-points, et ses deux premières lettres.
    court = str((c.get("titre_court") or {}).get(lg) or re.split(r"\s?:\s", titre)[0]).strip()
    logo = str(c.get("logo") or re.sub(r"[\W_]", "", court)[:2] or "Co")
    licence = texte(c.get("licence"), lg).strip()
    picto = ('<span class="logo-icon">C<span class="acc">e</span></span>',
             '<span class="logo-icon">%s<span class="acc">%s</span></span>' % (h(logo[:1]), h(logo[1:2])))

    # Les variantes longues d'abord : « ... efficace » contient « ... » tout court.
    paires = [
        ("Concevoir un cours en ligne efficace", tfr),
        ("Designing an effective online course", ten),
        ("Concevoir un cours en ligne", tfr),
        ("Designing an online course", ten),
        ("Cours-démo", "Cours"),
        ("cours-démo", "cours"),
        ("Demo course", "Course"),
        ("demo course", "course"),
        ("Mohamed EL AFRIT", auteur),
    ]

    desc = ("%s. %s" % (titre, st)).strip().strip(".") + "."
    touchees = 0
    for f in sorted(glob.glob(os.path.join(sortie, "site", "**", "*.html"),
                              recursive=True)):
        s = io.open(f, encoding="utf-8").read()
        avant = s

        # La meta-description des chapitres est deja reecrite par le squelette ;
        # celle des autres pages parlait encore de la demonstration.
        if os.sep + "chapitres" + os.sep not in f:
            s = re.sub(r'<meta name="description" content="[^"]*">',
                       lambda m: '<meta name="description" content="%s">' % att(desc), s)
        s = re.sub(r'<meta name="author" content="[^"]*">',
                   lambda m: '<meta name="author" content="%s">' % att(auteur), s)

        # Le sous-titre de l'accueil s'écrit dans son bandeau (accueil_squelette). Les autres pages gardent le leur :
        # les squelettes, les pages vidées et le glossaire reçoivent le leur (squelette_chapitre, purger_demo).

        # L'en-tête : nom court et pictogramme du cours, à la place de ceux de la démonstration, dans sa langue.
        s = re.sub(r'(class="site-logo">.*?)<span>(?:Concevoir un cours|Design a course)</span>',
                   lambda m: '%s<span>%s</span>' % (m.group(1), h(court)), s, count=1, flags=re.S)
        s = s.replace(*picto)

        # Le pied de page : la licence de cours.json, pas celle de la démonstration.
        if licence:
            s = re.sub(r'<span class="cc-badges">[^<]*</span>',
                       lambda m: '<span class="cc-badges">%s</span>' % h(licence), s)
            s = re.sub(r'\s*<span> (?:Code sous licence MIT, contenu sous licence Creative Commons BY 4\.0\.'
                       r'|Code under MIT license, content under Creative Commons BY 4\.0\.)</span>', "", s)

        for a, b in paires:
            s = s.replace(a, b)

        if s != avant:
            ecrire(f, s)
            touchees += 1
    return touchees


def fin_div(t, debut):
    """L'indice qui suit la balise </div> refermant la <div> ouverte à `debut`, ou -1."""
    prof = 0
    for m in re.finditer(r"<div\b|</div>", t[debut:]):
        prof += 1 if m.group(0) != "</div>" else -1
        if prof == 0:
            return debut + m.end()
    return -1


PAGE_A_REDIGER = """    <div class="callout warning">
      <div class="callout-icon">✏️</div>
      <div class="callout-content">
        <h4>%s</h4>
        <p>%s</p>
      </div>
    </div>"""
TITRE_A_REDIGER = {"fr": "Page à rédiger", "en": "Page to be written"}

# Les pages de démonstration vidées : (fichier, titre, consigne), dans chaque langue racine possible.
PAGES_DEMO = [
    ("site/atelier.html", {"fr": "Atelier fil rouge", "en": "Capstone workshop"},
     {"fr": "L'énoncé de l'atelier fil rouge, ses livrables et ses modèles téléchargeables "
            "(prompts/11_atelier_templates.md). Le contenu de démonstration a été retiré ; "
            "l'atelier complet reste consultable dans le template (site/atelier.html).",
      "en": "The capstone workshop brief, its deliverables and downloadable templates "
            "(prompts/11_atelier_templates.md). The demo content has been removed; the full "
            "workshop remains in the template (site/atelier.html)."}),
    ("site/activites.html", {"fr": "Activités interactives", "en": "Interactive activities"},
     {"fr": "Les activités du cours (prompts/05_activites_interactives.md), construites avec les "
            "patrons de assets/js/tools.js. Les exemples de démonstration ont été retirés ; ils "
            "restent dans le template (site/activites.html).",
      "en": "The course activities (prompts/05_activites_interactives.md), built with the patterns "
            "of assets/js/tools.js. The demo examples have been removed; they remain in the "
            "template (site/activites.html)."}),
]

# L'accueil d'un cours créé (lot 3, 21 novembre 2026) : la structure de l'accueil de la démonstration, validé par
# l'auteur, et des consignes « À rédiger » à la place de sa prose. Les chiffres, les boutons et les cartes des chapitres
# viennent des fragments (referentiel.py, outils/accueil.py, course-data.js) ; « Ce que démontre ce site », propre à la
# démonstration, n'y est pas. Une section ajoutée à l'accueil de la démonstration s'ajoute ici aussi.
ACCUEIL = {
    "fr": {
        "aller": "Aller au contenu", "sommaire": "Sommaire", "voix": "Capsules d'accueil",
        "pastille": "À rédiger : le public du cours",
        "cartes": [("Durée", "<!-- FRAGMENT:duree-cours -->…<!-- /FRAGMENT:duree-cours -->",
                    "En <!-- FRAGMENT:nb-seances-lettres -->…<!-- /FRAGMENT:nb-seances-lettres --> séances, avec "
                    "<!-- FRAGMENT:duree-totale -->…<!-- /FRAGMENT:duree-totale --> de lecture"),
                   ("Épreuve préparée", "À rédiger", "Les compétences et les critères visés"),
                   ("Ce que vous produisez", "À rédiger", "Les livrables, et où les déposer"),
                   ("Fil rouge", "À rédiger", "Le cas qui traverse tout le cours")],
        "sections": [("parcours", "Le parcours",
                      "À rédiger : une phrase qui présente l'enchaînement des chapitres."),
                     ("fil-rouge", "Le fil rouge",
                      "À rédiger : le cas, le projet ou le scénario qui traverse tout le cours."),
                     ("livrables", "Ce que vous produisez",
                      "À rédiger : les livrables du cours, leurs échéances et où les déposer."),
                     ("evaluation", "L'évaluation",
                      "À rédiger : comment l'apprenant est évalué (épreuve, QCM, critères).")],
        "conseils": ("avant-de-commencer", "Avant de commencer",
                     "À rédiger : trois ou quatre conseils pour bien commencer le cours."),
        "exemple": "<strong>En %s</strong>, à rédiger : l'exemple propre à cette filière.",
        "polycopie": ("Le polycopié", "Tout le cours en un seul livret, à lire hors ligne ; ses QR codes vous "
                                      "ramènent au bon endroit du site."),
        "podcasts": ("Les podcasts", "Des épisodes pour découvrir un chapitre avant de le lire, ou le réviser loin "
                                     "de l'écran."),
        "flottant": "Chapitre 1", "bienvenue": "Bienvenue dans le cours", "filiere": "En %s",
        "pied": "Cours « %s » · Auteur : ",
        "programme": "Le programme, séance par séance", "echeances": "Les échéances",
    },
    "en": {
        "aller": "Skip to content", "sommaire": "Contents", "voix": "Welcome audio",
        "pastille": "To be written: the course audience",
        "cartes": [("Duration", "<!-- FRAGMENT:duree-cours -->…<!-- /FRAGMENT:duree-cours -->",
                    "In <!-- FRAGMENT:nb-seances-lettres -->…<!-- /FRAGMENT:nb-seances-lettres --> sessions, with "
                    "<!-- FRAGMENT:duree-totale -->…<!-- /FRAGMENT:duree-totale --> of reading"),
                   ("Assessment prepared", "To be written", "The competences and criteria covered"),
                   ("What you produce", "To be written", "The deliverables, and where to submit them"),
                   ("Through-line", "To be written", "The case that runs across the whole course")],
        "sections": [("parcours", "The path", "To be written: one sentence presenting how the chapters follow on."),
                     ("fil-rouge", "The through-line",
                      "To be written: the case, project or scenario that runs across the whole course."),
                     ("livrables", "What you produce",
                      "To be written: the course deliverables, their deadlines and where to submit them."),
                     ("evaluation", "Assessment",
                      "To be written: how the learner is assessed (exam, quiz, criteria).")],
        "conseils": ("avant-de-commencer", "Before you start",
                     "To be written: three or four tips to start the course well."),
        "exemple": "<strong>In %s</strong>, to be written: the example specific to this program.",
        "polycopie": ("The course book", "The whole course in a single book, to read offline; its QR codes take you "
                                         "back to the right spot on the website."),
        "podcasts": ("The podcasts", "Episodes to discover a chapter before reading it, or to revise it away from "
                                     "the screen."),
        "flottant": "Chapter 1", "bienvenue": "Welcome to the course", "filiere": "In %s",
        "pied": "Course \"%s\" · Author: ",
        "programme": "The schedule, session by session", "echeances": "Deadlines",
    },
}

SOUS_TITRE_PAGE = {"fr": "À rédiger : une phrase qui présente cette page.",
                   "en": "To be written: one sentence introducing this page."}
SOUS_TITRE_CHAPITRE = {"fr": "À rédiger : une ou deux phrases qui disent ce que ce chapitre permet de faire.",
                       "en": "To be written: one or two sentences saying what this chapter enables."}
SOUS_TITRE_GLOSSAIRE = {"fr": "Les termes clés du cours, avec leur équivalent dans l'autre langue, une définition et un "
                              "exemple. Tapez un mot pour filtrer la liste.",
                        "en": "The key terms of the course, with their equivalent in the other language, a definition "
                              "and an example. Type a word to filter the list."}
# Le sous-titre du sommaire racontait la démonstration (« vous saurez concevoir un cours en ligne ») : il garde le
# nombre de chapitres, un fragment que generer_fragments.py écrit, et demande le reste.
SOUS_TITRE_SOMMAIRE = {
    "fr": "Le parcours se compose de <!-- FRAGMENT:nb-chapitres-lettres -->…<!-- /FRAGMENT:nb-chapitres-lettres --> "
          "chapitres. À rédiger : ce que l'apprenant saura faire à la fin du cours.",
    "en": "The path is made of <!-- FRAGMENT:nb-chapitres-lettres -->…<!-- /FRAGMENT:nb-chapitres-lettres --> "
          "chapters. To be written: what the learner will be able to do by the end of the course.",
}


def sous_titre(t, texte_html):
    """Le sous-titre de l'en-tête d'une page (<p class="chapter-subtitle">), remplacé par texte_html."""
    return re.sub(r'(<p class="chapter-subtitle">).*?(</p>)',
                  lambda m: '%s\n        <span>%s</span>\n      %s' % (m.group(1), texte_html, m.group(2)),
                  t, count=1, flags=re.S)


def vider_page(chemin, titre, consigne, lg):
    """Garde l'en-tête d'une page de démonstration, remplace son contenu par un repère.

    L'atelier racontait « Concevez votre propre cours en ligne » et les activités
    demandaient « quel format d'évaluation ? » dans un cours de cybersécurité :
    aucune n'était vidée, et rien ne le signalait.
    """
    s = io.open(chemin, encoding="utf-8").read()
    m = re.search(r'<div class="chapter-header">', s)
    fin = fin_div(s, m.start()) if m else -1
    fm = s.find("</main>", fin) if fin > 0 else -1
    if fm < 0:
        return False
    s = s[:fin] + "\n\n" + PAGE_A_REDIGER % (TITRE_A_REDIGER[lg], h(consigne)) + "\n\n  " + s[fm:]
    s = re.sub(r'(<h1 class="chapter-title">).*?(</h1>)',
               lambda x: '%s<span>%s</span>%s' % (x.group(1), h(titre), x.group(2)), s, count=1, flags=re.S)
    s = sous_titre(s, SOUS_TITRE_PAGE[lg])
    # les appels de démonstration ne trouveraient plus leurs conteneurs
    s = re.sub(r'<script>\s*TPLActivities\..*?</script>\s*', "", s, flags=re.S)
    ecrire(chemin, s)
    return True


# Les libellés de la navigation d'un chapitre, dans chaque langue racine possible.
NAV = {
    "sommaire": {"fr": "← Sommaire", "en": "← Contents"},
    "precedent": {"fr": "← Précédent", "en": "← Previous"},
    "suivant": {"fr": "Suivant →", "en": "Next →"},
    "accueil": {"fr": "← Accueil", "en": "← Home"},
    "qcm": {"fr": "QCM d'évaluation", "en": "Assessment quiz"},
    "cours": {"fr": "Sommaire du cours", "en": "Course contents"},
}


def typo_fr(t):
    """L'espace insécable du français, sur un balisage sans script : avant : ; ? ! et dans « »."""
    t = re.sub(r" ([:;?!])", "\u00a0\\1", t)
    return t.replace("« ", "«\u00a0").replace(" »", "\u00a0»")


def accueil_squelette(c, demo):
    """L'accueil d'un cours créé, dans sa langue racine : la structure de celui de la démonstration (demo, son texte,
    dont il reprend le script de tête de la filière), sa prose remplacée par des consignes."""
    lg = racine(c)
    A = ACCUEIL[lg]
    titre, st = texte(c["titre"], lg), texte(c.get("sous_titre"), lg)
    filieres = c.get("filieres") or []
    multi = len(filieres) > 1
    tete = re.search(r"<script>/\* La filière mémorisée.*?</script>", demo, re.S)
    premier = c["chapitres"][0]["fichier"]

    cartes = "\n".join('        <div class="info-card"><div class="label">%s</div><div class="value">%s</div>'
                       '<div class="meta">%s</div></div>' % carte for carte in A["cartes"])
    voix = ['    <div id="voix-bienvenue"></div>']
    capsules = [("voix-bienvenue", "accueil-capsule-%s.mp3" % lg, A["bienvenue"])]
    for f in (filieres if multi else []):
        voix.append('    <div class="voix-filiere only-%s"><div id="voix-bienvenue-%s"></div></div>' % (f["id"], f["id"]))
        capsules.append(("voix-bienvenue-%s" % f["id"], "accueil-capsule-%s-%s.mp3" % (f["id"], lg),
                         A["filiere"] % f["code"]))

    sections = []
    for n, (ident, nom, consigne) in enumerate(A["sections"], 1):
        bloc = ['  <section class="landing-section" id="%s" aria-labelledby="titre-%s">' % (ident, ident),
                '    <div class="section-title"><span class="num">%02d</span><h2 id="titre-%s">%s</h2>'
                '<span class="line" aria-hidden="true"></span></div>' % (n, ident, h(nom)),
                '    <div class="section-voix" id="voix-section-%d"></div>' % n,
                '    <p class="lead">%s</p>' % h(consigne)]
        if ident == "parcours":
            bloc.append("    <!-- FRAGMENT:cartes-chapitres --><!-- /FRAGMENT:cartes-chapitres -->")
            bloc.append('    <h3 class="accueil-sous-titre" id="programme">%s</h3>' % h(A["programme"]))
            bloc.append("    <!-- FRAGMENT:programme --><!-- /FRAGMENT:programme -->")
        if ident == "livrables":
            bloc.append('    <h3 class="accueil-sous-titre" id="echeances">%s</h3>' % h(A["echeances"]))
            bloc.append("    <!-- FRAGMENT:echeances --><!-- /FRAGMENT:echeances -->")
        if ident == "fil-rouge" and multi:
            bloc += ['    <div class="exemple-filiere only-%s"><p>%s</p></div>' % (f["id"], A["exemple"] % h(f["code"]))
                     for f in filieres]
        bloc.append("  </section>")
        sections.append("\n".join(bloc))
        capsules.append(("voix-section-%d" % n, "accueil-section-%d-capsule-%s.mp3" % (n, lg), nom))

    n = len(A["sections"]) + 1
    ident, nom, consigne = A["conseils"]
    supports = []
    for cle, page, ico in (("livret", "polycopie.html", "📘"), ("podcasts", "podcasts.html", "🎙️")):
        if bloc_actif(c, cle):
            nom_s, texte_s = A["polycopie" if cle == "livret" else "podcasts"]
            supports.append('        <a class="support-carte" href="%s"><span class="support-ico" aria-hidden="true">%s'
                            '</span><span><strong>%s</strong><span class="support-texte">%s</span></span></a>'
                            % (page, ico, h(nom_s), h(texte_s)))
    conseils = ['  <section class="conseils" id="%s" aria-labelledby="titre-%s">' % (ident, ident),
                '    <div class="landing-section conseils-inner">',
                '      <div class="section-title"><span class="num">%02d</span><h2 id="titre-%s">%s</h2>'
                '<span class="line" aria-hidden="true"></span></div>' % (n, ident, h(nom)),
                '      <div class="section-voix" id="voix-section-%d"></div>' % n,
                '      <p class="lead">%s</p>' % h(consigne)]
    if supports:
        conseils += ['      <div class="accueil-supports">'] + supports + ['      </div>']
    conseils += ["    </div>", "  </section>"]
    capsules.append(("voix-section-%d" % n, "accueil-section-%d-capsule-%s.mp3" % (n, lg), nom))

    corps = """<body class="page-accueil">
<a class="skip-link" href="#contenu">%(aller)s</a>

<header class="site-header">
  <div class="header-left">
    <button class="sidebar-toggle" aria-label="Menu">☰</button>
    <a href="index.html" class="site-logo"><span class="logo-icon">C<span class="acc">e</span></span>
      <span>%(court_demo)s</span></a>
  </div>
  <div class="header-right">
    <a href="cours.html" class="chapter-nav-btn"><span aria-hidden="true">🗂️</span> <span>%(sommaire)s</span></a>
    <button class="theme-toggle" aria-label="Thème">🌙</button>
  </div>
</header>

<aside class="sidebar">
  <div class="sidebar-progress"><div class="sidebar-progress-bar"></div></div>
  <div class="sidebar-content"><ul class="nav-tree" id="nav-tree"></ul></div>
</aside>

<main id="contenu" class="accueil">

  <!-- Le bandeau. Pour colorer un mot du titre, entourez-le de <em>. Les boutons et les chiffres
       viennent des données du cours (course-data.js, le référentiel), par fragments. -->
  <section class="landing-header" id="presentation" aria-labelledby="titre-accueil">
    <div class="landing-inner">
      <p class="eyebrow"><span class="dot" aria-hidden="true"></span><span>%(pastille)s<!-- FRAGMENT:accueil-pastille --><!-- /FRAGMENT:accueil-pastille --></span></p>
      <h1 id="titre-accueil">%(titre)s</h1>
      <p class="subtitle">%(st)s</p>
      <!-- FRAGMENT:accueil-boutons --><!-- /FRAGMENT:accueil-boutons -->
      <div class="info-grid">
%(cartes)s
      </div>
    </div>
  </section>

  <section class="landing-section accueil-voix" id="bienvenue" aria-label="%(voix)s">
%(voix_html)s
  </section>

%(sections)s

%(conseils)s

</main>

<footer class="site-footer">
  <p><span>%(pied)s</span><a href="#">%(auteur)s</a></p>
  <p class="license"><span class="cc-badges">%(licence)s</span></p>
</footer>

<a class="fab-cours" data-chapitre="1" href="chapitres/%(premier)s"><span aria-hidden="true">🚀</span> <span>%(flottant)s</span> <span aria-hidden="true">→</span></a>
""" % {"aller": A["aller"], "sommaire": A["sommaire"], "voix": A["voix"], "pastille": h(A["pastille"]),
           "court_demo": "Concevoir un cours" if lg == "fr" else "Design a course", "titre": h(titre), "st": h(st),
           "cartes": cartes, "voix_html": "\n".join(voix), "sections": "\n\n".join(sections),
           "conseils": "\n".join(conseils), "pied": A["pied"] % h(titre), "auteur": h(c["auteur"]),
           "licence": h(texte(c.get("licence"), lg).strip() or "MIT · CC BY 4.0"), "premier": premier,
           "flottant": A["flottant"]}
    if lg == "fr":
        corps = typo_fr(corps)

    tete_html = """<!DOCTYPE html>
<html lang="%(lg)s" data-lang="%(lg)s" data-langues="%(lg)s" data-accent="%(palette)s">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<title>%(titre)s</title>
<meta name="description" content="%(titre)s">
<meta name="author" content="%(auteur)s">
%(tete)s
<link rel="stylesheet" href="assets/css/fonts.css">
<link rel="stylesheet" href="assets/css/main.css">
<link rel="stylesheet" href="assets/css/palettes.css">
<link rel="stylesheet" href="assets/css/components.css">
<link rel="stylesheet" href="assets/css/interactions.css">
<link rel="stylesheet" href="assets/css/filieres.css">
</head>

""" % {"lg": lg, "palette": c["palette"], "titre": h(titre), "auteur": att(c["auteur"]),
       "tete": tete.group(0) if tete else ""}

    liste = ",\n".join("    { id: '%s', src: V + '%s', titre: %s }" % (i, nom, json.dumps(t, ensure_ascii=False))
                       for i, nom, t in capsules)
    scripts = """
<script src="assets/js/i18n.js"></script>
<script src="assets/js/ui-labels.js"></script>
<script src="assets/js/course-data.js"></script>
<script src="assets/js/nav-sections.js"></script>
<script src="assets/js/navigation.js"></script>
<script src="assets/js/accessibility.js"></script>
<script src="assets/js/media-data.js"></script>
<script src="assets/js/media.js"></script>
<script src="assets/js/animations.js"></script>
<script src="assets/js/interactions.js"></script>
<script src="assets/js/playlist-data.js"></script>
<script src="assets/js/playlist.js"></script>
<script>
/* Les capsules de l'accueil : celle d'accueil, celle de chaque filière, puis une en tête de chaque section. Chaque
   piste se dépose sous ce nom dans assets/media/voix/ ; tant qu'elle manque, le lecteur l'annonce « bientôt
   disponible ». Les textes : la fiche des capsules de l'accueil (prompts/14_capsules_audio.md). */
(function () {
  'use strict';
  var V = 'assets/media/voix/';
  var CAPSULES = [
%s
  ];
  function monter() {
    CAPSULES.forEach(function (c) {
      var el = document.getElementById(c.id);
      if (!el) return;
      el.innerHTML = '';
      RDCX.voice(c.id, { src: c.src, titre: c.titre, duree: c.duree || '', transcription: c.transcription || '' });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', monter);
  else monter();
})();
</script>
</body>
</html>
""" % liste
    return tete_html + corps + scripts


# Les boutons de l'accueil de la démonstration (le dépôt sur Livrables, son QCM) ne valent pas pour un cours créé : la
# liste repart vide, puis le bloc école de cours.json la remplit (ecrire_ecole).
BOUTONS_VIDES = ("# Dans un cours créé, nouveau_cours.py les écrit d'après le bloc école de cours.json (le dépôt sur\n"
                 "# Livrables, le QCM). Une liste vide : le bandeau n'a que « Commencer le chapitre 1 ».\n"
                 "BOUTONS = []\n")


# Le programme de la démonstration (ses séances, ses livrables) ne vaut pas pour un cours créé : outils/seances.py y
# part vide, et l'accueil dit « à rédiger » à la place du programme et des échéances. La description de la matière et
# les ressources, que lit le classeur Livrables, partent vides aussi.
SEANCES_VIDES = {
    "SEANCES": "SEANCES = []\n",
    "LIVRABLES": "LIVRABLES = {}\n",
    "REPERES": "REPERES = {}\n",
    "DESCRIPTION": "DESCRIPTION = \"\"\n",
    "RESSOURCES": "RESSOURCES = []\n",
    "FILIERES": "FILIERES = {}\n",
}


def vider_seances(sortie):
    """SEANCES, LIVRABLES, REPERES, DESCRIPTION et RESSOURCES vides dans outils/seances.py du cours ; vrai si le
    fichier a changé."""
    p = os.path.join(sortie, "outils", "seances.py")
    if not os.path.isfile(p):
        return False
    t = io.open(p, encoding="utf-8").read()
    neuf = t
    for nom, vide in SEANCES_VIDES.items():
        neuf = re.sub(r"^%s = [\[{(]\n.*?^[\]})]\n" % nom, lambda m: vide, neuf, count=1, flags=re.S | re.M)
    if neuf != t:
        ecrire(p, neuf)
    return neuf != t


# Les sessions de la démonstration (ses dates fictives, sa promotion) non plus : outils/sessions.py part vide.
SESSIONS_VIDES = "SESSIONS = {}\nSESSION_PAR_DEFAUT = \"\"\n"


def vider_sessions(sortie):
    """SESSIONS vide dans outils/sessions.py du cours ; vrai si le fichier a changé."""
    p = os.path.join(sortie, "outils", "sessions.py")
    if not os.path.isfile(p):
        return False
    t = io.open(p, encoding="utf-8").read()
    neuf = re.sub(r"^SESSIONS = \{\n.*?^\}\nSESSION_PAR_DEFAUT = \"[^\"]*\"\n", lambda m: SESSIONS_VIDES, t, count=1,
                  flags=re.S | re.M)
    if neuf != t:
        ecrire(p, neuf)
    return neuf != t


def vider_boutons_accueil(sortie):
    """BOUTONS = [] dans outils/accueil.py du cours ; vrai si le fichier a changé."""
    p = os.path.join(sortie, "outils", "accueil.py")
    if not os.path.isfile(p):
        return False
    t = io.open(p, encoding="utf-8").read()
    neuf = re.sub(r"^BOUTONS = \[\n.*?^\]\n", lambda m: BOUTONS_VIDES, t, count=1, flags=re.S | re.M)
    if neuf != t:
        ecrire(p, neuf)
    return neuf != t



# Le bloc école de cours.json (décision de l'auteur du 22 novembre 2026, lot 2), écrit dans le cours créé : les
# boutons du bandeau (outils/accueil.py), les épreuves des filières et l'adresse de Livrables (outils/seances.py),
# les sessions (outils/sessions.py). Les libellés des boutons sont ceux de la démonstration ; une page arabe reçoit
# le français, comme les autres libellés de l'accueil.
CLES_EPREUVES = ("diplome", "bloc", "module", "epreuves")


def _ligne_py(v):
    """v en littéral Python sur une ligne, chaînes entre guillemets doubles comme dans les données du gabarit."""
    if isinstance(v, bool):
        return "True" if v else "False"
    if v is None:
        return "None"
    if isinstance(v, (int, float)):
        return repr(v)
    if isinstance(v, str):
        return json.dumps(v, ensure_ascii=False)
    if isinstance(v, list):
        return "[" + ", ".join(_ligne_py(x) for x in v) + "]"
    if isinstance(v, dict):
        return "{" + ", ".join("%s: %s" % (_ligne_py(k), _ligne_py(x)) for k, x in v.items()) + "}"
    raise TypeError("valeur non prévue : %r" % (v,))


def litteral_py(v, retrait=0, debut=0, largeur=116):
    """v en littéral Python : sur une ligne s'il tient dans la largeur (debut : la colonne où il commence), sinon un
    élément par ligne, en retrait de quatre espaces."""
    une = _ligne_py(v)
    if not isinstance(v, (dict, list)) or not v or max(debut, retrait) + len(une) <= largeur:
        return une
    pad = " " * (retrait + 4)
    if isinstance(v, dict):
        lignes = []
        for k, x in v.items():
            tete = "%s%s: " % (pad, _ligne_py(k))
            lignes.append(tete + litteral_py(x, retrait + 4, len(tete), largeur) + ",")
        return "{\n" + "\n".join(lignes) + "\n" + " " * retrait + "}"
    return ("[\n" + "\n".join(pad + litteral_py(x, retrait + 4, len(pad), largeur) + "," for x in v) + "\n"
            + " " * retrait + "]")


def remplacer_definition(t, nom, valeur):
    """La définition « nom = … » de t (sur une ligne, ou un bloc fermé en début de ligne) remplacée par valeur."""
    ouvrant = "[" if isinstance(valeur, list) else "{"
    fermant = "]" if ouvrant == "[" else "}"
    motif = r"^%s = \%s(?:[^\n]*\%s|\n.*?^\%s)\n" % (nom, ouvrant, fermant, fermant)
    return re.sub(motif, lambda m: "%s = %s\n" % (nom, litteral_py(valeur, 0, len(nom) + 3)), t, count=1,
                  flags=re.S | re.M)


def ecole_du_cours(c):
    """(boutons, filieres, sessions) d'après le bloc école et les filières de cours.json."""
    ecole = c.get("ecole") or {}
    boutons = []
    if ecole.get("livrables"):
        hote = urllib.parse.urlparse(ecole["livrables"]).netloc
        boutons.append({"ico": "📥", "href": ecole["livrables"], "phare": True,
                        "titre": {"fr": "Déposer mes livrables", "en": "Submit my deliverables"},
                        "detail": {"fr": hote, "en": hote}})
    if ecole.get("bouton_qcm") and bloc_actif(c, "qcm"):
        boutons.append({"ico": "📝", "href": "QCM/index.html",
                        "titre": {"fr": "QCM d'évaluation", "en": "Assessment quiz"},
                        "detail": {"fr": "noté, à degré de certitude", "en": "graded, certainty-based"}})
    filieres = {}
    for f in c.get("filieres") or []:
        d = {k: f[k] for k in CLES_EPREUVES if f.get(k)}
        if d:
            filieres[f["id"]] = d
    sessions = {}
    for s in ecole.get("sessions") or []:
        sessions[s["nom"]] = {"jours": {i: j for i, j in enumerate(s["jours"], 1)}, "promotion": s["promotion"],
                              "matiere": {k: s["matiere"][k] for k in ("nom", "code", "couleur", "volume_horaire")
                                          if k in s["matiere"]}}
    return boutons, filieres, sessions


def ecrire_ecole(sortie, c):
    """Le bloc école dans le cours créé ; rend (boutons, filières avec épreuves, sessions). Sans bloc « ecole » dans
    cours.json (une configuration d'avant le 22 novembre 2026), les boutons, l'adresse de Livrables et les sessions
    restent ceux de la création ; seules les épreuves déclarées dans « filieres » s'écrivent."""
    boutons, filieres, sessions = ecole_du_cours(c)
    a_ecrire = {}
    if "ecole" in c:
        a_ecrire["accueil.py"] = [("BOUTONS", boutons)]
        a_ecrire["seances.py"] = [("LIENS", {"livrables": str(c["ecole"].get("livrables") or "")})]
        a_ecrire["sessions.py"] = [("SESSIONS", sessions)]
    if filieres:
        a_ecrire.setdefault("seances.py", []).append(("FILIERES", filieres))
    for fichier, definitions in a_ecrire.items():
        p = os.path.join(sortie, "outils", fichier)
        if not os.path.isfile(p):
            continue
        t = io.open(p, encoding="utf-8").read()
        neuf = t
        for nom, valeur in definitions:
            neuf = remplacer_definition(neuf, nom, valeur)
        if fichier == "sessions.py":
            neuf = re.sub(r'^SESSION_PAR_DEFAUT = "[^"]*"\n', lambda m: 'SESSION_PAR_DEFAUT = %s\n'
                          % _ligne_py(next(iter(sessions), "")), neuf, count=1, flags=re.M)
        if neuf != t:
            ecrire(p, neuf)
    return len(boutons), len(filieres), len(sessions)


def sessions_du_modele(c):
    """Les sessions de cours.json qui gardent une valeur de la session d'exemple de cours.exemple.json (sa promotion,
    sa matière ou ses dates, fictives) : le script le rappelle sans refuser, la recette part de ce modèle."""
    try:
        modele = json.load(io.open(os.path.join(RACINE, "cours.exemple.json"), encoding="utf-8"))
    except (OSError, ValueError):
        return []
    exemples = (modele.get("ecole") or {}).get("sessions") or []
    restees = []
    for s in (c.get("ecole") or {}).get("sessions") or []:
        for e in exemples:
            if (s.get("promotion") == e.get("promotion") or s.get("jours") == e.get("jours")
                    or (s.get("matiere") or {}).get("nom") == (e.get("matiere") or {}).get("nom")):
                restees.append(s.get("nom"))
                break
    return restees


def recoudre_liens(sortie, c):
    """Fait pointer tous les liens de chapitre vers les chapitres DECLARES.

    Sans cela, l'accueil, le sommaire, l'atelier et la pagination des squelettes
    menaient encore aux chapitres de la demonstration : des liens morts sur les
    pages les plus visitees.
    """
    lg = racine(c)
    chaps = c["chapitres"]
    premier = chaps[0]["fichier"]
    recousus = 0

    # --- repli statique des boutons « commencer »
    for rel in ("site/index.html", "site/cours.html", "site/atelier.html"):
        p = os.path.join(sortie, rel.replace("/", os.sep))
        if not os.path.isfile(p):
            continue
        s = io.open(p, encoding="utf-8").read()
        neuf = re.sub(r'(data-chapitre="1" href=")chapitres/\d\d-[a-z0-9-]+\.html"',
                      r'\1chapitres/%s"' % premier, s)
        if neuf != s:
            ecrire(p, neuf)
            recousus += 1

    # --- navigation des squelettes : réécrite d'après l'ordre déclaré. Les deux blocs
    #     (boutons de l'en-tête, pagination du pied) sont refaits en entier : recousus
    #     par motifs, ils gardaient les libellés du chapitre vitrine (« ← Accueil »,
    #     « Structurer le contenu ») et, faute de « \g<1> », un nom de fichier qui
    #     commence par un chiffre devenait un caractère octal : « \101-… » donnait
    #     « A-… », et le lien disparaissait sans qu'aucun vérificateur ne le voie.
    qcm = os.path.isfile(os.path.join(sortie, "site", "QCM", "index.html"))

    def un(cle):
        return h(NAV[cle][lg])

    def titre(ch):
        return h(texte(ch["titre"], lg))

    for i, ch in enumerate(chaps):
        p = os.path.join(sortie, "site", "chapitres", ch["fichier"])
        if not os.path.isfile(p):
            continue
        s = io.open(p, encoding="utf-8").read()
        avant = chaps[i - 1] if i > 0 else None
        apres = chaps[i + 1] if i + 1 < len(chaps) else None
        prec = avant["fichier"] if avant else "../index.html"
        if apres:
            suiv, titre_suiv = apres["fichier"], titre(apres)
        elif qcm:
            suiv, titre_suiv = "../QCM/index.html", un("qcm")
        else:
            suiv, titre_suiv = "../cours.html", un("cours")
        entete = ('<nav class="chapter-nav">\n'
                  '      <a href="../cours.html" class="chapter-nav-btn">%s</a>\n' % un("sommaire")
                  + ('      <a href="%s" class="chapter-nav-btn">%s</a>\n' % (prec, un("precedent"))
                     if avant else "")
                  + '      <a href="%s" class="chapter-nav-btn">%s</a>\n    </nav>' % (suiv, un("suivant")))
        pied = ('<nav class="chapter-pagination">\n'
                '      <a href="%s" class="pagination-link prev">\n'
                '        <span class="pagination-label">%s</span>\n' % (
                    prec, un("precedent") if avant else un("accueil"))
                + ('        <span class="pagination-title">%s</span>\n' % titre(avant) if avant else "")
                + '      </a>\n'
                  '      <a href="%s" class="pagination-link next">\n'
                  '        <span class="pagination-label">%s</span>\n'
                  '        <span class="pagination-title">%s</span>\n'
                  '      </a>\n    </nav>' % (suiv, un("suivant"), titre_suiv))
        s = re.sub(r'<nav class="chapter-nav">.*?</nav>', lambda m: entete, s, count=1, flags=re.S)
        s = re.sub(r'<nav class="chapter-pagination">.*?</nav>', lambda m: pied, s, count=1, flags=re.S)
        ecrire(p, s)
        recousus += 1

    # --- le modele : sa pagination ne mene plus nulle part, on la ramene a l'accueil
    p = os.path.join(sortie, "site", "chapitres", "_modele.html")
    if os.path.isfile(p):
        s = io.open(p, encoding="utf-8").read()
        s = re.sub(r'(<a href=")\d\d-[a-z0-9-]+\.html(")', r'\1../index.html\2', s)
        ecrire(p, s)
        recousus += 1

    return recousus


CARTE = {"texte": {"fr": "À rédiger : deux lignes qui disent ce que ce chapitre permet de faire.",
                   "en": "To be written: two lines saying what this chapter enables."},
         "bouton": {"fr": "Ouvrir le chapitre %s &rarr;", "en": "Open chapter %s &rarr;"}}


def regenerer_sommaire(sortie, c):
    """Reecrit la grille de chapitres de cours.html depuis les chapitres declares.

    Ces cartes portent une prose propre a chaque chapitre : gardees telles
    quelles, un cours de droit aurait annonce « Cadrer son cours » et renvoye
    vers une page inexistante. Le sous-titre de la page devient un repère : il
    promettait qu'on saurait « concevoir un cours en ligne ».
    """
    F = os.path.join(sortie, "site", "cours.html")
    if not os.path.isfile(F):
        return 0
    t = io.open(F, encoding="utf-8").read()
    m = re.search(r'(<div class="concept-grid">)(.*?)(\n\s*</div>\s*\n\s*</section>)',
                  t, re.S)
    if not m:
        return 0

    lg = racine(c)
    cartes = []
    for ch in c["chapitres"]:
        num = h(ch.get("num", ""))
        cartes.append(
            '\n          <div class="concept-card">\n'
            '            <div class="concept-card-header">\n'
            '              <span class="concept-card-emoji">%s</span>\n'
            '              <span class="concept-card-title">%s · %s</span>\n'
            '            </div>\n'
            '            <p>%s</p>\n'
            '            <p style="margin-top:.75rem">'
            '<a class="btn btn-primary" href="chapitres/%s">%s</a></p>\n'
            '          </div>\n'
            % (ch.get("ico", "\U0001f4d8"), num, h(texte(ch["titre"], lg)), CARTE["texte"][lg],
               ch["fichier"], CARTE["bouton"][lg] % num))

    t = t[:m.start(2)] + "".join(cartes) + t[m.end(2):]
    t = sous_titre(t, SOUS_TITRE_SOMMAIRE[lg])
    ecrire(F, t)
    return len(cartes)


def vider_fiche_livret(sortie):
    """outils/livret.py (bloc « livret ») : la fiche du livret de démonstration perd ce qui parlait du template, le
    pied de la couverture, la catégorie, la présentation de l'auteur, que l'auteur écrit et valide (module 02) ;
    l'année devient celle de la création. Vrai si la fiche a changé."""
    f = os.path.join(sortie, "outils", "livret.py")
    if not os.path.isfile(f):
        return False
    s = io.open(f, encoding="utf-8").read()
    neuf = s
    for cle, suivante in (("pied_couverture", "categorie"), ("categorie", "annee"), ("presentation", "fiction")):
        neuf = re.sub(r"(^    %s=).*?(?=^    %s=)" % (cle, suivante),
                      lambda m: m.group(1) + '{"fr": "", "en": ""},\n', neuf, count=1, flags=re.S | re.M)
    neuf = re.sub(r"^    annee=\d{4},", "    annee=%d," % datetime.date.today().year, neuf, count=1, flags=re.M)
    if neuf != s:
        ecrire(f, neuf)
    return neuf != s


def purger_demo(sortie, c):
    """Retire le contenu de demonstration et remet des squelettes a la place.

    Le squelette de chapitre etait deja vide, mais les medias, le QCM, les
    flashcards, le glossaire et les polycopies ne l'etaient pas : un cours de
    cybersecurite serait arrive avec des capsules parlant de pedagogie.
    """
    retires = 0
    for rel in DEMO_DOSSIERS:
        d = os.path.join(sortie, rel.replace("/", os.sep))
        if not os.path.isdir(d):
            continue
        for f in os.listdir(d):
            p = os.path.join(d, f)
            if os.path.isfile(p):
                os.remove(p)
                retires += 1

    for rel in DEMO_FICHIERS:
        p = os.path.join(sortie, rel.replace("/", os.sep))
        if os.path.isfile(p):
            os.remove(p)
            retires += 1
    # et le lien qui y menait, sinon il resterait mort dans chaque pied de page ; et, dans les pages, les passages
    # propres au template (<!-- gabarit:debut --> … <!-- gabarit:fin -->), qui expliquent son outillage
    for f in glob.glob(os.path.join(sortie, "site", "**", "*.html"), recursive=True):
        s = io.open(f, encoding="utf-8").read()
        if "about.html" not in s and "<!-- gabarit:debut -->" not in s:
            continue
        s = re.sub(r' · <a href="[^"]*about\.html">.*?</a>', "", s, flags=re.S)
        s = BLOC_GABARIT.sub("\n", s)
        io.open(f, "w", encoding="utf-8", newline="\n").write(s)

    js = os.path.join(sortie, "site", "assets", "js")
    qcm = os.path.join(sortie, "site", "QCM")
    remplaces = 0
    subs = {"titre_fr": texte(c["titre"], "fr"),
            "titre_en": texte(c["titre"], "en"),
            "auteur": c["auteur"]}
    for chemin, contenu in (
            (os.path.join(qcm, "questions.js"), SQUELETTE_QCM_QUESTIONS % subs),
            (os.path.join(qcm, "corrections.js"), SQUELETTE_QCM_CORRECTIONS),
            (os.path.join(js, "flashcards-data.js"), SQUELETTE_FLASHCARDS),
            (os.path.join(js, "glossaire-data.js"), SQUELETTE_GLOSSAIRE),
            (os.path.join(js, "playlist-data.js"), SQUELETTE_PLAYLIST)):
        if os.path.isfile(chemin):
            ecrire(chemin, contenu)
            remplaces += 1

    pc = os.path.join(sortie, "tools", "polycopies_content.json")
    if os.path.isfile(pc):
        ecrire(pc, json.dumps(SQUELETTE_POLYCOPIES, ensure_ascii=False, indent=2) + "\n")
        remplaces += 1

    if vider_fiche_livret(sortie):
        remplaces += 1

    # le sous-titre du glossaire nommait la matière de la démonstration
    lg = racine(c)
    glo = os.path.join(sortie, "site", "glossaire.html")
    if os.path.isfile(glo):
        s = io.open(glo, encoding="utf-8").read()
        neuf = sous_titre(s, SOUS_TITRE_GLOSSAIRE[lg])
        if neuf != s:
            ecrire(glo, neuf)
            remplaces += 1

    # les fiches de capsules du cours de demonstration (ses chapitres, son accueil, en français et en anglais) n'ont
    # rien a faire ici : synchroniser_capsules.py reporterait leurs transcriptions dans les pages du cours
    for nom in ("Capsules_du_cours_demo.md", "Capsules_accueil.md", "Capsules_accueil_en.md"):
        fiche = os.path.join(sortie, "docs", "prompts", nom)
        if os.path.isfile(fiche):
            os.remove(fiche)
            retires += 1

    # l'accueil : la structure de celui de la démonstration, sans sa prose ni « Ce que démontre ce site » ; ses
    # boutons (outils/accueil.py) repartent vides
    acc = os.path.join(sortie, "site", "index.html")
    if os.path.isfile(acc):
        ecrire(acc, accueil_squelette(c, io.open(acc, encoding="utf-8").read()))
        remplaces += 1
    if vider_boutons_accueil(sortie):
        remplaces += 1
    if vider_seances(sortie):
        remplaces += 1
    if vider_sessions(sortie):
        remplaces += 1

    # l'atelier et les activites de la demonstration
    for rel, titre, consigne in PAGES_DEMO:
        p = os.path.join(sortie, rel.replace("/", os.sep))
        if os.path.isfile(p) and vider_page(p, titre[lg], consigne[lg], lg):
            remplaces += 1

    return retires, remplaces


def fichiers_locaux(sortie):
    """Les fichiers et dossiers propres au cours (LOCAUX) sous les dossiers que la création recopie, en chemins
    relatifs à la sortie. Ils ne sont jamais ouverts : seuls leurs noms servent."""
    trouves = []
    for nom in COPIER:
        racine = os.path.join(sortie, nom)
        if not os.path.isdir(racine):
            continue
        for dossier, sous, fichiers in os.walk(racine):
            for n in list(sous) + fichiers:
                if any(fnmatch.fnmatch(n, m) for m in LOCAUX):
                    trouves.append(os.path.relpath(os.path.join(dossier, n), sortie).replace(os.sep, "/"))
            sous[:] = [s for s in sous if not any(fnmatch.fnmatch(s, m) for m in LOCAUX)]
    return sorted(trouves)


def garder_locaux(sortie, nom, recopier):
    """--ecraser : remplace le dossier « nom » de la sortie par celui du template (recopier()), mais laisse en place
    ses fichiers locaux. Ils passent le temps de la copie dans un abri caché de la sortie elle-même (même disque,
    aucune copie hors du cours), puis reviennent à leur chemin. [chemins gardés]"""
    gardes = [r for r in fichiers_locaux(sortie) if r.split("/")[0] == nom]
    abri = tempfile.mkdtemp(prefix=".ecraser-", dir=sortie) if gardes else None
    for rel in gardes:
        cible = os.path.join(abri, rel.replace("/", os.sep))
        os.makedirs(os.path.dirname(cible), exist_ok=True)
        shutil.move(os.path.join(sortie, rel.replace("/", os.sep)), cible)
    try:
        shutil.rmtree(os.path.join(sortie, nom))
        recopier()
    finally:
        for rel in gardes:
            dst = os.path.join(sortie, rel.replace("/", os.sep))
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.move(os.path.join(abri, rel.replace("/", os.sep)), dst)
        if abri:
            shutil.rmtree(abri)
    return gardes


def retirer_sauf(sortie, rel, laisses):
    """Retire le chemin « rel » d'un bloc désactivé, sauf les fichiers locaux du cours qu'il contient (laisses, en
    chemins relatifs à la sortie) et les dossiers qui y mènent. Ces fichiers ne sont ni ouverts ni déplacés : un cours
    qui désactive un bloc après coup (deploiement) ne perd pas ses accès."""
    for dossier, sous, fichiers in os.walk(os.path.join(sortie, rel.replace("/", os.sep)), topdown=False):
        for n in fichiers + sous:
            p = os.path.join(dossier, n)
            r = os.path.relpath(p, sortie).replace(os.sep, "/")
            if any(r == g or r.startswith(g + "/") or g.startswith(r + "/") for g in laisses):
                continue
            if os.path.isdir(p) and not os.path.islink(p):
                shutil.rmtree(p)
            else:
                os.remove(p)


def copier_secrets(sortie, c, essai=False):
    """Recopie en local les secrets communs à tous les cours, sans les ouvrir.

    [(chemin, ce qui a été fait)]. Un secret n'est copié que si le .gitignore du
    nouveau cours l'exclut : sinon, le premier « git add . » le publierait. Un
    secret déjà dans le dossier du cours (déposé par l'auteur, ou gardé par
    --ecraser) est le sien : il reste tel quel, et le bilan le dit, en prévenant
    si le .gitignore du cours ne l'exclut pas. Le recopier
    écrasait sans le dire les accès que l'auteur venait d'y déposer (constaté le
    4 décembre 2026).
    """
    gi = os.path.join(sortie if not essai else RACINE, ".gitignore")
    regles = set()
    if os.path.isfile(gi):
        regles = {l.strip() for l in io.open(gi, encoding="utf-8") if l.strip()}
    bilan = []
    for rel, bloc, motifs in SECRETS_LOCAUX:
        src = os.path.join(RACINE, rel.replace("/", os.sep))
        dst = os.path.join(sortie, rel.replace("/", os.sep))
        if os.path.isfile(dst):
            # Le .gitignore se contrôle aussi pour un secret gardé : le premier « git add . » le publierait.
            alerte = "" if regles & set(motifs) else " ; ATTENTION, le .gitignore du cours ne l'exclut pas"
            bilan.append((rel, "déjà dans le cours : %s tel quel, non remplacé (contenu non affiché)%s"
                          % ("serait gardé" if essai else "gardé", alerte)))
        elif not os.path.isfile(src):
            bilan.append((rel, "absent du template : à déposer à la main"))
        elif bloc and not bloc_actif(c, bloc):
            bilan.append((rel, "bloc « %s » désactivé : non copié" % bloc))
        elif not regles & set(motifs):
            bilan.append((rel, "NON copié : le .gitignore du cours ne l'exclut pas"))
        elif essai:
            bilan.append((rel, "serait copié en local, ignoré par Git"))
        else:
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copyfile(src, dst)
            bilan.append((rel, "copié en local, ignoré par Git (contenu non affiché)"))
    return bilan


def destination_json(c):
    """deploiement/destination.json : où ce cours se publie. Sans secret, versionné.

    Le répertoire distant ne vient jamais de deploiement/config.json : recopiée
    d'un cours à l'autre, cette configuration désigne le dossier du cours
    précédent, et le premier envoi l'aurait écrasé.
    """
    p = c.get("publication") or {}
    d = {
        "_lisez_moi": "Où ce cours se publie (écrit par nouveau_cours.py d'après cours.json). "
                      "Sans secret : versionné avec le cours. Les accès à l'hébergement sont dans "
                      "deploiement/config.json (local, ignoré par Git). Voir deploiement/LISEZMOI.md.",
        "cours": c["slug"],
        "repertoire_distant": str(p.get("repertoire_distant") or "/www/chemin/du-cours"),
        "url": str(p.get("url") or ""),
        "zones_protegees": list(p.get("zones_protegees") or []),
    }
    return json.dumps(d, ensure_ascii=False, indent=2) + "\n"


def contrat_du_cours(c):
    """Le CLAUDE.md du nouveau cours : celui du template, sans ses passages propres au template.

    Claude le lit à chaque ouverture du dossier : les exigences de l'auteur (dialogue,
    secrets, Git, audio, quiz, publication) s'y appliquent sans qu'on ait à les rappeler.
    Ses sections gardent les numéros du template (SECTIONS_DU_COURS), pour que les
    renvois « CLAUDE.md, § N » du tronc, des modules et des outils y restent justes.
    """
    t = io.open(os.path.join(RACINE, "CLAUDE.md"), encoding="utf-8").read()

    def retirer(m):
        titre = re.search(r"^## (\d+)\. ", m.group(0), flags=re.M)
        if not titre:
            return "\n"
        n = int(titre.group(1))
        if n not in SECTIONS_DU_COURS:
            sys.exit("CLAUDE.md : le § %d est propre au template, et aucune section du cours ne le remplace "
                     "(SECTIONS_DU_COURS de nouveau_cours.py) ; sans elle, les renvois « § N » d'un cours "
                     "mèneraient à la section suivante." % n)
        return "\n%s\n---\n\n" % SECTIONS_DU_COURS[n]
    t = BLOC_GABARIT.sub(retirer, t)
    entete = ("# %s · contrat de travail\n\n"
              "Le site du cours « %s » (identifiant `%s`), créé à partir du template de\n"
              "cours. Ce fichier est lu à chaque ouverture : il dit ce qu'il faut savoir\n"
              "avant de toucher à quoi que ce soit. La méthode de création, avec ses jalons,\n"
              "est dans `prompts/PROMPT-Cours-parametrable.md` et ses modules\n"
              "(`prompts/modules/`, un par option)."
              % (texte(c["titre"], racine(c)), texte(c["titre"], racine(c)), c["slug"]))
    t = re.sub(r"^# .*$", lambda m: entete, t, count=1, flags=re.M)
    numeros = [int(n) for n in re.findall(r"^## (\d+)\. ", t, flags=re.M)]
    if numeros != list(range(1, len(numeros) + 1)):
        sys.exit("CLAUDE.md : les sections du contrat d'un cours ne se suivent pas (%s) ; les renvois « § N » y "
                 "seraient faux." % ", ".join(map(str, numeros)))
    return re.sub(r"\n{3,}", "\n\n", t)


# ---------------------------------------------------------------- lecture
def charger(chemin):
    if not os.path.isfile(chemin):
        sys.exit("Configuration absente : %s\n    cp %s %s"
                 % (chemin, os.path.relpath(MODELE, os.getcwd()), "cours.json"))
    with io.open(chemin, encoding="utf-8") as f:
        try:
            c = json.load(f)
        except ValueError as e:
            sys.exit("cours.json n'est pas un JSON valide : %s" % e)
    return c


def valider(c):
    """Refuse tôt et clairement plutôt que de produire un cours à moitié faux."""
    griefs = []

    slug = str(c.get("slug", "")).strip()
    if not slug or slug == "mon-cours":
        griefs.append("« slug » est vide ou resté sur la valeur du modèle.")
    elif not re.match(r"^[a-z0-9][a-z0-9-]*$", slug):
        griefs.append("« slug » ne doit contenir que des minuscules, chiffres et tirets : %r" % slug)

    # Les titres s'écrivent au moins dans la langue racine : un cours anglais n'a pas à porter de français.
    lg = racine(c)
    for cle in ("titre", "sous_titre"):
        v = c.get(cle)
        if not isinstance(v, dict) or not str(v.get(lg, "")).strip():
            griefs.append("« %s.%s » est vide (la langue racine du cours)." % (cle, lg))

    if c.get("palette") not in PALETTES:
        griefs.append("« palette » doit valoir l'une de %s (lu : %r)"
                      % (", ".join(PALETTES), c.get("palette")))

    langues = c.get("langues") or []
    if langues and langues[0] == "ar":
        griefs.append("l'arabe ne peut pas encore être la langue racine : la démonstration n'a pas toutes ses pages en "
                      "arabe (lot 4). Mettez-le après la racine : [\"fr\", \"ar\"].")
    elif not langues or langues[0] not in RACINES:
        griefs.append("« langues » doit commencer par la langue racine du cours, %s : la démonstration n'existe "
                      "encore que dans ces langues." % " ou ".join("« %s »" % l for l in RACINES))
    for l in langues:
        if l not in ("fr", "en", "ar"):
            griefs.append("langue non gérée : %r (fr, en et ar le sont)" % l)

    # Les filières d'un cours commun (décision de l'auteur du 21 novembre 2026) : une liste, vide ou d'une seule
    # entrée pour un cours sans bascule. Chaque filière : id, code (le sigle affiché), palette, nom et court.
    filieres = c.get("filieres") or []
    if not isinstance(filieres, list):
        griefs.append("« filieres » doit être une liste (vide pour un cours sans filière).")
        filieres = []
    vues = set()
    for f in filieres:
        f = f if isinstance(f, dict) else {}
        ident = str(f.get("id", ""))
        if not re.match(r"^[a-z0-9][a-z0-9-]*$", ident) or ident in vues:
            griefs.append("filière %r : « id » doit être unique, en minuscules, chiffres et tirets." % ident)
        vues.add(ident)
        if not str(f.get("code", "")).strip():
            griefs.append("filière %s : « code », le sigle affiché, est vide." % ident)
        if f.get("palette") not in PALETTES:
            griefs.append("filière %s : « palette » doit valoir l'une de %s (lu : %r)."
                          % (ident, ", ".join(PALETTES), f.get("palette")))
        for cle in ("nom", "court"):
            if not str((f.get(cle) or {}).get(racine(c), "")).strip():
                griefs.append("filière %s : « %s.%s » est vide." % (ident, cle, racine(c)))
        # L'épreuve d'un bloc, facultative : l'accueil en tire sa pastille et un bouton (outils/accueil.py, FILIERES).
        e = f.get("epreuves")
        if e is not None:
            e = e if isinstance(e, dict) else {}
            if not re.match(r"^https?://\S+$", str(e.get("url", ""))):
                griefs.append("filière %s : « epreuves.url » est l'adresse complète de la page des épreuves (lu : %r)."
                              % (ident, e.get("url")))
            if not str((e.get("titre") or {}).get(racine(c), "")).strip():
                griefs.append("filière %s : « epreuves.titre.%s » est vide." % (ident, racine(c)))
        if f.get("module") is not None and not isinstance(f.get("module"), str):
            griefs.append("filière %s : « module » s'écrit en texte (ex. « FM04 »)." % ident)
    if len(set(langues)) != len(langues):
        griefs.append("« langues » nomme deux fois la même langue.")

    # Le bloc école (décision de l'auteur du 22 novembre 2026, lot 2) : l'adresse de l'application Livrables, le bouton
    # du QCM, les sessions (une par promotion : les seules dates réelles du cours).
    ecole = c.get("ecole") if "ecole" in c else {}
    if not isinstance(ecole, dict):
        griefs.append("« ecole » doit être un objet : livrables, bouton_qcm, sessions.")
        ecole = {}
    livrables = str(ecole.get("livrables") or "")
    if livrables and not re.match(r"^https://\S+$", livrables):
        griefs.append("« ecole.livrables » : l'adresse https://… de l'application, ou rien (lu : %r)." % livrables)
    if ecole.get("bouton_qcm") and not bloc_actif(c, "qcm"):
        griefs.append("« ecole.bouton_qcm » mène au QCM du site, et demande donc le bloc « qcm ».")
    noms = set()
    for s in ecole.get("sessions") or []:
        s = s if isinstance(s, dict) else {}
        nom = str(s.get("nom", ""))
        if not re.match(r"^[a-z0-9][a-z0-9-]*$", nom) or nom in noms:
            griefs.append("session %r : « nom » doit être unique, en minuscules, chiffres et tirets." % nom)
        noms.add(nom)
        if str(s.get("promotion", "")).count(" › ") != 1:
            griefs.append("session %s : « promotion » s'écrit « Année › Promotion », exactement comme dans "
                          "l'application (séparateur U+203A entouré d'espaces)." % nom)
        m = s.get("matiere") if isinstance(s.get("matiere"), dict) else {}
        if not str(m.get("nom", "")).strip():
            griefs.append("session %s : « matiere.nom » est vide." % nom)
        if not re.match(r"^#[0-9a-fA-F]{6}$", str(m.get("couleur", ""))):
            griefs.append("session %s : « matiere.couleur » s'écrit #RRVVBB (lu : %r)." % (nom, m.get("couleur")))
        heures = m.get("volume_horaire", 0)
        if isinstance(heures, bool) or not isinstance(heures, (int, float)) or heures < 0:
            griefs.append("session %s : « matiere.volume_horaire » est un nombre d'heures." % nom)
        dates = []
        for j in s.get("jours") or []:
            try:
                d = datetime.date.fromisoformat(str(j))
            except ValueError:
                griefs.append("session %s : date %r illisible (AAAA-MM-JJ attendu)." % (nom, j))
                continue
            if d.weekday() >= 5:
                griefs.append("session %s : le %s tombe un week-end." % (nom, j))
            dates.append(d)
        if not dates:
            griefs.append("session %s : « jours » est vide (la date de chaque jour du cours)." % nom)
        elif dates != sorted(set(dates)):
            griefs.append("session %s : les « jours » vont dans l'ordre, sans doublon." % nom)

    chapitres = c.get("chapitres") or []
    if not chapitres:
        griefs.append("« chapitres » est vide : un cours sans chapitre n'a pas d'objet.")
    vus = set()
    for ch in chapitres:
        f = ch.get("fichier", "")
        if not re.match(r"^\d{2}-[a-z0-9-]+\.html$", f):
            griefs.append("nom de fichier de chapitre invalide : %r "
                          "(attendu : 01-quelque-chose.html)" % f)
        if f in vus:
            griefs.append("deux chapitres portent le même fichier : %r" % f)
        vus.add(f)
        if not str((ch.get("titre") or {}).get(lg, "")).strip():
            griefs.append("chapitre %s : « titre.%s » est vide (la langue racine du cours)." % (ch.get("num", "?"), lg))

    if not str(c.get("auteur", "")).strip() or c.get("auteur") == "Prénom NOM":
        griefs.append("« auteur » est vide ou resté sur la valeur du modèle.")

    if c.get("logo") is not None and not (1 <= len(str(c["logo"])) <= 2):
        griefs.append("« logo » : une ou deux lettres (lu : %r)." % c["logo"])

    if bloc_actif(c, "livret") and not bloc_actif(c, "glossaire"):
        griefs.append("le bloc « livret » demande le bloc « glossaire » : le polycopié imprime le glossaire, "
                      "les définitions dans la marge et l'index.")

    # La destination de publication : facultative à la création, mais jamais une
    # racine d'hébergement ; une purge y effacerait tous les autres cours.
    distant = str((c.get("publication") or {}).get("repertoire_distant") or "").strip()
    if distant:
        norme = "/" + distant.strip("/")
        if norme in RACINES_HEBERGEMENT or ".." in norme.split("/"):
            griefs.append("« publication.repertoire_distant » (%s) doit être un dossier propre au "
                          "cours, pas une racine d'hébergement." % distant)
        else:
            c["publication"]["repertoire_distant"] = norme

    if griefs:
        print("\nLa configuration ne permet pas de générer le cours :\n")
        for g in griefs:
            print("  - %s" % g)
        print("\n  Corrigez cours.json puis relancez. Le modèle commenté est dans "
              "cours.exemple.json.")
        sys.exit(1)


# ---------------------------------------------------------------- écriture
# Les libellés des ressources du menu, dans chaque langue (l'arabe d'après docs/LEXIQUE-ar.md).
# Les ressources types d'un cours : (emoji, libellé fr, en, ar, description de leur carte au sommaire). La description
# vaut pour tout cours qui a la ressource ; le cours la récrit à son goût dans course-data.js.
RESSOURCES = {
    "polycopie.html": ("📘", "Polycopié", "Course book", "المطبوعة",
                       {"fr": "Tout le cours en un livret, à télécharger en PDF, relié au site par ses QR codes.",
                        "en": "The whole course in one booklet, to download as PDF, linked to the site by its QR codes."}),
    "glossaire.html": ("📚", "Glossaire bilingue", "Bilingual glossary", "مسرد المصطلحات",
                       {"fr": "Les termes clés du cours, définis et illustrés. Ils apparaissent aussi en info-bulle dans "
                              "les chapitres.",
                        "en": "The course's key terms, defined and illustrated. They also appear as tooltips inside the "
                              "chapters."}),
    "QCM/index.html": ("📝", "QCM d'évaluation", "Assessment quiz", "اختبار الاختيار من متعدّد",
                       {"fr": "Un quiz noté par degré de certitude, avec correction détaillée et tableau de bord.",
                        "en": "A quiz graded by certainty level, with detailed correction and a dashboard."}),
    "polycopies.html": ("📄", "Fiches de synthèse", "Summary sheets", "البطاقات التلخيصية",
                        {"fr": "Une fiche par chapitre, en PDF, pour réviser l'essentiel.",
                         "en": "One sheet per chapter, as PDF, to review the essentials."}),
    "podcasts.html": ("🎙️", "Podcasts", "Podcasts", "البودكاست",
                      {"fr": "Chaque épisode, son lecteur, ses diapositives et ce qu'il faut en retenir.",
                       "en": "Each episode, its player, its slides and what to remember."}),
    "activites.html": ("🧩", "Activités interactives", "Interactive activities", "الأنشطة التفاعلية",
                       {"fr": "Les cartes de révision et les exercices interactifs du cours.",
                        "en": "The course's flashcards and interactive exercises."}),
    "atelier.html": ("🧵", "Atelier fil rouge", "Capstone workshop", "ورشة المشروع التطبيقي",
                     {"fr": "L'atelier fil rouge : ce que vous produisez, séance après séance.",
                      "en": "The capstone workshop: what you produce, session after session."}),
}


def course_data(c):
    """Le fichier de données du cours, source unique de la navigation."""
    langues = c.get("langues") or ["fr"]

    def paire(d, defaut=""):
        """{ fr, en[, ar] } : l'anglais retombe sur le français si le cours ne l'a pas ; l'arabe ne s'écrit que si le
        cours le déclare et que cours.json le donne."""
        fr = texte(d, "fr") or defaut
        en = texte(d, "en") if "en" in langues else fr
        js = '{ fr: %s, en: %s' % (json.dumps(fr, ensure_ascii=False), json.dumps(en, ensure_ascii=False))
        if "ar" in langues and (d or {}).get("ar"):
            js += ', ar: %s' % json.dumps(d["ar"], ensure_ascii=False)
        return js + ' }'

    lignes = [
        "/* =================================================================",
        "   course-data.js · Données du cours (source unique de vérité)",
        "",
        "   FICHIER GÉNÉRÉ par nouveau_cours.py d'après cours.json.",
        "   Vous pouvez l'éditer à la main ensuite : c'est ce fichier qui fait foi",
        "   pour la navigation, pas cours.json, qui n'a servi qu'à l'amorçage.",
        "",
        "   %s · %s" % (c["auteur"], c.get("licence", {}).get("fr", "")),
        "   ================================================================= */",
        "window.COURSE = {",
        "  title: %s," % paire(c.get("titre")),
        "  subtitle: %s," % paire(c.get("sous_titre")),
        "  author: %s," % json.dumps(c["auteur"], ensure_ascii=False),
        "  license: %s," % paire(c.get("licence")),
    ]
    # Les filières : la bascule de filiere.js et le masquage de filieres.css (outils/generer_filieres.py), dès deux.
    # Une seule s'écrit aussi, pour les pages qui la nomment : sans deux filières, ni bascule ni masquage.
    filieres = c.get("filieres") or []
    if filieres:
        lignes.append("  filieres: [")
        for f in filieres:
            lignes.append("    { id: %s, code: %s, palette: %s%s,"
                          % (json.dumps(f["id"]), json.dumps(f["code"], ensure_ascii=False), json.dumps(f["palette"]),
                             ", rncp: %s" % json.dumps(str(f["rncp"])) if f.get("rncp") else ""))
            lignes.append("      nom: %s," % paire(f.get("nom")))
            lignes.append("      court: %s }," % paire(f.get("court")))
        lignes[-1] = lignes[-1][:-1]
        lignes.append("  ],")
    lignes.append("  chapters: [")
    for ch in c["chapitres"]:
        lignes.append("    { num: %s, ico: %s, file: %s,"
                      % (json.dumps(str(ch.get("num", "")), ensure_ascii=False),
                         json.dumps(ch.get("ico", "📘"), ensure_ascii=False),
                         json.dumps(ch["fichier"], ensure_ascii=False)))
        lignes.append("      title: %s }," % paire(ch.get("titre")))
    if lignes[-1].endswith(","):
        lignes[-1] = lignes[-1][:-1]
    lignes.append("  ],")

    lignes.append("  resources: [")
    res = []
    b = c.get("blocs", {})
    if bloc_actif(c, "livret"):
        res.append("polycopie.html")
    if b.get("glossaire", True):
        res.append("glossaire.html")
    if b.get("qcm", True):
        res.append("QCM/index.html")
    if b.get("polycopies", True):
        res.append("polycopies.html")
    if bloc_actif(c, "podcasts"):
        res.append("podcasts.html")
    if b.get("activites", True):
        res.append("activites.html")
    if b.get("atelier", True):
        res.append("atelier.html")
    for href in res:
        ico, fr, en, ar, desc = RESSOURCES[href]
        lignes.append('    { ico: "%s", href: "%s", label: %s,' % (ico, href, paire({"fr": fr, "en": en, "ar": ar})))
        lignes.append('      desc: %s },' % paire(desc))
    if lignes[-1].endswith(","):
        lignes[-1] = lignes[-1][:-1]
    lignes += ["  ]", "};", ""]
    return "\n".join(lignes)


PLACEHOLDER = {
    "fr": "À rédiger. Remplacez ce paragraphe par le contenu du chapitre.",
    "en": "To be written. Replace this paragraph with the chapter content.",
}
TITRE_SECTION = {"fr": "%d. Titre de section à rédiger", "en": "%d. Section title to be written"}
OBJECTIF = {"fr": "À rédiger : un objectif du chapitre, avec un verbe d'action observable.",
            "en": "To be written: a chapter objective, with an observable action verb."}

# Le texte d'un chapitre de la démonstration vit dans des <span> sans attribut : ce sont ses anciens blocs
# bilingues, dont la conversion au site miroir n'a ôté que l'attribut data-tr. Le chapitre vitrine n'en a pas
# d'autres (vérifié sur la démo d'avant la conversion).
PROSE = re.compile(r"<span>(?:(?!</span>).)*?</span>", re.S)


def vider_prose(t, lg):
    """Remplace le texte des paragraphes et des listes par un repère visible.

    On garde la structure (sections, listes, encadrés, appels de composants)
    et on retire le contenu. Un squelette qui conserverait la prose du chapitre
    vitrine ferait courir un vrai risque : une section oubliée à la relecture
    partirait en ligne en parlant d'autre chose que du cours.
    """
    def remplacer(m):
        return "<span>%s</span>" % PLACEHOLDER[lg]

    # les objectifs du chapitre : ils sont dans l'en-tete, donc hors de la
    # plage traitee plus bas, et ils portaient les objectifs de la demonstration.
    # Seule leur liste se vide : l'en-tête « Objectifs du chapitre » devenait
    # lui aussi un repère de paragraphe.
    o = t.find('<div class="chapter-objectives">')
    if o > -1:
        u = t.index("<ul>", o)
        uf = t.index("</ul>", u)
        t = t[:u] + PROSE.sub(lambda m: "<span>%s</span>" % OBJECTIF[lg], t[u:uf]) + t[uf:]

    # uniquement dans le corps, et uniquement les blocs de prose
    debut = t.index("<!-- ============ 1 ============ -->")
    fin = t.index("<nav class=\"chapter-pagination\">")
    corps = PROSE.sub(remplacer, t[debut:fin])

    # Les titres de section : un repère court et numéroté, pas le paragraphe de remplissage ; ils s'affichent dans
    # la page et dans le menu (outils/generer_nav_sections.py les y reporte).
    def titre(m):
        titre.n += 1
        return '<h2%s><span>%s</span></h2>' % (m.group(1), TITRE_SECTION[lg] % titre.n)
    titre.n = 0
    corps = re.sub(r"<h2\b([^>]*)>.*?</h2>", titre, corps, flags=re.S)
    return t[:debut] + corps + t[fin:]


def textes_vides(c):
    """Le bloc TEXTES du chapitre, réduit à des repères.

    On conserve les clés et le motif (c'est ce qui s'apprend) et on vide les
    valeurs. Le chapitre vitrine reste consultable dans _modele.html pour voir
    un exemple rempli.
    """
    return """  var TEXTES = {
    /* Le motif bilingue : tout le contenu des composants ici, une fois par
       langue, et monter() est rejoué au changement de langue. Un exemple
       entièrement rempli se trouve dans chapitres/_modele.html. */
    fr: {
      capsuleTitre: "Titre de la capsule d'ouverture",
      capsuleTrans: "Transcription de la capsule (à rédiger).",
      revealQ: "Question posée avant la lecture ?",
      revealIndice: "Un indice qui oriente sans donner la réponse.",
      revealOptions: ["Première proposition.", "Deuxième proposition.", "Troisième proposition."],
      revealReponse: "La réponse, et surtout POURQUOI c'est celle-là.",
      revealA: [["Section 2 de ce chapitre", "#ch1-s2"], ["Section 1 de ce chapitre", "#ch1-s1"]],
      checkTitre: "Point de contrôle",
      checkQ1: "Première question ?",
      checkO1: ["Proposition A.", "Proposition B.", "Proposition C."],
      checkE1: "Pourquoi B est juste, et pourquoi les autres ne le sont pas.",
      checkQ2: "Deuxième question ?",
      checkO2: ["Proposition A.", "Proposition B.", "Proposition C."],
      checkE2: "L'explication de la deuxième question.",
      /* Pourquoi chaque autre proposition ne convient pas (vide pour la bonne
         réponse), et deux à quatre renvois vers l'endroit exact qui répond :
         prompts/15_explications_quiz.md. */
      checkP1: ["Pourquoi A ne convient pas (à rédiger).", "", "Pourquoi C ne convient pas (à rédiger)."],
      checkA1: [["Section 2 de ce chapitre", "#ch1-s2"], ["Section 1 de ce chapitre", "#ch1-s1"]],
      checkP2: ["Pourquoi A ne convient pas (à rédiger).", "", "Pourquoi C ne convient pas (à rédiger)."],
      checkA2: [["Section 3 de ce chapitre", "#ch1-s3"], ["Section 1 de ce chapitre", "#ch1-s1"]],
      matchConsigne: "Reliez chaque élément à son correspondant.",
      matchG: "Colonne de gauche",
      matchD: "Colonne de droite",
      matchPaires: [["Élément 1", "Correspondant 1"], ["Élément 2", "Correspondant 2"]],
      spotConsigne: "Repérez les affirmations qui posent problème.",
      spotIntro: "Titre du document à relire",
      spotFrags: [
        ["Une affirmation fausse.", true, "Pourquoi elle est fausse."],
        ["Une affirmation juste.", false, "Pourquoi elle est juste (à rédiger)."]
      ],
      spotA: [["Section 4 de ce chapitre", "#ch1-s4"], ["Section 3 de ce chapitre", "#ch1-s3"]],
      branchTitre: "Titre du cas",
      branchIntro: "La situation, en deux phrases.",
      branchSituation: "Ce qu'il faut décider.",
      branchQuestion: "Quelle est votre décision ?",
      branchOptions: [
        ["Première option.", false, "Ce qu'elle produit, et pourquoi c'est un problème."],
        ["Deuxième option.", true, "Pourquoi c'est la bonne."]
      ],
      branchLibelle: "Conséquence",
      branchA: [["Section 5 de ce chapitre", "#ch1-s5"], ["Section 4 de ce chapitre", "#ch1-s4"]],
      schemaAlt: "Description du schéma, pour qui ne le voit pas.",
      schemaLegende: "Schéma 1 : ce qu'il montre et ce qu'il faut en retenir.",
      /* Le schéma et ses points chauds : absents, monter() s'arrêtait sur
         « X.schemaPoints.map » et ni le parcours par étapes ni le sommaire
         n'étaient montés. Chaque point : [x %, y %, titre, explication]. */
      schemaSrc: "",
      schemaPoints: [[50, 50, "Premier élément du schéma", "Ce qu'il représente, et comment le lire (à rédiger)."]]
    },
    en: {
      capsuleTitre: "Opening capsule title",
      capsuleTrans: "Capsule transcript (to be written).",
      revealQ: "Question asked before reading?",
      revealIndice: "A hint that points without giving the answer.",
      revealOptions: ["First option.", "Second option.", "Third option."],
      revealReponse: "The answer, and above all WHY it is that one.",
      revealA: [["Section 2 of this chapter", "#ch1-s2"], ["Section 1 of this chapter", "#ch1-s1"]],
      checkTitre: "Checkpoint",
      checkQ1: "First question?",
      checkO1: ["Option A.", "Option B.", "Option C."],
      checkE1: "Why B is right, and why the others are not.",
      checkQ2: "Second question?",
      checkO2: ["Option A.", "Option B.", "Option C."],
      checkE2: "The explanation for the second question.",
      checkP1: ["Why A does not fit (to be written).", "", "Why C does not fit (to be written)."],
      checkA1: [["Section 2 of this chapter", "#ch1-s2"], ["Section 1 of this chapter", "#ch1-s1"]],
      checkP2: ["Why A does not fit (to be written).", "", "Why C does not fit (to be written)."],
      checkA2: [["Section 3 of this chapter", "#ch1-s3"], ["Section 1 of this chapter", "#ch1-s1"]],
      matchConsigne: "Match each item with its counterpart.",
      matchG: "Left column",
      matchD: "Right column",
      matchPaires: [["Item 1", "Counterpart 1"], ["Item 2", "Counterpart 2"]],
      spotConsigne: "Spot the statements that are a problem.",
      spotIntro: "Title of the document to review",
      spotFrags: [
        ["A false statement.", true, "Why it is false."],
        ["A correct statement.", false, "Why it is correct (to be written)."]
      ],
      spotA: [["Section 4 of this chapter", "#ch1-s4"], ["Section 3 of this chapter", "#ch1-s3"]],
      branchTitre: "Case title",
      branchIntro: "The situation, in two sentences.",
      branchSituation: "What must be decided.",
      branchQuestion: "What is your decision?",
      branchOptions: [
        ["First option.", false, "What it produces, and why that is a problem."],
        ["Second option.", true, "Why this is the right one."]
      ],
      branchLibelle: "Consequence",
      branchA: [["Section 5 of this chapter", "#ch1-s5"], ["Section 4 of this chapter", "#ch1-s4"]],
      schemaAlt: "Description of the diagram, for those who cannot see it.",
      schemaLegende: "Diagram 1: what it shows and what to take from it.",
      schemaSrc: "",
      schemaPoints: [[50, 50, "First element of the diagram", "What it represents, and how to read it (to be written)."]]
    }
  };
"""


TITRE_CHAPITRE = {"fr": "Chapitre %s : %s", "en": "Chapter %s: %s"}
AVERTISSEMENT_SQUELETTE = {
    "fr": ("Chapitre à rédiger",
           "Ce squelette vient de <code>nouveau_cours.py</code>. Il conserve la\n"
           "        structure et les appels de composants du chapitre vitrine, mais son\n"
           "        contenu est vide : rien de la démonstration ne peut survivre par\n"
           "        inadvertance. L'exemple entièrement rempli reste consultable dans\n"
           "        <code>chapitres/_modele.html</code>. Supprimez cet encadré une fois le\n"
           "        chapitre écrit."),
    "en": ("Chapter to be written",
           "This skeleton comes from <code>nouveau_cours.py</code>. It keeps the\n"
           "        structure and the component calls of the showcase chapter, but its\n"
           "        content is empty: nothing from the demo can survive by accident.\n"
           "        The fully written example remains available in\n"
           "        <code>chapitres/_modele.html</code>. Delete this box once the\n"
           "        chapter is written."),
}


def squelette_chapitre(c, ch, modele):
    """Un chapitre vide mais complet : structure, appels de composants, reperes.

    On part du chapitre vitrine plutot que d'un gabarit separe : ainsi le
    squelette ne peut pas diverger du moteur reel, puisqu'il EST le chapitre
    reel, vide de son contenu.
    """
    lg = racine(c)
    t = modele
    titre = texte(ch["titre"], lg)
    num = str(ch.get("num", ""))

    # Le titre de l'onglet se remplace en entier, quel qu'il soit : cherché mot pour mot, il a cessé d'être reconnu
    # quand le chapitre vitrine a quitté ses tirets (ea1cc23), et chaque squelette s'annonçait « Chapitre 1 : Cadrer
    # son cours » dans la barre d'onglets.
    t = re.sub(r"<title>.*?</title>", lambda m: "<title>%s</title>" % h(TITRE_CHAPITRE[lg] % (num, titre)),
               t, count=1, flags=re.S)
    t = t.replace('data-accent="marine"', 'data-accent="%s"' % c["palette"])
    t = re.sub(r'(<h1 class="chapter-title">).*?(</h1>)',
               lambda m: '%s<span>%s</span>%s' % (m.group(1), h(titre), m.group(2)), t, count=1, flags=re.S)
    t = t.replace(">Chapitre 1<", ">Chapitre %s<" % num)
    t = t.replace(">Chapter 1<", ">Chapter %s<" % num)
    # Le badge « Chapitre vitrine » ne dit rien d'un squelette.
    t = re.sub(r'\s*<span class="pill navy"><span>(?:Chapitre vitrine|Showcase chapter)</span></span>', "", t)
    t = t.replace("RDCX.steps({ chapitre: '1' })",
                  "RDCX.steps({ chapitre: '%s' })" % (num or "1"))
    # La durée de l'en-tête est un fragment du référentiel (outils/generer_fragments.py) : celui du chapitre.
    t = re.sub(r"FRAGMENT:duree-\d+ ", "FRAGMENT:duree-%s " % (num or "1"), t)

    # Le sous-titre de l'en-tête : l'accroche du chapitre de démonstration.
    t = sous_titre(t, SOUS_TITRE_CHAPITRE[lg])

    # La meta-description decrivait le chapitre de demonstration : elle part
    # dans les moteurs de recherche et dans les apercus de partage.
    t = re.sub(r'<meta name="description" content="[^"]*">',
               lambda m: '<meta name="description" content="%s">'
                         % att("%s. %s" % (TITRE_CHAPITRE[lg] % (num, titre), texte(c["titre"], lg))), t, count=1)

    # Les titres d'etapes et de sommaire sont des ATTRIBUTS, pas de la prose :
    # le vidage de la prose ne les voit pas.
    def num_section(m):
        num_section.n += 1
        return '%s="Section %d"' % (m.group(1), num_section.n)
    for nom in ("data-step-titre", "data-sommaire-titre"):
        num_section.n = 0
        t = re.sub(r'(%s)="[^"]*"' % re.escape(nom), num_section, t)

    # le contenu des composants : les cles restent, les valeurs sont videes
    d = t.index("  var TEXTES = {")
    f = t.index("  function textes()", d)
    t = t[:d] + textes_vides(c) + "\n" + t[f:]

    # Les exemples propres à une filière (le témoin de la bascule, classes only-<id>) : un squelette n'en garde pas, le
    # cours déclarera ses propres filières. _modele.html, lui, les garde comme exemple.
    t = re.sub(r"\n[ \t]*<!-- Le témoin de la bascule de filière[^\n]*-->", "", t)
    t = re.sub(r'\n[ \t]*<div class="exemple-filiere only-[a-z0-9-]+">.*?</div>', "", t, flags=re.S)

    # la prose des sections
    t = vider_prose(t, lg)

    titre_avert, texte_avert = AVERTISSEMENT_SQUELETTE[lg]
    avert = (
        '\n    <div class="callout warning">\n'
        '      <div class="callout-icon">✏️</div>\n'
        '      <div class="callout-content">\n'
        '        <h4>%s</h4>\n'
        '        <p>%s</p>\n'
        '      </div>\n'
        '    </div>\n' % (titre_avert, texte_avert))
    t = t.replace('    <!-- ============ Médias du chapitre ============ -->',
                  avert + '\n    <!-- ============ Médias du chapitre ============ -->', 1)
    return t


def referentiel_vide():
    """Le référentiel du template (outils/referentiel.py), sans les valeurs du cours de démonstration."""
    t = io.open(os.path.join(RACINE, "outils", "referentiel.py"), encoding="utf-8").read()
    t = re.sub(r"\n# Le cours de démonstration[^\n]*\n", "\n", t)
    return re.sub(r"^(DUREES|VALEURS|FRAGMENTS) = .*$", lambda m: "%s = {}" % m.group(1), t, flags=re.M)


def registre_vide(c):
    """Le registre pour le gabarit d'un cours qui commence (REGISTRE) : son mode d'emploi et ses sections, vides. La
    règle qui le fait tenir est dans CLAUDE.md, § 2, « Le dialogue »."""
    return """# Registre pour le gabarit

Ce registre relève, depuis le début du cours « %s », chaque question posée à
l'auteur et sa réponse, chaque point resté imprécis et chaque changement qu'il
demande, avec l'endroit du gabarit où le reporter. Le prochain prompt de lancement
portera ainsi ces réponses, et Claude ne les redemandera plus. La règle est dans
`CLAUDE.md` (§ 2, « Le dialogue »).

## Comment le tenir

- Une entrée par question posée à l'auteur, par point resté imprécis et par
  changement qu'il demande, notée le jour même, datée.
- Chaque entrée dit ce qui a été demandé ou ce qui manquait, la réponse ou la
  décision (Dnn de `docs/01-Decisions-de-conception.md`), sa destination dans le
  gabarit et son état.
- Les messages de l'auteur sont cités avec l'orthographe, la ponctuation et la
  syntaxe rétablies, sans en changer le sens.
- Les destinations :
  - **Générateur** : un champ, un choix ou une valeur habituelle de la page
    `generateur/` du gabarit, pour que le prompt de lancement porte la réponse ;
  - **Tronc** : `prompts/PROMPT-Cours-parametrable.md` ;
  - **Module NN** : `prompts/modules/NN-….md` ;
  - **CLAUDE.md** : le § 2 du gabarit, qui passe dans chaque cours ;
  - **Outil** : un script du gabarit (`nouveau_cours.py`, `outils/`, `deploiement/`).
- L'état : « à reporter », puis « reporté le JJ/MM/AAAA » avec le commit du
  gabarit, ou « sans report » quand rien n'est à changer. Le gabarit est un dépôt
  public : le report s'y commite et s'y pousse avec l'accord de l'auteur.

## 1. Les questions posées à l'auteur

<!-- Une entrée, sur ce modèle :

### Q1 · Le sujet de la question (date, phase)

- **Question.** Ce qui a été demandé, avec les propositions.
- **Réponse.** La réponse de l'auteur, et la décision Dnn qui la porte.
- **Au gabarit.** La destination (Générateur, Tronc, Module NN, CLAUDE.md, Outil),
  ou « Rien », et pourquoi.
- **État.** À reporter.
-->

## 2. Les demandes et précisions de l'auteur

## 3. Les points imprécis et les pièges du gabarit relevés en chemin
""" % texte(c["titre"], racine(c))


def prompt_reprise_vide(c):
    """Le prompt de reprise d'un cours qui commence (PROMPT_REPRISE) : un modèle à remplir dès l'amorçage, puis à
    tenir à jour. La règle qui le fait tenir est dans CLAUDE.md, § 2, « Le dialogue »."""
    return """# Prompt de reprise · cours « %s »

Le prompt d'une nouvelle session Claude Code ouverte sur le dossier de ce cours.
La session qui s'arrête le met à jour, crée elle-même la suivante quand l'outil
le permet et le lui transmet, puis dit à l'auteur ce qu'elle a transmis ; sinon,
l'auteur le colle. Le `CLAUDE.md` du cours se charge d'office : ce prompt ne le
répète pas. Il renvoie aux documents de suivi au lieu de les recopier, et dit où
en est le travail et par quoi reprendre (`CLAUDE.md`, § 2, « Le dialogue »).

<!-- Modèle écrit à la création du cours. Il se remplit dès l'amorçage et se
tient à jour aux moments convenus avec l'auteur (par exemple à chaque fin de
phase et avant de quitter une session). Chaque rubrique reste courte : le détail
vit dans les documents de suivi. Ce commentaire s'efface une fois le prompt
rempli. -->

## Le cours

- Ce qui le définit en quelques lignes (module, filières, jours de la session,
  ce qui doit être prêt et quand), avec les décisions Dnn qui le fixent.

## Lire d'abord, par lectures ciblées

1. `TODO.md` : les rubriques en cours.
2. `docs/02-Etat-d-avancement.md` : la section la plus récente.
3. `docs/01-Decisions-de-conception.md` : les décisions utiles au travail en
   cours, trouvées par une recherche.
4. Au besoin, le guide de maintenance et `docs/Registre-pour-le-gabarit.md`.

## Où en est le travail

- Les phases du tronc faites, celle en cours (ce qui en est fait, ce qui reste)
  et la suivante.

## Le plan, dans l'ordre

1. …

## Ce que l'auteur doit trancher

- Les points ouverts, chacun posé par une question cliquable, une à la fois.

## Les règles propres à ce moment

- Le gabarit ne se modifie pas d'ici (`CLAUDE.md`, § 2) : ce qu'il faut lui
  reporter part dans un prompt de report (`docs/prompts/`), que la session
  remet elle-même à la session du gabarit liée à la sienne, ou en crée une ;
  les hachages de ses commits se notent au registre pour le gabarit.
- Chaque question posée à l'auteur, chaque point imprécis et chaque demande de
  changement se notent le jour même dans `docs/Registre-pour-le-gabarit.md`.

## Économiser les jetons

- Chercher avant de lire : l'outil de recherche avec numéros de ligne, puis une
  lecture ciblée.
- Confier les relectures et les séries à des sous-agents, avec une consigne
  complète, et n'en garder que la conclusion.
- Des messages courts : ce qui a été fait, ce qui ne l'a pas été, puis une
  question.

## La première action

Lis les documents de suivi ci-dessus par lectures ciblées, puis lance les
contrôles à blanc qui disent l'état du travail. Situe-le en quelques lignes
(phase faite, en cours, suivante) et demande à l'auteur, par une question
cliquable, de valider la suite.
""" % texte(c["titre"], racine(c))


def promouvoir_jumelles(site, langue):
    """Un cours dont la langue racine n'est pas celle de la démonstration (le français) part de ses jumelles : chaque
    page <langue>/X.html prend la place de X.html, ses chemins remontés d'un cran (outils/miroir.py, remonter). Une
    page sans jumelle resterait en français : la démonstration les a toutes en anglais. Le nombre de pages prises."""
    base = os.path.join(site, langue)
    spec = importlib.util.spec_from_file_location("miroir", os.path.join(RACINE, "outils", "miroir.py"))
    miroir = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(miroir)
    n = 0
    for p in sorted(glob.glob(os.path.join(base, "**", "*.html"), recursive=True)):
        rel = os.path.relpath(p, base).replace(os.sep, "/")
        t = io.open(p, encoding="utf-8").read()
        ecrire(os.path.join(site, *rel.split("/")), miroir.remonter(t, rel, langue, site))
        n += 1
    return n


def ecrire(chemin, contenu):
    d = os.path.dirname(chemin)
    if d and not os.path.isdir(d):
        os.makedirs(d)
    io.open(chemin, "w", encoding="utf-8", newline="\n").write(contenu)


def ecrire_si_absent(sortie, rel, contenu):
    """Écrit rel (chemin relatif à la sortie) s'il n'existe pas encore. Un fichier que le cours tient déjà (le registre
    pour le gabarit, le prompt de reprise) reste tel quel, avec ou sans --ecraser : il n'est même pas ouvert. [écrit ?]"""
    chemin = os.path.join(sortie, *rel.split("/"))
    if os.path.isfile(chemin):
        return False
    ecrire(chemin, contenu)
    return True


# ---------------------------------------------------------------- programme
def main():
    ap = argparse.ArgumentParser(description="Crée un cours à partir du template.")
    ap.add_argument("--config", default=CONFIG_DEFAUT)
    ap.add_argument("--sortie", help="remplace le champ « sortie » de la configuration")
    ap.add_argument("--essai", action="store_true", help="n'écrit rien, dit ce qu'il ferait")
    ap.add_argument("--ecraser", action="store_true",
                    help="accepte un dossier non vide ; ses fichiers locaux (LOCAUX) restent en place")
    ap.add_argument("--avec-demo", action="store_true",
                    help="conserve les medias et le contenu du cours de demonstration")
    args = ap.parse_args()

    c = charger(args.config)
    valider(c)

    sortie = os.path.abspath(os.path.join(RACINE, args.sortie or c.get("sortie", "../cours")))
    langue = racine(c)

    print("\nCours à créer\n-------------")
    print("  titre     : %s" % texte(c["titre"], langue))
    print("  slug      : %s" % c["slug"])
    print("  palette   : %s" % c["palette"])
    print("  langues   : %s  (racine : %s%s)" % (", ".join(c["langues"]), langue,
                                               " ; les autres en pages jumelles, ensuite"
                                               if len(c["langues"]) > 1 else ""))
    filieres = c.get("filieres") or []
    print("  filières  : %s" % (" · ".join(f["code"] for f in filieres) + ("" if len(filieres) > 1
                                                                          else "  (une seule : pas de bascule)")
                                 if filieres else "aucune"))
    print("  chapitres : %d" % len(c["chapitres"]))
    for ch in c["chapitres"]:
        print("      %-3s %-28s %s" % (ch.get("num", "?"), ch["fichier"], texte(ch["titre"], langue)[:40]))
    actifs = [k for k, v in (c.get("blocs") or {}).items() if v]
    print("  blocs     : %s" % (", ".join(sorted(actifs)) or "aucun"))
    if "ecole" in c:
        ecole = c.get("ecole") or {}
        print("  école     : %s ; %s ; %d session(s)" % (
            "dépôt sur %s" % ecole["livrables"] if ecole.get("livrables") else "sans Livrables",
            "bouton du QCM" if ecole.get("bouton_qcm") else "sans bouton du QCM", len(ecole.get("sessions") or [])))
    for nom in sessions_du_modele(c):
        print("  \u26a0 la session « %s » garde des valeurs de la session d'exemple de cours.exemple.json, fictives : "
              "remplacez-les par la promotion, la matière et les dates réelles." % nom)
    print("  sortie    : %s" % sortie)
    distant = (c.get("publication") or {}).get("repertoire_distant")
    if bloc_actif(c, "deploiement"):
        print("  publication : %s" % (distant or "à renseigner (destination.json) avant le premier envoi"))

    # Le template n'est jamais sa propre sortie : y écrire écraserait son site de
    # démonstration et ses squelettes de référence.
    s, r = os.path.normcase(sortie), os.path.normcase(RACINE)
    if s == r or r.startswith(s + os.sep) or s.startswith(r + os.sep):
        sys.exit("\n  La sortie désigne le template lui-même, un dossier qui le contient ou un "
                 "dossier qu'il contient : %s\n  Choisissez un dossier à part." % sortie)
    if os.path.isdir(sortie) and os.listdir(sortie) and not args.ecraser:
        sys.exit("\n  Le dossier de sortie n'est pas vide : %s\n"
                 "  Relancez avec --ecraser si c'est voulu." % sortie)

    if args.essai:
        if args.ecraser and os.path.isdir(sortie):
            locaux = fichiers_locaux(sortie)
            print("\n  --ecraser garderait en place %d fichier(s) local(aux) du cours%s"
                  % (len(locaux), " :" if locaux else "."))
            for rel in locaux:
                print("      %s" % rel)
        print("\n  Secrets locaux :")
        for rel, quoi in copier_secrets(sortie, c, essai=True):
            print("      %-26s %s" % (rel, quoi))
        print("\n  %s : %s" % (REGISTRE, "gardé tel quel" if os.path.isfile(os.path.join(sortie, *REGISTRE.split("/")))
                                     else "serait écrit, vide"))
        print("  %s : %s" % (PROMPT_REPRISE, "gardé tel quel" if os.path.isfile(
            os.path.join(sortie, *PROMPT_REPRISE.split("/"))) else "serait écrit, à remplir"))
        print("\n  Simulation : rien n'a été écrit.")
        return 0

    print("\nCréation\n--------")
    if not os.path.isdir(sortie):
        os.makedirs(sortie)

    gardes = []
    for nom in COPIER:
        src = os.path.join(RACINE, nom)
        if not os.path.exists(src):
            continue
        dst = os.path.join(sortie, nom)
        if os.path.isdir(src):
            if os.path.isdir(dst):
                # --ecraser : les secrets, carnets d'envoi et réglages du cours ne viennent pas du template ;
                # supprimés avec leur dossier, ils seraient perdus (deploiement/known_hosts l'a été).
                gardes += garder_locaux(sortie, nom, lambda: shutil.copytree(src, dst, ignore=NE_PAS_COPIER))
            else:
                shutil.copytree(src, dst, ignore=NE_PAS_COPIER)
        else:
            shutil.copy2(src, dst)
    print("  arborescence copiée (%d entrées)" % len(COPIER))
    if gardes:
        print("  fichiers locaux du cours gardés en place (non ouverts) : %s" % ", ".join(gardes))

    # --- la langue racine. Un cours anglais prend à la racine les jumelles anglaises de la démonstration ; puis les
    #     dossiers de jumelles partent tous : recopiés, ils apportaient seize pages de la démonstration, déclarées
    #     dans la mauvaise langue. Les autres langues du cours viennent ensuite, page par page, avec
    #     outils/creer_jumelle.py, une fois la racine stable.
    site = os.path.join(sortie, "site")
    if langue != "fr":
        print("  %d page(s) de la démonstration prises en « %s »" % (promouvoir_jumelles(site, langue), langue))
    for d in DOSSIERS_LANGUE:
        if os.path.isdir(os.path.join(site, d)):
            shutil.rmtree(os.path.join(site, d))
    for rel in GABARIT_SEUL:
        p = os.path.join(sortie, rel.replace("/", os.sep))
        if os.path.isdir(p):
            shutil.rmtree(p)
        elif os.path.isfile(p):
            os.remove(p)
    # La liste des pages traduites : vide, faute de jumelles (celle de la démonstration en nommait seize, et le
    # bouton des langues aurait mené à des pages absentes).
    r = subprocess.run([sys.executable, os.path.join(sortie, "outils", "generer_langues.py")],
                       capture_output=True, text=True, encoding="utf-8")
    print("  langues-data.js : %s" % ("aucune page traduite pour l'instant" if r.returncode == 0
                                      else "NON écrit (%s)" % (r.stderr.strip() or r.stdout.strip())[-160:]))

    # --- le contrat de travail du cours, lu par Claude à chaque ouverture
    ecrire(os.path.join(sortie, "CLAUDE.md"), contrat_du_cours(c))
    print("  CLAUDE.md écrit : les exigences de l'auteur s'appliquent à ce cours")

    # --- le registre pour le gabarit (CLAUDE.md, § 2) : créé vide ; celui que le cours tient déjà reste en place
    if ecrire_si_absent(sortie, REGISTRE, registre_vide(c)):
        print("  %s écrit, vide : chaque question posée à l'auteur s'y note le jour même" % REGISTRE)
    else:
        print("  %s gardé tel quel : le cours le tient déjà" % REGISTRE)

    # --- le prompt de reprise (CLAUDE.md, § 2) : un modèle à remplir ; celui que le cours tient déjà reste en place.
    #     Le dossier docs/prompts/ ne garde rien du gabarit : purger_demo, plus bas, en retire les fiches de capsules
    #     de la démonstration.
    if ecrire_si_absent(sortie, PROMPT_REPRISE, prompt_reprise_vide(c)):
        print("  %s écrit, à remplir : une nouvelle session reprend le travail à partir de lui" % PROMPT_REPRISE)
    else:
        print("  %s gardé tel quel : le cours le tient déjà" % PROMPT_REPRISE)

    # --- blocs désactivés. Un fichier local que --ecraser a gardé (secret, carnet d'envoi) reste en place : retirer le
    #     dossier de son bloc le supprimait (deploiement/config.json d'un cours qui désactive la publication).
    retires = 0
    laisses = []
    for cle, chemins in BLOCS.items():
        if bloc_actif(c, cle):
            continue
        for rel in chemins:
            p = os.path.join(sortie, rel.replace("/", os.sep))
            ici = [g for g in gardes if g == rel or g.startswith(rel + "/")]
            if ici:
                retirer_sauf(sortie, rel, ici); retires += 1; laisses += ici
            elif os.path.isdir(p):
                shutil.rmtree(p); retires += 1
            elif os.path.isfile(p):
                os.remove(p); retires += 1
    if retires:
        print("  %d élément(s) retiré(s) pour les blocs désactivés" % retires)
    if laisses:
        print("  fichiers locaux du cours laissés en place malgré leur bloc désactivé (non ouverts) : %s"
              % ", ".join(laisses))
    if not bloc_actif(c, "livret"):
        for f in glob.glob(os.path.join(sortie, "site", "**", "*.html"), recursive=True):
            s = io.open(f, encoding="utf-8").read()
            if "<!-- livret:debut -->" in s:
                ecrire(f, BLOC_LIVRET.sub("", s))

    # --- la série de podcasts part vide : l'épisode de la démonstration accompagnait son chapitre 1
    serie = os.path.join(sortie, "outils", "podcasts.py")
    if os.path.isfile(serie):
        s = io.open(serie, encoding="utf-8").read()
        neuf = re.sub(r"^EPISODES = \[\n.*?^\]\n", "EPISODES = []\n", s, count=1, flags=re.S | re.M)
        if neuf != s:
            ecrire(serie, neuf)
            print("  outils/podcasts.py : la série part vide ; ses épisodes s'y déclarent (module 03)")

    # --- chapitre vitrine conservé comme modèle
    chap = os.path.join(sortie, "site", "chapitres")
    vitrine = os.path.join(chap, "01-cadrage.html")
    modele_src = io.open(vitrine, encoding="utf-8").read() if os.path.isfile(vitrine) else ""
    modele_src = ENCADRE_PODCAST.sub(REPERE_PODCAST if bloc_actif(c, "podcasts") else "", modele_src)
    for f in os.listdir(chap):
        os.remove(os.path.join(chap, f))
    if modele_src:
        ecrire(os.path.join(chap, "_modele.html"), modele_src)
        print("  chapitre vitrine conservé : site/chapitres/_modele.html")

    # --- squelettes de chapitres
    for ch in c["chapitres"]:
        ecrire(os.path.join(chap, ch["fichier"]), squelette_chapitre(c, ch, modele_src))
    print("  %d squelette(s) de chapitre écrit(s)" % len(c["chapitres"]))

    # --- données du cours
    ecrire(os.path.join(sortie, "site", "assets", "js", "course-data.js"), course_data(c))
    print("  course-data.js généré")

    # --- palette et langue sur toutes les pages, sans les liens hreflang de la démonstration
    n = n_hreflang = 0
    for dossier, _, fichiers in os.walk(os.path.join(sortie, "site")):
        for f in fichiers:
            if not f.endswith(".html"):
                continue
            p = os.path.join(dossier, f)
            t = io.open(p, encoding="utf-8").read()
            avant = t
            t, k = BLOC_HREFLANG.subn("", t)
            n_hreflang += k
            t = re.sub(r'data-accent="[a-z]+"', 'data-accent="%s"' % c["palette"], t)
            # Chaque page déclare sa langue, la racine du cours : i18n.js n'y pose pas de bouton 🌐 et n'accepte
            # qu'elle ; navigation.js y chargera le bouton des langues dès qu'une jumelle existera.
            t = re.sub(r'<html lang="[a-z]{2}" data-lang="[a-z]{2}"(?: data-langues="[a-z ]*")?',
                       '<html lang="%s" data-lang="%s" data-langues="%s"' % (langue, langue, langue), t)
            if t != avant:
                io.open(p, "w", encoding="utf-8", newline="\n").write(t)
                n += 1
    print("  %d page(s) mise(s) à la palette « %s »" % (n, c["palette"]))
    if n_hreflang:
        print("  %d bloc(s) hreflang de la démonstration retiré(s)" % n_hreflang)

    # --- purge du contenu de demonstration
    if args.avec_demo:
        print("  contenu de démonstration CONSERVÉ (--avec-demo)")
    else:
        r, s = purger_demo(sortie, c)
        print("  contenu de démonstration retiré : %d média(s), %d fichier(s) "
              "remis à l'état de squelette" % (r, s))
        if bloc_actif(c, "livret"):
            print("  outils/livret.py : la fiche du polycopié part vide ; l'auteur y écrit sa présentation, "
                  "imprimée mot pour mot (module 02)")

    # --- le bloc école : les boutons du bandeau, les épreuves des filières, les sessions (cours.json)
    b, f, s = ecrire_ecole(sortie, c)
    print("  bloc école : %d bouton(s), %d filière(s) avec épreuves, %d session(s)" % (b, f, s))

    # --- l'identite : titre d'onglet, description, auteur, pied de page
    i = renommer_identite(sortie, c)
    print("  %d page(s) renommée(s) au nom du cours" % i)

    # --- les liens de chapitre : ils pointaient vers la demonstration
    r = recoudre_liens(sortie, c)
    print("  %d fichier(s) recousu(s) sur les chapitres déclarés" % r)

    # --- le sommaire : ses cartes portent la prose du cours de demonstration
    k = regenerer_sommaire(sortie, c)
    if k:
        print("  cours.html : %d carte(s) de chapitre régénérée(s)" % k)

    # --- un cours qui n'a pas le français ET l'anglais ne promet pas des fiches « français et anglais »
    if not ("fr" in c["langues"] and "en" in c["langues"]):
        for f in glob.glob(os.path.join(sortie, "site", "**", "*.html"), recursive=True):
            t = io.open(f, encoding="utf-8").read()
            neuf = t.replace(" · PDF · français et anglais", " · PDF").replace(" · PDF · French and English", " · PDF")
            if neuf != t:
                ecrire(f, neuf)

    # --- le menu : les sections des chapitres du cours, lues dans leurs <h2 id>. Sans cela, le cours gardait
    #     dans son menu les sections du cours de démonstration (nav-sections.js n'était produit par aucun outil).
    spec = importlib.util.spec_from_file_location("generer_nav_sections",
                                                  os.path.join(RACINE, "outils", "generer_nav_sections.py"))
    gns = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gns)
    _a_jour, nch, nsec = gns.generer(sortie)
    print("  nav-sections.js régénéré : %d chapitre(s), %d section(s)" % (nch, nsec))

    # --- les filières : filieres.css suit celles que course_data() a écrites d'après cours.json (aucune règle sans
    #     deux filières) ; celui de la démonstration masquait ses filières EADL et ERIS.
    r = subprocess.run([sys.executable, os.path.join(sortie, "outils", "generer_filieres.py")],
                       capture_output=True, text=True, encoding="utf-8")
    print("  %s" % ((r.stdout.strip().splitlines() or ["filieres.css : non écrit"])[-1]))

    # --- les médias : la liste de ceux que le cours a vraiment (ceux de la démonstration sont partis avec elle). Celle
    #     de la démonstration ferait demander au serveur des fichiers absents : une erreur 404 par chapitre.
    spec = importlib.util.spec_from_file_location("generer_medias", os.path.join(RACINE, "outils", "generer_medias.py"))
    gm = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gm)
    _a_jour, nombres = gm.generer(sortie)
    print("  media-data.js régénéré : %s" % ", ".join("%s %d" % (cle, n) for cle, n in nombres.items()))

    # --- les fragments : le référentiel du cours part vide (celui de la démonstration portait ses durées), et les
    #     pages reçoivent les valeurs du cours (son vrai nombre de chapitres, « … » pour une durée à renseigner).
    ecrire(os.path.join(sortie, "outils", "referentiel.py"), referentiel_vide())
    r = subprocess.run([sys.executable, os.path.join(sortie, "outils", "generer_fragments.py")],
                       capture_output=True, text=True, encoding="utf-8")
    manques = r.stdout.count("✗")
    print("  fragments écrits%s" % (", %d à renseigner (durées des chapitres dans outils/referentiel.py, séances "
                                    "dans outils/seances.py)" % manques if manques else ""))

    # --- « Où en parle-t-on ? » : les emplois des termes du glossaire du cours (celui de la démonstration en avait
    #     d'autres). Le générateur se relance après chaque retouche d'une page.
    emplois = os.path.join(sortie, "outils", "glossaire_emplois.py")
    if os.path.isfile(emplois):
        r = subprocess.run([sys.executable, emplois], capture_output=True, text=True, encoding="utf-8")
        print("  %s" % ((r.stdout.strip().splitlines() or ["glossaire-emplois.js : non écrit"])[-1]))

    # --- la liste de lecture : écrite par son générateur, d'après les pages du cours, pour que son essai à blanc
    #     (--essai) la dise à jour dès la création ; le squelette posé plus haut n'a pas son en-tête.
    playlist = os.path.join(sortie, "outils", "generer_playlist.py")
    if os.path.isfile(playlist):
        r = subprocess.run([sys.executable, playlist], capture_output=True, text=True, encoding="utf-8")
        print("  playlist-data.js : %s" % ((r.stdout.strip().splitlines() or ["non écrit"])[-1].strip()))

    # --- sources et bibliographie : le mode d'emploi et la bibliographie à remplir,
    #     jamais les documents d'un autre cours, restés sous droits dans sources/
    src_dir = os.path.join(sortie, "sources")
    os.makedirs(src_dir, exist_ok=True)
    for nom in ("README.md", "bibliographie.md"):
        if not os.path.isfile(os.path.join(src_dir, nom)):
            shutil.copy2(os.path.join(RACINE, "sources", nom), os.path.join(src_dir, nom))
    print("  sources/ prêt : déposez-y vos documents de référence")

    # --- la destination de publication et les secrets locaux
    if os.path.isdir(os.path.join(sortie, "deploiement")):
        ecrire(os.path.join(sortie, "deploiement", "destination.json"), destination_json(c))
        print("  deploiement/destination.json écrit (cours « %s »%s)"
              % (c["slug"], "" if distant else ", répertoire distant à renseigner"))
    for rel, quoi in copier_secrets(sortie, c):
        print("  %-26s %s" % (rel, quoi))

    # --- mémo de démarrage
    ecrire(os.path.join(sortie, "DEMARRER-ICI.md"), memo(c, sortie))
    print("  DEMARRER-ICI.md écrit")

    print("\nEt maintenant\n-------------")
    print("  1. Déposez vos documents de référence dans sources/")
    print("  2. Complétez sources/bibliographie.md")
    print("  3. Ouvrez le dossier avec Claude Code et demandez « créer le cours » :")
    print("     la skill suit prompts/PROMPT-Cours-parametrable.md et ses modules,")
    print("     lit vos sources et vous pose ses questions de cadrage, une à une.")
    print("  4. Le prompt de reprise, %s, se remplit dès" % PROMPT_REPRISE)
    print("     l'amorçage et se tient à jour : une nouvelle session reprend le travail")
    print("     à partir de lui.")
    print("  5. Pour voir le site : python3 demarrer.py")
    return 0


def memo(c, sortie):
    return """# %s

Cours créé à partir du template, le squelette est en place. Ce fichier dit
quoi faire ensuite ; vous pouvez le supprimer une fois le cours démarré.

## 1. Déposez vos sources

Tout ce sur quoi le cours doit s'appuyer va dans `sources/` : référentiel,
supports existants, articles, normes, notes. **Ce dossier n'est pas versionné** :
vos documents d'ayants droit ne partent pas dans le dépôt. Seules la
bibliographie et le mode d'emploi le sont.

Complétez ensuite `sources/bibliographie.md` : c'est la trace publiable de ce
sur quoi le cours repose.

## 2. Faites le cadrage avec Claude

Ouvrez ce dossier avec Claude Code et demandez-lui de **créer le cours**. La
skill `creer-cours-template` prend la main et suit
`prompts/PROMPT-Cours-parametrable.md` et ses modules (`prompts/modules/`) :
elle lit d'abord vos sources, puis vous pose ses questions **une à une**, et ne
rédige rien tant que le cadrage n'est pas validé.

Règle qu'elle applique et qu'il faut connaître : les documents sont la source
de vérité. Ce qui n'y figure pas est signalé comme lacune, jamais comblé
d'invention. Les autres exigences (dialogue, Git, secrets, audio, quiz,
publication) sont dans `CLAUDE.md`, que Claude lit à chaque ouverture.

Chaque question qu'elle vous pose, avec votre réponse, se note dans
`docs/Registre-pour-le-gabarit.md`, créé vide avec le cours. Le gabarit en
tire ensuite son prochain prompt de lancement, par un prompt de report que
Claude écrit dans `docs/prompts/` et remet lui-même à une session ouverte sur
le gabarit, liée à la sienne ou créée pour l'occasion. Vous ne le collez que
si l'outil ne permet pas de le remettre. La session du cours ne modifie jamais
le gabarit.

`docs/prompts/01-Prompt-de-reprise.md`, créé à remplir avec le cours, permet de
quitter une session qui s'alourdit pour une nouvelle, sans perdre le fil :
Claude le remplit dès l'amorçage et le tient à jour, et la nouvelle session
reprend le travail à partir de lui.

## 2 bis. Secrets et publication

- `outils/elevenlabs.json` (clé ElevenLabs et voix) et `deploiement/config.json`
  (accès à l'hébergement) ont été **recopiés tels quels depuis le template**,
  s'ils y étaient et si le dossier ne les avait pas déjà : un secret déjà
  présent est gardé, jamais remplacé. Ils restent locaux, ignorés par Git, et
  ne s'ouvrent pas.
- `deploiement/destination.json` dit **où ce cours se publie** : identifiant
  `%s`, répertoire distant à vérifier avant le premier envoi. Le déployeur
  refuse d'écrire dans le dossier d'un autre cours.

```
python3 deploiement/deployer.py --essai   # ce qui partirait, garde-fou compris
```

## 2 ter. Audio

Toutes les pistes se génèrent en **Eleven v4**, avec l'accent retenu par
l'auteur. Écoutez **un témoin** avant toute série :

```
python3 outils/generer_audio.py --temoin --limite 1
```

## 3. Le contenu de démonstration a été retiré

Les capsules audio, les schémas, les polycopiés, le QCM, les flashcards et le
glossaire du cours de démonstration **ne sont pas dans ce dossier** : ils
parlaient d'autre chose que de votre sujet. À leur place, des squelettes qui
montrent la forme attendue.

Pour les revoir, le cours de démonstration reste intact dans le template. Et si
vous vouliez les garder, `nouveau_cours.py --avec-demo` les conserve.

## 4. Écrivez les chapitres

Les squelettes sont dans `site/chapitres/`. Le chapitre vitrine du template est
conservé sous `site/chapitres/_modele.html` : c'est le seul endroit où les sept
composants sont appelés pour de vrai, avec le motif bilingue. Copiez depuis là.

## 5. Vérifiez souvent

```
python3 demarrer.py                  # le site, sans cache
python3 outils/verifier_i18n.py      # bilingue cohérent
python3 outils/verifier_contraste.py # palettes lisibles en clair et en sombre
python3 outils/verifier_liens.py     # liens et renvois « Pour approfondir »
```

## Repères

- Titre : %s
- Identifiant : `%s`
- Auteur : %s
- Palette : `%s`
- Langues : %s
- Chapitres déclarés : %d
- Dossier : `%s`
""" % (texte(c["titre"], racine(c)), c["slug"], texte(c["titre"], racine(c)), c["slug"], c["auteur"], c["palette"],
       " et ".join(c["langues"]), len(c["chapitres"]), sortie)


if __name__ == "__main__":
    sys.exit(main())
