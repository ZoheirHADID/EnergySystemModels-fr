# Feuille de route du guide — état déclaré

> Source de vérité de la documentation, étape 4 de `/loop-energysystemmodels` (loop séparée
> supprimée le 23/12/2026). L'état **mesuré** vit dans
> `banc_doc.json` (`py -3.12 tools/banc_doc.py --resume`). **Quand les deux
> divergent, le banc a raison.**
>
> Ce document est un **état**, pas un journal : ce qui est fait se retire ou passe
> à `fait`. L'historique est dans `JOURNAL_DOC.md`.

## Ce que le guide doit être

1. **Vulgariser** — le lecteur est un ingénieur énergie, pas un développeur de la
   bibliothèque.
2. **Donner du code exemple exploitable et personnalisable** — l'exemple se copie
   et tourne ; la page dit quels paramètres changer, dans quelle plage, et ce que
   ça produit.
3. **Montrer l'IHM `PyqtSimulator`** — pour ceux qui ne passeront jamais par
   Python.

## État mesuré au 2026-12-06

> Mesure fraîche du banc après les unités « moteur de Gicquel » puis « les quatre
> pages en recul » (`py tools/banc_doc.py --resume`). Les lignes ci-dessous sont la
> **mesure**, pas une déclaration.

| Mesure | Valeur |
|---|---|
| Pages `.rst` au banc | **161** (toutes mesurées, 2026-12-08) |
| Cran 5 (`personnalisable`) | **127** (2026-12-08) |
| Cran 4 (`figure réelle`) | **0** (2026-12-08) |
| Cran 2 (`exécuté`) | **0** |
| Cran 1 (`plante`) | **0** |
| Cran 0 (prose / index / extraits) | 34 |
| Pages en **recul** | **0** |
| Build Sphinx | **0 warning, 0 error** (`sphinx 9.1.0`, `-W --keep-going`) |
| Modèles **sans aucune page** | **0** (sur 165) — 15 au départ |

Le 2026-12-06, cinq pages ont été remontées : `combustion_moteurs` (2 → 5),
`vanne_generique` (2 → 5), `guide_audit_facture` (2 → 5),
`melangeur_flash_stockage` (2 → 5), `buildingrc` (2 → 5) et
`series_chronologiques` (**1 → 5**, elle plantait). **Aucune page ne recule plus**,
et aucune ne reste au cran 1 : c'est la première fois que ces deux conditions sont
réunies.

`purger_disparues()` a été ajouté à `tools/banc_doc.py` : le banc gardait en
mémoire les pages supprimées du guide et les comptait comme des reculs.

## État mesuré au 2026-09-27

| Mesure | Valeur |
|---|---|
| Pages `.rst` au banc | 84 |
| dont pages de prose / index (cran 0) | 18 |
| Blocs `python` | 217 |
| Pages référençant au moins une figure | 19 |
| Pages mesurées par exécution | 8 |
| Cran 5 (`personnalisable`) | **1** — `quickstart.rst` |
| Cran 4 (`figure réelle`) | 6 |
| Cran 2 (`exécuté`) | 1 |
| Cran 1 (`plante`) | 5 (les 5 pages `usage/` restantes) |
| Pages non encore mesurées | 54 |
| Build Sphinx | **0 warning, 0 error** |

**`quickstart.rst` est la page de référence pour la forme** : à quoi ça sert →
exemple copiable → sortie réelle → table de personnalisation → **variante
exécutée** → pièges nommés → renvois. Les autres pages s'alignent sur elle.

## Couverture réelle du corpus — mesurée le 2026-09-27

`py -3.12 tools/inventaire_modeles.py` lit les classes de la bibliothèque par
analyse syntaxique et confronte l'inventaire au guide :

| Mesure | Valeur |
|---|---|
| Modèles (classes avec `calculate`) | **133** |
| cités par au moins une page | 74 |
| **sans aucune page** | **59** |
| enveloppés par un nœud `PyqtSimulator` | 103 |
| levant une exception nommée (domaine de validité à dire) | 69 |
| exposant une méthode de tracé | 28 |

Par paquet : `ThermodynamicCycles` 103 modèles dont **52 sans page**, `AHU` 18
dont 4, `Separation` 3 dont 3, `HeatTransfer` 4, `Facture` 3 et `Electrical` 2
couverts.

**La méthode est désormais celle-ci, et elle est inscrite dans la boucle** : lire
la classe (fiche de lecture, étape 6.0), documenter le modèle, proposer les
exemples qui l'**éprouvent** — cas nominal, variante, et cas limite que le modèle
refuse —, schématiser son paramétrage. Le corpus se traite modèle par modèle, pas
page par page.

## A. Assainir ce qui est faux

