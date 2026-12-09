"""Remplace une sortie publiée devenue fausse par la sortie RÉELLE de son bloc.

Après un changement de la bibliothèque qui décale des valeurs (constante corrigée,
arrondi…), le banc signale « ligne publiée absente de la sortie réelle ». Cet outil
réexécute les blocs Python de la page comme le banc (même espace de noms, dans
l'ordre) et, pour chaque bloc suivi d'une sortie annoncée « Sortie réelle » :

* remplace la sortie **seulement si elle est publiée en entier** : même nombre de
  lignes non vides que la sortie mesurée, sans élision (« … ») ;
* garde les lignes ``Timestamp`` neutralisées telles quelles ;
* sinon, ne touche à rien et le signale (extrait choisi, à reprendre à la main).

La prose qui cite des valeurs n'est jamais modifiée : relire la page après coup.

    py -3.12 tools/rafraichir_sorties.py docs/source/<page>.rst [--essai] [--lib CHEMIN/src]
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import banc_doc as B  # noqa: E402


def _decouper(sortie: str) -> dict[int, list[str]]:
    morceaux: dict[int, list[str]] = {}
    courant = None
    for ligne in sortie.splitlines():
        m = re.fullmatch(r"@@@BLOC(\d+)@@@", ligne.strip())
        if m:
            courant = int(m.group(1))
            morceaux[courant] = []
        elif ligne.strip().startswith("@@@"):
            courant = None
        elif courant is not None:
            morceaux[courant].append(ligne.rstrip())
    return morceaux


def rafraichir(page: Path, essai: bool = False) -> tuple[int, list[str]]:
    brut = page.read_bytes().decode("utf-8")
    crlf = "\r\n" in brut
    texte = brut.replace("\r\n", "\n")
    blocs = B._blocs(texte)
    python = [b for b in blocs if b["langue"] == "python"]
    resultat = B._executer(python)
    if "@@@FIN@@@" not in resultat["sortie"]:
        return 0, [f"exécution interrompue : {resultat['sortie'][-300:]!r}"]
    sorties = _decouper(resultat["sortie"])
    remplacements, alertes = [], []
    rang = 0
    for i, b in enumerate(blocs):
        if b["langue"] != "python":
            continue
        rang += 1
        suivant = blocs[i + 1] if i + 1 < len(blocs) else None
        if not (suivant and suivant["langue"] != "python"
                and B.RE_CAPTION_SORTIE.search(suivant["contexte"])):
            continue
        publie = suivant["code"].split("\n")
        mesure = [l for l in sorties.get(rang, [])]
        while mesure and not mesure[-1].strip():
            mesure.pop()
        pub_nv = [l for l in publie if l.strip()]
        mes_nv = [l for l in mesure if l.strip()]
        if any("…" in l for l in pub_nv):
            alertes.append(f"bloc {rang} : sortie élidée (« … »), non touchée")
            continue
        if len(pub_nv) != len(mes_nv):
            alertes.append(f"bloc {rang} : {len(pub_nv)} lignes publiées pour {len(mes_nv)} "
                           "mesurées, non touchée")
            continue
        nouveau = []
        for p, m in zip(pub_nv, mes_nv):
            nouveau.append(p if B._neutralisee(p) else m)
        if [l.rstrip() for l in pub_nv] == nouveau:
            continue
        remplacements.append((suivant["code"], "\n".join(nouveau)))
    if not remplacements:
        return 0, alertes
    for ancien, neuf in remplacements:
        indent_anc = _indenter(ancien, texte)
        if indent_anc is None:
            alertes.append("bloc introuvable tel quel dans la page, non touché")
            continue
        bloc_anc, ind = indent_anc
        bloc_neuf = "\n".join((ind + l) if l else "" for l in neuf.split("\n"))
        if texte.count(bloc_anc) != 1:
            alertes.append("bloc non unique dans la page, non touché")
            continue
        texte = texte.replace(bloc_anc, bloc_neuf)
    if not essai:
        page.write_bytes((texte.replace("\n", "\r\n") if crlf else texte).encode("utf-8"))
    return len(remplacements), alertes


def _indenter(code: str, texte: str):
    """Retrouve le bloc tel qu'il est écrit dans la page (avec son indentation)."""
    lignes = [l for l in code.split("\n")]
    while lignes and not lignes[-1].strip():
        lignes.pop()
    for ind in ("   ", "    ", "      ", "  ", "     "):
        bloc = "\n".join((ind + l) if l else "" for l in lignes)
        if bloc in texte:
            return bloc, ind
    return None


def main():
    p = argparse.ArgumentParser()
    p.add_argument("pages", nargs="+", type=Path)
    p.add_argument("--essai", action="store_true")
    p.add_argument("--lib", type=Path)
    a = p.parse_args()
    if a.lib:
        B.LIB_SRC = a.lib
    for page in a.pages:
        n, alertes = rafraichir(page, a.essai)
        print(f"{page} : {n} sortie(s) remplacée(s)")
        for x in alertes:
            print("   ", x)


if __name__ == "__main__":
    main()
