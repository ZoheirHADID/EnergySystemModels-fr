"""Cliquet F3 : le guide ne cite aucun nom absent de la bibliothèque.

Le banc exécute les blocs Python ; il ne lit ni la prose, ni les tables, ni les
blocs qu'il n'exécute pas. Ce contrôle prend, dans tout ``docs/source`` :

* les ``import`` des blocs ``code-block:: python`` et ceux écrits ``entre accents`` ;
* les chemins pointés ``entre accents`` dont le premier mot est un paquet de la
  bibliothèque (``ThermodynamicCycles.Pump.Object``) ;
* les noms composés à majuscule ``entre accents`` (``FlashTankDynamique``, ``T_zone_C``) ;

et vérifie que chacun existe : module importable et attribut présent pour les deux
premiers, mot présent dans le code de la bibliothèque pour le troisième.

Après ``from X import X`` dans la page, ``X.y`` désigne aussi ``X.X.y``.

Un nom cité pour dire qu'il n'existe pas se déclare dans ``ABSENTS_DITS``, par page.
Une déclaration devenue inutile est signalée elle aussi.

    python tools/cliquet_noms.py          # code de sortie 1 s'il reste un nom faux
"""
from __future__ import annotations

import ast
import contextlib
import importlib
import importlib.util
import io
import os
import re
import sys
import textwrap
import warnings
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SOURCE = RACINE / "docs" / "source"
LIB = Path(os.environ.get("ESM_LIB_ROOT", RACINE.parent / "EnergySystemModels")) / "src"
os.environ.setdefault("MPLBACKEND", "Agg")
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
sys.path.insert(0, str(LIB))

PAQUETS = {p.name for p in LIB.iterdir() if p.is_dir() and any(p.glob("*.py"))} | {
    p.stem for p in LIB.glob("*.py")}

# Noms que la page cite pour dire qu'ils n'existent pas.
ABSENTS_DITS: dict[str, set[str]] = {
    "010-achat-energie/contrat_electricite.rst": {"MU_DT"},
    "usage/section-2-donnees-production.rst": {
        "energysystemmodels.PV", "ShadingProfile", "OpenWeatherMapClient", "MeteoCielClient"},
    "usage/section-3-transformation.rst": {"RefrigerationCycle", "HeatPump"},
    "usage/section-4-distribution.rst": {
        "energysystemmodels.HeatTransfer", "energysystemmodels.Hydraulic", "PipeInsulation", "AirDuct"},
    "usage/section-5-usages-finaux.rst": {
        "energysystemmodels.AHU", "energysystemmodels.BuildingModel", "RC_Model", "RC_Model_Advanced"},
    "usage/section-6-financement-subvention.rst": {
        "energysystemmodels.CEE", "IsolationCombles", "FenetresPerformantes"},
}
# Colonnes de tableau assemblées à l'exécution (préfixe du composant + grandeur).
NOMS_ASSEMBLES = {"HC_Q_th", "POSTHC_Outlet_T"}
# Symboles d'un schéma du guide, sans équivalent dans le code.
SYMBOLES = {"003-batiment/buildingrc.rst": {"R_mur_e", "R_mur_i", "R_renouv", "C_sol", "Q_rad"}}

LITTERAL = re.compile(r"``([^`\n]+)``")
CHEMIN = re.compile(r"[A-Za-z_]\w*(?:\.[A-Za-z_]\w*)+$")
COMPOSE = re.compile(r"(?:[A-Z][a-z0-9]+(?:[A-Z][A-Za-z0-9]*)+|[A-Z]\w*_[A-Z]\w*|[A-Z]_[a-z]\w*)$")
IMPORT = re.compile(r"(?:from\s+[\w.]+\s+import\s+[\w*, ]+|import\s+[\w.]+(?:\s+as\s+\w+)?)$")
FICHIER = re.compile(r"\.(py|json|csv|rst|md|xlsx|svg|png|txt|ini|html)$")


def imports_du_code(code: str) -> list[tuple[str, int]]:
    """(chemin complet, ligne) de chaque import du code ; [] si le code ne s'analyse pas."""
    try:
        arbre = ast.parse(textwrap.dedent(code))
    except SyntaxError:
        return []
    sortie = []
    for n in ast.walk(arbre):
        if isinstance(n, ast.Import):
            sortie += [(a.name, n.lineno) for a in n.names]
        elif isinstance(n, ast.ImportFrom) and n.module and not n.level:
            sortie += [(n.module if a.name == "*" else f"{n.module}.{a.name}", n.lineno) for a in n.names]
    return sortie


