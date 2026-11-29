"""Localise l'erreur de parsing PowerShell (ligne et message)."""
import subprocess
import sys

chemin = sys.argv[1]
script = (
    "$e=$null; [System.Management.Automation.Language.Parser]::ParseFile("
    "'%s',[ref]$null,[ref]$e) | Out-Null; "
    "$e | ForEach-Object { \"$($_.Extent.StartLineNumber) : $($_.Message)\" }" % chemin
)
sortie = subprocess.run(["powershell", "-NoProfile", "-Command", script],
                        capture_output=True, text=True)
print(sortie.stdout.strip() or "aucune erreur")
print(sortie.stderr.strip()[:400])
