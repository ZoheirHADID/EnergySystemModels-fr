"""Met à jour la colonne « Documentation FR » de l'état des lieux par classe.

L'état des lieux `EnergySystemModels/sprint/sources-a-fournir-et-etat-doc-fr-par-classe-2026-12-05.md`
(et sa page HTML) donne, classe par classe, les sources de validation **et** l'état
de la documentation française. Les deux premières parties appartiennent à la boucle
de la bibliothèque ; ce script ne réécrit **que** les deux colonnes qui relèvent de
ce dépôt :

* **Documentation dans EnergySystemModels-fr** — verdict mesuré :
  ``✅ Complète`` = cran ≥ 4 au banc, au moins une figure et un encadré
  ``.. admonition::`` dont le titre parle de validation ; la figure doit être
  dans une **section** (titre souligné de ``-``) qui cite la classe ; ``🟡 Partielle (manque : …)`` sinon ;
  ``❌ Absente`` quand aucune page du guide ne cite la classe ;
* **Illustration FR** — figures de la page retenue, par nature (schéma, courbe,
  capture IHM), et « capture IHM manquante » quand la classe a un nœud
  PyqtSimulator (`inventaire_modeles.json`) que la page ne montre pas.

La page retenue pour une classe est, parmi celles qui la citent, la mieux classée :
page de modèle d'abord (pas `api`, index, `interface/`, `usage/`), puis cran, puis
encadré Validation, puis nombre de figures.

Une classe est citée par une page si la page contient ``Module.Classe`` ; sinon,
le module doit y apparaître, et : pour une classe ``Object``, sur une ligne
d'import ou à côté du mot ``Object`` ; pour une classe nommée, son nom n'importe
où (import groupé, alias du module). Une classe sans module : son nom seul.

Le verdict vérifie la **présence** des éléments, pas leur exactitude. Le script lit
l'état du banc tel qu'il est (`banc_doc.json`) : mesurer d'abord, mettre à jour
ensuite. La page HTML est régénérée par le convertisseur de la bibliothèque
(`sprint/md2html_sources_par_classe.py`).

Usage :

    py tools/etat_doc_par_classe.py            # met à jour .md et .html, affiche le bilan
    py tools/etat_doc_par_classe.py --sec      # n'écrit rien, affiche le bilan et les changements
"""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import io
import json
import re
import subprocess
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
SOURCE = RACINE / "docs" / "source"
LIB = RACINE.parent / "EnergySystemModels"
RAPPORT = LIB / "sprint" / "sources-a-fournir-et-etat-doc-fr-par-classe-2026-12-05.md"
CONVERTISSEUR = LIB / "sprint" / "md2html_sources_par_classe.py"

SECONDAIRES = ("api.rst", "index.rst", "interface/", "usage/", "usage.rst", "nomenclature.rst", "gui_tools.rst")


def _nature(figure: str) -> str:
    nom = figure.rsplit("/", 1)[-1].lower()
    if nom.startswith(("scene", "sim", "capture", "ihm")):
        return "IHM"
    if nom.startswith(("schema", "param", "assemblage")):
        return "schéma"
    return "courbe"


def _pages() -> dict[str, dict]:
    banc = json.loads((RACINE / "banc_doc.json").read_text(encoding="utf-8"))["pages"]
    pages = {}
    for p in sorted(SOURCE.rglob("*.rst")):
        rel = p.relative_to(SOURCE).as_posix()
        e = banc.get(f"docs/source/{rel}", {})
        texte = p.read_text(encoding="utf-8", errors="replace")
        pages[rel] = {
            "texte": texte,
            "cran": e.get("cran"),
            "figures": e.get("figures") or [],
            "validation": re.search(r"^\.\. admonition::[^\n]*valid", texte, re.M | re.I) is not None,
            "principale": not any(rel == s or rel.startswith(s) or rel.endswith("/" + s) for s in SECONDAIRES),
            "sections": _sections(texte),
        }
    return pages


RE_FIGURE = re.compile(r"^\s*\.\. (?:figure|image)::\s*(\S+)", re.M)


def _sections(texte: str) -> list[tuple[str, list[str]]]:
    """Découpe la page en sections de niveau 2 (titre souligné de ``-``) ; rend,
    pour chacune, son texte et les figures qu'elle contient. L'introduction (avant
    la première section) forme la première entrée."""
    lignes = texte.split("\n")
    titres = [i - 1 for i in range(1, len(lignes))
              if re.fullmatch(r"-{3,}", lignes[i]) and lignes[i - 1].strip()]
    debuts = sorted(set([0] + titres))
    sections = []
    for k, d in enumerate(debuts):
        f = debuts[k + 1] if k + 1 < len(debuts) else len(lignes)
        bloc = "\n".join(lignes[d:f])
        sections.append((bloc, RE_FIGURE.findall(bloc)))
    return sections