- `fait` (2026-09-28 — plus aucune page au cran 1) **A1 — API inexistante dans `docs/source/usage/`**. Traitement
  retenu : ces pages deviennent un **parcours de lecture** (prose courte +
  renvois `:doc:` vers les chapitres), pas un second guide d'API.
  - `fait` `section-1-achat-facturation.rst` (2026-09-27) : 309 lignes d'API
    inventée (`TURPEProfil`, `TURPECalculateur`, `calculer_cout_annuel`…)
    remplacées par un aiguillage « votre question → la page qui y répond », les
    quatre calculateurs réels du paquet `Facture` et le cadre commun à toute
    facture. Cran 1 → 0. `usage.rst` remis d'accord avec lui (mention du
    `Modèle RC` inexistant retirée).
  - `fait` `section-3-transformation.rst` (2026-09-28) : 5 blocs d'API inventée
    (`RefrigerationCycle`, `HeatPump`, `Evaporator(surface_echange_m2=…)`…)
    remplacés par un aiguillage vers `002-thermodynamic_cycles`, 13 imports
    vérifiés par exécution. Cran 1 → 0. Le 6e bloc (cycle R134a assemblé
    composant par composant, API réelle mais jamais exécuté) est retiré : voir
    B-chiller ci-dessous.
  - `fait` `section-6-financement-subvention.rst` (2026-09-28) : 7 blocs d'API
    inventée (`IsolationCombles`, `FenetresPerformantes`, une classe par fiche,
    et 5 fiches `BAT-TH` **qu'aucun code n'implémente**) remplacés par un
    aiguillage vers `011-cee`, le décompte mesuré (33 fiches : 25 IND-UT, 4 IND-BA,
    2 IND-EN, 2 TRA-EQ) et un avertissement « aucune fiche résidentielle ou
    tertiaire ». Cran 1 → 0.
  - `fait` `section-2-donnees-production.rst` (2026-09-28) : 11 blocs dont 9
    d'API inventée (`PVSystem`, `ShadingProfile`, `OpenWeatherMapClient`,
    `MeteoCielClient`, `DJUCalculator`) remplacés par un aiguillage vers
    `008-meteo` et `009-pv-solaire`, avec ce que chaque module exige (réseau, clé
    d'API, PVGIS) — mesuré dans le code. Cran 1 → 0.
  - `fait` `section-4-distribution.rst` (2026-09-28) : aiguillage vers 001, 004,
    005. Mesuré et dit : `PlateHeatTransfer` est une **convection naturelle sur
    plaque plane**, pas un échangeur à plaques ; l'aéraulique a ses propres
    `StraightPipe`/`EdgedBend`, à `FluidPort`. Cran 1 → 0.
  - **Correction transverse** : `energysystemmodels` **existe** (noyau de calcul :
    `SystemModel`, solveurs, planification — `src/energysystemmodels/`), seuls ses
    sous-modules métier n'existent pas. Les notes « ce paquet n'existe pas » de
    `section-1`, `section-3` et `section-6-autres` corrigées le 2026-09-28.
  - `fait` (2026-11-26, cran 5, 5 blocs) **E-noyau** : `docs/source/noyau_calcul.rst`
    (« Calcul sans interface — `energysystemmodels.service` », rubrique Référence) :
    fiche de lecture (`solve`, `parse_model`, `capabilities`, `SystemModel`,
    `ServiceError` et ses 4 codes), scène « Pompe et vanne d'équilibrage » calculée
    (20,18 m³/h, 30,38 m, 39,0 kPa), variante tronçon décrit à la main (234 726 Pa en
    DN100, accord 0,01 % avec `StraightPipe`), 6 cas limites, pièges (m³/h converti à
    1 000 kg/m³ → `BUGS_LIB.md`). Reste éventuel : solveurs aérauliques, planification.
  - `fait` `section-5-usages-finaux.rst` (2026-09-28) : aiguillage vers 003, 006,
    007. `RC_Model` / `RC_Model_Advanced` remplacés par le **vrai** modèle
    `AHU.Building.BuildingRC` (deux nœuds `T_int`, `T_mur`) ; `GenericAHU`
    corrigé — il n'existe pas de classe de ce nom, les CTA complètes sont
    `AirRecyclingAHU` et `AirRecoveryAHU` (`from AHU.GenericAHU.<...> import
    Object`). Cran 1 → 0.
    Table de correspondance vérifiée dans
    `SPRINT_BACKLOG_doc_imports_cleanup.md`. `section-6-autres.rst` est déjà
    propre.
  - Nota : le nom `energysystemmodels.` peut légitimement apparaître **en prose**
    pour dire qu'il n'existe pas (`api.rst`, `section-1`). Le cliquet F3 ne doit
    donc porter que sur les blocs de code, comme le banc.
- `fait` **A2 — `quickstart.rst`** : cran 1 → **cran 5** (2026-09-27). Page
  réécrite sur l'API réelle, 4 blocs exécutés, sorties réelles publiées, table
  de personnalisation des 8 entrées du mur composite, variante exécutée
  (isolant 5 → 12 cm : −53,6 % de flux), deux pièges d'attributs nommés, unités
  entrées/ports distinguées, chemins de machine retirés.
- `fait` **A3 — plus aucun chemin de machine, plus aucune voie « clone »**
  (2026-09-27). Les 9 occurrences de `A:\OneDrive\_Github_\…` ont disparu de
  `README.rst`, `quickstart.rst`, `contributing.rst`, `gui_tools.rst` et
  `translate_docs.py` (chemins désormais déduits de l'emplacement du script, avec
  surcharge par `ESM_DOCS_FR` / `ESM_DOCS_EN`).
  **Décision structurante, donnée par l'utilisateur** : le dépôt source GitHub est
  **privé**. Un lecteur ne peut donc ni le cloner ni y ouvrir une issue. La seule
  voie que le guide montre est `pip install energysystemmodels` ; toute
  instruction en `git clone`, `PYTHONPATH=src` ou `pip install -e .` est retirée,
  ainsi que les liens vers le dépôt et son traqueur.
  Restent des chemins **relatifs** dans les pages destinées au mainteneur du guide
  (`contributing.rst`, section « Générer les schémas » de `gui_tools.rst`) : c'est
  volontaire, ils ne désignent aucune machine.
- `fait` **A4 — ce que publie PyPI** (mesuré le 2026-09-27) : le paquet
  `energysystemmodels` existe, versionnement **calendaire**, dernière version
  `20260924003`. La roue (1,73 Mo) contient **tous** les paquets de premier niveau
  — `AHU`, `CEE`, `Distillation`, `Electrical`, `Facture`, `HeatTransfer`,
  `IPMVP`, `MeteoCiel`, `NodeEditor`, `OpenWeatherMap`, `PV`, `PinchAnalysis`,
  `PyqtSimulator`, `Separation`, `ThermodynamicCycles`, `TkinterGUI`,
  `energysystemmodels` — **y compris l'IHM et ses 35 scènes**. Donc
  `pip install energysystemmodels` puis `python -m PyqtSimulator` suffit : la
  consigne « PyqtSimulator est fourni par le dépôt source » est fausse et doit
  disparaître partout où elle traîne (`README.rst`, `gui_tools.rst`).
  Reste à vérifier : `conf.py` annonce `version = 0.1.23 / release = post9`, sans
  rapport avec le versionnement calendaire publié.
  Corollaire du dépôt privé (cf. A3) : **PyPI est le seul canal d'accès** du
  lecteur à la bibliothèque, et `pip show energysystemmodels` le seul moyen de
  connaître sa version.

- `fait` (2026-11-22 : 30 imports exécutés, 0 échec ; cran 4) **A5 — `api.rst` publiait au moins un import faux** (mesuré le
  2026-09-27, cran 1) : `from ThermodynamicCycles.HEX import NUT_HEX` lève
  `ImportError`. C'est la page qui prétend recenser les **points d'entrée réels** :
  un import faux y coûte plus cher qu'ailleurs. Le décompte complet des lignes en
  échec est dans `JOURNAL_DOC.md` du 2026-09-27.

**Corrigé au passage dans l'audit de 2026-07-04, à ne pas rouvrir :**

- l'occurrence `energysystemmodels.` de `api.rst` est une **note explicative
  légitime** (« les modules s'importent **sans** ce préfixe ») — ce n'est pas un
  défaut ;
- les maquettes PV `009_pv_plot_production.svg` / `009_pv_plot_orientation.svg`
  que `generate_example_plots.py` sait produire **ne sont ni présentes dans
  `docs/source/images/` ni référencées** par `009-pv-solaire/index.rst`. Le vrai
  manque du PV est ailleurs : la page n'a aucune figure et ses 5 blocs ne sont pas
  mesurés (dépendance réseau PVGIS).

## B. Amener les pages au cran 5

Ordre d'utilité pour le lecteur. Chaque page : forme de vulgarisation complète
(étape 6 de la boucle), table de personnalisation, **variante exécutée**, figure
réelle si le modèle en a une.

- `fait` **B1 — `002-thermodynamic_cycles`** (banc du 2026-11-24 : toutes les pages à exemples au cran 5).
  Modèles d'une même page restés sans variante propre (à reprendre si un lecteur en a besoin) :
  distributeurs DCV ; MultiEffectEvaporator, ReverseOsmosis, MSF, SprayDryer ; Absorber, Desorber,
  AmmoniaWater ; capteur solaire ; FuelCell, Reformer, Gasifier ; diagramme T-S, Merkel/Oldham, flowsheet.
- `fait` **B2 — `004-hydraulic`** (banc du 2026-11-24 : toutes les pages à exemples au cran 5 ; L1 et L2 du handbook
  intégrés à `TA_valve` et `perte_pression_lineaire`). Modèles d'une même page restés sans variante propre :
  ThickGridPlate, ConvergingTee, RectangularButterflyValve, DarbyMethod3K. À reprendre : le piège « rebrancher
  empile les débits » (`detach_port`) dans `ports_connexions.rst`.
- `fait` **B3 — `003-ahu_modules` (7 pages)** : `cta_air_neuf`, `generic_ahu` et `air_humide` cran 5 (2026-11-22) (manquent table de personnalisation + variante exécutée).
- `fait` (mesuré cran 5 au banc le 2026-11-22) **B4 — `010-achat-energie` (10 pages)**.
- `fait` (7 pages au cran 5 au banc le 2026-11-22) **B5 — `011-cee`** — reste éventuel : un exemple exécutable par fiche : découper par
  secteur (IND-UT / IND-BA / IND-EN / TRA), un exemple exécutable par fiche.
- `fait` **B6 — `001-heat_transfer`, `005-aeraulic`, `012-electrical`, `006-pinch_analysis`, `007-ipmvp`,
  `008-meteo`, `009-pv-solaire`** : toutes au cran 5 au banc du 2026-11-24 (resynchronisé : la ligne était
  restée « à faire »). `transfert_chaleur.rst` (rattaché à `001-heat_transfer`) au cran 5 le 2026-11-24.
- `fait` **B7 — pages transverses** : `usage/section-6-autres.rst` et `api.rst` au cran 5 le 2026-11-24. **Banc du 2026-11-24 : les 108 pages à exemples sont au cran 5** (30 pages de prose / index au cran 0). Suite : section L (demandes du handbook), puis C / D / H4.

### Comportements à dire au lecteur (vérifiés)

- **Le paquet s'écrit `SONALGAZ`** dans le code (`Facture.SONALGAZ_Elec`,
  classe `Sonalgaz_Elec`), pas « Sonelgaz » : l'orthographe fautive traînait dans
  l'ancienne `section-1` et ne donne aucun import valide.

- **Les débits alternatifs sont des entrées.** `Source.calculate()` remet
  `F_kgh`, `F_m3h`, `F_Sm3h`, `F_m3s`… à `None` après avoir rempli `df`
  (`Source.py`, « réinitialiser les débits ») : on peut saisir le débit dans
  l'unité qu'on veut, mais après calcul ces valeurs se lisent dans `df`, pas sur
  l'objet. Ce n'est pas un bug, c'est à écrire dans chaque page concernée.
- **Entrées en unités usuelles, ports en SI** : `Pi_bar = 5.0` bar donne
  `Outlet.P = 500000` Pa et `Outlet.h` en J/kg. Mesuré.

## C. Le parcours de lecture

- `fait` (2026-12-10 : 20 questions dans `usage.rst` mènent droit à la page ; 112 pages de chapitre sur 150 citées par le parcours, 45 avant, les autres sont listées par l'index de leur chapitre) **C1 — `index.rst` + `usage.rst` + les pages `usage/`** : un lecteur
  qui arrive sans rien connaître doit trouver sa page en deux clics. Les pages
  `usage/` deviennent des renvois commentés vers les pages module (cf. A1).
- `fait` (2026-12-10 : section « Relier deux composants », chiffres remesurés, page exécutée sur le paquet PyPI `202612090014` ; interface publiée en panne signalée) **C2 — `quickstart.rst`** : après A2, en faire une vraie prise en main
  de 10 minutes, avec un exemple qui tourne et sa sortie réelle.

- `fait` (2026-11-23, cran 5 ; variante « cycle assemblé à la main » exécutée, mêmes EER/COP que `Chiller`) **B-chiller — `002-thermodynamic_cycles/chiller.rst`** (cran 4) : y
  accueillir, exécuté, le cycle assemblé composant par composant (Evaporator →
  Compressor → Desuperheater → Condenser → Expansion_Valve, R134a) retiré de
  `usage/section-3` le 2026-09-28, comme variante « à la main » du `Chiller`
  calculé d'un bloc ; plus la table de personnalisation (cran 5).

## D. L'IHM PyqtSimulator

- `fait` **D1 — `gui_tools.rst`** (banc : page de développement, 3 extraits,
  imports vérifiés — plus aucun bloc qui plante). Fait : lancement corrigé,
  dépannage sans `PYTHONPATH`, palette annoncée à 140 éléments (mesuré) ; le
  **nœud inventé** « Réchauffeur » (`ThermodynamicCycles.Components`,
  `OP_NODE_HEATER` qu'aucun nœud n'emploie) est remplacé le 2026-09-28 par
  l'extrait intégral de `nodes/heating_coil.py`, la base `CalcNode` au lieu de
  l'alias `ESMNode`, l'extrait à deux sorties attribué à `nodes/splitter.py`,
  l'opcode réel `OP_NODE_HEATING_COIL = 200`.
  Palette décrite depuis `CALC_NODES` par `interface/noeuds` (185 nœuds, tous rattachés à une page sauf `AirOutput`).
  Clos le 2026-12-10 : page réécrite pour l'utilisateur (premier calcul, statuts, Bouclage, pièges), partie
  développeur déplacée dans `interface/creer_un_noeud`.
- `fait` (2026-12-10 : `docs/generate_scene_exports.py` et `tools/scenes_exemple.py` ; noms des nœuds
  sous les symboles, cadre ajusté ; huit schémas posés dans six pages de modèles) **D2 — figures de scènes réelles, par export headless** — recette
  **vérifiée le 2026-09-27** : `QT_QPA_PLATFORM=offscreen`,
  `CalculatorSubWindow().fileLoad(<scène>.json)`, puis
  `scene.grScene.render(...)` dans un `QSvgGenerator` (SVG) ou un `QImage` (PNG),
  avec `grScene._suppress_background = True`. C'est le chemin de code des actions
  « Exporter la scène en SVG… » / « Exporter le rendu en PNG… » de
  `calc_window.py`, moins la boîte de dialogue.
  Mesuré sur `json/1 - Cycles thermodynamiques/Rankine - cycle vapeur.json` :
  6 nœuds, 5 arêtes, boîte 2071×204 px, SVG 33 ko + PNG 23 ko.
  **Deux pièges mesurés** : Qt exige un chemin Windows (`C:\…`) — un chemin de
  style `/tmp/…` échoue silencieusement (`img.save()` renvoie `False`) ; et
  `calc_sub_window.py:37` écrit `pyqtsimulator_runtime.log` dans le **répertoire
  courant**, fichier suivi par le dépôt bibliothèque s'il s'y trouve — le
  générateur doit donc s'exécuter depuis un répertoire temporaire, jamais depuis
  `$LIB` ni `$LIB/src`.
  Livrable : `docs/generate_scene_figures.py` dans ce dépôt, qui exporte une scène
  nommée par thème vers `docs/source/images/scene_<thème>_<scène>.svg`, et les
  pages module qui s'en servent comme **schéma du modèle**.
- `fait` (2026-12-10 : 117 scènes livrées, une page chacune dans `interface/scenes/`) **D3 — 35 scènes disponibles** dans
  `$LIB/src/PyqtSimulator/json/` (`1 - Cycles thermodynamiques`,
  `2 - Froid et cryogenie`, `3 - Hydraulique`, `4 - Composants et utilites`) :
  choisir celles qui illustrent un chapitre, et ne jamais inventer un graphe qui
  n'existe pas.

## E. Modules réels sans page

À confronter à `ls $LIB/src` : `Distillation`, `Separation`, `Combustion`,
`Electrical`, `Facture` au-delà du TURPE… Commencer par ceux qui ont des tests
dans `$LIB/test/` — un test donne un exemple déjà validé.

Inventaire du 2026-11-26 (`tools/inventaire_modeles.py --sans-page`) : **6 modèles
sans page**, traités un par tour dans cet ordre :

- `fait` (2026-11-26, cran 5, 3 blocs + figure `plot()`) **E1 —
  `Combustion.FuelOil_Boiler_Efficiency`** → `002-thermodynamic_cycles/chaudiere_fioul.rst` :
  fiche de lecture, cas nominal 69 MW (η PCI 94,528 %, PCS 87,754 %),
  variante 2 MW tubes de fumées (O₂ 5 → 3 %, fumées 220 → 120 → 40 °C), 6 refus.
  Titre de `plot()` hérité du solide → `BUGS_LIB.md`.
- `fait` (2026-11-26, cran 5, 3 blocs rejoues) **E2 — `Combustion.SolidFuel_Boiler_Efficiency`**
  → `002-thermodynamic_cycles/chaudiere_biomasse.rst` : fiche de lecture, cas du
  cas nominal 100 MW (η PCS 93,97 %, η PCI 107,91 % en condensation),
  variante 2 MW (humidité 30 → 50 %, condenseur à 50 °C), 8 refus exécutés.
  Renvoi depuis `chaudiere_fioul`.
- `fait` (2026-11-26, cran 5, 2 blocs + figure) **E3 — `Hydraulic.Manifold`**
  → `002-thermodynamic_cycles/collecteur_distributeur.rst` : collecteur DN 100 à
  six piquages DN 25 (2,4 kg/s, 80 °C), écart de répartition 0,11 % à charges
  égales, **37,2 %** et dernier circuit à −37 % quand un circuit s'encrasse
  (ζ 30 → 90), 9 refus vérifiés, table de personnalisation, figure
  `002_collecteur_repartition.svg`, renvoi vers la vanne d'équilibrage.
- `fait` (constaté le 2026-12-10, cran 5 : `regulation_pid`, `separation`, `guide_audit_facture`) **E4 — `Signals.AdaptivePIDController`**
  (scène « départ chauffage PI adaptatif »), **E5 — `WastewaterAeration`**,
  **E6 — `Facture.EnergyBill`**.

## F. Outillage du guide

- `fait` **F1 — `tools/banc_doc.py`** : banc documentaire, crans 0 à 5, état dans
  `banc_doc.json`, incrémental (`--static`, `--page`, `--all`, `--resume`),
  exécution en sous-processus, code de sortie 1 en cas de recul. Deux règles
  ajoutées le 2026-09-27 :
  - le **cran 0 est hors échelle** : retirer d'une page ses exemples faux pour en
    faire une page de prose est un progrès, pas un recul (mais une page qui avait
    des exemples qui tournaient, cran ≥ 2, et les perd recule bel et bien) ;
  - un bloc annoncé comme **extrait** de source (« extrait », « squelette »,
    « signature ») n'est pas exécuté, mais **ses lignes d'import le sont** : un
    extrait a le droit d'être incomplet, jamais de citer un module qui n'existe
    pas. Une page qui n'a que des extraits est une page de développement, hors
    échelle. Ne marque pas « extrait » un bloc qui devrait être un exemple.
- `fait` **F2 — `tools/inventaire_modeles.py`** : inventaire mécanique des
  modèles (analyse syntaxique, sans import donc sans CoolProp). Pour chaque
  modèle : import réel, objet, entrées avec défaut et unité, sorties calculées,
  index du `df`, exceptions levées, sources citées, méthode de tracé, nœud
  `PyqtSimulator`, pages qui le citent. `--fiche`, `--sans-page`, `--paquet` ;
  état dans `inventaire_modeles.json`. C'est **la première moitié de la fiche de
  lecture** de l'étape 6.0 de la boucle.
- `fait` **F6 — `tools/etat_doc_par_classe.py`** (2026-12-08, demande de l'utilisateur) :
  met à jour, **à chaque itération**, les colonnes « Documentation FR » et
  « Illustration FR » de l'état des lieux par classe
  (`EnergySystemModels/sprint/sources-a-fournir-et-etat-doc-fr-par-classe-2026-12-05.md`
  et sa page `.html`, régénérée par `sprint/md2html_sources_par_classe.py`), depuis
  `banc_doc.json` et les pages. Complète = cran ≥ 4, une figure, un encadré de
  validation. Ne touche à aucune autre colonne. **Étape obligatoire de fin
  d'itération**, après la mesure au banc et avant le commit (commit du rapport par
  pathspec dans le dépôt de la bibliothèque, `sprint/` seulement).
  Mesure du 2026-12-08 : ✅ 247 complète · 🟡 53 partielle · ❌ 131 absente
  (dont une majorité d'exceptions, de classes internes et du noyau `energysystemmodels`)
  · 54 sans objet.
- `fait` (2026-12-10 : liste F6 relue, il ne reste que des classes internes) **F7 — classes réelles sans page** (lister avec l'outil F6) : une classe
  par tour, fiche de lecture + nominal / variante / refus. Fait : `Fan.Object`,
  `SteamLine.Object` (2026-12-08), `DoublePipe` (2026-12-10, `002-thermodynamic_cycles/echangeur_double_tube`),
  `part_load.GroupeFroidChargePartielle` (2026-12-10, `002-thermodynamic_cycles/groupe_froid_charge_partielle`).
  `avant_projet.Batiment` (2026-12-10, `003-batiment/avant_projet`). `SegmentedTubeCondenser.Object` et
  `SegmentedTubeEvaporator.Object` (2026-12-10, `002-thermodynamic_cycles/echangeur_tubes_segmentes`).
  `EnergyBill.Object` : déjà documenté (`guide_audit_facture` 10.3.7). `network.ConstantPowerPumpElement`,
  `PiecewisePumpElement`, `PowerCurvePumpElement` (2026-12-10, `004-hydraulic/pompe_reseau`). `network.ControlledValveElement`,
  `EmitterElement`, `PressureBreakerElement`, `HeadLossCurveElement` (2026-12-10,
  `004-hydraulic/vannes_regulation_reseau`). `PlateVDI.PlateGeometry` (2026-12-10,
  `002-thermodynamic_cycles/echangeur_plaques`). `TransientNetwork.ReseauTransitoire` (2026-12-10,
  `001-heat_transfer/reseau_transitoire`). `CondensationCalandre.CondensationCalandreDesign` (2026-12-10,
  `002-thermodynamic_cycles/condenseur_calandre`). `network.HeatExchangeElement` (2026-12-10,
  `004-hydraulic/temperatures_reseau`). `ThermalNetwork.ExteriorSurfaceConvection`,
  `convection_exterieure.ConvectionDOE2` (2026-12-10, `001-heat_transfer/convection_vent`). `enveloppe.ParoiOrientee` /
  `MasseInterne` (2026-12-10, `003-batiment/enveloppe_orientee`). `WorkingPairs_NH3LiNO3.NH3LiNO3Pair`
  (2026-12-10, `002-thermodynamic_cycles/absorption_froid_negatif`). `TwoStreamPinchBalanceHEX`
  (2026-12-10, `002-thermodynamic_cycles/echangeur_pincement`). `dynamics.FirstOrderLag` /
  `PlugFlowDelay` (2026-12-10, `013-simulation-temporelle/retards_mesure`). Liste F6 relue le
  2026-12-10 : il ne reste que des classes internes. `FluidPort.propagation` (`PropagationScheduler`,
  `TwoPortPressureMixin`, `propagation_context`) : 2026-12-11, `004-hydraulic/propagation_pression` (cran 0 → 5). `EvaporativeCrystallizer.ResultatCristallisoir` : 2026-12-11, `002-thermodynamic_cycles/separation`. `registry.Source` / `Citation` : 2026-12-11, `api.rst`. Encadré Validation `PlateHeatTransfer` (Çengel Ex. 9-2) : 2026-12-11, `transfert_chaleur`. Figure `MultiEffectEvaporator` (G4) : 2026-12-11 ; verdict F6 par page, MVR / osmose / MSF / sécheur restent sans figure propre. Figure `MVR` : 2026-12-11. Figure `ReverseOsmosis` : 2026-12-11. Figure `MSF` : 2026-12-11. Figure `SprayDryer` : 2026-12-11 ; les cinq sections de `dessalement_evaporation` ont leur figure. F6 rendu sensible à la section le 2026-12-11 (✅ 290 → 239 : mesure plus stricte, pas un recul de contenu). `hydrogene_piles` : une figure par classe (Electrolyzer, FuelCell, Reformer, Gasifier), 2026-12-11.
- `fait` (relevé du 2026-12-10 : toutes les pages à exemples ont leur encadré, sauf le chapitre verrouillé 006-pinch et deux pages
  sans modèle à valider ; à reprendre seulement si une source manquante est fournie) **F8 — encadrés Validation au format commun** (demande de l'utilisateur,
  2026-12-08) : source → montage → table publié / modèle / écart → ce que disent les
  chiffres → conclusion (modèle : `002-thermodynamic_cycles/pompe.rst`). Une
  validation qui n'en est pas une (source non détenue, test hors sujet) se dit
  telle. Faits le 2026-12-08 : `003-ahu_modules/composant_recuperateur_roue` (ASHRAE 2008 ch. 25 ex. 1), `003-ahu_modules/batteries` (ASHRAE 2021 et 2008, Çengel 2015 ; 1,1 % au plus), `013-simulation-temporelle/simulation_temporelle` (régime final, bilan d'eau), `013-simulation-temporelle/signaux_operations` (calcul à la main), `013-simulation-temporelle/series_chronologiques` (calcul à la main ; `resample` documenté), `013-simulation-temporelle/regulation_pid` (Skogestad 2003 tableau 3, 12 valeurs à 1 % près), `013-simulation-temporelle/coup_de_belier` (Frelin tableau 7 par une scène, 0,20 m sans frottement), `013-simulation-temporelle/chambre_froide` (ASHRAE Refrigeration 2018 p. 13.4-13.5 à −1,2 % ; cycle exact), `013-simulation-temporelle/ballon_stratifie_temps` (deux solutions exactes ; 100 couches conseillées au lieu de 20), `013-simulation-temporelle/bache_niveau` (solution exacte ; Net1 d'EPANET sur 24 h à 44 mm près), `011-cee` `principe`, `date_validite` et `industrie` (417 montants de 32 fiches comparés aux textes ; 91 fiches en vigueur n'y sont plus dites « abrogées »), `011-cee/agriculture` (93 montants de 25 fiches, aucun écart ; nouveau barème AGRI-TH-108 ajouté), `011-cee/reseaux_transport` (1 542 montants de 47 fiches, aucun écart ; 29 fiches supprimées à l'automne 2026 signalées dans tout 011-cee), `011-cee/residentiel` (1 287 montants de 56 fiches en vigueur, aucun écart ; cinq exemples corrigés), `011-cee/tertiaire` (1 598 montants de 54 fiches : 24 écarts, tous sur l'ECS de BAT-TH-116, correction exécutée dans la page), `appoint_electrique_spot` (plages HTA et accise corrigées, prix spot 2025 réels, optimum confirmé par un programme linéaire), `guide_audit_facture` (quatre factures réelles rejouées par `EnergyBill`, 16 codes Sonalgaz comparés aux fiches de la CREG), vannes rejouées après VB6 (`vanne_generique`, `TA_valve`, `regulateur_dp`, `valve_3_voies`, `pompe` : densité relative par défaut, 16 scènes relevées de nouveau), `contrat_gaz` (grilles comparées à 6 délibérations de la CRE : 07/2024 et transport 04/2025 exacts ; TP 2025, grille 2022, stockage 2020-2022 et T4 > 500 MWh/j faux, correction exécutée dans la page), `008-meteo` (3 pages : `degres_jours` contre la fiche Météo-France 2005, chauffage exact sur 1 275 journées, rafraîchissement faux en journée mixte, −40 % sur une semaine d'été, contournement exécuté ; `meteociel` et `openweathermap` déclarées sans modèle à valider), `007-ipmvp` (3 pages : régression de Dodge 2009 p. 460-461 et 494-496 exécutée, exacte à constante libre ; constante imposée : s² +10 %, ddof ; économies sans cas publié, déclaré ; erreur du modèle omise par `incertitude_savings`, ×1,43 sur 60 mois ; 3 entrées BUGS_LIB), `buildingrc` (BESTEST 600/620/900/920 rejoué : 16/16 dans la fourchette ; fourchettes transcrites par la lib, rapport NREL non détenu, dit ; ancien encadré « solution analytique » sans chiffre retiré), `filtre` (aucun cas publié, déclaré ; loi exécutée 96 / 192 Pa ; ancien encadré « Kv + encrassement » faux retiré), `clapet_anti_retour` (Crane A-27/A-28 : battant et soupape exécutés à 2/4/6", écart nul en mode crane ; legacy +5 à +33 % et −50 à −61 %), rejeu `Air_rho_hum` (lib 52a74ab0 : 12 pages air humide rafraîchies par `tools/rafraichir_sorties.py`, capteur d'air passé de « documenté, non corrigé » à validé, 0,8962 pour 0,896), `composite_wall_heat_transfer` (Çengel & Ghajar 2015 ex. 3-2/3-3 relus p. 150-152 et exécutés : 266,16/266 W, 69,25/69,2 W, peaux −2,18/−2,2 et 14,23/14,2 °C), `refroidisseur_evaporatif` (ASHRAE HVAC S&E 2008 ch. 40 Fig. 5 exécutée : twb 15,85/15,8 ; exemple principal imprime enfin ses sorties), `generic_ahu` (ASHRAE 2021 ch. 1 Ex. 4 rejoué par AirRecyclingAHU : t3 19,63/19,5, twb 14,56/14,6 ; piège % volumique vs air sec), `cta_air_neuf` (recul 5 → 2 rattrapé : h vapeur CoolProp lib 9e74f862 ; piège Q_th du df ÷ 1000 ; encadré par composant), `composant_recuperateur_plaques` (ASHRAE HVAC S&E 2024 ch. 26 Ex. 5 p. 26.33 : t2 6,60/6,7, t4 −1,54/−1,7, q 148,6/148 kW ; « 53,5 W » corrigé en kW), `composant_capteur_air` (ASHRAE 2021 ch. 1 Ex. 1 p. 1.12 : h 56,73/56,7, HR 14,0/14 ; v +0,22 % documenté non corrigé, R air sec 287,66 au lieu de 287,042 → BUGS_LIB), `composant_air_neuf` (ASHRAE 2021 ch. 1 Ex. 2 p. 1.12 : W1 4,364/4,38, h1 12,94/13,0, air sec 12,71/12,74 kg/s), `composant_humidificateur` (ASHRAE 2021 ch. 1 Ex. 5 p. 1.15 : t2 21,13/21, vapeur 15,11/15,0 g/s, h_vap 2691,06/2691,07 ; page alignée sur lib 9e74f862), `contrat_electricite` + `guide_audit_facture` (accise : tarif normal et tarifs réduits DGFiP 2026 relus, lib 6a8a9911, exécuté ; recul du guide 2 → 5 rattrapé), `composant_melange` (ASHRAE 2021 ch. 1 Ex. 4 p. 1.14 : 0,742 exact, t3 19,63/19,5, t3* 14,56/14,6), `003-ahu_modules/air_humide` (ASHRAE 2021 ch. 1 Ex. 1 p. 1.12 relu, exécuté : w 6,40/6,5, h 56,73/56,7, RH 14,0/14, v 0,8982/0,896), `ventilateur` (Mérigoux BM 4500 § 3.4 p. 28-29 relu : η 0,73 exact, P arbre 3045 / 3000 W, P moteur 3205 / 3150 W ; 005-aeraulic terminé), `registre_iris` (Pithoud 2019 p. 18 relu sur l'image : IRIS 080 pos. 1, 59,17 / 60 Pa et 30,19 / 30 Pa, exécuté), `contrat_electricite` (section « Simulation PS » de df, lib 3adacb90, exécutée), `contrat_electricite` (hausse_PS_kW de input_Contrat, lib 8a2c900b : section exécutée +500 kW, Δ fixe 16 005 €/an = 32,01 × 500 ; liste des grilles et sorties de get_dataframes remises à jour), `obstruction` (ASHRAE 2001 table CD6-1 p. 34.31 + Ex. 8 : 5 cellules exactes), `effet_systeme` (ASHRAE 2001 Ex. 8 Table 12 p. 34.25 : ED7-2 Co 0,60 exact), `registre_lames` (ASHRAE 2001 table CD9-1 p. 34.32 + Ex. 8 Table 12 : nœuds exacts, interpolation linéaire ; encadré « 2021 ch. 21 » corrigé), `te_aeraulique` (ASHRAE 2001 ch. 34 Ex. 8 Table 12 p. 34.24 : Cb −1,875 / −1,88, Cs 0,102 / 0,10 ; encadré « 2021 ch. 21 » corrigé en 2001 ch. 34), `005-aeraulic/perte_pression_lineaire` (ASHRAE 2021 ch. 21 Ex. 6 p. 21.6 / Table 2 p. 21.7 : 7,61 / 7,7 Pa, −1,2 %, exécuté), `contrat_electricite` (TURPE, demande de Zoheir : lecture des résultats, CMDPS HTA, CTA datée, découpage entre grilles, facturation_fixe, encadré facture réelle au centime ; CTA à cheval → BUGS_LIB), encadrés génériques mis au format : `pompe` (KSB p. 93, points de contrôle ≤ 0,08 %), `004-hydraulic/perte_pression_lineaire` (Crane 7-10 −0,09 %, Çengel 3-8 −0,18 %) — 52 encadrés « l'exemple publié » restants, `raccords_fittings` (Mixer : Çengel 2008 Ex. 6-9 p. 221, 110,00 °F exact ; encadré Modelica sans chiffre remplacé), `turbine` (Varbanov 2004 Table 9 + Fig. 24-25 relues sur image : ≤ 0,06 % pleine charge, ≤ 0,6 % partielle ; encadré au format), `sink` (Moran T-4 p. 525 à 10 bar : v ≤ 0,1 %, T +0,33 K à saturation = écart Moran/IAPWS 1 kJ/kg ; refus passé par logging), `separation` (Seader 2011 Ex. 4.17 p. 167, 5.2 p. 184-185, 5.3 p. 188 : ≤ 0,2 %, nC4 +0,8 % arrondi du livre, huile +6 % non établi), `refrigeration` (Çengel 2008 Ex. 3-10, bilan U₂ 400 kJ exact ; bang-bang sans cas publié, déclaré ; ancien encadré Çengel & Boles ch. 11 non exécuté remplacé), `refrigerant_transcritique` (Liao 2000 : signes corrigés par la lib 04f563fa, 5 points exacts, cran 5 ; VB5 coudes vifs Idel'chik 6.7 répercuté le 09/12), `pompe` (Moran Ex 8.1/8.2, −0,1 %), `pertes_cycle` (Gibbs éq. 3 exacte, partiel ; 56 700 kJ requalifié en calcul), `outils_diagrammes` (Moran Ex 6.1/6.2, Carnot exact ; ratio > 1 accepté → BUGS_LIB), `ng_heating_value` (Dewerdt p. 6, PCS −0,0024 %, code exécuté), `ng_boiler_efficiency` (EN 12953-11/12952-15 rayonnement exact, partiel), `hydrogene_piles` (Gicquel Table 18.1, SOFC +0,18 % ; GT/SOEC requalifiés non calculés), `givrage` (Sahin 1994 Fig. 3, partiel : +1,5 % à 248 K, +56 % à 264 K), `geothermie_solaire` (Chiasson Ex 5.1 −0,0094 K, Kalogirou Ex 4.2 +0,042 %, code exécuté), `froid_absorption` (ASHRAE 2021 ch. 2 Table 8, partiel : X_dil +0,91 pt, COP non calculé), `fluid_source` (Moran T-4, h +0,01 %), `exergie` (Gicquel p. 317, ψ 12,7 % exact), `ejecteur_tour_refroidissement` (Jaber & Webb p. 841-842 exécuté), `echangeurs` (Shah & Sekulic Ex. 3.2, ε 0,736 exact), `echangeur_calandre` (Žukauskas p. 144 exact ; Kern non détenu), `distillation` (Seader p. 369 : Oliver + Ex. 9.6, ≤ 0,06 % ; exact 15,7 déclaré), `detente_distributeurs` (Moran Ex. 5.9, −0,6 °F), `dessalement_evaporation` (Gicquel ch. 17 simple effet, ≤ 0,3 %), `condenseur_evaporateur` (Moran Ex. 8.5, +0,7 %), `compressor` (Moran Ex. 7.12, −0,03 %), `combustion_moteurs` (oxy : Gicquel Table 15.3, 0,01 point ; Gibbs WJD), `collecteur_distributeur` (Idel'chik 7.40, ≤ 3 % à A1' ≤ 1, −26 % à 1,6), `chiller` (Moran Ex. 8.5, COP −0,04 %), `chaudiere_fioul` (classeur EN 12952-15, ≤ 2,3·10⁻⁴), `chaudiere_electrique` (Moran T-2, +0,02 %), `chaudiere_biomasse` (classeur EN 12952-15, style direct), `capteur_signaux` (Çengel A-15, ≤ 0,09 %), `ballon_stratifie` (pas de cas publié ; conduction non conservative trouvée), `reseau_thermique` (Çengel 9-2 et 13-7, style direct), `pipe_insulation_analysis` (Çengel 9-1, corrélation exacte, air à T_amb dit), `corps_parallelepipedique` (encadré + style direct), `regulateur_dp` (source non détenue, déclarée), `resolution_circuit` (Crane éq. 6-24, exact), `serpentin` (Idel'chik 6.2, table exacte, auto −48 %), `sortie_libre` (Idel'chik 11.1, ≤ 0,007), `reduction_section` (Idel'chik 4.9 et 5.23, exact), `orifice` (Crane Ex. 7-12, ≤ 0,10 %), `lit_grains` (Towler & Sinnott Ex. 15.4, +0,10 %), `grille_plaque` (Idel'chik 8.6 et 8.3, ThickGridPlate faux), `entree_conduite` (Idel'chik 3.18, schémas 1-2 décalés), `elargissement_section` (Idel'chik 4.1 et 5.2, exact), `coups_de_belier` (Frelin BM 4 176, ≤ 0,05 m), `clapet_volet` (Idel'chik 4.23, 2 types sur 3 faux),
  `compressor` § VolumetricCompressor (2026-12-19, it. 279 : Carrier 61XWH-ZE 1501, 40 points à 2,7 % rms, COP p. 40),
  `compressor` rendements W2NA (2026-12-19, it. 282 : Meunier 2010 p. 169, ηv 0,826 / 0,82, ηeff 0,788 / 0,784),
  `centrale_air_comprime` page créée (2026-12-19, it. 281 : module VB98 de la bibliothèque, Atlas Copco 2015 ch. 5, 7 grandeurs, condensats +1,5 % déclaré ; scènes régénérées : 178 dont 118 validées, +26 du jour),
  `cuve_discontinue_agitation`, `comptage_mesure` et `012-electrical/moteur_variateur` pages créées (2026-12-22, it. 284 : modules VB101-105 et VB111 de la bibliothèque ; Kern 1950, Roustan 2002, ISO 5167, 31 lignes calculé/publié ; cran 5),
  `centrale_vapeur`, `secheurs` et `solides_manutention` pages créées (2026-12-23, it. 285 : modules VB99, VB100, VB105 et VB113 de la bibliothèque ; cran 5),
  `012-electrical/cables_batterie_eclairage`, `cheminee_four_economiseur` et `chauffage_eau_chaude` pages créées (2026-12-23, it. 287 : modules VB106, VB107, VB109 et VB110 de la bibliothèque ; cran 5),
  `pompes_selection_vide`, `sechoirs_dimensionnement` et `separateurs_cyclones_filtres` pages créées (2026-12-23, it. 288 : modules VB103, VB105 et VB112 de la bibliothèque),
  `filtre_liquide`, `chaudiere_recuperation`, `012-electrical/alternateur`, `reducteur_paliers`, `lit_oxyde_zinc` et `001-heat_transfer/conduite_enterree` pages créées, `comptage_mesure` complétée (débitmètre à bas Reynolds) (2026-12-23, it. 292 : modules VB124 à VB127, VB129, VB130 et VB141 de la bibliothèque ; cran 5 ; 7 scènes ; nœuds 258 → 273),
  `chiller` second cas (2026-12-19, it. 280 : Meunier et al. 2010 tab. 3.19, 5 fluides dont l'eau, COP à 0,015, refoulement à 0,7 K ; renvoi aux scènes Meunier 3.19 / 4.1 / 4.6),
  `valve_3_voies` (ASHRAE S&E 2024 ch. 46 éq. 2),
  `vanne_generique` (ISA ex. 1-2, +3,4 % mesuré),
  `dimensionnement_vannes` (ISA-75.01.01 ex. 1-3),
  `methodes_2k_3k` (recoupement `fluids`, sources
  Hooper/Darby non détenues — à fournir), `te_jonction` (Idel'chik 7.4/7.18/7.20),
  `coudes_tes_singularites` (Idel'chik 6.1/6.7),
  les 5 pages de robinetterie (Crane A-27 à A-29),
  `004-hydraulic/perte_pression_lineaire.rst`
  (Crane 7-10, Çengel 3-8), `004-hydraulic/TA_valve.rst` (tables Kv non validées,
  loi ΔP–Kv contre ISA éq. 1 : +2,8 % à 80 °C). Reste : les autres pages du
  chapitre 004, puis le reste du guide (audit du 2026-12-08 : 107 validations sur
  115 sans un nombre ; une douzaine converties le matin du 08/12).
  **Relevé du 2026-12-10, pages à exemples encore sans encadré** toutes faites le 2026-12-10 : `009-pv-solaire/index`,
  les sept exemples TURPE (`010-achat-energie/exemples/`), `grilles_turpe`. 006-pinch est verrouillé. `012-electrical` fait le
  2026-12-10 (Hofmann 2012 p. 119-120 ; Sumper & Baggini 2012 table 3.6 p. 36).
  `004-hydraulic/grille_plaque` rejouée le 2026-12-10 (lib `b1505e25`, VB7). Nœud
  `TAValveOptim` : page `004-hydraulic/equilibrage_reseau` créée le 2026-12-10 (Petitjean 2000, fig. 3.5 et 5.7).
- `fait` **F9 — une page par scène** (demande de l'utilisateur, 2026-12-08) :
  `tools/scenes_exemple.py` écrit `interface/scenes.rst` (index par famille, état de
  validation de chaque scène) et `interface/scenes/<scène>.rst` (117 pages). Chaque
  page a sa section **Validation** : pour les 59 scènes qui rejouent un cas publié
  (catalogue `EnergySystemModels/test/PyqtSimulator/validation_publications.py`),
  source, énoncé, table publié / scène / écart / tolérance, écart déclaré,
  conclusion — 59/59 dans la tolérance le 2026-12-08 ; pour les 58 autres, la page
  dit qu'aucun article n'est rejoué. Régénérer après tout ajout de scène.
  **Relancé le 2026-12-17 (it. 268)** : la bibliothèque a livré **32 scènes** depuis le 10/12 →
  **150 pages** (118 → 150), **90 scènes validées sur 150** (59 → 90) ; 32 SVG ajoutés ;
  `interface/scenes.rst` régénéré ; banc `--static` 339/339 (154 cran 5, 0 recul) ;
  cliquet 0 nom faux ; build rc 0.
  **2026-12-19 (it. 278)** : 2 scènes Energido Arras (VB89, `le_guilly_2015`) → **152 pages**, **92 validées** ;
  génération complète tuée faute de mémoire (non relancée, consigne de la reprise) : les 2 pages
  par `scenes_exemple.py Energido`, index complété au format du générateur ; banc 341/341, build rc 0.
- `ouvert, côté bibliothèque` **F10 — une scène validée par article pour chaque
  configuration** (demande de l'utilisateur, 2026-12-08) : 58 scènes de démonstration
  sans cas publié, dont **les 19 scènes hydrauliques** (aucune validée). La
  construction des scènes de validation appartient à `/loop-energysystemmodels`
  (`validation_publications.py`) ; le guide reprend chaque nouvelle scène par F9.
- `fait` **F5 — `docs/generate_scene_figures.py`** (cf. D2 : livré sous le nom `generate_scene_exports.py`).
- `fait` (2026-12-15, it. 262 : le cliquet a trouvé `PinchAnalysis.Object` dans `006-pinch_analysis/validations.rst:28`, chemin faux — le module est `PinchAnalysis.PinchAnalysis.Object` (lu par `from PinchAnalysis import PinchAnalysis`) ; corrigé, 0 nom faux, 18 absences dites, exit 0) **F3 — cliquet** : `tools/cliquet_noms.py` vérifie que chaque import, chemin
  pointé ou nom composé cité dans `docs/source/` existe dans la bibliothèque. À lancer à chaque
  itération, avec le banc ; code de sortie 1 s'il reste un nom faux.
- `fait` (2026-12-12, it. 261 : **banc complet mené à son terme**, 302/302 pages, aucun arrêt mémoire ; deux reculs trouvés — `api.rst`, `gui_tools.rst` — dus à des compteurs périmés après les livraisons de la bibliothèque, corrigés et remesurés au cran 5 ; cliquet et build verts) - `fait` (2026-12-10 : relevés de scène contrôlés par `tools/releves_scenes.py`, 27 sur 27 ;
  sorties Python des pages à exemples comparées sans tolérance, six pages corrigées) **F4 — mesure complète** : un tour dédié à `--all` (54 pages non
  mesurées, ~1 min par page).

## H. Les ports — la base, demandée par l'utilisateur (2026-09-27)

Priorité **au-dessus** du reste du corpus : un lecteur qui n'a pas compris ce
qu'un port transporte ne peut lire aucun exemple. Faits relevés dans le code, à
re-vérifier par exécution avant rédaction.

- `fait` (2026-09-28, banc cran 5, 9 blocs) **H1 — page « Ports et connexions »**
  (`docs/source/ports_connexions.rst`, dans le sommaire général après le démarrage
  rapide). Contenu d'origine conservé ci-dessous pour mémoire (nouveau chapitre de concepts,
  placé avant les modèles) :
  - ce que transporte `FluidPort` : `P` (Pa), `h` (J/kg), `F` (kg/s), `fluid`,
    `T`, `S`, `composition` + `composition_basis` (`'mole'` ou `'mass'`,
    **explicite, jamais devinée**), `thermo_backend` ; et ce qu'il **calcule** :
    `rho`, `cp`, `lamda`, `mu`, `T_condensation`, `F_Nm3h` ;
  - le **double sens** de `Fluid_connect(aval.Inlet, amont.Outlet)` : l'état
    descend vers l'aval, la **pression remonte vers l'amont**
    (`inlet.P` → `outlet.P`) — c'est ce qui permet la résolution hydraulique, et
    c'est ce qu'aucun lecteur ne devine. Schéma obligatoire (cf. G).
  - les **cinq natures de matière**, avec un exemple exécutable chacune, et pour
    chacune **quel modèle de propriétés est employé** — c'est ce qui décide de ce
    qu'on a le droit d'en attendre :

    | Nature | Entrée | Modèle de propriétés |
    |---|---|---|
    | corps pur | `fluid='ammonia'`, `'R134a'`, `'water'`… | **CoolProp** (`thermo_backend='coolprop'`) |
    | eau glycolée, saumure | `fluid='INCOMP::MEG[0.3]'` | CoolProp, solutions incompressibles |
    | **gaz humide / fumées** | `set_humid_gas_mixture({'N2':…, 'H2O':…, 'CO2':…, 'O2':…, 'Ar':…})` | **modèle interne, PAS CoolProp** : mélange de gaz parfaits, cp par espèce, `thermo_backend='humid_gas_mixture'` |
    | mélange réel | `set_mixture(composition_mole, phase='auto')` | **Peng-Robinson** interne, fractions **molaires** |
    | solution aqueuse, aliment | `set_solution(composition)` | **Choi-Okos** interne |

    À quoi s'ajoute `set_composition(composition, basis='mass'|'mole')` : la
    composition portée **comme donnée**, sans aucun modèle de propriétés — c'est
    le mode des bilans matière, pour des espèces qu'aucune équation d'état
    détenue ne connaît.

  - **le cas des fumées de chaudière**, mesuré le 2026-09-27 et à documenter en
    propre : fumées de gaz naturel (71 % N2, 14 % H2O, 9 % CO2, 3 % O2, 3 % Ar) à
    120 °C et 5000 Nm³/h → `F` = 1,7679 kg/s, `cp` = 1067,17 J/kg·K,
    `rho` = 0,8844 kg/m³, `rho_Nm3` = 1,2729 kg/Nm³, et surtout
    **`T_condensation` = 52,84 °C**, le point de rosée acide-eau qui décide de
    toute récupération par condensation. Le débit s'y donne indifféremment en
    `F` (kg/s) ou en `F_Nm3h`, le port convertissant par `rho_Nm3`. La
    composition est **normalisée** : on peut la donner en % ou en fractions.
    Seules **cinq espèces** sont connues du modèle (`CO2`, `H2O`, `N2`, `O2`,
    `Ar`) ; toute autre lève désormais `UnknownHumidGasSpeciesError` dès la pose
    de la composition — c'est le **domaine de validité** du modèle, à documenter
    comme tel, avec la voie de repli qu'indique le message d'erreur
    (`set_composition`, composition portée sans modèle de propriétés). C'est le
    cas d'école pour l'item « éprouver le modèle » du squelette de page ;
  - ce qui se passe quand on oublie de connecter, et le piège d'état global
    documenté dans `$LIB/CLAUDE.md` (`Connect._hydraulic_nodes`, `reset_network()`).
- `fait` (2026-09-28, section « La connexion d'air humide » de H1, avec variante
  exécutée à trois consignes) **H2 — page « Ports d'air humide »** (ou section de H1) : `AirPort`
  transporte `F` (air humide, kg/s), `F_dry` (air sec, kg/s), `P` (Pa, défaut
  101325), `h`, `w`, et **calcule** `T` (°C), `RH` (%), `Pv_sat` (Pa).
  `Air_connect` recopie `w`, `P`, `h`, `F`, `F_dry` puis appelle
  `update_properties()`.
  **Unités tranchées par la mesure le 2026-09-27** (`FreshAir` à 30 °C / 50 % HR,
  1000 m³/h) : `h` en **kJ/kg d'air sec** (64,214), `w` en **g/kg d'air sec**
  (13,311), `P` en Pa (101325), `F` et `F_dry` en kg/s (0,320 et 0,316), `T` en °C,
  `RH` en %, `Pv_sat` en Pa. Les libellés du `df` le confirment :
  `Outlet.h (kJ/kg)`, `Outlet.w (g/kgdry)`.
  **Conséquence à écrire en gras dans le guide** : le monde de l'air humide n'est
  **pas** en SI, alors que `FluidPort` l'est (`h` en J/kg — 411606 pour du R134a à
  5 bar / 20 °C, `P` en Pa). Deux familles de ports, deux conventions d'unités :
  c'est la première cause d'erreur d'un facteur 1000 dans un bilan.
- `fait` (2026-09-28, section « Ce que transporte chaque port » de H1 + schéma
  `param_ports_unites.svg`) **H3 — tableau des unités par port**, repris depuis `quickstart.rst`
  (entrées en unités usuelles, ports en SI) et étendu à l'air humide.

- `fait` (2026-12-10 : l'éthane passe, vérifié par exécution ; la page `ports_connexions` le montre) **H4 — limite `set_mixture` + `C2H6`** : dite dans H1 et inscrite dans
  `BUGS_LIB.md` ; retirer l'avertissement de la page quand la bibliothèque la
  corrige (vérifier par exécution).

## I. Index du chapitre hydraulique — demande de l'utilisateur (2026-09-28)

- `fait` **I1 — `004-hydraulic/index.rst`** : liste **exhaustive** des 30 modèles de
  `ThermodynamicCycles.Hydraulic` (+ `Pump`, `Valve3Way`, `Source`/`Sink`,
  `network`, `transient`, `control_valve`, tables Crane), rangés par famille de
  forme, chacun avec son import vérifié, son nœud IHM relevé dans `nodes/` et son
  lien d'explication ; puis la liste des exemples de réseau : pages du guide et
  **17 scènes réelles** de `json/3 - Hydraulique`, avec les modèles relevés dans
  chaque fichier. La page « Propagation de pression et loi des nœuds » est
  **conservée intégralement** (consigne de l'utilisateur) et placée en tête.
- `fait` **I3 — schémas d'assemblage dans `coudes_tes_singularites.rst`** (demande
  de l'utilisateur, 2026-09-28, « comme la vanne TA et le tube droit ») : six
  schémas Source → modèle → Sink (`assemblage_*.svg`, générés par
  `docs/generate_param_diagrams.py`) pour `CurvedBend`, `EdgedBend`,
  `SuddenContraction`, `SuddenExpansion`, `ConvergingTee`, `DivergingTee`. Chaque
  assemblage dessiné a été **exécuté** ; son résultat mesuré est en cartouche.
  Page toujours au cran 5.
- `fait` (2026-09-28 ; figures par `compute_network_curve` + `render_network_figure`,
  `Plot()` étant cassé — `BUGS_LIB.md`) **I4 — courbes de réseau** des six singularités de la page, comme
  `004_TA_valve-courbe-reseau.png` : chaque modèle a une méthode `Plot()`
  (`network_plot.plot_pressure_network`), donc une figure « modèle » légitime, à
  produire par `docs/generate_model_plots.py`.
- `fait` **I1 bis — index hydraulique sans titres** (demande de l'utilisateur,
  2026-09-28) : un seul tableau des 36 modèles, famille en 1re colonne, aucun titre
  de section ; exemples de réseau en rubriques grasses ; toctree caché.
- `fait` **J1 — sommaires : titres de page seulement** (demande de l'utilisateur,
  « à tous les sommaires du guide ») : `:titlesonly:` sur les 19 toctree,
  `html_theme_options = {'titles_only': True}`, `.. contents::` retirés
  (`quickstart`, `ports_connexions`). Titre « Utilisation du module IPMVP » →
  « Mathematical_Models — modèle de référence IPMVP ».
- `fait` **J2 — sommaire uniformisé** (demande de l'utilisateur, 2026-09-28) :
  rubriques « Démarrer », « 1. » à « 7. », « Référence » ; titres de chapitre sans
  numéro ; titres de page en français, sans numérotation héritée ni « & », forme
  « Sujet — Classe » (classe vérifiée à l'import) ; une seule entrée par page (PV,
  CEE : titre surligné) ; chapitre des cycles titré ; nomenclatures distinguées et
  placées en fin de chapitre ; `PlateHeatTransfer` rangé dans le transfert de
  chaleur ; légendes des toctree de chapitre retirées.
- `fait` (2026-09-28 ; cran 1 → 0, page de référence, 4 extraits aux imports vérifiés) **A4 — `007-ipmvp/modeles_mathematiques.rst` plante** (mesuré le
  2026-09-28, première mesure de la page) : bloc 1, `NameError: name 'df' is not
  defined`. Priorité : c'est la seule page au cran 1.
- `fait` **I5 — sommaire hydraulique simple et exhaustif** (demande de
  l'utilisateur, 2026-09-28) : 27 entrées aux titres courts, dans l'ordre donné par
  l'utilisateur (perte linéaire, vanne TA, vanne 3 voies, coude, té, réduction,
  élargissement, propagation, loi des nœuds, résolution) complété par tous les
  modèles existants. Pages découpées : `coudes_tes_singularites` → Coude, Té /
  jonction, Réduction, Élargissement ; `propagation_pression` → Propagation, Loi des
  nœuds, Résolution d'un circuit (exemple série désormais **exécuté et publié**).
  16 pages-fiches générées par `tools/fiches_hydrauliques.py` (relevé du code, sans
  valeur calculée). Plus aucun « à documenter » dans l'index.
- `fait` (2026-09-28 ; 22 schémas par `docs/generate_model_schemas.py`, insérés dans 20 pages) **I6 — schémas SVG de chaque modèle** (demande de l'utilisateur,
  « schématiser pour expliquer les formes, les connexions ») : un schéma
  forme + ports + connexions par page de l'index hydraulique, et un schéma de la loi
  des nœuds.
- `fait` (2026-12-10 : plus aucune entrée *à documenter*, toutes les pages à exemples du chapitre au cran 5) **I2 — pages des modèles marqués *à documenter*** dans l'index (21
  entrées ; fait : `GeneralValve` → `vanne_generique.rst`, `GateValve` → `vanne_isolement.rst`, `CheckValve` → `clapet_anti_retour.rst`, `DpRegulator` → `regulateur_dp.rst`, cran 5, 2026-09-28 ; les autres ont une fiche générée, cran 4) : un modèle par tour, selon le squelette de page ; l'index se met à
  jour à chaque page créée.

- `fait` (2026-09-28) **I7 — icônes PyqtSimulator dans les schémas d'assemblage** (demande de
  l'utilisateur, 2026-09-28) : dessiner Source, Sink et le modèle avec les icônes
  réelles de `src/PyqtSimulator/nodes/icons/`, pour que le schéma du guide
  ressemble à ce que l'utilisateur voit dans l'IHM.

## K. Schémas dans tout le guide — demande de l'utilisateur (2026-09-28)

« Les schémas sont bien faits, bravo. Faire ceci pour tout le guide, même en dehors
de la partie hydraulique. » Même facture que `docs/generate_model_schemas.py` :
composant amont → forme du modèle → aval, **ports réels**, connexions
(`Fluid_connect` / `Air_connect`), **icônes réelles de la palette PyqtSimulator**
(attribut `icon` du nœud), paramètres sous leur nom de code avec leur défaut, et
aucune valeur calculée sauf mesurée. Un chapitre par tour :

- `fait` (2026-09-28 ; cran 2 → 4, 5 valeurs corrigées sur 3 blocs ; reste : table de personnalisation + variante pour le cran 5) **B-CTA1 — `003-ahu_modules/batteries.rst` publie une valeur non
  conforme** (première mesure, 2026-09-28) : `Outlet.h (kJ/kg) 31.000` (ligne 144)
  absent de la sortie réelle — cran 2. Défaut « valeur affichée ≠ sortie réelle »,
  priorité 5 de la boucle : à remettre d'accord avec l'exécution.
- `fait` (2026-09-28 ; cran 2 → 4) **B-CTA2 — `composants_cta.rst`** : sortie mesurée non publiée (cran 2).
- `fait` **J3 — schéma juste après le titre** (demande de l'utilisateur,
  2026-09-28) : `tools/schemas_en_tete.py` (idempotent) a remonté 28 schémas dans
  21 pages sous le titre du modèle illustré ; `tools/fiches_hydrauliques.py` produit
  le même ordre (régénération identique octet pour octet).
- `fait` (2026-09-28 ; 6 schémas à icônes, insérés sous le titre de chaque modèle) **K1 — CTA** (`003-ahu_modules`) : `FreshAir`, batteries chaude et
  froide, humidificateur, récupérateurs, `GenericAHU` ; ports `AirPort`,
  `Air_connect`, icônes `cta_*`. **Unités d'air non SI** à porter sur les schémas
  (h en kJ/kg d'air sec, w en g/kg d'air sec).
- `fait` (2026-09-28 : 8 sorties réelles publiées par `tools/publier_sorties.py` ; 3 pages cran 2 → 4 ;
  défaut du givre inscrit dans `BUGS_LIB.md`) **B-CYC — sorties à publier** (première mesure, 2026-09-28) :
  `pompe.rst`, `detente_distributeurs.rst`, `condenseur_evaporateur.rst` — exemples
  exécutés sans sortie publiée (cran 2). Même méthode que `composants_cta.rst`.
- `fait` (2026-09-28 : 8 schémas — compresseur, turbine, pompe, détendeur,
  évaporateur, condenseur, source, puits ; cycle du groupe froid exporté de la scène
  IHM « Machine frigorifique » par `docs/generate_scene_exports.py`) **K2 — cycles thermodynamiques** (`002-thermodynamic_cycles`) :
  `Source`, `Sink`, compresseur, turbine, pompe, évaporateur, condenseur, détendeur,
  échangeurs, chiller (cycle assemblé).
- `fait` (2026-09-28 : mur composite, tuyauterie isolée, corps parallélépipédique,
  plaque — `param_*.svg`, valeurs calculées par la bibliothèque ; les 4 pages au cran 4)
  **K3 — transfert de chaleur** (`001-heat_transfer`) : mur composite,
  tuyauterie isolée, corps parallélépipédique, plaque — schémas cotés (couches,
  épaisseurs, rayons) sous les noms du code.
- `fait` (2026-09-28 : les 7 modèles aérauliques ont leur page et leur schéma —
  gaine droite, coude, té, registres iris et à lames, obstruction, filtre :
  les 7 pages au cran 5)
  **K4 — aéraulique** (`005-aeraulic`) : gaine droite, coude, té,
  registres.
- `fait` (2026-12-12 : schéma de principe CEE dans `011-cee/principe` ; IPMVP référence/suivi posé dans `007-ipmvp/exemples`, figure calculée par `Mathematical_Models` ; DJU selon l'amplitude dans `008-meteo/degres_jours` ; composantes de la facture T4 dans `010-achat-energie/contrat_gaz` (donut de `ATR_calculation.plot()`) ; prévision du jour dans `prix_spot_prevision` ; flux cumulés et VAN dans `011-cee/rentabilite_projet` ; les pages de fiches CEE n'ont pas de composant à tracer. Suite décidée par Zoheir le 2026-12-12 : figures des classes de `noyau_calcul`) (consigne utilisateur 2026-09-28 : « priorité au contenu,
- `fait` (2026-12-12, it. 247-248 : figure + encadré Validation ; F6 à sec : les 38 classes ✅, 359 complètes au total) **K6 — `noyau_calcul` (38 classes `energysystemmodels.*`)** — décision de Zoheir du 2026-12-12. Illustration posée (rejeu en lot de la scène « Pompe et vanne d'équilibrage » par `service.solve`, 8 ouvertures de vanne) : les 38 passent de « manque : illustration, encadré Validation » à « manque : encadré Validation ». Reste : l'encadré Validation (tests de la bibliothèque qui confrontent le service à l'interface et aux noyaux validés).
- `fait` (2026-12-12, it. 256 : ✅ 370 ; 🟡 3 = les trois classes pinch laissées sur consigne de Zoheir ; `old/*` classées « sans objet » par une règle explicite de l'outil : anciennes versions remplacées, absentes de PyPI, signalées comme telles dans `composant_anciennes_versions`) **K7 — classes 🟡 partielles restantes** (état par classe, 17 le 2026-12-12) — it. 249 : `propagation_pression` reçoit son encadré Validation (3 classes ✅) ; it. 250 : figure dp_max/température dans `dimensionnement_vannes` (2 ✅) ; it. 251 : fiches applicables 2015-2026 dans `011-cee/date_validite` (2 ✅) ; it. 252 : schéma d'appel dans `openweathermap` (1 ✅) ; it. 253 : point de rosée des fumées + encadré Validation dans `ports_connexions` (1 ✅) ; it. 254 : registre des sources + encadré Validation dans `api` (2 ✅ ; page revenue du cran 2 au cran 5, registre passé de 141 à 146 sources côté bibliothèque). Restent 6, dont 3 pinch **laissées** (consigne de Zoheir du 2026-12-01 : PinchAnalysis validé, passer à autre chose) : exceptions et avertissements sans figure dans leur section (pinch `HenCostModel`/`UtilitySpec`/`IsothermalStreamError`) `registry.Citation`/`Source` (page `api`), et trois anciennes versions de CTA (`old/*`, sans exemple exécuté).
- `fait` (2026-12-12, it. 259 : ✅ 403 ; ❌ 4, toutes pinch, laissées sur consigne de Zoheir ; 13 classes internes « sans objet » par règle explicite : nom ou module préfixé par « _ », seulement si aucune page ne les cite ; `SingularityKernel` ajouté au tableau de `noyau_calcul`) **K8 — classes ❌ absentes (55 le 2026-12-12)** — trier : documentables pour l'ingénieur / sans objet (motif écrit dans une page). it. 257 : 5 anciennes batteries `AHU/Coil/old` signalées dans `composant_anciennes_versions` (sans objet) ; it. 258 : 32 classes internes d'`energysystemmodels` décrites dans `noyau_calcul` (section « Sous le service », exemple exécuté SolveRequest → SolveResult). Restent 18 : classes privées (`_…`) et auxiliaires de `network`, `ThermalNetwork`, `Pump`, `TAValveOptim`, `BuildingRC`, `Electrique`, `ExergyBalance`, `stability`, pinch (laissé).
- `fait` (2026-12-17, it. 263 : cran 5, figure détectée, 0 recul) **K9 — `002-thermodynamic_cycles/echangeur_double_tube`** (cran 5 sans figure) : figure `002_double_tube_ua_debit.svg` (`generate_double_tube_plot`) — UA selon le débit froid, laminaire / bande `VDIRangeError` / turbulent ; `assert` sur UA 703,8 W/K et sur le refus.
- `fait` (2026-12-17, it. 264 : cran 5, figure détectée, 0 recul) **K10 — `002-thermodynamic_cycles/echangeur_pincement`** (cran 5 sans figure) : figure `002_pinch_balance_pincement.svg` (`generate_pinch_balance_plot`) — puissance et surface selon le pincement, bascule `internal` → `hot_outlet` entre 18 et 20 K ; `assert` sur la décroissance et les extrémités.
- `fait` (2026-12-17, it. 265 : cran 5, figure détectée, 0 recul) **K11 — `002-thermodynamic_cycles/refrigerant_transcritique`** (cran 5 sans figure) : figure `002_transcritical_co2_popt.svg` (`generate_transcritical_co2_plot`) — pression optimale du CO2 selon tc, kc nul contre kc = 0,2 ; `assert` sur 80,16 / 125,87 et 78,33 / 109,59 bar.
- `fait` (2026-12-17, it. 266 : cran 5, figure détectée, 0 recul) **K12 — `002-thermodynamic_cycles/refrigeration`** (cran 5 sans figure) : figure `002_refrigeration_bangbang.svg` (`generate_refrigeration_bangbang_plot`) — T(t) et état du groupe tout-ou-rien sur 6 h ; `assert` sur −39,95 °C (valeur publiée).
- `fait` (2026-12-17, it. 267 : cran 5, figure détectée, 0 recul) **K13 — `003-ahu_modules/air_humide`** (cran 5 sans figure) : figure `003_air_humide_psychrometrie.svg` (`generate_air_humide_plot`) — diagramme psychrométrique `Air_w`, RH 100/50/20 %, points mer et 1 500 m ; `assert` sur 9,882 et 11,878 g/kg.
- `fait` (2026-12-17, it. 269 : cran 5, figure détectée, 0 recul) **K14 — `010-achat-energie/grilles_turpe`** (cran 5 sans figure) : figure `010_grilles_turpe_mudt.svg` (`generate_grilles_turpe_plot`) — les 9 grilles TURPE MUDT 2018-2026, HP/HC et part puissance `b` ; `assert` sur les 9 dates et 27 valeurs de la page.
- `fait` (2026-12-17, it. 270 : cran 5, figure détectée, 0 recul) **K15 — `010-achat-energie/exemples/exemple_bt_p36_cu_facture_reelle`** (cran 5 sans figure) : figure `010_facture_reelle_decomposition.svg` (`generate_facture_reelle_decomposition_plot`) — décomposition du TTC (fourniture, acheminement, taxes, TVA) et détail CG/CC/CS/CTA/accise ; `assert` sur les 5 montants publiés.
- `fait` (2026-12-17, it. 271 : cran 5, figure détectée, 0 recul) **K16 — `011-cee/industrie`** (cran 5 sans figure) : figure `011_cee_industrie_fiches.svg` (`generate_cee_industrie_plot`) — les 31 fiches en MWh cumac (échelle log), écart 0,5 → 43 000 ; `assert` sur 4 valeurs publiées.
- `fait` (2026-12-17, it. 272 : cran 5, figure détectée, 0 recul) **K17 — `011-cee/tertiaire`** (cran 5 sans figure) : figure `011_cee_tertiaire_fiches.svg` (`generate_cee_tertiaire_plot`) — les 54 fiches en MWh cumac, colorées par famille BAT-EN/EQ/SE/TH ; `assert` sur 4 valeurs publiées.
- `fait` (2026-12-17, it. 273 : cran 5, figure détectée, 0 recul) **K18 — `011-cee/residentiel`** (cran 5 sans figure) : figure `011_cee_residentiel_fiches.svg` (`generate_cee_residentiel_plot`) — les 56 fiches en MWh cumac, colorées par famille BAR-EN/EQ/SE/TH ; `assert` sur 4 valeurs publiées.
- `fait` (2026-12-17, it. 274 : cran 5, figure détectée, 0 recul) **K19 — `011-cee/agriculture`** (cran 5 sans figure) : figure `011_cee_agriculture_fiches.svg` (`generate_cee_agriculture_plot`) — les 25 fiches en MWh cumac, colorées par famille AGRI-EQ/SE/TH/UT ; `assert` sur 4 valeurs publiées.
- `fait` (2026-12-17, it. 275 : cran 5, figure détectée, 0 recul) **K20 — `011-cee/reseaux_transport`** (cran 5 sans figure) : figure `011_cee_reseaux_transport_fiches.svg` (`generate_cee_reseaux_transport_plot`) — les 47 fiches en MWh cumac, colorées par famille RES-CH/EC/TRA-EQ/SE ; `assert` sur 4 valeurs publiées. **Plus aucune page de modèle ou de fiche sans figure** (reste 5 pages transverses : quickstart, annexe pinch, renvois).
- `fait` (2026-12-17, it. 276 : cran 5, figure détectée, 0 recul) **K21 — `quickstart`** (page de référence, cran 5 sans figure) : figure `quickstart_profil_mur.svg` (`generate_quickstart_mur_plot`) — profil de température dans le mur composite, isolant 5 cm contre 12 cm ; `assert` sur R 2,018 → 4,351, flux 148,66 → 68,94 W et −53,6 %.
- `fait` (2026-12-17, it. 277 : cran 5, figure détectée, 0 recul) **K22 — `006-pinch_analysis/limites`** (annexe, cran 5 sans figure) : figure `006_pinch_limites_gcc.svg` (`generate_pinch_limites_plot`) — GCC des cas seuil (Qh,min 0) et pincement unique (zéro à 110 °C, Qh,min 170) ; `assert` sur `pinch_case`, Qh,min, Qc,min, Pinch_Temperatures.
  les images en dernier » ; pincement : schéma de principe déjà présent, page au
  cran 5) **K5 — pincement, IPMVP, météo, achat d'énergie, CEE** : schémas de
  principe (flux chauds/froids ; baseline et période de suivi ; composantes d'une
  facture), là où il n'y a pas de composant à ports.

## G. Schémas de paramétrage — demande de l'utilisateur (2026-09-27)

**Un modèle géométrique ne s'explique pas sans schéma coté.** Le lecteur doit voir
*où* se mesurent les grandeurs qu'il saisit : distances, angles, rayons, sections.
La table de personnalisation (étape 6.4 de la boucle) dit ce qu'un paramètre fait ;
le schéma dit **ce qu'il désigne**. Les deux portent les **mêmes identifiants que
le code**.

- `fait` (2026-09-28 ; produit `param_fluid_connect.svg`, `param_ports_unites.svg`,
  `param_curvedbend.svg`, reproductibles octet pour octet) **G1 — `docs/generate_param_diagrams.py`** : générateur de schémas 2D
  cotés, en SVG pur Python (sans dépendance), sur le modèle de
  `generate_diagrams.py` : lignes de cote, arcs d'angle, flèches d'écoulement,
  étiquettes portant le nom exact du paramètre. Sortie :
  `docs/source/images/param_<module>.svg`.
- `fait` (2026-09-28, section `curved_bend` de `coudes_tes_singularites.rst`,
  banc cran 5) **G2 — premier cas : le coude hydraulique** (`CurvedBend`,
  `004-hydraulic/coudes_tes_singularites.rst`). Paramètres réels relevés dans
  `ThermodynamicCycles/Hydraulic/CurvedBend.py` :

  | Paramètre | Ce que le schéma doit montrer |
  |---|---|
  | ``d_hyd`` | diamètre hydraulique de la conduite (m) |
  | ``R_0`` | rayon de courbure, **mesuré à l'axe** du coude (m ; défaut `0.5*d_hyd`) |
  | ``delta`` | angle de déviation, en **radians** dans le code, à coter en degrés sur le schéma |
  | ``K`` | rugosité de paroi (m) |
  | ``aspect_ratio`` | rapport ``a0/b0`` d'une section rectangulaire (``None`` = circulaire) |

  Le schéma doit aussi porter le **domaine de validité** du diagramme 6.1
  d'Idel'chik, que le modèle applique : ``R_0/d_hyd < 3``,
  ``0 < delta <= 180°``, et une longueur droite en amont ``l0/d_hyd >= 10``.
  ~~Hors domaine, le modèle lève une exception~~ — **faux, mesuré le 2026-09-28** :
  hors de 0.5 ≤ R0/D0 < 3 il calcule et pose `out_of_domain` + `domain_note` ;
  seul le régime 3e3 < Re < 1e4 avec R0/D0 > 2 lève `OutOfTableError`. `l0`
  n'est pas une entrée du modèle. La page et le schéma disent désormais cela.
- `fait` (2026-12-10) **G2b — modèles voisins au squelette complet**.
  `fait` (2026-11-23, demande de Zoheir « bien expliquer la configuration du
  modèle coude », « l'angle est mesuré par rapport à quoi ? ») : `EdgedBend`
  (section `edged_bend`), section commune `angle_deviation_coude` (définition de
  `delta`, angle intérieur = 180° − delta, unités Python / IHM), schémas
  `param_angle_coude.svg` et `param_edgedbend.svg`. `SuddenContraction`,
  `SuddenExpansion`, `ConvergingTee`, `DivergingTee` : schémas, variantes, refus et validation déjà
  en place ; rôle de chaque entrée complété le 2026-12-10, dans 13 pages du chapitre.
- `fait` (2026-12-10 : échangeur à plaques et conduite en pente, les autres étaient déjà posés) **G3 — étendre aux autres modèles géométriques**, par ordre d'utilité :
  tés convergent/divergent (répartition des débits, angles), contraction et
  élargissement brusques (rapport de sections), vanne TA (position d'ouverture),
  conduite droite (longueur, altitude, hauteur statique), échangeur à plaques
  (nombre de plaques, arrangement), paroi composite (ordre des couches,
  intérieur/extérieur).
- `en cours` (2026-12-10 : huit posés ; sans scène livrée pour `hydrogene_piles`, `dessalement_evaporation`,
  `echangeur_tubes_segmentes` et les éléments de réseau) **G4 — schémas d'assemblage depuis l'IHM** (cf. D2) : pour les modèles
  qui s'assemblent (cycles, réseaux), le schéma vient de l'export d'une scène
  `PyqtSimulator` réelle ; les schémas cotés de G1 restent pour la géométrie d'un
  composant isolé.

## L. Explications des modèles demandées par le handbook — demande de l'utilisateur (2026-11-22)

Le livre `EnergySystemModels-handbook` (`A:\OneDrive\_Github_\EnergySystemModels-handbook`) est plafonné à
**400 pages**. Il ne garde que l'objectif pratique : calculs d'économies, validation des actions, **scènes
PyqtSimulator** qui montrent les résultats sur le schéma. **Le code complet et l'explication des modèles
vivent ici**, le livre y renvoie. Chaque page ci-dessous suit la forme de `quickstart.rst` ; les exemples sont
**exécutés** (`PYTHONPATH=src`), les valeurs de contrôle ci-dessous sont celles que le livre affiche
aujourd'hui (rejouées le 2026-11-22 avec la bibliothèque courante) : tout écart est un défaut à signaler
dans `BUGS_LIB.md` **et** à l'agent handbook (`SendMessage` à `github-d2`).

| # | Modèle / page | Ce que le livre attend de la page | Valeurs de contrôle | Statut |
|---|---|---|---|---|
| L1 | `Hydraulic.TA_Valve` (`004-hydraulic/TA_valve`) | Exemple « diamètre d'une vanne d'équilibrage et finesse de réglage » avec la fonction `position_pour(vanne, kv_cible)` (position en tours dont le Kv tabulé est le plus proche) ; pourquoi un quart de tour casse l'équilibrage ; réserve : Kv tabulés IMI TA non transposables | deux départs, 1,5 m³/h chacun, résistances propres 8 et 25 kPa : Kv requis **3,64** ; STAD-DN20 à DN50 : réglage **2,95 / 2,00 / 1,55 / 1,10 / 0,85 tours**, Kv 3,61 / 3,64 / 3,55 / 3,67 / 3,66 ; un quart de tour de moins : **−13,9 / −20,7 / −19,6 / −19,7 / −20,2 %** de débit. Code d'origine : `git -C …\EnergySystemModels-handbook show d9f6fd9^:chapters/05-distribution-reseaux.tex` (listing « Choix du diamètre d'une vanne d'équilibrage ») | fait le 2026-11-24 (valeurs retrouvées à l'identique, `004-hydraulic/TA_valve.rst`, « Variante exécutée ») |
| L2 | `Hydraulic.StraightPipe` (`004-hydraulic/…`) | Exemple « perte de charge d'un tronçon et effet de la variation de vitesse » : fonction `troncon(debit_m3h, dn_mm, longueur=250)` (Source eau 7 °C / 4 bar → StraightPipe, `material="commercial_steel"`, `Fluid_connect`, mode direct `Outlet.P = None`) ; exposants réels de la loi de puissance (ΔP ∝ Q^1,87, P ∝ Q^2,87) | DN100/125/150 à 90 m³/h : **234 748 / 76 468 / 30 823 Pa**, V 3,18 / 2,04 / 1,41 m/s ; DN125 à 100/80/60/50 % du débit : ΔP 76 468 / 50 228 / 29 333 / 20 910 Pa, P hydraulique 1 912 / 1 005 / 440 / 261 W. Code d'origine : même commit, listing « Perte de charge d'un tronçon » | fait le 2026-11-24 (valeurs retrouvées à l'identique, `004-hydraulic/perte_pression_lineaire.rst`, « Variante exécutée ») |
| L3 | `Combustion.NG_Boiler_Efficiency_EN1295X` + `FlueGasPort` | (a) exemple économiseur sur fumées (déjà `002-thermodynamic_cycles/ng_boiler_efficiency.rst`, exemple 3) : y ajouter les trois scénarios 140 / 80 / 50 °C ; (b) récupération sur fumées d'un four et réglage d'excès d'air (fonction `rendement(T_fumees, o2)`) | chaudière 22 MW, fumées 180 °C : **396 / 983 / 1 274 kW** sensibles, **0 / 0 / 815 kW** latents, **2 090 kW** et **1 187 kg/h** à 50 °C, rosée **57,2 °C**. Four 500 kW, 50 Nm³/h : rendement PCI **82,8 %** à 350 °C ; 300 / 250 / 200 / 150 / 120 °C = **85,3 / 87,8 / 90,2 / 92,7 / 94,1 %**, gains **3,0 / 6,0 / 9,0 / 11,9 / 13,7 %** ; O₂ 3,5 → 1,5 % : **0,8 / 1,6 / 2,6 / 5,5 / 8,8 %** à 200 / 350 / 500 / 800 / 1 000 °C | fait le 2026-11-24 : (a) économiseur 140/80/50 °C ; (b) four 500 kW — rendements retrouvés à l'identique (82,8 → 94,1 %), économie de gaz donnée en 1 − η₀/η₁ (12,0 % à 120 °C, comme le livre corrigé au commit 2190a97 ; 13,7 % = hausse de chaleur utile) ; excès d'air 0,8 / 1,5 / 2,5 / **5,2** / **8,1** % (le livre affiche 5,3 / 8,0 en arrondissant depuis les rendements arrondis) |
| L4 | `HeatTransfer.CompositeWall` + nœud « Paroi composite » (op 981) | page du modèle (fiche de lecture) : couches de l'extérieur vers l'intérieur, `parse_layers`, `Object.summary`, températures d'interface, réserves déjà écrites dans le docstring (conductivités et lames d'air non citées) ; exemple « isolation d'une enveloppe de chaudière » | Ti 180, Te 25, A 50 m², he 15, hi 20, tôle 1 mm + laine λ 0,04 + acier 5 mm : épaisseur 20 / 50 / 80 / 100 / 120 / 150 mm → U **1,62 / 0,73 / 0,47 / 0,38 / 0,32 / 0,26**, pertes **12,6 / 5,7 / 3,7 / 3,0 / 2,5 / 2,0 kW**, **75,4 / 34,0 / 22,0 / 17,8 / 14,9 / 12,0 MWh/an** à 6 000 h ; à 100 mm la laine porte 2,50 des 2,617 m²·K/W (95,5 %) ; peau 28,9 °C | fait le 2026-11-24 (`001-heat_transfer/composite_wall_heat_transfer.rst`, fiche de lecture + variante « enveloppe de chaudière » : valeurs retrouvées à l'identique) |
| L5 | Scènes hydrauliques utilisées par le chapitre 5 du livre : « Pompes en parallèle avec clapets », « Vannes 2 voies - débit variable », « Montage en injection » (et sa variante mélange / répartition), « Pompe et vanne d'équilibrage » | pour chaque scène, une page ou section « à quoi ça sert → ce qu'on observe → paramètres à changer → pièges » : pourquoi deux pompes en parallèle ne donnent pas le double (point de fonctionnement sur la courbe réseau), pourquoi un montage en injection découple primaire et secondaire, comment la vanne 2 voies fait chuter le débit total ; **avec les signaux publiés par chaque nœud** (utilisés par l'afficheur multi-signaux du livre) | pompes parallèles : P1 12,4 + P2 12,1 = **24,5 m³/h**, moins du double d'une pompe seule ; injection : primaire 3,25 m³/h sous 17,6 m, injecté 3,4 m³/h, secondaire 8,3 m³/h ; V2V : 13,4 / 4,2 / 1,5 m³/h, total 19,21 m³/h sous 28,3 m ; pompe + TA : 20,18 m³/h sous 30,4 m, TA 39,0 kPa | fait le 2026-11-24 : les quatre scènes complétées dans `interface/scenes.rst` (pourquoi / paramètres / pièges), signaux publiés exécutés dans `pompe.rst`, `vanne_generique.rst`, `valve_3_voies.rst`, `TA_valve.rst` ; mélange et répartition renvoient déjà à `valve_3_voies` |
| L6 | Afficheur multi-signaux (op 921) et liaison de signal à plusieurs paires | page d'usage : champ « Lignes » `attribut\|libellé\|unité\|décimales\|facteur ; …`, ligne rapport `Nœud.attr / Nœud.attr`, icône **+** du formulaire « Liaison de signal », exemple exécuté (figure 1.7 du livre : rendements chaudière 85,2 %, réseau 92,3 %, global 78,6 %) | scène « Chaine de valeur energetique » : gaz 1 057 kW PCS, eau chaude 900 kW, pertes réseau 70 kW, utile 830 kW | fait le 2026-11-24 : section « L'afficheur multi-signaux » dans `013-simulation-temporelle/signaux_operations.rst` (champ Lignes, ligne rapport, icône +, exemple exécuté 1 057 kW PCS / 900 kW / 85,2 %, pièges), renvoi depuis `interface/noeuds.rst`. Relevé des scènes régénéré le 2026-11-24 (49 scènes, chaudière 1 057 kW PCS / 94,5 % PCI) |

Règle de répartition : tout ce qui est **explication d'un modèle, d'un paramètre ou d'une formule interne** se
documente ici ; le livre n'en garde que ce qui sert une décision. Les demandes de **nœuds ou de classes
manquants** vont à `/loop-energysystemmodels` (`EnergySystemModels/sprint/loop-energysystemmodels.md`), pas ici.

## Décisions qui appartiennent à l'utilisateur

- **Nom du paquet** : `pyproject.toml` de ce dépôt déclare
  `name = "EnergySystemModels-en"` alors que c'est le dépôt **français**.
- **Stratégie de traduction** : `translate_docs.py` (dictionnaire figé) et le
  dépôt anglais — quelle est la source, quelle est la cible ?
- **Sort des 6 pages `usage/`** : parcours de renvois (choix retenu, hérité de
  `$LIB/docs/LOOP_ESM_INSTRUCTIONS.md`) ou suppression pure.
- **Canal de support** : le dépôt GitHub étant privé, son traqueur d'issues a été
  retiré du guide. Par quel moyen un lecteur signale-t-il un problème — adresse de
  contact, dépôt public dédié, formulaire ? En attendant, le guide lui demande de
  rassembler un exemple minimal et la version du paquet, sans lui indiquer où
  l'envoyer.
- **Accès réseau** : PVGIS (009-PV) et les API météo (008) sont nécessaires pour
  mesurer ces pages.

## État mesuré à l'arrêt de la boucle (2026-09-28)

Banc (116 pages) : **18 au cran 5**, **56 au cran 4**, 2 au cran 2, 2 au cran 1,
26 pages de prose (cran 0), 12 non mesurées.

Reste à faire, par priorité (contenu d'abord, images en dernier) :

1. **Cran 1** — `007-ipmvp/exemples.rst` : lit `src/IPMVP/IPMVP_input.xlsx`, non
   livré par PyPI → rendre l'exemple autonome comme `mesure_economies.rst` ;
   `008-meteo/meteociel.rst` : dépasse 600 s (accès réseau) → décision à prendre
   (exemple hors ligne ou page marquée « nécessite le réseau »).
2. **Cran 2** — `008-meteo/degres_jours.rst` (sortie publiée à remettre d'accord),
   `008-meteo/openweathermap.rst` (sortie à publier ; accès réseau / clé API).
3. **Non mesurées** — `009-pv-solaire/index.rst`, 10 pages `010-achat-energie`,
   `011-cee/index.rst` (découpage en 7 pages en cours dans une autre session, non
   commité), `012-electrical/index.rst`.
4. **Cran 4 → 5** — 56 pages : table de personnalisation + variante exécutée.
5. **Images (en dernier)** — K5 (schémas de principe) ; régénérer
   `007_ipmvp_savings.png` sur les données de l'exemple.

## Pages manquantes au 2026-12-23 (version 202612231645)

- `fait` (it. 294, cran 5) colonnes à garnissage, distillation discontinue, liquéfaction, foyers.
- `fait` (it. 295, cran 5) droite énergie-production, rentabilité, synthèse des actions, Sonelgaz électricité et gaz, rayonnement des fumées.
- `fait` (it. 296, cran 5) diamètre et calorifuge économiques, réacteurs piston et agité, décanteur NRTL, colonne NRTL. Transport de solides et pompe à anneau liquide avaient déjà leur page. **Aucun modèle sans page.**
- `fait` (it. 297) colonne NRTL et réacteurs repris sur la version 202612231830 : convergence corrigée dans la bibliothèque.
- `fait` (it. 298, cran 5) journal des erreurs (nouvelle page), CTA : réglages par module, scène de calorifuge économique.
