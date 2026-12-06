#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Relit les constats d'une lecture adverse avant qu'ils aillent à l'auteur (prompts/04_relecture_pedagogique.md).

    python3 outils/verifier_constats.py constats/                         # chaque *.jsonl du dossier
    python3 outils/verifier_constats.py constats/constats-chapitre-1.jsonl

Chaque ligne d'un fichier de constats est un objet JSON dont tous les champs sont remplis : fichier, ancre, passe
(expert ou debutant), type (erreur, imprecision, incoherence, clarte, definition, pedagogie, style, renvoi), gravite
(bloquant, a_corriger, suggestion), citation (de 8 à 30 mots), constat, proposition, source.

La citation se cherche dans le fichier qu'elle cite, ramené à ce que lit l'apprenant : sans commentaires ni balises,
entités et échappements résolus, sans espaces, casse et apostrophes unifiées. Un constat dont la citation ne s'y
trouve pas a été mal recopié ou inventé : il est refusé, car l'auteur ne doit pas trancher sur un passage qui
n'existe pas. Une ancre absente du fichier est seulement signalée.

Les fichiers que le .rgignore cache (les secrets, les banques privées d'une épreuve) ne s'ouvrent jamais : un constat
qui en cite un est refusé sans que le fichier soit lu (CLAUDE.md, § 2, « Les secrets »). Les noms des secrets communs
sont refusés même quand le .rgignore les oublie. La casse n'y change rien (Windows ouvrirait « Docs/Acces.json »), ni
une lettre de lecteur (« C:docs/acces.json »), ni un lien symbolique : c'est le fichier réel qui se contrôle. Un
fichier de constats se termine par .jsonl ; un autre nom n'est pas ouvert.

Code 1 si un constat est refusé. Le bilan donne les constats par gravité et par passe.
"""
import argparse
import fnmatch
import glob
import html
import io
import json
import os
import re
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHAMPS = ("fichier", "ancre", "passe", "type", "gravite", "citation", "constat", "proposition", "source")
VALEURS = {
    "passe": ("expert", "debutant"),
    "type": ("erreur", "imprecision", "incoherence", "clarte", "definition", "pedagogie", "style", "renvoi"),
    "gravite": ("bloquant", "a_corriger", "suggestion"),
}
MOTS_MIN, MOTS_MAX = 8, 30
SECRETS = {"elevenlabs.json", "config.json", "acces.json", "acces-zones.json", "known_hosts"}
MOT = re.compile(r"\w+(?:['’-]\w+)*")
APOSTROPHES = str.maketrans({"’": "'", "‘": "'", "ʼ": "'", "“": '"', "”": '"', "…": "..."})

for flux in (sys.stdout, sys.stderr):
    try:
        flux.reconfigure(encoding="utf-8")
    except Exception:
        pass


def motifs_caches():
    """Les motifs du .rgignore de la racine, dans l'ordre."""
    chemin = os.path.join(RACINE, ".rgignore")
    if not os.path.isfile(chemin):
        return []
    with io.open(chemin, encoding="utf-8-sig") as fh:
        return [l.strip() for l in fh if l.strip() and not l.strip().startswith("#")]


def _regex(motif):
    """Un motif à barre oblique (« outils/*.config.json », « **/elevenlabs.json ») en expression régulière."""
    i, out = 0, ""
    while i < len(motif):
        if motif.startswith("**/", i):
            out, i = out + "(?:.*/)?", i + 3
        elif motif.startswith("**", i):
            out, i = out + ".*", i + 2
        elif motif[i] == "*":
            out, i = out + "[^/]*", i + 1
        elif motif[i] == "?":
            out, i = out + "[^/]", i + 1
        else:
            out, i = out + re.escape(motif[i]), i + 1
    return re.compile(out + r"\Z")


def cache(rel, motifs):
    """Le .rgignore cache-t-il ce chemin (relatif à la racine, barres obliques) ? Les motifs suivent la forme du
    .gitignore : sans barre, un nom à toute profondeur ; avec une barre, un chemin depuis la racine ; une barre finale,
    un dossier et tout ce qu'il contient ; « ! » réinclut. Un nom de secret commun est toujours caché. La casse ne
    compte pas : Windows confond deux noms qui ne diffèrent que par elle, et ouvrirait le fichier que le motif cache."""
    parties = rel.casefold().split("/")
    nom = parties[-1]
    if nom in SECRETS or nom.endswith(".config.json"):
        return True
    prefixes = ["/".join(parties[:k]) for k in range(1, len(parties) + 1)]
    resultat = False
    for brut in (m.casefold() for m in motifs):
        inverse = brut.startswith("!")
        motif = brut[1:] if inverse else brut
        dossier = motif.endswith("/")
        motif = motif.strip("/")
        if not motif:
            continue
        if "/" in motif:
            rx = _regex(motif)
            touche = any(rx.match(c) for c in (prefixes[:-1] if dossier else prefixes))
        else:
            touche = any(fnmatch.fnmatchcase(n, motif) for n in (parties[:-1] if dossier else parties))
        if touche:
            resultat = not inverse
    return resultat


def plat(texte):
    """Ce que lit l'apprenant, réduit pour la comparaison : sans commentaires ni balises, entités HTML et échappements
    JavaScript résolus, sans gras Markdown ni espaces (insécables comprises), apostrophes et casse unifiées. Ôter les
    espaces plutôt que les réduire rend la recherche insensible aux balises qui coupaient une phrase."""
    t = re.sub(r"<!--.*?-->", "", texte, flags=re.S)
    t = re.sub(r"<[^<>]+>", "", t)
    t = re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m.group(1), 16)), t)
    t = re.sub(r"\\([\"'`\\/])", r"\1", t).replace("\\n", " ")
    t = html.unescape(t).replace("**", "").replace("`", "").replace("\u00ad", "")
    t = t.translate(APOSTROPHES)
    return re.sub(r"[\s\u00a0\u202f\u2007\u2009\u200b\u2060]+", "", t).casefold()