def _figures_de_la_classe(classe: str, page: dict) -> list[str]:
    """Figures des sections qui citent la classe. Une figure posée dans la section
    d'un autre modèle de la même page ne compte pas (relevé du 2026-12-11 : une
    seule figure rendait « complètes » les cinq classes de ``dessalement_evaporation``).
    Une section qui ne nomme aucune des classes citées par la page (scène IHM,
    synthèse) vaut pour toutes.
    Les figures de l'introduction (avant la première section : schéma d'en-tête
    d'une page consacrée à un modèle) valent pour toute la page."""
    sections = page["sections"]
    if len(sections) == 1:
        return list(page["figures"])
    intro, autres = sections[0], sections[1:]
    motif = _motif_section(classe)
    voisins = [c for c in page.get("classes", ()) if c != classe]
    figs = list(intro[1])
    for bloc, fs in autres:
        if motif.search(bloc):
            figs += fs
        elif not any(_cite(v, bloc) for v in voisins):
            figs += fs      # section qui ne nomme aucun modèle de la page (scène IHM, synthèse)
    return figs


def _motif_section(classe: str) -> re.Pattern:
    """La page cite déjà la classe : dans une section, son nom seul suffit (le
    module est importé plus haut) ; pour ``Object``, le nom du module."""
    nom = classe.rsplit(".", 1)[-1]
    if nom == "Object" and "." in classe:
        nom = classe.rsplit(".", 1)[0].rsplit(".", 1)[-1].split("/")[-1]
    return re.compile(rf"(?<![\w]){re.escape(nom)}\b")


def _noeuds() -> dict[str, bool]:
    """Nom court (Module.Classe) -> la classe a un nœud PyqtSimulator."""
    inv = json.loads((RACINE / "inventaire_modeles.json").read_text(encoding="utf-8"))["modeles"]
    out = {}
    for e in inv.values():
        court = f"{e['module'].rsplit('.', 1)[-1]}.{e['classe']}"
        out[court] = out.get(court, False) or bool(e.get("noeud_ihm"))
    return out


def _cite(classe: str, texte: str) -> bool:
    """La page cite-t-elle la classe ? (voir la docstring du module)."""
    mot = lambda m: re.search(rf"(?<![\w.]){re.escape(m)}\b", texte) is not None  # noqa: E731
    if classe.startswith("old/"):
        # ancienne version conservée dans un dossier Old/old : citée « …Old.Module »
        module = classe[4:].split(".", 1)[0]
        return re.search(rf"\b[Oo]ld\.{re.escape(module)}\b", texte) is not None
    if "." not in classe:
        return mot(classe)
    module, nom = classe.rsplit(".", 1)
    module = module.rsplit(".", 1)[-1]
    if module == "__init__":
        return mot(nom)
    if re.search(rf"\b{re.escape(module)}\.{re.escape(nom)}\b", texte):
        return True
    if not re.search(rf"\b{re.escape(module)}\b", texte):
        return False
    if nom == "Object":
        # « from …Module import Object » ou « import Module » puis « Module.Object(… »
        m = re.escape(module)
        return re.search(rf"^[^\n]*\b{m}\b[^\n]*\b(?:import|Object)\b|\bimport\b[^\n]*\b{m}\b|\bimport\s*\([^)]*\b{m}\b",
                         texte, re.M) is not None
    # classe nommée, importée depuis son module (« from …module import (…, Classe) »)
    # ou appelée par un alias du module (« GN.GordonNgChiller »)
    return re.search(rf"\b{re.escape(nom)}\b", texte) is not None


def _verdict(classe: str, pages: dict, noeuds: dict) -> tuple[str, str]:
    citantes = [r for r, p in pages.items() if _cite(classe, p["texte"])]
    if not citantes:
        return "❌ Absente", "—"
    # dernier critère : les figures qui comptent pour cette classe (section), pas
    # celles de toute la page — sinon une figure ajoutée ailleurs dans une page
    # peut la faire choisir à la place d'une page qui illustre la classe.
    r = max(citantes, key=lambda r: (pages[r]["principale"], pages[r]["cran"] or 0,
                                     pages[r]["validation"],
                                     len(_figures_de_la_classe(classe, pages[r]))))
    p = pages[r]
    figures = _figures_de_la_classe(classe, p)
    manque = []
    if (p["cran"] or 0) < 4:
        manque.append("exemple exécuté")
    if not figures:
        manque.append("illustration")
    if not p["validation"]:
        manque.append("encadré Validation")
    tete = "✅ Complète" if not manque else f"🟡 Partielle (manque : {', '.join(manque)})"
    doc = f"{tete} — `{r}`, cran {p['cran']}"
    if figures:
        n = collections.Counter(_nature(f) for f in figures)
        illu = "✅ " + ", ".join(f"{v} {k}" for k, v in sorted(n.items()))
    else:
        illu = "❌ aucune figure"
    if noeuds.get(classe) and "IHM" not in illu:
        illu += " ; capture IHM manquante"
    return doc, illu


