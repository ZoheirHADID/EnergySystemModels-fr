"""Ajoute (ou verifie) le renvoi vers fig:scene-appoint-electrique."""
import io

B = chr(92)
CHEMIN = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters\02-approvisionnement.tex"
texte = io.open(CHEMIN, encoding="utf-8", errors="replace").read()

cible = B + "ref{" + "fig:scene-appoint-electrique" + "}"
if cible in texte:
    print("deja present, rien a faire")
else:
    avant = "(figure~" + B + "n"  # sentinelle : doit echouer
    marqueur = "de d\u00e9monstration (figure~"
    i = texte.find(marqueur)
    print("marqueur trouve a :", i)
    if i > 0:
        extrait = texte[i:i + 60]
        print("extrait :", repr(extrait))
        # on insere proprement : "de démonstration (figure~\ref{...}),"
        if "(figure~" in extrait and cible not in extrait:
            debut = i + len("de d\u00e9monstration (figure~")
            fin = texte.find(")", debut)
            texte = texte[:debut] + "\\ref{fig:scene-appoint-electrique}" + texte[fin:]
            io.open(CHEMIN, "w", encoding="utf-8", newline="").write(texte)
            print("renvoi insere")
        else:
            print("deja correct")