def noms_cites(texte: str) -> list[tuple[str, int]]:
    """(chemin, ligne) de chaque nom de la bibliothèque cité par une page."""
    lignes = texte.split("\n")
    noms, simples = [], []
    i = 0
    while i < len(lignes):
        m = re.match(r"(\s*)\.\. code-block:: python", lignes[i])
        if not m:
            for lit in LITTERAL.findall(lignes[i]):
                lit = lit.strip().removesuffix("()")
                if IMPORT.match(lit):
                    noms += [(n, i + 1) for n, _ in imports_du_code(lit)]
                elif CHEMIN.match(lit) and not FICHIER.search(lit):
                    noms.append((lit, i + 1))
                elif COMPOSE.match(lit):
                    simples.append((lit, i + 1))
            i += 1
            continue
        retrait, debut = len(m.group(1)), i + 1
        i += 1
        while i < len(lignes) and (not lignes[i].strip()
                                   or len(lignes[i]) - len(lignes[i].lstrip()) > retrait):
            i += 1
        corps = [x for x in lignes[debut:i]]
        while corps and (not corps[0].strip() or re.match(r"\s*:\w[\w-]*:", corps[0])):
            corps.pop(0)
            debut += 1
        noms += [(n, debut + k) for n, k in imports_du_code("\n".join(corps))]
    return [(n, k) for n, k in noms if n.split(".")[0] in PAQUETS] + simples


def _mots() -> set[str]:
    """Tous les identifiants écrits dans le code de la bibliothèque, et ses noms de fichiers."""
    mots = set(NOMS_ASSEMBLES)
    for p in LIB.rglob("*"):
        mots.add(p.stem)
        if p.suffix == ".py":
            mots |= set(re.findall(r"\w+", p.read_text(encoding="utf-8", errors="ignore")))
    return mots


_CACHE: dict[str, str | None] = {}


def defaut(chemin: str) -> str | None:
    """None si le chemin se résout ; sinon, ce qui manque."""
    if chemin in _CACHE:
        return _CACHE[chemin]
    parts, objet, k = chemin.split("."), None, 0
    raison = None
    with warnings.catch_warnings(), contextlib.redirect_stdout(io.StringIO()), \
            contextlib.redirect_stderr(io.StringIO()):
        warnings.simplefilter("ignore")
        for k in range(len(parts), 0, -1):
            nom = ".".join(parts[:k])
            try:
                objet = importlib.import_module(nom)
                break
            except ModuleNotFoundError as e:
                if e.name and not nom.startswith(e.name):
                    raison = f"{nom} demande {e.name}"
                    break
            except Exception as e:  # un module qui lève à l'import est un défaut aussi
                raison = f"{nom} lève {type(e).__name__} à l'import"
                break
    if raison is None and objet is None:
        raison = f"module {parts[0]} introuvable"
    if raison is None:
        for j in range(k, len(parts)):
            if not hasattr(objet, parts[j]):
                # attribut posé par __init__ : visible dans le source de la classe seulement
                if isinstance(objet, type) and _pose_par_init(objet, parts[j]):
                    break
                raison = f"{'.'.join(parts[:j])} n'a pas de {parts[j]}"
                break
            objet = getattr(objet, parts[j])
    _CACHE[chemin] = raison
    return raison


def _pose_par_init(classe: type, attribut: str) -> bool:
    import inspect
    for c in classe.__mro__[:-1]:
        with contextlib.suppress(OSError, TypeError):
            if re.search(rf"self\.{attribut}\b", inspect.getsource(c)):
                return True
    return False


def main() -> int:
    faux, vus, total, mots = [], set(), 0, _mots()
    declares = {(p, n) for p, noms in ABSENTS_DITS.items() for n in noms}
    pages = sorted(SOURCE.rglob("*.rst"))
    for page in pages:
        rel = page.relative_to(SOURCE).as_posix()
        texte = page.read_text(encoding="utf-8")
        for nom, ligne in noms_cites(texte):
            total += 1
            tete = nom.split(".")[0]
            if nom in PAQUETS or nom in SYMBOLES.get(rel, ()):
                raison = None
            elif "." not in nom:
                raison = _CACHE.setdefault(nom, None if nom in mots else "absent du code de la bibliothèque")
            else:
                raison = defaut(nom)
                if raison and re.search(rf"from {tete} import (?:\w+, *)*{tete}\b", texte):
                    raison = defaut(f"{tete}.{nom}")
            if raison is None:
                continue
            if (rel, nom) in declares:
                vus.add((rel, nom))
            else:
                faux.append(f"{rel}:{ligne}  {nom}  ->  {raison}")
    inutiles = sorted(declares - vus)
    print(f"{total} citations, {len(_CACHE)} noms distincts, {len(pages)} pages : "
          f"{len(faux)} nom(s) faux, {len(vus)} absence(s) dite(s)")
    for f in faux:
        print("  FAUX    ", f)
    for p, n in inutiles:
        print(f"  INUTILE  {p}  {n} (retirer de ABSENTS_DITS)")
    return 1 if faux or inutiles else 0


if __name__ == "__main__":
    sys.exit(main())