def fichiers_de_constats(chemins, motifs):
    """Les fichiers de constats à lire, et les chemins refusés sans être ouverts : un nom qui ne finit pas par .jsonl
    (un secret passé par erreur), ou un fichier du dépôt que le .rgignore cache."""
    out, refuses = [], []
    for c in chemins:
        trouves = sorted(glob.glob(os.path.join(c, "**", "*.jsonl"), recursive=True)) if os.path.isdir(c) else [c]
        for f in trouves:
            if not f.lower().endswith(".jsonl"):
                refuses.append(f)
                continue
            try:
                rel = os.path.relpath(os.path.realpath(f), os.path.realpath(RACINE)).replace(os.sep, "/")
            except ValueError:                                 # un autre lecteur : hors du dépôt
                rel = "../"
            if rel.split("/")[0] != ".." and cache(rel, motifs):
                refuses.append(f)
            else:
                out.append(f)
    return out, refuses


def relire(chemin, motifs, textes, bilan):
    """Les défauts des constats d'un fichier (et le bilan, mis à jour au passage)."""
    defauts = []
    try:
        with io.open(chemin, encoding="utf-8-sig") as fh:
            lignes = fh.read().splitlines()
    except (OSError, UnicodeDecodeError) as e:
        return ["%s : illisible (%s)" % (chemin, e)]
    for n, ligne in enumerate(lignes, 1):
        if not ligne.strip():
            continue
        ou = "%s:%d" % (chemin, n)
        bilan["lus"] += 1
        try:
            c = json.loads(ligne)
        except ValueError as e:
            defauts.append("%s : pas un objet JSON (%s)" % (ou, e))
            continue
        if not isinstance(c, dict):
            defauts.append("%s : pas un objet JSON" % ou)
            continue
        vides = [k for k in CHAMPS if not isinstance(c.get(k), str) or not c[k].strip()]
        if vides:
            defauts.append("%s : champ(s) absent(s) ou vide(s) : %s" % (ou, ", ".join(vides)))
            continue
        horsliste = ["%s = %r (permis : %s)" % (k, c[k], ", ".join(v)) for k, v in VALEURS.items() if c[k] not in v]
        if horsliste:
            defauts.append("%s : %s" % (ou, " ; ".join(horsliste)))
            continue
        mots = len(MOT.findall(c["citation"]))
        if not MOTS_MIN <= mots <= MOTS_MAX:
            defauts.append("%s : citation de %d mot(s), %d à %d attendus" % (ou, mots, MOTS_MIN, MOTS_MAX))
            continue
        rel = c["fichier"].replace("\\", "/")
        while rel.startswith("./"):
            rel = rel[2:]
        # Une lettre de lecteur sans barre (« C:docs/acces.json ») n'est pas absolue pour Python, mais os.path.join la
        # rattache à la racine du dépôt sous Windows : elle passerait le contrôle qui suit.
        if os.path.isabs(rel) or os.path.splitdrive(rel)[0] or rel.startswith("/") or ".." in rel.split("/"):
            defauts.append("%s : %r n'est pas un chemin depuis la racine du dépôt" % (ou, c["fichier"]))
            continue
        if cache(rel, motifs):
            defauts.append("%s : %s est caché par le .rgignore (secret ou banque privée) ; il n'est pas ouvert" % (ou, rel))
            continue
        absolu = os.path.join(RACINE, *rel.split("/"))
        if not os.path.isfile(absolu):
            defauts.append("%s : %s n'existe pas" % (ou, rel))
            continue
        # Un lien symbolique porte un nom permis et mène où il veut : c'est le fichier réel qui ne doit pas être caché.
        try:
            reel = os.path.relpath(os.path.realpath(absolu), os.path.realpath(RACINE)).replace(os.sep, "/")
        except ValueError:                                     # un autre lecteur, sous Windows
            reel = "../"
        if reel.split("/")[0] == ".." or cache(reel, motifs):
            defauts.append("%s : %s mène à un fichier caché ou hors du dépôt ; il n'est pas ouvert" % (ou, rel))
            continue
        if rel not in textes:
            with io.open(absolu, encoding="utf-8", errors="replace") as fh:
                brut = fh.read()
            textes[rel] = (brut, plat(brut))
        brut, lu = textes[rel]
        if plat(c["citation"]) not in lu:
            defauts.append("%s : citation introuvable dans %s : « %s »" % (ou, rel, c["citation"][:120]))
            continue
        if c["ancre"] not in brut:
            bilan["ancres"].append("%s : ancre « %s » absente de %s" % (ou, c["ancre"], rel))
        bilan["gravite"][c["gravite"]] = bilan["gravite"].get(c["gravite"], 0) + 1
        bilan["passe"][c["passe"]] = bilan["passe"].get(c["passe"], 0) + 1
    return defauts


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("chemins", nargs="+", help="des fichiers de constats (.jsonl) ou les dossiers qui les rangent")
    args = ap.parse_args()
    motifs, textes = motifs_caches(), {}
    fichiers, refuses = fichiers_de_constats(args.chemins, motifs)
    defauts = ["%s : pas un fichier de constats (.jsonl), ou caché par le .rgignore ; il n'est pas ouvert" % f
               for f in refuses]
    if not fichiers:
        for d in defauts:
            print("✗ " + d)
        print("Aucun fichier de constats (.jsonl) dans : %s" % ", ".join(args.chemins))
        return 1
    bilan = {"lus": 0, "gravite": {}, "passe": {}, "ancres": []}
    for f in fichiers:
        defauts += relire(f, motifs, textes, bilan)
    for d in defauts:
        print("✗ " + d)
    for a in bilan["ancres"]:
        print("? " + a)
    par = lambda cle, ordre: ", ".join("%s %d" % (k, bilan[cle].get(k, 0)) for k in ordre)
    print("%d constat(s) lus dans %d fichier(s), %d refusé(s)%s. Acceptés par gravité : %s. Par passe : %s.%s"
          % (bilan["lus"], len(fichiers), len(defauts) - len(refuses),
             ", %d fichier(s) non ouvert(s)" % len(refuses) if refuses else "",
             par("gravite", VALEURS["gravite"]), par("passe", VALEURS["passe"]),
             " %d ancre(s) à vérifier." % len(bilan["ancres"]) if bilan["ancres"] else ""))
    return 1 if defauts else 0


if __name__ == "__main__":
    sys.exit(main())
