#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Réécrit, dans les pages, les fragments tirés du référentiel du cours (outils/referentiel.py).

    python3 outils/generer_fragments.py           # réécrit les fragments qui ont changé
    python3 outils/generer_fragments.py --essai   # dit ce qui n'est plus à jour, sans rien écrire ; code 1 alors

Une page marque un fragment ainsi :
    <!-- FRAGMENT:nom -->…<!-- /FRAGMENT:nom -->
Entre les deux marqueurs, on ne touche à rien à la main : tout est réécrit ici. Un même fragment peut figurer dans
plusieurs pages, et plusieurs fois dans une page.

La langue : celle du bloc data-tr qui entoure le marqueur (un fragment dans <span data-tr="en"> s'écrit en anglais) ;
sinon celle de la page (data-langues, une page du site miroir ou d'un cours monolingue) ; sinon, sur une page en
blocs data-tr, les deux, dans leurs blocs, une seule fois si elles se confondent (« 3 », « 30 min »). Les nombres
s'écrivent à la française (12 000 ; 99,9 %) ou à l'anglaise (12,000 ; 99.9%).

Fragments connus :
  nb-chapitres          le nombre de chapitres                ← site/assets/js/course-data.js
  nb-chapitres-lettres  le même, en lettres (« trois »)       ← course-data.js
  duree-N               la durée de lecture du chapitre N     ← referentiel.DUREES (« 30 min », « 1 h 20 »)
  duree-totale          la somme des durées des chapitres     ← referentiel.DUREES
  val-<clé>             un chiffre ou un nom du cas           ← referentiel.VALEURS
  val-<clé>-lettres     ce chiffre, en lettres (« trois »)    ← referentiel.VALEURS (un entier de 0 à 99)
  <nom>                 un fragment composé                   ← referentiel.FRAGMENTS
  podcasts              la liste des épisodes de podcasts.html ← outils/podcasts.py (module 03)
  podcasts-etat         la ligne d'état de son en-tête         ← outils/podcasts.py
  podcasts-mention      la mention des voix générées par IA    ← outils/podcasts.py
  podcast-N             l'encadré qui mène à l'épisode N       ← outils/podcasts.py
  livret-couverture     la couverture du polycopié publié      ← outils/polycopie/page.py (module 02)
  livret-fiche          son titre, son auteur, son téléchargement ← outils/polycopie/page.py
  livret-auteur         la présentation de l'auteur            ← outils/livret.py
  accueil-pastille      la pastille du bandeau, par filière    ← outils/seances.py (FILIERES), course-data.js
  accueil-boutons       les boutons du bandeau de l'accueil    ← outils/accueil.py (BOUTONS), course-data.js,
                                                                 et outils/seances.py (FILIERES)
  cartes-chapitres      les cartes des chapitres de l'accueil  ← course-data.js, sous-titres, DUREES
  cartes-ressources     les cartes des ressources du sommaire  ← course-data.js (COURSE.resources)
  programme             le programme, séance par séance         ← outils/seances.py (via outils/programme.py)
  echeances             les échéances et la notation            ← outils/seances.py (via outils/programme.py)
  duree-cours           la durée du cours en jours (« 2 jours ») ← outils/seances.py
  nb-seances(-lettres)  le nombre de séances (« 4 », « quatre ») ← outils/seances.py

La liste des épisodes rend elle-même ses deux langues sur une page en blocs data-tr : chaque section n'y paraît qu'une
fois, et l'ancre episode-N que visent les encadrés reste unique. Les chemins (médias, page Podcasts) se calculent
d'après la place de la page.

Un fragment inconnu, ou dont la valeur manque, est signalé ; sa place reçoit « … » et --essai échoue. Les contrôles
de referentiel.verifier() passent avant toute écriture. Repris, en générique, du cours d'architecture logicielle.
"""
import argparse
import glob
import html
import importlib.util
import io
import os
import re
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(RACINE, "site")
sys.path.insert(0, os.path.join(RACINE, "outils"))

for flux in (sys.stdout, sys.stderr):
    try:
        flux.reconfigure(encoding="utf-8")
    except Exception:
        pass

MARQUEUR = re.compile(r"(<!-- FRAGMENT:(?P<nom>[a-z0-9-]+) -->)(?P<corps>.*?)(<!-- /FRAGMENT:(?P=nom) -->)", re.S)
JETON = re.compile(r"<!--.*?-->|<script\b.*?</script>|<style\b.*?</style>|<(/?)([a-zA-Z][a-zA-Z0-9]*)\b([^>]*?)(/?)>",
                   re.S | re.I)
VIDES = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
BLOCS = re.compile(r"<(?:p|div|ul|ol|li|table|section|figure|h[1-6]|dl|blockquote|pre|nav)\b", re.I)
# Les fragments qui rendent eux-mêmes leurs deux langues, sur une page en blocs data-tr.
DEUX_LANGUES = re.compile(r"podcasts$")
INSECABLE = " "
MANQUE = "…"
_UNITES = ["zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit", "neuf", "dix", "onze", "douze",
           "treize", "quatorze", "quinze", "seize"]
_DIZAINES = {2: "vingt", 3: "trente", 4: "quarante", 5: "cinquante", 6: "soixante"}
_UNITS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve",
          "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
_TENS = {2: "twenty", 3: "thirty", 4: "forty", 5: "fifty", 6: "sixty", 7: "seventy", 8: "eighty", 9: "ninety"}


class Manque(Exception):
    """Un fragment inconnu, ou dont la valeur manque au référentiel."""


def charger_referentiel():
    spec = importlib.util.spec_from_file_location("referentiel", os.path.join(RACINE, "outils", "referentiel.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def charger_podcasts():
    """outils/podcasts.py (module 03), ou None pour un cours sans série de podcasts."""
    chemin = os.path.join(RACINE, "outils", "podcasts.py")
    if not os.path.isfile(chemin):
        return None
    spec = importlib.util.spec_from_file_location("podcasts", chemin)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def charger_livret():
    """outils/polycopie/page.py (module 02 : la page du polycopié), ou None pour un cours sans polycopié."""
    if not os.path.isfile(os.path.join(RACINE, "outils", "polycopie", "page.py")):
        return None
    return importlib.import_module("polycopie.page")


def charger_accueil():
    """outils/accueil.py (les boutons et les cartes de la page d'accueil), ou None pour un cours qui ne l'a pas."""
    if not os.path.isfile(os.path.join(RACINE, "outils", "accueil.py")):
        return None
    spec = importlib.util.spec_from_file_location("accueil", os.path.join(RACINE, "outils", "accueil.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def charger_programme():
    """outils/programme.py (le programme et les échéances, d'après outils/seances.py), ou None sans bloc école."""
    if not all(os.path.isfile(os.path.join(RACINE, "outils", f)) for f in ("programme.py", "seances.py")):
        return None
    spec = importlib.util.spec_from_file_location("programme", os.path.join(RACINE, "outils", "programme.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def chapitres():
    """Les numéros des chapitres, dans l'ordre de site/assets/js/course-data.js."""
    src = io.open(os.path.join(SITE, "assets", "js", "course-data.js"), encoding="utf-8").read()
    bloc = src.split("chapters", 1)[1].split("]", 1)[0]
    return re.findall(r"num:\s*['\"]([^'\"]+)['\"]", bloc)


def en_lettres(n, langue):
    """0 à 99 en toutes lettres : 45 → « quarante-cinq » / « forty-five ». L'arabe garde le chiffre (décision de
    l'auteur du 21 novembre 2026) : son nom de nombre s'accorde avec ce qu'il compte, que le fragment ignore."""
    if langue == "ar":
        return str(n)
    if langue == "en":
        if n < 20:
            return _UNITS[n]
        d, u = divmod(n, 10)
        return _TENS[d] + ("-" + _UNITS[u] if u else "")
    if n < 17:
        return _UNITES[n]
    if n < 20:
        return "dix-" + _UNITES[n - 10]
    d, u = divmod(n, 10)
    if d in (7, 9):
        base, reste = ("soixante" if d == 7 else "quatre-vingt"), 10 + u
        return base + (" et " if reste == 11 and d == 7 else "-") + en_lettres(reste, langue)
    base = "quatre-vingt" if d == 8 else _DIZAINES[d]
    if u == 0:
        return base + ("s" if d == 8 else "")
    return base + (" et " if u == 1 and d != 8 else "-") + _UNITES[u]


def nombre(x, langue):
    """12000 → « 12 000 » (insécable) / « 12,000 » ; 99.9 → « 99,9 » / « 99.9 »."""
    if isinstance(x, float) and x.is_integer():
        x = int(x)
    txt = "{:,}".format(x) if isinstance(x, int) else ("{:,.10f}".format(x).rstrip("0").rstrip("."))
    if langue == "en":
        return txt
    return txt.replace(",", "\x00").replace(".", ",").replace("\x00", INSECABLE)


def duree(minutes, langue):
    """30 → « 30 min » ; 80 → « 1 h 20 » ; 120 → « 2 h ». L'espace entre le nombre et l'unité, et avant les
    minutes, est insécable : un en-tête de chapitre étroit coupait « 7 / min ». L'arabe abrège ses unités (د pour
    دقيقة, س pour ساعة), en chiffres occidentaux : l'abréviation évite d'accorder le nom avec le nombre."""
    if langue == "ar":
        if minutes < 60:
            return "%d%sد" % (minutes, INSECABLE)
        h, m = divmod(minutes, 60)
        return "%d%sس" % (h, INSECABLE) + ("%s%02d%sد" % (INSECABLE, m, INSECABLE) if m else "")
    if minutes < 60:
        return "%d%smin" % (minutes, INSECABLE)
    h, m = divmod(minutes, 60)
    return "%d%sh" % (h, INSECABLE) + ("%s%02d" % (INSECABLE, m) if m else "")


def valeur(v, langue):
    """Une valeur de referentiel.VALEURS, écrite dans la langue."""
    if isinstance(v, dict):
        return html.escape(str(v.get(langue, v.get("fr", ""))))
    if isinstance(v, tuple):
        n, unite = v
        if langue == "en":
            return nombre(n, langue) + ("" if unite == "%" else " ") + html.escape(unite)
        return nombre(n, langue) + INSECABLE + html.escape(unite)
    if isinstance(v, (int, float)):
        return nombre(v, langue)
    return html.escape(str(v))


def rendre(nom, langue, ref, nums, page="", serie=None, livret=None, accueil=None, programme=None):
    """Le contenu du fragment nom, dans une langue, pour la page page (depuis la racine du site) ; Manque s'il est
    inconnu ou incomplet. serie : outils/podcasts.py ; livret : outils/polycopie/page.py ; accueil : outils/accueil.py,
    s'ils existent."""
    durees = getattr(ref, "DUREES", {}) or {}
    if accueil is not None and accueil.FRAGMENT.match(nom):
        return accueil.rendre(nom, langue, page, durees=durees, duree=duree)
    if programme is not None and programme.FRAGMENT.match(nom):
        try:
            return programme.rendre(nom, langue, page, en_lettres=en_lettres)
        except KeyError as e:
            raise Manque(e.args[0] if e.args else "programme incomplet")
    if livret is not None and livret.FRAGMENT.match(nom):
        return livret.rendre(nom, langue, page)
    if serie is not None and serie.FRAGMENT.match(nom):
        try:
            return serie.rendre(nom, langue, page)
        except KeyError as e:
            raise Manque(e.args[0] if e.args else "épisode inconnu")
    if nom == "nb-chapitres":
        return str(len(nums))
    if nom == "nb-chapitres-lettres":
        return en_lettres(len(nums), langue) if len(nums) < 100 else str(len(nums))
    if nom == "duree-totale":
        manquants = [n for n in nums if n not in durees]
        if manquants:
            raise Manque("DUREES sans le(s) chapitre(s) %s" % ", ".join(manquants))
        return duree(sum(durees[n] for n in nums), langue)
    if nom.startswith("duree-"):
        n = nom[len("duree-"):]
        if n not in durees:
            raise Manque("DUREES[%r] manque" % n)
        return duree(durees[n], langue)
    if nom.startswith("val-"):
        cle = nom[len("val-"):]
        valeurs = getattr(ref, "VALEURS", {}) or {}
        base = cle[:-len("-lettres")] if cle.endswith("-lettres") else None
        if cle not in valeurs and base in valeurs:
            # Un chiffre que la phrase écrit en lettres (« trois fois plus ») vient de la même valeur que ses emplois en
            # chiffres (« ×3 ») : deux valeurs pour un même chiffre, et la première retouche n'en change qu'une.
            n = valeurs[base]
            if isinstance(n, bool) or not isinstance(n, int) or not 0 <= n < 100:
                raise Manque("VALEURS[%r] = %r ne s'écrit pas en lettres (un entier de 0 à 99)" % (base, n))
            return en_lettres(n, langue)
        if cle not in valeurs:
            raise Manque("VALEURS[%r] manque" % cle)
        return valeur(valeurs[cle], langue)
    fabriques = getattr(ref, "FRAGMENTS", {}) or {}
    if nom in fabriques:
        return fabriques[nom](langue)
    raise Manque("fragment inconnu")


def langues_de_page(t):
    m = re.search(r'<html\b[^>]*\bdata-langues="([^"]*)"', t)
    return m.group(1).split() if m else ["fr", "en"]


def contextes(t):
    """{position d'un marqueur ouvrant : langue du bloc data-tr qui l'entoure, ou None}."""
    pile, out = [], {}
    for m in JETON.finditer(t):
        j = m.group(0)
        if j.startswith("<!--"):
            if j.startswith("<!-- FRAGMENT:"):
                out[m.start()] = next((lg for _tag, lg in reversed(pile) if lg), None)
            continue
        if j.lower().startswith(("<script", "<style")):
            continue
        ferme, tag, attrs, auto = m.group(1), (m.group(2) or "").lower(), m.group(3) or "", m.group(4)
        if ferme:
            while pile:
                haut, _lg = pile.pop()
                if haut == tag:
                    break
        elif tag not in VIDES and not auto:
            lg = re.search(r'\sdata-tr="(fr|en)"', attrs)
            pile.append((tag, lg.group(1) if lg else None))
    return out


def regenerer(t, ref, nums, manques, rel, serie=None, livret=None, accueil=None, programme=None):
    """Le texte de la page, fragments réécrits ; les manques s'ajoutent à la liste."""
    langues, ctx = langues_de_page(t), contextes(t)

    def un(nom, langue):
        try:
            return rendre(nom, langue, ref, nums, rel, serie, livret, accueil, programme)
        except Manque as e:
            manques.append("%s : %s (%s)" % (rel, nom, e))
            return MANQUE

    def remplacer(m):
        nom, lg = m.group("nom"), ctx.get(m.start())
        if lg or len(langues) == 1:
            corps = un(nom, lg or langues[0])
        elif DEUX_LANGUES.match(nom):
            corps = un(nom, "fr+en")
        else:
            fr, en = un(nom, "fr"), un(nom, "en")
            if fr == en:
                corps = fr
            else:
                balise = "div" if BLOCS.search(fr + en) else "span"
                corps = '<%s data-tr="fr">%s</%s><%s data-tr="en">%s</%s>' % (balise, fr, balise, balise, en, balise)
        return m.group(1) + corps + m.group(4)

    return MARQUEUR.sub(remplacer, t)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--essai", action="store_true", help="dit ce qui n'est plus à jour, sans rien écrire")
    args = ap.parse_args()
    ref, serie, livret, accueil = charger_referentiel(), charger_podcasts(), charger_livret(), charger_accueil()
    programme = charger_programme()
    ecarts = ["outils/referentiel.py : " + e for e in (ref.verifier() if hasattr(ref, "verifier") else [])]
    ecarts += ["outils/podcasts.py : " + e for e in (serie.controler() if serie is not None else [])]
    if programme is not None:
        ecarts += ["outils/seances.py : " + e for e in programme._module("seances").verifier()]
    if ecarts:
        print("Sources incohérentes, rien n'est écrit :")
        for e in ecarts:
            print("  ✗", e)
        return 1
    nums = chapitres()
    a_jour, changees, manques, n = 0, [], [], 0
    for chemin in sorted(glob.glob(os.path.join(SITE, "**", "*.html"), recursive=True)):
        t = io.open(chemin, encoding="utf-8", newline="").read()
        if "<!-- FRAGMENT:" not in t:
            continue
        rel = os.path.relpath(chemin, SITE).replace("\\", "/")
        n += len(MARQUEUR.findall(t))
        # Les fragments s'écrivent en fins de ligne Unix ; sous Windows (core.autocrlf), la page est extraite en
        # CRLF. Comparé tel quel, un fragment de plusieurs lignes ne semblait jamais à jour (--essai échouait sur
        # ce poste seulement), et l'écrire mêlait les deux fins de ligne dans la page. On compare en LF, et la page
        # garde les siennes.
        crlf = "\r\n" in t
        if crlf:
            t = t.replace("\r\n", "\n")
        neuf = regenerer(t, ref, nums, manques, rel, serie, livret, accueil, programme)
        if neuf == t:
            a_jour += 1
            continue
        changees.append(rel)
        if not args.essai:
            with io.open(chemin, "w", encoding="utf-8", newline="") as f:
                f.write(neuf.replace("\n", "\r\n") if crlf else neuf)
    for rel in changees:
        print("  %s : %s" % (rel, "à mettre à jour" if args.essai else "fragments réécrits"))
    for m in manques:
        print("  ✗", m)
    print("%d fragment(s) dans %d page(s) : %d à jour, %d %s%s." % (
        n, a_jour + len(changees), a_jour, len(changees), "à mettre à jour" if args.essai else "réécrite(s)",
        " ; %d manque(s)" % len(manques) if manques else ""))
    return 1 if manques or (args.essai and changees) else 0


if __name__ == "__main__":
    sys.exit(main())
