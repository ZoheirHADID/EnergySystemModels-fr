"""Verifie la NOUVELLE regle de plafond du runner handbook, sans rien lancer.

On rejoue seulement la condition d'arret, telle qu'ecrite dans le script :
  - 381 pages, plafond 400 -> on CONTINUE (avant, on s'arretait) ;
  - 400 pages, plafond 400 -> on S'ARRETE ;
  - 405 pages -> on S'ARRETE.
"""
import io
import re

script = io.open(r"A:\OneDrive\_Github_\EnergySystemModels-handbook\scripts\loop_handbook_runner.ps1",
                 encoding="utf-8", errors="replace").read()

# 1. la condition existe-t-elle sous la forme attendue ?
assert "if ($pages -and $pages -ge $MaxPages)" in script, "condition de plafond absente"
assert "$MaxPages = 400" in script, "plafond par defaut absent"
assert "$TargetPages" not in script, "l'ancienne cible traine encore"
print("1. condition de plafond presente, ancienne cible retiree")

# 2. le controle de budget apres iteration existe
assert "budget de pages respecte" in script
assert "($apres - $pages) -gt 0" in script
print("2. controle de budget apres iteration present")

# 3. rejeu de la condition, en PowerShell pour rester fidele
import subprocess
cas = [(381, "CONTINUE"), (399, "CONTINUE"), (400, "ARRET"), (405, "ARRET")]
for pages, attendu in cas:
    cmd = ('$pages = %d; $MaxPages = 400; '
           'if ($pages -and $pages -ge $MaxPages) { "ARRET" } else { "CONTINUE" }' % pages)
    out = subprocess.run(["powershell", "-NoProfile", "-Command", cmd],
                         capture_output=True, text=True)
    obtenu = out.stdout.strip()
    ok = "OK " if obtenu == attendu else "FAUX"
    print("3. %s %d pages -> %s (attendu %s)" % (ok, pages, obtenu, attendu))
