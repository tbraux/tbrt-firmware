#!/usr/bin/env python3
"""Écrit <dossier>/index.json pour chaque dossier de produit du dépôt.

Lancé par l'Action « Index des firmwares » à chaque push sur main : l'index
suit donc toujours le contenu du dossier, même quand les fichiers sont
déposés à la main sur github.com. Ne jamais éditer un index.json à la main.

Pourquoi un index : les pages TBRT le lisent comme un simple fichier
(raw.githubusercontent.com), au lieu de lister le dossier par l'API de
GitHub, limitée sans compte à 60 requêtes par heure et par adresse IP —
partagées par tout un bureau derrière une même box.

Noms reconnus dans un dossier <d> :
  <d>-<a.b.c.d>.<ext>          le firmware (toute extension sauf .md, .json)
  <d>-<a.b.c.d>.md             ses notes de version, en français
  <d>-<a.b.c.d>.<en|nl>.md     traductions facultatives
Le reste (LISEZ-MOI…) est ignoré.

Format (version 1) :
  {"format": 1, "dossier": d, "versions": [
     {"version": "a.b.c.d",
      "firmware": {"fichier": ..., "taille": octets, "sha": blob git} | null,
      "notes": {"fr": ..., "en": ..., "nl": ...}   (langues présentes seulement)}
  ]}
versions triée de la plus haute à la plus basse, nombre par nombre ; une
version dont il ne reste que les notes a "firmware": null.
"""
import json
import os
import re
import subprocess
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FORMAT = 1


def blobs():
    """{chemin: sha} des fichiers suivis, tels que stockés (ce que sert raw)."""
    sortie = subprocess.run(["git", "ls-files", "-s"], cwd=RACINE, check=True,
                            capture_output=True, text=True).stdout
    res = {}
    for ligne in sortie.splitlines():
        meta, chemin = ligne.split("\t", 1)
        res[chemin] = meta.split()[1]
    return res


def cle(version):
    return tuple(int(x) for x in version.split("."))


def index_du_dossier(dossier, suivis):
    nom = re.escape(dossier)
    re_notes = re.compile(rf"^{nom}-(\d+\.\d+\.\d+\.\d+)(?:\.(en|nl))?\.md$", re.I)
    re_firmware = re.compile(rf"^{nom}-(\d+\.\d+\.\d+\.\d+)\.([A-Za-z0-9]+)$", re.I)
    versions = {}
    for fichier in sorted(os.listdir(os.path.join(RACINE, dossier))):
        chemin = f"{dossier}/{fichier}"
        if chemin not in suivis:
            continue
        m = re_notes.match(fichier)
        if m:
            v = versions.setdefault(m.group(1), {"firmware": None, "notes": {}})
            v["notes"][(m.group(2) or "fr").lower()] = fichier
            continue
        m = re_firmware.match(fichier)
        if m and m.group(2).lower() not in ("md", "json"):
            v = versions.setdefault(m.group(1), {"firmware": None, "notes": {}})
            if v["firmware"] is not None:
                print(f"::warning::{dossier} : deux firmwares pour {m.group(1)}, {fichier} ignoré")
                continue
            v["firmware"] = {
                "fichier": fichier,
                "taille": os.path.getsize(os.path.join(RACINE, dossier, fichier)),
                "sha": suivis[chemin],
            }
    liste = [
        {"version": v, "firmware": versions[v]["firmware"],
         "notes": dict(sorted(versions[v]["notes"].items()))}
        for v in sorted(versions, key=cle, reverse=True)
    ]
    return {"format": FORMAT, "dossier": dossier, "versions": liste}


def main():
    suivis = blobs()
    changes = []
    for dossier in sorted(os.listdir(RACINE)):
        if dossier.startswith(".") or not os.path.isdir(os.path.join(RACINE, dossier)):
            continue
        texte = json.dumps(index_du_dossier(dossier, suivis), ensure_ascii=False, indent=2) + "\n"
        cible = os.path.join(RACINE, dossier, "index.json")
        ancien = open(cible, encoding="utf-8").read() if os.path.exists(cible) else None
        if texte != ancien:
            with open(cible, "w", encoding="utf-8", newline="\n") as f:
                f.write(texte)
            changes.append(f"{dossier}/index.json")
    print("index modifiés :", " ".join(changes) if changes else "aucun")
    return 0


if __name__ == "__main__":
    sys.exit(main())
