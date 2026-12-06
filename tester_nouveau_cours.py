#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Teste les fichiers locaux d'un cours face à nouveau_cours.py, sans jamais créer de cours.

    python3 tester_nouveau_cours.py

Aucun vrai secret n'est lu, copié ni affiché : un faux gabarit et un faux cours, dans
un dossier temporaire, portent des secrets factices, et le module ne voit que ce faux
gabarit (RACINE remplacée le temps des cas). Seuls se lisent dans le vrai gabarit
CLAUDE.md, cours.exemple.json, l'accueil de la démonstration et outils/seances.py, qui
n'ont rien de secret. Chaque cas rejoue une situation réelle :
un secret que l'auteur a déposé dans le dossier du cours avant --ecraser (cours de
décembre 2026, dont le deploiement/config.json avait été remplacé par celui du
gabarit), un secret absent du cours, l'essai à blanc, les fichiers locaux gardés par
--ecraser, un bloc désactivé après coup, le registre pour le gabarit, le prompt de
reprise, les règles que le contrat de travail d'un cours reçoit du gabarit et les
numéros de ses sections, les commentaires de l'accueil d'un cours créé, la charge d'un jour et le polycopié par
défaut (décisions de l'auteur du 6 décembre 2026).

Code de sortie 1 au premier écart : à lancer après toute modification des secrets,
des fichiers locaux, du registre, du prompt de reprise ou de l'accueil dans
nouveau_cours.py, de CLAUDE.md, de cours.exemple.json et de outils/seances.py.
"""
import fnmatch
import hashlib
import io
import json
import os
import re
import shutil
import sys
import tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True          # aucun __pycache__ laissé dans le gabarit
sys.path.insert(0, ICI)
import nouveau_cours as N  # noqa: E402
sys.path.insert(0, os.path.join(ICI, "outils"))
import verifier_tirets as V  # noqa: E402

for flux in (sys.stdout, sys.stderr):
    try:
        flux.reconfigure(encoding="utf-8")
    except Exception:
        pass

ECARTS = []
GITIGNORE = "**/elevenlabs.json\noutils/elevenlabs.json\ndeploiement/config.json\n*.config.json\n"


def verifier(nom, condition, detail=""):
    print("  %s %s" % ("✓" if condition else "✗", nom))
    if not condition:
        ECARTS.append(nom)
        if detail:
            print("      " + str(detail).strip().replace("\n", "\n      "))


def ecrire(base, rel, contenu):
    chemin = os.path.join(base, *rel.split("/"))
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, "wb") as f:
        f.write(contenu.encode("utf-8"))


def lire(base, rel):
    chemin = os.path.join(base, *rel.split("/"))
    return open(chemin, "rb").read().decode("utf-8") if os.path.isfile(chemin) else None


def empreinte(dossier):
    """L'état d'un dossier : chaque fichier, avec l'empreinte de son contenu."""
    etat = {}
    for d, _sous, fichiers in os.walk(dossier):
        for n in fichiers:
            p = os.path.join(d, n)
            etat[os.path.relpath(p, dossier)] = hashlib.sha256(open(p, "rb").read()).hexdigest()
    return etat


class Banc(object):
    """Un faux gabarit (ses deux secrets communs, factices) et un faux cours, le temps d'un cas."""

    def __init__(self):
        self.dossier = tempfile.mkdtemp(prefix="tester-nouveau-cours-")
        self.gabarit = os.path.join(self.dossier, "gabarit")
        self.cours = os.path.join(self.dossier, "cours")
        ecrire(self.gabarit, ".gitignore", GITIGNORE)
        ecrire(self.gabarit, "outils/elevenlabs.json", "SECRET FACTICE DU GABARIT : voix")
        ecrire(self.gabarit, "deploiement/config.json", "SECRET FACTICE DU GABARIT : hébergement")
        ecrire(self.gabarit, "deploiement/deployer.py", "# le déployeur du gabarit\n")
        ecrire(self.gabarit, "docs/GUIDE.md", "# le guide du gabarit\n")
        ecrire(self.cours, ".gitignore", GITIGNORE)
        self.sauve = N.RACINE
        N.RACINE = self.gabarit

    def nettoyer(self):
        N.RACINE = self.sauve
        shutil.rmtree(self.dossier, ignore_errors=True)


def cas_secrets():
    print("\nLes secrets communs")
    banc = Banc()
    try:
        ecrire(banc.cours, "deploiement/config.json", "SECRET FACTICE DU COURS : son hébergement")
        bilan = dict(N.copier_secrets(banc.cours, {"blocs": {}}))
        verifier("un secret déjà dans le cours est gardé, sans être remplacé",
                 lire(banc.cours, "deploiement/config.json") == "SECRET FACTICE DU COURS : son hébergement",
                 lire(banc.cours, "deploiement/config.json"))
        verifier("le bilan le dit : « déjà dans le cours : gardé tel quel, non remplacé »",
                 bilan.get("deploiement/config.json", "").startswith("déjà dans le cours : gardé tel quel, non remplacé"),
                 bilan)
        verifier("un secret absent du cours est copié depuis le gabarit, octet pour octet",
                 lire(banc.cours, "outils/elevenlabs.json") == "SECRET FACTICE DU GABARIT : voix"
                 and bilan.get("outils/elevenlabs.json", "").startswith("copié en local"), bilan)
        verifier("un secret gardé que le .gitignore exclut : aucune alerte",
                 "ATTENTION" not in bilan.get("deploiement/config.json", ""), bilan)
        verifier("aucun contenu de secret dans le bilan",
                 not any("FACTICE" in quoi for quoi in bilan.values()), bilan)

        bilan = dict(N.copier_secrets(banc.cours, {"blocs": {"deploiement": False}}))
        verifier("bloc désactivé : le secret que le cours a déjà reste gardé, et le bilan le dit",
                 lire(banc.cours, "deploiement/config.json") == "SECRET FACTICE DU COURS : son hébergement"
                 and bilan.get("deploiement/config.json", "").startswith("déjà dans le cours"), bilan)

        ecrire(banc.cours, ".gitignore", "")     # un cours dont le .gitignore n'exclut pas ses secrets
        bilan = dict(N.copier_secrets(banc.cours, {"blocs": {}}))
        verifier("un secret gardé que le .gitignore n'exclut pas : gardé, et le bilan prévient",
                 lire(banc.cours, "deploiement/config.json") == "SECRET FACTICE DU COURS : son hébergement"
                 and "le .gitignore du cours ne l'exclut pas" in bilan.get("deploiement/config.json", ""),
                 bilan)
    finally:
        banc.nettoyer()


def cas_essai():
    print("\nL'essai à blanc")
    banc = Banc()
    try:
        ecrire(banc.cours, "deploiement/config.json", "SECRET FACTICE DU COURS : son hébergement")
        avant = empreinte(banc.cours)
        bilan = dict(N.copier_secrets(banc.cours, {"blocs": {}}, essai=True))
        verifier("l'essai n'écrit rien dans le cours", empreinte(banc.cours) == avant)
        verifier("l'essai dit « serait gardé » pour le secret présent, « serait copié » pour l'absent",
                 bilan.get("deploiement/config.json", "").startswith("déjà dans le cours : serait gardé tel quel")
                 and bilan.get("outils/elevenlabs.json", "").startswith("serait copié"), bilan)
    finally:
        banc.nettoyer()


def cas_ecraser():
    print("\n--ecraser : les fichiers locaux du cours")
    banc = Banc()
    try:
        locaux = {
            "docs/acces.json": "SECRET FACTICE : consultation du site",
            "docs/acces-zones.json": "SECRET FACTICE : zones protégées",
            "docs/Registre-pour-le-gabarit.md": "# Registre pour le gabarit\n\n### Q1 · une question\n",
            "docs/prompts/00-Prompt-de-lancement.md": "# Le prompt de lancement du cours\n",
            "docs/prompts/01-Prompt-de-reprise.md": "# Prompt de reprise\n\n## Où en est le travail\n",
            "docs/prompts/02-Prompt-de-report-au-gabarit.md": "# Un prompt de report au gabarit\n",
            "deploiement/config.json": "SECRET FACTICE DU COURS : son hébergement",
            "deploiement/serveur.config.json": "SECRET FACTICE : une copie de configuration",
            "deploiement/known_hosts": "serveur.test ssh-ed25519 FACTICE",
        }
        for rel, contenu in locaux.items():
            ecrire(banc.cours, rel, contenu)
        ecrire(banc.cours, "docs/ancien.md", "un document que le gabarit ne fournit pas\n")
        gardes = []
        for nom in ("docs", "deploiement"):
            src, dst = os.path.join(banc.gabarit, nom), os.path.join(banc.cours, nom)
            gardes += N.garder_locaux(banc.cours, nom,
                                      lambda src=src, dst=dst: shutil.copytree(src, dst, ignore=N.NE_PAS_COPIER))
        verifier("chaque fichier local revient intact à son chemin",
                 all(lire(banc.cours, rel) == contenu for rel, contenu in locaux.items()),
                 {rel: lire(banc.cours, rel) == contenu for rel, contenu in locaux.items()})
        verifier("tous sont nommés parmi les fichiers gardés", sorted(gardes) == sorted(locaux), gardes)
        verifier("le reste du dossier suit le gabarit (le guide arrive, l'ancien document part)",
                 lire(banc.cours, "docs/GUIDE.md") is not None and lire(banc.cours, "docs/ancien.md") is None)
        verifier("aucun abri .ecraser- ne reste dans le cours",
                 not [n for n in os.listdir(banc.cours) if n.startswith(".ecraser-")], os.listdir(banc.cours))
        bilan = dict(N.copier_secrets(banc.cours, {"blocs": {}}))
        verifier("après --ecraser, le secret du cours n'est pas remplacé par celui du gabarit",
                 lire(banc.cours, "deploiement/config.json") == "SECRET FACTICE DU COURS : son hébergement"
                 and bilan.get("deploiement/config.json", "").startswith("déjà dans le cours"), bilan)
    finally:
        banc.nettoyer()


def cas_bloc_desactive():
    print("\nUn bloc désactivé après coup")
    banc = Banc()
    try:
        ecrire(banc.cours, "deploiement/deployer.py", "# le déployeur\n")
        ecrire(banc.cours, "deploiement/outils/aide.py", "# une aide\n")
        ecrire(banc.cours, "deploiement/config.json", "SECRET FACTICE DU COURS : son hébergement")
        ecrire(banc.cours, "deploiement/known_hosts", "serveur.test ssh-ed25519 FACTICE")
        ecrire(banc.cours, "deploiement/quarantaine/prise.mp3", "FACTICE")
        laisses = ["deploiement/config.json", "deploiement/known_hosts", "deploiement/quarantaine"]
        N.retirer_sauf(banc.cours, "deploiement", laisses)
        verifier("les fichiers locaux restent, intacts",
                 lire(banc.cours, "deploiement/config.json") == "SECRET FACTICE DU COURS : son hébergement"
                 and lire(banc.cours, "deploiement/known_hosts") == "serveur.test ssh-ed25519 FACTICE"
                 and lire(banc.cours, "deploiement/quarantaine/prise.mp3") == "FACTICE")
        verifier("le reste du bloc part, sous-dossiers compris",
                 lire(banc.cours, "deploiement/deployer.py") is None
                 and not os.path.exists(os.path.join(banc.cours, "deploiement", "outils")))
    finally:
        banc.nettoyer()


def cas_registre():
    print("\nLe registre pour le gabarit")
    c = {"titre": {"fr": "Cours d'essai"}, "slug": "cours-essai", "langues": ["fr"]}
    t = N.registre_vide(c)
    verifier("le registre vide porte son titre, le nom du cours et ses trois sections",
             t.startswith("# Registre pour le gabarit\n") and "« Cours d'essai »" in t
             and all(s in t for s in ("## Comment le tenir", "## 1. Les questions posées à l'auteur",
                                      "## 2. Les demandes et précisions de l'auteur",
                                      "## 3. Les points imprécis et les pièges du gabarit relevés en chemin")), t[:400])
    verifier("il ne porte aucune entrée, seulement leur modèle en commentaire",
             "### Q1" in t and t.index("<!--") < t.index("### Q1") < t.index("-->"))
    verifier("ni tiret cadratin ni tiret demi-cadratin entre espaces", "\u2014" not in t and " \u2013 " not in t)
    verifier("son nom est parmi les fichiers locaux : --ecraser le garde, la copie du gabarit l'ignore",
             N.REGISTRE == "docs/Registre-pour-le-gabarit.md"
             and any(fnmatch.fnmatch(N.REGISTRE.split("/")[-1], m) for m in N.LOCAUX))
    contrat = N.contrat_du_cours(c)      # le vrai CLAUDE.md du gabarit, sans secret
    verifier("le CLAUDE.md du cours porte la règle du registre et celle de toute question par l'outil",
             "docs/Registre-pour-le-gabarit.md" in contrat and "validations de phase" in contrat
             and "gabarit:debut" not in contrat)


def cas_prompt_reprise():
    print("\nLe prompt de reprise")
    c = {"titre": {"fr": "Cours d'essai"}, "slug": "cours-essai", "langues": ["fr"]}
    t = N.prompt_reprise_vide(c)
    plat = " ".join(t.split())
    rubriques = ("## Le cours", "## Lire d'abord, par lectures ciblées", "## Où en est le travail",
                 "## Le plan, dans l'ordre", "## Ce que l'auteur doit trancher", "## Les règles propres à ce moment",
                 "## Économiser les jetons", "## La première action")
    verifier("le modèle porte son titre, le nom du cours et ses huit rubriques, dans l'ordre",
             t.startswith("# Prompt de reprise · cours « Cours d'essai »\n") and all(r in t for r in rubriques)
             and [t.index(r) for r in rubriques] == sorted(t.index(r) for r in rubriques), t[:400])
    verifier("il renvoie aux documents de suivi au lieu de les recopier, et ne répète pas CLAUDE.md",
             all(d in t for d in ("TODO.md", "docs/02-Etat-d-avancement.md", "docs/01-Decisions-de-conception.md",
                                  "docs/Registre-pour-le-gabarit.md"))
             and "ce prompt ne le répète pas" in plat and "au lieu de les recopier" in plat, plat[:600])
    verifier("la session qui s'arrête crée la suivante, lui transmet le prompt et le dit à l'auteur",
             "crée elle-même la suivante quand l'outil le permet et le lui transmet" in plat
             and "dit à l'auteur ce qu'elle a transmis" in plat, plat[:600])
    verifier("le gabarit ne se modifie pas depuis le cours : le report passe par un prompt de report",
             "Le gabarit ne se modifie pas d'ici" in plat and "prompt de report (`docs/prompts/`)" in plat)
    verifier("ni tiret cadratin ni tiret demi-cadratin entre espaces, ni numérotation à zéro",
             not V.TIRET.search(t) and not V.ZERO.search(t), [m.group(0) for m in V.ZERO.finditer(t)])
    verifier("son nom est parmi les fichiers locaux : --ecraser le garde, la copie du gabarit l'ignore",
             N.PROMPT_REPRISE == "docs/prompts/01-Prompt-de-reprise.md"
             and any(fnmatch.fnmatch(N.PROMPT_REPRISE.split("/")[-1], m) for m in N.LOCAUX))
    verifier("aucun fichier du gabarit ne porte un nom de prompt du cours (la copie l'ignorerait)",
             not [os.path.join(d, n) for d, _s, f in os.walk(os.path.join(ICI, "docs")) for n in f
                  if fnmatch.fnmatch(n, "[0-9][0-9]-Prompt-de-*.md")])
    banc = Banc()
    try:
        ecrit = N.ecrire_si_absent(banc.cours, N.PROMPT_REPRISE, t)
        verifier("un cours qui n'a pas encore de prompt de reprise reçoit le modèle",
                 ecrit and lire(banc.cours, N.PROMPT_REPRISE) == t)
        rempli = "# Prompt de reprise · cours « Cours d'essai »\n\n## Où en est le travail\n\n- Phase 4 en cours.\n"
        ecrire(banc.cours, N.PROMPT_REPRISE, rempli)
        ecrit = N.ecrire_si_absent(banc.cours, N.PROMPT_REPRISE, t)
        verifier("un prompt de reprise déjà rempli reste tel quel",
                 not ecrit and lire(banc.cours, N.PROMPT_REPRISE) == rempli, lire(banc.cours, N.PROMPT_REPRISE))
    finally:
        banc.nettoyer()


def cas_contrat():
    print("\nLe contrat de travail d'un cours")
    c = {"titre": {"fr": "Cours d'essai"}, "slug": "cours-essai", "langues": ["fr"]}
    contrat = N.contrat_du_cours(c)      # le vrai CLAUDE.md du gabarit, sans secret
    gabarit = io.open(os.path.join(ICI, "CLAUDE.md"), encoding="utf-8").read()
    regles = ("**Le gabarit se modifie dans sa propre session**", "**Le prompt de reprise**",
              "**Les modèles remis aux étudiants sont signés par l'auteur**",
              "**Les pistes qui accompagnent la démarche**", "**Aucune numérotation ne commence à zéro**")
    verifier("il porte les règles du 5 décembre 2026 (session du gabarit, prompt de reprise, signature, pistes,"
             " numérotation)", all(r in contrat for r in regles), [r for r in regles if r not in contrat])
    # Les règles du 6 décembre 2026 : la lecture adverse en deux passes (M12), l'avis des deux experts (M13), le
    # prompt de report remis par la session du cours (M15). La dernière section du § 2 garde le contrat entier : un
    # marqueur de passage propre au gabarit cité dans une règle en avalerait la suite.
    regles = ("**La lecture adverse, en deux passes**", "**L'avis de deux experts dans chaque question**",
              "remet elle-même à la session du gabarit liée à la sienne", "### Le journal du cours")
    verifier("il porte les règles du 6 décembre 2026 (lecture adverse, avis des experts, prompt de report remis) et"
             " le § 2 jusqu'au bout", all(r in contrat for r in regles), [r for r in regles if r not in contrat])
    verifier("mais pas la règle propre au gabarit, le traitement d'un prompt de report venu d'un cours",
             "Un prompt de report venu d'un cours" in gabarit and "Un prompt de report venu d'un cours" not in contrat)
    # Le § 3 du gabarit (« Démarrer un cours ») lui est propre : une section du cours prend sa place sous le même
    # numéro, si bien que les renvois « CLAUDE.md, § 4 » ou « § 6 » du tronc et des outils, recopiés dans le cours, y
    # mènent à la même section que dans le gabarit (relevé du 6 décembre 2026).
    titres_g = re.findall(r"^## (\d+)\. (.*)$", gabarit, flags=re.M)
    titres_c = re.findall(r"^## (\d+)\. (.*)$", contrat, flags=re.M)
    verifier("ses sections gardent les numéros du gabarit, le § 3 devenant « Reprendre le travail sur ce cours »",
             len(titres_c) == len(titres_g) and ("3", "Reprendre le travail sur ce cours") in titres_c
             and all(k == g for k, g in zip(titres_c, titres_g) if g[0] != "3"), titres_c)
    verifier("le renvoi « (§ 4) » de « Les générateurs se lancent dans l'ordre » y mène au tableau des fichiers générés",
             "**dans l'ordre** (§ 4)" in contrat and ("4", "Ce qui ne se modifie pas à la main") in titres_c)
    sauve = N.SECTIONS_DU_COURS
    N.SECTIONS_DU_COURS = {}
    try:
        N.contrat_du_cours(c)
        arrete = False
    except SystemExit:
        arrete = True
    finally:
        N.SECTIONS_DU_COURS = sauve
    verifier("une section propre au gabarit sans remplaçante arrête la création, au lieu de décaler les renvois",
             arrete)
    # Les règles citent les formes interdites entre guillemets (« Partie 0 », « – ») : une citation n'est pas un
    # défaut.
    defauts = [m.group(0) for motif in (V.TIRET, V.ZERO) for m in motif.finditer(contrat)
               if not contrat[max(0, m.start() - 3):m.start()].rstrip("   ").endswith("«")]
    verifier("ni tiret cadratin ni numérotation à zéro dans le contrat, hors des citations de ses règles",
             not defauts, defauts)


def cas_commentaires():
    # Décision de l'auteur du 6 décembre 2026 : aucun commentaire publié ne nomme un script. L'accueil d'un cours créé
    # est un squelette écrit par nouveau_cours.py, que les contrôles de la démonstration ne voient pas : son commentaire
    # se contrôle ici.
    print("\nLes commentaires de l'accueil d'un cours créé")
    c = json.load(io.open(os.path.join(ICI, "cours.exemple.json"), encoding="utf-8"))
    c = dict((k, v) for k, v in c.items() if not k.startswith("_"))
    demo = io.open(os.path.join(ICI, "site", "index.html"), encoding="utf-8").read()
    for langues in (["fr"], ["en", "fr"]):
        c["langues"] = langues
        nommes = V.commentaires_scripts(N.accueil_squelette(c, demo))
        verifier("aucun ne nomme un script (langue racine : %s)" % langues[0], not nommes, nommes)


def cas_charge():
    # Registre d'un cours (décembre 2026) : un jour dont la lecture et les ateliers dépassent les séances se signale,
    # sauf si chaque livrable dû ce jour-là dit ce qui passe en premier. Un cours créé part d'un programme vide : on y
    # déclare deux séances d'un jour, et seulement leurs temps d'atelier, comme le ferait l'auteur.
    print("\nLa charge d'un jour (outils/seances.py)")
    import seances as S
    durees = {"1": 40, "2": 35}
    jour = [{"jour": 1, "moment": "matin", "chapitres": [1], "echeances": []},
            {"jour": 1, "moment": "apres-midi", "chapitres": [2], "echeances": ["v1"]}]
    livrable = {"titre": {"fr": "Version de travail"}, "type": "Dossier / Rapport", "seance": 2,
                "quand": {"jour": 1, "heure": "17:00"}, "consignes": "Déposez la fiche telle qu'elle est."}
    verifier("sans temps d'atelier déclaré, le contrôle se tait",
             not S.verifier_charge(jour, {"v1": livrable}, durees))
    charge = [dict(s, temps_atelier=180) for s in jour]
    ecarts = S.verifier_charge(charge, {"v1": livrable}, durees)
    verifier("un jour surchargé sans priorité est signalé, mesure à l'appui",
             len(ecarts) == 1 and "435 min de travail" in ecarts[0] and "420 min de séances" in ecarts[0], ecarts)
    prioritaire = dict(livrable, priorite="La fiche passe avant le plan.",
                       consignes=livrable["consignes"] + " La fiche passe avant le plan.")
    verifier("une priorité reprise dans les consignes du livrable dû ce jour-là le lève",
             not S.verifier_charge(charge, {"v1": prioritaire}, durees))
    oubliee = dict(livrable, priorite="La fiche passe avant le plan.")
    ecarts = S.verifier_charge(charge, {"v1": oubliee}, durees)
    verifier("une priorité absente des consignes ne le lève pas", len(ecarts) == 2, ecarts)
    ecarts = S.verifier_charge(charge, {"v1": dict(livrable, quand={"repere": "dimanche-suivant", "heure": "23:59"})},
                               durees)
    verifier("sans livrable dû ce jour-là, il faut alléger le jour", len(ecarts) == 1 and "allégez" in ecarts[0], ecarts)
    ecarts = S.verifier_charge([dict(jour[0], temps_atelier="2 h")], {}, durees)
    verifier("un temps d'atelier qui n'est pas un nombre de minutes est refusé",
             any("temps_atelier" in e for e in ecarts), ecarts)


def cas_livret_par_defaut():
    # Décision de l'auteur du 6 décembre 2026 : chaque cours a son polycopié, sauf décision contraire. Le modèle
    # l'écrit ; un ancien cours.json, sans la clé, ne le gagne pas (sa page resterait vide dans le menu).
    print("\nLe polycopié par défaut")
    c = json.load(io.open(os.path.join(ICI, "cours.exemple.json"), encoding="utf-8"))
    verifier("un cours créé avec les valeurs du modèle a le livret", N.bloc_actif(c, "livret"))
    verifier("et le glossaire que le livret demande", N.bloc_actif(c, "glossaire"))
    verifier("sa page est au menu du cours (COURSE.resources)", 'href: "polycopie.html"' in N.course_data(c))
    ancien = dict(c, blocs=dict((k, v) for k, v in c["blocs"].items() if k != "livret"))
    verifier("un ancien cours.json sans la clé « livret » ne l'a pas", not N.bloc_actif(ancien, "livret"))
    verifier("ni sa page au menu", 'href: "polycopie.html"' not in N.course_data(ancien))


def main():
    cas_secrets()
    cas_essai()
    cas_ecraser()
    cas_bloc_desactive()
    cas_registre()
    cas_prompt_reprise()
    cas_contrat()
    cas_commentaires()
    cas_charge()
    cas_livret_par_defaut()
    print()
    if ECARTS:
        print("%d écart(s) : %s" % (len(ECARTS), " ; ".join(ECARTS)))
        return 1
    print("Tous les cas sont conformes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
