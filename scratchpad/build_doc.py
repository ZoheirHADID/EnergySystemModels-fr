"""Construit la doc en mode strict et rapporte les erreurs."""
import io
import subprocess
import sys

res = subprocess.run(
    [sys.executable, "-m", "sphinx", "-W", "-b", "html",
     "docs/source", "docs/_build/html"],
    capture_output=True, text=True, encoding="utf-8", errors="replace")
sortie = (res.stdout or "") + (res.stderr or "")
io.open("scratchpad/build_doc.log", "w", encoding="utf-8").write(sortie)
lignes = [l for l in sortie.splitlines()
          if any(m in l for m in ("ERROR", "WARNING", "build succeeded",
                                  "unknown document", "toctree", "Traceback"))]
print("\n".join(lignes[-40:]))
print("\n=== code de sortie :", res.returncode)
