#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Teste les fichiers locaux d'un cours face à nouveau_cours.py, sans jamais créer de cours.

    python3 tester_nouveau_cours.py

Aucun vrai secret n'est lu, copié ni affiché : un faux gabarit et un faux cours, dans
un dossier temporaire, portent des secrets factices, et le module ne voit que ce faux
gabarit (RACINE remplacée le temps des cas). Seul le contrat de travail se lit dans le
vrai gabarit : CLAUDE.md n'a rien de secret. Chaque cas rejoue une situation réelle :
un secret que l'auteur a déposé dans le dossier du cours avant --ecraser (cours de
décembre 2026, dont le deploiement/config.json avait été remplacé par celui du
gabarit), un secret absent du cours, l'essai à blanc, les fichiers locaux gardés par
--ecraser, un bloc désactivé après coup, le registre pour le gabarit, le prompt de
reprise et les règles que le contrat de travail d'un cours reçoit du gabarit.

Code de sortie 1 au premier écart : à lancer après toute modification des secrets,
des fichiers locaux, du registre ou du prompt de reprise dans nouveau_cours.py, et
de CLAUDE.md.
"""
import fnmatch
import hashlib
import io
import os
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
    verifier("mais pas la règle propre au gabarit, le traitement d'un prompt de report venu d'un cours",
             "Un prompt de report venu d'un cours" in gabarit and "Un prompt de report venu d'un cours" not in contrat)
    # Les règles citent les formes interdites entre guillemets (« Partie 0 », « – ») : une citation n'est pas un
    # défaut.
    defauts = [m.group(0) for motif in (V.TIRET, V.ZERO) for m in motif.finditer(contrat)
               if not contrat[max(0, m.start() - 3):m.start()].rstrip("   ").endswith("«")]
    verifier("ni tiret cadratin ni numérotation à zéro dans le contrat, hors des citations de ses règles",
             not defauts, defauts)


def main():
    cas_secrets()
    cas_essai()
    cas_ecraser()
    cas_bloc_desactive()
    cas_registre()
    cas_prompt_reprise()
    cas_contrat()
    print()
    if ECARTS:
        print("%d écart(s) : %s" % (len(ECARTS), " ; ".join(ECARTS)))
        return 1
    print("Tous les cas sont conformes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