def main(argv: list[str] | None = None) -> int:
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sec", action="store_true", help="n'écrit rien")
    a = ap.parse_args(argv)

    pages, noeuds = _pages(), _noeuds()
    lignes = RAPPORT.read_text(encoding="utf-8").split("\n")
    toutes = [l.split("|")[1].strip().strip("`") for l in lignes
              if l.startswith("| `") and len(l.split("|")) >= 8]
    for p in pages.values():
        p["classes"] = [c for c in toutes if not c.startswith("old/") and _cite(c, p["texte"])]
    bilan, changes = collections.Counter(), []
    for i, l in enumerate(lignes):
        if not l.startswith("| `"):
            continue
        cells = l.replace("\\|", "\x00").split("|")
        if len(cells) < 8:
            continue
        classe = cells[1].strip().strip("`")
        ancien = cells[4].strip()
        if ancien.startswith("—") or ancien.startswith("Sans objet"):
            bilan["sans objet"] += 1
            continue
        if classe.startswith("old/"):
            # ancienne version remplacée, absente du paquet PyPI (dossier Old sans
            # __init__.py) : la documenter comme utilisable serait faux. Sans objet
            # si une page la signale comme telle ; sinon, verdict ordinaire.
            citantes = sorted(r for r, p in pages.items() if _cite(classe, p["texte"]))
            if citantes:
                doc, illu = (f"Sans objet — ancienne version remplacée, absente du paquet PyPI ; "
                             f"signalée comme telle dans `{citantes[0]}`", "—")
                bilan["sans objet"] += 1
                if doc != ancien or illu != cells[5].strip():
                    changes.append(f"{classe}: {ancien.split(' —')[0]}  ->  {doc}")
                    cells[4], cells[5] = f" {doc} ", f" {illu} "
                    lignes[i] = "|".join(cells).replace("\x00", "\\|")
                continue
        doc, illu = _verdict(classe, pages, noeuds)
        module_court, _, nom_court = classe.rpartition(".")
        if doc.startswith("❌") and (nom_court.startswith("_") or
                                     (module_court.startswith("_") and module_court != "__init__")):
            # convention Python : nom (ou module) préfixé par « _ » = interne, non
            # destiné à l'appelant. Seulement si aucune page ne la cite : une classe
            # interne documentée garde son verdict ordinaire.
            doc, illu = ("Sans objet — classe interne (nom ou module préfixé par « _ »), "
                         "non destinée à l'appelant", "—")
            bilan["sans objet"] += 1
            if doc != ancien or illu != cells[5].strip():
                changes.append(f"{classe}: {ancien.split(' —')[0]}  ->  {doc}")
                cells[4], cells[5] = f" {doc} ", f" {illu} "
                lignes[i] = "|".join(cells).replace("\x00", "\\|")
            continue
        bilan[doc.split(" ")[0]] += 1
        if doc != ancien or illu != cells[5].strip():
            if doc.split(" —")[0] != ancien.split(" —")[0]:
                changes.append(f"{classe}: {ancien.split(' —')[0]}  ->  {doc}")
            cells[4], cells[5] = f" {doc} ", f" {illu} "
            lignes[i] = "|".join(cells).replace("\x00", "\\|")

    jour = dt.date.today().strftime("%d/%m/%Y")
    texte = "\n".join(lignes)
    texte = re.sub(r"\(`banc_doc\.json` du [0-9/]+\)", f"(`banc_doc.json` du {jour})", texte)
    ligne_bilan = (f"- Documentation FR, état mesuré au {jour} (`tools/etat_doc_par_classe.py` de EnergySystemModels-fr) : "
                   f"✅ {bilan['✅']} complète ; 🟡 {bilan['🟡']} partielle ; ❌ {bilan['❌']} absente ; "
                   f"{bilan['sans objet']} sans objet.")
    if re.search(r"^- Documentation FR, état mesuré au .*$", texte, re.M):
        texte = re.sub(r"^- Documentation FR, état mesuré au .*$", ligne_bilan, texte, count=1, flags=re.M)
    else:
        texte = texte.replace("### Bilan\n\n", "### Bilan\n\n" + ligne_bilan + "\n", 1)

    print(ligne_bilan)
    print(f"{len(changes)} verdict(s) changé(s) :")
    for c in changes:
        print("  " + c)
    if a.sec:
        return 0
    RAPPORT.write_text(texte, encoding="utf-8")
    html = RAPPORT.with_suffix(".html")
    subprocess.run([sys.executable, str(CONVERTISSEUR), str(RAPPORT), str(html)], check=True)
    print(f"écrit : {RAPPORT.name} et {html.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
