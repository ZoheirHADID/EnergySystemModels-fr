"""Liste les chapitres du PDF compile, avec leur numero et leur page."""
import io
import re

t = io.open(r"A:\OneDrive\_Github_\EnergySystemModels-handbook\main.toc",
            encoding="utf-8", errors="replace").read()
motif = r"\\contentsline\s*\{chapter\}\{\\numberline\s*\{([^}]*)\}([^}]*)\}\{(\d+)\}"
for num, titre, page in re.findall(motif, t):
    print("%-5s p.%-4s %s" % (num.strip() or "(hors num.)", page, titre.strip()[:70]))
