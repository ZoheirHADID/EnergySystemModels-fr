# Reprise de la loop documentation FR (pour DeepSeek)

Zoheir a arrêté la loop `loop-energysystemmodels-fr` le **12/12/2026**, après l'itération **259** (commit `ae90a95`, poussé), et a confié la suite à DeepSeek.
Les règles sont dans **`ROADMAP_DOC.md`** (source de vérité, statut de chaque item) et l'historique dans **`JOURNAL_DOC.md`** (entrées datées). Ce fichier donne l'état, la marche d'une itération et les pièges.

## 1. État au 12/12/2026

- **Documentation par classe** (`tools/etat_doc_par_classe.py`) : ✅ 403 complètes ; 🟡 3 partielles ; ❌ 4 absentes ; 75 sans objet.
  Les 7 restantes (🟡 + ❌) sont **toutes dans PinchAnalysis** : ne pas y toucher (consigne de Zoheir, module validé).
- **Feuille de route** : K5 à K8 `fait`. Items encore ouverts, tous bloqués hors de ce dépôt :
  - **G4** (schémas d'assemblage depuis l'IHM) : manquent les scènes PyqtSimulator de `hydrogene_piles`, `dessalement_evaporation`, `echangeur_tubes_segmentes` et des éléments de réseau. À reprendre seulement quand ces scènes existent dans `EnergySystemModels/src/PyqtSimulator/json`.
  - **F10** (une scène validée par article) : travail côté bibliothèque.
- **Banc complet** : **fait le 12/12/2026 (it. 261)**, 302/302 pages, aucun arrêt mémoire. Deux reculs (cran 5 → 2, compteurs périmés : registre 146 → 151 sources, palette 185 → 194 éléments) sur `api.rst` et `gui_tools.rst`, corrigés et remesurés au cran 5 ; cliquet 0 nom faux ; build 0 warning. La bibliothèque bouge encore sans commit (autre session) : rejouer le banc complet avant de déclarer l'état vert.
- **BUGS_LIB.md** : défauts de la bibliothèque signalés, non corrigés ici (la loop doc ne code pas la lib).

## 2. Une itération

1. Lire `ROADMAP_DOC.md`, la fin de `JOURNAL_DOC.md`, `BUGS_LIB.md`, puis `py -3.13 tools/banc_doc.py --resume` (si l'état déclaré et le banc divergent, le banc a raison). Python 3.12 absent : utiliser `py -3.13`.
2. Prendre le premier item ouvert ; vérifier l'existant (grep dans `docs/source`) avant d'écrire, ne dupliquer aucune page.
3. Forme : celle de `docs/source/quickstart.rst` (à quoi ça sert → exemple copiable → sortie réelle → table de personnalisation → variante exécutée → pièges → renvois). Français, style direct, public ingénieur énergie.
4. Tout import et tout exemple **exécuté** avec `PYTHONPATH=../EnergySystemModels/src` ; sortie recopiée telle quelle. Aucune valeur physique sans source.
5. Mesures obligatoires :
   - `py -3.13 tools/banc_doc.py --page docs/source/<page>.rst` : **aucun recul de cran** ;
   - `py -3.13 -m sphinx -b html -W --keep-going -q docs/source docs/_build/html` : rc = 0 (0 warning) ;
   - `py -3.13 -X utf8 tools/etat_doc_par_classe.py --sec` : aucun recul ; puis sans `--sec` pour écrire l'état dans `EnergySystemModels/sprint/sources-a-fournir-et-etat-doc-fr-par-classe-2026-12-05.md/.html`.
6. Commit **par pathspec** (`git commit -m "…" -- <fichiers>`), avec `banc_doc.json`, `ROADMAP_DOC.md` et l'entrée de `JOURNAL_DOC.md` (unité, fait, banc, build, suivant) ; push sur `main`. Côté bibliothèque, committer seulement les deux fichiers `sprint/sources-a-fournir-et-etat-doc-fr-par-classe-2026-12-05.*`.

## 3. Pièges

- **Index pré-stagé par une autre session** : 557 fichiers `scratchpad/*` et `inventaire_modeles.json`. Ne **jamais** faire `git add .`, `git add -N .` ni `git commit` sans pathspec.
- **Bibliothèque en lecture seule** : ne jamais modifier `EnergySystemModels/src` ni `test/`. Un défaut trouvé → `BUGS_LIB.md` ; un écart à une référence → demande dans `EnergySystemModels/sprint/demande-loop-doc-fr-*.md`.
- **Banc, règle `API_FICTIVE`** : la chaîne `energysystemmodels.` dans un bloc Python met la page au cran 1. Importer par les noms publics : `from energysystemmodels import adapters, results`.
- **Figures** : fonctions `generate_*` dans `docs/generate_model_plots.py`, appelées dans `main()` ; valeurs de la page vérifiées par `assert`. Relire le PNG (chevauchements de texte).
- **Mémoire faible** (1-3 Go libres) : une commande tuée faute de mémoire ne se relance pas sans l'accord de Zoheir.
- Ne pas toucher `docs/source/011-cee/index.rst` (découpage par une autre session) ni à PinchAnalysis.
