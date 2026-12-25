# Journal de la boucle documentaire

> Une entrée par tour de `/ESM_fr_loop`, la plus récente en bas.
> L'état déclaré est dans `ROADMAP_DOC.md`, l'état mesuré dans `banc_doc.json`.

## 2026-09-27 18:20 — Amorçage : banc documentaire et état de référence

- Unité : F1 — `tools/banc_doc.py` (l'instrument de mesure du guide).
- Fait :
  - `tools/banc_doc.py` : attribue à chaque page un cran de 0 à 5
    (*sans exemple → plante → exécuté → sortie conforme → figure réelle →
    personnalisable*), exécute les blocs Python d'une page **dans l'ordre et dans
    un même espace de noms**, en sous-processus (`PYTHONPATH=src`,
    `MPLBACKEND=Agg`, `QT_QPA_PLATFORM=offscreen`, délai 600 s) ; état dans
    `banc_doc.json` avec empreinte des blocs, plus haut cran atteint (`cran_max`)
    et code de sortie 1 en cas de recul.
  - `ROADMAP_DOC.md`, `BUGS_LIB.md`, ce journal.
- Banc : 84 pages inscrites. 16 sans exemple, 7 au cran 1, 1 au cran 2,
  6 au cran 4, **0 au cran 5**, 54 non encore mesurées. 217 blocs `python`.
- Exécution : 8 pages mesurées par exécution réelle (`py -3.12`, ~40 s par page).
  Trois angles morts du banc corrigés en les mesurant :
  1. désindentation d'un bloc d'après sa **première** ligne — tronquait les
     sorties `pandas` dont l'en-tête de colonne est plus indenté (`fluid_source`
     publiait `Timestamp 2026-07-04 23:33:33`, lu `:33:33`) → désindentation par le
     minimum commun ;
  2. blocs littéraux RST (`Résultats ::`) ignorés — c'est la forme employée par
     `004-hydraulic/TA_valve.rst` ;
  3. résultats publiés en `list-table` (forme de `002/chiller.rst`) non
     vérifiables — comparaison clé/valeur ajoutée, clé cherchée sans espaces
     (`Q_comp (kW)` côté page, `Q_comp(kW)` côté `pandas`).
  L'horodatage est neutralisé : une page peut publier `Timestamp None`.
- Build : **0 warning, 0 error** (`sphinx 7.1.2`, installé dans `py -3.12`).
- Bug bibliothèque : 1 — `Source.calculate()` lève un `TypeError` brut quand
  `Ti_degC` manque (`Source.py:156`), cf. `BUGS_LIB.md`. C'est la page
  `quickstart.rst` qui est fautive ; le signalement porte sur l'absence
  d'exception nommée.
- Écarté :
  - la mesure complète des 54 pages restantes (~1 h) → tour dédié, F4 ;
  - `docs/generate_scene_figures.py` → F2, mais la **recette d'export headless a
    été vérifiée** ce tour (cf. D2 de `ROADMAP_DOC.md`) : `CalculatorSubWindow()
    .fileLoad(scène.json)` puis `grScene.render(...)` vers `QSvgGenerator` /
    `QImage`. Mesuré sur `Rankine - cycle vapeur.json` : 6 nœuds, 5 arêtes, SVG
    33 ko, PNG 23 ko. Qt exige un chemin Windows — un chemin `/tmp/…` échoue sans
    message.
  - deux affirmations de `AUDIT_documentation_2026-07-04.md` sont périmées et
    notées comme telles dans `ROADMAP_DOC.md` (l'occurrence de `api.rst` est une
    note légitime ; les maquettes PV ne sont ni présentes ni référencées).
- Incident : la sonde d'export a chargé `PyqtSimulator` depuis `$LIB/src`, et
  `calc_sub_window.py:37` écrit `pyqtsimulator_runtime.log` dans le répertoire
  courant — fichier **suivi** par le dépôt bibliothèque. Constaté et restauré
  (`git checkout -- src/pyqtsimulator_runtime.log`) ; `$LIB` est repropre. Règle
  ajoutée en D2 : le futur générateur s'exécute depuis un répertoire temporaire.
- Suivant : A2 — réparer `quickstart.rst` (page d'entrée du guide, seule page hors
  `usage/` au cran 1), puis en faire la première page au cran 5.

## 2026-09-27 18:40 — `quickstart.rst` : de la page cassée à la page de référence

- Unité : A2 — réparer `quickstart.rst`, page d'entrée du guide.
- Fait : page réécrite sur l'API réelle et portée au **cran 5**, la première du
  guide. Ce qu'elle contient désormais : « à quoi sert la bibliothèque » en
  langage métier, installation vérifiée, exemple copiable du mur composite avec
  sa sortie réelle et sa lecture (l'isolant porte 83 % de la résistance), table
  de personnalisation des 8 entrées avec plages usuelles, **variante exécutée**
  (isolant 5 → 12 cm), section unités entrées/ports, deux pièges d'attributs,
  table des 12 chapitres en renvois `:doc:`.
- Banc : `docs/source/quickstart.rst` cran **1 → 5** (4 blocs).
- Exécution : 4 blocs + la variante, exécutés dans l'ordre et dans un même espace
  de noms ; toutes les valeurs publiées viennent de cette exécution
  (R 2,018 → 4,351 m².K/W ; flux 148,66 → 68,94 W ; −53,6 %).
- Build : 0 warning.
- Bug bibliothèque : aucun nouveau. Deux **comportements** mesurés et désormais
  écrits dans la page (et en fin de section B de `ROADMAP_DOC.md`) :
  1. `Source.calculate()` remet les débits en unités dérivées à `None` après
     avoir rempli `df` — ce sont des entrées alternatives, pas des sorties ;
     l'exemple fautif d'origine lisait `source.h_outlet` / `source.T_outlet`, qui
     n'existent pas.
  2. entrées en unités usuelles, ports en SI (`Pi_bar = 5` → `Outlet.P = 500000`).
- Mesuré au passage (A4, clos) : PyPI publie `energysystemmodels` en versionnement
  **calendaire** (`20260924003`), et la roue de 1,73 Mo contient **tous** les
  paquets de premier niveau, **y compris `PyqtSimulator` et ses 35 scènes**. Donc
  `pip install energysystemmodels` puis `python -m PyqtSimulator` suffit — la
  phrase « PyqtSimulator est fourni par le dépôt source » est fausse et reste à
  retirer de `README.rst` et `gui_tools.rst`. La fenêtre a été construite sans
  écran pour vérifier : titre « Calcul des systèmes énergétiques », palette de
  **140 éléments**.
- Écarté : les chemins `A:\OneDrive\…` de `README.rst`, `contributing.rst` et
  `gui_tools.rst` (A3, hors de cette page) ; la mesure des 54 pages restantes.
- Suivant : A1/C1 — les 6 pages `usage/` au cran 1 (49 occurrences d'API
  inexistante), à convertir en parcours de renvois ; ou B2 —
  `perte_pression_lineaire.rst`, qui n'affiche aucune sortie.

## 2026-09-27 19:00 — Parcours de lecture, et plus aucune voie « clone » dans le guide

- Unité : A1 (première page) + A3, ce dernier ouvert par une consigne de
  l'utilisateur en cours de tour.
- Fait :
  1. **`usage/section-1-achat-facturation.rst`** : 309 lignes d'API inventée
     (`TURPEProfil`, `TURPECalculateur`, `calculer_cout_annuel`,
     `decomposition_couts`) remplacées par un **aiguillage** « votre question → la
     page qui y répond », les quatre calculateurs réels du paquet `Facture`
     (imports vérifiés), et le cadre commun à toute facture d'énergie.
     `usage.rst` remis d'accord avec lui : le `Modèle RC` inexistant a disparu du
     sommaire du parcours.
  2. **Plus aucun chemin de machine ni voie « clone »** : les 9 occurrences de
     `A:\OneDrive\_Github_\…` ont quitté `README.rst`, `contributing.rst`,
     `gui_tools.rst` et `translate_docs.py` (dont les chemins se déduisent
     maintenant de l'emplacement du script, surchargeables par `ESM_DOCS_FR` /
     `ESM_DOCS_EN`). Le dépôt source étant **privé** — consigne de l'utilisateur —
     `git clone`, `PYTHONPATH=src`, `pip install -e .` et les liens vers le dépôt
     et son traqueur d'issues sont retirés du guide : la seule voie montrée est
     `pip install energysystemmodels`.
  3. **`api.rst` ne publie plus d'import faux** : `from ThermodynamicCycles.HEX
     import NUT_HEX, DTLM_HEX` → `TwoStreamEffectivenessNTUHEX` et
     `TwoStreamLMTDInverseDesignHEX`, les noms réellement exposés par `HEX.__all__`.
     Le bloc Pinch, qui illustrait une signature avec un `df` non défini, est
     annoncé comme signature.
- Banc : `usage/section-1` **1 → 0** (page de renvois assumée) ; `usage.rst` 0 ;
  `api.rst` **1 → 4** ; `quickstart.rst` reste à **5** ; `contributing.rst` 0 ;
  `usage/section-6-autres.rst` mesurée à 4. Répartition : 1 page au cran 5,
  8 au cran 4, 1 au cran 2, 6 au cran 1, 17 sans exemple, 51 non mesurées.
- Exécution : 5 pages mesurées par exécution ; **29 lignes d'import d'`api.rst`
  testées une à une**, 1 seule en échec (celle corrigée).
- Build : 0 warning.
- Bug bibliothèque : aucun nouveau.
- Deux défauts découverts et consignés sans être traités ce tour :
  - **`gui_tools.rst` montre un nœud inventé** (A5/D1) : `ThermodynamicCycles.Components`
    n'existe pas, `Fluid_connect` vit dans `ThermodynamicCycles/Connect.py`, et
    `OP_NODE_HEATER = 280` n'est utilisé par **aucun** nœud. Le vrai modèle à
    montrer est `PyqtSimulator/nodes/heating_coil.py`.
  - `api.rst` ne dépassera pas le cran 4 : c'est une page de référence, sans
    variante à personnaliser ni figure. Cible assumée.
- Outil : deux règles ajoutées au banc — le **cran 0 est hors échelle** (retirer
  de faux exemples est un progrès, pas un recul ; perdre des exemples qui
  tournaient reste un recul), et un bloc annoncé **extrait / squelette /
  signature** n'est pas exécuté mais **ses imports le sont**.
- Nouvelle exigence de l'utilisateur, ouverte en §G de `ROADMAP_DOC.md` :
  **des schémas 2D cotés pour les modèles géométriques** — montrer où se mesurent
  distances, angles et rayons. Premier cas retenu : le coude hydraulique
  (`CurvedBend` : `d_hyd`, `R_0` mesuré à l'axe, `delta` en radians dans le code,
  `K`, `aspect_ratio`), avec son domaine de validité `R_0/d_hyd < 3`,
  `0 < delta <= 180°`, `l0/d_hyd >= 10`. Générateur à écrire :
  `docs/generate_param_diagrams.py`.
- Écarté : les 5 pages `usage/` restantes ; la réécriture de la section « écrire un
  nœud » de `gui_tools.rst`.
- Suivant : G1 + G2 — le générateur de schémas cotés et le coude hydraulique comme
  premier cas.

## 2026-09-27 19:45 — La méthode change : partir des classes, pas des pages

- Unité : F2 — l'inventaire mécanique des modèles, et l'inscription de la méthode
  dans la boucle. Demande de l'utilisateur : « partir de la base, lire les classes,
  documenter chaque modèle, proposer des exemples pour tester les modèles,
  schématiser le paramétrage ».
- Fait :
  1. **`tools/inventaire_modeles.py`** : lit `EnergySystemModels/src` par analyse
     syntaxique (aucun import, donc aucun coût CoolProp) et produit pour chaque
     modèle sa fiche de lecture — import réel et appel, objet d'après la docstring,
     **entrées** (attributs de `__init__` que `calculate()` ne réécrit pas, avec
     défaut et unité relevée dans le commentaire), **sorties calculées** et index du
     `df`, **exceptions levées**, sources citées, méthode de tracé, nœud
     `PyqtSimulator` qui l'enveloppe, pages qui le citent. `--fiche`,
     `--sans-page`, `--paquet` ; état dans `inventaire_modeles.json`.
  2. **La boucle part maintenant des modèles** : étape 5 réordonnée (fondations,
     puis le prochain modèle sans page, les modèles enveloppés par un nœud en
     tête), nouvelle **étape 6.0 « lire la classe d'abord »** avec sa grille de
     sept relevés, nouvelle **étape 6.2 sur les ports**, et un nouvel item du
     squelette : **« éprouver le modèle »** — un bloc exécuté qui montre le cas
     limite refusé et l'exception nommée qui tombe. Une page qui dit « environ »
     ou « devrait » n'a pas été lue jusqu'au bout.
- Mesuré, et c'est le vrai état du guide : **133 modèles** (classes avec
  `calculate`), **74 cités par au moins une page**, **59 sans aucune page**.
  103 sont enveloppés par un nœud `PyqtSimulator`, **69 lèvent une exception
  nommée** (autant de domaines de validité à écrire), 28 exposent une méthode de
  tracé. Par paquet : `ThermodynamicCycles` 103 dont 52 sans page, `AHU` 18 dont 4,
  `Separation` 3 dont 3 ; `HeatTransfer`, `Facture` et `Electrical` couverts.
- Ports, relevés dans le code puis **tranchés par la mesure** (nouvelle section H
  de `ROADMAP_DOC.md`) :
  - `FluidPort` transporte `P` (Pa), `h` (J/kg), `F` (kg/s), `fluid`, `T`, `S`,
    `composition` + `composition_basis` (`'mole'`/`'mass'`, explicite, jamais
    devinée) ; il calcule `rho`, `cp`, `lamda`, `mu`, `T_condensation`, `F_Nm3h`.
  - `Fluid_connect(aval.Inlet, amont.Outlet)` fait descendre l'état vers l'aval
    **et remonter la pression vers l'amont** (`inlet.P` → `outlet.P`) : c'est ce
    double sens qui permet la résolution hydraulique, et rien ne le laisse deviner.
  - Quatre natures de matière : corps pur (CoolProp), gaz humide
    (`set_humid_gas_mixture`), mélange réel (`set_mixture`, fractions **molaires**,
    Peng-Robinson), solution ou aliment (`set_solution`, Choi-Okos). **Eau glycolée
    et saumures** : solutions CoolProp, écrites `INCOMP::MEG[0.3]`.
  - **`AirPort` n'est pas en SI** : mesuré sur `FreshAir` à 30 °C / 50 % HR /
    1000 m³/h, `h` = 64,214 **kJ/kg d'air sec**, `w` = 13,311 **g/kg d'air sec**,
    `P` = 101325 Pa, `F` = 0,320 kg/s, `F_dry` = 0,316 kg/s ; les libellés du `df`
    l'écrivent (`Outlet.h (kJ/kg)`, `Outlet.w (g/kgdry)`). Alors que `FluidPort`
    est en J/kg. Deux conventions d'unités dans la même bibliothèque : première
    cause d'erreur d'un facteur 1000 dans un bilan, à écrire en gras.
- Banc : inchangé (aucune page modifiée ce tour). Build : 0 warning.
- Bug bibliothèque : aucun. L'ambiguïté des commentaires d'unité de
  `AirPort.__init__` est une imprécision de documentation interne, pas un défaut de
  calcul : les valeurs sont cohérentes avec les libellés du `df`.
- Écarté : la rédaction des pages elles-mêmes — ce tour a livré l'instrument et la
  méthode.
- Suivant : H1/H2 — la page « Ports et connexions », fondation de tout le reste,
  avec ses quatre natures de matière en exemples exécutables et le schéma du double
  sens de `Fluid_connect`. Puis G1/G2 (générateur de schémas cotés, coude
  hydraulique) et le corpus modèle par modèle.

## 2026-09-27 20:15 — Les unités se décrivent, elles ne se corrigent pas

- Unité : consigne de l'utilisateur — « ne pas modifier les unités, expliquer les
  classes telles qu'elles sont codées ; si ce n'est pas du SI, le dire » — puis sa
  remarque sur les **fumées de chaudière**, qui passent par `FluidPort` sans
  reposer sur CoolProp.
- Fait :
  1. **Règle non négociable ajoutée à la boucle** : le guide relève l'unité réelle
     et la nomme ; il ne convertit pas, ne normalise pas, ne « corrige » pas. Une
     unité ne s'écrit jamais de mémoire, elle se mesure ; en cas de désaccord entre
     deux sources internes, la valeur mesurée tranche et le désaccord est signalé.
     Toute envie de changer une unité ou une signature appartient au dépôt source :
     elle va dans `BUGS_LIB.md`.
  2. **`quickstart.rst` ne prétend plus que « les ports sont en SI »** : la section
     des unités est scindée en deux tableaux, `FluidPort` (SI : J/kg, Pa, K) et
     `AirPort` (**kJ/kg d'air sec**, **g/kg d'air sec**, Pa, kg/s, °C, %), avec un
     avertissement sur le facteur 1000. Les deux conventions sont décrites telles
     qu'elles sont codées.
  3. **Le mode gaz humide / fumées est relevé et mesuré** (section H1 de
     `ROADMAP_DOC.md`, étape 6.2 de la boucle) : `set_humid_gas_mixture` bascule le
     port sur `thermo_backend='humid_gas_mixture'`, un **modèle interne de gaz
     parfaits avec un cp par espèce — pas CoolProp**. Cinq natures de matière sont
     désormais distinguées dans la feuille de route, chacune avec le modèle de
     propriétés qui la sert : CoolProp (corps purs, `INCOMP::MEG[0.3]` pour l'eau
     glycolée), modèle interne de gaz humide, Peng-Robinson (`set_mixture`,
     fractions molaires), Choi-Okos (`set_solution`), plus `set_composition` qui
     porte une composition **sans** modèle de propriétés.
- Mesuré sur des fumées de gaz naturel (71 % N2, 14 % H2O, 9 % CO2, 3 % O2, 3 % Ar)
  à 120 °C et 5000 Nm³/h : `F` = 1,7679 kg/s (converti par `rho_Nm3` = 1,2729
  kg/Nm³), `cp` = 1067,17 J/kg·K, `rho` = 0,8844 kg/m³, et
  **`T_condensation` = 52,84 °C** — le point de rosée qui décide de toute
  récupération par condensation.
- Banc : `quickstart.rst` reste à **5** (4 blocs). Build : 0 warning.
- Bug bibliothèque : **1 nouveau**, trouvé en éprouvant le modèle comme la boucle
  le prescrit désormais. `set_humid_gas_mixture` ne connaît que cinq espèces
  (`CO2`, `H2O`, `N2`, `O2`, `Ar`) et **accepte les autres sans un mot** : 10 % de
  `CO` traversent, restent dans la composition, et les propriétés sont calculées
  comme si l'espèce n'existait pas. Contraire à l'invariant n° 2 de
  `$LIB/CLAUDE.md`. Consigné dans `BUGS_LIB.md` ; la page des ports devra lister
  les cinq espèces admises et prévenir.
- Écarté : la rédaction de la page des ports elle-même — prochain tour.
- Suivant : H1/H2 — « Ports et connexions », avec les cinq natures de matière en
  exemples exécutables, la section fumées, le schéma du double sens de
  `Fluid_connect`, et les deux conventions d'unités décrites telles quelles.

## 2026-09-27 20:45 — Boucle renommée, et le modèle des gaz humides refuse ce qu'il ne sait pas

- Unité : deux consignes de l'utilisateur — renommer la boucle en `/ESM_fr_loop`,
  et **exceptionnellement** améliorer le modèle des gaz humides dans le dépôt
  source, sans régression.
- Fait :
  1. **Boucle renommée** : `~/.claude/commands/esm_doc_loop.md` →
     `ESM_fr_loop.md`, 5 auto-références mises à jour (dont le `prompt` du réveil
     et la consigne d'arrêt `/ESM_fr_loop stop`) ; les 2 références du dépôt guide
     suivent. La règle « le dépôt source est en lecture seule » **reste** : elle a
     été levée une fois, explicitement, pour ce chantier.
  2. **Correction dans `ThermodynamicCycles/FluidPort/FluidPort.py`** (commit
     `23594e22` du dépôt source) : une espèce hors table ne reçoit plus des
     propriétés inventées, elle lève `UnknownHumidGasSpeciesError`. Le refus tombe
     **à la pose de la composition** (`set_humid_gas_mixture`) comme au calcul des
     propriétés (`_humid_mix_constants`, `PropsHumidGasSI`), et le message nomme
     les espèces refusées, les cinq admises et la voie de repli honnête
     (`set_composition`, composition portée sans modèle de propriétés). Les quatre
     tables de propriétés, qui étaient **dupliquées** entre la fonction de calcul
     et deux méthodes statiques, sont désormais tenues à un seul endroit. L'écart
     connu est écrit dans le code plutôt que masqué (invariant n°4) : ces cp,
     lambda et mu sont des moyennes **constantes**, sans citation au registre des
     sources et sans dépendance à la température — bonnes pour un bilan de fumées
     entre 100 et 300 °C, pas pour un calcul fin.
  3. **`test/ThermodynamicCycles/test_gaz_humide_especes.py`** : 7 tests. Le refus
     à la pose, le refus par l'API de propriétés, le port laissé **intact** après
     un refus, la permissivité conservée de `set_composition`, et la
     non-régression du chemin nominal — dont une vérification **indépendante**
     (`rho_Nm3 = M_mix / 22,414`, masse molaire recalculée dans le test).
- Non-régression, mesurée avant et après sur `test/ThermodynamicCycles` +
  `test/Core` : **9 échecs, 19 erreurs avant comme après**, 1207 → **1214** tests
  passés, soit exactement les 7 ajoutés. Aucun appelant interne de
  `set_humid_gas_mixture` n'existait dans `src/` : le refus ne casse aucun chemin
  de la bibliothèque.
- Banc du guide : inchangé. Build : 0 warning.
- `BUGS_LIB.md` : l'entrée est **retirée** de la liste des défauts ouverts et
  déplacée en « corrigés depuis, ne pas rouvrir », comme le veut le contrat du
  fichier.
- Écarté : les valeurs de cp / lambda / mu restent sans citation au registre
  (invariant n°1) et constantes en température. C'est un chantier du dépôt source,
  pas du guide : il demande des sources détenues (VDI Heat Atlas est justement
  dans les manques critiques de `$LIB/CLAUDE.md`).
- Suivant : retour au guide — H1/H2, la page « Ports et connexions », qui pourra
  désormais documenter le domaine du modèle de fumées **tel qu'il est** : cinq
  espèces, exception nommée au-delà, et `set_composition` pour le reste.


## 2026-09-28 — `ports_connexions.rst` (H1, H2, H3) et générateur de schémas (G1)
- Unité : H1 « Ports et connexions » — reprise d'un tour interrompu (page, générateur
  et trois SVG non commités, relus avant reprise).
- Fait : variante exécutée ajoutée (batterie chaude à 20 / 24 / 28 °C) ; la phrase
  qu'elle remplace annonçait 20,3 kW à 24 °C, la mesure donne **20,19 kW** —
  corrigée. Recoupement du bilan refait sur l'enthalpie du port (31,070) et non sur
  celle arrondie du `df` (31,1). Table Peng-Robinson : **12** constituants et non
  11 (`n-Butane` manquait), chacun mesuré un par un. Pièges « état global » et
  « écrire `P` coûte cher » confrontés au code (`Connect.py:5,264`,
  `FluidPort.py:381`). Page ajoutée au sommaire général après `quickstart`.
  `inventaire_modeles.json` régénéré par l'outil (reflète l'état actuel de `$LIB`).
- Banc : `ports_connexions.rst` (nouvelle) → cran 5.
- Exécution : 9 blocs + 1 variante, 12 espèces `set_mixture`, 1 repro éthane —
  `py -3.12`.
- Build : 0 warning.
- Bug bibliothèque : **nouvelle entrée** `FluidPort.set_mixture()` — `C2H6` tabulé
  mais refusé par CoolProp (`peng_robinson.py:237/251`, `_resolve` rend le symbole
  interne).
- Écarté : insertion de `param_curvedbend.svg` dans la page coudes (G2, `en cours`)
  — son domaine de validité doit d'abord être éprouvé par exécution.
- Suivant : G2 — schéma et domaine de `CurvedBend` dans
  `004-hydraulic/coudes_tes_singularites.rst`, ou A (pages `usage/` qui plantent).

## 2026-09-28 — `004-hydraulic/coudes_tes_singularites.rst`, section `CurvedBend` (G2)
- Unité : G2 — coude arrondi, schéma coté et domaine de validité.
- Fait : section complète selon le squelette (à quoi ça sert, exemple minimal avec
  `df`, table de personnalisation, variante rayon × angle, essai de domaine, sources),
  schéma `param_curvedbend.svg` inséré. L'ancien exemple (`delta = 3.14159 / 2`, sans
  sortie) est remplacé. **Correction de la roadmap par lecture du code** : hors de
  0.5 ≤ R0/D0 < 3 le modèle ne lève **pas** d'exception, il pose `out_of_domain` et
  `domain_note` ; la seule exception est `OutOfTableError` (régime 3e3 < Re < 1e4,
  R0/D0 > 2). Le cartouche du schéma disait « R_0/d_hyd < 3 » et présentait `l0`
  comme appliqué par le modèle : corrigé (borne 0.5, Re > 3e3, drapeau, `l0` =
  condition de la source seulement). Le cartouche chevauchait la cote `l0` : hauteur
  du dessin portée de 430 à 510.
- Banc : `coudes_tes_singularites.rst` non mesurée → cran 5.
- Exécution : 3 blocs (dont 1 variante à 6 cas, 1 essai à 2 cas) + contrôle de la
  valeur `legacy` citée (0,0762) — `py -3.12`.
- Build : 0 warning.
- Bug bibliothèque : aucun.
- Écarté : les autres singularités de la page (G2b, un modèle par tour).
- Suivant : G2b (`EdgedBend`), ou A — les pages `usage/` qui plantent encore.

## 2026-09-28 — `gui_tools.rst`, section « Créer un nouveau nœud » (D1)
- Unité : D1 — le nœud inventé de `gui_tools.rst` (page qui plantait, priorité 4).
- Fait : « Réchauffeur » (`from ThermodynamicCycles.Components import Heater`,
  paquet inexistant ; `Fluid_connect` importé du mauvais module ;
  `OP_NODE_HEATER = 280` déclaré mais employé par aucun nœud) remplacé par
  l'**extrait intégral** de `nodes/heating_coil.py`, avec ce qu'il faut y lire
  (conversion bar → Pa dans le nœud, `Q_th` déjà en kW, `op_title` réel
  « Heating Coil »). Classe de base corrigée : `CalcNode` (118 nœuds), `ESMNode`
  n'étant qu'un alias (`esm_node_helpers.py:75`). Extrait à deux sorties attribué à
  `nodes/splitter.py` et aligné sur lui (`M.Outlet_b`). Opcode d'exemple :
  `OP_NODE_HEATING_COIL = 200` (126 opcodes déclarés, mesuré). Vérifiés dans le
  code : `CHOICES` (`calc_node_base.py:987`), import automatique des nœuds
  (`calc_conf.py:245`).
- Banc : `gui_tools.rst` cran 1 (plante) → 0 (page de développement, 3 extraits,
  imports vérifiés). Pas un recul : la page n'avait jamais atteint le cran 2.
  Pages qui plantent : 6 → 5.
- Exécution : imports des 3 extraits, par le banc.
- Build : 0 warning.
- Bug bibliothèque : aucun (`OP_NODE_HEATER` inutilisé est un résidu, pas un défaut
  bloquant).
- Écarté : palette lue au registre et pièges de l'IHM (reste de D1).
- Suivant : A — les pages `usage/` qui plantent encore (API `energysystemmodels.`).

## 2026-09-28 — `usage/section-3-transformation.rst` (A1)
- Unité : A1 — pages `usage/` à l'API inventée (page qui plantait, priorité 4).
- Fait : réécrite en parcours de lecture sur le modèle de `section-1` : aiguillage
  « votre question → la page », table des 10 modules réels du chapitre (13 imports
  vérifiés par exécution), cadre commun des cycles, renvoi à `ports_connexions`.
  Supprimés : `Source(temperature_K=…)`, `Evaporator(surface_echange_m2=…)`,
  `RefrigerationCycle`, `HeatPump` — aucun n'existe. Seule affirmation physique
  ajoutée hors renvoi, la détente isenthalpique, confrontée au code
  (`Expansion_Valve.py:20`).
- Banc : `section-3-transformation.rst` cran 1 → 0 (prose). Pages qui plantent : 5 → 4.
- Exécution : 13 imports.
- Build : 0 warning.
- Bug bibliothèque : aucun.
- Écarté : le cycle R134a assemblé à la main (API réelle, jamais exécuté) —
  déplacé en entrée B-chiller plutôt que publié non vérifié.
- Suivant : `usage/section-6-financement-subvention.rst` (le plus court des
  restants), puis section-2, 4, 5.

## 2026-09-28 — `usage/section-6-financement-subvention.rst` (A1)
- Unité : A1 — pages `usage/` à l'API inventée.
- Fait : parcours de lecture vers `011-cee`. Mesuré au registre (`list_fiches()`) :
  33 fiches, **aucune** `BAT-TH` — les cinq fiches résidentielles présentées
  jusqu'ici (combles, fenêtres, VMC, chaudière collective…) n'ont jamais existé
  dans la bibliothèque ; la page le dit maintenant en avertissement. Prix par
  défaut mesuré : `euro_MWhcumac = 5.0`. Descriptions de secteurs reprises de
  `011-cee/index.rst` (dont IND-EN = enveloppe **outre-mer**, que le premier jet
  avait généralisé à tort).
- Banc : cran 1 → 0 (prose). Pages qui plantent : 4 → 3.
- Exécution : registre CEE interrogé (33 fiches, prix par défaut).
- Build : 0 warning.
- Bug bibliothèque : aucun.
- Écarté : le 7e bloc (`CEE.TRA_EQ_107(...)`, API réelle) — déjà couvert, exécuté,
  par la section Transport de `011-cee`.
- Suivant : `usage/section-2-donnees-production.rst`.

## 2026-09-28 — `usage/section-2-donnees-production.rst` (A1)
- Unité : A1 — pages `usage/` à l'API inventée.
- Fait : parcours de lecture vers `008-meteo` et `009-pv-solaire`. Relevé dans le
  code, et dit au lecteur : `DJU_costic` est le **seul** module qui tourne hors
  ligne (`DJU_costic(2, 10)` → `(12.0, 0)`, exécuté) ; `MeteoCiel_*` lit le site
  MeteoCiel ; `OpenWeatherMap` exige une clé d'API lue dans son `config.ini`
  (`get_weather.py:22`) ; `SolarSystem` télécharge la TMY PVGIS
  (`ProductionElectriquePV.py:46`). 4 imports vérifiés.
- Banc : cran 1 → 0 (prose). Pages qui plantent : 3 → 2.
- Build : 0 warning.
- Bug bibliothèque : aucun.
- Écarté : les deux blocs d'API réelle (`MeteoCiel_histoScraping`, `SolarSystem`) —
  dépendants du réseau, ils relèvent des pages `008-meteo/meteociel.rst` et
  `009-pv-solaire/index.rst`, dont la mesure demande un accès réseau.
- Suivant : `usage/section-4-distribution.rst`, puis section-5.

## 2026-09-28 — `004-hydraulic/index.rst` : liste exhaustive des formes (retour utilisateur)
- Unité : retour utilisateur — « voir la liste des formes qu'on peut simuler,
  exhaustive, avec accès direct à l'explication ; à la fin, les exemples de calcul
  réseau ». Consigne complémentaire : garder toutes les explications de la loi des
  nœuds.
- Fait : index réécrit. Inventaire **mécanique** du paquet (import, classe,
  docstring, pages citantes) + correspondance op_code → nœud relevée dans
  `calc_conf.py` / `nodes/`. 10 familles de formes, 38 entrées, 9 avec page,
  les autres marquées *à documenter* (entrée I2). Exemples de réseau : 3 pages du
  guide + 17 scènes IHM, modèles relevés dans chaque `.json`.
  `propagation_pression.rst` intacte, en tête de chapitre et du toctree.
- Banc : `004-hydraulic/index.rst` cran 0 → 0 (index).
- Build : 0 warning.
- Bug bibliothèque : **nouvelle entrée** — `examples_usage.py` et
  `examples_vannes.py` plantent à l'exécution.
- Suivant : schémas dans `coudes_tes_singularites.rst` (demande de l'utilisateur).

## 2026-09-28 — schémas d'assemblage dans `coudes_tes_singularites.rst` (retour utilisateur)
- Unité : retour utilisateur — « ajouter des schémas comme la vanne TA et le
  StraightPipe ».
- Fait : nouvelle famille de figures `assemblage_*.svg` dans
  `docs/generate_param_diagrams.py`, au style des figures TA / tube droit (Source
  bleue, Sink orange, ports d'entrée bleus et de sortie orange, `Fluid_connect`,
  paramètres sous leur nom de code). Six modèles. Les six assemblages ont d'abord
  été **exécutés** (eau 15 °C, 3 bar) : coude vif 300 000 → 299 687,1 Pa ;
  rétrécissement → 299 552,2 Pa ; élargissement → 300 085,2 Pa (la pression
  remonte) ; té convergent 1 + 0,5 → 1,5 kg/s, dP 289,2 / 95,1 Pa ; té divergent
  `Outlet_S.F = 0,5` imposé → `Outlet_St.F = 1,0`, dP −52,8 / 736,8 Pa. Ports réels
  relevés dans le code (`Inlet_St`/`Inlet_S`, `Outlet_St`/`Outlet_S`), débit de
  branche imposé relevé en `DivergingTee.py:202`. Rendu contrôlé par Qt hors écran :
  un premier jet croisait les parois du coude courbe (rayons inversés) et faisait
  chevaucher étiquettes de port et paramètres des tés — corrigé.
- Banc : `coudes_tes_singularites.rst` cran 5 → 5 (7 figures, toutes présentes).
- Build : 0 warning.
- Bug bibliothèque : aucun (noté : `SuddenContraction`/`SuddenExpansion` n'ont pas
  d'attribut `delta_P`, mais `delta_P_friction` et `delta_P_static` — à dire dans
  leur future page).
- Suivant : I4 — courbes de réseau par `Plot()` ; puis A1 (usage/section-4, -5).

## 2026-09-28 — courbes de réseau des six singularités (I4)
- Unité : I4 — suite du retour utilisateur « comme la vanne TA et le StraightPipe »,
  qui portent chacune une courbe de réseau.
- Fait : `generate_hydraulic_singularity_plots()` dans `docs/generate_model_plots.py`,
  mêmes entrées que les schémas d'assemblage ; six `004_*_courbe_reseau.svg`
  insérées sous leur schéma. Points de fonctionnement recoupés avec les exécutions
  (coude courbe : 7,32 m³/h, 170 Pa ; té divergent, passage droit : −53 Pa).
  **Saut de la courbe du coude courbe** vers 13,4 m³/h mesuré et expliqué dans la
  page : à Re = 2·10⁵, `kD` 1,338 → 1,900 et `kRe` 1,099 → 1, `ksi_loc` +29 % —
  discontinuité de la table d'Idel'chik, appliquée telle quelle.
- Banc : `coudes_tes_singularites.rst` cran 5 → 5 (13 figures, origine « modèle »).
- Build : 0 warning.
- Bug bibliothèque : **nouvelle entrée** — `Plot()` lève `TypeError` pour les 10
  modèles qui délèguent à `plot_pressure_network` (`network_plot.py:165` n'admet ni
  `info`, ni `curve_label`, ni `regime`). Figures produites par le chemin de l'IHM,
  contournement donné au lecteur. **Erreur corrigée en cours de tour** : un premier
  relevé statique (recherche de `info=`) classait les tés comme sains et
  `StraightPipe`/`TA_Valve` comme cassés — l'exécution a montré l'inverse ; la note
  de la page et l'entrée de bug reposent sur la mesure dynamique.
- Suivant : A1 — `usage/section-4-distribution.rst`, puis section-5.

## 2026-09-28 — `usage/section-4-distribution.rst` (A1) + correction « energysystemmodels »
- Unité : A1 — pages `usage/` à l'API inventée.
- Fait : parcours de lecture vers transfert de chaleur, hydraulique, aéraulique.
  Relevé dans le code et dit au lecteur : `PlateHeatTransfer` = convection naturelle
  sur plaque plane (l'ancienne page le présentait en échangeur à plaques) ; le paquet
  `Aeraulic` a ses propres modèles, à `FluidPort` (`Aeraulic/StraightPipe.py:67`),
  `DuctSizing` et `Balancing` sans `Object()`. Une mise en garde du premier jet
  (« le chemin d'import décide si le fluide est de l'air ou de l'eau ») a été
  **retirée** : la mesure l'a contredite.
- **Correction d'une erreur des tours précédents** : `energysystemmodels` existe
  (`src/energysystemmodels/`, noyau : `SystemModel`, solveurs, planification ;
  s'importe). Seuls ses sous-modules métier n'existent pas (`ModuleNotFoundError`
  mesuré pour HeatTransfer, ThermodynamicCycles, Hydraulic, PV, CEE). Les phrases
  « ce paquet n'existe pas » de `section-1`, `section-3`, `section-6-autres` sont
  corrigées ; `api.rst` et `quickstart.rst` (« importer sans préfixe ») restaient
  justes. Nouvelle entrée E-noyau : ce module réel n'a pas de page.
- Banc : section-4 cran 1 → 0 ; section-1, -3 : 0 → 0 ; section-6-autres : 4 → 4
  (re-mesurée). Pages qui plantent : 2 → 1.
- Build : 0 warning.
- Bug bibliothèque : aucun.
- Suivant : `usage/section-5-usages-finaux.rst`, dernière page qui plante.

## 2026-09-28 — `usage/section-5-usages-finaux.rst` (A1 clos)
- Unité : A1 — dernière page `usage/` qui plantait.
- Fait : parcours de lecture vers AHU, pincement, IPMVP. Les classes inventées
  `RC_Model` / `RC_Model_Advanced` renvoient désormais au **modèle réel**
  `AHU.Building.BuildingRC` (déjà décrit dans `composants_cta.rst`). Deux imports
  de l'ancienne page confrontés à l'exécution : `from AHU.GenericAHU import
  GenericAHU` **échoue** (le paquet n'expose que `AirRecyclingAHU` et
  `AirRecoveryAHU`) — corrigé ; `Stream` existe, mais seulement dans un script de
  reproduction interne (`HEN_superstructure/reproduce_yegrossmann1990.py`), donc
  retiré de la liste des classes « inexistantes » plutôt qu'affirmé faux.
  9 imports vérifiés.
- Banc : cran 1 → 0. **Pages qui plantent : 1 → 0** — A1 est clos.
- Build : 0 warning.
- Bug bibliothèque : aucun.
- Suivant : A1 clos. Prochaines priorités : I2 (pages des modèles hydrauliques
  *à documenter*, un par tour) et les pages au cran 4 à porter au cran 5.

## 2026-09-28 — `GeneralValve` (I2) + sommaires sans sous-titres (retours utilisateur)
- Unités : I2 (`GeneralValve`, le plus employé des modèles sans page : 5 scènes) ;
  retours utilisateur en cours de tour — index hydraulique « droit au but, sans
  petits ni grands titres », puis « dans les index, garder juste le titre de page »,
  « à tous les sommaires du guide », « commit and push à chaque fois ».
- Fait :
  - `004-hydraulic/vanne_generique.rst`, squelette complet, titre = classe. Relevé
    et dit : `ouverture` est une fraction (mais `set_opening` prend des %), loi
    d'ouverture exponentielle **sans source** (le code le déclare), « fermé » = 0,1 %
    du Kvs, ζ `legacy` faux après changement de Kvs, densité absente de ΔP. Figure
    par la méthode `Plot()` du modèle (la sienne fonctionne).
  - Index hydraulique : un tableau unique (36 modèles — le journal précédent disait
    38, c'était faux), plus aucun titre de section.
  - 19 toctree `:titlesonly:` + `titles_only` du thème + 2 `.. contents::` retirés.
    Premier essai avec `:titles_only:` → 104 warnings (option inconnue) : corrigé.
- Banc : `vanne_generique.rst` nouvelle → cran 5 ; `004-hydraulic/index` 0 → 0 ;
  `007-ipmvp/modeles_mathematiques.rst` mesurée pour la première fois → **cran 1**
  (bloc 1, `df` non défini) — pas un recul, un défaut préexistant révélé (A4).
- Exécution : 3 blocs + contrôle de densité CoolProp (eau 998,6 ; MEG 30 % 1038,0).
- Build : 0 warning (build complet `-E`).
- Bug bibliothèque : **nouvelle entrée** — `GeneralValve` sans garde-fou quand
  ΔP > P amont (ValueError CoolProp brute), et densité omise dans ΔP.
- Publication : à partir de ce tour, commit **et push** à chaque tour, sur
  instruction explicite de l'utilisateur.
- Suivant : A4 (`modeles_mathematiques.rst`), puis I2 suivant (`GateValve`,
  `CheckValve` ou `DpRegulator`).

## 2026-09-28 — sommaire uniformisé (demande de l'utilisateur)
- Unité : « uniformiser tout le sommaire ».
- Constat (relevé du sommaire rendu) : deux numérotations contradictoires (rubriques
  1–7, chapitres « 10. », « 1. », « 11. »…), sections de PV et CEE affichées comme
  des pages (5 titres de premier niveau chacune), chapitre des cycles sans titre,
  anglais mêlé (« Fluid Source », « API Reference »), doublons (« Transfert de
  chaleur », trois « Nomenclature »), « Section 7 : Autres » dans
  `section-6-autres.rst`.
- Fait : 78 titres de page réécrits selon une convention unique ; rubriques
  recomposées ; titre surligné pour PV et CEE (les anciens titres `===` deviennent
  niveau 2 sans réécriture) ; titre ajouté au chapitre des cycles ; légendes des
  toctree de chapitre retirées. Classes citées dans les titres vérifiées à l'import
  (dont `NG_Heating_Value`, `StratifiedStorageTank`, `Sensor`, `Fittings.Mixer`).
- Banc : aucun bloc de code modifié, aucun cran touché.
- Build : 0 warning (build complet `-E`).
- Suivant : A4 (`modeles_mathematiques.rst`, seule page qui plante).

## 2026-09-28 — `007-ipmvp/modeles_mathematiques.rst` (A4)
- Unité : A4 — seule page au cran 1.
- Fait : page de **référence** (signature, fragments `X = df[...]`,
  `incertitude_savings(rmse, …)`), pas d'exemple exécutable — celui-ci vit dans
  `exemples.rst`. Les trois fragments sont annoncés « à titre d'illustration » /
  « signature d'appel » : le banc n'en vérifie que les imports. Confrontation au
  code : la signature réelle a un 13e paramètre, `conformite_sur_valeurs_arrondies=True`,
  ajouté et documenté ; et, par défaut, R² et CV(RMSE) sont **arrondis avant le
  verdict** (`IPMVP.py:406-446`) : seuils effectifs 0,745 et 0,205, dits en
  avertissement. Mesuré : R² 0,7451 / CV 0,2049 → conforme arrondi, non conforme
  brut.
- Banc : cran 1 → 0. **Plus aucune page au cran 1.**
- Build : 0 warning (`-E`).
- Bug bibliothèque : aucun nouveau (l'écart d'arrondi est documenté dans le code
  même, et désactivable).
- Suivant : I2 — prochain modèle hydraulique sans page (`GateValve`, `CheckValve`,
  `DpRegulator`).

## 2026-09-28 — sommaire hydraulique simple et exhaustif (demande de l'utilisateur)
- Unité : « le sommaire hydraulique doit être simple comme ceci : [10 titres] » +
  « et être exhaustif par rapport aux modèles existants ».
- Fait : 27 pages au sommaire du chapitre, titres courts ; l'ordre des 10 titres
  donnés est conservé, les autres modèles intercalés (vannes après la vanne 3 voies,
  singularités après l'élargissement, coups de bélier à la fin). Découpage de deux
  pages sans perte d'explication. 16 fiches générées depuis `inventaire_modeles.json`
  par `tools/fiches_hydrauliques.py` ; relecture : nom de nœud tronqué à l'apostrophe
  et préfixe de docstring répété — corrigés ; deux introductions rédigées qui
  affirmaient plus que le code (« ouverte ou fermée », « arrêt de pompe ») —
  ramenées au code. Exemple du circuit série : il ne publiait rien et se disait
  « vérifié numériquement » ; il imprime désormais les trois lois, sortie réelle
  publiée (nœud à 0,2 Pa, KVL à 0,1 Pa, débit conservé).
- Banc : 27 pages mesurées, aucune au cran 1, aucun recul ; coude et vanne générique
  restent au cran 5 ; `perte_pression_lineaire` et `valve_3_voies` mesurées pour la
  première fois → cran 2 (sortie non publiée).
- Build : 0 warning (`-E`).
- Bug bibliothèque : **nouvelle entrée** — traces de `StraightPipe` étiquetées « bar »
  sur des Pa.
- Suivant : I6 — schémas SVG (nouvelle demande de l'utilisateur).

## 2026-09-28 — schémas des modèles hydrauliques (demande de l'utilisateur)
- Unité : « schématiser pour expliquer les modèles… formes, connexions ».
- Fait : `docs/generate_model_schemas.py`, 22 SVG — 19 modèles (forme, ports réels,
  paramètres sous leur nom de code avec leur défaut relevé dans `__init__`) et 3 de
  principe (loi des nœuds ; circuit série avec les pressions **mesurées** de
  l'exemple exécuté ; coup de bélier). Insertion automatique par
  `tools/fiches_hydrauliques.py` quand le schéma existe, manuelle pour 6 pages
  rédigées. Rendu contrôlé par une planche Qt hors écran.
- Banc : aucun recul (coude et vanne générique au cran 5, fiches au cran 4).
- Build : 0 warning (`-E`).
- Suivant : I7 — icônes PyqtSimulator dans les schémas (nouvelle demande).

## 2026-09-28 — icônes PyqtSimulator dans les schémas (demande de l'utilisateur)
- Unité : « pour les schémas, utiliser les icônes PyqtSimulator dans la composition
  des modèles ».
- Fait : `icone_du_noeud()` lit l'attribut `icon` de la classe du nœud
  (`nodes/<nœud>.py`), `titre_du_noeud()` son `op_title` ; `_icone()` insère le
  contenu **vectoriel** de l'icône en groupe `<g>` mis à l'échelle de sa `viewBox`.
  Source et Sink = icônes des nœuds `input` / `output` ; chaque schéma de modèle
  porte en en-tête l'icône de son nœud et son nom dans la palette. Appliqué aux 22
  `schema_*.svg` et aux 6 `assemblage_*.svg`. Premier essai en image `data:` SVG :
  **non affiché par Qt** (contrôle hors écran) — remplacé par l'insertion
  vectorielle, affichée partout.
- Banc : aucun recul. Build : 0 warning (`-E`).
- Bibliothèque : lue seulement (icônes). Son arbre montre des modifications `CEE`
  qui ne viennent pas de cette boucle ; rien n'y a été touché.

## 2026-09-28 — `004-hydraulic/vanne_isolement.rst` (I2, GateValve)
- Unité : I2 — premier exemple exécuté d'une fiche générée (`GateValve`, 2 scènes IHM).
- Fait : page rédigée selon le squelette (schéma à icônes, exemple, table de
  personnalisation, variante passage × source × ouverture, essai de domaine, limites,
  tableau complet des entrées repris du générateur). Retirée de
  `tools/fiches_hydrauliques.py` pour ne plus être écrasée. Mesuré : passage intégral
  −43 % ; **`'legacy'` ζ 0,525 contre `'crane'` ζ 0,152, ×3,45** ; mi-ouverture ×5,35 ;
  `bore_type='inconnu'` accepté (ζ = standard) ; ouverture 0 → ζ 52,5, 27 258 Pa.
- Tour précédent : aucune exécution possible (contrôle de sécurité sans verdict,
  Bash et PowerShell) — tour laissé vide plutôt que de publier un exemple non exécuté.
- Banc : `vanne_isolement.rst` cran 4 → 5.
- Build : 0 warning.
- Bug bibliothèque : **nouvelle entrée** `GateValve` (écart Crane ×3,45, repli
  silencieux de `bore_type`, loi d'ouverture sans source).
- Bibliothèque : arbre modifié par un tiers (`src/CEE/…`, `test/CEE/…`) — non touché.
- Suivant : I2 — `CheckValve` (2 scènes) ou `DpRegulator` (2 scènes).

## 2026-09-28 — `004-hydraulic/clapet_anti_retour.rst` (I2, CheckValve)
- Unité : I2 — `CheckValve` (3 scènes IHM).
- Fait : page selon le squelette, sondée avant rédaction (script `cv_sonde`) puis
  3 blocs exécutés. Mesuré : ζ 1,0 / 2,0 / 4,5 (basculant / battant / soulèvement) ;
  Crane 1,9 (battant, concorde) et **11,4 (soulèvement, ×2,53)** ; `source='crane'`
  → `AttributeError` sans `D_in_pouces` ; écoulement inverse « Fermé » mais débit
  −2 kg/s transmis ; `alpha` sans effet ; type inconnu → ζ 2,0. Relecture : « quatre
  fois une vanne d'isolement » corrigé en 3,8 (mesuré) ; scènes 2 → 3.
- Banc : `clapet_anti_retour.rst` cran 4 → 5.
- Build : 0 warning.
- Bug bibliothèque : **nouvelle entrée** `CheckValve`.
- Bibliothèque : arbre modifié par un tiers (`CEE`) — non touché.
- Suivant : I2 — `DpRegulator` (2 scènes).

## 2026-09-28 — `004-hydraulic/regulateur_dp.rst` (I2, DpRegulator) + nouvelle demande
- Unité : I2 — `DpRegulator` (2 scènes IHM).
- Fait : page selon le squelette. Mesuré : STAP-DN25, Kv max 6,3 ; régulation tenue
  exactement (P_out − p_return = consigne, 20 puis 40 kPa) ; retour à 2,79 bar →
  régulateur grand ouvert, `regulating = False`, différentiel 12 557 Pa sous la
  consigne ; `p_return = None` → grand ouvert, `regulating = None` ; `dn` inconnu et
  Kv nul refusés par `ValueError`. Modèle sans défaut relevé : aucune entrée de bug.
  `STAP-DN15`, cité en exemple, vérifié au catalogue (21 types).
- Banc : `regulateur_dp.rst` cran 4 → 5.
- Build : 0 warning.
- Bug bibliothèque : aucun.
- **Retour utilisateur** (en cours de tour) : « les schémas sont bien faits, bravo ;
  faire ceci pour tout le guide, même en dehors de la partie hydraulique » →
  section K de la roadmap, un chapitre par tour.
- Suivant : K1 — schémas du chapitre CTA.

## 2026-09-28 — schémas du chapitre CTA (K1, demande de l'utilisateur)
- Unité : K1 — schémas à icônes PyqtSimulator hors hydraulique, premier chapitre.
- Fait : `_cadre` généralisé (nœuds amont/aval, fonction de lien, nœud du modèle) ;
  6 schémas `003` — air neuf, batterie chaude, batterie froide (gouttes de
  condensation), humidificateur, récupérateur à plaques et roue thermique (quatre
  ports `Inlet1/Outlet1/Inlet2/Outlet2`). Icônes et titres des nœuds lus dans
  `nodes/` (`air_input` « Air Supply », `heating_coil`…). Chaque schéma rappelle les
  **unités non SI** des ports d'air. Unités vérifiées dans le code : `w_target`
  écrit dans `Outlet.w` et divisé par 1000 pour la psychrométrie
  (`CoolingCoil.py:46,58`) → g/kg d'air sec ; `FB` recalculé (`:56`), non présenté
  comme entrée. Rendu contrôlé (planche Qt) : hachures débordantes et étiquette
  masquée des récupérateurs — corrigées.
- Banc : `batteries.rst` et `composants_cta.rst` **mesurées pour la première fois**
  (elles étaient « passe statique ») → cran 2. `batteries.rst` publie
  `Outlet.h 31.000`, absent de la sortie réelle : entrée B-CTA1.
- Build : 0 warning.
- Suivant : B-CTA1 (valeur publiée non conforme), puis K2 — schémas des cycles.

## 2026-09-28 — `003-ahu_modules/batteries.rst` : sorties remises d'accord (B-CTA1)
- Unité : B-CTA1 — valeurs publiées non conformes (priorité 5 : le lecteur fait
  confiance au chiffre).
- Fait : les 5 blocs exécutés et comparés un à un à leur sortie publiée (script
  `diffpage.py`, qui réutilise le lecteur de blocs du banc). **Cinq valeurs
  fausses sur trois blocs** : batterie chaude `Outlet.h` 31,000 → 31,100 ;
  batterie NUT `Outlet.h` 29,700 → 29,800 ; batterie froide `RH` 96,600 → 96,500,
  `h` 31,400 → 31,500, `Q_th` −62,000 → −62,500. Sorties republiées **complètes**
  (elles étaient tronquées sans le dire). Prose alignée (96,5 % HR, 62,5 kW) ;
  « 16,0 g/kg » en entrée vérifié par exécution (16,042).
- Banc : `batteries.rst` cran 2 → 4.
- Build : 0 warning.
- Bug bibliothèque : aucun.
- Suivant : B-CTA2 (`composants_cta.rst`, sorties non publiées), puis K2 — schémas
  des cycles.

## 2026-09-28 — `composants_cta.rst` (B-CTA2) + schémas en tête (retour utilisateur)
- Unités : B-CTA2 ; retour utilisateur en cours de tour — « mettre le schéma juste
  après le titre à chaque fois ».
- Fait :
  - `composants_cta.rst` : les 7 exemples n'avaient aucune sortie publiée ; chacune
    est désormais insérée **par exécution** (script, aucune recopie). L'exemple de
    l'humidificateur visait 8 g/kg et produisait **RH = 153 %** : cible ramenée à
    5 g/kg (11,87 °C, 58,1 %), et le cas impossible montré par un bloc exécuté
    (saturation franchie entre 6 et 7 g/kg).
  - `tools/schemas_en_tete.py` : 28 schémas remontés sous le titre du modèle
    (titre de page, ou de section pour les pages à plusieurs modèles ; sous-titres
    du squelette ignorés ; courbes de résultats laissées près de leur exemple).
    Générateur de fiches aligné. Mémoire enregistrée pour les pages futures.
- Banc : `composants_cta.rst` cran 2 → 4 ; aucune page reculée (blocs de code
  inchangés par le déplacement).
- Build : 0 warning.
- Bug bibliothèque : **nouvelle entrée** `Humidifier` (RH > 100 % sans refus).
- Suivant : K2 — schémas des cycles thermodynamiques, placés sous les titres.
- **Correctif, même tour** : le commit `ed1de36` a été poussé avec **1 warning**
  Sphinx (« Explicit markup ends without a blank line », `composants_cta.rst:800`) —
  le dernier exemple était en fin de fichier sans ligne vide, et l'insertion de sa
  sortie l'a collée au code. Ligne vide ajoutée, build revenu à 0. Cause de
  l'oubli : la commande de commit n'était pas conditionnée au résultat du build ;
  elle l'est désormais (`[ "$(… | grep -ci warning)" = 0 ] &&`).

## 2026-09-28 — schémas du chapitre cycles (K2)
- Unité : K2 — schémas à icônes PyqtSimulator, cycles thermodynamiques.
- Fait : 8 schémas — compresseur, turbine, pompe, détendeur, évaporateur,
  condenseur (flèches rouges du travail et de la chaleur échangés), source et puits
  de fluide — placés **juste sous le titre** de chaque modèle. Icônes et titres
  lus dans `nodes/` (`compressor` « Compresseur », `expansion_valve` « Détendeur »…).
  Vérifié dans le code avant de l'écrire : `LP` de la turbine passé tel quel à
  CoolProp comme pression → Pa ; le détendeur lit `Outlet.P` sans le calculer → la
  pression vient de l'aval. Rendu contrôlé (planche Qt).
- Banc : aucun recul (comparaison page par page avec le dernier commit).
  `pompe.rst`, `detente_distributeurs.rst`, `condenseur_evaporateur.rst` mesurées
  pour la première fois → cran 2 (sorties non publiées) : entrée B-CYC.
- Build : 0 warning (`-E`).
- Écarté : le cycle complet du groupe froid — c'est un assemblage ; son schéma
  viendra de l'export d'une scène réelle de l'IHM (règle de la boucle).
- Suivant : B-CYC, puis le cycle du groupe froid.

## 2026-09-28 — B-CYC : sorties réelles des pages pompe, détendeurs, condenseur/évaporateur

- Outil : `tools/publier_sorties.py` — exécute chaque bloc Python sans sortie
  publiée (seul, sinon précédé des blocs de la page) et insère la sortie réelle
  dessous, à l'indentation de la directive.
- `pompe.rst` (1 sortie), `detente_distributeurs.rst` (4), `condenseur_evaporateur.rst`
  (3) : cran 2 → 4 chacune.
- Note au lecteur sur la trace `[SOURCE-CALLBACK]` de la pompe (débit recalé).
- Défaut mesuré : `FrostedFinnedTubeHEX.py:275` retranche `Q_total` (latent compris)
  de la température d'air → −2,49 °C et HR_out 1,89 au lieu de ≈ +1,8 °C.
  Avertissement dans la page, entrée dans `BUGS_LIB.md`.
- Build : 0 warning (`-E`).
- Suivant : K2 (cycle complet du groupe froid, par export d'une scène IHM).

## 2026-09-28 12:06 — K2 : cycle du groupe froid, export d'une scène IHM réelle
- Unité : K2 (reste : cycle assemblé du chiller).
- Fait : `docs/generate_scene_exports.py` — rend une scène livrée de
  `PyqtSimulator/json/` en SVG, hors écran, par le chemin de l'action « Exporter la
  scène en SVG… », depuis un répertoire temporaire (journal de l'IHM hors `$LIB`).
  Première scène : « 2 - Froid et cryogenie / Machine frigorifique » →
  `scene_machine_frigorifique.svg`, placé sous le titre de `chiller.rst`, légende
  tirée des paramètres de la scène (12 bar, sous-refroidissement 5 K, 1 bar,
  surchauffe 5 K).
- Banc : `chiller.rst` cran inchangé (figure d'origine reconnue).
- Build : 0 warning.
- Bug bibliothèque : aucun. `$LIB` inchangé.
- Écarté : titres des nœuds absents du rendu SVG de la scène (l'IHM ne les dessine
  pas dans l'export) — la légende les nomme.
- Suivant : K3 (transfert de chaleur).

## 2026-09-28 12:15 — K3 : schéma coté du mur composite
- Unité : K3 (première sous-entrée : `CompositeWall`).
- Fait : `mur_composite()` dans `docs/generate_param_diagrams.py` → `param_compositewall.svg` :
  couches dans l'ordre d'`add_layer` (extérieur → intérieur), `thickness` cotées,
  λ du tableau `MATERIALS`, `Te`/`he`, `Ti`/`hi`, flux `Q`, profil de température
  **calculé par `CompositeWall` au moment de la génération** (pas de valeur tapée).
  Figure placée sous le titre de `composite_wall_heat_transfer.rst`.
- Exemple : `print(wall.df)` tronquait les colonnes (`...`), la sortie publiée ne
  correspondait donc plus ; remplacé par `print(wall.df.to_string())`, dont la
  sortie mesurée est identique au tableau publié.
- Banc : `composite_wall_heat_transfer.rst` non mesuré → cran 4.
- Build : 0 warning. Bug bibliothèque : aucun.
- Suivant : K3, tuyauterie isolée (`PipeInsulationAnalysis`).

## 2026-09-28 12:25 — K3 : schéma coté de la tuyauterie isolée
- Unité : K3 (`PipeInsulationAnalysis`).
- Fait : `tuyauterie_isolee()` dans `docs/generate_param_diagrams.py` →
  `param_pipeinsulation.svg` : coupe (`di`, `de` lus dans la table DN,
  `insulation_thickness`, `Tc`) et vue longitudinale (`L_tube`, `F_m3h`, `Q` vers
  `Tamb`), valeurs relues sur l'objet après `calculate()`. Note : `T_fluid`
  constante sur la longueur, `emissivity` 0,01 par défaut. Figure sous le titre.
- Banc : `pipe_insulation_analysis.rst` non mesuré → cran 4 (sortie publiée conforme).
- Build : 0 warning. Bug bibliothèque : aucun.
- Suivant : K3, corps parallélépipédique.

## 2026-09-28 12:32 — K3 : schéma coté du corps parallélépipédique
- Unité : K3 (`ParallelepipedicBody`).
- Fait : `corps_parallelepipedique()` → `param_parallelepipedicbody.svg` : boîte en
  perspective cotée `L`, `W`, `H`, faces nommées avec leur surface (front/back
  `W × H`, left/right `L × H`, top/bottom `L × W`, relevé dans le code), tableau des
  six flux lu dans `objet.df`. Figure sous le titre.
- Exemple : `print(objet.df)` tronquait les colonnes → `to_string()` ; sortie
  mesurée identique au tableau publié. La liste des colonnes annoncées (coefficient
  de convection, rayonnement) ne correspondait pas au `df` réel : réécrite.
- Banc : `corps_parallelepipedique.rst` non mesuré → cran 4.
- Build : 0 warning. Bug bibliothèque : aucun.
- Suivant : K3, plaque (`PlateHeatTransfer`) — sans page propre ; à voir.

## 2026-09-28 12:40 — K3 : schéma de la plaque, K3 fait
- Unité : K3 (`PlateHeatTransfer`, page `transfert_chaleur.rst`).
- Fait : `plaque()` → `param_plateheattransfer.svg` : les trois `orientation`
  (`horizontal_up`, `horizontal_down`, `vertical`), surfaces `W × L` / `W × H` (relevé
  dans le code : `L` n'est pas lu à la verticale), `Lc = W·L/(2W+2L)`, `q_total` de
  chaque cas calculé par le modèle (corrélation `legacy`, défaut). Figure sous le titre.
- Sortie réelle publiée par `tools/publier_sorties.py` ; la ligne « Résultat : »
  tapée en prose (doublon) retirée.
- Banc : `transfert_chaleur.rst` non mesuré → cran 4.
- Build : 0 warning. Bug bibliothèque : aucun (écarts `legacy`/Cengel déjà
  documentés dans le module).
- Suivant : K4, aéraulique.

## 2026-09-28 12:48 — K4 : gaine d'air droite (StraightPipe aéraulique)
- Unité : K4 (première sous-entrée : `Aeraulic.StraightPipe`).
- Fait : `gaine_droite_air()` dans `docs/generate_model_schemas.py` →
  `schema_straightpipe_air.svg` (icône du nœud IHM « Conduit aeraulique », Source →
  gaine → Sink, `L`, `shape`, `d_hyd` / `a × b`, `epsilon`) sous le titre.
- Page mesurée pour la première fois : **l'exemple plantait** — `StraightPipe.Object()`
  alors que `ThermodynamicCycles.Aeraulic` exporte directement la classe
  (`from .StraightPipe import Object as StraightPipe`) → `StraightPipe()`.
  Sortie publiée périmée (λ 0,0284, 1,24 Pa/m, rugosité réduite 0,00167) :
  remplacée par la sortie mesurée (λ 0,0262, **1,15 Pa/m**, `epsilon` défaut
  0,09 mm), phrase de lecture réécrite. Table : « défaut lisse » faux → `0.00009` ;
  `shape` ajouté.
- Banc : `perte_pression_lineaire.rst` non mesuré → cran 4.
- Build : 0 warning. Bug bibliothèque : aucun.
- Suivant : K4, coude / té / registres aérauliques (modèles sans page : EdgedBend,
  TeeJunction, IrisDamper, BladeDamper, Obstruction, Filter).

## 2026-09-28 12:58 — K4 : page du coude aéraulique (Aeraulic.EdgedBend)
- Unité : K4 (sous-entrée : `Aeraulic.EdgedBend`, sans page jusqu'ici).
- Fait : `005-aeraulic/coude_aeraulique.rst` créée et ajoutée au sommaire :
  schéma `schema_edgedbend_air.svg` (icône du nœud « Coude aéraulique ») sous le
  titre ; à quoi ça sert (Idel'chik vs ASHRAE, angle en DEGRÉS ici / RADIANS côté
  hydraulique) ; exemple Ø 250 mm, 90°, 1000 m³/h → xi 0,9875, **19,05 Pa** ; table de
  personnalisation ; variante `model='ashrae'`, `ashrae_code='CD3-1'` → Co 0,11,
  **2,12 Pa** ; refus d'un `model` mal orthographié (`ValueError`, message réel).
  Trois sorties publiées par `tools/publier_sorties.py`.
- Banc : `coude_aeraulique.rst` (nouvelle) → cran 5.
- Build : 0 warning. Bug bibliothèque : aucun.
- Suivant : K4, té aéraulique (`TeeJunction`).

## 2026-09-28 13:05 — K4 : page du té aéraulique (Aeraulic.TeeJunction)
- Unité : K4 (sous-entrée : `Aeraulic.TeeJunction`, sans page jusqu'ici).
- Fait : `005-aeraulic/te_aeraulique.rst` créée, ajoutée au sommaire. Schéma
  `schema_teejunction_air.svg` (icône du nœud « Té aéraulique (une voie) ») : deux
  ports, une voie calculée selon `mode`. Exemple dérivation Ø 200 mm, 600 m³/h →
  xi 1,8 constant, **30,5 Pa** ; variante `model='ashrae'`, `SD5-1`, Qb/Qc 0,3,
  Ab/Ac 0,5, As/Ac 1,0 → Cb 1,37, **23,2 Pa**, avec la mention « hors table » (valeur
  bornée) dite au lecteur ; refus de Qb/Qc = 1 (`ValueError`, message réel).
- Mesuré au passage : `SD5-1` exige `area_ratio_straight` et le dit par une
  `ValueError` explicite — c'est le comportement documenté dans la table.
- Banc : `te_aeraulique.rst` (nouvelle) → cran 5.
- Build : 0 warning. Bug bibliothèque : aucun.
- Suivant : K4, registres (`IrisDamper`, `BladeDamper`).

## 2026-09-28 13:12 — K4 : page du registre iris (Aeraulic.IrisDamper)
- Unité : K4 (sous-entrée : `Aeraulic.IrisDamper`, sans page jusqu'ici).
- Fait : `005-aeraulic/registre_iris.rst` créée, ajoutée au sommaire. Schéma
  `schema_irisdamper_air.svg` (icône du nœud « Registre iris »). Loi
  `ΔP = (Qv[l/s]/Kt)²` relevée dans le code (dite « issue du cours », aucune
  source publiée : écrit au lecteur), repli `use_kt_law=False` sur `xi_manual`.
  Exemple 100 l/s, Kt 9,1 → **120,76 Pa** ; variante Kt 14 → **51,02 Pa** ;
  refus de `Kt = 0` (`ValueError`, message réel).
- Banc : `registre_iris.rst` (nouvelle) → cran 5.
- Build : 0 warning. Bug bibliothèque : aucun.
- Suivant : K4, registre à lames (`BladeDamper`).

## 2026-09-28 13:20 — K4 : page du registre à lames (Aeraulic.BladeDamper)
- Unité : K4 (sous-entrée : `Aeraulic.BladeDamper`, sans page jusqu'ici).
- Fait : `005-aeraulic/registre_lames.rst` créée, ajoutée au sommaire. Schéma
  `schema_bladedamper_air.svg` (icône du nœud « Registre à lames »). Tables ASHRAE
  seules (CD9-1, CR9-1, CR9-3/4, coupe-feu), `theta_deg` = angle de FERMETURE.
  Exemple CR9-4 500 × 400, 3600 m³/h, 20° → Co 2,91, **43,8 Pa** ; variante 45° →
  Co 45,97, **692 Pa** ; refus du registre fermé (CD9-1, D/Do = 1, 90°) :
  `ClosedFittingError`, `is_closed = True` (message réel publié).
- Banc : `registre_lames.rst` (nouvelle) → cran 5.
- Build : 0 warning. Bug bibliothèque : aucun.
- Suivant : K4, obstruction (`Obstruction`) puis filtre (`Filter`).

## 2026-09-28 13:28 — K4 : page de l'obstruction en gaine (Aeraulic.Obstruction)
- Unité : K4 (sous-entrée : `Aeraulic.Obstruction`, sans page jusqu'ici).
- Fait : `005-aeraulic/obstruction.rst` créée, ajoutée au sommaire. Schéma
  `schema_obstruction_air.svg` (icône du nœud « Obstruction en gaine »). Tables
  ASHRAE CD6-1 / CR6-1 / CD6-4 ; taux de vide `n`, `A1/Ao`. Exemple CD6-1, Ø 315,
  2000 m³/h, n = 0,7 → Co 0,58, **17,8 Pa** (cohérent avec Idel'chik : 0,574) ;
  variante n = 0,5 → Co 1,65, **50,5 Pa** ; refus de CR6-1 sur une section ronde
  (`ValueError`). La coquille de cellule CR6-1 relevée par le module lui-même est
  dite au lecteur (valeur imprimée conservée, non corrigée).
- Banc : `obstruction.rst` (nouvelle) → cran 5.
- Build : 0 warning. Bug bibliothèque : aucun nouveau (coquille de table déjà
  documentée dans le module).
- Suivant : K4, filtre (`Filter`), dernier modèle aéraulique sans page.

## 2026-09-28 13:35 — K4 : page du filtre de CTA (Aeraulic.Filter), K4 fait
- Unité : K4 (dernière sous-entrée : `Aeraulic.Filter`).
- Fait : `005-aeraulic/filtre.rst` créée, ajoutée au sommaire. Schéma
  `schema_filter_air.svg` (icône du nœud « Filtre (CTA) »). Loi
  `ΔP = delta_P_nominal · (Qv/qv_nominal_m3_h)^exponent` relevée dans le code ; pas de
  modèle d'encrassement, pas de source citée : dit au lecteur. Exemple 150 Pa à
  5000 m³/h, débit 4000 m³/h → **96 Pa** ; variante filtre encrassé (300 Pa nominal)
  → **192 Pa** ; refus de `qv_nominal_m3_h = 0` (`ValueError`).
- Banc : `filtre.rst` (nouvelle) → cran 5.
- Build : 0 warning. Bug bibliothèque : aucun.
- Bilan K4 : 7 modèles aérauliques documentés et schématisés ; 6 pages au cran 5,
  `perte_pression_lineaire.rst` au cran 4.
- Suivant : K5 (schémas de principe hors modèles à ports) ou gaine droite au cran 5.

## 2026-09-28 13:42 — Gaine d'air droite au cran 5
- Unité : B (page existante au cran 5) — `005-aeraulic/perte_pression_lineaire.rst`.
- Fait : titre générique « 5.1.3. Paramètres » → « Ce qu'on personnalise » ;
  variante exécutée (gaine rectangulaire 300 × 200 mm, 10 m, 1000 m³/h → d_hyd
  0,24 m, 4,63 m/s, **1,10 Pa/m, 11,0 Pa**) ; section « Éprouver le modèle » (oblong
  avec a < b refusé, `ValueError`). Sorties publiées par l'outil.
- Banc : `perte_pression_lineaire.rst` cran 4 → 5. Les 7 pages aérauliques au cran 5.
- Build : 0 warning. Bug bibliothèque : aucun.
- Suivant : K5 (schémas de principe : pincement, IPMVP, météo, achat, CEE).

## 2026-09-28 13:50 — Analyse de pincement au cran 5 ; consigne « contenu avant images »
- Retour utilisateur (en cours de tour) : « priorité au contenu laisser les images
  non ajouter en dernier ». Appliqué : K5 (schémas) reporté en fin de feuille de
  route ; les tours suivants portent sur le contenu (pages sans exemple, cran < 5).
- Unité : `006-pinch_analysis/index.rst` (jamais mesurée ; schéma de principe déjà
  présent sous le titre).
- Fait : « Ce qu'on personnalise » (colonnes `dTmin2`, `mCp`, `Ti`/`To`,
  `integration`, argument `U`) ; variante ΔTmin 20 °C → Qh,min **452,5 kW**,
  Qc,min **102,5 kW**, récupération **547,5 kW** (+55 kW par utilité) ;
  « Éprouver » : aucun garde-fou, un flux isotherme est accepté, classé `CS`,
  ΔH = 0 (mesuré, dit au lecteur).
- Banc : non mesuré → cran 4 (1ʳᵉ mesure) → cran 5.
- Build : 0 warning. Bug bibliothèque : aucun inscrit (absence de validation
  documentée comme comportement).
- Suivant : contenu — prochaine page au cran < 5 ou non mesurée (banc --resume).

## 2026-09-28 13:57 — Hydraulique : sorties réelles de la conduite droite et de la vanne 3 voies
- Unité : B (pages au cran 2, « sortie mesurée non publiée ») — contenu d'abord.
- Fait : sorties réelles publiées par `tools/publier_sorties.py` sous l'exemple de
  `004-hydraulic/perte_pression_lineaire.rst` (Source / StraightPipe / Sink :
  ΔP 136 626,9 Pa, P sortie 63 373 Pa — la prose tapée à la main concordait) et de
  `004-hydraulic/valve_3_voies.rst` (ouverture 50 %, Kvs 30, ΔP 0,2592 bar, DN80
  conseillé). Note au lecteur sur les traces imprimées par `StraightPipe`
  (« 200000.000 bar » sur des pascals — entrée existante de `BUGS_LIB.md`).
- Banc : les deux pages cran 2 → 4. Plus aucune page au cran 1, 2 ou 3.
- Build : 0 warning. Bug bibliothèque : aucun nouveau.
- Suivant : pages non mesurées (36), en commençant par `002-thermodynamic_cycles`.

## 2026-09-28 14:05 — Première mesure de 6 pages de cycles ; capteurs et signaux réparés
- Unité : pages non mesurées de `002-thermodynamic_cycles` (contenu d'abord).
- Mesure : `ballon_stratifie`, `dessalement_evaporation`, `echangeurs` → cran 2
  (sorties à publier) ; `capteur_signaux` → cran 1 (`NameError: CIBLE`) ;
  `combustion_moteurs` → cran 1 (`cantera` absent) ; `distillation` → cran 1
  (`thermo` absent).
- Fait : `capteur_signaux.rst` — l'exemple `SignalLink` visait une cible `CIBLE`
  jamais définie ; ajout d'une cible réelle (seconde `Source` d'eau), lecture de
  `list_model_signals`, impression de la consigne reçue (25 °C transmis).
  Sorties réelles des 3 blocs publiées (capteur, lien, PID).
- Banc : `capteur_signaux.rst` cran 1 → 4.
- Build : 0 warning. Bug bibliothèque : aucun.
- Écarté pour ce tour : `combustion_moteurs` et `distillation` dépendent de
  paquets absents de la machine (`cantera`, `thermo`) — à examiner : dépendance
  optionnelle de la bibliothèque ou exemple à réécrire.
- Suivant : publier les sorties des 3 pages au cran 2.

## 2026-09-28 14:12 — Cycles : sorties réelles du ballon stratifié, du dessalement/évaporation, des échangeurs
- Unité : B (pages au cran 2) — contenu d'abord.
- Fait : 10 sorties réelles publiées par `tools/publier_sorties.py` —
  `ballon_stratifie.rst` (profil 69,9 → 69,3 °C, 289,25 kWh stockés),
  `dessalement_evaporation.rst` (5 blocs : évaporateur, MVR 22,36 kW, osmose inverse
  4,4 kWh/m³, MED GOR 1,85, séchoir 2667 kJ/kg — dans la plage 2500–2700 annoncée par
  la prose), `echangeurs.rst` (4 blocs : NUT 1,195 / efficacité 0,545 / 136,8 kW, etc.).
  Relu : aucune trace parasite, aucune valeur en contradiction avec la prose.
- Banc : les trois pages cran 2 → 4.
- Build : 0 warning. Bug bibliothèque : aucun.
- Suivant : mesurer les 10 pages de cycles restantes non mesurées.

## 2026-09-28 14:25 — Mesure des 10 dernières pages de cycles ; flowsheet réparé
- Unité : pages non mesurées de `002-thermodynamic_cycles` + la seule qui plante.
- Mesure : `ng_boiler_efficiency`, `ng_heating_value` → cran 4 ; `froid_absorption`,
  `geothermie_solaire`, `hydrogene_piles`, `melangeur_flash_stockage`,
  `raccords_fittings`, `refrigeration` → cran 2 (sorties à publier) ;
  `ejecteur_tour_refroidissement` → cran 2 (une ligne publiée absente de la sortie
  réelle : à confronter) ; `outils_diagrammes` → cran 1 (`NameError: EVAP`).
- Fait : `outils_diagrammes.rst`, exemple `FlowsheetSolver` — il supposait quatre
  composants `EVAP`/`COMP`/`COND`/`DET` jamais créés. Réécrit sur les API réelles
  (Evaporator, Compressor HP 10 bar η 0,7, Condenser sous-refroidissement 3 K,
  Expansion_Valve BP 3 bar, R134a 1 kg/s, estimation initiale du recyclage). Mesuré :
  convergé en 2 itérations, coupure DET → EVAP, Q_evap **152,44 kW**, Q_cond
  **189,18 kW** (écart 36,7 kW = travail du compresseur). Sorties publiées.
- Banc : `outils_diagrammes.rst` cran 1 → 4.
- Build : 0 warning. Bug bibliothèque : aucun.
- Suivant : `ejecteur_tour_refroidissement` (sortie publiée à remettre d'accord),
  puis les 6 pages de cycles à sorties non publiées.

## 2026-09-28 14:32 — Éjecteur et tour de refroidissement : faux écart de sortie levé
- Unité : `002-thermodynamic_cycles/ejecteur_tour_refroidissement.rst` (cran 2, « ligne
  publiée absente de la sortie réelle »).
- Constat : la ligne en cause n'était pas une sortie mais le schéma ASCII des
  connexions internes de l'éjecteur (bloc `text`) ; le banc le lisait comme une
  sortie parce que la phrase qui le précède contient « sortie recomprimée ».
- Fait : schéma annoncé par « Schéma des connexions internes : » — plus clair pour
  le lecteur, et le bloc n'est plus confondu avec une sortie. Aucune valeur modifiée.
- Banc : cran 2 → 4 (toutes les sorties publiées étaient conformes).
- Build : 0 warning. Bug bibliothèque : aucun.
- Suivant : les 6 pages de cycles à sorties non publiées.

## 2026-09-28 15:05 — Cycles : sorties réelles de 6 pages (reprise après arrêt mémoire)
- Contexte : le tour précédent avait été interrompu par Claude Code (mémoire
  insuffisante) ; boucle arrêtée, reprise sur demande de l'utilisateur. Publication
  faite page par page pour ménager la mémoire.
- Fait : 20 sorties réelles publiées par `tools/publier_sorties.py` —
  `froid_absorption` (4 blocs), `geothermie_solaire` (4), `hydrogene_piles` (4),
  `melangeur_flash_stockage` (3), `raccords_fittings` (2), `refrigeration` (3 : cuve
  −25,15 °C, groupe 3000 W, simulation 6 h → −39,95 °C).
- Banc : les 6 pages cran 2 → 4.
- Constaté : un autre travail est en cours dans l'arbre (découpage de
  `011-cee/index.rst` en 7 pages, `tools/pages_cee.py`). Non touché, non commité ;
  le `banc_doc.json` commité ne contient que les 6 pages de ce tour.
- Build : voir commit. Bug bibliothèque : aucun.
- Suivant : `combustion_moteurs` et `distillation` (dépendances absentes), puis AHU.

## 2026-09-28 15:20 — Distillation : page débloquée et mesurée
- Unité : `002-thermodynamic_cycles/distillation.rst` (cran 1, `No module named 'thermo'`).
- Constat : `thermo`, `chemicals`, `fluids` sont des dépendances **déclarées** de la
  bibliothèque (`install_requires` de `setup.py`) — le lecteur les a après
  `pip install energysystemmodels` ; seule la machine de mesure ne les avait pas.
  Installées comme outils de mesure (thermo 0.6.1, chemicals 1.5.2, fluids 1.3.1).
  Le fait « thermo absent » de la recette est donc périmé.
- Fait : sorties réelles publiées (flash d'alimentation ; dééthaniseur PR+kij,
  convergé en 8 itérations). Ajout d'une comparaison mesure / référence (table 6-7) :
  T tête 261,2 K (réf. 260,2), T pied 416,1 K (réf. 416,6), QC 3 998 296 kJ/h
  (réf. 4 133 588, −3,3 %), QR 23 100 639 kJ/h (réf. 22 854 385, +1,1 %).
- Banc : cran 1 → 4.
- Build : 0 warning. Bug bibliothèque : aucun (écart à la référence dit au lecteur,
  sans arbitrage).
- Écarté : `combustion_moteurs` — `cantera` n'est **pas** une dépendance déclarée
  (`Combustion/Combustor_cantera.py` est optionnel) : à traiter au prochain tour.

## 2026-09-28 15:35 — Combustion et moteurs : page débloquée, deux défauts inscrits
- Unité : `002-thermodynamic_cycles/combustion_moteurs.rst` (cran 1).
- Constat 1 : `Combustor_cantera` importe `cantera`, **non déclaré** dans
  `install_requires` → `ModuleNotFoundError` chez le lecteur. Installé comme outil de
  mesure (cantera 3.2.0) ; note « installez `cantera` à part » ajoutée ; entrée
  `BUGS_LIB.md`.
- Constat 2 : exemple `GasTurbine` en `ValueError` CoolProp — défauts incohérents
  (cylindrée 1e-4 m³ → 6 g/s d'air pour 70 g/s de combustible, h = 40,3 MJ/kg en
  chambre). Exemple corrigé : `V_s_comp = 0.06` → 3,68 kg/s d'air, 1050 °C,
  **398,4 kW nets, rendement 13,2 %** ; entrée `BUGS_LIB.md` (défauts + absence de
  garde sur la richesse).
- Sorties réelles publiées (4 blocs) ; rapport Cantera de 150+ lignes tronqué
  (``…``) avec note sur les traces de mise au point de la bibliothèque (PCI 50,03 /
  PCS 55,51 MJ/kg pour CH4).
- Banc : cran 1 → 4. Plus aucune page de cycles au cran 1.
- Build : 0 warning.
- Suivant : `003-ahu_modules` non mesurées (air humide, CTA air neuf, CTA générique).

## 2026-09-28 15:50 — CTA : 3 pages mesurées ; CTA générique réparée
- Mesure : `air_humide`, `cta_air_neuf` → cran 4 d'emblée ; `generic_ahu` → cran 1.
- `generic_ahu.rst` : l'exemple `AirRecoveryAHU` se contentait d'un commentaire
  (« colonnes ci-dessus + Fresh/Extracted Air… ») sans ajouter les colonnes → chaque
  ligne échouait et la classe levait `RuntimeError: … aucun point de sortie valide`.
  Colonnes ajoutées pour de vrai (débits 10 000 m³/h, air extrait 20 °C / 45 %,
  efficacité 75 %) → `(12, 54)`. Sortie du 1er exemple remesurée (pandas tronquait :
  `to_string()`) — valeurs changées : MXA 12,03 °C (était 12,01), HC 20,63 kW (20,62),
  post-chauffage 11,48 kW (11,41) ; prose alignée. Renvoi vers un fichier `test/` du
  dépôt privé retiré (inaccessible au lecteur).
- Banc : `generic_ahu` cran 1 → 4 ; `air_humide`, `cta_air_neuf` non mesurées → 4.
- Build : 0 warning. Bug bibliothèque : aucun.
- Suivant : pages non mesurées restantes (IPMVP, météo, PV, achat d'énergie, CEE,
  électrique).

## 2026-09-28 16:15 — IPMVP : mesure des économies rendue autonome ; 5 pages mesurées
- Mesure : `007-ipmvp/exemples` et `mesure_economies` → cran 1 (`FileNotFoundError:
  src/IPMVP/IPMVP_input.xlsx`, chemin du dépôt privé ; le classeur n'est **pas**
  livré par PyPI, `package_data` = `*.ini`, `*.json`) ; `008-meteo/degres_jours` →
  cran 2 (sortie à remettre d'accord) ; `meteociel` → cran 1 (dépassement de 600 s,
  accès réseau) ; `openweathermap` → cran 2 (sortie non publiée).
- Fait (`mesure_economies.rst`) : données mensuelles construites dans l'exemple
  (DJU saisonniers, consommation linéaire en DJU, −18 % exact après oct. 2021).
  Mesuré : ANTE-POST **22,08 %**, POST-ANTE **18,09 %** ; incertitude 60 mois
  234 139 ± 3 765 kWh, 12 mois 46 828 ± 1 684 kWh. Section « Résultats » réécrite
  sur ces valeurs (les chiffres de l'ancien classeur sont retirés). Constaté dans le
  code (`IPMVP.py:688`) : ANTE-POST est rapporté au **mesuré**, pas à la référence
  ajustée → avertissement au lecteur + entrée `BUGS_LIB.md`. Sortie de 192 lignes
  tronquée (`…`) au rapport imprimé par la bibliothèque.
- Banc : `mesure_economies` cran 1 → 4.
- Reporté (images en dernier) : `007_ipmvp_savings.png` vient de l'ancien classeur,
  à régénérer sur les données de l'exemple.
- Build : 0 warning.
- Suivant : `007-ipmvp/exemples.rst` (même lecture de classeur).

## 2026-09-28 16:25 — Arrêt de la boucle (demande de l'utilisateur : « finaliser »)
- Boucle arrêtée ; aucun réveil programmé.
- Bilan du jour : 18 pages au cran 5, 56 au cran 4 ; plus aucune page de cycles
  thermodynamiques, d'hydraulique, d'aéraulique, de CTA ou de transfert de chaleur
  sous le cran 4. Défauts de la bibliothèque inscrits dans `BUGS_LIB.md` (givre,
  cantera non déclaré, turbine à gaz, base du % IPMVP…).
- Laissé tel quel : le découpage CEE d'une autre session (`011-cee/*.rst`,
  `tools/pages_cee.py`), non commité.
- Reste à faire : section « État mesuré à l'arrêt de la boucle » de `ROADMAP_DOC.md`.

## 2026-11-22 — Reprise de la boucle : A5 soldé
- Unité : A5 — `api.rst`.
- Fait : les 30 lignes d'import de `api.rst` exécutées une à une : 0 échec (la correction datait de `e28071d`, la feuille de route n'avait pas suivi). A5 passé à `fait`.
- Banc : `api.rst` cran 4 ; 135 pages mesurées, 61 au cran 5, 44 au cran 4, 30 sans exemple.
- Note : `py -3.12` n'est plus installé ; le banc tourne sous `py -3.13` (`PYTHONIOENCODING=utf-8`). `--page` attend le chemin `docs/source/<page>.rst`. Pas de `src/` dans ce dépôt.
- Build Sphinx : non relancé (aucun .rst modifié).
- Suivant : `api.rst` vers le cran 5 ou B5/B3.

## 2026-11-22 — B3 : `cta_air_neuf` cran 4 -> 5
- Unité : `003-ahu_modules/cta_air_neuf.rst`.
- Fait : sortie réelle publiée (DataFrames de `HeatingCoil` et `Humidifier`) à la place de chiffres recopiés ; table « Paramètres à personnaliser » ; variante exécutée (air 12 °C, adiabatique : 10,4 kW, sortie 12,6 °C, HR 99,2 %) ; pièges mesurés (consigne inatteignable -> `ValueError` à HR 141 %, consigne sous l'humidité entrante -> `F_water = 0`, `RH` > 100 non contrôlé).
- Défaut de lib : `FreshAir` accepte `RH = 120` -> `BUGS_LIB.md`.
- Banc : 62 pages au cran 5 (+1), aucun recul. Build Sphinx : 0 warning.
- Suivant : `generic_ahu.rst`, puis `air_humide.rst` (cran 4 -> 5).

## 2026-11-22 — B3 : `generic_ahu` cran 4 -> 5
- Unité : `003-ahu_modules/generic_ahu.rst`.
- Fait : table « Paramètres à personnaliser » (humidificateur, type d'échangeur, efficacité, % de recyclage) ; variante exécutée **roue enthalpique** : même données, humidificateur adiabatique, 0 ligne refusée (contre 8), batterie chaude 22 kW contre 84 kW ; piège mesuré : la colonne `Erreur` n'existe que si une ligne a échoué (`KeyError` sinon).
- Banc : 63 pages au cran 5 (+1), aucun recul. Build Sphinx : 0 warning.
- Écueil du banc : un paragraphe contenant le mot « extrait » (« air extrait ») avant un bloc le fait traiter en *extrait* (seuls ses imports sont exécutés) -> sortie « absente ». Éviter ce mot avant un bloc à exécuter.
- Observé, non publié : `heat plate exchanger` + `vapeur` donne `POSTHC_Outlet_T` = 18,6 °C pour une consigne de 18 °C (à instruire).
- Suivant : `air_humide.rst` (cran 4 -> 5).

## 2026-11-22 — B3 : `air_humide` cran 4 -> 5
- Unité : `003-ahu_modules/air_humide.rst`.
- Fait : valeurs en commentaire (`# ->`) remplacées par des `print` exécutés et une sortie réelle ; l'enthalpie publiée (50,132) était fausse, la lib donne 50,324 ; table de personnalisation (`T_db`, `RH`, `P`, `method`) ; variante altitude 1 500 m (w 11,878 g/kg, rho 0,979) ; pièges mesurés (RH 120 / -5 acceptés, T 300 -> None).
- Défauts de lib : `BUGS_LIB.md` (entrées non contrôlées, `T_sat` en échec).
- Banc : 64 pages au cran 5 (+1), aucun recul. Build : 0 warning. B3 soldé.
- Suivant : B4 `010-achat-energie`, B5 `011-cee`, B6.

## 2026-11-22 — B6 : `composite_wall_heat_transfer` cran 4 -> 5
- Unité : `001-heat_transfer/composite_wall_heat_transfer.rst`.
- Fait : table « Paramètres à personnaliser » (épaisseur, `material`, `conductivity`, `he`/`hi`, `Ti`/`Te`/`A`) et variante exécutée sur l'épaisseur d'isolant 5/10/15 cm (R 2,018 / 3,685 / 5,351 ; flux 148,7 / 81,4 / 56,1 W). Feuille de route resynchronisée : B4 et B5 sont déjà au cran 5 au banc.
- Banc : 65 pages au cran 5 (+1), aucun recul. Mesure faite sous Python 3.13 (`py -3.12` absent de la machine). Build Sphinx : 0 warning (-W).
- Suivant : `corps_parallelepipedique.rst`, `pipe_insulation_analysis.rst` (cran 4 -> 5), puis les cran 4 de `002-thermodynamic_cycles`.

## 2026-11-22 — B6 : `corps_parallelepipedique` et `pipe_insulation_analysis` cran 4 -> 5
- Unité : `001-heat_transfer/` (2 pages ; les 3 pages cran 4 du paquet sont soldées).
- Fait : tables de personnalisation et variantes exécutées (boîte à 5 faces isolées : 1 956,6 -> 190,0 W ; tuyau DN 80 laine minérale 2/4/8 cm et nu : 11 974,5 / 8 050,0 / 5 486,7 / 40 726,5 W).
- Défauts de lib : `BUGS_LIB.md` (dimensions négatives acceptées, `Tp` < `Ta` -> `TypeError` complex).
- Banc : 67 pages au cran 5 (+2), aucun recul. Python 3.13. Build Sphinx : 0 warning (-W).
- Suivant : cran 4 de `002-thermodynamic_cycles` (chiller, condenseur_evaporateur, pompe, refrigeration…).


## 2026-11-23 — B1 / B-chiller : `chiller` cran 4 -> 5
- Unité : `002-thermodynamic_cycles/chiller.rst` (fiche de lecture de `Chiller.py` : défauts réels des clés, `Q_comp` optionnel qui fixe le débit).
- Fait : table « Paramètres à personnaliser » (9 clés, défaut si la clé manque, effet) à la place de l'ancien tableau ; trois variantes exécutées — trois fluides à débit égal (R717 : `Tdischarge_target` actif, `Q_losses` 55,55 kW), puissance compresseur imposée 50 kW (débit 1,646 kg/s, EER inchangé), **cycle assemblé à la main** (5 composants + `Fluid_connect`, EER 5,072 / COP 6,072 identiques ; désurchauffeur 17,03 kW, titre 0,232) ; cas limite refusé exécuté (R744 à 40 °C, `ValueError`) ; pièges mesurés.
- Défauts de lib : `BUGS_LIB.md` (dictionnaire omis ou vide ignoré -> `TypeError` opaque ; `print` « test HP calculation » du compresseur).
- Banc : 68 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `condenseur_evaporateur.rst`, `pompe.rst`, `refrigeration.rst` (cran 4 -> 5).

## 2026-11-23 — G2b : configuration du coude (demande de l'utilisateur)
- Unité : `004-hydraulic/coudes_tes_singularites.rst` (fiche de lecture de `Hydraulic/EdgedBend.py`, `HandbookCorrections.py`, nœuds IHM `edged_bend.py` / `curved_bend.py`).
- Fait : section « Configurer un coude : l'angle se mesure par rapport à quoi ? » (angle de **déviation** entre le prolongement de l'axe d'entrée et l'axe de sortie ; angle intérieur = 180° − delta ; orientation dans l'espace sans effet ; `d_hyd` intérieur ; `R_0` à l'axe) ; table de saisie Python (m, rad) / IHM (mm, degrés, défauts du nœud) ; tableau de choix vif / cintré / serpentin ; `EdgedBend` porté au squelette complet : exemple DN50 90° (521 Pa, 3× le 1,5 D), table de personnalisation, variante exécutée angle 30–180° vif contre 1,5 D, cas limites (degrés au lieu de radians, 270°/−90°, corrections handbook, refus `roughness_multiplier = 0`). Deux schémas générés par `docs/generate_param_diagrams.py` : `param_angle_coude.svg`, `param_edgedbend.svg` (contrôlés visuellement, aucun débordement). Renvoi depuis `005-aeraulic/coude_aeraulique.rst`.
- Défauts de lib : `BUGS_LIB.md` (angle et diamètre non contrôlés, multiplicateurs handbook sans citation, coude vif moins coûteux que le 1,5 D sous 45° à confronter à la source).
- Banc : `coudes_tes_singularites` et `coude_aeraulique` au cran 5 (6 et 3 blocs), aucun recul. Build Sphinx -W : 0 warning.
- Note : régénérer `generate_param_diagrams.py` modifie aussi les 6 `assemblage_*.svg` (icônes changées dans la lib par une autre session) ; non commités ici.
- Suivant : G2b `SuddenContraction` (`reduction_section.rst`), ou B1 `condenseur_evaporateur.rst`.

## 2026-11-23 — Chaudière électrique et appoint électrique d'une chaufferie gaz (France)

- Unité : item 6c de la loop librairie (`EnergySystemModels`, commits `78b10a87`, `19ae3bb0`).
- Fait :
  - `002-thermodynamic_cycles/chaudiere_electrique.rst` : `ThermodynamicCycles.ElectricBoiler`
    branchée Source → `Fluid_connect` → chaudière → Sink ; table de personnalisation ;
    variante puissance utile imposée ; refus au-delà de P_max / sous P_min ; nœud 511.
  - `010-achat-energie/appoint_electrique_spot.rst` : `Facture.HybridHeatDispatch`,
    **France uniquement** (TURPE, accise, réserves de RTE) ; seuil spot, six
    souscriptions par plage, variante avec capacité aFRR ; limites déclarées ;
    nœud 986. Ligne ajoutée au tableau des calculateurs `Facture`.
- Mesuré : banc **cran 5** pour les deux pages (137 pages mesurées) ; build Sphinx
  0 avertissement, 0 erreur.
- Données de l'exemple d'optimisation : **synthétiques** (formules), pas une mesure.

## 2026-11-23 — B1 : `condenseur_evaporateur` cran 4 -> 5
- Unité : `002-thermodynamic_cycles/condenseur_evaporateur.rst` (fiche de lecture de `Condenser.py` et `Evaporator.py`).
- Fait : pour le condenseur et l'évaporateur, table « Paramètres à personnaliser », variante exécutée (sous-refroidissement 0/3/6/10 K : Q_cond 196,50 -> 211,17 kW/(kg/s) ; pression 8/10/14 bar ; évaporation -10/-5/0/+5 °C : Q_evap 141,35 -> 150,49 kW/(kg/s) depuis un liquide à 39,5 °C détendu isenthalpe ; surchauffe 0 à 10 K), cas limite refusé exécuté (au-dessus du point critique, `ValueError`), pièges mesurés (`LP_bar` prioritaire sur `Ti_degC`, `Tfluid_i` qui double au second appel, entrée liquide et sous-refroidissement négatif acceptés).
- Défauts de lib : `BUGS_LIB.md` (Condenser / Evaporator).
- Banc : 71 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `pompe.rst`, `refrigeration.rst` (cran 4 -> 5).

## 2026-11-23 — B1 : `pompe` cran 4 -> 5
- Unité : `002-thermodynamic_cycles/pompe.rst` (fiche de lecture de `Pump.py` : deux modes, `_check_operating_point`, drapeaux `extrapolated` / `operating_point_found`).
- Fait : table « Paramètres à personnaliser » ; variante courbe constructeur (35 m à débit nul) 2 à 4 bar : 35,21 -> 14,77 m³/h, extrapolation signalée sous 2,5 bar ; variante mode thermodynamique (pompe alimentaire 10 kg/s, 0,1 -> 80 bar) : W_pump 80,39 / 107,19 / 160,78 kW à eta 1 / 0,75 / 0,5 ; cas limite refusé (listes de longueurs différentes, `ValueError`) ; piège exécuté : refoulement hors de portée rendu sans exception (`operating_point_found = False`, 0,1 m³/h).
- Défauts de lib : `BUGS_LIB.md` (courbe par défaut non centrifuge, hors de portée sans exception, messages, `print` de la source).
- Banc : 72 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `refrigeration.rst` (cran 4 -> 5).

## 2026-11-23 — B1 : `refrigeration` cran 4 -> 5
- Unité : `002-thermodynamic_cycles/refrigeration.rst` (fiche de lecture de `ColdStorageTank.py` et `RefrigerationBangBang.py`).
- Fait : table « Paramètres à personnaliser » ; variante exécutée « dimensionner le groupe et le différentiel » (2 kW d'apports : marche 79,6 / 66,7 / 50,0 / 33,3 % et 7,2 / 12 / 18 / 24 démarrages/h pour 2,5 / 3 / 4 / 6 kW ; différentiel 0,5 / 1 / 2 K -> 24 / 12 / 6 démarrages/h ; contrôle à la main 12,3 cycles/h) ; cas limites exécutés (pas 10 / 60 / 300 s, seuils inversés) ; pièges nommés ; renvois vers `013-simulation-temporelle`.
- Défauts de lib : `BUGS_LIB.md` (aucune saisie contrôlée, pas de temps sans garde).
- Banc : page au cran 5 (74 pages au cran 5 avec la page `reseau_thermique` d'une autre session, non commitée ici), aucun recul. Build Sphinx -W : 0 warning.
- Note : `banc_doc.json` commité avec la seule entrée `refrigeration` (l'entrée `reseau_thermique` de l'autre session reste dans la copie de travail).
- Suivant : `sink.rst`, `fluid_source.rst` (cran 4 -> 5).

## 2026-11-23 — Réseau thermique : port de chaleur et résistances

- Unité : `HeatTransfer.ThermalNetwork` (librairie) et sockets de chaleur PyqtSimulator.
- Fait : `001-heat_transfer/reseau_thermique.rst` — paroi en réseau (retrouve
  `CompositeWall`, 91,50 W), table des éléments, variante tuyau calorifugé
  (convection naturelle ∥ rayonnement), pièges, nœuds 987 / 988 et mode
  « Port de chaleur » du tuyau droit.
- Mesuré : banc **cran 5** (138 pages mesurées) ; build Sphinx 0 avertissement.

## 2026-11-23 — B1 : `sink` cran 4 -> 5
- Unité : `002-thermodynamic_cycles/sink.rst` (fiche de lecture de `Sink.py`).
- Fait : table « Paramètres à personnaliser » (ports, `Po_bar`, sorties lues) ; variante exécutée eau / vapeur à 10 bar (150 °C liquide 3,9 m³/h ; vapeur saturée + 1 % 722,3 m³/h ; 250 °C 837,9 m³/h) ; cas limite (puits non raccordé : message imprimé, `df` vide, pas d'exception) ; pièges exécutés (pression figée au premier calcul, diphasique sans `df`).
- Défauts de lib : `BUGS_LIB.md` (Sink).
- Banc : 75 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `fluid_source.rst` (cran 4 -> 5).

## 2026-11-23 — Réseau thermique : ballon en port de chaleur, rayonnement entre deux surfaces

- Unité : EnergySystemModels `16b7001f`.
- Fait : `001-heat_transfer/reseau_thermique.rst` — `RadiationExchange` dans la
  table (Cengel & Ghajar 2015 éq. 13-36 / 13-37), exemple exécuté des plaques
  parallèles (Ex. 13-7 : 3 626 W/m² avec σ CODATA, 3 625 publiés avec σ arrondi),
  ballon de stockage en « Port de chaleur » (équivalent G (T − T_eq), linéarisé
  signalé).
- Mesuré : banc cran 5 (3 blocs) ; build Sphinx 0 avertissement.

## 2026-11-23 — B1 : `fluid_source` cran 4 -> 5
- Unité : `002-thermodynamic_cycles/fluid_source.rst` (fiche de lecture de `Source.py` : entrées obligatoires, ordre de lecture des débits, remise à `None`).
- Fait : table « Paramètres à personnaliser » ; variante exécutée « un débit de gaz naturel dans trois unités » (méthane 5 bar / 10 °C : 1 000 Nm³/h = 1 055,3 Sm³/h = 208,4 m³/h réels = 717,5 kg/h) ; cas limite refusé (`Ti_degC` absent -> `MissingInputError`) ; pièges exécutés (deux débits saisis, aucun débit, eau à 100 °C sous 1 atm = vapeur, débits remis à `None`).
- Défauts de lib : `BUGS_LIB.md` (Source).
- Banc : 76 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `detente_distributeurs.rst` (cran 4 -> 5).

## 2026-11-23 — B1 : `detente_distributeurs` cran 4 -> 5
- Unité : `002-thermodynamic_cycles/detente_distributeurs.rst`, modèle `Expansion_Valve` (fiche de lecture de `Expansion_Valve.py`). Les distributeurs `DCV_*` restent sans variante (à traiter à part si utile).
- Fait : table « Paramètres à personnaliser » ; variante exécutée « gaz de flash et effet frigorifique » (R134a condensé à 40 °C : flash 31,2 / 27,5 / 23,9 % pour 0 / 5 / 10 K de sous-refroidissement, effet frigorifique 139,25 -> 153,94 kJ/kg ; évaporation +5 / -5 / -10 / -25 °C : flash 25,5 -> 41,3 %) ; cas limite refusé (`Outlet.P` absent, `TypeError` CoolProp) ; piège exécuté (sortie à pression plus haute acceptée).
- Défauts de lib : `BUGS_LIB.md` (Expansion_Valve).
- Banc : 77 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `distillation.rst` (cran 4 -> 5).

## 2026-11-23 — B1 : `dessalement_evaporation` cran 4 -> 5 (modèle MVR)
- Unité : `002-thermodynamic_cycles/dessalement_evaporation.rst`, modèle `MVR` (fiche de lecture de `MVR.py`, contrôles d'entrée existants). Les quatre autres modèles de la page restent sans variante.
- Fait : table « Paramètres à personnaliser (MVR) » ; variante exécutée « ce que coûte chaque kelvin de lift » (1 bar : 3 / 5,5 / 8 / 12 K -> 6,8 / 12,4 / 18,1 / 27,3 kWhe/t, COP équivalent 92,5 -> 22,6 ; 5,5 K à 0,3 / 2 bar -> 14,0 / 11,5 kWhe/t) ; trois cas refusés exécutés (`dT_lift` 0, `eta_is` 1,2, débit absent) ; pièges (débit négatif accepté, ports sans P ni h).
- Défauts de lib : `BUGS_LIB.md` (MVR).
- Banc : 78 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `distillation.rst` (cran 4 -> 5).

## 2026-11-23 — B1 : `distillation` cran 4 -> 5 (Deethanizer)
- Unité : `002-thermodynamic_cycles/distillation.rst`, modèle `Deethanizer` (fiche de lecture : `solve`, cas 1-3, `_build_pressure_profile`).
- Fait : table « Paramètres à personnaliser » ; variante exécutée « ce que rapporte le reflux optimal » (cas 1 / 2 / 3 : QC 1 111 / 1 122 / 866 kW, QR 6 417 / 6 487 / 6 215 kW, séparation identique ; reflux optimal -22 % de froid au condenseur) ; cas limite refusé (profil de pression de 3 valeurs, `ValueError`) ; pièges exécutés (`case=4` -> `LinAlgError`, couple de pression négatif accepté).
- Défauts de lib : `BUGS_LIB.md` (Deethanizer).
- Banc : 79 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `froid_absorption.rst` (cran 4 -> 5).

## 2026-11-23 — B1 : `froid_absorption` cran 4 -> 5 (AbsorptionChiller)
- Unité : `002-thermodynamic_cycles/froid_absorption.rst`, modèle `AbsorptionChiller` (fiche de lecture de `AbsorptionChiller.py` et `LiBrH2O.concentration`). Absorber, Desorber, AmmoniaWater restent sans variante.
- Fait : table « Paramètres à personnaliser » ; variante exécutée chaleur motrice 70 / 80 / 90 / 110 °C x rejet 30 / 35 °C (100 kW de froid : Q_gen 167,6 -> 93,6 kW à 30 °C, 229,9 -> 119,8 kW à 35 °C ; plage de dégazage 0,2 % à 70 / 35) ; lecture : la plage dit si la machine tourne, lignes à 110 °C hors domaine ; cas limites exécutés (aucun refusé : plage négative, titre plafonné, COP négatif) ; pièges.
- Défauts de lib : `BUGS_LIB.md` (AbsorptionChiller).
- Banc : 80 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `geothermie_solaire.rst` (cran 4 -> 5).

## 2026-11-23 — B1 : `geothermie_solaire` cran 4 -> 5 (BoreholeHeatExchanger)
- Unité : `002-thermodynamic_cycles/geothermie_solaire.rst`, modèle `BoreholeHeatExchanger` (fiche de lecture : trois modes, `_bracket`, `_penalty`). Le capteur solaire reste sans variante.
- Fait : table « Paramètres à personnaliser (sonde) » ; variante exécutée (8 kW prélevés, fluide >= 0 °C : lambda 1,5 / 2 / 2,5 / 3 -> 604,7 / 473,5 / 394,8 / 342,4 m ; 1 / 10 / 25 ans -> 400,3 / 473,5 / 502,7 m ; 1 / 4 / 9 sondes à 6 m -> 473,5 / 760,8 / 1 239,4 m au total) ; cas limite refusé (sondes confondues, `ValueError` E1) ; pièges exécutés (limite du mauvais côté -> longueur négative, limite = sol -> `ZeroDivisionError`, lambda négatif accepté).
- Écueil banc rencontré à nouveau : « 8 kW extraits » dans les trois lignes avant un bloc l'a classé en extrait (RECUL au cran 2) ; reformulé « prélevés ».
- Défauts de lib : `BUGS_LIB.md` (BoreholeHeatExchanger).
- Banc : 81 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `hydrogene_piles.rst` (cran 4 -> 5).

## 2026-11-24 — B1 : `hydrogene_piles` cran 4 -> 5 (Electrolyzer)
- Unité : `002-thermodynamic_cycles/hydrogene_piles.rst`, modèle `Electrolyzer` (fiche de lecture de `Electrolyzer.py`). FuelCell, Reformer, Gasifier restent sans variante.
- Fait : table « Paramètres à personnaliser (Electrolyzer) » ; variante exécutée « ce que coûte un dixième de volt » (1 MW, 300 cellules, eta_faraday 0,98 : V_cell 1,70 / 1,85 / 2,00 / 2,20 -> 46,1 / 50,2 / 54,3 / 59,7 kWh/kg, chaleur 146 / 215 / 274 / 340 kW) ; deux cas refusés exécutés ; pièges exécutés (V_cell 1,0 V, eta 1,2, n_cells par défaut à 1).
- Défauts de lib : `BUGS_LIB.md` (Electrolyzer).
- Banc : 82 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `ng_boiler_efficiency.rst` (cran 4 -> 5, avec L3 du handbook : scénarios 140 / 80 / 50 °C).

## 2026-11-24 — B1 + L3 (a) : `ng_boiler_efficiency` cran 4 -> 5
- Unité : `002-thermodynamic_cycles/ng_boiler_efficiency.rst` (fiche de lecture : `NG_Boiler_Efficiency`, `FlueGasPort.enthalpy_at` / `condensation_heat`).
- Fait : table « Paramètres à personnaliser » ; variante exécutée « économiseur ou condenseur » (L3 a du handbook) : fumées 180 -> 140 / 80 / 50 °C = 396 / 983 / 1 274 kW sensibles, 0 / 0 / 815 kW latents, 1 187 kg/h de condensat, rosée 57,2 °C — **valeurs de contrôle du livre retrouvées à l'unité** ; variante excès d'air (O2 1,5 -> 7 % : rendement PCI 92,70 -> 90,61 %) ; cas limite refusé (`boiler_type` inconnu) ; pièges exécutés (fumées à 10 °C -> 112 %, O2 négatif, composition à 50 %).
- Défauts de lib : `BUGS_LIB.md` (NG_Boiler_Efficiency).
- Banc : 83 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `ng_heating_value.rst` (cran 4 -> 5) ; L3 (b) four 500 kW reste ouvert.

## 2026-11-24 — B1 : `ng_heating_value` cran 4 -> 5
- Unité : `002-thermodynamic_cycles/ng_heating_value.rst` (fiche de lecture de `NG_Heating_Value.py` : tableau interne de 12 constituants, `to_dataframe`).
- Fait : section « Lire le résultat » (deux lignes « HHV vol », lecture par position) ; table « Paramètres à personnaliser » ; variante exécutée « injection d'hydrogène » (0 / 5 / 10 / 20 / 30 % : PCS 11,326 -> 8,983 kWh/Nm³, -20,7 % ; Wobbe -7,4 %) ; cas limites exécutés (aucun refusé : somme 0,5, C2H4, casse) ; pièges (constituant inconnu = inerte, Cp en kJ/kg/K mal pondéré, conditions de référence).
- Défauts de lib : `BUGS_LIB.md` (NG_Heating_Value).
- Banc : 84 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `outils_diagrammes.rst` (dernier cran 4 de B1).

## 2026-11-24 — B1 : `outils_diagrammes` cran 4 -> 5 (analyse de Carnot) — B1 soldé
- Unité : `002-thermodynamic_cycles/outils_diagrammes.rst`, module `Carnot_Cycle_Analysis` (fiche de lecture : `add_machine`, ratio, `plot`).
- Fait : table « Paramètres à personnaliser » ; variante exécutée « comparer des pompes à chaleur de régimes différents » (quatre machines d'exemple, ratio à Carnot 41 à 47 %) ; cas limite refusé (`plot()` sans machine) ; pièges exécutés (ratio 1,09 accepté, lift nul -> `ZeroDivisionError`).
- Défauts de lib : `BUGS_LIB.md` (Carnot_Cycle_Analysis).
- Banc : 85 pages au cran 5 (+1), aucun recul ; **toutes les pages à exemples de `002-thermodynamic_cycles` sont au cran 5** : B1 passe à `fait`. Build Sphinx -W : 0 warning.
- Suivant : B2 `004-hydraulic` — `TA_valve.rst` avec la demande L1 du handbook.

## 2026-11-24 — B2 + L1 : `TA_valve` cran 4 -> 5
- Unité : `004-hydraulic/TA_valve.rst` (fiche de lecture de `Hydraulic/TA_Valve.py` : `get_kv_value`, contrôles de `dn` et `nb_tours`).
- Fait : table « Paramètres à personnaliser » ; variante exécutée L1 du handbook « diamètre d'une vanne d'équilibrage et finesse de réglage » (`position_pour`) — **valeurs du livre retrouvées à l'identique** (Kv requis 3,64 ; STAD-DN20 à DN50 : 2,95 / 2,00 / 1,55 / 1,10 / 0,85 tr ; -13,9 / -20,7 / -19,6 / -19,7 / -20,2 % à -1/4 tour) ; réserve Kv non transposables ; deux cas refusés exécutés ; note `dn` corrigée (la forme courte « DN65 » / 65 est refusée, la page disait le contraire).
- Défauts de lib : `BUGS_LIB.md` (TA_Valve).
- Banc : 86 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `perte_pression_lineaire.rst` avec L2 (StraightPipe, fonction `troncon`).

## 2026-11-24 — B2 + L2 : `perte_pression_lineaire` cran 4 -> 5
- Unité : `004-hydraulic/perte_pression_lineaire.rst` (fiche de lecture de `Hydraulic/StraightPipe.py` : modes direct / inverse, `material`, `include_static_head`, `alpha`).
- Fait : sortie publiée de l'exemple existant remise à jour (les trois lignes de trace n'existent plus : RECUL préexistant constaté au banc) ; table « Paramètres à personnaliser » ; variante exécutée L2 du handbook (`troncon`) — **valeurs du livre retrouvées à l'identique** (DN100/125/150 à 90 m³/h : 234 748 / 76 468 / 30 823 Pa ; DN125 à 100/80/60/50 % : P hydraulique 1 912 / 1 005 / 440 / 261 W, exposants 1,87 / 2,87) ; deux cas refusés exécutés (matériau inconnu, pression de sortie non physique) ; piège exécuté (alpha vertical par défaut + hauteur statique = 24,5 bar).
- Défauts de lib : `BUGS_LIB.md` (StraightPipe).
- Note banc : lancer avec `PYTHONIOENCODING=utf-8`, sinon l'affichage d'une ligne contenant « → » plante dans la console Windows.
- Banc : 87 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : B2, pages `004-hydraulic` restantes au cran 4 (`clapet_volet`, `coups_de_belier`, `dimensionnement_vannes`…), ou L5 (scènes hydrauliques).

## 2026-11-24 — B2 : `clapet_volet` cran 4 -> 5
- Unité : `004-hydraulic/clapet_volet.rst`, modèle `MovableFlap` (fiche de lecture : tables Idel'chik 4.23, interpolation, contrôles).
- Fait : la page n'était qu'une fiche (« exemple à écrire ») : ajout « À quoi ça sert », exemple exécuté (DN200, 100 m³/h d'eau, 45° : zeta 3,00, 1 171 Pa), table « Paramètres à personnaliser », variante exécutée angle 15–90° x trois types (4 293 -> 780 Pa pour un volet haut), deux cas refusés, piège exécuté (angle hors 15–90° ramené à la borne).
- Défauts de lib : `BUGS_LIB.md` (MovableFlap).
- Banc : 88 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `coups_de_belier.rst` (B2).

## 2026-11-24 — B2 : `coups_de_belier` cran 4 -> 5
- Unité : `004-hydraulic/coups_de_belier.rst`, fonctions `liquid_bulk_modulus`, `wave_speed`, `joukowsky_head` du module `transient` (Frelin, TI BM 4 176). La simulation de réseau reste dans `013-simulation-temporelle/coup_de_belier.rst` (renvoi, pas de doublon).
- Fait : page « fiche » complétée : à quoi ça sert, exemple exécuté (acier DN200, 1,5 m/s : c 1 277 m/s, 195 m = 19,1 bar, 2L/c 1,57 s pour 1 000 m), table « Paramètres à personnaliser », variante matériau (acier / fonte / PVC / PEHD : 19,1 / 18,4 / 5,4 / 4,3 bar ; 2L/c 1,6 -> 6,9 s), cas limite refusé (épaisseur nulle), pièges (tube épais accepté, Joukowsky = maximum, signe de delta_V, pression de service à ajouter).
- Défauts de lib : `BUGS_LIB.md` (transient).
- Banc : 89 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `dimensionnement_vannes.rst` (B2).

## 2026-11-24 — B2 : `dimensionnement_vannes` cran 4 -> 5
- Unité : `004-hydraulic/dimensionnement_vannes.rst`, module `control_valve` (fiche de lecture : FF, dp_max, cavitation_state, q_max, table des constantes N par unité).
- Fait : page « fiche » complétée : à quoi ça sert, exemple exécuté (eau à 130 °C, 6 -> 3 bar, 20 m³/h : Kv 11,2, dp_max 2,83 bar, cavitation), table « Paramètres à personnaliser », variante contre-pression x FL (soupape 0,90 / papillon 0,55 : dp_max 2,83 / 1,06 bar ; aucune / cavitation / flashing), deux cas refusés (entrée vaporisée `OutOfRangeError`, unité de coefficient inconnue), pièges exécutés (pv > pc et FL > 1 acceptés, table Kv réduite à N9).
- Défauts de lib : `BUGS_LIB.md` (control_valve).
- Banc : 90 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `elargissement_section.rst` (B2).

## 2026-11-24 — B2 : `elargissement_section` cran 4 -> 5
- Unité : `004-hydraulic/elargissement_section.rst`, modèles `SuddenExpansion` et `GradualExpansion` (fiche de lecture : Borda-Carnot, tableau / formule Idel'chik, Hooper, signe de `delta_P_static`).
- Fait : exemple exécuté (DN50 -> DN100, 15 m³/h : zeta 0,562, perte 1 264 Pa, remontée +843 Pa), table « Paramètres à personnaliser », variante brusque contre cône 6–180° (6–10° : zeta 0,12, remontée 1 842 Pa soit 87 % de l'énergie cinétique ; 60–180° : légèrement pire que Borda), cas limite refusé (corrélation inconnue), pièges exécutés (diamètres intervertis acceptés par les deux modèles, angle nul -> `ZeroDivisionError`).
- Défauts de lib : `BUGS_LIB.md` (SuddenExpansion / GradualExpansion).
- Banc : 91 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `entree_conduite.rst` (B2).

## 2026-11-24 — B2 : `entree_conduite` cran 4 -> 5
- Unité : `004-hydraulic/entree_conduite.rst`, modèle `EntranceShaft` (fiche de lecture : table Idel'chik 3.18, interpolation, contrôles).
- Fait : page « fiche » complétée : à quoi ça sert, note honnête (les six profils ne sont pas décrits par la lib, renvoi au diagramme), exemple exécuté (gaine 400 mm, 3 000 m³/h d'air, schéma 4, h/D 0,5 : zeta 0,75, 19,9 Pa), table « Paramètres à personnaliser », variante h/D x schéma (6,6 à 1 271 Pa), trois cas refusés, piège exécuté (h/D < 0,1 figé).
- Défauts de lib : `BUGS_LIB.md` (EntranceShaft).
- Banc : 92 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `grille_plaque.rst` (B2).

## 2026-11-24 — B2 : `grille_plaque` cran 4 -> 5 (ScreenGrid)
- Unité : `004-hydraulic/grille_plaque.rst`, modèle `ScreenGrid` (fiche de lecture : modes 'legacy' / 'idelchik', k0, régimes de Reynolds). ThickGridPlate reste sans variante.
- Fait : à quoi ça sert, exemple exécuté (DN100, 30 m³/h, phi 0,6, mode idelchik : zeta 0,964, 542 Pa), table « Paramètres à personnaliser », variante porosité x modèle (écart du défaut 'legacy' -14 à -91 %, identique au docstring), deux cas refusés, piège exécuté (Re 71 : signalé hors domaine, non corrigé ; 'legacy' applique un renforcement sans source).
- Défauts de lib : `BUGS_LIB.md` (ScreenGrid).
- Banc : 93 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `lit_grains.rst` (B2).

## 2026-11-24 — B2 : `lit_grains` cran 4 -> 5
- Unité : `004-hydraulic/lit_grains.rst`, modèle `ErgunPackedBed` (fiche de lecture : relation Idel'chik 8.7/8.8, contrôles).
- Fait : à quoi ça sert (formule), exemple exécuté (filtre à sable 1,6 m, 20 m³/h, sable 1 mm, eps 0,42, 1 m : 9,9 m/h, 2,62 kPa), table « Paramètres à personnaliser », variante grains x colmatage (0,5 / 1 / 2 mm ; eps 0,45 -> 0,34 : x 2,4), deux cas refusés, piège exécuté : **rebrancher le même port empile les débits** (219,8 t/h vus pour une source de 50 m³/h), `detach_port` montré.
- Défauts de lib : `BUGS_LIB.md` (Fluid_connect, comportement connu mais silencieux).
- Banc : 94 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `methodes_2k_3k.rst` (B2) ; noter `detach_port` dans `ports_connexions.rst`.

## 2026-11-24 — B2 : `methodes_2k_3k` cran 4 -> 5
- Unité : `004-hydraulic/methodes_2k_3k.rst`, modules `crane_valves` / `crane_data` (sourcés, Crane TP-410) et composants `HooperMethod2K` / `DarbyMethod3K` (fiche de lecture : formules, défauts).
- Fait : à quoi ça sert (deux familles d'outils), exemple exécuté Crane en 2" (K = n x f_T, f_T 0,019 : 0,057 à 11,4), table « Paramètres à personnaliser », variante 10 m³/h en DN50 (47 Pa sphérique -> 9 367 Pa clapet à soulèvement ; K du robinet à soupape 7,48 -> 4,42 de 1 à 12"), deux cas refusés, pièges exécutés (défauts 2K sans source, D_in incohérent accepté, Crane à pleine ouverture seulement).
- Défauts de lib : `BUGS_LIB.md` (HooperMethod2K / DarbyMethod3K).
- Banc : 95 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `orifice.rst` (B2).

## 2026-11-24 — B2 : `orifice` cran 4 -> 5
- Unité : `004-hydraulic/orifice.rst`, modèle `Orifice` (fiche de lecture : `_zeta_thin_orifice`, `_zeta_thick_orifice`, choix du mode).
- Fait : à quoi ça sert (formules réelles du code, pas celles du docstring), exemple exécuté (DN50, trou 25 mm, 10 m³/h : 5,66 m/s, zeta 0,2813, 4 496 Pa), table « Paramètres à personnaliser », variante d x mince/épais (épais 3,1–3,4 fois plus résistant : avertissement, le mode mince omet la ré-expansion), cas limites exécutés (aucun refusé : faute de type, L < d, beta > 1, d = 0 -> 0 Pa, d < 0), pièges.
- Défauts de lib : `BUGS_LIB.md` (Orifice).
- Banc : 96 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `reduction_section.rst` (B2).

## 2026-11-24 — B2 : `reduction_section` cran 4 -> 5
- Unité : `004-hydraulic/reduction_section.rst`, modèles `SuddenContraction` et `GradualContraction` (fiche de lecture : formule Idel'chik 0,5(1-n)^0,75, tableau confuseur, signe de `delta_P_static`).
- Fait : exemple exécuté (DN100 -> DN50, 15 m³/h : zeta 0,403, perte 906 Pa, chute -3 013 Pa), table « Paramètres à personnaliser », variante brusque contre confuseur 10–180° (30° : perte divisée par 9 ; comparaison avec le diffuseur), deux cas refusés, pièges exécutés (corrélation libre pour le brusque, confuseur inversé accepté par défaut, angle nul).
- Défauts de lib : `BUGS_LIB.md` (SuddenContraction / GradualContraction).
- Banc : 97 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `resolution_circuit.rst` (B2).

## 2026-11-24 — B2 : `resolution_circuit` cran 4 -> 5 (solveur nodal)
- Unité : `004-hydraulic/resolution_circuit.rst`, classe `network.HydraulicNetwork` (fiche de lecture : `add_node` / `demand`, `add_branch`, `solve`, `NetworkResult`). L'exemple « fiche à écrire » du solveur nodal est remplacé par un exemple exécuté.
- Fait : variante exécutée « deux départs en parallèle » reliée à L1 : sans vanne 1,92 / 1,08 m³/h ; avec une vanne de Kv 3,64 (celle de `TA_valve`) 1,50 / 1,50 m³/h, le collecteur passe de 13,1 à 25,1 kPa ; table « Paramètres à personnaliser (solveur nodal) » ; deux cas refusés (branche vide, aucun nœud à pression imposée) ; pièges (converged, kg/s, deux moteurs, rebranchement).
- Défauts de lib : aucun nouveau.
- Banc : 98 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning (un soulignement de titre trop court corrigé).
- Suivant : `serpentin.rst` (B2).

## 2026-11-24 — B2 : `serpentin` cran 4 -> 5
- Unité : `004-hydraulic/serpentin.rst`, modèle `Coil` (fiche de lecture : Idel'chik diagramme 6.2, formule / table, `lambda_source_used`, `out_of_domain`).
- Fait : à quoi ça sert (formule), exemple exécuté (tube 20 mm, R0 0,15 m, 10 spires, 0,6 m³/h à 60 °C : 9,42 m, lambda_el 0,0412 table, 2,69 kPa), table « Paramètres à personnaliser », variante R0 x formule / table x tube droit : **la branche formule rend le serpentin moins résistant que le tube droit** (avertissement, `lambda_source='table'` recommandé), deux cas refusés, pièges (rugosité et R0/d < 3 signalés, pas refusés).
- Défauts de lib : `BUGS_LIB.md` (Coil).
- Banc : 99 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `sortie_libre.rst` (B2).

## 2026-11-24 — B2 : `sortie_libre` cran 4 -> 5
- Unité : `004-hydraulic/sortie_libre.rst`, modèle `FreeDischarge` (fiche de lecture : zeta uniforme / profil en puissance).
- Fait : à quoi ça sert (formules), exemple exécuté (rejet d'air 400 mm, 3 000 m³/h : 6,63 m/s, 26,5 Pa), table « Paramètres à personnaliser », variante profil (zeta 1,156 / 1,058 / 1,031) et diamètre de sortie (400 -> 630 mm : 22,1 -> 3,6 W aérauliques), deux cas refusés, piège exécuté (nom de profil inconnu -> uniforme).
- Défauts de lib : `BUGS_LIB.md` (FreeDischarge).
- Banc : 100 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `te_jonction.rst` (B2).

## 2026-11-24 — B2 : `te_jonction` cran 4 -> 5 (DivergingTee)
- Unité : `004-hydraulic/te_jonction.rst`, modèle `DivergingTee` (fiche de lecture : diagrammes 7.18 / 7.20, corrélation `legacy` documentée dans le code). ConvergingTee reste sans variante.
- Fait : exemple exécuté (DN40, 6 m³/h, 30 % en branche : branche zeta 1,027 -> 902 Pa, passage droit -0,072 -> -63 Pa de regain), table « Paramètres à personnaliser », variante Qs/Qc x corrélation (legacy +0,378 à q = 0,5 contre 0 dans la source, écart retrouvé à l'arrondi) et diamètre de branche (25 mm : +55 %), deux cas refusés, pièges (débit de branche imposé, zeta = 1 à débit nul, alpha en radians).
- Défauts de lib : aucun nouveau (l'écart `legacy` est déjà documenté dans le code).
- Banc : 101 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `valve_3_voies.rst` (B2).

## 2026-11-24 — B2 : `valve_3_voies` cran 4 -> 5 (page corrigée)
- Unité : `004-hydraulic/valve_3_voies.rst`, modèle `Valve3Way` (fiche de lecture : `calculate`, `_calculate_mixing`, `check_sizing`, `_design_flow`).
- Fait : **l'ancien exemple réglait `T_target`, ignoré depuis le retrait de la régulation interne** ; exemple refait avec la commande `alpha` et `F_secondary` (2 kg/s, mi-course : 1 / 1 kg/s, départ 62,5 °C, 0,72 bar), table « Paramètres à personnaliser », variante alpha x caractéristique (égal % : 45,7 -> 79,3 °C, perte x 11 ; linéaire : 7 K par pas, perte constante), check_sizing exécuté (**verdict inversé** par rapport au message, avertissement), pièges (T_target ignoré, F_max par défaut).
- Défauts de lib : `BUGS_LIB.md` (Valve3Way).
- Banc : 102 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `vanne_boule.rst` (B2).

## 2026-11-24 — B2 : `vanne_boule` cran 4 -> 5
- Unité : `004-hydraulic/vanne_boule.rst`, modèle `BallValve` (fiche de lecture : `legacy` 2K, facteur d'ouverture, `crane`, `set_opening`).
- Fait : exemple exécuté (DN50, 10 m³/h, ouvert : legacy zeta 0,375 / 308 Pa, crane 0,057 / 47 Pa, facteur 6,6), table « Paramètres à personnaliser », variante ouverture 100 -> 0 % (**legacy non monotone, vanne fermée moins résistante qu'à 10 %** ; crane ignore l'ouverture : avertissement), cas limite refusé (source inconnue), pièges (set_opening avant raccordement, vanne fermée qui laisse passer).
- Défauts de lib : `BUGS_LIB.md` (BallValve).
- Banc : 103 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `vanne_papillon.rst` puis `vanne_soupape.rst` (derniers cran 4 de B2).

## 2026-11-24 — B2 : `vanne_papillon` cran 4 -> 5 (ButterflyValve)
- Unité : `004-hydraulic/vanne_papillon.rst`, modèle `ButterflyValve` (fiche de lecture : legacy 2K, facteur 1/cos³, crane `butterfly_zeta`). Le papillon rectangulaire reste sans variante.
- Fait : exemple exécuté (DN100, 30 m³/h, ouvert : legacy 0,375 / 192 Pa ; Crane centric 0,720 / 369 Pa, double offset 1,184, triple offset 3,488 / 1 790 Pa), table « Paramètres à personnaliser », variante ouverture (legacy non monotone : fermé 37,5 < 10 % 77,7 ; crane ignore l'ouverture : avertissement), deux cas refusés, pièges.
- Défauts de lib : `BUGS_LIB.md` (ButterflyValve / RectangularButterflyValve).
- Banc : 104 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `vanne_soupape.rst` (dernier cran 4 de B2).

## 2026-11-24 — B2 : `vanne_soupape` cran 4 -> 5 — B2 soldé
- Unité : `004-hydraulic/vanne_soupape.rst`, modèle `GlobeValve` (fiche de lecture : legacy 2K, loi exponentielle, mapping Crane `straight -> globe_z`, `angle -> globe_y`).
- Fait : exemple exécuté (DN50, 10 m³/h : legacy droit 3,600 / angle 4,200 ; Crane droit 6,460 / « angle » 1,045), table « Paramètres à personnaliser », variante ouverture (legacy monotone mais fermée passante : zeta 360), deux cas refusés, pièges (angle relié au robinet en Y en mode Crane, config inconnue -> straight, vanne fermée passante).
- Défauts de lib : `BUGS_LIB.md` (GlobeValve).
- Banc : 105 pages au cran 5 (+1), aucun recul ; **toutes les pages à exemples de `004-hydraulic` au cran 5 : B2 passe à `fait`**. Build Sphinx -W : 0 warning.
- Restent au cran 4 hors chapitres : `api.rst`, `transfert_chaleur.rst`, `usage/section-6-autres.rst`.
- Suivant : B6 (`001-heat_transfer`, `005-aeraulic`… selon le banc) ou ces trois pages ; puis L3 (b), L4, L5, L6.

## 2026-11-24 — B6 resynchronisé ; `transfert_chaleur` cran 4 -> 5
- Feuille de route : B6 était « à faire » alors que le banc mesure toutes ses pages au cran 5 ; passé à `fait`. Nouveau B7 pour les deux dernières pages transverses au cran 4 (`api`, `usage/section-6-autres`).
- Unité : `transfert_chaleur.rst`, modèle `HeatTransfer.PlateHeatTransfer` (fiche de lecture : corrélations `legacy` / `cengel`, Çengel & Ghajar table 9-1, erratum documenté dans le code).
- Fait : avertissement (l'exemple existant est en `legacy`), table « Paramètres à personnaliser », variante exécutée **exemple 9-2 de Çengel** (cengel 114,6 / 128,4 / 64,2 W pour 115 / 128 / 64,2 publiés ; legacy 7 535,2 W en vertical, x 66), boîte de l'exemple principal recalculée (côtés de 1,5 m identiques ; dessus refusé hors domaine par cengel), deux cas refusés, pièges.
- Défauts de lib : `BUGS_LIB.md` (PlateHeatTransfer, défaut legacy).
- Banc : 106 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : B7 `usage/section-6-autres.rst` puis `api.rst` ; ensuite L3 (b), L4, L5, L6.

## 2026-11-24 — B7 : `usage/section-6-autres` cran 4 -> 5
- Unité : `usage/section-6-autres.rst` (page d'imports et de dépendances).
- Fait : table « Paramètres à personnaliser » (besoin -> paquet -> page) ; variante exécutée « vérifier une installation » (importlib, 7 familles OK) ; **liste de dépendances corrigée** (l'ancienne citait `psychrolib` et des versions inventées, et niait l'existence d'extras : `setup.py` déclare 22 dépendances et les extras `[dev]`, `[combustion]`) ; **licence** : la page affirmait MIT, le dépôt est contradictoire (`LICENSE` GPL-2, `setup.py` MIT) — dit tel quel.
- Écueil banc : un cas limite montrant un faux chemin d'import (`energysystemmodels.Facture…`) est lu comme « API inexistante » (cran 1) ; bloc retiré, piège dit en texte.
- Défauts de lib : rien de nouveau (licence et dépendances GUI déjà listées dans `CLAUDE.md` de la lib, « Hygiène du dépôt »).
- Banc : 107 pages au cran 5 (+1), aucun recul. Build Sphinx -W : 0 warning.
- Suivant : `api.rst` (dernier cran 4).

## 2026-11-24 — B7 : `api` cran 4 -> 5 — toutes les pages à exemples au cran 5
- Unité : `api.rst` (référence des imports). Pas de doublon avec `usage/section-6-autres` (vérification d'installation) : renvoi croisé.
- Fait : table « deux conventions d'appel » (composants à ports : `Object()` sans argument puis attributs ; modèles à paramètres : arguments au constructeur ; fonctions ; solveur nodal), variante exécutée `inspect.signature` (PlateHeatTransfer, HydraulicNetwork.add_node, calcul_CEE), cas limite refusé (`Source.Object(fluid=...)` -> `TypeError`), pièges.
- Banc : **108 pages au cran 5 sur 108 pages à exemples** (30 de prose / index au cran 0), aucun recul. Build Sphinx -W : 0 warning (un soulignement corrigé).
- Suivant : section L du handbook — L3 (b) four 500 kW, puis L4 (CompositeWall), L5 (scènes hydrauliques), L6 (afficheur multi-signaux).

## 2026-11-24 — L3 (b) : four 500 kW dans `ng_boiler_efficiency`
- Unité : `002-thermodynamic_cycles/ng_boiler_efficiency.rst` (section ajoutée « Variante exécutée : récupération sur les fumées d'un four de 500 kW »), d'après le mini-cas du chapitre 6 du handbook (`git show 2190a97^:chapters/06-usages-finaux.tex`).
- Fait : fonction `rendement(T_fumees, o2)` exécutée (50 Nm³/h, gaz du livre) : rendements 82,8 / 85,3 / 87,8 / 90,2 / 92,7 / 94,1 % **identiques au livre** ; économie de gaz à chaleur utile constante 1 − η₀/η₁ = 3,0 / 5,7 / 8,3 / 10,7 / 12,0 %, distinguée de la hausse de chaleur utile (13,7 %) — distinction que le livre a lui-même corrigée (commit 2190a97) ; excès d'air O2 3,5 -> 1,5 % : 0,8 / 1,5 / 2,5 / 5,2 / 8,1 % de 200 à 1 000 °C.
- Écart avec le livre : 5,2 / 8,1 % ici contre 5,3 / 8,0 % dans le livre, qui calcule depuis les rendements arrondis à 0,1 point ; aucun défaut de la bibliothèque.
- Banc : page au cran 5 (9 blocs), 108 / 108, aucun recul. Build Sphinx -W : 0 warning.
- Suivant : L4 (`CompositeWall`, isolation d'une enveloppe de chaudière).

## 2026-11-24 — L4 : `CompositeWall`, enveloppe de chaudière
- Unité : `001-heat_transfer/composite_wall_heat_transfer.rst` (sections ajoutées : « Fiche de lecture du modèle », « Variante exécutée : isolation d'une enveloppe de chaudière », « Pièges du calcul enchaîné »).
- Fait : fiche de lecture (méthode Çengel ch. 3, ordre des couches extérieur -> intérieur, `parse_layers`, `summary`, réserves du docstring) ; variante exécutée Ti 180 / Te 25 °C, 50 m², he 15 / hi 20, tôle 1 mm + laine 0,04 + acier 5 mm : **valeurs du livre retrouvées à l'identique** (U 1,62 / 0,73 / 0,47 / 0,38 / 0,32 / 0,26 ; 12,6 -> 2,0 kW ; 75,4 -> 12,0 MWh/an à 6 000 h ; laine 2,50 sur 2,617 m²K/W = 95,5 % ; peau 28,9 °C à 100 mm) ; pièges exécutés (summary périmé après add_layer, parse_layers mal formé refusé).
- Défauts de lib : `BUGS_LIB.md` (CompositeWall.summary).
- Banc : page au cran 5 (4 blocs), 108 / 108, aucun recul. Build Sphinx -W : 0 warning.
- Suivant : L5 (scènes hydrauliques du chapitre 5 : pompes en parallèle, V2V, injection, pompe + TA) — vérifier `interface/scenes.rst` avant d'écrire.

## 2026-11-24 — L5 (1/4) : scène « Pompes en parallèle avec clapets »
- Unité : `interface/scenes.rst` (section de la scène) et `002-thermodynamic_cycles/pompe.rst` (nouvelle section « Signaux publiés par la pompe »). Vérifié avant d'écrire : la scène était déjà décrite (valeurs 12,4 + 12,1 = 24,5 m³/h conformes au livre) ; pas de page nouvelle.
- Fait : « Pourquoi pas le double » (intersection courbe pompe / courbe réseau, hauteur commune), paramètres à changer (champs réels du nœud Pompe : courbe, fréquence ; ouverture de la vanne TA ; état du clapet), pièges (pompes différentes contre clapet fermé, débit de source simple point de départ) ; signaux publiés : `list_model_signals` exécuté sur une pompe (36 attributs ; F_m3h 27, hmt 20,42, delta_p 2e5 Pa, eta 0,6336, Q_pump 2 367 W) avec la remarque d'unités (Q_pump en W, facteur 0,001 dans l'afficheur).
- Banc : `pompe` au cran 5 (7 blocs), `scenes` page de prose (cran 0), 108 / 108, aucun recul. Build Sphinx -W : 0 warning.
- Suivant : L5 (2/4) « Vannes 2 voies - débit variable ».

## 2026-11-24 — L5 (2/4) : scène « Vannes 2 voies - débit variable »
- Unité : `interface/scenes.rst` (section de la scène) et `004-hydraulic/vanne_generique.rst` (nouvelle section « Signaux publiés par la vanne »).
- Fait : pourquoi le débit total chute et la HMT monte (résistance variable, réseau à débit variable), paramètres à changer (champs réels du nœud Vanne générique : ouverture, Kv max, courbe ; vannes TA ; pompe), pièges (vanne fermée non étanche, loi d'ouverture sans source, ζ « historique » faux après changement de Kv) ; signaux publiés exécutés (`list_model_signals` : 22 attributs ; `ouverture` en fraction 0–1, attribut piloté par un PID).
- Écueil : premier passage au cran 2 — la page exécute ses blocs dans le même espace et `VANNE` y est redéfinie par la variante (25 % d'ouverture, Kvs 10) ; sortie publiée remplacée par la sortie réelle à cet endroit.
- Banc : `vanne_generique` au cran 5 (4 blocs), 108 / 108, aucun recul. Build Sphinx -W : 0 warning.
- Suivant : L5 (3/4) « Montage en injection ».

## 2026-11-24 — L5 (3/4) : scène « Montage en injection »
- Unité : `interface/scenes.rst` (section de la scène) et `004-hydraulic/valve_3_voies.rst` (nouvelle section « Signaux publiés par la vanne 3 voies »).
- Fait : pourquoi le montage découple primaire et secondaire (secondaire ≈ constant 8,3 m³/h, la vanne ne règle que l'injection 3,4 m³/h, puissance par la température de départ), paramètres à changer (champs réels du nœud Vanne 3 voies : ouverture, caractéristique, DN, ΔP branche variable + débit design d'autorité ; pompes ; TA), pièges (l'ouverture est une commande, pas de régulation interne ; verdict de dimensionnement inversé, déjà dans BUGS_LIB) ; signaux exécutés (`list_model_signals` : 34 attributs ; `alpha` fraction, `opening` %, `dp_valve_bar` en bar).
- Banc : `valve_3_voies` au cran 5, 108 / 108, aucun recul. Build Sphinx -W : 0 warning.
- Suivant : L5 (4/4) « Pompe et vanne d'équilibrage », puis renvois des scènes mélange / répartition.

## 2026-11-24 — L5 (4/4) : scène « Pompe et vanne d'équilibrage » — L5 clos
- Unité : `interface/scenes.rst` (section de la scène) et `004-hydraulic/TA_valve.rst` (nouvelle section « Signaux publiés par la vanne d'équilibrage »).
- Fait : à quoi sert le montage (le réglage en tours place le point sur la courbe de pompe), paramètres (ouverture en tours, débit visé + réglage conseillé TAValveOptim, pompe, afficheur), pièges (tours hors plage refusés — vérifié : 12 et 0,1 tour refusés, plage 0,5–8 pour STAF-DN100 ; Kv non publié). Signaux exécutés : 4 attributs seulement (`delta_P`, `nb_tours`, `q`, `rho`), Kv seulement dans `df` → BUGS_LIB.md. Renvois mélange / répartition déjà présents vers `valve_3_voies`.
- Banc : `TA_valve` au cran 5, 108 / 108, aucun recul. Build Sphinx -W : 0 warning.
- Suivant : L6 (afficheur multi-signaux, liaisons de signal à plusieurs couples).

## 2026-11-24 — L6 : afficheur multi-signaux et liaison à plusieurs couples
- Unité : `013-simulation-temporelle/signaux_operations.rst` (nouvelle section « L'afficheur multi-signaux », à la suite de « L'afficheur ») ; renvoi depuis la ligne op 921 de `interface/noeuds.rst`. Vérifié avant d'écrire : aucune page ne décrivait la syntaxe au-delà d'une ligne de tableau.
- Fait : table du champ « Lignes » d'après `nodes/signal_display_multi.py` (défauts, bornes, séparateur, rapport `Nœud.attr / Nœud.attr` en valeurs absolues, `Titre#n`), icône + de la liaison (lignes des liaisons affichées en premier), exemple exécuté sur la chaudière de la figure 1.7 (`NG_Boiler_Efficiency`, saisies de la scène) : 1 057 kW PCS, 900 kW, 0,900 MW, rendement 85,2 % ; rendements réseau / global commentés (92,2 / 78,5 % sur valeurs arrondies, 92,3 / 78,6 % au livre) ; pièges (valeurs absolues, libellé ≠ `efficiency_HHV` 84,5 %, « — » silencieux, Kv TA non publié).
- Écart relevé : le tableau de la scène « Chaine de valeur energetique » (`interface/scenes.rst`) donne 1 046 kW PCS et 95,45 % PCI ; le modèle, mêmes saisies, rend 1 057 kW et 94,45 % — relevé antérieur à une évolution de la lib, à régénérer (noté dans la ligne L6).
- Banc : `signaux_operations` au cran 5, 108 / 108, aucun recul. Build Sphinx -W : 0 warning.
- Suivant : régénérer le relevé de la scène « Chaine de valeur energetique », puis `detach_port` dans `ports_connexions.rst` et sections C / D / H4.

## 2026-11-24 — Relevé des scènes : compléments L5 portés par le générateur ; régénération bloquée
- Unité : `tools/scenes_exemple.py` (générateur de `interface/scenes.rst`).
- Constat : `scenes.rst` est **générée** (« ne pas éditer à la main ») ; les compléments L5 ajoutés à la main ce jour (à quoi sert / paramètres / pièges des quatre scènes du chapitre 5) auraient été effacés à la prochaine régénération.
- Fait : dictionnaire `COMPLEMENTS` dans le générateur, inséré après « Ce qu'on observe » ; textes repris de la page, **chiffres mesurés retirés** (24,5 / 8,3 / 3,4 m³/h : ils restent dans l'observation, conformément à la règle « aucun chiffre écrit à la main » du script).
- Régénération tentée : refusée par le script — 14 scènes livrées par la bibliothèque n'ont pas de fiche (`SCENES`) : cycles frigorifiques 1 à 8, réducteur de pression et buses, appoint électrique spot/aFRR, départ chauffage PI adaptatif, paroi composite en réseau thermique, séries chronologiques, tuyau calorifugé. `scenes.rst` inchangée ; l'écart chaudière (1 046 → 1 057 kW) attend donc cette régénération.
- Banc : aucune page modifiée, 108 / 108. Build : non relancé (aucun .rst touché).
- Suivant : écrire les 14 fiches manquantes (texte « ce qu'elle montre » lu dans chaque scène + fonction d'observation sur la mesure), puis régénérer `scenes.rst` et ses SVG.

## 2026-11-24 — Relevé des scènes régénéré (49 scènes, dont 14 nouvelles)
- Unité : `tools/scenes_exemple.py` → `interface/scenes.rst` + 14 SVG `images/scene_*.svg` nouveaux, 34 SVG réexportés.
- Constat : depuis le 16/11/2026 l'IHM ouvre toute scène **sans calcul** (état « deferred », `OPEN_SIMULATE_MAX_NODES = 0`) ; le générateur relevait donc des scènes vides. Il clique désormais sur **Simuler** (`fenetre.simulate()`), et la page le dit (« Ouvrir … puis bouton Simuler », section « Ouvrir et lancer une scène » réécrite).
- Fait : 14 fiches ajoutées (cycles frigorifiques 1 à 8 : observation commune COP / bilan / COP de conception lu dans le libellé ; réducteur de pression et buses ; appoint électrique spot/aFRR, gain net 157 076 €/an ; départ chauffage PI adaptatif ; paroi composite en réseau thermique ; séries chronologiques ; tuyau calorifugé) ; trois observations remises à jour sur des scènes refaites dans la lib (Rankine 165 bar / 560 °C d'après Gicquel, SEGS, turboréacteur 11,67 bar / 1 318 °C ; libellé de pompe « Puissance à l'arbre ») ; textes « ce qu'elle montre » corrigés (machine frigorifique : sous-refroidissement 10 K ; hélium et CO₂ supercritique : régénérateur et Bouclage) ; observation de l'absorption réécrite (la scène calcule désormais : COP 0,77, bilan à 2 W) ; cellules multi-lignes des afficheurs multi-signaux aplaties (3 warnings Sphinx). Chaîne de valeur : 1 057 kW PCS, 94,5 % PCI — l'écart noté à L6 est résorbé.
- Banc : 108 / 108 au cran 5, aucun recul (138 pages mesurées). Build Sphinx -W : 0 warning.
- Suivant : relire les autres textes « ce qu'elle montre » contre les scènes actuelles (seules 6 ont été confrontées à leurs paramètres) ; puis `detach_port` dans `ports_connexions.rst`, sections C / D / H4.

## 2026-11-26 — E-noyau : `noyau_calcul.rst` (calcul sans interface, `energysystemmodels.service`)
- Unité : nouvelle page `docs/source/noyau_calcul.rst`, rubrique Référence de `index.rst` (après `api`). Chantier laissé ouvert par la session du 2026-11-25 (page écrite et mesurée, non commitée) : repris, vérifié, clos. Vérifié avant : aucune page ne documentait `service.solve` (`api.rst` ne cite que le solveur objet).
- Fait : fiche de lecture du module (`solve`, `parse_model`, `capabilities`, `SystemModel`/`ComponentSpec`/`ConnectionSpec`, `ServiceError` — codes `invalid_json`, `invalid_payload`, `invalid_model`, `too_large` ; statuts) ; cas nominal = scène livrée « Pompe et vanne d'équilibrage » (converged, 20,18 m³/h, HMT 30,38 m, TA 39,0 kPa, identique à `interface/scenes`) ; table des paramètres (noms de champ IHM, unités de saisie) ; variante exécutée = tronçon d'eau glacée décrit à la main (DN100/125/150 : 234 726 / 76 461 / 30 820 Pa, accord 0,01 % avec L2) ; 6 cas limites (5 refus nommés + bâche entre deux pressions → not_converged) ; pièges.
- Défauts de lib : `BUGS_LIB.md` — débit de source en m³/h converti à 1 000 kg/m³ (`_source_mass_flow`) : +5,7 % de ΔP à 80 °C. La page renvoyait déjà à cette entrée, qui manquait : ajoutée.
- Banc : `noyau_calcul` au cran 5 (5 blocs), 109 pages au cran 5, 30 de prose, 139 mesurées, aucun recul. Build Sphinx -W : 0 warning.
- Suivant : relire les textes « ce qu'elle montre » des scènes (43 non confrontées) ; puis `detach_port` dans `ports_connexions.rst`, C1, D1, H4.

## 2026-11-26 — E1 : `chaudiere_fioul.rst` (`FuelOil_Boiler_Efficiency`)
- Choix de l'unité : l'inventaire (`--sans-page`) ne compte plus que 6 modèles sans page ; la section E (modules réels sans page) est traitée modèle par modèle, en tête le premier de la liste. Vérifié avant : aucune page ne citait `FuelOil_Boiler_Efficiency` (le « fioul » de `combustion_moteurs.rst` est un nom de variable sur du méthane).
- Fait : nouvelle page `002-thermodynamic_cycles/chaudiere_fioul.rst` (toctree après `ng_boiler_efficiency`) — fiche de lecture (source : norme EN 12952-15 §4.2, C/H/O/N/S, pcs = pci + 21 832 H, lois de rayonnement 0,0113 Q^0,7 / 0,0072 Q^0,6 sur la puissance nominale, refus) ; cas nominal = 69 MW tubes d'eau (η PCI 94,528 %, PCS 87,754 %, rosée 49,96 °C, bilan fermé) ; figure par `plot(basis='PCS')` (`generate_fuel_oil_boiler_plot` dans `docs/generate_model_plots.py`) ; table de personnalisation (13 entrées) ; variante 2 MW tubes de fumées : O₂ 5 → 3 % = +1 point, fumées 220 → 120 °C = +4,6 points, 40 °C : 102,3 % PCI / 94,7 % PCS, 106 kg/h de condensat ; 6 refus exécutés.
- Défauts de lib : `BUGS_LIB.md` — `plot()` titré « combustible solide » avec une barre « Pertes cendres » sur le fioul. Aucun écart de calcul (le test de la lib reproduit le classeur).
- Banc : `chaudiere_fioul` au cran 5 (3 blocs), 110 pages au cran 5, 30 de prose, 140 mesurées, aucun recul. Build Sphinx -W : 0 warning.
- Suivant : E2 `SolidFuel_Boiler_Efficiency` (test de la lib comme cas nominal), puis E3 à E6.

## 2026-11-26 — E2 : chaudiere_biomasse.rst (SolidFuel_Boiler_Efficiency)
- Unite : 6e modele sans page de l'inventaire ; la page a ete ecrite par la session precedente et ses 3 blocs ont ete rejoues ici (sorties identiques aux valeurs publiees, au chiffre pres).
- Fait : fiche de lecture (methode indirecte EN 12952-15 / EN 12953-11, analyse sur sec et PCI sur brut, pertes fumees / CO / cendres / rayonnement / condensat, refus), cas nominal 100 MW (eta PCS 93,97 %, 107,91 % PCI en condensation), variante 2 MW (humidite 30 -> 50 %, condenseur a 50 C), 8 refus executes ; renvoi depuis chaudiere_fioul.
- Banc : chaudiere_biomasse au cran 5 (3 blocs). Build Sphinx -W : 0 warning.
- Suivant : E3 Manifold (traite dans l'entree suivante).

## 2026-11-26 — E3 : collecteur_distributeur.rst (Hydraulic.Manifold)
- Fait : nouvelle page — collecteur DN 100, six piquages DN 25, 2,4 kg/s a 80 C : repartition 0,3996-0,4004 kg/s (ecart 0,11 %, residu 1,9e-16) ; variante avec le dernier circuit a zeta 90 : 0,251 contre 0,430 kg/s (ecart 37,2 %), figure 002_collecteur_repartition.svg ; 9 refus verifies a l'execution ; table de personnalisation ; renvoi vers la vanne d'equilibrage (004-hydraulic/TA_valve).
- Defaut de lib constate : eed_split_unmodelled vaut True des qu'il existe des piquages de part et d'autre du raccord, y compris sur son abscisse (raccord a 3,0 m de 3 piquages a 1, 2, 3 m) — la page le dit sans le masquer ; a confirmer cote lib si ce n'est pas voulu.
- Banc : collecteur_distributeur au cran 5 (2 blocs + figure), 112 pages au cran 5. Build Sphinx -E -W : 0 warning.
- Suivant : E4 AdaptivePIDController, E5 WastewaterAeration, E6 EnergyBill.

## 2026-12-03 — E4 : chapitre 006-pinch_analysis (méthode, réseaux, cas limites)
- Fait : le chapitre n'avait qu'une page (l'annexe à 4 flux, cran 5). Ajout de
  `methode.rst` (classement et décalage des flux, intervalles, cascade, courbes
  composites, trois règles d'or, variante dTmin 10 -> 20 C, validation
  Linnhoff & Hindmarsh 1983 TC3), `reseau_echangeurs.rst` (méthode graphique :
  568,125 kW récupérés, 94,3 % de la cible ; superstructure étagée de
  Yee & Grossmann : TAC 38 509 contre 39 181, +1,7 % ; Exemple 1 publié :
  100 213 contre 174 146, +42,5 %, TAC publié 80 274 documenté) et
  `limites.rst` (problème à seuil, pincement multiple, flux isotherme, colonne
  absente, relevé `stream_inventory`, utilité froide vers l'ambiance, nœuds IHM
  960/410, ce que le module ne fait pas). `index.rst` devient un aiguillage
  (toctree) et garde son exemple unique.
- Défaut documentaire corrigé : `pinch.heat_exchangers` -> `pinch.df_exchangers`
  (l'attribut publié par `graphical_hen_design` est `df_exchangers`).
- Constat : le pincement multiple n'a pas été reproduit par un jeu de quatre
  flux (la page le dit et donne un cas qui reste unique) ; aucun cas à seuil
  n'a été trouvé par balayage avec plus de deux flux chauds.
- Banc : index 5 (4 blocs), methode 5 (5), reseau_echangeurs 5 (3), limites 5
  (8) ; 117 pages au cran 5. Build Sphinx : 0 warning sur les 4 pages.
- Suivant : aucun item ne reste ouvert sur ce chapitre.

## 2026-12-03 — CEE : les tableaux tiennent dans la largeur de la page
- Constat (Zoheir) : les tableaux de `011-cee/index.html` débordaient de la page.
- Mesure (nouveau `tools/mesure_largeur_tableaux.py`, moteur Chromium réel) :
  1 663 à 2 086 px requis pour 1 003 px disponibles. Causes : `white-space:
  nowrap` du thème sur les cellules et les en-têtes, et `table-layout: auto`
  qui gardait un plancher en pixels sur les colonnes.
- Correction dans `_static/esm_pleine_largeur.css` seulement (aucun `.rst`
  réécrit) : retour à la ligne dans les cellules, `table-layout: fixed`,
  proportions `:widths:` respectées, marge du menu gérée (fixe / < 768 px).
- Résultat : 13 tableaux des 8 pages tiennent (997-999 px), sans défilement,
  à 1400, 1024, 768 et 414 px.
- Au passage : guillemets parasites du texte généré (`pages_cee.py`) corrigés.
- Banc : pages CEE au cran 5 ; build Sphinx sans warning.
- Suivant : aucun item ouvert sur ce chapitre.

## 2026-12-03 — CTA : un article par composant (plus de page « hors batteries »)
- Demande : supprimer le titre « Composants de CTA hors batteries » et traiter
  chaque composant comme les batteries.
- Structure : `composants_cta` disparaît de la navigation ; les 7 articles
  `composant_*` remontent au niveau du chapitre, frères de `batteries`.
  Fichiers renommés (`git mv`), ancres renommées (`_composant_x`).
  `_commun.rst` fondu dans l'article du mélange ; page « anciennes versions »
  conservée comme article.
- Niveau : 5 pages passées du cran 4 au cran 5 (table de personnalisation +
  variante mesurée) ; les 7 pages composants sont au cran 5.
- Renvois corrigés : 4 nœuds de `interface/noeuds.rst`, `003-batiment/index.rst`,
  `usage/section-5-usages-finaux.rst`, index du chapitre.
- Build Sphinx : 0 warning. Commits d2d5b4d, 9431f7d, 2eff9f7.
- Suivant : aucun item ouvert sur ce chapitre.

## 2026-12-03 — Encadré « Validation : l'exemple publié » sur 111 pages de classe

- Demande : citer, dans l'explication de chaque classe, l'exemple de la
  littérature qui valide le modèle, avec la référence, dans un encadré.
- Forme retenue : un `.. admonition:: Validation : l'exemple publié`
  (`:class: validation`) en fin de page, avec trois éléments constants —
  **ce que la bibliothèque vérifie**, **le test qui le verrouille** (quand il
  existe), **la source**. Style : cf. `_static/esm_pleine_largeur.css`,
  vérifié par capture réelle (QtWebEngine, 1400x1000).
- Règle tenue : **aucune citation inventée**. Les valeurs citées (Crane
  n = 8 / 340 / 55 / 100 / 600 / 3, matrice papillon p. A-29, Idel'chik
  diagrammes 3.18 / 4.23 / 6.2 / 8.6 / 9.18, Çengel ex. 3-2, 3-3, 3-8,
  ANSI/ISA ex. 3 p. 64 et exemple liquide p. 116-117, ASHRAE ch.1 éq. 31/33/35,
  ch.21 ex. 6 et 8, ch.22 Table 3, ch.39 p. 39.16, ch.40 fig. 5, Kotas éq.
  3.9/3.38/3.42, Linnhoff & Hindmarsh 1983, Yee & Grossmann 1990, Varbanov
  2004 éq. 11-12, KSB Etanorm p. 93, Michelsen 1982, Hadid 2012 ch.2 §6,
  Seader ex. 4.17 / 5.2 / 5.3, EN 303-5 / 1295 / 12952-15 / 12953-11, IPMVP,
  TURPE 6, ATRD/ATRT, fiches CEE) viennent de la docstring des modèles, des
  tests ou des pages déjà relues.
- Couverture : 111 pages sur les 112 qui portent un exemple Python
  (`usage/section-6-autres.rst` est un sommaire, hors périmètre).
- 8 vagues commitées : 95dec3e (thermique, cycles, CTA, hydraulique),
  b8c84e6 (cycles et aéraulique), 7f4f4fb (chaudières gaz, flash, gaines),
  08d44da (norme ISA/IEC des vannes), c215419 (TURPE, IPMVP, CEE, DJU, RC),
  b98a476 (pincement et simulation temporelle), 82527ad (CTA, secteurs CEE,
  audit, pinch, IPMVP), e210184 (givrage Hadid, météo), 29a8e10 (style).
- Build Sphinx : 0 warning après chaque vague.
- Piège consigné : `git checkout -- docs/source` pendant les essais a effacé le
  bloc de style (il ne vivait que dans le répertoire de travail) ; vérifier le
  CSS dans le build (`_static/esm_pleine_largeur.css`) et pas seulement le RST.


## 2026-12-06 — Validation : le moteur de Gicquel entre dans le guide

- Unité : remonter dans le guide les validations mises à jour par l'agent de
  `sprint/validation/` (livraisons du 05-06/12/2026), en partant des pages que le
  banc laissait au cran 2.
- Fait :
  - `002-thermodynamic_cycles/combustion_moteurs.rst` — section
    `ReciprocatingEngine` : nouveau bloc « Validation : le moteur gaz industriel
    de Gicquel (ch. 9) ». Cas publié du **moteur MAN E 2842** (Gicquel 2021,
    ch. 9, p. 235-237, PDF p. 276-278) : r = 12, T₃ = 1 834 °C, **91,6 bar**
    publiés. La classe rend **86,06 bar** (−6,0 %) ; l'écart est **déclaré et
    expliqué** (Gicquel modélise ce moteur en trois temps avec 3,3 % de RGO et une
    chambre à rendement 0,79, que le cycle d'Otto n'a pas). Table de plage
    r = 9 … 20 avec P₃, T₂ et rendement, tous mesurés.
  - Même page — la sortie publiée du bloc `Combustor_cantera` **ne correspondait
    plus** au code : les traces de mise au point (`M_air=`, `h1=`, composition,
    équilibrage Cantera) **disparaissent** depuis une correction antérieure.
    Sortie ré-exécutée et republicée. Deux lignes `…` de troncature inventées ont
    été retirées : le contrat du banc les vérifie ligne à ligne.
  - `002-thermodynamic_cycles/melangeur_flash_stockage.rst` — section
    `MixedStorage` : l'encadré « l'exemple publié » ne décrivait pas ce modèle
    (il parlait du flash de Michelsen). Remplacé par un encadré honnête : **aucun
    exemple numérique publié** de ballon mélangé dans les sources détenues
    (recherche Cengel 2008/2015, Moran 2003, ASHRAE F21 le 06/12/2026), et
    contrôle **analytique** à la place — écart **0,000 K** sur les six pas,
    τ = 9 858,5 s, T∞ = 59,321 °C. Ce qui est garanti et ce qui ne l'est pas est
    écrit dans l'encadré.
- Banc : `combustion_moteurs.rst` **cran 2 → 5** (`personnalisable`), sorti de la
  liste `RECUL`. `melangeur_flash_stockage.rst` reste au cran 2 : le recul vient
  d'un **autre** bloc (flash P = 9,989 bar), préexistant et hors périmètre.
- Build : **0 warning, 0 error** (`sphinx 9.1.0`, `-W --keep-going`).
- Écarté : les 4 autres pages en recul (`composants_cta`, `vanne_generique`,
  `guide_audit_facture`) — leurs blocs fautifs sont préexistants et sans rapport
  avec les validations reçues.
## 2026-12-06 (suite) — Les quatre pages en recul, et dix entrées fantômes

- Unité : reprendre les pages que le banc signalait en `RECUL` jusqu'au dernier.
- Fait :
  - **`tools/banc_doc.py`** — le banc comptait encore des pages **supprimées**
    (`003-ahu_modules/composants_cta.rst`, retirée le 2026-12-03 par le découpage
    « un article par composant ») et les affichait éternellement en tête des
    reculs. `purger_disparues()` les retire de l'état avant chaque mesure : une
    page retirée du guide n'est pas un recul. **10 entrées fantômes** purgées
    (170 → 160 pages au banc).
  - **`004-hydraulic/vanne_generique.rst`** (cran 2 → 5) — la sortie publiée
    annonçait **22 attributs publiables** ; la vanne en publie **24**, et les
    valeurs `1.802` / `6.191e+05` étaient périmées (`1.803` / `6.193e+05`).
    Ré-exécutées.
  - **`010-achat-energie/guide_audit_facture.rst`** (cran 2 → 5) — les **sept**
    blocs de sortie étaient périmés : `calculate_turpe()` imprime désormais des
    traces `euro_…` sur stdout, qui n'étaient pas publiées, et les tableaux
    ATR/ASTR/Sonalgaz avaient changé. Les sept sorties ont été **régénérées depuis
    une exécution réelle** des blocs de la page et réinsérées telles quelles.
  - **`002-thermodynamic_cycles/melangeur_flash_stockage.rst`** (cran 2 → 5) —
    **valeurs fausses mesurées** : la page publiait `P = 9.989 bar` et
    `dP/dt = -18.0 Pa/s` pour le ballon flash dynamique ; la classe donne
    **8,295 bar** et **−2 683,9 Pa/s**. Corrigées sur mesure.
  - **`003-batiment/buildingrc.rst`** (cran 2 → 5) — trois sorties publiées ne
    correspondaient pas au code (un `print` manquant pour `7.5`, une valeur
    tronquée `17390.26504...` → **17390.26464023807**). Ajout de la **table de
    personnalisation** (6 entrées `BuildingRC`, 5 `ParoiMassive`) et d'une
    **variante exécutée** : consigne 18 °C → **1 035 W**, 900 m³/h → **9 399,1 W**,
    600 W d'apports → **525 W**, capacité d'air **363 006 J/K**.
  - **`013-simulation-temporelle/series_chronologiques.rst`** (cran **1 → 5**) —
    la page **plantait** : `from_file("releve.csv")` sur un fichier inexistant.
    L'appel est passé en extrait commenté, le refus nommé est décrit en prose. La
    sortie de `describe()` publiée omettait la colonne `raison` (ajoutée par
    correction antérieure) — republiée. Ajout de la table de personnalisation et
    d'une **variante exécutée** (pas irrégulier, trou, cumul) qui a corrigé
    **trois de mes propres chiffres** : pas médian **3 600 s** (et non 1 800),
    quatre durées et non trois, trou comblé à **134** (et non 130).
- Banc : **4 reculs → 0**. `personnalisable` **120 → 124**, `exécuté` 4 → 0,
  `plante` **1 → 0**. 160 pages au banc, toutes mesurées.
- Build : **0 warning, 0 error** (`sphinx 9.1.0`, `-W --keep-going`).
- Leçon retenue pour les prochaines unités : sur cette page, le mot « résultat »
  dans le paragraphe qui précède une `list-table` suffit à la faire passer pour
  une sortie à vérifier — mes propres phrases ont créé deux faux positifs.


## 2026-12-06 (suite) — Deux modèles qui n'avaient aucune page

- Unité : réduire les **15 modèles** que `tools/inventaire_modeles.py` compte
  « sans aucune page ». Deux traités.
- Fait :
  - **`002-thermodynamic_cycles/compressor.rst`** — nouvelle section
    « Compresseur à pistons de Winandy ». Le modèle `Compressor` suppose un
    rendement isentropique **imposé** ; `ReciprocatingCompressorWinandy` modélise
    le laminage à l'aspiration, le réchauffement par la paroi, la ré-expansion de
    l'espace mort et les pertes mécaniques, avec **onze données de machine** et
    deux inconnues résolues simultanément (débit, température de paroi). Table des
    onze données, exemple exécuté (81,48 g/s, **6 771,6 W**, 110,86 °C, résidu
    **8,5 × 10⁻¹⁵**), table de personnalisation et variante de charge partielle.
    Validation publiée : 25 essais de la Table 1 p. 187, écarts −13,4 à +5,3 % en
    débit, −3,3 à +13,8 % en puissance, −3,1 à +4,7 K en température de
    refoulement — **comparés aux bornes de l'article**, avec la cause probable
    déclarée (EES chez les auteurs, CoolProp ici).
  - **Défaut découvert et écrit, pas contourné** : à **40 tr/s**, la perte à
    l'aspiration met la pression **négative** (`p = -34 520 Pa` pour 150 000 Pa
    amont) et **CoolProp lève une erreur** dont le message est celui de la
    bibliothèque de propriétés, pas du compresseur. La classe devrait refuser ce
    point avant l'appel ; le refus n'existe que pour `P_out ≤ P_inlet`. La page
    publie le message exact et déclare la plage utile **15 à 38 tr/s**.
  - **`002-thermodynamic_cycles/turbine.rst`** — nouvelle section « Station de
    détente vapeur ». Éq. 58-61 de Varbanov 2004, formule du débit d'eau de
    désurchauffe, différence avec `Desuperheater` (l'un retire de la chaleur,
    l'autre injecte de l'eau). Exemple 42 → 9,6 bara : détente à enthalpie
    constante (3 210,96 kJ/kg, **374,5 °C**), **1,064 kg/s** d'eau injectée
    (**10,6 %** du débit). Variante : le levier **s'émousse** (×1,37 sur les
    25 premiers K, ×1,21 sur les derniers) — on ne dimensionne pas « au prorata ».
  - Les deux sections ouvrent par une **affirmation nommée du module** exigée par
    `inventaire_modeles.py`. La coupure du 06/12 (dans la section de Winandy) a
    été **vérifiée sur Crossref** : `10.2172/1149225`, Ruch, Ludwig & Maurer,
    *Balancing Hydronic Systems in Multifamily Buildings*, NREL 2014.
- Inventaire : **150 → 152** modèles documentés, **15 → 13** sans aucune page.
- Banc : les deux pages restent au **cran 5** (11 et 6 blocs).
- Build : **0 warning, 0 error**.

## 2026-12-06 (suite) — Le lot `ChillerPerf` : trois modèles de plus

- Unité : poursuivre la réduction des modèles sans page. Le lot `ChillerPerf`
  forme un ensemble cohérent, traité dans une seule page.
- Fait, dans **`002-thermodynamic_cycles/chiller.rst`** :
  - **`component_chiller`** — nouvelle section « Le groupe assemblé pièce par
    pièce ». Là où `secondary_chiller` **impose** les températures par des
    approches, ici les **pressions sont des inconnues** : elles sortent de
    l'équilibre entre le débit aspiré et ce que les échangeurs transfèrent.
    Exemple exécuté : **T_evap 5,74 °C**, **T_cond 38,19 °C**, froid 15,1 kW,
    rejet 18,6 kW, **EER 3,7274**, résidu **5,4 × 10⁻¹⁰ K**. Table de
    personnalisation (dont le **maillage** : à N = 10 la convergence ment, résidu
    1,37 K) et variante « plus d'eau au condenseur ».
  - **`gordon_ng`** — nouvelle section « Le COP en trois paramètres ». Éq. 7 de
    Gordon & Ng 1994, domaine de l'article **appliqué** (30-1 300 kW,
    Te 4,4-15 °C, Tc 23,9-53 °C, COP 2,33-6,29). Groupe **Carrier 30HKA015** de
    la Table II : A0 = 18,21, A1 = 0,2239, A2 = 39,53, **T\* = 257,88 K**,
    COP 3,9775 à charge nominale et **2,8809** à 63 %. Variante : +20 K sur le
    condenseur coûtent **34 %** de COP quand doubler la charge n'en rend que 59 %.
  - **`secondary_chiller`** — déjà décrit ; son nom était écrit en minuscules
    (`ChillerPerf.secondary_chiller`), donc invisible pour l'inventaire. Écrit en
    toutes lettres désormais.
- **Deux défauts de famille consignés, pas contournés.** À `F_hot = 2,0` kg/s, le
  groupe assemblé laisse remonter le message brut de CoolProp
  (`Conformal state solver failed … PropsSI("L",…)`) au lieu d'un refus nommé —
  exactement comme `ReciprocatingCompressorWinandy` à 40 tr/s. Les deux sections
  le disent et déclarent leur plage utile.
- **Une erreur de ma part, trouvée par lecture du code de l'inventaire.** Mes deux
  variantes réimportaient `CC`, `W`, `GN` alors que les blocs d'une page
  s'exécutent dans un **même espace de noms** : c'était redondant, pas faux. J'ai
  remplacé les réimports par une note qui dit d'où viennent les symboles, en
  gardant `PropsSI` (importé plus haut) et `CC` (jamais importé tel quel).
- **Un chiffre que j'avais inventé, corrigé avant publication** : j'avais écrit que
  la différence entre travail à l'arbre et terme enthalpique était « la chaleur
  cédée à l'ambiance » sans le vérifier. Mesure : 4 062,9 − 3 466,6 = **596,3 W**,
  et le bouclage tombe à **0,0 W** — les deux chiffres sont maintenant dans la page.

## 2026-12-06 (suite) — Le tout-ou-rien et la colonne courte

- Unité : poursuivre la réduction des modèles sans page. Deux de plus.
- Fait :
  - **`002-thermodynamic_cycles/capteur_signaux.rst`** — nouvelle section
    « Régulateur tout-ou-rien » (`OnOffController`). C'est le régulateur
    réellement installé (thermostat, compresseur sur pression, pompe de vidange).
    Le **sens d'action** y est le seul piège : action inverse (marche sous le seuil
    bas) contre action directe (marche au-dessus), et la classe **refuse** un
    couple de seuils incohérent. Deux exemples **exécutés** : un thermostat
    19/21 °C (12 pas, **2 démarrages** au lieu de 12 — l'hystérésis) et un
    compresseur en charge/décharge (marche à vide 180 s, fraction 0,25 d'après
    Atlas Copco 2015 p. 56, **un seul démarrage moteur pour deux passages à vide**,
    5,8125 kWh). Table de personnalisation.
  - **`002-thermodynamic_cycles/separation.rst`** — nouvelle section « Colonne
    courte à ports » (`ShortcutColumn`, méthode FUG). Étapes de Seader 2011 ch. 9,
    entrées **sans défaut** (données de procédé), et surtout **ce que la classe ne
    fait pas** : étage d'alimentation (Kirkbride non détenu), classe 2 d'Underwood,
    kij, enthalpie lue sur le port. Cas **d'Oliver** (Seader p. 368) rejoué :
    N_min **4,0395** (article 4,04), R_min **1,2105** (1,21), x_D 0,4000, x_B
    0,001 — et **N = 10,32** contre **15,7** annoncés, soit la **limite de
    Gilliland** documentée dans le module (−34 %).
- **Deux erreurs à moi, corrigées par la mesure.**
  1. J'avais publié `vide=0s` à t = 480 s pour le compresseur : `idle_time_total_s`
     est **cumulatif** et valait toujours **120 s**. Le banc l'a vu (recul), et le
     piège est maintenant écrit dans la page.
  2. J'avais écrit dans le premier jet du texte « faux d'un tiers sur **le**
     investissement » et une ancre `:doc:` vers une page inexistante. Corrigé
     avant validation.
- Inventaire : **155 → 157** modèles documentés, **10 → 8** sans aucune page.
- Banc : les deux pages au **cran 5**. Build **0 warning, 0 error**.

- Inventaire : **150 → 155** modèles documentés, **15 → 10** sans aucune page.
- Banc : `chiller.rst` **cran 5**, **11 blocs** (contre 9 avant). Build
  **0 warning, 0 error**.

- Mes deux erreurs, corrigées par la mesure : j'avais annoncé une détente à
  « 310 °C » (c'est **374,5**) et un débit de 0,93 kg/s (c'est **1,064**) — et
  j'avais nommé l'attribut `m_DSH`, qui s'appelle `m_spray` dans la classe.


## 2026-12-06 (nuit) — Itération complète : scènes, modèles, cohérence

- Demande de Zoheir : « ittérez toute la nuit pour améliorer le guide
  energysystemmodels-fr ». Plan écrit dans `scratchpad/PLAN_NUIT_2026-12-06.md`,
  **une unité = un commit**, build vert à chaque commit.
- **25 commits sur la session.** Trois objectifs, tous atteints.

### 1. La scène, ses paramètres et ses résultats (12 pages)

Chaque section suit la même forme : où trouver la scène dans le menu, une table des
paramètres **relevés dans le fichier livré**, un bloc `code-block:: text` des
**valeurs mesurées par exécution hors IHM**, puis une lecture chiffrée. Un encadré
rappelle que *la scène n'est pas la validation*.

| Page | Scène(s) | Ce que la mesure a révélé |
|---|---|---|
| `perte_pression_lineaire` | Crane 7-10 | Re retrouvé à 1,0 %, ΔP décomposé (v de la source + Colebrook) |
| `regulateur_dp` | STAP, dépresseur à buses | STAP absorbe 189,7 kPa ; buse bridée à 3,0000 m³/h |
| `vanne_generique` | Vannes 2 voies | même Kvs, débits dans un rapport de **9 pour 1** |
| `pompe` | parallèle, série | le parallèle ajoute les débits, la série les pressions |
| `valve_3_voies` | 4 montages | 2,0 + 1,9 = 3,9 (conservation), injection 40 % |
| `loi_des_noeuds` | coudes, pompe | 8 % d'écart pour 0,5 de R/D |
| `TA_valve` | pompe + TA | vanne ouverte = 39 kPa seulement |
| `ng_boiler_efficiency` | chaudière 5 MW | bilan à 0,01 kW près, rosée 57 °C |
| `compressor` | compresseur 15 bar | **119,106 kW des deux côtés** : couplage exact |
| `turbine` | Willans, 4 points | 31,4 % de charge → 2,0 % de puissance |
| `ejecteur_tour_refroidissement` | tour, 3 charges | KaV/L **sous-linéaire** (×3,61 pour ×4) |
| `ventilateur` | banc Mérigoux | 3,045 → 3,205 kW (les 5 % de transmission) |
| `composant_recuperateur_roue` | roue enthalpique | les deux flux sortent au même état |

### 2. Modèles sans page : **15 → 0**

`Fan`, `GibbsReactor`, `EnergyBill`, `AdaptivePIDController`,
`ScrollExpanderLemort`, `WastewaterAeration` documentés. **Deux faux orphelins**
(`SteamTurbineWillans`, `SegmentedTubeEvaporator`) venaient d'une citation en forme
courte : ils étaient déjà documentés.

Cas publiés rejoués au passage : White-Johnson-Dantzig (10 espèces à mieux que
0,03 %), Lemort Fig. 11 (5 points), STEP 100 000 EH (532,8 kgO₂/h).

### 3. Cohérence

`0` référence `:ref:` orpheline, `0` ancre en double, `0` lien `:doc:` cassé sur
163 pages. Un seul chiffre contradictoire apparent (92,09 % contre 91,33 % de
rendement de chaudière) : deux points de fonctionnement différents, désormais
expliqués dans la page.

### Mesures finales

| Contrôle | Valeur |
|---|---|
| Modèles documentés | **165 / 165** (aucun orphelin) |
| Pages au banc / `personnalisable` | 160 / **124** |
| Pages en recul / au cran 1 | **0 / 0** |
| Build Sphinx `-W` | **0 warning, 0 error** |
| Commits | **25**, tous verts |

### Trois erreurs à moi, corrigées avant publication

1. Deux `list-table` cassées par mes insertions (`insert_line` coupe la ligne
   visée) — Sphinx les a signalées, `git diff` a confirmé qu'aucune ligne
   d'origine n'était perdue.
2. Trois chiffres inventés puis corrigés par la mesure : le Roots (241,2 kW et non
   245, **+22,3 %** et non +24 %), l'erreur d'un rendement constant sur le
   détendeur (**+14 / −3 / +4 %**, pas « 4 % partout »), et le chemin de la scène
   Crane (« 4 - Composants » et non « 3 - Hydraulique »).
3. Une table de la tour de refroidissement tronquée par mon insertion, rétablie.



## 2026-12-08 — F6 : l'état des lieux par classe se met à jour seul ; F7 : `Fan.Object`

- **Unité.** (1) Demande de l'utilisateur : tenir à jour, à chaque itération,
  `EnergySystemModels/sprint/sources-a-fournir-et-etat-doc-fr-par-classe-2026-12-05.html`.
  Sa colonne « Documentation FR » datait du banc du 03/12 et était fausse dans
  ~70 cas (`BuildingRC`, `ShortcutColumn`, `GibbsReactor`, les contrats d'énergie
  donnés partiels ou absents alors qu'ils sont au cran 5). (2) Première classe
  réelle sans exemple : `ThermodynamicCycles.Aeraulic.Fan`.
- **Fait.** `tools/etat_doc_par_classe.py` : recalcule les colonnes Documentation
  FR et Illustration FR depuis `banc_doc.json` et le texte des pages, ajoute la
  ligne de bilan, régénère la page HTML avec le convertisseur de la bibliothèque ;
  ne touche à aucune autre colonne. `005-aeraulic/ventilateur.rst` : la section
  « La classe ``Fan`` » avait la physique et la validation, **aucun exemple** ;
  ajout d'un exemple exécuté (banc de Mérigoux : ρ 1,1274, Δp 799,6 Pa, 3 045 W
  arbre, 3 205 W moteur, air refoulé à 40,97 °C), d'une table de personnalisation,
  d'une variante (2 000 tr/min : 1 657 W, −45,6 % ; air à 60 °C : 751,5 Pa ;
  point de fonctionnement sur réseau quadratique) et du cas refusé
  (`FanCurveError` hors courbe, réseau sans intersection). Piège nommé :
  `operating_point` prend `rho_ref` par défaut (533,1 contre 532,9 Pa avec
  `rho=f.rho_in`). Aucun défaut de la bibliothèque trouvé.
- **Banc.** `ventilateur.rst` reste au cran 5 (5 blocs) ; 161 pages, 127 au cran 5,
  0 recul, 0 au cran 1.
- **État des lieux.** ✅ 247 complète · 🟡 53 partielle · ❌ 131 absente · 54 sans
  objet ; `Fan.Object` passe de ❌ à ✅.
- **Build.** `sphinx -W --keep-going` : 0 warning, 0 error.
- **Suivant.** F7 : `SteamLine.Object` (validé, sans page), puis `DoublePipe`.

## 2026-12-08 (suite) — F7 `SteamLine` ; F8 : deux encadrés Validation chiffrés

- **Unité.** (1) F7 : `Hydraulic.SteamLine.Object`, validée mais sans page.
  (2) Demande de l'utilisateur : les encadrés Validation de `perte_pression_lineaire`
  et `TA_valve` ne montraient ni l'exemple, ni la simulation, ni l'écart.
- **Fait.** `perte_pression_lineaire.rst` : section « Une ligne vapeur d'usine en
  Python : ``SteamLine`` » (100 m de DN80, 10 bar, 0,5 kg/s : 52,9 W/m, 5,29 kW,
  8,59 kg/h de condensat, 25,06 kPa ; isolant 0 / 25 / 50 / 100 mm : 712 / 74 /
  46 / 31 MWh/an ; refus : spécification incomplète, vapeur humide laminaire) ;
  validation convertie (Crane 7-10 : Re +1,0 %, ΔP conduite −0,09 % à f égal,
  +2,2 % avec le f forfaitaire ; Çengel 3-8 : −0,18 %). **Erreur du guide
  corrigée** : la lecture de la scène Crane attribuait l'écart à un f de
  Colebrook « ≈ 0,0126 » ; le f calculé vaut 0,0154, et les 40,1 psi de Crane
  comptent les accessoires (ΣK = 16), pas la seule conduite (31,3 psi). Ligne
  orpheline « nombres. La validation… » retirée. `TA_valve.rst` : l'ancien encadré
  invoquait un test ISA sur une vanne **en gaz** ; il dit maintenant que les tables
  Kv IMI ne sont pas validées (source non détenue) et confronte la loi ΔP–Kv à
  l'éq. 1 p. 14 d'ANSI/ISA-75.01.01-2002 (page relue) : −0,09 / +0,20 / +1,11 /
  +2,80 % à 7 / 25 / 50 / 80 °C.
- **Bibliothèque.** `BUGS_LIB.md` : `TA_Valve` omet ρ₁/ρ₀ dans ΔP = (q/Kv)².
- **Outil F6.** Les classes `old/…` (renommées par la session bibliothèque) sont
  reconnues dans la page des anciennes versions.
- **Banc.** `perte_pression_lineaire` (7 blocs) et `TA_valve` (4 blocs) au cran 5 ;
  161 pages, 127 au cran 5, 0 recul.
- **État des lieux.** ✅ 240 · 🟡 56 · ❌ 135 · 54 sans objet (482 classes après le
  renommage `old/`). Fichier à jour sur disque ; **non commité** dans le dépôt de la
  bibliothèque : il y porte des modifications en cours de la session bibliothèque,
  dont le générateur réécrit la colonne Documentation FR avec le banc du 03/12.
- **Build.** `sphinx -W --keep-going` : 0 warning.
- **Suivant.** F8 sur les autres pages du chapitre 004 ; F7 `DoublePipe`.

## 2026-12-08 (après-midi) — F8 robinetterie ; F9 : une page par scène, validée ou non

- **Unité.** Demandes de l'utilisateur : (1) montrer l'écart aux exemples publiés
  pour toutes les classes ; (2) une scène = une page, pas une page pour toutes ;
  (3) chaque scène validée par l'exemple de calcul d'un article.
- **Fait (1).** `vanne_isolement`, `vanne_soupape`, `vanne_boule`,
  `clapet_anti_retour`, `vanne_papillon` : K publié = n·f_T (Crane TP-410 éd. 2009,
  p. A-27 à A-29 **relues**), modèle `source='crane'` (écart nul) et défaut `legacy`
  (×3,4 ; ×0,55 ; ×6,5 ; battant +5 à +33 % et soupape ×0,4 à ×0,5 ; ×0,52), un bloc
  exécuté par page. Le f_T de l'édition 2009 est 0,016 à 4" (pas 0,017).
- **Fait (2)(3).** `tools/scenes_exemple.py` réécrit : index + 117 pages. Les 59
  scènes du catalogue des cas publiés de la bibliothèque ont leur table publié /
  scène / écart, relue sur les nœuds après **Simuler** (lecture identique au test) :
  59/59 dans la tolérance. Les 58 autres le disent ; la page précédente ne décrivait
  que 49 scènes sur 117 (périmée). Une scène décrite a disparu de la bibliothèque
  (« Batiment 7 - debit variable ») : ignorée avec un avertissement. 69 exports SVG
  de scènes ajoutés (3,8 Mo).
- **Banc.** Robinetterie : 5 pages au cran 5, 0 recul. Pages de scène : prose
  (cran 0, hors échelle). Banc complet : 280 pages, 127 au cran 5, 0 non mesurée ;
  `refrigerant_transcritique.rst` (autre session, jamais mesurée) entre au cran 4
  (manquent table de personnalisation et variante).
- **Build.** `sphinx -W --keep-going` : 0 warning, avec les 117 pages de scène.
- **Suivant.** F8 sur les autres pages du chapitre 004 (coudes et tés ASHRAE,
  méthodes 2K/3K, dimensionnement des vannes) ; F10 relève de la bibliothèque.

## 2026-12-08 (soir) — F8 : coudes (EdgedBend, CurvedBend) contre Idel'chik

- **Unité.** `004-hydraulic/coudes_tes_singularites.rst`, encadré Validation au
  format commun.
- **Fait.** Idel'chik 2008 relu : Diagramme 6.7 p. 433 (coude vif, ζ = C₁·A·ζ_loc,
  tables ζ_loc et A) et Diagramme 6.1 p. 424-425 (table A₁). Section « Validation
  chiffrée » exécutée (eau 20 °C, DN100, Re 3,8·10⁵) : CurvedBend retrouve A₁ à
  ≤ 0,7 % (+6,1 % à 45°, hérité de la formule tentative publiée) ; EdgedBend omet
  le facteur A : −16,9 % à 90°, −42,4 % à 45°, −75,6 % à 20°. L'anomalie « coude
  vif moins cher que cintré sous 45° », laissée « à confronter » le 23/11, est
  expliquée. BUGS_LIB : confirmation + doute sur `B1_TABLE` (3,0 → 0,11, abscisses
  non imprimées dans l'exemplaire). L'ancien encadré citait ASHRAE 2021 ch. 22 et
  un test ASHRAE 2001 CD3-1 sans rapport avec les coudes Idel'chik : remplacé.
- **Banc.** Page au cran 5 (7 blocs), aucun recul.
- **Build.** 0 warning.
- **Suivant.** F8 : `te_jonction`, `methodes_2k_3k`, `dimensionnement_vannes`.

## 2026-12-08 (soir, 2) — F8 : tés (ConvergingTee, DivergingTee) contre Idel'chik

- **Unité.** `004-hydraulic/te_jonction.rst`, encadré Validation au format commun.
- **Fait.** Idel'chik 2008 relu : Diagramme 7.4 p. 504, 7.18 p. 523, 7.20 p. 525 ;
  les tables transcrites dans les modules sont conformes. Bloc exécuté :
  corrélation `'idelchik'` (défaut) contre trois tables, écart max. 0,015 / 0,030
  / 0,002 en ζ (formules approchées de la source elle-même). Coquille de la source
  relevée (7.20, ligne Fs/Fc > 0,4, « 0.21 » pour 0,0216). L'ancien encadré
  citait ASHRAE 2021 ch. 22 et un test de jonction aéraulique sans rapport :
  remplacé.
- **Banc.** Page au cran 5 (7 blocs), aucun recul.
- **Build.** 0 warning.
- **Suivant.** F8 : `methodes_2k_3k`, `dimensionnement_vannes`.

## 2026-12-08 (soir, 3) — F8 : méthodes 2K / 3K

- **Unité.** `004-hydraulic/methodes_2k_3k.rst`.
- **Fait.** Hooper 1981, Darby 1999 et le Perry cherchés dans la bibliothèque :
  absents. La page le dit ; formules recoupées contre `fluids` 1.3.1 (implémentation
  indépendante, pas une publication) : écart < 1e-4 sur ζ de Re 240 à 2,4·10⁵.
  Ambiguïté du diamètre de Hooper (intérieur selon `fluids`, « nominal » dans le
  code) consignée, non tranchée. Encadré : Crane validé (renvoi aux pages des
  robinets), 2K/3K « conformes, non validés ».
- **Banc.** Page au cran 5 (9 blocs), aucun recul.
- **Build.** 0 warning.
- **Suivant.** F8 : `dimensionnement_vannes`, puis `vanne_generique`,
  `valve_3_voies`.

## 2026-12-08 (soir, 4) — F8 : dimensionnement des vannes contre l'ISA-75.01.01

- **Unité.** `004-hydraulic/dimensionnement_vannes.rst` (module `control_valve`).
- **Fait.** ANSI/ISA-75.01.01-2002 relue par rendu d'image : exemples 1 (p. 55-56,
  eau non bloquée), 2 (p. 57-58, bloquée) et 3 (p. 60-64, CO₂ avec raccords).
  Bloc exécuté : F_F 0,944 ; ΔP max. 497,19 / 221,0 kPa ; Kv 164,89 / 237,90 /
  72,24 pour 165 / 238 / 72,2 publiés (≤ 0,07 %). Diagnostic bloqué / non bloqué
  conforme. Reynolds de vanne (éq. 28) non rejoué : non calculé par le module.
- **Banc.** Page au cran 5, aucun recul.
- **Build.** 0 warning.
- **Suivant.** F8 : `vanne_generique`, `valve_3_voies`.

## 2026-12-08 (soir, 5) — F8 : vanne générique (GeneralValve) contre l'ISA-75.01.01

- **Unité.** `004-hydraulic/vanne_generique.rst`.
- **Fait.** Exemples 1 et 2 de l'ANSI/ISA-75.01.01-2002 rejoués à l'envers (Kv
  publié imposé) : ΔP non bloqué 475,8 kPa pour 460 (+3,4 % = ρ₁/ρ₀ omis, défaut
  déjà consigné, désormais mesuré sur un cas publié) ; ΔP max. 221,0 et débit
  bloqué 360,0 exacts. L'ancien encadré citait des « p. 116-117 » inexistantes
  (exemplaire de 76 pages) et des exemples Crane non rejoués : remplacé.
- **Banc.** Page au cran 5, aucun recul.
- **Build.** 0 warning.
- **Suivant.** F8 : `valve_3_voies`.

## 2026-12-08 (soir, 6) — F8 : vanne 3 voies contre ASHRAE S&E 2024 ch. 46

- **Unité.** `004-hydraulic/valve_3_voies.rst` (classe `Valve3Way`).
- **Fait.** Quota contrôlé d'abord (24 % pour un budget de 57 %, jour 4). ASHRAE
  HVAC S&E 2024 (SI) p. 46.10 relue : éq. (2), 2,27 m³/h sous 6,9 kPa → Kv 8,63.
  Bloc exécuté : `check_sizing` (autorité 0,5) rend un Kvs recommandé de 8,627
  (−0,04 %, arrondi de la racine dans l'ouvrage). Renvoi à la page de scène du
  même cas. L'ancien encadré (ISA-75.01 et Crane, non rejoués) est remplacé.
- **Banc.** Page au cran 5, aucun recul.
- **Build.** 0 warning.
- **Suivant.** F8 : fin du chapitre 004 à inventorier (`tools/audit_val`), puis F7.

## 2026-12-08 (soir, 7) — F8 : clapet à volet (MovableFlap) contre Idel'chik 4.23

- **Unité.** `004-hydraulic/clapet_volet.rst`.
- **Fait.** Quota contrôlé (25 % pour 57 %). Diagramme 4.23 relu : p. 270-272 de
  l'ouvrage (le module cite 306-308, numéros du PDF). `single_top_hinged` = graphe a,
  exact ; `single_center_hinged` porte la table du graphe d (−70 % à 15°) ;
  `double_top_hinged` celle du graphe b (−32 % à 15°, l/b 2) ; lignes « ∞ » de ces
  deux types non publiées. BUGS_LIB : nouvelle entrée. Page : section chiffrée,
  pages corrigées dans le texte, encadré au format commun.
- **Banc.** Page au cran 5, aucun recul.
- **Build.** 0 warning.
- **Suivant.** F8 : `coups_de_belier`, `elargissement_section`, `entree_conduite`…

## 2026-12-08 (soir, 8) — Figures des scènes : simulées et rangées

- **Unité.** `tools/scenes_exemple.py`, `docs/generate_scene_exports.py`, 117 figures `images/scene_*.svg`.
- **Fait.** Remarque de Zoheir : capteurs sans valeur et équipements rouges sur les figures. Cause : export de la scène ouverte non calculée, fenêtre non affichée (widgets des nœuds non mis en page). Désormais : fenêtre affichée hors écran, « Simuler », puis rangement par `arrangeScene` (bouton « Arranger » de l'IHM), puis export de cette fenêtre. Polices Windows chargées hors écran. Défaut d'`arrange_scene` (flèches d'entrée retournées) consigné dans BUGS_LIB.
- **Banc.** Pages de scènes inchangées (texte identique), aucun recul.
- **Build.** 0 warning.
- **Suivant.** F8 : `coups_de_belier`.

## 2026-12-08 (soir, 9) — F8 : coups de bélier contre Frelin BM 4 176

- **Unité.** `004-hydraulic/coups_de_belier.rst`.
- **Fait.** L'encadré citait Allievi / Joukowsky / Wylie & Streeter sans rien rejouer ; la source réelle du module est Frelin (TI BM 4 176, 2002). Exemple résolu rejoué (§4.5, tableau 7 p. 25) : hauteur à la vanne à ≤ 0,05 m, débit identique, Joukowsky 305,9 m pour 306. Valeurs prises de la transcription du test de la bibliothèque : PDF non retrouvé dans la bibliothèque (index SQLite muet), dit dans la page.
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** F8 : `elargissement_section`. À faire : retrouver le PDF de Frelin pour relire le tableau 7.

## 2026-12-08 (soir, 10) — F8 : élargissements contre Idel'chik 4.1 et 5.2

- **Unité.** `004-hydraulic/elargissement_section.rst`.
- **Fait.** Diagramme 4.1 p. 246 et Diagramme 5.2 p. 338-339 relus (n = 2, 4, 6 conformes à `diffuser_tables`). SuddenExpansion : 8 points, écart max. 0,01 (arrondi d'impression) ; GradualExpansion : 7 points exacts au millième. Encadré au format commun.
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** F8 : `entree_conduite`.

## 2026-12-08 (soir, 11) — F8 : entrée en puits (EntranceShaft) contre Idel'chik 3.18

- **Unité.** `004-hydraulic/entree_conduite.rst`.
- **Fait.** Quota INCONNU à l'ouverture (mesure illisible, JSONDecodeError) : itération menée, signalé. Diagramme 3.18 relu p. 211. Schémas 3-6 exacts ; schémas 1 et 2 décalés d'une colonne (−51 % et −87 % à h/D0 = 0,2), valeur rendue à 0,1 où l'ouvrage n'en publie pas. BUGS_LIB : nouvelle entrée.
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** F8 : `grille_plaque`.

## 2026-12-08 (soir, 12) — F8 : grilles (ScreenGrid, ThickGridPlate) contre Idel'chik 8.6 et 8.3

- **Unité.** `004-hydraulic/grille_plaque.rst`.
- **Fait.** Diagrammes relus : 8.6 p. 598, 8.3 p. 594 (la bibliothèque cite les pages du PDF). ScreenGrid `idelchik` à ≤ 1 % ; `legacy` (défaut) −39 à −93 %. ThickGridPlate : τ calculé comme un produit au lieu de 10^(−φ), négatif au-delà de l/dh 2,4 ; ζ1 faux de −29 % à +49 %. BUGS_LIB : nouvelle entrée ThickGridPlate.
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** F8 : `lit_grains`.

## 2026-12-08 (soir, 13) — F8 : lit de grains (ErgunPackedBed) contre Towler & Sinnott Ex. 15.4

- **Unité.** `004-hydraulic/lit_grains.rst`.
- **Fait.** Quota INCONNU à l'ouverture (usage absent de la mesure), itération menée. Example 15.4 relu p. 551-552 (Table 15.8, éq. 15.28) ; rejoué par un Source à fluide de substitution (ρ, μ exacts) : 73 104 Pa pour 73 027 (+0,10 %) avec A_lam 300 / B' 3,5 ; défaut Idel'chik −41,5 % (écart entre corrélations, ±20-35 % relu p. 582). Encadré au format commun.
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** F8 : `orifice`. Ajouter `A_lam` à la table des paramètres de la page (option du 08/12, absente).

## 2026-12-08 (soir, 14) — F8 : orifice contre Crane TP-410, Example 7-12

- **Unité.** `004-hydraulic/orifice.rst`.
- **Fait.** L'encadré citait l'exemple 7-29 sans le rejouer. Example 7-12 p. 7-7 relu ; option `orifice_type = "crane"` (Cd de l'abaque A-21) rejouée par un Source : K 4,336 / 7,136 / 5,838 pour 4,34 / 7,14 / 5,84 (≤ 0,10 %). Défaut `thin` −87 % (contraction seule, documenté par la bibliothèque). Option `crane` présentée dans la page.
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** F8 : `reduction_section`.

## 2026-12-08 (soir, 15) — Avertissement « voie historique » de corps_parallelepipedique réécrit

- **Unité.** `001-heat_transfer/corps_parallelepipedique.rst`.
- **Fait.** Remarque de Zoheir : texte incompréhensible, « trop de blabla littéraire ». Réécrit en consigne directe : écrire `correlation='cengel'` sous 1 m de haut ; table mesurée legacy / cengel (cube 0,3 m : 3 039 / 206 W ; 0,6 m : 16 816 / 790 W) ; pourquoi (Ra < 10⁹) ; contrôle d'ordre de grandeur ; limite de `cengel` (dessus Ra > 1,2·10⁷ refusé, l'exemple de tête de page le déclenche). Erreur corrigée : les 217 W/m²·K venaient d'un autre montage que « le même cube ».
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** Même style direct dans les autres encadrés ; F8 `reduction_section`.

## 2026-12-08 (soir, 16) — F8 : rétrécissements contre Idel'chik 4.9 et 5.23

- **Unité.** `004-hydraulic/reduction_section.rst`.
- **Fait.** Diagrammes relus (4.9 p. 254-255, 5.23 p. 375 ; table du confuseur conforme). SuddenContraction à 0,002 en ζ, GradualContraction exact. Section écrite au style direct (résultat d'abord). Hooper 1988 non détenu, dit. Message de github-b5 : n'est pas la loop lib (demande de corrections à router vers la bonne session).
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** F8 : `regulateur_dp`.

## 2026-12-08 (soir, 17) — F8 : sortie libre (FreeDischarge) contre Idel'chik 11.1

- **Unité.** `004-hydraulic/sortie_libre.rst`.
- **Fait.** Demande de Zoheir : continuer les validations par articles. Diagramme 11.1 relu p. 719-720 ; uniforme exact, profil en puissance à ≤ 0,007 (table arrondie). Limites dites : tube plan, sinusoïdal, parabolique (ζ 2,0) non modélisés. `regulateur_dp` en attente : Kv STAP/STAM sans fiche IMI TA citée, recherche dans la bibliothèque en cours.
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** `regulateur_dp` (selon la fiche), `serpentin`, `resolution_circuit`.

## 2026-12-08 (soir, 18) — F8 : serpentin (Coil) contre Idel'chik 6.2

- **Unité.** `004-hydraulic/serpentin.rst`.
- **Fait.** Diagramme 6.2 relu p. 426-427 (formules et table conformes au code). `table` exact sur 5 points ; défaut `auto` −14 % à −48 %, sous le tube droit à R0/D0 40, Re 3·10⁴. Consigne écrite : `lambda_source="table"`. BUGS_LIB + ajout à la demande pour la loop lib.
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** `regulateur_dp` (fiche IMI TA à trouver), `resolution_circuit`.

## 2026-12-08 (soir, 19) — F8 : solveur nodal contre Crane éq. 6-24

- **Unité.** `004-hydraulic/resolution_circuit.rst`.
- **Fait.** Crane TP-410 éq. 6-24 p. 6-5 relue : Kv en série / parallèle résolus par `HydraulicNetwork`, ΔP et partage exacts. Piège de la source signalé (1/K_tot = Σ 1/K imprimé, incohérent avec Cv_tot = Σ Cv). `regulateur_dp` : aucune fiche IMI STAP/STAM dans la bibliothèque (recherche complète) → à déclarer non détenue.
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** `regulateur_dp` (source non détenue, le dire), puis encadrés des autres chapitres.

## 2026-12-08 (nuit, 20) — F8 : régulateur de ΔP, source non détenue

- **Unité.** `004-hydraulic/regulateur_dp.rst`.
- **Fait.** Kv max STAP/STAM sans source dans la lib, fiche IMI TA absente de la bibliothèque : encadré « non faite, source non détenue », consigne `kv_max` relevé sur fiche ; ancien renvoi ISA/CEI (hors sujet) retiré. BUGS_LIB + demande loop lib. github-38 a pris la demande (VB2-VB9, a4d3ab7e) ; VB7-VB9 (bascule ScreenGrid/Orifice/Coil) attendent Zoheir.
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** F8 chapitre 004 terminé hors `methodes_2k_3k` (sans cas publié) ; encadrés des autres chapitres.

## 2026-12-08 (nuit, 21) — F8 chapitre 001 : corps parallélépipédique

- **Unité.** `001-heat_transfer/corps_parallelepipedique.rst`.
- **Fait.** Encadré au format commun (Çengel 9-2 : 650,9 W pour 652,2 W avec `cengel`, × 47 avec `legacy`), montage précisé (`correlation='cengel'`, propriétés de l'exemple, e = 0), paragraphes « Ce que le tableau fait apparaître » et « Conclusion » réécrits en style direct. Test de la lib relancé : 10 passés. `composite_wall_heat_transfer` sauté : VB1 (lame d'air) en cours côté lib.
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** `pipe_insulation_analysis` (Çengel 9-1), puis `reseau_thermique`.

## 2026-12-08 (nuit, 22) — F8 chapitre 001 : isolation des tuyauteries

- **Unité.** `001-heat_transfer/pipe_insulation_analysis.rst`.
- **Fait.** Section de validation exécutée (Çengel 9-1 : Nu 17,39, Q 442,4 W pour 442). Ce que le cas ne couvre pas, dit avec chiffres du test lib : air à T_amb, h −15 % à 200 °C, −76 % à 300 °C ; consigne pour tuyau nu chaud. BUGS_LIB + demande loop lib.
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** `reseau_thermique`, puis chapitre 002.

## 2026-12-08 (nuit, 23) — F8 chapitre 001 : réseau thermique

- **Unité.** `001-heat_transfer/reseau_thermique.rst`.
- **Fait.** Encadré au format commun (ex. 9-2 trois orientations + ex. 13-7 plaques parallèles, 3 626 pour 3 625 W/m²). Quatre paragraphes littéraires remplacés par « Résultat / À retenir ». Erreur corrigée : le rayonnement (182 W) était comparé à « la convection totale des trois orientations (115 W) » ; 115 W est la seule face verticale.
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** Chapitre 001 fait hors `composite_wall_heat_transfer` (attend VB1) ; chapitre 002, `ballon_stratifie`.

## 2026-12-08 (nuit, 24) — clapet_volet après correction de MovableFlap (lib 7b9733b2)

- **Unité.** `004-hydraulic/clapet_volet.rst`.
- **Fait.** github-38 a corrigé VB2. Graphes c (lignes 1,0 et ∞) et e relus p. 271-272. Validation relancée : quatre types exacts sur 9 lignes l/b × 7 angles ; l/b 3 refusé au graphe d. Variante réexécutée (axe central 17 951 Pa à 15°). Type `double_top_bottom_hinged` ajouté aux tables d'entrée. BUGS_LIB marqué corrigé.
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** Chapitre 002, `ballon_stratifie`.

## 2026-12-08 (nuit, 25) — F8 chapitre 002 : ballon stratifié

- **Unité.** `002-thermodynamic_cycles/ballon_stratifie.rst`.
- **Fait.** Aucun cas publié (la « source » était le modèle Modelica traduit ; Duffie & Beckman non détenu). Deux contrôles sans source : volume mélangé au repos et conservation à U = 0. Défaut trouvé : conductance d'interface différente des deux côtés (λS/0,4 contre λS/0,15) → +1,85 kWh en 48 h. Consigne `lamda = 0` au repos. Inversion non mélangée signalée. BUGS_LIB + demande loop lib.
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** `capteur_signaux`, puis chaudières.

## 2026-12-08 (nuit, 26) — F8 chapitre 002 : capteur

- **Unité.** `002-thermodynamic_cycles/capteur_signaux.rst`.
- **Fait.** Çengel & Ghajar Table A-15 p. 926 relue. `Sensor` : ρ de l'air à 0/15/25/60 °C et Nm³/h à ≤ 0,09 %. Ancien encadré (« aucune corrélation publique ») remplacé. Signals / PIDController sans cas publié (Åström & Hägglund au registre : piste pour plus tard).
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** `chaudiere_biomasse`.

## 2026-12-08 (nuit, 27) — entree_conduite après correction d'EntranceShaft (lib 10d006ec)

- **Unité.** `004-hydraulic/entree_conduite.rst`.
- **Fait.** github-38 a corrigé VB3. Validation relancée : schémas 1, 2, 4, 6 exacts aux cinq h/D0. Variante réécrite (schémas 1-2 refusés à h/D 0,1, try/except) et réexécutée ; piège « h/D figé » passé au schéma 4 (toujours vrai pour 3-6). BUGS_LIB : entrée du 08/12 marquée corrigée, entrée du 24/11 mise à jour. github-38 a ouvert VB11 (StratifiedStorageTank).
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** `chaudiere_biomasse`.

## 2026-12-08 (nuit, 28) — F8 chapitre 002 : chaudière biomasse

- **Unité.** `002-thermodynamic_cycles/chaudiere_biomasse.rst`.
- **Fait.** Validation existante (classeur EN 12952-15, 13 grandeurs, 6,3·10⁻⁵) gardée ; test lib relancé (31 passés). Encadré au format commun ; « Pourquoi ce cas est le plus dur », « c'est normal… fait perdre un marché », conclusion longue remplacés par Résultat / À retenir (citer le PCS) / Pourquoi.
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** `chaudiere_electrique`.

## 2026-12-08 (nuit, 29) — grille_plaque après correction de ThickGridPlate (lib 21a49399)

- **Unité.** `004-hydraulic/grille_plaque.rst`.
- **Fait.** github-38 a corrigé VB4. Validation relancée : τ et ζ1 exacts sur six points (≤ 0,3 %). p. 594 relue : coquilles 976 et 2382 confirmées ; formule imprimée (2,4 − l̄)^φ ne redonne pas la colonne τ, (2,4 − l̄)·10^(−φ) oui. `tau_model` ajouté à la fiche. BUGS_LIB marqué corrigé.
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** `chaudiere_electrique`.

## 2026-12-08 (nuit, 30) — F8 chapitre 002 : chaudière électrique

- **Unité.** `002-thermodynamic_cycles/chaudiere_electrique.rst`.
- **Fait.** Moran et al. 2003, Table T-2 p. 522 relue (h_f 251,13 et 334,91 kJ/kg). Chaleur utile 921,8 kW pour 921,6 (+0,02 %, eau à 3 bar contre saturée). Ancien encadré (« aucune corrélation publiée ») remplacé ; rendement déclaré donnée constructeur.
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** `chaudiere_fioul`.

## 2026-12-08 (nuit, 31) — F8 chapitre 002 : chaudière fioul

- **Unité.** `002-thermodynamic_cycles/chaudiere_fioul.rst`.
- **Fait.** Section exécutée contre le classeur « Fuel Oil EN1295X rev20190718 » (6 cellules affichées, 12 au test lib, 24 tests passés) : rendements à 5·10⁻⁵, perte fumées à 2,3·10⁻⁴, rayonnement et rosée exacts. Ancien encadré (norme citée sans chiffre) remplacé.
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** `chiller`.

## 2026-12-08 (nuit, 32) — F8 chapitre 002 : chiller

- **Unité.** `002-thermodynamic_cycles/chiller.rst`.
- **Fait.** L'ancien encadré citait Çengel & Boles Ex. 11-1, ouvrage **non détenu** (seul le manuel de solutions l'est) et sans chiffre. Remplacé par Moran et al. 2003, Example 8.5 p. 211-213, relu : COP 9,236 pour 9,24 ; puissances +0,7/+0,8 % (Δh CoolProp 162,6 contre 161,5 kJ/kg en Table T-6).
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** VB5 EdgedBend livré en option (lib 43f944f1) : mettre à jour la page coude ; puis la suite du chapitre 002.

## 2026-12-09 (nuit, 33) — coudes après l'option EdgedBend `idelchik_6_7` (lib 43f944f1)

- **Unité.** `004-hydraulic/coudes_tes_singularites.rst`.
- **Fait.** Validation réexécutée avec une colonne `idelchik_6_7` : exacte à 0,3 % de 60° à 180° ; sous 60°, l'option garde la forme approchée de ζ_loc (+7,7 % à 45°, −39 % à 20°), signalé à la lib (sprint, demande du 09/12). `zeta_model` ajouté à la table des paramètres (exemple 521 → 625 Pa). Synthèse, conclusion, encadré refaits ; défaut `historique` décrit comme en attente d'arbitrage. BUGS_LIB mis à jour.
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** `005-aeraulic/coude_aeraulique.rst` (même option, `model='idelchik_6_7'`), puis chapitre 002.

## 2026-12-09 (nuit, 34) — coude aéraulique : option `idelchik_6_7`

- **Unité.** `005-aeraulic/coude_aeraulique.rst`.
- **Fait.** Option `model='idelchik_6_7'` ajoutée (intro, table, message de refus réexécuté). Section de validation contre Idel'chik 6.7 p. 433 : défaut −16,9 % à 90°, option −0,3 % (≤ 1,2 % de 60° à 180°, +7,7 % à 45° par la forme approchée de ζ_loc). Ancien encadré (ASHRAE 2021 ch. 21 non relu) remplacé ; test ASHRAE de la lib cité avec ses pages.
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** Chapitre 002 F8 : page suivante après `chiller`.

## 2026-12-09 (nuit, 35) — vanne générique après VB6 (`densite_relative`, lib 27a29a53)

- **Unité.** `004-hydraulic/vanne_generique.rst`.
- **Fait.** Validation ISA-75.01.01 réexécutée avec l'option : exemple 1 459,8 kPa pour 460 (−0,04 %) contre 475,8 par défaut. Option ajoutée à la table, limite et conclusion réécrites, encadré refait. BUGS_LIB : entrées densité de GeneralValve et TA_Valve marquées « corrigé en option ».
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** `TA_valve.rst` (même option).

## 2026-12-09 (nuit, 36) — TA_valve après VB6 (`densite_relative`)

- **Unité.** `004-hydraulic/TA_valve.rst`.
- **Fait.** Bloc exécuté STAF-DN100 3,8 tours, 40 m³/h, 7/25/50/80 °C : option à 0,00 % de l'éq. 1 ISA, défaut −0,09 à +2,80 %. Ligne `densite_relative` dans la table, conclusion et encadré mis à jour. Kv lu à la main (55,4) : le Kv au réglage n'est toujours pas un attribut (entrée BUGS_LIB du 24/11, ouverte).
- **Banc.** Cran 5, aucun recul. **Build.** 0 warning.
- **Suivant.** `ballon_stratifie.rst` après VB11 (lib 7c2aeee2, `conduction_model='conservatif'` par défaut).

## 2026-12-09 (nuit, 37) — ballon stratifié après VB11 (lib 7c2aeee2)

- **Unités.** `002-thermodynamic_cycles/ballon_stratifie.rst`, `013-simulation-temporelle/ballon_stratifie_temps.rst`.
- **Fait.** Contrôle de conservation réexécuté pour les deux modèles : `conservatif` (défaut) 0,0000 kWh, `legacy` +1,85 kWh. Résultat, pourquoi, encadré réécrits ; `lamda` et `conduction_model` ajoutés à la table. Le nouveau défaut décale les sorties des deux pages (pertes 24 h 22,09 → 21,73 kWh à U = 1 ; puisage à plus de 45 °C 9 → 8 h) : sorties réexécutées et prose ajustée. BUGS_LIB marqué corrigé.
- **Banc.** Cran 5 sur les deux pages. **Build.** 0 warning.
- **Suivant.** VB12 (lib 9c8c0383) : coudes hydraulique et aéraulique, option `idelchik_6_7` exacte à tous les angles.

## 2026-12-09 (nuit, 38) — coudes après VB12 (lib 9c8c0383)

- **Unités.** `004-hydraulic/coudes_tes_singularites.rst`, `005-aeraulic/coude_aeraulique.rst`.
- **Fait.** Validations réexécutées : option `idelchik_6_7` exacte aux dix angles (0,125 à 20°, 0,318 à 45°, 1,188 à 90°). Puces, conclusions, encadrés et exemple (627 Pa) mis à jour. BUGS_LIB : résidu ζ_loc fermé, défaut toujours ouvert.
- **Banc.** Cran 5 sur les deux pages. **Build.** 0 warning.
- **Suivant.** Reprise F8 chapitre 002 après `chiller`.

## 2026-12-09 (nuit, 39) — F8 chapitre 002 : collecteur / distributeur

- **Unité.** `002-thermodynamic_cycles/collecteur_distributeur.rst`.
- **Fait.** L'ancien encadré citait Menon éq. 2.38, qui vérifie le solveur maillé et non `Manifold`. Idel'chik 2008, Diagramme 7.40 p. 567 relu ; six collecteurs du test lib comparés à la **table** (K1 = 0, L/D 5-10) : +1 / −3 % pour A1' ≤ 1, −11 à −26 % au-delà. La lib compare à la formule d'interpolation (−11 à −37 %) : demande envoyée (sprint). Consigne : majorer de 20-30 % ou lire la table pour A1' > 1. Clés de l'encadré mises sous une forme que le banc retrouve dans la sortie.
- **Banc.** Cran 5. **Build.** 0 warning.
- **Suivant.** `combustion_moteurs`.

## 2026-12-09 (nuit, 40) — F8 chapitre 002 : combustion et moteurs

- **Unité.** `002-thermodynamic_cycles/combustion_moteurs.rst`.
- **Fait.** OxyCombustion : Gicquel 2021 p. 432-434 relu ; travail de séparation 1 334 kJ/kg pour 1 335, rendements nets des quatre cycles de la Table 15.3 à 0,01 point. Température de flamme déclarée non confrontée. Retirés : deux encadrés « Gicquel ch. 8 » sans chiffre (dont un mal formé, `:class:` orphelin) et une note dupliquée en fin de page. Encadré au format ajouté pour Gibbs (WJD 1958, valeurs déjà mesurées sur la page). Renvois « section suivante » corrigés en « précédente ».
- **Banc.** Cran 5. **Build.** 0 warning.
- **Suivant.** `compressor`.

## 2026-12-09 (nuit, 41) — F8 chapitre 002 : compresseur

- **Unité.** `002-thermodynamic_cycles/compressor.rst`.
- **Fait.** Encadré « l'exemple publié » (Çengel & Boles, non détenu) remplacé par Moran et al. 2003, Example 7.12 relu : R22 3,5 → 14 bar, 0,07 kg/s, η_is 0,8058 imposé ; puissance 3,109 kW pour 3,11, refoulement 74,6 °C pour 75, Δh isentropique 35,79 pour 35,83 kJ/kg. Piège `Tdischarge_target` (80 °C par défaut) nommé.
- **Banc.** Cran 5. **Build.** 0 warning.
- **Suivant.** `condenseur_evaporateur`.

## 2026-12-09 (nuit, 42) — F8 chapitre 002 : condenseur et évaporateur

- **Unité.** `002-thermodynamic_cycles/condenseur_evaporateur.rst`.
- **Fait.** Section « Validation chiffrée » ajoutée : Moran 2003 Ex. 8.5 relu, chaque échangeur alimenté par son état d'entrée publié ; condenseur 14,419 kW pour 14,316, évaporateur 13,011 pour 12,918 (+0,7 %, tables T-6 contre CoolProp). Encadré givrage Hadid 2012 retitré « non rejouée ici », conclusion ajoutée.
- **Banc.** Cran 5. **Build.** 0 warning.
- **Suivant.** `dessalement_evaporation` ; puis ajouter `idelchik_supply_header_zeta_table` (VB13, lib f5b00b5d) à `collecteur_distributeur`.

## 2026-12-09 (nuit, 43) — F8 chapitre 002 : dessalement et évaporation

- **Unité.** `002-thermodynamic_cycles/dessalement_evaporation.rst`.
- **Fait.** Gicquel 2021 ch. 17 relu (p. 471-472, 478, Fig. 17.2). MultiEffectEvaporator en simple effet : jus d'orange, vapeur 0,486 kg/s pour 0,487, OSC 1,482 pour 1,48, ESC 819 pour 825 ; eau de mer (Raoult NaCl, cp 4,0 supposé), 2 506 kW pour 2 513, ébullition 101,16 °C pour 101,1, OSC 1,262 pour 1,27. Défauts du code (23,2 °C, cp 3,8) déclarés absents du texte. Encadré « l'exemple publié » remplacé ; multi-effet, MVR, osmose inverse et MSF déclarés non confrontés.
- **Banc.** Cran 5. **Build.** 0 warning.
- **Suivant.** `detente_distributeurs` ; VB13 dans `collecteur_distributeur`.

## 2026-12-09 (nuit, 44) — F8 chapitre 002 : détente et distributeurs

- **Unité.** `002-thermodynamic_cycles/detente_distributeurs.rst`.
- **Fait.** Moran 2003 Ex. 5.9 (calorimètre à laminage) relu : titre publié 0,957 imposé à 300 lbf/in², sortie 249,4 °F pour 250 et h 1 168,5 pour 1 168,8 Btu/lb. Ancien encadré (loi d'orifice Idel'chik, sans objet pour un détendeur isenthalpe, sans chiffre) retiré ; distributeurs déclarés sans valeur publiée à confronter.
- **Banc.** Cran 5. **Build.** 0 warning.
- **Suivant.** `distillation` ; VB13 dans `collecteur_distributeur`.

## 2026-12-09 (nuit, 45) — F8 chapitre 002 : distillation

- **Unité.** `002-thermodynamic_cycles/distillation.rst`.
- **Fait.** Seader 2011 relu : le cas d'Oliver est p. 369 (la page disait 368). Code exécuté ajouté (ShortcutColumn) : Nmin 4,0395, Rmin 1,2105, N 10,3244, xD 0,400000 ; Example 9.6 rejoué par `gilliland_stages` : 17,86 pour 17,85. Limite publiée ajoutée : calcul exact 15,7 étages, Gilliland 34 % trop bas sur ce cas. Ancien encadré « l'exemple publié » au milieu de la page retiré ; encadré au format en fin de page.
- **Banc.** Cran 5. **Build.** 0 warning.
- **Suivant.** `echangeur_calandre` ; VB13 dans `collecteur_distributeur`.

## 2026-12-09 (nuit, 46) — F8 chapitre 002 : échangeur à calandre

- **Unité.** `002-thermodynamic_cycles/echangeur_calandre.rst`.
- **Fait.** Žukauskas 1972 p. 144 relu (éq. 39-41). La section Žukauskas, sans code, est remplacée par un exemple exécuté de `HeatTransfer.TubeBankCrossflow.nusselt` : quatre cas à l'identité, saut de 0,5 % à a/b = 2 conservé. Corrigé : les libellés de la table annonçaient a/b = 1,3 / 2,5 / 2,6 pour des rapports réels de 1 / 1,92 / 2,89. Ancien encadré (Bell-Delaware, Serth & Lestina, non détenu) retiré ; nouvel encadré qui déclare le côté calandre Kern non confronté (Kern 1950 non détenu → BUGS_LIB).
- **Banc.** Cran 5. **Build.** 0 warning.
- **Suivant.** `echangeurs` ; VB13 dans `collecteur_distributeur`.

## 2026-12-09 (nuit, 47) — F8 chapitre 002 : échangeurs

- **Unité.** `002-thermodynamic_cycles/echangeurs.rst`.
- **Fait.** Shah & Sekulic 2003 Ex. 3.2 relu (p. 133-135). TwoStreamEffectivenessNTUHEX en contre-courant, capacités publiées portées par de l'eau à 3 bar : NTU 1,989, ε 0,736, eau 77,6 °C (exacts à l'arrondi), Q 157,2 pour 157,4 kW, huile 57,3 pour 57,5 °C (cp variable de l'eau contre cp constant du livre). Ancien encadré (Kays & London non relu, sans chiffre) remplacé.
- **Banc.** Cran 5. **Build.** 0 warning.
- **Suivant.** `ejecteur_tour_refroidissement` ; VB13 dans `collecteur_distributeur`.

## 2026-12-09 (nuit, 48) — F8 chapitre 002 : éjecteur et tour de refroidissement

- **Unité.** `002-thermodynamic_cycles/ejecteur_tour_refroidissement.rst`.
- **Fait.** Jaber & Webb 1989 relu : sizing p. 841-842, rating p. 842 (la page disait 842 pour les deux). Code exécuté ajouté (CoolingTower) : rating 25,053 °C pour 25, sizing 0,7777 pour 0,76, enthalpies saturées −0,2 à −0,4 %. Retirés : fragment de tableau orphelin dans la note de scène, ancien encadré « l'exemple publié », affirmation non relue sur la précision Tchebychev/Simpson. Note de scène corrigée (elle renvoyait à ASHRAE ch. 39). Éjecteur : pas de cas publié confronté.
- **Banc.** Cran 5. **Build.** 0 warning.
- **Suivant.** `exergie` ; VB13 dans `collecteur_distributeur`.

## 2026-12-09 (nuit, 49) — F8 chapitre 002 : exergie

- **Unité.** `002-thermodynamic_cycles/exergie.rst`.
- **Fait.** Kotas 1995 (cité par le code) est un scan sans texte : non relu, déclaré. Validation sur Gicquel 2021 ch. 11 p. 317 relu : chauffage Joule 205 kW, eau 30 → 50 °C, état mort 0 °C ; ControlRegion donne 26,1 kW et ψ = 12,7 % (publié 26 kW, 12,7 %). Piège nommé : état mort à 273,15 K sous 1 bar refusé par CoolProp (fusion 273,153 K), prendre 273,16 K. Ancien encadré remplacé.
- **Banc.** Cran 5. **Build.** 0 warning.
- **Suivant.** `fluid_source` ; VB13 dans `collecteur_distributeur`.

## 2026-12-09 (nuit, 50) — F8 chapitre 002 : source de fluide

- **Unité.** `002-thermodynamic_cycles/fluid_source.rst`.
- **Fait.** Moran 2003 Table T-4 p. 525 relue : vapeur à 10 bar, 200 °C. Source donne h = 2 828,3 kJ/kg (publié 2 827,9) et v = 0,2060 m³/kg (exact). Ancien encadré (ASHRAE ch. 1 / HAPropsSI, sans chiffre) remplacé ; conversions Nm³/Sm³ déclarées non confrontées.
- **Banc.** Cran 5. **Build.** 0 warning.
- **Suivant.** `froid_absorption` (VA67 côté lib) ; VB13 dans `collecteur_distributeur`.

## 2026-12-09 (nuit, 51) — F8 chapitre 002 : froid à absorption

- **Unité.** `002-thermodynamic_cycles/froid_absorption.rst`.
- **Fait.** ASHRAE Fundamentals 2021 ch. 2 Tables 7-8 p. 2.18 relues (VA67 côté lib). AbsorptionChiller exécuté aux quatre températures publiées : P_evap 0,696 (0,697), P_cond 10,20 (10,2), X concentré 64,60 (64,6), X dilué 60,51 (59,6, +0,91 point), rapport de circulation 15,80 (12,9), COP 0,475 (0,68, η_II imposé : non calculé par le cycle). Section « validation partielle » ajoutée ; la conclusion « validée » des ancres est requalifiée en contrôles de cohérence ; ancien encadré (Gicquel ch. 10, sans chiffre) retiré.
- **Banc.** Cran 5. **Build.** 0 warning.
- **Suivant.** `geothermie_solaire` ; VB13 dans `collecteur_distributeur`.

## 2026-12-09 (nuit, 52) — F8 chapitre 002 : géothermie et solaire

- **Unité.** `002-thermodynamic_cycles/geothermie_solaire.rst`.
- **Fait.** Chiasson 2016 Ex. 5.1 p. 150-151 et Kalogirou 2014 Ex. 4.2 p. 244-245 relus. Les deux tableaux existants n'avaient pas de code : script exécuté ajouté (Tf 50 h = 1,2006 °C pour 1,21 ; Qu 12 h 4 468,8 pour 4 460,8 ; jour 19 281,5 pour 19 273,4 kJ). Consigne `temperature_basis="inlet"`. Ancien encadré (Gicquel ch. 22, sans chiffre) retiré.
- **Banc.** Cran 5. **Build.** 0 warning.
- **Suivant.** `givrage` ; VB13 dans `collecteur_distributeur`.

## 2026-12-09 (nuit, 53) — F8 chapitre 002 : givrage

- **Unité.** `002-thermodynamic_cycles/givrage.rst`.
- **Fait.** Sahin 1994 Fig. 3 p. 109 relue (points lus ± 0,1 mm, VA20 côté lib). Air + CroissanceDuGivre exécutés à 248/258/264 K : 3,46/2,39/1,70 mm à 60 min pour 3,41/1,88/1,09 lus (+1,5/+27/+56 %). Consigne : sans recalage, paroi vers −25 °C seulement. La trajectoire d'une heure est requalifiée en non-régression (colonne « Attendu » = sortie figée) ; ancien encadré (Hadid 2012, non rejoué) retiré, mention conservée dans la conclusion.
- **Banc.** Cran 5. **Build.** 0 warning.
- **Suivant.** `hydrogene_piles` ; VB13 dans `collecteur_distributeur`.

## 2026-12-09 (nuit, 54) — F8 chapitre 002 : hydrogène et piles

- **Unité.** `002-thermodynamic_cycles/hydrogene_piles.rst`.
- **Fait.** Gicquel 2021 ch. 18 p. 496-503 relu. SOFC exécutée avec les entrées du livre (4 g/s H₂, τ 0,48, ε 0,44) : 101,34 kW pour 101,16 kW (Table 18.1 p. 501, +0,18 %) ; l'ancienne ligne comparait à « ≈ 100 kW ». Rendement sur H₂ total : la classe donne 21,12 % (τ·ε), la page affichait 23,04 % issu de 0,48 × 48 ; corrigé. Couplage SOFC + GT et SOEC requalifiés « arithmétique du livre, non calculés ». Ancien encadré retiré. BUGS_LIB : test lib arithmétique.
- **Banc.** Cran 5. **Build.** 0 warning.
- **Suivant.** `ng_boiler_efficiency` ; VB13 dans `collecteur_distributeur`.

## 2026-12-09 (nuit, 55) — F8 chapitre 002 : rendement de chaudière gaz

- **Unité.** `002-thermodynamic_cycles/ng_boiler_efficiency.rst`.
- **Fait.** NF EN 12953-11:2003 éq. (8.5-4) p. 20 et NF EN 12952-15:2003 éq. (8.3-42) p. 40 relues (exposants 0,6 et 0,7 vérifiés sur l'image de l'équation). NG_Boiler_Efficiency exécuté à 2 et 22 MW, deux types : pertes par rayonnement identiques à la loi (46,00 et 98,35 kW à 22 MW). Validation partielle déclarée : les normes ne donnent pas d'exemple chiffré du bilan complet (VA73 côté lib). Ancien encadré sans chiffre retiré ; renvoi « encadré ci-dessous » orphelin redirigé.
- **Banc.** Cran 5. **Build.** 0 warning.
- **Suivant.** `ng_heating_value` ; VB13 dans `collecteur_distributeur`.

## 2026-12-09 (nuit, 56) — F8 chapitre 002 : PCS du gaz naturel

- **Unité.** `002-thermodynamic_cycles/ng_heating_value.rst`.
- **Fait.** Dewerdt 1984 (TI A 1 755) exemple p. 6 relu sur l'image : Σ x·Hs 1 047,44, Z 0,99608, PCS 46,9157 MJ/m³. Code exécuté ajouté (la section existante citait les valeurs sans code) : ATG 1983 46,9146 (−0,0024 %), jeu par défaut 46,8217 (−0,20 %). Ancien encadré (ISO 6976 / Hassi R'Mel, non rejoué) retiré.
- **Banc.** Cran 5. **Build.** 0 warning.
- **Suivant.** `outils_diagrammes` ; VB13 dans `collecteur_distributeur`.

## 2026-12-09 (nuit, 57) — F8 chapitre 002 : outils d'analyse

- **Unité.** `002-thermodynamic_cycles/outils_diagrammes.rst`.
- **Fait.** Moran 2003 ch. 6 Ex. 6.1 et 6.2 p. 133-135 relus sur l'image. EER_Analysis : EER_Carnot 9,93 pour 9,9 (−5/22 °C, arrondi 268 K du livre) ; Efficiency_Analysis : η_Carnot 0,4000 pour 0,40. Piège nommé : un ratio > 1 (annonce de 41 % jugée impossible par Moran) est accepté sans alerte → BUGS_LIB. Ancien encadré (diagrammes ASHRAE/CoolProp, non rejoué) retiré.
- **Banc.** Cran 5. **Build.** 0 warning.
- **Suivant.** `pertes_cycle` ; VB13 dans `collecteur_distributeur`.

## 2026-12-09 (nuit, 58) — F8 chapitre 002 : pertes de cycle

- **Unité.** `002-thermodynamic_cycles/pertes_cycle.rst`.
- **Fait.** Gibbs 1987 p. 155-156 relu sur l'image. CyclingLosses exécuté avec le jeu publié : purge de 0,5 min = 1 512,37 kJ, identique à l'éq. (3) ; 7 181,81 kJ avec la règle NFPA (300 s). Validation partielle déclarée : les seuls résultats de l'article (5,5 % / 1,7 % d'économie, Fig. 5-6) portent sur un registre de fumées non modélisé. Les « 56 700 kJ publiés » de l'ancien encadré sont un calcul de la page, requalifié. NREL : doublement reproduit, valeurs absolues non.
- **Banc.** Cran 5. **Build.** 0 warning.
- **Suivant.** `pompe` ; VB13 dans `collecteur_distributeur` ; pages touchées par la bascule VB5-VB10 quand la lib aura poussé.

## 2026-12-09 (matin, 59) — F8 chapitre 002 : pompe

- **Unité.** `002-thermodynamic_cycles/pompe.rst`.
- **Fait.** Moran 2003 Ex. 8.1 p. 191 et Ex. 8.2 p. 197 relus. Pump en mode thermodynamique : 8,05 kJ/kg pour 8,06 (isentropique) et 9,47 pour 9,48 (η 0,85), −0,1 % (approximation v·Δp du livre). Consigne : entrée juste sous la saturation. La validation KSB (mode courbe) est conservée.
- **Banc.** Cran 5. **Build.** 0 warning.
- **Suivant.** `raccords_fittings` (dépend de VB5, attendre le push lib si possible) ou `refrigerant_transcritique` ; VB13 dans `collecteur_distributeur`.

## 2026-12-09 (matin, 60) — F8 chapitre 002 : CO₂ transcritique

- **Unité.** `002-thermodynamic_cycles/refrigerant_transcritique.rst`.
- **Fait.** Liao, Zhao & Jakobsen 2000 relu sur l'image (éq. 13 p. 839, éq. 15 p. 840, Fig. 10). **Défaut lib trouvé** : signes mal recopiés ; éq. (15) codée + 9,34 au lieu de − 9,34, éq. (13) signes de te/K/C et du second quotient inversés. Écarts : +18,4 % (te 0, tc 40 : 120,46 pour 101,78), +21,1 %, +18,8 %, +44 % (éq. 13, te 10) ; −0,4 % par compensation à K/C 0,1. Page : avertissement « ne pas utiliser », lecture corrigée, section « Validation chiffrée — échec » avec les équations de l'article exécutées. BUGS_LIB + demande à la loop lib.
- **Banc.** Cran 4 (inchangé ; le cran 5 attend la correction, une variante afficherait des valeurs fausses). **Build.** 0 warning.
- **Suivant.** `refrigeration` ; VB13 ; reprise de `refrigerant_transcritique` après correction lib.

## 2026-12-09 (matin, 61) — VB5 : coude vif, défaut Idel'chik 6.7 (lib c414e3ef)

- **Unité.** `004-hydraulic/coudes_tes_singularites.rst`, `005-aeraulic/coude_aeraulique.rst`.
- **Fait.** Suite à la bascule du défaut (décision déléguée par Zoheir) : sorties réexécutées (ζ 90° 0,9875 → 1,188 ; exemple 521 → 626,8 Pa ; gaine 19,05 → 22,91 Pa). Piège « degrés au lieu de radians, aucune erreur » remplacé : le défaut refuse 90 rad et les angles hors ]0 ; 180°] ; `'historique'` les accepte encore. Lecture : le coude vif dépasse désormais le coude cintré à tous les angles. Tables de personnalisation, validation et encadrés réécrits (défaut / ancien calcul). Banc : coudes 1 → 5, coude aéraulique 2 → 5 (reculs dus au push lib, réparés).
- **Build.** 0 warning.
- **Suivant.** `refrigerant_transcritique` à rétablir (lib 04f563fa) ; `refrigeration` ; VB6 à venir.

## 2026-12-09 (matin, 62) — refrigerant_transcritique rétablie (lib 04f563fa)

- **Unité.** `002-thermodynamic_cycles/refrigerant_transcritique.rst`.
- **Fait.** Avertissement « ne pas utiliser » retiré ; sortie de l'exemple réexécutée (101,78 bar à te 0 / tc 40) ; table de personnalisation (tc, te, kc) et variante exécutée (tc 32-48 °C, K/C 0 et 0,2) ajoutées ; validation réécrite en succès : 5 points exacts contre les éq. (13) p. 839 et (15) p. 840 de Liao 2000, historique de l'erreur de signe noté. BUGS_LIB : entrée marquée corrigée.
- **Banc.** 4 → 5. **Build.** 0 warning.
- **Suivant.** `refrigeration` (F8, chapitre 002) ; VB6 vannes dès le push lib.

## 2026-12-09 (matin, 63) — refrigeration : bilan de la chambre froide contre Çengel Ex. 3-10

- **Unité.** `002-thermodynamic_cycles/refrigeration.rst` (ColdStorageTank + RefrigerationBangBang).
- **Fait.** L'encadré annonçait des « bilans et COP comparés aux cycles résolus » de Çengel & Boles ch. 11 : rien de tel n'était exécuté, et le modèle ne calcule pas de COP. Remplacé par une validation exécutée : Çengel 2008 Ex. 3-10 p. 80-81 (U₁ 800 kJ, −500 kJ, +100 kJ), U₂ = 400,00 kJ contre 400 kJ publiés, exact (Euler exact à puissances constantes). La régulation tout-ou-rien est déclarée sans cas publié détenu.
- **Banc.** 5 → 5. **Build.** 0 warning.
- **Suivant.** `separation`, puis `sink`, `turbine` ; VB6 dès le push lib.

## 2026-12-09 (midi, 64) — separation : Seader 4.17, 5.2, 5.3 confrontés chiffre par chiffre

- **Unité.** `002-thermodynamic_cycles/separation.rst` (EvaporativeCrystallizer, ExtractionCascade, KremserCascade).
- **Fait.** L'encadré affirmait un rejeu « chiffre par chiffre » sans aucune valeur publiée dans la page. Valeurs relues (p. 167, 184-185, 188) et section exécutée ajoutée : cristaux 549,1 / 550 lb, P 4,372 / 4,38 psia, extraction 2 étages 0,8908 / 0,891, V1 637,2 / 637,275. Écarts nC4 fA +0,8 % (A arrondi à 1,06 dans le livre, recalculé) et huile y1 +6 % (non établi) écrits.
- **Banc.** 5 → 5. **Build.** 0 warning.
- **Suivant.** `sink`, `turbine` ; VB6 dès le push lib.

## 2026-12-09 (midi, 65) — sink : état lu contre Moran T-4 ; refus désormais journalisé

- **Unité.** `002-thermodynamic_cycles/sink.rst`.
- **Fait.** Encadré générique (« References (bilan) ») remplacé par une validation exécutée : enthalpie publiée de Moran T-4 p. 525 (10 bar, saturé et 240 °C) imposée au puits. v 0,2274 / 0,2275 et 0,1946 / 0,1944 ; T 239,78 / 240,0 °C et 180,24 / 179,91 °C, écart expliqué : h_g Moran 2 778,1 contre IAPWS-95 2 777,1 kJ/kg, soit 0,37 K au bord du dôme. Recul trouvé et réparé : la lib (b4667f4d) passe le message de refus par `logging` (stderr) ; sortie réelle et texte du cas limite mis à jour.
- **Banc.** 5 → 2 (lib) → 5. **Build.** 0 warning.
- **Suivant.** `turbine` (encadré Varbanov à vérifier) ; VB6 dès le push lib.

## 2026-12-09 (après-midi, 66) — turbine : encadré Varbanov chiffré, sources relues sur image

- **Unité.** `002-thermodynamic_cycles/turbine.rst` (SteamTurbineWillans).
- **Fait.** Validation exécutée déjà présente ; Table 9 p. 574 et Fig. 24 (p. 574) / 25 (p. 575) relues sur le rendu des pages (L, B, débits, puissances confirmés). Encadré générique remplacé par le format Publié / Modèle / Écart (4 points), ancre `validation_turbine_varbanov` ajoutée ; ligne blanche manquante devant `turbine_willans_scene` rétablie.
- **Banc.** 5 → 5. **Build.** 0 warning.
- **Suivant.** Chapitre 002 du F8 terminé pour refrigeration/separation/sink/turbine ; reprendre `raccords_fittings` (débloqué par VB5), VB6 dès le push lib.

## 2026-12-09 (après-midi, 67) — raccords_fittings : mélangeur contre Çengel Ex. 6-9

- **Unité.** `002-thermodynamic_cycles/raccords_fittings.rst` (Mixer, Splitter, Separator_Simple, SteamTrap). Page de raccords de mélange, pas de coudes : VB5 sans effet ici.
- **Fait.** Encadré « Modelica.Fluid.Fittings », sans valeur, remplacé. Validation exécutée ajoutée : Çengel 2008 Ex. 6-9 p. 221 (douche 20 psia, 140/50 °F, y = 2) → 110,00 °F contre 110 °F publié. Purgeur (Taplin Table 14.1, déjà présent) repris dans l'encadré ; répartiteur et séparateur statique déclarés sans cas publié.
- **Banc.** 5 → 5. **Build.** 0 warning.
- **Suivant.** Pages du chapitre 004/005 non encore confrontées ; VB6 dès le push lib.

## 2026-12-09 (après-midi, 68) — encadrés génériques : pompe (KSB) et conduite (Crane/Çengel)

- **Unité.** `002-thermodynamic_cycles/pompe.rst`, `004-hydraulic/perte_pression_lineaire.rst`.
- **Fait.** Recensement : 54 encadrés « Validation : l'exemple publié » sans tableau. Deux mis au format Publié / Modèle / Écart, à partir des validations chiffrées déjà présentes dans la page : KSB Etanorm (points de contrôle 325 / 275 m³/h, +0,08 % / −0,04 %, η +0,09 point) et Crane 7-10 (Re +1,0 %, ΔP −0,09 % à même f) + Çengel & Ghajar 3-8 (121 / 120,79 W/m). Ancres `validation_pompe_ksb` et `validation_conduite_crane_cengel` ajoutées.
- **Banc.** 5 → 5 (×2). **Build.** 0 warning.
- **Suivant.** 52 encadrés restants : 005-aeraulic (hors vannes VB6), 003-ahu_modules ; VB6 dès le push lib.

## 2026-12-09 (après-midi, 69) — TURPE : usage de `TurpeCalculator` complété (demande de Zoheir)

- **Unité.** `010-achat-energie/contrat_electricite.rst`.
- **Fait.** Comparaison page / `src/Facture/TURPE.py` : quatre fonctions non documentées ou mal décrites. Ajouts, tous exécutés :
  - section « Lire les résultats » (6 tableaux, attributs, `get_dataframes`, `plot`/`plot_detail` renvoyés aux figures des exemples) ;
  - variante CMDPS HTA (Σ ΔP² = 500 kW² → 11,23 EUR, vérifié à la main) ;
  - variante CTA datée (21,93 % → 15 % au 01/02/2026) ;
  - variante facture à cheval sur deux grilles (BT > 36 kVA découpée TURPE 6 / TURPE 7, HTA refusée avec la date de coupe) ;
  - ligne `facturation_fixe` dans la table de `input_Facture`.

  Piège 1 corrigé (il niait le découpage BT > 36 kVA, en place depuis le 26/10/2026) ; pièges 6 (CTA à cheval) et 7 (lignes imprimées) ajoutés. Encadré générique « TURPE 6 » remplacé par une facture réelle, reproduite au centime. Défaut trouvé : CTA d'une facture à cheval sur le 01/02/2026 au taux du dernier jour avec `facturation_fixe` à `None` ou `"mois"` (15 % contre 18,80 % au jour) → BUGS_LIB.
- **Banc.** 5 → 5. **Build.** 0 warning.
- **Suivant.** Reprise de la boucle : encadrés génériques aérauliques ; VB6 dès le push lib.

## 2026-12-09 (après-midi, 70) — gaine d'air droite : ASHRAE 2021 ch. 21 Ex. 6 exécuté dans la page

- **Unité.** `005-aeraulic/perte_pression_lineaire.rst` (Aeraulic StraightPipe).
- **Fait.** L'encadré renvoyait au seul test. Énoncé (p. 21.6) et Table 2 (p. 21.7, et non 21.6 comme écrit) relus ; section exécutée ajoutée : 7,61 Pa / 7,7 Pa (−1,2 %), 9,575 / 9,6 m/s ; piège rugosité (0,09 mm → −4,3 %). Encadré au format ; renvoi de la section « scène » mis à jour.
- **Banc.** 5 → 5. **Build.** 0 warning.
- **Suivant.** `te_aeraulique` (ASHRAE junctions), `registre_lames`, `effet_systeme` ; VB6 dès le push lib.

## 2026-12-09 (après-midi, 71) — té aéraulique : ASHRAE 2001 Ex. 8, ED5-1, exécuté

- **Unité.** `005-aeraulic/te_aeraulique.rst` (TeeJunction).
- **Fait.** L'encadré citait « ASHRAE 2021 ch. 21 (junctions) », alors que les coefficients viennent du catalogue 2001 ch. 34. Table 12 p. 34.24 relue (PDF de la norme) ; section exécutée ajoutée : ED5-1 Cb −1,8754 / −1,88, Cs 0,1016 / 0,10 ; écart expliqué (Qb/Qc imprimé 0,25 contre 250/950 = 0,263) ; piège du coefficient négatif.
- **Banc.** 5 → 5. **Build.** 0 warning.
- **Suivant.** `registre_lames`, `effet_systeme`, `filtre`, `obstruction` ; VB6 dès le push lib.

## 2026-12-09 (après-midi, 72) — registre à lames : table CD9-1 d'ASHRAE 2001 exécutée

- **Unité.** `005-aeraulic/registre_lames.rst` (BladeDamper).
- **Fait.** L'encadré citait ASHRAE 2021 ch. 21 et S&E 2008, sans chiffre ; la classe lit le catalogue 2001 ch. 34. Table CD9-1 p. 34.32 relue ; section exécutée : 5 nœuds (D/Do 0,5 à 1,0, θ 0 à 75°) retrouvés exactement, 45° interpolé linéairement (3,365 entre 2,60 et 4,13) ; piège de l'interpolation près de la fermeture (113 → 619 entre 60° et 70° à D/Do = 1).
- **Banc.** 5 → 5. **Build.** 0 warning.
- **Suivant.** `effet_systeme`, `filtre`, `obstruction`, `registre_iris`, `ventilateur` ; VB6 dès le push lib.

## 2026-12-09 (après-midi, 73) — effet système : encadré chiffré sur ASHRAE 2001 Ex. 8

- **Unité.** `005-aeraulic/effet_systeme.rst` (FanSystemEffect).
- **Fait.** L'exemple minimal rejouait déjà l'exemple 8, mais l'encadré citait ASHRAE 2021 ch. 21 sans chiffre. Table 12 p. 34.25 relue (ligne « Fan and system interaction », ED7-2, 0,60) ; encadré au format Publié / Modèle / Écart (0,60 / 0.6 / 0).
- **Banc.** 5 → 5. **Build.** 0 warning.
- **Suivant.** `filtre`, `obstruction`, `registre_iris`, `ventilateur` ; VB6 dès le push lib.

## 2026-12-09 (après-midi, 74) — obstruction : table CD6-1 d'ASHRAE 2001 exécutée

- **Unité.** `005-aeraulic/obstruction.rst` (Obstruction).
- **Fait.** Encadré générique remplacé. Table CD6-1 p. 34.31 relue ; section exécutée : 5 cellules (dont l'écran de l'Ex. 8, 0,58, Table 12 p. 34.24) retrouvées exactement ; piège du taux de vide (0,58 → 1,65 de n = 0,70 à 0,50).
- **Banc.** 5 → 5. **Build.** 0 warning.
- **Suivant.** `filtre` (fiche constructeur, pas de source publiée chiffrée à vérifier), `registre_iris`, `ventilateur` ; VB6 dès le push lib.

## 2026-12-09 (après-midi, 75) — TURPE : simulation d'une hausse de puissance souscrite déclarée dans le contrat

- **Unité.** `010-achat-energie/contrat_electricite.rst` (TurpeCalculator, demande de Zoheir).
- **Fait.** Nouveauté lib 8a2c900b / a8862251 documentée : `input_Contrat(hausse_PS_kW=…)` (0 par défaut, négatif = baisse, None = facture seule), appliquée par `calculate_turpe()` sans argument, l'argument l'emporte. Sous-section exécutée (HTA LU pf CARD 5 852,2 kW, janvier 2025, +500 kW) : facture inchangée 63 636,38 €, Δ part fixe 16 005 €/an = 32,01 × 500 (CRE 2024-122), +1 359,33 € sur le mois, +19 514,90 €/an TURPE + CTA ; variantes (−200 kW, défaut +0 kW, None) et cas limite refusé (baisse de 6 000 kW). Ligne ajoutée au tableau `input_Contrat`, et les trois df de simulation au tableau des sorties.
- **Recul rattrapé.** Le banc était tombé à 2 à cause de changements de la lib : la liste des grilles (224 grilles depuis 8747ca21) est remplacée par un résumé exécuté par domaine et TURPE ; le paragraphe « combinaisons non calculables après juillet 2025 » était faux (TURPE 7 couvre tout) et a été réécrit ; `get_dataframes()` rend 9 tableaux.
- **Banc.** 2 → 5. **Build.** 0 warning.
- **Suivant.** Reprise de la loop : `registre_iris`, `ventilateur`.

## 2026-12-09 (après-midi, 76) — TURPE : la comparaison de puissance souscrite dans `df`

- **Unité.** `010-achat-energie/contrat_electricite.rst`, sous-section `turpe_hausse_ps_contrat`.
- **Fait.** Demande de Zoheir transmise à la loop lib (sprint/demande-loop-doc-fr-turpe-df-simulation-ps-2026-12-09.md), livrée en 3adacb90 (PyPI 202612090009). Bloc exécuté : section « Simulation PS » de `df` (+500 kW : Δ TURPE période 1 359,33 €, Δ soutirage fixe annuel 16 005 €/an, Δ TURPE + CTA annuel 19 514,90 €/an, Δ 0 €/MWh par poste) ; table de lecture des lignes ; phrase « df reste celui du contrat actuel » corrigée ; tableau des sorties complété.
- **Banc.** 5 → 5 (12 blocs). **Build.** 0 warning.
- **Suivant.** `registre_iris` (validation Pithoud p. 18 à exécuter dans la page), `ventilateur`.

## 2026-12-09 (fin d'après-midi, 77) — TURPE : simulation PS en colonnes de `df`

- **Unité.** `010-achat-energie/contrat_electricite.rst`.
- **Fait.** La lib (1b3bb857, demande de Zoheir) a remplacé la section « Simulation PS » par des colonnes par scénario sur les lignes de la facture (`Entrée(s)/Résultat/Annuel/Δ Résultat/Δ Annuel/Effet [nom]`). Exemple rejoué : CS Fixe Pointe Δ Annuel [+500 kW] = 16 005 €/an, TOTAL TURPE Δ Résultat 1 359,33 € ; table des colonnes et tableau des sorties réécrits. Grilles remises à jour (254, TURPE 5 BT ≤ 36 kVA 2018-2021 ajouté, lib 32983a0a) ; exemple d'erreur déplacé en 2017.
- **Banc.** 5 → 5 (recul 2 rattrapé). **Build.** 0 warning.
- **Suivant.** `registre_iris`, `ventilateur`.

## 2026-12-09 (fin d'après-midi, 78) — registre iris : abaque Pithoud p. 18 exécutée

- **Unité.** `005-aeraulic/registre_iris.rst` (IrisDamper).
- **Fait.** Page 18 du cours Pithoud relue sur son image (abaque IRIS 080 STIK, position 1, Kt ≈ 70/√60 ≈ 50/√30 ≈ 9,1). Le bloc « Δp calculé » non exécuté est remplacé par un code exécuté (59,17 Pa pour 60, −1,38 % ; 30,19 Pa pour 30, +0,63 %) ; encadré générique (« fiche constructeur, angle d'ouverture ») remplacé par la source exacte au format Publié / Modèle / Écart.
- **Banc.** 5 → 5. **Build.** 0 warning.
- **Suivant.** `ventilateur`, puis 003-ahu_modules.

## 2026-12-09 (soir, 79) — ventilateur : encadré chiffré sur Mérigoux § 3.4

- **Unité.** `005-aeraulic/ventilateur.rst` (Fan / FanPower).
- **Fait.** Mérigoux, T.I. BM 4 500 (1999) p. 28-29 relu (q_v 2,78 m³/s, Δp_t 800 Pa, point M à 2 450 tr/min, P = 3 kW lu, 3,15 kW avec 5 %, η 0,73). Encadré générique remplacé, chiffré sur la sortie déjà exécutée de la page : η 0,730 / 0,73, P arbre 3 045 / 3 000 W (+1,5 %), P moteur 3 205 / 3 150 W (+1,7 %) ; écart de convention expliqué (le livre ajoute 5 %, le modèle divise par 0,95). Plus aucun encadré générique dans 005-aeraulic.
- **Banc.** 5 → 5. **Build.** 0 warning.
- **Suivant.** `003-ahu_modules` (encadrés génériques), puis vannes après VB6.

## 2026-12-09 (soir, 80) — air humide : ASHRAE 2021 ch. 1 exemple 1 exécuté

- **Unité.** `003-ahu_modules/air_humide.rst` (fonctions psychrométriques).
- **Fait.** Example 1 p. 1.12 relu (40 °C / 20 °C humide, valeurs lues sur le diagramme). Section exécutée : w 6,40 / 6,5 g/kg, h 56,73 / 56,7 kJ/kg, t_d 7,44 / 7 °C, RH 14,0 / 14 %, v 0,8982 / 0,896 m³/kg air sec, retour T_wb 20,000 °C ; piège v air sec / air humide. Encadré au format ; titre « Voir aussi » en double supprimé.
- **Banc.** 5 → 5. **Build.** 0 warning.
- **Suivant.** `composant_air_neuf`, `composant_melange`, `composant_humidificateur` (003-ahu_modules).

## 2026-12-09 (soir, 81) — mélange d'air : ASHRAE 2021 ch. 1 exemple 4 exécuté

- **Unité.** `003-ahu_modules/composant_melange.rst` (AirMix).
- **Fait.** Example 4 p. 1.14 relu. Section exécutée : part d'air repris 0,742 (exacte), t3 19,63 / 19,5 °C, t3* 14,56 / 14,6 °C ; piège pondération air sec / volume (0,742 et non 0,758). Encadré au format.
- **Banc.** 5 → 5. **Build.** 0 warning.
- **Suivant.** Demande de Zoheir : taux réduits de l'accise électricité dans la page TURPE ; puis `composant_humidificateur` (ASHRAE ch. 1 Ex. 5).

## 2026-12-09 (soir, 82) — accise électricité : tarif normal et tarifs réduits (demande de Zoheir)

- **Unité.** `010-achat-energie/contrat_electricite.rst` et `guide_audit_facture.rst`.
- **Fait.** Tableau DGFiP « Accise sur l'électricité » 2026 relu (PDF image, impots.gouv.fr) : tarifs normaux (PME 25,79 / 26,58 / 26,35 €/MWh, ménages 29,98 / 30,85 / 30,62), réduits E23 5,50, E24 3,00, E25 0,50, E30 0,50 au 01/01/2026, E08-E14 0,50 avant ; table de la lib (6a8a9911) conforme. Section `turpe_accise_tarifs_reduits` exécutée (facture HTA de mars 2026, 900 MWh : 23 922 € au normal contre 450 € en électro-intensif ; prorata au 01/02/2026 26,1723 €/MWh ; refus électro-sensible 2025 et facture 2027 complète) ; ligne `tarif_reduit_accise` au tableau du contrat ; ligne `c_euro_kwh_CSPE_TICFE` et piège 3 réécrits. Guide d'audit : piège accise réécrit ; recul 2 → 5 rattrapé (la lib n'imprime plus les lignes `euro_…` ; `get_dataframes()` a 9 tableaux).
- **Banc.** contrat_electricite 5 → 5 (14 blocs) ; guide_audit_facture 2 → 5. **Build.** 0 warning.
- **Suivant.** `composant_humidificateur` (ASHRAE ch. 1 Ex. 5).

## 2026-12-09 (soir, 83) — accise : profil déclaré dans le guide d'audit ; dernier tarif prolongé après janvier 2027

- **Unité.** `guide_audit_facture.rst`, `contrat_electricite.rst`.
- **Fait.** Demande de Zoheir : le bloc des profils `tarif_reduit_accise` commentés (E25 / E24 / E23 / E30 / None) est inséré dans le contrat de l'exemple d'audit TURPE ; exemple rejoué (mars 2025, électro-intensif E08 : accise 47,50 €, taxes 115,20 €, total HTVA 10 015,93 €) et paragraphe de lecture ajouté. Lib e33f17fd (message de github-38) : plus de ValueError au-delà du 31/01/2027, dernier tarif prolongé + AcciseNonVerifieeWarning ; variante et piège de la section `turpe_accise_tarifs_reduits` réécrits et rejoués (2027 : 26,35 €/MWh, « dernier tarif prolongé (non officiel) »).
- **Banc.** guide_audit_facture 5 → 5 ; contrat_electricite 5 → 5. **Build.** 0 warning.
- **Suivant.** `composant_humidificateur`.

## 2026-12-09 (soir, 84) — humidificateur : ASHRAE 2021 ch. 1 exemple 5 (vapeur) exécuté

- **Unité.** `003-ahu_modules/composant_humidificateur.rst` (Humidifier).
- **Fait.** Example 5 p. 1.15 relu (20 °C / 8 °C humide, 2 kg/s d'air sec, rosée 13 °C, vapeur saturée 110 °C). Section exécutée avec `td_out_target = 13` : W1 1,78 / 1,8, W2 9,33 / 9,3 g/kg, h_vap 2 691,06 / 2 691,07 kJ/kg, t2 21,13 / 21 °C, vapeur 15,11 / 15,0 g/s. Page alignée sur lib 9e74f862 (6/12) qu'elle ignorait : h_vap délégué à CoolProp (équation corrigée), `Llv`/`Cpv` déclarés inutilisés, `td_out_target` ajouté au tableau, variante vapeur rejouée (18,34 °C, 21,98 kW au lieu de 18,36 / 22,05).
- **Banc.** 5 → 5. **Build.** 0 warning.
- **Suivant.** `composant_air_neuf`, `composant_capteur_air`, `composant_recuperateur_plaques`.

## 2026-12-09 (soir, 85) — air neuf : ASHRAE 2021 ch. 1 exemple 2 (état d'entrée) exécuté

- **Unité.** `003-ahu_modules/composant_air_neuf.rst` (FreshAir).
- **Fait.** Example 2 p. 1.12 relu (10 m³/s d'air saturé à 2 °C ; W1 4,38 g/kg, h1 13,0 kJ/kg, v1 0,785 m³/kg, 12,74 kg/s d'air sec). Section exécutée : 4,364 g/kg, 12,94 kJ/kg, 12,71 kg/s (−0,4 %, −0,06, −0,2 % : lecture du diagramme). Encadré générique remplacé par le tableau Publié / Modèle / Écart ; piège du débit humide aux conditions de l'objet.
- **Banc.** 5 → 5. **Build.** 0 warning.
- **Suivant.** `composant_capteur_air`, `composant_recuperateur_plaques`.

## 2026-12-09 (soir, 86) — capteur d'air : ASHRAE 2021 ch. 1 exemple 1 ; défaut R de l'air sec trouvé

- **Unité.** `003-ahu_modules/composant_capteur_air.rst` (AirSensor).
- **Fait.** Example 1 p. 1.12 relu (40 °C / 20 °C humide : W 6,5, h 56,7, HR 14 %, v 0,896) et éq. (28) p. 1.10. Section exécutée (FreshAir + cinq AirSensor) : h 56,73, HR 14,0, W 6,40 (éq. 35 exacte, h publié cohérent avec 6,40), v 0,8982 (+0,22 %). Cause du +0,22 % : `Air_rho_hum` prend Ra = 287,66 (non sourcé) au lieu de 287,042 → BUGS_LIB + `sprint/demande-loop-doc-fr-air-rho-hum-2026-12-09.md`. Écart publié « documenté, non corrigé ».
- **Banc.** 5 → 5 (un premier passage à 2 : le mot « sortie » dans le montage de l'encadré le faisait lire comme un tableau de sortie ; reformulé). **Build.** 0 warning.
- **Suivant.** `composant_recuperateur_plaques`.

## 2026-12-09 (soir, 87) — récupérateur à plaques : ASHRAE HVAC S&E 2024 ch. 26 exemple 5 exécuté

- **Unité.** `003-ahu_modules/composant_recuperateur_plaques.rst` (Heat_plate_exchanger).
- **Fait.** Example 5 p. 26.33-26.34 relu (6 kg/s de chaque côté, −18 °C / 60 % et 23 °C / 10 %, ε 60 %, c_p 1) : t2 6,60 / 6,7 (le livre arrondit q à 148 avant de calculer t2), t4 −1,54 / −1,7 (c_p constant du livre), q 148,6 / 148 kW. Encadré Kays & London / ε-NUT remplacé : le modèle impose l'efficacité, il ne fait pas d'ε-NUT. Unité corrigée dans la variante : 53,5 kW (et non W) ; commentaire de la lib en W → BUGS_LIB.
- **Banc.** 5 → 5, mesuré contre le HEAD de la lib (`git archive`) : le working tree de la lib porte le correctif non committé de `Air_rho_hum` (github-38), qui décale les sorties en `F_m3h` (exemple 1 : 66,897 → 67,041). **Build.** 0 warning.
- **Suivant.** Pages en `F_m3h` à rejouer au commit `Air_rho_hum` ; puis `cta_air_neuf`.

## 2026-12-09 (soir, 88) — CTA d'air neuf : recul rattrapé, défaut Q_th du df

- **Unité.** `003-ahu_modules/cta_air_neuf.rst`.
- **Fait.** Page tombée de 5 à 2 (h vapeur délégué à CoolProp, lib 9e74f862) : sortie de l'humidificateur rejouée (h 40,9, Pv_sat 2 412,2). Défaut trouvé : `Humidifier.df` divise `Q_th` par 1000 sous l'étiquette kW (0,01 au lieu de 10,34) → BUGS_LIB + piège dans la page. Encadré générique (« récupérateur, ventilateur, NUT-ε », absents de la chaîne) remplacé par les validations par composant (FreshAir Ex. 2, Humidifier Ex. 5, éq. 41).
- **Banc.** 2 → 5, mesuré contre le HEAD de la lib (WIP `Air_rho_hum` non committé dans le working tree). **Build.** 0 warning.
- **Suivant.** `generic_ahu`, `refroidisseur_evaporatif` ; rejeu des pages en `F_m3h` au commit `Air_rho_hum`.

## 2026-12-09 (soir, 89) — CTA d'air neuf : `Humidifier.df` en kW (lib 516db3e3)

- **Unité.** `003-ahu_modules/cta_air_neuf.rst`.
- **Fait.** Défaut `Q_th (kW)` ÷ 1000 corrigé par la lib (516db3e3) : sortie rejouée (10.336 kW), piège remplacé par une note de lecture datée ; BUGS_LIB clos.
- **Banc.** 5 → 5 (contre le HEAD de la lib). **Build.** 0 warning.
- **Suivant.** `generic_ahu`.

## 2026-12-09 (soir, 90) — CTA paramétrable : ASHRAE 2021 ch. 1 exemple 4 par AirRecyclingAHU

- **Unité.** `003-ahu_modules/generic_ahu.rst`.
- **Fait.** Example 4 p. 1.14 rejoué par la CTA complète réduite au recyclage (29 700 m³/h, 75,76 % repris en volume) : t3 19,63 / 19,5, twb 14,56 / 14,6 — identique au composant de mélange. Piège : `Mix Recycled Air [%]` partage le débit volumique, le mélange pèse 74,2 % d'air repris en air sec (7,27 / 9,80 kg/s). Encadré générique remplacé (tableau + renvois aux validations des maillons).
- **Banc.** 5 → 5 (contre le HEAD de la lib). **Build.** 0 warning.
- **Suivant.** `refroidisseur_evaporatif`.

## 2026-12-09 (soir, 91) — refroidisseur évaporatif : ASHRAE HVAC S&E 2008 ch. 40 Fig. 5 exécutée

- **Unité.** `003-ahu_modules/refroidisseur_evaporatif.rst` (EvaporativeCooler).
- **Fait.** Fig. 5 p. 40.3-40.4 relue (air neuf 39 / 21,1 °C humide → 23 °C sec / 15,8 °C humide, reprise 24 / 17 °C humide). Section exécutée : WBDE 16/22, twb de sortie 15,85 / 15,8. L'exemple principal n'imprimait rien (valeurs en commentaires) : il imprime maintenant les `df` direct et indirect (22,45 °C / 81,9 % / 0,0062 kg/s d'eau ; 22,4 °C / 51,9 %). Encadré générique remplacé par le tableau publié / modèle.
- **Banc.** 5 → 5 (contre le HEAD de la lib). **Build.** 0 warning.
- **Suivant.** 003-ahu_modules terminé hors pages en `F_m3h` à rejouer au commit `Air_rho_hum` ; reprendre la feuille de route au premier item ouvert.

## 2026-12-09 (soir, 92) — annexe « Grilles TURPE » : tous les coefficients par profil et par date (demande de Zoheir)

- **Unité.** Nouvelle annexe `010-achat-energie/grilles_turpe.rst` (dans le toctree après `contrat_electricite`), générée par `tools/grilles_turpe.py` depuis `Facture/coefficients_elec.json` (lib, dernier commit du fichier 32983a0a).
- **Fait.** 254 grilles en 14 tableaux (13 profils domaine × version ; BT > 36 kVA LU séparé en 5 et 4 postes) : validité, TURPE, cadre, b et c par poste, CG, CC, CMDPS, CTA ; raccordement HTA (cellules, km) ; source de chaque grille ; 17 grilles retirées avec leur motif. Exemple exécuté (HTA LU_pf TURPE 7) et variante exécutée (MUDT sur tout l'historique). Vérifié : entre CARD et contrat unique, seule la CG diffère (122 paires). Lien depuis `contrat_electricite` (section des grilles).
- **Banc.** grilles_turpe 5 (nouvelle) ; contrat_electricite 5 → 5. **Build.** 0 warning.
- **Suivant.** Reprendre la feuille de route.

## 2026-12-09 (soir, 93) — mur composite : Çengel & Ghajar ex. 3-2 et 3-3 exécutés (F8)

- **Unité.** `001-heat_transfer/composite_wall_heat_transfer.rst` (CompositeWall).
- **Fait.** Ex. 3-2 et 3-3 relus dans le PDF (p. 150-152 : 266 W, −2,2 °C ; 69,2 W, 14,2 °C). Le tableau publié / calculé était recopié : il est maintenant précédé du code exécuté et de sa sortie (266,16 / −2,18 / 69,25 / 14,23). Ancien encadré générique remplacé par l'encadré au format commun, qui dit aussi ce qui n'est pas validé (lames d'air, conductivités).
- **Banc.** 5 → 5 (contre le HEAD de la lib). **Build.** 0 warning.
- **Suivant.** F8 : 34 pages à l'ancien encadré (hors pinch, verrouillé, et vannes, en attente de VB6).

## 2026-12-09 (soir, 94) — rejeu de l'air humide après la correction de `Air_rho_hum` (lib 52a74ab0)

- **Unité.** 12 pages qui convertissent des débits d'air : `003-ahu_modules` (air_humide, batteries, composants air neuf, capteur, humidificateur, mélange, récupérateurs à plaques et à roue, cta_air_neuf, generic_ahu), `pipe_insulation_analysis`, `ports_connexions`.
- **Fait.** Nouvel outil `tools/rafraichir_sorties.py` : il réexécute les blocs d'une page comme le banc et remplace une sortie publiée seulement si elle est publiée en entier (même nombre de lignes, sans élision). Sorties rafraîchies, puis la prose qui cite les valeurs a été corrigée à la main (15,9 → 16,0 kW ; 62,5 → 62,6 ; 60,8 → 60,9 ; 21,98 → 22,03 ; 53,5 → 53,6 ; 1,048 → 1,050 kg/s ; pertes de la conduite isolée). Capteur d'air : volume massique 0,8962 pour 0,896, encadré passé à « validé ». BUGS_LIB : entrée marquée CORRIGÉ.
- **Banc.** 12 pages à 5 (elles étaient tombées à 2). **Build.** 0 warning.
- **Suivant.** F8 (encadrés au format commun) ; en attente de la lib : grille TURPE BT ≤ 36 kVA d'août 2021 et scènes de cycles frigorifiques validées.

## 2026-12-09 (soir, 95) — clapet anti-retour : encadré au format commun (F8)

- **Unité.** `004-hydraulic/clapet_anti_retour.rst`.
- **Fait.** L'ancien encadré « l'exemple publié » renvoyait vers la section suivante sans aucun chiffre. Il est remplacé par l'encadré au format commun : source, montage, table publié / modèle / défaut, conclusion. Le bloc exécuté imprime maintenant les deux familles, battant et soupape, alors qu'il n'imprimait que le battant. Les K du clapet à soupape (11,4 / 9,6 / 9,0) sont donc sortis d'exécution, et plus seulement recopiés dans la table. Le disque basculant n'est pas rejoué, et l'encadré le dit.
- **Banc.** 5 → 5. **Build.** 0 warning.
- **Suivant.** F8 : `005-aeraulic/filtre`, puis 003-batiment et 007-ipmvp.

## 2026-12-09 (soir, 96) — filtre de CTA : encadré honnête (F8)

- **Unité.** `005-aeraulic/filtre.rst` (Filter).
- **Fait.** L'ancien encadré décrivait un modèle qui n'existe pas : « Kv × Q² » et une perte additionnelle d'encrassement. Le modèle extrapole le point nominal par (Q/Q_nom)^n et n'a pas de modèle d'encrassement. Nouvel encadré : « aucun cas publié », avec un contrôle de la loi sur les deux exemples exécutés (96 et 192 Pa), présenté comme un contrôle de cohérence et non comme une validation.
- **Banc.** 5 → 5. **Build.** 0 warning.
- **Suivant.** F8 : `003-batiment/buildingrc` (déjà validé BESTEST : mettre l'encadré au format), puis 007-ipmvp.

## 2026-12-09 (nuit, 97) — BuildingRC : encadré BESTEST (F8)

- **Unité.** `003-batiment/buildingrc.rst`.
- **Fait.** L'ancien encadré annonçait une comparaison à une « solution analytique » sans aucun chiffre. J'ai rejoué le BESTEST de la bibliothèque (`validation_bestest.py`, météo DRYCOLD, lib 52a74ab0), cas 600, 620, 900 et 920 : les 16 besoins et pointes sont dans la fourchette des huit logiciels. Le nouvel encadré donne ces 16 valeurs avec leurs fourchettes. Il dit aussi que le rapport NREL/TP-472-6231 n'est pas dans la bibliothèque : les fourchettes sont celles transcrites par le test de la lib, et la doc ne les a pas relues. Il cite enfin les écarts documentés (920 − 900, évolution libre) et les confrontations non rejouées (Wang & Xu, Vivian).
- **Banc.** 5 → 5. **Build.** 0 warning.
- **Suivant.** F8 : 007-ipmvp (3 pages). À proposer à Zoheir : verser le rapport BESTEST dans la bibliothèque, pour relire les fourchettes.

## 2026-12-10 (nuit, 98) — IPMVP : la régression validée sur Dodge (2009), encadrés faux retirés (F8)

- **Unité.** `007-ipmvp/exemples.rst`, `mesure_economies.rst`, `modeles_mathematiques.rst`.
- **Fait.** Les trois encadrés annonçaient des exemples de l'IPMVP « rejoués » ; rien ne l'était, et l'exemplaire détenu ne donne pas d'équation. Nouveau bloc exécuté dans `exemples` : régression simple, régression par l'origine et régression à quatre variables de Dodge, *The Concise Encyclopedia of Statistics* (p. 460-461 et 494-496, relues). Constante libre : exact à l'arrondi près. Constante imposée : pente exacte, s² 1,976 pour 1,8 (ddof trop petit de 1). Ciment : le livre imprime Y11 = 83,9 ; seule 83,8, sur 390 corrections d'une donnée essayées, retrouve les 11 valeurs publiées ; les deux calculs sont dans la page. `mesure_economies` : aucun cas publié, déclaré ; bloc exécuté sur l'erreur de modèle omise (×1,10 sur 12 mois, ×1,43 sur 60). Corrigé aussi : les figures `eco-*.png` ne sont plus écrites depuis le 02/12 ; seuils de conformité déclarés sans source relue ; pièges du t négatif et de l'arrondi à une décimale. BUGS_LIB : 3 entrées.
- **Banc.** 5 → 5, 5 → 5, 0 → 0 (page d'extraits). **Build.** 0 warning.
- **Suivant.** F8 : 008-meteo (`degres_jours`, `meteociel`, `openweathermap`). À proposer à Zoheir : verser l'ASHRAE Guideline 14 dans la bibliothèque (seuils R² et CV(RMSE), incertitude des économies).

## 2026-12-10 (nuit, 99) — degrés-jours : formule publiée trouvée, rafraîchissement faux confirmé (F8)

- **Unité.** `008-meteo/degres_jours.rst`, `meteociel.rst`, `openweathermap.rst`.
- **Fait.** L'ancien encadré disait les DJU « ceux de la méthode officielle », sans rien comparer. La source manquante depuis septembre est trouvée et relue : Météo-France, *Fiche méthode Degrés Jours*, 30/03/2005, p. 2 (chauffage et climatisation) ; plaquette COSTIC 2019-2020, p. 2 (chauffage). Les deux PDF sont rangés dans la bibliothèque (400.31). Comparaison exécutée : chauffage exact sur 1 275 journées ; rafraîchissement sous-estimé en journée mixte (jusqu'à 2,53 DJU par jour, −40 % sur une semaine d'été construite). La page donne un contournement exécuté, exact, par la branche chauffage. `meteociel` : piège des fenêtres 18 h / 6 h UTC de Météo-France, encadré honnête. `openweathermap` : validation sans objet. BUGS_LIB mis à jour ; demande à la loop lib (DJU et les trois points IPMVP) dans `EnergySystemModels/sprint/demande-loop-doc-fr-dju-ipmvp-2026-12-10.md`.
- **Banc.** 5 → 5 pour les trois pages. **Build.** 0 warning.
- **Suivant.** F8 : 010-achat-energie (`appoint_electrique_spot`, `contrat_gaz`, `guide_audit_facture`). Rejouer les pages de vannes quand la lib aura committé VB6.

## 2026-12-10 (nuit, 100) — contrat gaz : grilles comparées aux délibérations de la CRE (F8)

- **Unité.** `010-achat-energie/contrat_gaz.rst` (`ATR_calculation`).
- **Fait.** L'encadré affirmait que les termes sont « ceux du tarif réglementé » ; personne ne l'avait vérifié. Délibérations 2022-126, 2023-123, 2024-40, 2025-35, 2025-122, 2026-63 et 2026-96 relues et rangées dans la bibliothèque (300.51), avec 2026-49. Nouvelle section 4.5 exécutée : ATRD 07/2024 et transport 04/2025 exacts ; option TP 07/2025 restée sur la grille de 2024 ; 07/2023 partiellement hors Rf ; 07/2022 sans aucune option exacte ; stockage faux d'avril 2020 à mars 2023 ; T4 au-delà de 500 MWh/j compté au tarif réduit sur toute la capacité (72 114 au lieu de 144 144 EUR/an à 501 MWh/j). La page montre comment remplacer la grille avant `calculate()`, et donne la grille de 07/2026. Six prix proportionnels des tableaux ne correspondaient pas aux fichiers de la bibliothèque : corrigés. BUGS_LIB et demande `sprint/demande-loop-doc-fr-grilles-gaz-2026-12-10.md`.
- **Banc.** 5 → 5. **Build.** 0 warning.
- **Suivant.** Pages de vannes à rejouer : la lib a poussé VB6 (ba38ee06, densité relative par défaut dans `TA_Valve` et `GeneralValve`). Ensuite F8 : `guide_audit_facture` et `appoint_electrique_spot`. Outil F6 : repartir de la version de `main` du tableau par classe (b8985532), la régénération 7d96f6b2 n'avait pas les lignes VB6.

## 2026-12-10 (nuit, 101) — vannes rejouées après VB6 : densité relative par défaut

- **Unité.** `004-hydraulic/{vanne_generique,TA_valve,regulateur_dp,valve_3_voies,loi_des_noeuds}.rst`, `002-thermodynamic_cycles/pompe.rst`, 16 fiches de `interface/scenes`.
- **Fait.** La lib applique ρ₁/ρ₀ par défaut (ba38ee06) : `vanne_generique` était tombée au cran 2, les valeurs de `TA_valve` avaient bougé sous la tolérance du banc. Sorties, formules, tables de validation et conclusions refaites : ISA-75.01.01 exemple 1 p. 55-56 retrouvé sans réglage (459,8 kPa pour 460) ; l'ancien calcul reste décrit pour rouvrir une étude. 16 scènes à vannes rejouées, fiches et figures régénérées.
- **Erreurs anciennes corrigées dans les relevés de scènes.** Pompe : `q` était publié en m³/h, c'est la puissance à l'arbre en kW (5 pages). STAP : circuit non régulé à 83 % du débit de la pompe, pas 89 %. Vannes 2 voies : l'écart de débit vient de l'ouverture, pas de la perte de charge. Pompes : débit d'une pompe seule calculé (23,0 m³/h sur le réseau du montage parallèle, 12,0 sur celui du montage série) au lieu d'un 16,5 sans source. Titres `###` (Markdown) remplacés par de vrais titres, morceaux de listes coupés remis en place.
- **Banc.** `vanne_generique` 5 → 2 → 5 ; les autres sans recul. **Build.** 0 warning. État par classe : 0 verdict changé, lignes VB6 conservées.
- **Suivant.** F8 : `guide_audit_facture`, puis `appoint_electrique_spot`.

## 2026-12-10 (nuit, 102) — audit de facture : quatre factures réelles et les grilles de la CREG (F8)

- **Unité.** `010-achat-energie/guide_audit_facture.rst` (`Facture.EnergyBill`, `SONALGAZ_Elec`, `SONALGAZ_gaz`).
- **Fait.** `EnergyBill` était décrit sans code : section 10.3.7 exécutée, quatre factures réelles anonymes retrouvées au centime (HTA LU avril 2023, gaz T4 octobre 2025, Sonalgaz 42 février 2025, Sonalgaz gaz 11 mars 2025), coût marginal du gaz, dépassements, deux refus. Section 10.3.8 : 12 codes électricité et 4 codes gaz Sonalgaz identiques aux fiches de la CREG (décision D/22-15/CD), rangées en 300.51 ; la redevance fixe du tarif 41, en doute depuis septembre, est confirmée. Sortie tronquée de `df_utils` complétée. `contrat_electricite` : la HTA n'est plus « non confrontée ».
- **Défaut trouvé.** Taxe sur les produits énergétiques saisie à 0 : remplacée par 3 cDA/kWh en HTA (+392,47 DA). BUGS_LIB, demande `sprint/demande-loop-doc-fr-sonalgaz-taxe-nulle-2026-12-10.md`.
- **Non contrôlé.** Codes 31, 32 et 21T : certificat du site de la CREG expiré, fiche haute tension non servie par l'archive. TVA des ménages algériens : aucune source relue.
- **Banc.** 5 → 5. **Build.** 0 warning. État par classe : `EnergyBill` ❌ → ✅.
- **Suivant.** F8 : `appoint_electrique_spot`, puis `011-cee`.

## 2026-12-10 (nuit, 103) — appoint électrique : prix spot réels de 2025 et optimum indépendant (F8)

- **Unité.** `010-achat-energie/appoint_electrique_spot.rst` (`Facture.HybridHeatDispatch`).
- **Corrigé.** L'exemple appliquait la règle HTB (week-end entier en heures creuses) à un contrat HTA, et l'accise de 2025 (22,50) à une grille de juillet 2026 (26,58). Gain de l'exemple synthétique : 85 554 → 74 912 €/an. La page fournit `plages_hta`.
- **Ajouté.** Année réelle 2025 (Energy-Charts, téléchargée par le bloc) : 43 713 € de gain net. Série contrôlée sur le Bilan électrique 2025 de RTE : 61,1 €/MWh et 513 h négatives identiques, 1 797 h au-dessus de 100 €/MWh pour 1 807. Optimum retrouvé à l'euro par un programme linéaire, dans deux régimes d'heures creuses.
- **Défauts trouvés.** `classify_periods` ne sait pas exprimer la règle HTA ; accise par défaut du nœud 986 périmée. BUGS_LIB, demande `sprint/demande-loop-doc-fr-plages-hta-samedi-2026-12-10.md`.
- **Non contrôlé.** Revenus aFRR (prix synthétiques), installation réelle.
- **À savoir.** Le troisième bloc a besoin d'Internet : sans réseau, le banc fera reculer la page à tort.
- **Banc.** 5 → 5. **Build.** 0 warning. **Suivant.** F8 : `011-cee`, en commençant par `principe`.

## 2026-12-10 (nuit, 104) — CEE : montants industriels contrôlés, 91 fiches remises « en vigueur » (F8)

- **Unité.** `011-cee` : `principe`, `date_validite`, `industrie` ; corrections de tableaux dans les cinq secteurs et l'index.
- **Corrigé.** 91 des 214 fiches en vigueur étaient dites « abrogées » parce qu'elles ont une date de fin future (défaut de `tools/pages_cee.py`, corrigé). IND-UT-133 : l'exemple saisissait 30 au lieu de 0,30, volume 100 fois trop grand. IND-BA-114 : valeurs de zone inventées. Sorties de référence des cinq secteurs affichées en texte brut (ligne vide manquante). Six exemples sans sortie complétés.
- **Contrôlé.** 417 montants de 32 fiches industrielles contre la section 5 des fiches (copies ADEME) : aucun écart. Six dates de fin contre le texte : identiques.
- **Défauts trouvés.** Pas de borne sur les fractions (IND-UT-133, 138, 139) ; `UnboundLocalError` sur IND-UT-135. BUGS_LIB, demande `sprint/demande-loop-doc-fr-cee-bornes-2026-12-10.md`.
- **Non contrôlé.** Site du ministère en maintenance (503) : IND-UT-139 lue en A62.1, pas en A73-2. Article 4 (outre-mer) non relu.
- **Attention.** Relancer `tools/pages_cee.py` efface les ajouts manuels des pages.
- **Banc.** 7 pages à 5, sans recul. **Build.** 0 warning. **Suivant.** Même contrôle pour `tertiaire`, puis `residentiel`, `reseaux_transport`, `agriculture` (fiches sur calculateur-cee.ademe.fr/user/fiches/<secteur>).

## 2026-12-10 (nuit, 105) — CEE tertiaire : 1 598 montants contrôlés, colonne ECS de la GTB fausse (F8)

- **Unité.** `011-cee/tertiaire.rst` (54 fiches codées, `CEE.fiches_bat`).
- **Contrôlé.** 1 598 montants contre la section 5 des 54 fiches (copies ADEME, cinq fiches scannées lues sur l'image, BAT-TH-127 vA79.5 au JO du 30/12/2025). Sources fusionnées en 300.51.
- **Défaut trouvé.** 24 écarts, tous sur l'ECS de BAT-TH-116 : le code suit la rédaction d'août 2024, remplacée en novembre 2024 sous le même numéro. BUGS_LIB, demande `sprint/demande-loop-doc-fr-cee-gtb-ecs-2026-12-10.md`. La page donne la fonction corrigée `gtb`.
- **Corrigé.** Variante en double retirée ; section Pièges ajoutée ; valeurs inexistantes dans deux exemples (BAT-EQ-117 `option='standard'`, BAT-TH-142 `type_batiment='bureaux'`) ; cellules « ex. None » des quatre pages concernées.
- **Non contrôlé.** Éligibilité et anciennes versions.
- **Banc.** 5 → 5. **Build.** 0 warning. État par classe : 0 changement. **Suivant.** Même contrôle pour `residentiel`, puis `reseaux_transport` et `agriculture`. Comparer aussi les rédactions successives d'un même numéro de version.

## 2026-12-10 (nuit, 106) — CEE résidentiel : 1 287 montants contrôlés, aucun écart (F8)

- **Unité.** `011-cee/residentiel.rst` (56 fiches codées, `CEE.fiches_bar`).
- **Contrôlé.** 1 287 montants contre la section 5 des 56 fiches, toutes dans la version en vigueur au 28/09/2026 : 43 copies ADEME, 12 annexes d'arrêtés (INERIS), BAR-TH-135 (ATEE). Paliers pris aux bornes. Sources fusionnées en 300.51.
- **Corrigé.** Exemples faux : BAR-TH-122 (`'non'` lu comme oui, 434,7 → 652,0 MWh cumac), BAR-TH-130 (`cef` irréaliste), BAR-TH-141 (kW et BTU/h incohérents), BAR-TH-173 (classe inexistante), BAR-TH-174/175 (montraient la seconde étape). Variante en double au titre faux (« zone H1 » pour Marseille) retirée. Section Pièges ajoutée.
- **Défauts trouvés.** Texte accepté pour un booléen, taux en fraction, version A86.4 absente. BUGS_LIB, demande `sprint/demande-loop-doc-fr-cee-residentiel-2026-12-10.md`.
- **Non contrôlé.** Éligibilité, bonifications, anciennes versions.
- **Banc.** 5 → 5. **Build.** 0 warning. État par classe : 0 changement. **Suivant.** `reseaux_transport`, puis `agriculture`. Versions récentes : pages des arrêtés sur aida.ineris.fr.

## 2026-12-10 (nuit, 107) — CEE réseaux et transport : 1 542 montants contrôlés ; 27 fiches supprimées signalées (F8)

- **Unité.** `011-cee/reseaux_transport.rst` (47 fiches codées : 6 RES, 41 TRA).
- **Contrôlé.** 1 542 montants contre la section 5 des 47 fiches en vigueur au 28/09/2026 : 39 copies ADEME, 8 annexes d'arrêtés (INERIS). Aucun écart. Sources fusionnées en 300.51.
- **Découvert.** Arrêté du 26/10/2026 : 27 fiches supprimées le 29/10/2026, que la bibliothèque dit encore applicables. Signalé sur l'index et les cinq pages de secteur (54 cellules de date), liste et contrôle exécuté dans `date_validite`.
- **Corrigé.** Huit exemples irréalistes (TRA-EQ-111 : 938 137,7 → 107,0 MWh cumac ; TRA-EQ-101, 104, 108, 113, 118, 119, 132), arguments sans effet retirés, cellules de 20 fiches réécrites, variante en double retirée. Section Pièges ajoutée.
- **Défauts trouvés.** Masse en kg, concentration, `UnboundLocalError`. BUGS_LIB, demande `sprint/demande-loop-doc-fr-cee-suppressions-2026-12-10.md`.
- **Non contrôlé.** Éligibilité, bonifications, anciennes versions.
- **Banc.** 5 → 5 sur les six pages touchées. **Build.** 0 warning. État par classe : 0 changement. **Suivant.** `agriculture` (23 fiches), avec l'arrêté du 26/10/2026 qui révise AGRI-TH-108. Liste des PDF en vigueur : page INERIS de l'arrêté du 22/12/2014.

## 2026-12-10 (nuit, 108) — CEE agriculture : 93 montants contrôlés ; textes de l'automne 2026 intégrés au guide (F8)

- **Unité.** `011-cee/agriculture.rst` (25 fiches codées). Dernier secteur CEE.
- **Contrôlé.** 93 montants contre la section 5 des 25 fiches en vigueur au 28/09/2026 (23 copies ADEME, 2 annexes INERIS) : aucun écart. Sources fusionnées en 300.51.
- **Découvert.** AGRI-TH-108 : nouveau barème depuis le 29/10/2026, la bibliothèque rend 7 800 MWh cumac au lieu de 28 000 sur l'exemple. Section dédiée avec la fonction `pac_serre`. Chronologie INERIS parcourue : BAR-TH-168 et BAR-TH-159 supprimées aussi ; `date_validite` passe à 29 fiches avec les délais de déclaration.
- **Corrigé.** Valeurs admises de 14 fiches écrites en entier, arguments sans effet retirés (AGRI-TH-104, 108), variante en double retirée. Section Pièges ajoutée.
- **Non contrôlé.** Éligibilité, anciennes versions, bonifications (modifiées au 16/11/2026, signalé). `pac_serre` n'est comparée à aucun exemple publié.
- **Banc.** 5 → 5 sur les six pages touchées. **Build.** 0 warning. État par classe : 0 changement. **Suivant.** F8 : 013-simulation-temporelle, en commençant par `bache_niveau`.

## 2026-12-10 (nuit, 109) — `bache_niveau` : vidange exacte et Net1 d'EPANET sur 24 h (F8)

- **Unité.** `013-simulation-temporelle/bache_niveau.rst`.
- **Contrôlé.** Vidange par une vanne : 0,002 mm d'écart à la solution exacte (Heun, 60 s). Net1 d'EPANET (moteur de `wntr` 1.5.0), 24 h, pompe à seuils, pas de 60 s : 3 mm d'écart avant la première bascule, 44 mm au plus aux heures pleines ; bascules en retard de 1 et 2 min. Au pas de 300 s : 0,21 m. Le test de la bibliothèque s'arrêtait à 6 h sans régulation.
- **Corrigé.** Puissance de la pompe étiquetée en kg/s (0,507 kW) ; rendement lu sur la courbe et non dans `etais` ; seuils inversés : la bâche déborde et la simulation s'arrête, le guide disait qu'elle se vidait sans signal. Sorties rejouées (écarts de 1 mm), relevé de scène actualisé. Encadré de validation déplacé en fin de page.
- **Non contrôlé.** Valeurs de la scène et énergie de la pompe : aucune référence publiée.
- **Banc.** 5 → 5. **Build.** 0 warning. État par classe : 0 changement. **Suivant.** F8 : `ballon_stratifie_temps`.

## 2026-12-10 (nuit, 110) — `ballon_stratifie_temps` : puisage comparé à deux solutions exactes (F8)

- **Unité.** `013-simulation-temporelle/ballon_stratifie_temps.rst` ; encadré de `002-thermodynamic_cycles/ballon_stratifie.rst` mis en accord.
- **Contrôlé.** N couches égales en série, sans conduction : 0,023 K d'écart au plus à 20 couches. Piston avec conduction (Ogata et Banks, USGS PP 411-A, 1961, p. A-4, relu sur image, rangé en 200.12) : eau à plus de 45 °C sous-estimée de 7,6 % à 20 couches, 2,1 % à 100, 1,2 % à 200.
- **Corrigé.** Le guide conseillait « 20 couches ou plus » pour une autonomie : il conseille 100. Sur la journée type, 9 h servies au lieu de 8. Variante étendue à 100 couches.
- **Non contrôlé.** Mélange au piquage (non modélisé) ; aucune mesure sur un ballon réel (Kleinbach 1993 ne publie pas ses séries d'entrée).
- **Banc.** 5 → 5. **Build.** 0 warning. **Suivant.** F8 : `chambre_froide`.

## 2026-12-10 (nuit, 111) — `chambre_froide` : mise en froid ASHRAE et cycle exact (F8)

- **Unité.** `013-simulation-temporelle/chambre_froide.rst` ; encadré de `002-thermodynamic_cycles/refrigeration.rst` mis en accord.
- **Contrôlé.** ASHRAE Refrigeration 2018, ch. 13, p. 13.4-13.5 (relu) : 120,1 h pour 121,5 publiées (−1,2 %). Cycle tout-ou-rien exact : temps de marche juste, démarrages −19 % au pas de 30 s, −3 % à 5 s.
- **Corrigé.** L'ancien encadré annonçait un bilan d'humidité et une comparaison à BuildingRC qui n'existent pas. Durée de cycle (4,9 min réelles, 6 min simulées), instant d'atteinte de −40 °C décalé d'un pas (49 min). Pièges ajoutés : pas trop grand, apports supérieurs à la puissance, seuils inversés en Python.
- **Non contrôlé.** Humidité, givre, puissance variable du groupe (non modélisés) ; aucun relevé réel.
- **Banc.** 5 → 5. **Build.** 0 warning. **Suivant.** F8 : `coup_de_belier`.

## 2026-12-10 (nuit, 112) — `coup_de_belier` : l'exemple de Frelin rejoué par une scène (F8)

- **Unité.** `013-simulation-temporelle/coup_de_belier.rst`.
- **Contrôlé.** Toute la chaîne de l'IHM (scène, permanent, conversion, fermeture) sur Frelin, BM 4 176, tableau 7 p. 25 : 0,20 m au plus sans frottement, 5,31 m avec le frottement que la scène garde toujours. La page liée ne contrôlait que le module.
- **Corrigé.** Ancien encadré : Allievi, Joukowsky, Wylie & Streeter cités sans comparaison. Hausse de 5 m à l'amont : 3 m de pompe et 2 m d'onde, pas la pompe seule. Joukowsky n'est pas une borne haute stricte (305,7 m pour 301,7). Deux sorties actualisées. Fonction `conduite_gravitaire` ajoutée.
- **Non contrôlé.** Frottement transitoire, réseaux avec pompe, cavitation. PDF de Frelin non retrouvé : valeurs de la transcription du test.
- **Banc.** 5 → 5. **Build.** 0 warning. **Suivant.** F8 : `regulation_pid`.

## 2026-12-10 (nuit, 113) — `regulation_pid` : trois procédés publiés par Skogestad, règle de réglage ajoutée (F8)

- **Unité.** `013-simulation-temporelle/regulation_pid.rst`.
- **Contrôlé.** Skogestad 2003, tableau 3 p. 298 (cas 1, 2, 5), relu sur image : 12 valeurs (IAE, TV) à 1,0 % près. Marge de gain publiée 3,14 encadrée (stable à ×3,0, instable à ×3,3). Le PID était classé « bloqué, aucun ouvrage détenu » : demande de reclassement à la loop lib.
- **Ajouté.** Méthode de réglage (`reglage_pi`, éq. 29-30) et pas conseillé : un dixième du retard.
- **Corrigé.** Ancien encadré : Åström & Hägglund et Ziegler-Nichols cités sans comparaison. PID adaptatif : mode `online` (défaut) oublié ; phrase « 8 fois trop nerveux au gain bas » fausse et inversée. Une sortie actualisée.
- **Non contrôlé.** Action dérivée, butées, anti-emballement, scène de débit.
- **Banc.** 5 → 5. **Build.** 0 warning. **Suivant.** F8 : `series_chronologiques`.

## 2026-12-10 (nuit, 114) — `series_chronologiques` : changement de pas documenté, trois pièges trouvés (F8)

- **Unité.** `013-simulation-temporelle/series_chronologiques.rst`.
- **Ajouté.** `resample`, absent de la page : exemple, choix de la méthode par besoin, section Pièges.
- **Contrôlé.** Calcul à la main : énergie, moyenne et heures de marche sur pas irrégulier, total annuel par mois : aucun écart avec les méthodes pondérées.
- **Défauts signalés.** Heure d'hiver supprimée sans message, prix et débits additionnés par défaut, décalages horaires mêlés refusés par pandas.
- **Corrigé.** Ancien encadré sans comparaison ; erreur sur le rendement PCI/PCS (sous-estimation, pas surestimation) ; explication non vérifiée de la scène PV non convergée retirée.
- **Non contrôlé.** Les trois scènes ; aucune source publiée (additions).
- **Banc.** 5 → 5. **Build.** 0 warning. **Suivant.** F8 : `signaux_operations`.

## 2026-12-10 (nuit, 115) — `signaux_operations` : virgule décimale perdue, pas de temps trop long (F8)

- **Unité.** `013-simulation-temporelle/signaux_operations.rst`.
- **Contrôlé.** Calcul à la main : moyenne du créneau, volume de la rampe, bilan de Add : aucun écart si le pas est assez court. Créneau +11 % à 1 800 s et +33 % à 3 600 s pour une période d'une heure.
- **Défauts signalés.** Saisie « 7,5 » lue 0 (1 en simulation) sans message ; Substract et Mélangeur acceptent deux fluides différents.
- **Corrigé.** La page disait que toutes les opérations refusent deux fluides différents : faux pour Substract. Ancien encadré sans comparaison remplacé.
- **Non contrôlé.** Afficheurs et liaisons de signal ; aucune source publiée.
- **Banc.** 5 → 5. **Build.** 0 warning. **Suivant.** F8 : `simulation_temporelle`.

## 2026-12-10 (nuit, 116) — `simulation_temporelle` : régime final et bilan d'eau contrôlés (F8)

- **Unité.** `013-simulation-temporelle/simulation_temporelle.rst`.
- **Contrôlé.** Scène PID : 9,0000 m³/h après 120 s aux deux pas ; perte de charge de la vanne refaite à la main. Scène de remplissage : bilan d'eau sur 6 h à moins de 1 L (`euler`), 5 L (`heun`, 60 s), 21 L (`heun`, 300 s).
- **Piège ajouté.** Pompe à deux niveaux : niveau après 6 h 1,98 m au pas de 300 s, 2,23 m à 30 s ; 61,9 à 62,0 Wh/m³ dans tous les cas.
- **Corrigé.** Sortie de la vanne rejouée (Kv 5,355 → 5,353) ; ancien encadré sans comparaison remplacé.
- **Défaut de la bibliothèque.** Aucun. **Non contrôlé.** Fenêtres et export de l'IHM ; pas de cas publié pour ces scènes (renvoi à `bache_niveau` et `regulation_pid`).
- **Banc.** 5 → 5. **Build.** 0 warning. **Suivant.** F8 : les quatre pages qui gardent le titre « l'exemple publié » (`004-hydraulic/vanne_boule`, `vanne_isolement`, `vanne_papillon`, `vanne_soupape`), puis `ng_boiler_efficiency`.

## 2026-12-10 (nuit, 117) — `batteries` : six exemples publiés rejoués, deux défauts signalés (F8)

- **Unité.** `003-ahu_modules/batteries.rst` ; titre de l'encadré corrigé sur `vanne_boule`, `vanne_isolement`, `vanne_papillon`, `vanne_soupape` (leur tableau contre Crane existait déjà).
- **Contrôlé.** Six batteries contre ASHRAE 2021 (ch. 1 ex. 2-3), ASHRAE 2008 (ch. 22 ex. 1-3) et Çengel 2015 (ex. 11-6) : 1,1 % d'écart au plus, avec les options conseillées de `HeatingCoilNUT`.
- **Corrigé.** La page disait qu'aucun exemple publié n'était rejoué : faux. Exemple `HeatingCoilNUT` refait avec les bonnes options (21,7 → 27,1 kW). Formule de `Eff` de `CoolingCoil_Tc`. `To_target` ne limite pas la sortie.
- **Défauts signalés.** `CoolingCoil` ajoute de l'eau à un air plus sec que `w_target` ; défauts de `HeatingCoilNUT`.
- **Banc.** 5 → 5. **Build.** 0 warning. **Suivant.** F8 : `composant_recuperateur_roue`, dernière page sans chiffre de contrôle, puis F7.

## 2026-12-10 (nuit, 118) — `composant_recuperateur_roue` : ASHRAE 2008 rejoué, efficacité écrasée (F8)

- **Unité.** `003-ahu_modules/composant_recuperateur_roue.rst` ; deux retouches sur `composant_recuperateur_plaques.rst`.
- **Contrôlé.** ASHRAE 2008 ch. 25 ex. 1 : 29,5 °C des deux côtés, chaleur sensible +1 %. Latent −14,6 kW pour −10,9 : le livre lit 8,8 g/kg au lieu de 9,3.
- **Corrigé.** La page disait qu'aucun exemple publié n'était rejoué : faux. Scène : la roue humidifie l'air neuf, la page n'en disait rien. Plaques : 14,43 °C à 80 %, pas 16,6.
- **Défauts signalés.** `T_efficiency` écrasée d'un calcul à l'autre (roue et plaques) ; air rejeté à plus de 100 % HR.
- **Banc.** 5 → 5. **Build.** 0 warning. **Suivant.** F8 n'a plus de page sans chiffre de contrôle, hors 006-pinch (verrouillé) et pages sans objet. F7 : classe suivante, `DoublePipe`.

## 2026-12-10 (nuit, 119) — `DoublePipe` : nouvelle page `echangeur_double_tube` (F7)

- **Unité.** `002-thermodynamic_cycles/echangeur_double_tube.rst` (nouvelle) ; liens dans `index`, `echangeurs`, `api`.
- **Contenu.** Exemple eau / eau couplé à `TwoStreamSteadyHEX`, variante (longueur, encrassement, côtés inversés, longueur pour 45 °C), trois refus, pièges.
- **Contrôlé.** Çengel 2015 ex. 11-1 (global −2,2 %, côté eau +13 % : autre formule) et 11-2 (0,1 %), pages relues ; VDI 2010 G2 § 7 cas a (moins de 0,1 %).
- **Corrigé.** `echangeurs` et `api` disaient que la calandre est le seul modèle à `UA` calculé.
- **Non contrôlé.** Pertes de charge, échangeur complet ; écart de 5 % interne au VDI en turbulent annulaire. **Défaut de la bibliothèque.** Aucun nouveau.
- **Banc.** Nouvelle page au cran 5. **Build.** 0 warning. **Suivant.** F7 : `part_load.GroupeFroidChargePartielle`.

## 2026-12-10 (nuit, 120) — `GroupeFroidChargePartielle` : nouvelle page (F7)

- **Unité.** `002-thermodynamic_cycles/groupe_froid_charge_partielle.rst` (nouvelle) ; liens dans `index` et `chiller`.
- **Contenu.** Groupe à vis de 1 000 kW, saison avec un gros groupe ou deux petits (−12 %), refus et avertissements, pièges.
- **Contrôlé.** ASHRAE 2024 ch. 43 fig. 13 p. 43.15 (figure relue, valeurs du test de la bibliothèque) : 0,5 point au plus sur 14 points ; −3,3 points sous la plage.
- **Corrigé.** `chiller`, Gordon & Ng : « la température pèse plus que la charge » ne découlait pas des chiffres ; remplacé par 2 % par kelvin et +38 % de 30 à 47,6 kW.
- **Défaut de la bibliothèque.** Froid rendu supérieur à la capacité (BUGS_LIB, demande déposée).
- **Banc.** Nouvelle page au cran 5. **Build.** 0 warning. **Suivant.** F7 : `avant_projet.Batiment`.

## 2026-12-10 (nuit, 121) — `avant_projet.Batiment` : nouvelle page (F7)

- **Unité.** `003-batiment/avant_projet.rst` (nouvelle) ; lien dans `003-batiment/index`.
- **Contenu.** Maison de 100 m² avec météo fabriquée (copiable sans fichier), six variantes, sensibilité à l'échange extérieur, cinq refus, pièges. Lecture d'un EPW essayée à part (Vienne).
- **Contrôlé.** Bilan à la main à −5 °C : 2 346 W des deux côtés. BESTEST 600 et 900 rejoués par la saisie : 8 grandeurs sur 8 dans les fourchettes (fourchettes des tests de la bibliothèque, rapport non détenu).
- **Défaut de la bibliothèque.** Aucun.
- **Banc.** Nouvelle page au cran 5. **Build.** 0 warning. **Suivant.** F7 : `EnergyBill.Object`.

## 2026-12-10 (nuit, 122) — Condenseur et évaporateur à tubes segmentés : nouvelle page (F7)

- **Unité.** `002-thermodynamic_cycles/echangeur_tubes_segmentes.rst` (nouvelle, deux classes) ; liens dans `index`, `echangeurs`, `chiller`.
- **Écarté.** `EnergyBill.Object` était déjà documenté ; liste F7 refaite avec l'outil F6.
- **Contrôlé.** Cavallini 2006 fig. 11 p. 36 (figure relue, valeurs du test ; courbe de calcul des auteurs) : 1 % au plus sur 4 points. Évaporateur réintégré avec scipy : 4 284,1 W pour 4 284,2.
- **Défaut de la bibliothèque.** Flux calculé avec l'ancien nombre de cellules quand le maillage est doublé (BUGS_LIB, demande déposée).
- **Non contrôlé.** Aucun essai d'échangeur complet ; pertes de charge et assèchement absents du modèle.
- **Banc.** Nouvelle page au cran 5. **Build.** 0 warning. **Suivant.** F7 : pompes de réseau (`ConstantPower`, `Piecewise`, `PowerCurve`).

## 2026-12-10 (nuit, 123) — Courbes de pompe dans un réseau : nouvelle page (F7)

- **Unité.** `004-hydraulic/pompe_reseau.rst` (nouvelle, trois classes plus `PumpElement`) ; liens dans `index` et `resolution_circuit`.
- **Contenu.** Choix de la courbe selon les données disponibles, même pompe décrite de cinq façons, vitesse réduite, deux pompes, refus, pièges.
- **Contrôlé.** EPANET 2.2 exécuté par `wntr` 1.5.0 : 0,00 % pour les trois courbes, 0,09 % pour la puissance constante.
- **Piège mesuré.** `PumpElement` sur 9 points de catalogue : 51,3 m à 45 m³/h, contre 3,2 m par morceaux.
- **Défaut de la bibliothèque.** Aucun nouveau.
- **Banc.** Nouvelle page au cran 5. **Build.** 0 warning. **Suivant.** F7 : `network.ControlledValveElement`, `EmitterElement`, `PressureBreakerElement`.

## 2026-12-10 (nuit, 124) — Vannes automatiques, buses et fuites d'un réseau : nouvelle page (F7)

- **Unité.** `004-hydraulic/vannes_regulation_reseau.rst` (nouvelle, quatre classes) ; liens dans `index` et `resolution_circuit`.
- **Contenu.** Rampe de lavage avec réducteur, autres organes, réducteur hors de sa plage, fuite, refus, pièges (pressions absolues).
- **Contrôlé.** EPANET 2.2 exécuté par `wntr` 1.5.0 : six montages, 0,02 % au plus sur les débits, 1 cm sur les charges.
- **Défaut de la bibliothèque.** Courbe de perte décroissante ou négative acceptée (mineur, BUGS_LIB, demande déposée).
- **Banc.** Nouvelle page au cran 5. **Build.** 0 warning. **Suivant.** F7 : `PlateVDI.PlateGeometry`.

## 2026-12-10 (nuit, 125) — Échangeur à plaques à chevrons : nouvelle page (F7)

- **Unité.** `002-thermodynamic_cycles/echangeur_plaques.rst` (nouvelle) ; liens dans `index`, `echangeurs` et `api`.
- **Contenu.** Eau 80 °C contre eau 50 °C, effet de l'angle, du nombre de plaques et de l'encrassement, refus, pièges (définition de l'angle, inverse entre VDI et Kakaç).
- **Contrôlé.** VDI Heat Atlas 2010, N6 § 5 p. 1520 : retrouvé. Kakaç 2020, exemple 11.1 p. 411-415, autres formules : k −12,3 %, pertes −2,3 et −8,1 %.
- **Défaut de la bibliothèque.** Amplitude négative, épaisseur négative et cotes en mm acceptées (BUGS_LIB, demande déposée).
- **Banc.** Nouvelle page au cran 5. **Build.** 0 warning. **Suivant.** F7 : `TransientNetwork.ReseauTransitoire`.

## 2026-12-10 (nuit, 126) — Réseau thermique transitoire : nouvelle page (F7)

- **Unité.** `001-heat_transfer/reseau_transitoire.rst` (nouvelle) ; liens dans `index` et `reseau_thermique`.
- **Contenu.** Chambre froide en panne (temps avant 8 °C), six variantes, refus, pièges (changement d'état, nœud unique, sens des constantes de temps).
- **Contrôlé.** Çengel & Ghajar 2015, ex. 4-1 p. 242-243 et 4-4 p. 257-259, relus : +0,2 %, +0,5 K, −2,2 K contre une lecture d'abaque. Chambre froide contre la solution exacte du réseau : +0,03 K à 24 h.
- **Défaut de la bibliothèque.** `fraction_tau` négatif ou trop grand accepté (BUGS_LIB, demande déposée).
- **Banc.** Nouvelle page au cran 5. **Build.** 0 warning. **Suivant.** F7 : `CondensationCalandre.CondensationCalandreDesign`.

## 2026-12-10 (nuit, 127) — Condenseur à calandre : nouvelle page (F7)

- **Unité.** `002-thermodynamic_cycles/condenseur_calandre.rst` (nouvelle) ; liens dans `index`, `echangeurs`, `echangeur_calandre`. Corrigé dans `echangeur_calandre` : « le seul modèle où UA n'est pas une entrée » était faux.
- **Contenu.** R-134a à 45 °C contre eau à 30 °C, `UA` disponible contre `UA` nécessaire, variantes, refus, pièges.
- **Contrôlé.** Kakaç 2020, ex. 8.1 et 8.3 p. 266-273 : 1 232 à 1 490 W/m².K publiés, 1 409 au débit que le faisceau condense. Accord sur un seul cas, hors du domaine d'origine des formules : dit dans la page.
- **Défauts de la bibliothèque.** Encrassement ignoré, formules de tube en calandre, puissance sans lien avec la surface (BUGS_LIB, demande déposée).
- **Banc.** Nouvelle page au cran 5. **Build.** 0 warning. **Suivant.** F7 : `network.HeatExchangeElement`.

## 2026-12-10 (nuit, 128) — Températures et puissances d'un réseau : nouvelle page (F7)

- **Unité.** `004-hydraulic/temperatures_reseau.rst` (nouvelle) : `HeatExchangeElement`, `propagate_enthalpy`, `propagate_enthalpy_with_losses`, absents du guide jusqu'ici ; liens dans `index` et `resolution_circuit`.
- **Contenu.** Deux circuits de chauffage, bypass ouvert, départ plus froid, calorifuge, refus, pièges (puissance imposée, kelvins).
- **Contrôlé.** Çengel & Ghajar 2015, ex. 8-1 p. 484-485, relu : 115,0 °C pour 115 ; mélange refait à la main : 63,5 °C.
- **Défaut de la bibliothèque.** Aucun. Constat : le bilan automatique n'existe que dans l'interface ; la page fournit une fonction `bilan`.
- **Banc.** Nouvelle page au cran 5. **Build.** 0 warning. **Suivant.** F7 : `ThermalNetwork.ExteriorSurfaceConvection` et `ConvectionDOE2`.

## 2026-12-10 (nuit, 129) — Vent sur une paroi extérieure : nouvelle page (F7)

- **Unité.** `001-heat_transfer/convection_vent.rst` (nouvelle) : `ExteriorSurfaceConvection` et `ConvectionDOE2` ; liens dans `index` et `reseau_thermique`.
- **Contenu.** Tôle nue contre bardage isolé, site, exposition, année complète avec `BuildingRC`, refus, pièges.
- **Contrôlé.** Mirsadeghi et al. 2013, éq. 30 et table 9 p. 141 (essais MoWiTT) : modèle +13 à +22 %. EnergyPlus 26.2 table 3.9 p. 103 relue. Réserve de l'article sur la rugosité (p. 143) citée.
- **Défaut de la bibliothèque.** Fraction de pluie surpondérée (BUGS_LIB, demande déposée).
- **Banc.** Nouvelle page au cran 5. **Build.** 0 warning. **Suivant.** F7 : `enveloppe.ParoiOrientee` / `MasseInterne`.

## 2026-12-10 (nuit, 130) — Bâtiment décrit paroi par paroi : nouvelle page (F7)

- **Unité.** `003-batiment/enveloppe_orientee.rst` (nouvelle) : `ParoiOrientee`, `MasseInterne`, `Fenetre` orientée ; liens dans `index` et `avant_projet`.
- **Contenu.** Atelier en bardage, orientation du vitrage, couleur du toit, murs lourds, six refus, pièges.
- **Contrôlé.** ASHRAE Fundamentals 2021 p. 18.48-18.49 relu : 66,0 °C retrouvé. BESTEST 620 et 920 rejoués : huit résultats dans les fourchettes (transcrites dans les tests, rapport non détenu). `MasseInterne` non couverte par ces cas.
- **Défaut de la bibliothèque.** Aucun.
- **Banc.** Nouvelle page au cran 5. **Build.** 0 warning. **Suivant.** F7 : `NH3LiNO3Pair` (liste F6 relue, trois sujets restants).

## 2026-12-10 (nuit, 131) — Froid négatif par absorption : nouvelle page (F7)

- **Unité.** `002-thermodynamic_cycles/absorption_froid_negatif.rst` (nouvelle) : `NH3LiNO3Pair`, option Infante Ferreira 1984 ; `froid_absorption` corrigée (l'option quantitative n'y figurait pas) ; `index`.
- **Contenu.** 100 kW à −10 °C, température de source, source minimale LiNO3 contre eau, refus, cristallisation.
- **Contrôlé.** Sun 1998, tables 4-5 p. 362-363 : titres à 0,06 point, circulation −0,5 %, COP 0,614 pour 0,6247 (deux erreurs publiées se compensent). Infante Ferreira 1984 p. 231 : optimums 98 et 126 °C pour 90 et 115.
- **Défauts de la bibliothèque.** Vapeur saturée au générateur (COP +15 %), débit de vapeur négatif accepté, couple par défaut non quantitatif (BUGS_LIB, demande déposée).
- **Banc.** Nouvelle page au cran 5. **Build.** 0 warning. **Suivant.** F7 : `TwoStreamPinchBalanceHEX`.

## 2026-12-10 (nuit, 132) — Chaleur récupérable avec changement d'état : nouvelle page (F7)

- **Unité.** `002-thermodynamic_cycles/echangeur_pincement.rst` (nouvelle) : `TwoStreamPinchBalanceHEX` ; renvoi dans `echangeurs`, `index`.
- **Contenu.** Eau chaude sur gaz chauds d'ammoniac, débit d'eau, vapeur sur fumées, refus, pièges.
- **Contrôlé.** Çengel 2015 ex. 11-3 p. 667-668 : surface −0,3 %. Pincement interne recalculé à la main : +0,3 % à 100 points, +0,02 % à 400 ; vapeur sur fumées +0,1 %.
- **Défauts de la bibliothèque.** Point de rosée non échantillonné, `U` négatif accepté, modèle voisin muet en condensation (BUGS_LIB, demande déposée).
- **Banc.** Nouvelle page au cran 5. **Build.** 0 warning. **Suivant.** F7 : `dynamics.FirstOrderLag` / `PlugFlowDelay`.

## 2026-12-10 (nuit, 133) — Retards d'un réseau et d'une sonde : nouvelle page (F7)

- **Unité.** `013-simulation-temporelle/retards_mesure.rst` (nouvelle) : `FirstOrderLag`, `PlugFlowDelay` ; liens dans `index` et `regulation_pid`.
- **Contenu.** Échelon de température au bout de 200 m de tuyau, débit variable, compteur d'énergie sur puisages courts, refus, pièges.
- **Contrôlé.** ASHRAE Fundamentals 2021 p. 7.2 relu : 63,2 % retrouvé. À la main : arrivée à débit variable 441,9 s pour 442, énergie comptée à 1,3 point près (pas de 1 s).
- **Défaut de la bibliothèque.** Entrées négatives ou manquantes non contrôlées (BUGS_LIB, demande déposée).
- **Banc.** Nouvelle page au cran 5. **Build.** 0 warning. **Suivant.** F7 : liste F6 épuisée, vérifier puis clore F7 et F8 ; ensuite premier item ouvert (C1).

## 2026-12-10 (nuit, 134) — Le parcours de lecture mène à la bonne page (C1), F7 clos

- **Unité.** `index.rst`, `usage.rst` et les sept pages `usage/`.
- **Fait.** Vingt questions courantes dans `usage.rst`, chacune avec un lien direct. Sections complétées : échangeurs, chaudières, solveur de réseau, électricité, bâtiment, simulation temporelle.
- **Corrigé.** La page Financement annonçait 33 fiches CEE et « aucune fiche résidentielle ou tertiaire » : `list_fiches()` en renvoie 214, dont 29 supprimées à l'automne 2026.
- **Mesuré.** Pages de chapitre citées par le parcours : 112 sur 150, pour 45 avant. Une seule page de chapitre à plus de deux clics de l'accueil (`003-ahu_modules/nomenclature`).
- **F7** clos. **F8** reste ouvert : PV, électricité et exemples TURPE n'ont pas d'encadré de validation.
- **Banc.** `section-6-autres` maintenue au cran 5, aucun recul. **Build.** 0 warning. **Suivant.** C2 (`quickstart.rst`), puis F8 sur `012-electrical`.

## 2026-12-10 (nuit, 135) — Prise en main complétée et jouée sur le paquet publié (C2)

- **Unité.** `quickstart.rst` ; renvois dans `gui_tools`, `groupe_froid_charge_partielle` et `chiller` ; défaut de `eta_is` corrigé dans `compressor` (0,75, la page disait 0,8).
- **Fait.** Section « Relier deux composants » : source puis compresseur, condensation à 40 et 50 °C, +36 % d'électricité. Version, nombre d'éléments (185) et de schémas (117) remesurés.
- **Contrôlé.** Les 5 blocs donnent le même résultat sur le paquet PyPI `202612090014` et sur les sources.
- **Défaut de la bibliothèque, prioritaire.** L'interface ne démarre dans aucune version publiée du 03/12 au 09/12 : dossier `ChillerPerf` absent du paquet (BUGS_LIB, demande déposée).
- **Banc.** `quickstart` et `compressor` maintenus au cran 5. **Build.** 0 warning. **Suivant.** F8 sur `012-electrical`, puis D1 (`gui_tools`).

## 2026-12-10 (matin, 136) — Modèles électriques validés (F8), panne du paquet PyPI levée

- **Unité.** `012-electrical/index.rst` : deux encadrés de validation exécutés, piège de la charge moyenne.
- **Contrôlé, moteur.** Hofmann, Schlabbach & Just 2012 p. 119 : 263,7 kvar pour 264, 617,3 A pour 618.
- **Contrôlé, transformateur.** Sumper & Baggini 2012, table 3.6 p. 36 relue sur l'image : six appareils, rendements et pertes annuelles exacts à l'arrondi (charge annuelle déduite du premier). Réactif, Hofmann p. 119-120 : +2,9 et +3,8 %, car le modèle prend toute la tension de court-circuit.
- **Piège exécuté.** 600 kVA la moitié de l'année : 26 192 kWh perdus, contre 17 914 avec la charge moyenne.
- **PyPI.** `202612100002` téléchargé et essayé : l'interface se charge. Avertissements retirés de `chiller`, `groupe_froid_charge_partielle` et `gui_tools` ; conseil de mise à jour dans `quickstart`.
- **Banc.** Pages touchées maintenues au cran 5. **Build.** 0 warning. **État par classe.** `MotorPFCompensation` et `TransformerEnergyBalance` complètes. **Suivant.** Rejouer `grille_plaque` (VB7), puis F8 sur le photovoltaïque.

## 2026-12-10 (matin, 137) — Grilles rejouées après VB7, catalogue des nœuds à jour

- **Unité.** `004-hydraulic/grille_plaque.rst` ; `interface/noeuds.rst` régénérée ; `012-electrical/index.rst` corrigée.
- **Grilles.** Le défaut suit maintenant Idel'chik. Nouveau : diamètre du fil `d_wire`. Tamis DN 100, 30 m³/h, 60 % ouvert : 542 Pa sans le fil, 598 à 0,1 mm, 893 à 0,02 mm.
- **Contrôlé.** Idel'chik 2008, diagramme 8.6 p. 598 relu : sept porosités à 1 % près, quatre Reynolds de fil exacts. Équation 8.3 p. 577 relue : deux règles différentes pour la soie, dit dans les pièges.
- **Nœuds.** Le catalogue datait du 09/11 : 134 nœuds, 185 aujourd'hui. Outil corrigé : paquet `Building`, page principale de dix nœuds.
- **Corrigé.** La page électrique niait l'existence des nœuds « Compensation d'un moteur » et « Pertes de transformateur ».
- **Banc.** Pages maintenues au cran 5. **Build.** 0 warning. **Suivant.** F8 sur le photovoltaïque (`009-pv-solaire/index`).

## 2026-12-10 (matin, 138) — Photovoltaïque : contrôlé contre Kalogirou et PVGIS

- **Unité.** `009-pv-solaire/index.rst` (F8).
- **Ouvrage.** Kalogirou 2014, exemples 2.7 p. 69, 9.3 p. 497 et 9.9 p. 522 relus : angle d'incidence à 0,01°, tension, batterie, onduleur et bilan au nœud exacts à l'arrondi.
- **Production annuelle.** Calculateur PVGIS 5.3, sans pertes : Lille, Lyon, Marseille, quatre inclinaisons. Écart sur le courant continu de −3,0 à +1,1 %.
- **Corrigé.** La météo construite de la page n'a que 20 % de diffus (43 % dans l'année PVGIS de Lyon). Elle surestime le productible de 9 % et double l'effet de l'orientation : passer de 20 à 35° rapporte 2,9 %, pas 7,7. Table des deux météos ajoutée, conclusions réécrites.
- **Non contrôlé.** Rendement de l'onduleur CEC, orientations hors sud, `Utilisation`, `Reseau`, centrale mesurée.
- **Banc.** Cran 5, 16 blocs. **Build.** 0 warning. **Suivant.** F8 sur les exemples TURPE et `grilles_turpe`.

## 2026-12-10 (matin, 138 bis) — Saisie à virgule corrigée dans la bibliothèque

- **Unité.** `013-simulation-temporelle/signaux_operations.rst`, reprise après VB29 (lib `386961fc`, version 202612100003).
- **Fait.** « 7,5 » vaut 7,5, texte illisible et fluides différents refusés : pièges et contrôle réécrits. Réserve ajoutée : dans une liste (courbe de pompe), la virgule sépare les valeurs (VB44 ouvert).
- **Banc.** Tombée au cran 1 avec la correction, revenue au cran 5. **Build.** 0 warning. **Suivant.** F8 sur les exemples TURPE.

## 2026-12-10 (matin, 139) — TURPE : exemples refaits à la main, grille en vigueur vérifiée

- **Unité.** Les sept pages `010-achat-energie/exemples/` et `grilles_turpe` (F8).
- **Exemples.** Six acheminements recalculés avec les coefficients relus dans les délibérations CRE n° 2025-08 et n° 2024-122 : écart d'un centime au plus. Cinq puissances différentes et dépassement HTA compris.
- **Grilles.** 96 coefficients au 01/08/2026 recopiés de la brochure Enedis : aucun écart sur les onze versions.
- **Corrigé.** Quatre pièges périmés (grilles TURPE 7 dites absentes en CU4, CU_pm et LU_pm ; découpage BT > 36 kVA dit refusé). Sorties et figures de `exemple_bt_p36_cu` et `exemple_hta_lu_pm` rafraîchies (0,4 à 0,6 EUR).
- **Défaut relevé.** Puissances souscrites décroissantes acceptées sans message : demande envoyée à la loop de la bibliothèque.
- **Non contrôlé.** Grilles d'avant novembre 2024, taux de CTA.
- **Banc.** Huit pages au cran 5. **Build.** 0 warning. **Suivant.** D1 (`gui_tools`, nœud `TAValveOptim` sans page).

## 2026-12-10 (matin, 140) — Équilibrer un réseau entier : nouvelle page

- **Unité.** `004-hydraulic/equilibrage_reseau.rst` (nœud `TAValveOptim`, dernier modèle de calcul de la palette sans page).
- **Fait.** Trois circuits réglés, variante vanne principale / vitesse variable (21 % de moins à l'arbre), pompe insuffisante, cas refusés, usage dans l'interface. Renvois depuis `TA_valve`, `resolution_circuit` et l'index.
- **Contrôle.** Petitjean, TA Hydronics Manual n° 2 (2000) : figures 3.5 p. 13 et 5.7 p. 25 retrouvées sans écart (neuf vannes de circuit, vanne principale, 25 % de pompage) ; STAD 32 p. 48 : 3,42 tours pour 3,45.
- **Non contrôlé.** Recherche de vitesse, partage du manque de pression, cible en écart de température.
- **Défaut relevé.** Arrondi de la vanne principale : demande écrite pour la loop de la bibliothèque.
- **Source rangée.** Manuel de Petitjean, bibliothèque, dossier 300.11.
- **Banc.** Cran 5, 6 blocs. **Build.** 0 warning. **Suivant.** D1 : pièges de l'interface dans `gui_tools`.

## 2026-12-10 (matin, 141) — Interface : page réécrite pour l'utilisateur

- **Unité.** `gui_tools.rst` (D1, clos) ; nouvelle page `interface/creer_un_noeud.rst` pour la partie développeur, déplacée.
- **Fait.** Premier calcul pas à pas avec résultat, sens de chaque statut, nœud Bouclage, sept essais exécutés sur le cycle livré. Noms périmés corrigés (« Réchauffeur » = `Heater_Cooler`, « Output » = `Sortie`). `interface/scenes` et `signaux_operations` (VB44) remis à jour.
- **Mesuré.** 117 scènes simulées : 19 vérifiées par le solveur nodal, 85 stables sans contrôle physique, 10 non mesurées, 3 en échec.
- **Défauts relevés.** Quatre, dont deux expliquent les trois échecs : demande écrite.
- **Banc.** `gui_tools` du cran 0 au cran 5. **Build.** 0 warning. **Suivant.** D2 : figures de scènes réelles.

## 2026-12-10 (matin, 142) — Schémas de scène lisibles, posés dans les pages de modèles

- **Unité.** D2, D3 et F5 (clos), G4 (en cours).
- **Fait.** Les schémas des 117 pages de scène étaient muets : aucun nom sous les symboles, notes noires sur fond sombre, grand blanc dû au trait de coupe de l'éditeur. Ils portent maintenant le nom de chaque nœud, celui du tableau de la page. Huit schémas ajoutés : sonde géothermique, capteur solaire, tour de refroidissement, chaudière électrique, refroidisseur évaporatif, CTA recyclage et récupération, capteur d'air.
- **Valeurs changées.** La régénération reprend des corrections déjà livrées de la bibliothèque, dont les constantes de l'air humide (`52a74ab0`, débits d'air sec +0,2 %). Air neuf, ASHRAE 2021 ex. 2 et 3 : l'écart passe de −0,21 % à 0,00 %. Humidification vapeur, ex. 5 : de +0,80 % à +1,07 %, dans la tolérance du test.
- **Écartés.** `avant_projet` (la scène n'emploie pas ce mode) et `groupe_froid_charge_partielle` (deux symboles isolés). Les images de `bache_niveau`, `ballon_stratifie_temps` et `regulation_pid` sont inchangées : réexportée, celle du PID est moins lisible.
- **Banc.** 146 personnalisables, aucun recul ; 15 verdicts changés dans l'état par classe. **Build.** 0 warning. **Suivant.** Rejouer les sorties des pages 003-ahu depuis `52a74ab0`, puis E4 à E6.

## 2026-12-10 (matin, 143) — Valeurs recopiées : sont-elles encore vraies ?

- **Unité.** Chapitre 003-ahu après la correction de l'air humide (`52a74ab0`) ; relevés de scène de tout le guide (F4, en cours) ; E4 à E6 clos, déjà documentés.
- **Fait.** Exemples Python des pages CTA réexécutés : tous à jour. Roue de récupération : puissance relevée dans la scène corrigée, −13,296 kW au lieu de −13,268.
- **Outil.** `tools/releves_scenes.py` rejoue les scènes et cherche chaque nombre recopié dans une page ; le banc ne le voyait pas. C'est un filtre : un nombre présent ailleurs dans la scène passe.
- **Mesuré.** 27 relevés contrôlés, un seul périmé. Les deux lignes encore signalées sont des comptes (32 coudes, 6 passes), pas des valeurs de la scène.
- **Suivant.** Le banc tolère 0,2 % : une comparaison stricte montre de petites dérives (`chaudiere_biomasse`, `reseau_thermique`, `combustion_moteurs`). Les reprendre, prose comprise, quand le balayage est fini.
- **À reprendre aussi.** Pages 011-cee : VB25 livré par la bibliothèque (`a242e1f5`, 29 fiches supprimées rendues à 0 avec alerte). Arrêté du 20/11/2026 signalé par la loop de la bibliothèque, non relu sur le texte officiel : 15 fiches BAT-TH modifiées depuis le 28/11 (103, 105, 108, 109, 110, 116, 122, 125, 126, 127, 143, 158, 162, 163, 164).

## 2026-12-10 (matin, 144) — Pages CEE reprises après correction de la bibliothèque

- **Unité.** 011-cee : `date_validite`, `reseaux_transport`, `agriculture`, `tertiaire` ; bandeau de six pages.
- **Fait.** Les 29 fiches supprimées rendent 0 avec une alerte : le contrôle à la main est retiré, l'exemple montre la veille et le lendemain. Saisies transport fausses désormais refusées : pièges réécrits. Nouvelle section sur les 15 fiches BAT-TH modifiées depuis le 28/11/2026.
- **Mesuré.** 29 dates de fin sur 29 identiques aux arrêtés. 1 542 montants réseaux et transport sans écart. 15 fiches sur 15 signalées à partir du 28/11.
- **Non vérifié.** Montants des 15 fiches : articles de l'arrêté lus dans une copie (cabinet Kohen), sans les fiches annexées ; liste reprise de la presse (VeilleBâti, Quotidiag). Reste aussi : barème AGRI-TH-108 (VB26), bonifications au 16/11/2026.
- **Suivant.** Petites dérives des sorties Python relevées par le balayage (F4).

## 2026-12-10 (matin, 145) — Sorties Python du guide comparées sans tolérance

- **Unité.** F4, clos. Toutes les pages à exemples réexécutées ; chaque ligne de sortie écrite est cherchée telle quelle dans la sortie réelle.
- **Fait.** Six pages corrigées, prose et tableaux compris : `noyau_calcul`, `chaudiere_biomasse`, `combustion_moteurs`, `froid_absorption`, `perte_pression_lineaire` (hydraulique), `reseau_thermique`.
- **Faux piège retiré.** `noyau_calcul` disait qu'un débit en m³/h est converti à 1 000 kg/m³ à toute température. La bibliothèque est corrigée : 24,298 kg/s et 66 890 Pa à 80 °C.
- **Équilibre chimique.** Le tableau White, Johnson & Dantzig donne maintenant les valeurs du code publié : 0,04 % d'écart au plus, et non 0,03 %.
- **Non couvert.** Les nombres cités dans la prose et les tableaux des autres pages ; `openweathermap` (clé nécessaire) ; les blocs annoncés comme extraits.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Rejouer les défauts encore ouverts de `BUGS_LIB.md` : d'autres peuvent être corrigés sans que la page le dise.

## 2026-12-10 (matin, 146) — Constats de novembre de BUGS_LIB rejoués

- **Unité.** Entrées ouvertes de `BUGS_LIB.md` relevées du 21 au 24 novembre, réexécutées sur la bibliothèque du jour.
- **Corrigé dans le guide.** `dessalement_evaporation` disait que les ports du MVR ne portent que le débit : ils portent l'état complet, exemple avec condenseur ajouté (1 139,5 kW des deux côtés). `chiller` signalait une ligne parasite disparue ; piège de la compression humide ajouté (R245fa).
- **Encore là.** La plupart des saisies hors domaine restent acceptées sans message. Jamais transmises : demande groupée à la bibliothèque, classée par gravité.
- **VB48 (lib `16ffdad0`), arrivé pendant l'itération.** `detente_distributeurs` : basse pression oubliée et pression de sortie trop haute sont refusées, deux exemples refaits. `chiller` : l'entrée manquante du compresseur est nommée.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Reste de VB48 : rejouer `gui_tools`, `compressor` et les trois pages de scène.

## 2026-12-10 (midi, 147) — Statuts de l'interface après VB48, trois scènes décrites

- **Unité.** Reste de VB48 (lib `16ffdad0`) : `gui_tools` et les trois scènes qui étaient en échec.
- **Fait.** `gui_tools` : détendeur et compresseur absurdes refusés, sous-refroidissement négatif encore accepté ; décompte refait sur les 117 scènes (19 / 87 / 10 / 1). Trois scènes décrites et déroulées dans le temps : air comprimé à vitesse variable (19 min sur 30, déroulé arrêté faute de mémoire), air comprimé tout-ou-rien, PV avec batterie.
- **Outil.** `tools/scenes_exemple.py` accepte des morceaux de noms et ne refait que ces pages.
- **Défauts trouvés.** Menu « Simulation temporelle » conseillé à tort (corrigé aussitôt par la lib, `eea339dd`) ; port de purge du ballon à 1 kg/s au lieu de 0,0007.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Rejouer les pages 011-cee après VB26 (`3ab46a30`) ; puis les sept scènes encore sans description.

## 2026-12-10 (midi, 148) — CEE : nouveau barème des PAC de serre et bonifications de novembre

- **Unité.** Pages 011-cee après VB26 (lib `3ab46a30`).
- **Fait.** `agriculture` : la fonction `pac_serre` est remplacée par l'appel de la bibliothèque, plusieurs PAC et cas refusés compris. `principe` : nouvelle section sur les bonifications résidentielles depuis le 16/11/2026 (plafonds de revenus, exemple PAC, cas refusés). `date_validite` renvoie vers elles.
- **Validation.** Arrêté du 29/12/2014 consolidé (aida.ineris.fr), articles 3-5-2, 3-6 et 3-9 lus mot à mot : 36 coefficients identiques sur 36. AGRI-TH-108 : 24 montants de plus, aucun écart.
- **En attente.** `industrie`, `residentiel` et `tertiaire` montrent des fractions acceptées à tort ; la bibliothèque est en train de les refuser (non committé).
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Ces trois pages dès le commit de la bibliothèque ; sinon les sept scènes sans description.

## 2026-12-10 (midi, 149) — Les sept dernières scènes sans description

- **Unité.** Pages de `interface/scenes/`.
- **Fait.** Sept scènes décrites : bâtiment avec CTA et radiateurs, coudes à 90°, groupe froid raccordé, réseau vapeur, chaudière pilotée par une série, volume de bâtiment, réseau de 164 nœuds. Plus aucune page « reste à rédiger ».
- **Mesuré.** Valeurs relues sur chaque scène simulée ; série de la chaudière déroulée sur 48 h ; variantes du groupe froid et de l'antenne vapeur exécutées.
- **Défaut.** La scène « Volume de batiment - CTA et echangeur EC » ne calcule rien et s'affiche convergée : `BUGS_LIB.md`, demande à la bibliothèque.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Pages `industrie`, `residentiel` et `tertiaire` (011-cee) dès le commit de la bibliothèque ; sinon recadrer F3.

## 2026-12-10 (midi, 150) — F3 : aucun nom cité ne manque dans la bibliothèque

- **Unité.** F3, cliquet des noms. Le banc exécute le code, il ne lit ni la prose ni les tables.
- **Fait.** `tools/cliquet_noms.py` contrôle imports, chemins pointés et noms composés des 298 pages. Les noms cités pour dire qu'ils n'existent pas sont déclarés par page.
- **Corrigé.** `012-electrical` : attributs inexistants dans la table (`Q_residuel`, `I_nouveau`…), remplacés par les vrais. `buildingrc` : signal `t_zone_C`. `melangeur_flash_stockage` : chemin du ballon dynamique. `011-cee/principe` : piège du prix, sans effet si on l'écrit sur le paquet (9 650 € au lieu de 15 440 €).
- **Limite.** Un nom composé est accepté s'il figure n'importe où dans le code : le contrôle ne dit pas qu'il appartient à la classe citée. Les noms simples en minuscules ne sont pas contrôlés.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** `industrie`, `residentiel` et `tertiaire` après VB23 (lib `e2fff3ce`).

## 2026-12-10 (midi, 151) — CEE : industrie, résidentiel et tertiaire après VB23

- **Unité.** Trois pages de 011-cee, lib `e2fff3ce`.
- **Fait.** `tertiaire` : la fonction de contournement `gtb` est retirée, la bibliothèque donne le bon montant d'ECS pour BAT-TH-116 ; un avertissement invite à refaire les dossiers déjà chiffrés. `industrie` et `residentiel` : les saisies en mauvaise unité sont montrées comme refusées.
- **Mesuré.** 1 598 montants sur 1 598 pour les 54 fiches tertiaires (24 écarts auparavant). Toutes les sorties des trois pages rejouées.
- **Reste ouvert côté bibliothèque.** `rendement` sans borne (IND-UT-138 et 139), erreur interne d'IND-UT-135, « non » lu comme « oui » (BAR-TH-122), avertissement de version de BAR-TH-174.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** G2b : réductions, élargissements et tés au squelette complet.

## 2026-12-10 (midi, 152) — G2b : le rôle de chaque entrée des fiches hydrauliques

- **Unité.** G2b. Les pages étaient complètes, sauf la colonne de rôle des fiches, souvent vide (« — »).
- **Fait.** 13 pages de 004-hydraulic : rôle écrit pour chaque entrée qui n'en avait pas. Les résultats rangés parmi les entrées (`ksi_S`, `K1`, `delta_P`…) sont marqués « résultat » : essai fait, la valeur saisie est écrasée par le calcul.
- **Défaut.** Rétrécissement et élargissement brusques : la correction de rugosité automatique n'est jamais appliquée. `BUGS_LIB.md`, demande à la bibliothèque, piège exécuté dans les deux pages.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** G3 : relever ce qui manque encore aux schémas cotés.

## 2026-12-10 (midi, 153) — G3 : échangeur à plaques, schéma coté et mesures

- **Unité.** G3, page `002-thermodynamic_cycles/echangeur_plaques`. Relevé : les tés, les sections brusques, la vanne TA et la paroi composite avaient déjà leur schéma.
- **Fait.** Schéma coté `param_plategeometry.svg` (angle, amplitude, longueur d'onde, largeur, longueur). Second contrôle, cette fois contre des mesures : lois de Heavner (1993) reprises par Martin (1996), tableau 1 p. 305.
- **Mesuré.** Échange entre −19 et 0 % ; pertes de charge entre −41 et +5 %, surtout basses pour les plaques souples. La page demande une marge pour la pompe.
- **Défaut.** `HEX.PlateHeatExchanger` : le frottement baisse quand l'angle augmente, à l'inverse de l'article qu'il cite. `BUGS_LIB.md`, demande à la bibliothèque, piège exécuté.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** G3 : conduite droite, angle et hauteur statique.

## 2026-12-10 (midi, 154) — G3 clos : conduite qui monte ou qui descend

- **Unité.** G3, page `004-hydraulic/perte_pression_lineaire`.
- **Fait.** Schéma coté `param_straightpipe.svg` et section « Conduite qui monte ou qui descend » : angle depuis le dénivelé, circuit ouvert ou fermé, deux saisies fautives acceptées sans message (degrés lus en radians, `delta_Z` recalculé).
- **Mesuré.** Crane TP-410, exemple 7-14 p. 7-8 : 39,0 psi contre 38,9 publiés ; hauteur 32,49 contre 32,48.
- **Reçu.** VB52 livré (`d2c8e388`) : scène « Volume de batiment - CTA et echangeur EC » réécrite.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Reprendre la page de cette scène et les pages du nœud 995.

## 2026-12-10 (midi, 155) — Scène « Volume de batiment » reprise après VB52

- **Unité.** Page générée `interface/scenes/volume_de_batiment_cta_et_echangeur_ec`, et `003-batiment/buildingrc`. Lib `d2c8e388`.
- **Fait.** La scène calcule : besoin restant 0,85 kW, bilan expliqué terme à terme, trois variantes à essayer, deux pièges. `buildingrc` : l'avertissement sur un PID absent de la scène est retiré, les deux changements du nœud sont dits.
- **Mesuré.** Scène livrée et sept variantes simulées. 1,125 + 0,225 − 0,500 = 0,850 kW.
- **Défaut.** Si la batterie échoue, le volume se calcule sans air neuf et affiche « ok ». `BUGS_LIB.md`, demande à la bibliothèque.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** G4 ou I2, premier item encore ouvert.

## 2026-12-10 (midi, 156) — Factures réelles rendues anonymes ; H4, I2 et F8 clos

- **Unité.** Relevé des items ouverts, puis chapitre 010-achat-energie.
- **Fait.** Le guide est public et citait le numéro d'une facture réelle, son fournisseur et la commune du site. Tout est retiré. `tools/grilles_turpe.py` remplace désormais toute facture nommée par « facture réelle », sauf les fournisseurs nationaux cités sans site.
- **Clos après vérification.** H4 (l'éthane passe dans `set_mixture`), I2 (aucune entrée *à documenter*), F8 (encadrés de validation).
- **Reste ouvert.** L'historique git garde les anciennes versions. Les notes d'origine sont dans `coefficients_elec.json` de la bibliothèque : demande envoyée.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** G4, puis pages à rejouer après les corrections de la bibliothèque.

## 2026-12-10 (midi, 157) — CTA d'air neuf : contrôle publié, pression d'altitude ignorée

- **Unité.** `003-ahu_modules/cta_air_neuf`, dont l'encadré de validation n'avait aucun chiffre.
- **Fait.** Contrôle exécuté sur Moran et al. 2003, exemples 10.2 et 10.4. Piège d'altitude exécuté. `composant_air_neuf` corrigé : il annonçait `P` comme réglage.
- **Mesuré.** Chauffage 3 719 kJ/min contre 3 717 publiés ; vapeur 23,4 °C contre 23,5. À 1 500 m, `P` est ignoré : batterie +20 %, vapeur +57 %.
- **Défauts.** `FreshAir.P`, nœud « Air Supply », limite de saturation de `Humidifier`. `BUGS_LIB.md`, demande à la bibliothèque.
- **G4.** Rien à poser : aucune scène livrée pour les pages restantes.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Chercher dans le chapitre CTA les autres réglages annoncés mais sans effet.

## 2026-12-10 (midi, 158) — CTA : réglages annoncés mais sans effet

- **Unité.** Chapitre `003-ahu_modules` : attributs jamais lus par le code, puis variation des réglages de `CoolingCoil`, `CoolingCoil_Tc`, `CoolingCoil_Sensible` et des deux CTA génériques.
- **Fait.** Deux pièges exécutés : `T_target` (`batteries`), récupérateur mal nommé (`generic_ahu`). Tableaux corrigés dans trois pages. Le guide conseillait `heat_exchanger_efficiency`, qui n'est pas lu : retiré.
- **Mesuré.** Récupérateur mal nommé : 84,7 kW au lieu de 22,0. `T_target` oublié : 0,4 °C et 144 % d'humidité.
- **Défauts.** `BUGS_LIB.md`, demande à la bibliothèque.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Même recherche d'attributs jamais lus sur le chapitre 002.

## 2026-12-10 (midi, 159) — Échangeur givrant déconseillé

- **Unité.** Réglages cités dans les tableaux et jamais lus par le code, chapitres 001 à 012 ; un seul vrai cas hors CTA : `FrostedFinnedTubeHEX`.
- **Fait.** `condenseur_evaporateur` : avertissement en tête, piège exécuté, tableau corrigé. La page disait le givre et les flux « non concernés » par les réserves : c'était faux, retiré. `givrage` : renvoi corrigé.
- **Mesuré.** Débit de frigoporteur de 1 à 100 : même puissance. Pas de 60 s à 1 s : 941 à 432 g. `CroissanceDuGivre` : 10,69 à 10,94 g, stable.
- **Défauts.** `BUGS_LIB.md`, demande à la bibliothèque.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Autres modèles dynamiques du guide : le résultat dépend-il du pas de temps ?

## 2026-12-10 (midi, 160) — Trois corrections de la bibliothèque reprises

- **Unité.** Pages qui décrivaient des défauts corrigés par VB51, VB55 et VB56 (PyPI 202612100010).
- **Fait.** Scènes d'air comprimé : piège de la purge retiré. Scène « Volume de batiment » : la fausse valeur à 10 % d'ouverture n'existe plus. `grilles_turpe` régénérée ; dernières mentions d'un fournisseur retirées de trois pages d'achat d'énergie.
- **Mesuré.** Purge : 0 kg/h au premier pas au lieu de 3 600. Volume : aucun besoin affiché au lieu de 0,625 kW ; scène livrée inchangée à 0,850 kW. Grilles : notes seules modifiées, aucun coefficient.
- **En file côté bibliothèque.** VB57 échangeur givrant, VB58 pression d'air neuf, VB59 réglages de CTA.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Dépendance au pas de temps des modèles dynamiques (ballons, bâtiment, chambre froide).

## 2026-12-10 (midi, 161) — Modèles dynamiques : pas de temps, réservoir d'air comprimé

- **Unité.** `FlashTankDynamique`, `StratifiedStorageTank` et `BuildingRC.Object` rejoués à plusieurs pas. `MixedStorage` : intégration exacte, lue dans le code. Chambre froide, bâche et PID : déjà traités dans leurs pages.
- **Mesuré.** Tous convergent quand le pas diminue ; l'échangeur givrant reste un cas isolé. Réservoir de vapeur, 10 min : 0,552 bar en un pas, 0,603 au pas de 60 s, 0,610 au pas de 1 s.
- **Fait.** `melangeur_flash_stockage` : choix du pas, mode air humide avec condensat et purge, contrôle Atlas Copco 2015 § 5.6 (0,918 bar contre 0,92). La page niait ce mode : note retirée.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Autres options de la bibliothèque absentes du guide, ou dites « non traitées » à tort.

## 2026-12-10 (midi, 162) — Échangeur NUT : calcul par segments

- **Unité.** Options de la bibliothèque citées nulle part dans le guide : 37 classes en gardent au moins une après cette itération. Phrases « non traité », « pas encore » : relevées, pas encore confrontées au code.
- **Fait.** `echangeurs` : `property_model = "segmented"`, `n_segments_ntu`, `P_drop_2`, `Eff_enthalpy` ; avertissement en tête du mode NUT ; la page disait à tort que le flux 2 garde toujours sa pression.
- **Mesuré.** cp d'entrée contre segments : CO2 à 90 bar 140,6 contre 298,4 kW ; ammoniac qui condense 24,1 contre 94,8 kW. Çengel 11-3 : 1 090 kW contre 1 087.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Même liste : vanne 3 voies (autorité), pompe (NPSH), filtre (encrassement), PID adaptatif, flash (test de stabilité).

## 2026-12-10 (midi, 163) — Pompe : NPSH et cavitation

- **Unité.** `Pump.compute_npsh()` : le NPSH n'était cité nulle part dans le guide.
- **Fait.** `pompe` : section NPSH (exemple KSB, réglages, trois remèdes, pièges), contrôle Crane TP-410 ex. 7-32 et 7-33 p. 7-22, page relue.
- **Mesuré.** Crane retrouvé à l'arrondi (13,9 ft, 12,1 ft manquants, 194,3 gpm, 29,7 ft, 2,01 hp).
- **Défaut.** Un second `calculate()` de la pompe échoue en mode courbe : BUGS_LIB et demande à la bibliothèque.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Vanne 3 voies (bipasse, seuils d'autorité), filtre (encrassement), PID adaptatif, flash (test de stabilité).

## 2026-12-10 (après-midi, 164) — Filtre de CTA : encrassement et exposant

- **Unité.** `Aeraulic.Filter` : la page niait trois fois un modèle d'encrassement qui existe.
- **Fait.** `filtre` : courbe d'essai, `load_dust()`, seuil de remplacement, énergie du ventilateur, classes, refus. L'encadré « aucun cas publié » est remplacé par un contrôle sur Idel'chik, planche 12.13 p. 823, page relue.
- **Mesuré.** Exposant 2 par défaut : −25 % et +25 % aux extrêmes sur le filtre FcR, −4 % et −7 % sur le FcV. Consigne : tirer l'exposant de deux points de la fiche.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Vanne 3 voies, PID adaptatif, flash (test de stabilité) ; chercher les autres classes dont un second `calculate()` échoue, comme la pompe.

## 2026-12-10 (après-midi, 165) — Plaques : reprise après VB53

- **Unité.** `HEX.PlateHeatExchanger`, corrigé dans la bibliothèque (version 202612100011).
- **Fait.** `echangeur_plaques` : « N'employez pas » retiré, remplacé par l'usage du module et l'effet de `facteur_surface`. BUGS_LIB clos.
- **Mesuré.** Même frottement que `PlateVDI` : 0,44 / 0,88 / 1,98 à 30 / 45 / 60°. `facteur_surface` 1,22 au lieu de 1 : 37,6 kPa au lieu de 30,3.
- **Vanne 3 voies.** Page relue : déjà complète, rien à ajouter hors `Kvs_bypass` et seuils d'autorité.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Dépouiller le balayage « second `calculate()` » lancé sur les pages de modèles.

## 2026-12-10 (après-midi, 166) — Recalculer un même objet

- **Unité.** Tous les modèles à `calculate()` : recherche dans le code des réglages que le calcul remplit puis relit. Le balayage par exécution, commencé, a été arrêté faute de mémoire (7 pages faites).
- **Mesuré.** Cinq classes rendent un résultat faux ou un refus après changement d'une entrée. `Compressor`, de 20 à 10 bar : 5,53 kW au lieu de 3,51, sans message.
- **Fait.** Règle « un objet neuf par calcul » dans `quickstart`, démonstration dans `compressor`, renvois sur quatre pages. Demande à la bibliothèque.
- **Guide.** Recherche des compresseurs, osmoses, solutions et sondes recalculés dans les exemples : aucun résultat publié touché.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Six classes repérées à la lecture, non mesurées (aéroréfrigérant, coude, calandre, multi-effets, chambre de combustion, effet système).

## 2026-12-10 (après-midi, 167) — Recalculer un même objet, suite : les six classes restantes

- **Unité.** Aéroréfrigérant, calandre, effet système, chambre de combustion, multi-effets, coude courbe : même essai qu'à l'itération 166.
- **Mesuré.** Les six sont touchées. Calandre : 65,1 kW au lieu de 84,1. Effet système : 84 Pa au lieu de 11,9. Coude courbe sans rayon donné : faux dès le premier calcul, dix fois trop à 100 mm.
- **Fait.** Démonstration `coude_rayon_vide`, consigne sur quatre pages, liste du démarrage rapide complétée, demande à la bibliothèque complétée.
- **Guide.** Tous les exemples de coude donnent `R_0` : aucun résultat publié touché.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Options de la bibliothèque absentes du guide.

## 2026-12-10 (après-midi, 168) — Vanne trois voies : débit réel selon l'autorité

- **Unité.** `Valve3Way` : `installed_characteristic`, `authority_target/min/max`, `Kvs_bypass`, `F_min`, jamais cités dans le guide.
- **Fait.** Section « Débit réel selon l'autorité » dans `valve_3_voies` (quatre DN, deux caractéristiques), lignes ajoutées à la table de personnalisation.
- **Contrôle.** ASHRAE HVAC Systems and Equipment 2024, ch. 46, fig. 21 p. 46.10, relevée au pixel : 2,2, 6,7, 4,4 et 0,1 points au plus. Fig. 22 (égal pourcentage) non retrouvée par la formule, dit sur la page.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Options restantes : gaines (`d_equiv_model`, `xi_singular`), coude rectangulaire (`a0_over_b0`), régulateur adaptatif.

## 2026-12-10 (après-midi, 169) — Gaine et coude rectangulaires

- **Unité.** `Aeraulic.EdgedBend` (`a0_over_b0`, `aspect_ratio`, `r_over_W`) et `Aeraulic.StraightPipe` (`friction_model`, `material`, `singular_losses`, `d_equiv_model`).
- **Corrigé.** `perte_pression_lineaire` annonçait Colebrook ; le défaut est Haaland.
- **Fait.** Section « dans quel sens tourne-t-elle ? » dans `coude_aeraulique` ; variante avec singularités dans `perte_pression_lineaire`. Piège : `a` et `b` ne fixent pas le rapport de forme du coude.
- **Contrôle.** Idel'chik 2008 Diagramme 6.7 p. 433 contre ASHRAE Fundamentals 2001 table CR3-6 p. 34.54, 66 valeurs : 9 % au plus de 30 à 90°, 61 à 88 % à 20°.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Options restantes : régulateur adaptatif, `Reformer`, `AirCoolerDesignHEX.airflow_reference_degC`.

## 2026-12-10 (après-midi, 170) — Échangeur givrant refait (VB57)

- **Unité.** `Frost.FrostedFinnedTubeHEX`, `condenseur_evaporateur` et `givrage`.
- **Fait.** Équations, table, exemple et variantes refaits sur le nouveau couplage. Exemple ramené dans le domaine de la thèse (air à 5 °C, frigoporteur à −25 °C). Mentions « déconseillé » levées.
- **Contrôle.** Hadid 2012, figure 2.41 p. 114, relue : échange côté air à 2 % ; surface du givre à −0,1 K au départ, −1,1 K après 1 h. La figure est une simulation de la thèse, pas une mesure.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Régulateur adaptatif (`memory_s`, `change_threshold`) ; reprises après VB60 et VB61.

## 2026-12-10 (après-midi, 171) — Régulateur adaptatif en boucle fermée

- **Unité.** `Signals.AdaptivePIDController`, mode `'online'` (le défaut), sans exemple jusqu'ici.
- **Fait.** Départ chauffage simulé 2 h dans `regulation_pid` (primaire de 40 à 80 °C), table des dix réglages, quatre pièges mesurés.
- **Mesuré.** Écart moyen 4,17 K à gains fixes, 0,99 K estimé, 0,86 K reçu. Retard saisi double : 5,48 K, pire que sans adaptation. Seuil de 2 K avec une sonde à ±0,2 K : gain lu 122 K pour 55.
- **Contrôle.** Gain exact du procédé simulé ; aucune source publiée rejouée, dit sur la page.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Options restantes (`Reformer`, `airflow_reference_degC`, `StraightPipe.transport_hold`) ; reprises après VB60 et VB61.

## 2026-12-10 (après-midi, 172) — Reformeur : conversion d'équilibre

- **Unité.** `Reformer` (`wgs_method`, `wgs_Kp_method`, absents du guide) et `GibbsReactor`, page `hydrogene_piles`.
- **Fait.** Conversion du méthane calculée à l'équilibre puis saisie dans le reformeur ; variante température / pression ; pièges : chaleur du four, marge de vapeur.
- **Contrôle.** Gmehling 2019, exemple 12.6 p. 531-534 (1 100 K, 40 atm) : conversion 0,6687 pour 0,6642, cinq fractions à 2,3 % près.
- **Mesuré.** Shift à 400 °C : 92 % par défaut, 80 % exact. Four à 800 °C et 20 bar : 212 kW, contre 138 pour `Q_reform_W`.
- **Banc.** Aucun recul. **Build.** 0 warning. Exemples exécutés sur la version livrée de la bibliothèque (VB61 en cours dans `src/`). **Suivant.** `MulticomponentFlash.stability_check`, `CyclingLosses.heures_service_par_jour` ; reprises après VB60 et VB61.

## 2026-12-10 (après-midi, 173) — Flash d'un mélange avec CoolProp

- **Unité.** `FlashTank.coolprop_eos.CoolPropEOS` et `stability_check`, absents du guide ; page `melangeur_flash_stockage`.
- **Fait.** Condensat d'un gaz naturel à 40 bar selon la température, choix de l'équation et du `kij`, deux pièges.
- **Contrôle.** Gmehling 2019, exemple 5.11 p. 238-242 (azote-méthane, SRK) : pression −0,6 %, vapeur −0,1 % contre le calcul du livre ; +0,7 % et +1,7 % contre la mesure.
- **Défauts trouvés.** Flash non convergé rendu sans avertir près du point critique ; gaz nommé « liquid ». BUGS_LIB et demande à la bibliothèque.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** `CyclingLosses.heures_service_par_jour`, `StraightPipe.transport_hold` ; reprises après VB60 et VB61.

## 2026-12-10 (après-midi, 174) — Pertes de cycle : nuit à l'arrêt, et une conclusion fausse retirée

- **Unité.** `Combustion.CyclingLosses` (`heures_service_par_jour`, absent du guide), page `pertes_cycle`.
- **Fait.** Section « Une équipe par jour » : la nuit à l'arrêt ajoutée au bilan, 74,7 % → 69,4 %. Hypothèse de veille chaude dite.
- **Corrigé.** La page attribuait +0,45 point à la régulation PID : artefact, la chaudière simulée en tout-ou-rien ne redémarre pas. Conclusion retirée, avertissement écrit.
- **Défauts.** Quatre constats dans BUGS_LIB, demande à la bibliothèque.
- **Contrôle.** Pas de nouvelle source ; l'équation de Gibbs 1987 reste validée sur la page.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** `StraightPipe.transport_hold`, `ReverseOsmosis.P_permeate_Pa` ; reprises après VB60 et VB61.

## 2026-12-10 (après-midi, 175) — Objets recalculés : mises en garde levées (VB61)

- **Unité.** Règle « un objet neuf par calcul » de `quickstart` et ses renvois dans neuf pages.
- **Fait.** `compressor` : la démonstration du défaut devient une étude de sensibilité sur un seul objet. Mises en garde retirées de `coudes_tes_singularites`, `aerorefrigerant`, `combustion_moteurs`, `dessalement_evaporation`, `echangeur_calandre`, `froid_absorption`, `geothermie_solaire`, `effet_systeme`. Version requise dite.
- **Contrôle.** 52 tests de la bibliothèque rejoués sur la version livrée ; compresseur 20 → 10 bar : 3,51 kW (5,53 avant).
- **Gardé.** La règle pour la pompe et neuf vannes et raccords, mesurés : perte de charge juste, pressions d'entrée et de sortie fausses.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Vannes après VB62 ; sinon `StraightPipe.transport_hold`, `ReverseOsmosis.P_permeate_Pa`.

## 2026-12-10 (après-midi, 176) — Conduite d'eau isolée : pertes et condensation

- **Unité.** `Hydraulic.StraightPipe` avec `heat_loss`, sur l'eau chaude et l'eau glacée ; page `perte_pression_lineaire` (seule la vapeur avait un exemple).
- **Fait.** Section `conduite_eau_isolee` : température d'arrivée selon le débit, épaisseur contre la condensation selon l'humidité et l'émissivité, cas refusé, trois pièges.
- **Contrôle.** ASHRAE Refrigeration 2018, table 5 p. 10.6 : 17 cases identiques sur 20 (65 sur 76 hors page), les autres à une taille près. Le seuil de condensation seul n'est pas contrôlé : la limite de 25 W/m² fixe toujours l'épaisseur.
- **Défauts.** Tuyau recalculé ou raccordé avant la géométrie : pressions fausses. Hauteur et retard ignorés avec `heat_loss`. BUGS_LIB et demande à la bibliothèque ; `StraightPipe` ajouté à la règle de `quickstart`.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Vannes après VB62 ; sinon `transport_hold`, `ReverseOsmosis.P_permeate_Pa`.

## 2026-12-10 (après-midi, 177) — Osmose inverse : taux de conversion, membrane, contrôle publié ; vannes après VB62

- **Unité.** `ReverseOsmosis` (`P_permeate_Pa` absent du guide), page `dessalement_evaporation` ; règle de `quickstart`.
- **Fait.** Sections « Choisir le taux de conversion », surface de membrane et pressions de sortie, cas refusés, piège d'unité. Neuf vannes et raccords retirés de la règle « un objet neuf par calcul ».
- **Contrôle.** Seader 2011, exemple 14.11 p. 533 : flux d'eau −2,2 %, flux de sel +0,2 %, pression osmotique +8 % (+17 % à 35 g/L). VB62 : 26 tests rejoués sur la version livrée.
- **Défauts.** Saumure non contrôlée, unité de `Js_flux`, van't Hoff idéal : BUGS_LIB et demande à la bibliothèque.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** `StraightPipe.transport_hold`, `AirCoolerDesignHEX.airflow_reference_degC` ; reprises après VB60 et VB65.

## 2026-12-10 (après-midi, 178) — Aéroréfrigérant : choisir les ventilateurs

- **Unité.** `AirCoolerDesignHEX.airflow_reference_degC`, absent du guide ; page `aerorefrigerant`.
- **Fait.** Section « Choisir les ventilateurs » (référence du débit, moteur contre consommation, altitude). `transport_hold` nommé dans `retards_mesure`.
- **Corrigé.** La page disait que l'aéroréfrigérant n'a pas de nœud : faux, renvoi vers le nœud et sa scène. Paragraphe en double retiré. Section des 40 % raccourcie, deux affirmations sans source retirées.
- **Contrôle.** Feidt 2010, BE 8 940 p. 16-17, relu : débit par ventilateur 94,6 m³/s, exact avec la référence à 20 °C.
- **Défaut.** Hiver compté deux fois par défaut : BUGS_LIB et demande à la bibliothèque.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** `Compressor.allow_wet_discharge`, options de `PV` et `EnergyBill` ; reprises après VB60 et VB65.

## 2026-12-10 (après-midi, 179) — Compresseur : surchauffe minimale des fluides secs

- **Unité.** `Compressor.allow_wet_discharge` et `discharge_quality`, absents du guide ; page `compressor`, renvoi depuis `chiller`.
- **Fait.** Surchauffe minimale par fluide et par rendement, refus par défaut et accord explicite, fluides récents refusés par les ports avec un calcul de remplacement.
- **Contrôle.** Arpagaus et al. 2018, p. 23 du manuscrit : R600, 5,2 / 17,4 / 13,7 K pour 5 / 18 / 14 publiés.
- **Défaut.** 73 fluides CoolProp sur 135 refusés par `FluidPort` faute de conductivité : BUGS_LIB et demande à la bibliothèque.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Options de `PV` et `EnergyBill` ; `Winandy` au-delà de 38 tr/s ; reprises après VB60 et VB65.

## 2026-12-10 (après-midi, 180) — Photovoltaïque : composants enchaînés, cos φ du site

- **Unité.** `PV.Electrique` (`s_dispo_kVA`, `resistance_module_ohm`, puissances de batterie, `facteur_puissance` absents du guide) ; page `009-pv-solaire`, renvoi depuis `012-electrical`.
- **Fait.** Chaîne champ → onduleur → batterie → site → réseau sur quatre instants, dégradation du cos φ avec le photovoltaïque, deux pièges.
- **Contrôle.** Pas de cas chiffré publié. Principe : Hofmann et al. 2012, ch. 16 p. 189-193 ; chiffres par S² = P² + Q².
- **Défauts.** kVA additionnés sans phase, module au-dessus de sa crête : BUGS_LIB et demande à la bibliothèque.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** `EnergyBill` (options absentes) ; reprises après VB60 et VB65.

## 2026-12-10 (après-midi, 181) — Tuyau droit : reprise après VB65

- **Unité.** `Hydraulic.StraightPipe` ; pages `perte_pression_lineaire` et `quickstart`.
- **Fait.** Contournements retirés de trois exemples (coupure des callbacks, `Outlet.P` remis à vide), pièges périmés retirés, hauteur avec pertes thermiques rejouée, refus du retard de transport montré, règle de l'objet neuf réduite à `Pump`.
- **Contrôle.** 20 tests de la bibliothèque rejoués, tous passés ; nos cas de reproduction sont justes. Table 5 d'ASHRAE Refrigeration 2018 inchangée (17 cases sur 20).
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** `EnergyBill` (options absentes) ; reprises après VB66 et VB60.

## 2026-12-10 (après-midi, 182) — EnergyBill : facture HTA complète, réactif

- **Unité.** `Facture.EnergyBill`, famille TURPE (prix de fourniture, abonnement, cadre, accise réduite, changement de puissance, TVA absents du guide) ; pages `guide_audit_facture` et `contrat_electricite`.
- **Fait.** Facture de janvier 2026 complète, valeur du MWh économisé par plage, réactif ajouté à la main, variantes et refus.
- **Source.** Réactif et ordre des puissances : CRE 2025-78, p. 127, 150 et 165. Prix de fourniture inventés : pas de validation du total.
- **Défauts.** Saisies ignorées sans message, CER non calculée, puissances décroissantes acceptées : BUGS_LIB et demande à la bibliothèque.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Options gaz et Sonalgaz d'`EnergyBill` ; `HybridHeatDispatch` ; reprises après VB66 et VB60.

## 2026-12-10 (après-midi, 183) — Appoint électrique : prix du gaz lu sur la facture

- **Unité.** `Facture.HybridHeatDispatch` (`gas_bill`, `subscription_options` absents du guide, `connection_cost_EUR` sans exemple) ; page `appoint_electrique_spot`.
- **Fait.** Gain selon le prix de la molécule sur les prix spot réels de 2025, temps de retour du raccordement, trois erreurs à éviter.
- **Contrôle.** Pas de nouvelle source : l'optimum de la page est déjà contrôlé par un programme linéaire. Contrat de gaz et devis supposés.
- **Défauts.** Facture modifiée non relue, message trompeur : BUGS_LIB et demande à la bibliothèque.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Options gaz et Sonalgaz d'`EnergyBill` ; reprises après VB66 et VB60.

## 2026-12-10 (après-midi, 184) — Gaz : accise et CTA contrôlées, tarif réduit

- **Unité.** Taxes de `Facture.ATR_Transport_Distribution` ; page `contrat_gaz`.
- **Fait.** Section 4.6 (contrôle de l'accise et de la CTA, variante à accise réduite) ; deux affirmations fausses corrigées (origine de la hausse de 2024, origine du coefficient de CTA) ; taux d'août 2026 ajouté.
- **Source.** Guide 2026 du ministère p. 17-18, notice DGFiP 2040-TIC, six avis de la CRE ; documents rangés dans la bibliothèque.
- **Défauts.** Accise d'août 2026 absente, coefficient de CTA 2021 et 2022 : BUGS_LIB et demande à la bibliothèque.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Reprises après VB66 et VB60 ; options Sonalgaz d'`EnergyBill`.

## 2026-12-10 (après-midi, 185) — Paroi composite : amortissement et déphasage

- **Unité.** `HeatTransfer.CompositeWall` (`reponse_frequentielle`, `reduire_3r2c`, `thickness_for_heat_loss`, `capacite_volumique` absents du guide) ; pages `composite_wall_heat_transfer` et `quickstart`.
- **Fait.** Comparaison de trois murs de même U, épaisseur d'isolant pour une perte visée, refus, contrôle publié. Affirmation fausse corrigée (« aucune méthode ne rend l'épaisseur »).
- **Contrôle.** Wang et Xu 2006, tableaux 1 et 2 p. 427 : déphasage sur 24 h identique, amortissement +0,6 %, réduction 3R2C de −1,0 à +2,0 %.
- **Outil.** Nouveau relevé des champs de dataclass, méthodes et fonctions absents du guide (hors dépôt). À traiter ensuite : `lame_air='cavite'` et émissivités (`CompositeWall`), `cout_annuel` (`FanPower`), `Filter`, `Balancing`, `DuctSizing`, vitrages (`Building.vitrage`), `receiver_sizing`.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Lame d'air en cavité ; reprises après VB66 et VB60.

## 2026-12-10 (soir, 186) — Reprise après VB66 : fluide d'une pompe à chaleur haute température

- **Unité.** `Chiller` et `Compressor` avec les fluides sans conductivité dans CoolProp ; page `compressor`.
- **Fait.** Contournement retiré ; section `pac_haute_temperature_fluide` : huit fluides comparés à 60 / 130 °C (COP, chaleur par m³, surchauffe), source à 80 °C, refus au-dessus du point critique.
- **Contrôle.** Arpagaus 2018, table 9 p. 26 : quatre fluides à 0,2 % près, trois à 2,2 % près au plus, R1234ze(Z) à −3,9 % en COP et −7,1 % en volume (non expliqué avec certitude). Surchauffe calculée, pas recopiée.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Lame d'air en cavité (`CompositeWall`) ; reprise après VB60 (pompe).

## 2026-12-10 (soir, 187) — Lames d'air : face réfléchissante et sens de la chaleur

- **Unité.** `HeatTransfer.CompositeWall`, `lame_air='cavite'` (absent du guide) ; page `composite_wall_heat_transfer`.
- **Fait.** Section `paroi_lame_air` : table contre calcul, face réfléchissante, mur / plafond / plancher, refus du vitrage de 16 mm, saisie d'une résistance de table.
- **Contrôle.** ASHRAE Fundamentals 2021 ch. 26 table 3 : −1 à +6 % avec des faces courantes, +1 à +20 % avec une face réfléchissante (modèle trop optimiste, dit dans la page). Çengel ex. 9-4 : +2,2 %.
- **Défaut.** Domaine trop étroit et écart sur lame réfléchissante : BUGS_LIB et demande `lames-air-ashrae`.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** Reprise après VB60 (pompe) ; sinon `Filter`, `FanPower.cout_annuel`, `Balancing`.

## 2026-12-10 (soir, 188) — Nouvelle page : dimensionner et équilibrer un réseau de gaines

- **Unité.** `Aeraulic.DuctSizing` et `Aeraulic.Balancing` (nommés dans le guide, sans page ni exemple).
- **Fait.** Page `005-aeraulic/dimensionnement_gaines` : diamètres, vitesse contre énergie, regain statique, réglage des registres, dépoussiérage, limites.
- **Contrôle.** ASHRAE Fundamentals 2021 ch. 21 ex. 8, tables 17 et 18 p. 21.29 : diamètres exacts, pertes à 1,8 % près.
- **Défaut.** `terminal=True` rend le plus petit diamètre (80 m/s dans l'exemple), entrées non vérifiées : BUGS_LIB et demande `dimensionnement-gaines`.
- **Banc.** 147 personnalisables, 152 sans exemple, 299 pages, aucun recul. **Build.** 0 warning.
- **Suivant.** Réservoir d'air comprimé (`receiver_sizing`, absent du guide) ; reprise après VB60 (pompe).

## 2026-12-10 (soir, 189) — Volume d'un réservoir d'air comprimé

- **Unité.** `FlashTank.receiver_sizing` (absent du guide) ; page `melangeur_flash_stockage`, section `volume_reservoir_air`.
- **Fait.** Volume pour limiter les cycles, volume pour un appel ponctuel, effet de l'écart de pression, refus.
- **Contrôle.** Atlas Copco 2015 § 5.6 p. 120 : 8 696 l pour 8 700 ; § 5.3.3 p. 116 : 6 973 l pour 6 895 imprimés (erreur du manuel). Bilan de cycle indépendant : 30 s à mi-débit.
- **Banc.** Aucun recul. **Build.** 0 warning. **Suivant.** `Exergy` (`stream_exergy`, `ControlRegion`), `ProjectEconomics` ; reprise après VB60 (pompe).

## 2026-12-10 (soir, 190) — Rentabilité d'un projet : temps de retour, VAN, TRI

- **Unité.** `Facture.ProjectEconomics` (absent du guide) ; nouvelle page `011-cee/rentabilite_projet`. `Exergy` était déjà couvert par `exergie.rst`.
- **Fait.** Projet de récupération de chaleur, sept hypothèses comparées, coût du MWh économisé, équipements de durées différentes, refus, pièges (taux en fraction, VAN d'Excel). Renvois depuis le chapitre CEE et la page Financement.
- **Contrôle.** Towler et Sinnott 2022 ch. 9, ex. 9.3, 9.4, 9.6 et table 9.3 : écarts nuls, 0,1 % sur un montant que le livre arrondit.
- **Banc.** 148 personnalisables, 152 sans exemple, 300 pages, aucun recul. **Build.** 0 warning.
- **Suivant.** `Filter`, `FanPower.cout_annuel`, champs de `Building` ; reprise après VB60 (pompe).

## 2026-12-10 (soir, 191) — Coût annuel d'un ventilateur

- **Unité.** `FanPower.cout_annuel` (absent du guide) ; page `005-aeraulic/ventilateur`, section `ventilateur_cout`. `Filter` était déjà couvert.
- **Fait.** Coût de référence, trois améliorations comparées, pièges et refus exécutés. Corrigé : les aubes vers l'avant étaient données meilleures que les aubes vers l'arrière ; la note sur la pression à saisir (« facteur 8 ») et le schéma étaient trompeurs.
- **Contrôle.** Mérigoux BM 4 500 § 3.4 p. 28-29 : 3,05 kW pour 3 lus, 3,20 pour 3,15.
- **Banc.** 148 personnalisables, 152 sans exemple, 300 pages, aucun recul. **Build.** 0 warning.
- **Suivant.** Champs de `Building` (`Fenetre`, `vitrage`, `RadiateurEauChaude.puissance_a`) ; prix spot France (`SpotPriceFR`, livré par la loop lib) ; reprise après VB60 (pompe).

## 2026-12-10 (soir, 192) — Prévoir le prix spot en France

- **Unité.** `Facture.SpotPriceFR` (VB70, livré le jour même, absent du guide) ; nouvelle page `010-achat-energie/prix_spot_prevision`.
- **Fait.** Prix du lendemain et choix des heures, prix d'une année future, cinq hypothèses comparées, fiabilité pour un investissement, refus. Renvois depuis l'index, l'appoint électrique et la section Achat.
- **Contrôle.** Koechlin 2025 table 7 p. 25 relue : +2,0 % (rejeu complet de la bibliothèque, non refait). Mesuré ici sur 30 jours de 2026 : six heures payées 37,3 EUR/MWh, 39,2 en recopiant un jour passé, 34,8 au mieux. Prévision annuelle : gain d'un équipement flexible sous-estimé, dit dans la page.
- **Banc.** 149 personnalisables, 152 sans exemple, 301 pages, aucun recul. **Build.** 0 warning.
- **Suivant.** Champs de `Building` (`Fenetre`, `vitrage`, `RadiateurEauChaude.puissance_a`) ; nœud du prix spot après VB74 ; reprise après VB60 (pompe).

## 2026-12-10 (soir, 193) — Scène du nœud 717, prix spot prévu

- **Unité.** Nœud 717 « Prix spot France (prévision) » (VB74, livré le jour même) et sa scène livrée.
- **Fait.** Fiche de la scène générée par `tools/scenes_exemple.py` (description et observation lues dans la mesure) ; section « Dans l'IHM » de `prix_spot_prevision`, renvoi vers la scène.
- **Mesuré.** Scène ouverte comme l'IHM : point fixe constaté. Prix 2026 moyen 61,1 EUR/MWh, 309 h négatives ; appoint 21,7 % de la chaleur, gain net 41 316 EUR/an, contre 157 076 dans la scène aux prix synthétiques (avec aFRR). Gain dit probablement sous-estimé (VB78).
- **Banc.** 149 personnalisables, 153 sans exemple, 302 pages, aucun recul. **Build.** 0 warning.
- **Suivant.** Champs de `Building` (`Fenetre`, `vitrage`, `RadiateurEauChaude.puissance_a`) ; reprise après VB78 (monotone du prix spot) et VB79 (FanPower).

## 2026-12-10 (soir, 194) — Vitrage connu par U et g (`Building.vitrage`)

- **Unité.** `Building.vitrage` (modèle « Simple Window », EnergyPlus Engineering Reference 26.2 § 7.7.4), branché sur `Fenetre.transmission_solaire` et `Fenetre.modificateur_angle`. Aucune page ne le citait.
- **Fait.** Section `vitrage_u_g` dans `003-batiment/enveloppe_orientee` : nominal (U 1,4, g 0,6 : transmission 0,524, courbe E), variante dans l'atelier, cas refusés (U 1,6 zone interpolée ; U 8 hors domaine), zones acceptées, piège, ligne de la table. `atelier()` reçoit `fenetre=None` (sortie inchangée, 9 593 kWh).
- **Mesuré.** Vitrage au sud, U et g sans angle : froid 875 kWh ; avec angle et part du verre : 615 kWh (−30 %), chauffage +4 %. Transmission recalculée à la main par l'éq. 7.144 : 0,5243.
- **Banc.** Page au cran 5 ; 149 personnalisables, 153 sans exemple, 302 pages, aucun recul. Cliquet 0 nom faux. **Build.** 0 warning.
- **Suivant.** `RadiateurEauChaude.puissance_a`, `ResistanceElectrique` (`Building.emetteur`) ; reprises VB78, VB79.

## 2026-12-10 (soir, 195) — Émetteurs (`Building.emetteur`)

- **Unité.** `RadiateurEauChaude` (`puissance_a`, débit ou retour imposé) et `ResistanceElectrique`. La section des émetteurs de `buildingrc` n'avait aucun exemple.
- **Fait.** Exemple nominal (radiateur 1 500 W 75/65/20 passé à 55 °C, 60 l/h), variante (régimes 75/65 à 40/30, retour 5 K plus bas), résistance plafonnée, table de personnalisation, quatre cas limites, pièges, validations citées (ASHRAE HVAC S&E 2024 ch. 36 ; Çengel 2015 ex. 1-5).
- **Mesuré.** 749 W à 55 °C (moitié de la fiche) ; 445 W à 45/35, recalculé à la main. Défaut : retour plus chaud que le départ accepté (939 W) → BUGS_LIB, demande `sprint/demande-loop-doc-fr-radiateur-retour-2026-12-10.md` (61c95d62).
- **Banc.** Aucun recul, 302 pages. Cliquet 0 nom faux. **Build.** 0 warning.
- **Suivant.** Programme de tests de validation demandé par Zoheir (document des sources) ; reprises VB78, VB79.

## 2026-12-10 (soir, 196) — Lecteur de séries (`TimeSeriesPlayer`)

- **Unité.** `TimeSeriesTable.player`, `TimeSeriesPlayer` (`values`, `at_time`, `dt_s`, `to_dict`) : sans documentation (état par classe).
- **Fait.** Section `series_player` de `013-simulation-temporelle/series_chronologiques` : exemple au quart d'heure avec un trou, agrégation à l'heure, palier et linéaire, cas limites (interpolation inconnue refusée, bords répétés), ligne dans la table de l'API.
- **Mesuré.** Trou gardé `nan` au pas ; à l'heure, 160 kW = moyenne de 3 quarts d'heure sur 4 (trou effacé sans signe, nommé en piège) ; t = 1 000 s : 110 en palier, 111,1 en linéaire.
- **Banc.** Page au cran 5, 302 pages, aucun recul. Cliquet 0 nom faux. **Build.** 0 warning.
- **Suivant.** Classes encore absentes de l'état par classe (`ThermalNetwork.HeatPort`, `TransientNetwork.CapaciteThermique`) ; reprises VB78, VB79.

## 2026-12-10 (soir, 197) — Ports de chaleur et capacité thermique

- **Unité.** `ThermalNetwork.HeatPort` et `TransientNetwork.CapaciteThermique`, absents de l'état par classe.
- **Fait.** `reseau_thermique` : ports `port_a`/`port_b`/`port`, `Heat_connect`, `T` et `T_degC` après `solve()`. `reseau_transitoire` : piège exécuté, `noeud()` refuse une `CapaciteThermique`.
- **Mesuré.** `noeud(CapaciteThermique(500.0))` → `TypeError` ; `.capacite_J_K` → indice 0. Défaut → BUGS_LIB, demande `sprint/demande-loop-doc-fr-capacite-thermique-2026-12-10.md`.
- **Banc.** Deux pages au cran 5, 302 pages, aucun recul. Cliquet 0 nom faux. **Build.** 0 warning.
- **Suivant.** Noyaux du solveur (`hydraulic.*Kernel`, `aeraulic.*Kernel`) : une table de correspondance composant → noyau dans `noyau_calcul` ; reprises VB78, VB79.

## 2026-12-10 (soir, 198) — Noyaux du solveur séquentiel

- **Unité.** `hydraulic.*Kernel`, `aeraulic.*Kernel` (31 classes absentes de l'état par classe).
- **Fait.** Section `noyaux_par_type` de `noyau_calcul` : solveur nodal (`solve()`) et solveur séquentiel, noyau = appel du modèle de même nom (vérifié : `StraightPipe.Object`, `Pump.Object`), table type → noyau relevée dans `default_hydraulic_registry()`, 17 types sans noyau.
- **Mesuré.** 31 types avec noyau sur 48 acceptés par `service.capabilities()`. Premier essai avec un import `energysystemmodels.kernels.hydraulic` : recul au cran 1 (garde `API_FICTIVE` « energysystemmodels. » du banc) ; garde laissée telle quelle, exemple remplacé par une table relevée.
- **Banc.** Page au cran 5, 302 pages, aucun recul. Cliquet 0 nom faux (3 730 citations). **Build.** 0 warning.
- **Suivant.** La garde `API_FICTIVE` refuse les sous-modules réels de `energysystemmodels` : à trancher (liste des sous-modules réels) ; reprises VB78, VB79.

## 2026-12-10 (soir, 199) — Kim & Mudawar en appel direct

- **Unité.** `HeatTransfer.FlowBoiling.kim_mudawar_2013` et `KimMudawarRangeError`.
- **Fait.** Piège exécuté dans `echangeur_tubes_segmentes` : domaine de la base (Dh 0,19-6,5 mm, G 19-1 608, P_R 0,005-0,69), appel direct accepté à 2 mm, refusé à 12 mm.
- **Mesuré.** R134a à 5 °C, G 300, x 0,3, q 10 kW/m² : h = 3 135 W/m²K à Dh 2 mm ; 12 mm → `KimMudawarRangeError`. Vérifié : aucun modèle « à déployer » d'A12 (réglage PID, Bell-Delaware, Stodola, gorge fictive) n'existe encore dans `src/`.
- **Banc.** Page au cran 5, 302 pages, aucun recul. Cliquet 0 nom faux. **Build.** 0 warning.
- **Suivant.** Classes restantes de l'état par classe ; reprises VB78, VB79 ; garde `API_FICTIVE` à trancher.

## 2026-12-10 (soir, 200) — BranchState de l'équilibrage aéraulique

- **Unité.** `ThermodynamicCycles.Aeraulic.Balancing.BranchState` (absente de l'état par classe).
- **Fait.** Piège exécuté dans `dimensionnement_gaines` : `required_register_losses` attend un dictionnaire ; `BranchState` n'est lue par aucune fonction, conversion `{b.name: b.delta_p_pa}` montrée.
- **Mesuré.** Liste de `BranchState` → `AttributeError` ; dictionnaire 120/95/70 Pa → registres 0/25/50 Pa. Pas un défaut de calcul : classe descriptive non branchée (laissée hors BUGS_LIB).
- **Banc.** Page au cran 5, 302 pages, aucun recul. Cliquet 0 nom faux (3 736 citations). **Build.** 0 warning.
- **Suivant.** Classes publiques restantes : `fluid_regime.FluidRegime`, `registry.Source`/`Citation`, `ResultatCristallisoir`, `ResultatCascade`.

## 2026-12-10 (soir, 201) — Régime du fluide d'une conduite

- **Unité.** `ThermodynamicCycles.Hydraulic.fluid_regime.FluidRegime` et `detect_regime` (absents de l'état par classe).
- **Fait.** Section « Quel régime le calcul retient » dans `004-hydraulic/perte_pression_lineaire` : quatre régimes et leur méthode (incompressible, Crane/Rennels, Lockhart-Martinelli selon Perry, repli signalé), exemple exécuté sur cinq états.
- **Mesuré.** Eau 3 bar 60 °C → liquid ; vapeur 42 bar 454 °C → gas ; 10 bar titre 0,9 → two_phase ; INCOMP::MEG-30% → liquid ; h absent → undetermined, sans exception.
- **Banc.** Page au cran 5 (15 blocs), 302 pages, aucun recul. Cliquet 0 nom faux. **Build.** 0 warning.
- **Suivant.** `registry.Source`/`Citation`, `ResultatCristallisoir`, `ResultatCascade`.

## 2026-12-10 (soir, 202) — Résultats de séparation : bilan de la cascade de Kremser

- **Unité.** `Separation.KremserCascade.ResultatCascade`, `EvaporativeCrystallizer.ResultatCristallisoir` (absentes de l'état par classe).
- **Fait.** Les propriétés des deux résultats étaient déjà employées dans `separation` (V1, LN, taux_absorption, to_frame ; masse_cristaux, saturee, fraction_molaire_eau, pression). Ajout d'un piège exécuté : `residu_bilan_matiere`, annoncé par la docstring, n'existe pas ; bilan refait à la main.
- **Mesuré.** `hasattr` → False ; entrée 965,0000 = sortie 965,0000 lbmol/h (Seader ex. 5.3). Défaut → BUGS_LIB, demande `sprint/demande-loop-doc-fr-kremser-residu-bilan-2026-12-10.md`.
- **Banc.** Page au cran 5 (10 blocs), 302 pages, aucun recul. Cliquet 0 nom faux. **Build.** 0 warning.
- **Suivant.** `registry.Source`/`Citation` ; reprises VB78, VB79.

## 2026-12-10 (soir, 203) — Registre des sources : Source et Citation

- **Unité.** `ThermodynamicCycles.References.registry.Source`, `Citation` (absentes de l'état par classe).
- **Fait.** Section « Remonter à la source d'une valeur » dans `api` : citation d'un résultat (Kremser → `seader_2011`, p. 186-188, détenu), `cite()` et refus d'une clé inconnue (`UnknownSourceError`).
- **Mesuré.** Sortie exécutée, sans le nombre de sources (variable). **Banc.** `api` au cran 5 (13 blocs), 302 pages, aucun recul. Cliquet 0 nom faux (3 745 citations). **Build.** 0 warning.
- **Suivant.** Classes publiques restantes de l'état par classe (`domain.BoundaryCondition`, `execution.*`, `compiler.CompiledSystem`) ; reprises VB78, VB79.

## 2026-12-10 (soir, 204) — Conditions aux limites du noyau de calcul

- **Unité.** `energysystemmodels.domain.BoundaryCondition` (absente de l'état par classe).
- **Fait.** Piège exécuté dans `noyau_calcul` : les `boundary_conditions` d'un `SystemModel` sont relues et contrôlées, mais le solveur nodal prend pressions et débits dans les paramètres des bornes.
- **Mesuré.** Scène « Pompe et vanne d'équilibrage » : deux conditions (1,01325 et 3,6 bar) passées à 99 → résultats identiques ; cible inconnue → `invalid_model`. Défaut → BUGS_LIB, demande `sprint/demande-loop-doc-fr-boundary-conditions-2026-12-10.md`.
- **Banc.** Page au cran 5 (6 blocs), 302 pages, aucun recul. Cliquet 0 nom faux. **Build.** 0 warning.
- **Suivant.** `execution.*`, `compiler.CompiledSystem` ; reprises VB78, VB79.

## 2026-12-10 (soir, 205) — État par classe régénéré

- **Unité.** Document des sources et de l'état de la doc FR par classe (lib, `sprint/`).
- **Fait.** `tools/etat_doc_par_classe.py` relancé après les itérations 197 à 204.
- **Mesuré.** ✅ 274 → 278 complètes ; 🟡 51 → 86 partielles (noyaux nommés dans `noyau_calcul`, sans illustration ni encadré Validation) ; ❌ 106 → 67 absentes ; 54 sans objet. Les absentes restantes sont surtout le cœur `energysystemmodels.*` (planning, execution, runtime, solver) : un exemple exécuté demande un import de sous-module, refusé par la garde `API_FICTIVE` du banc (décision de Zoheir attendue).
- **Banc.** Inchangé (aucune page modifiée), 302 pages. **Build.** non relancé (aucune source du guide modifiée).
- **Suivant.** Selon la décision sur la garde : documenter le solveur séquentiel (`KernelSequentialSolver`, `CancellationToken`, `ExecutionProgress`) ; sinon classes absentes hors cœur.

## 2026-12-10 (soir, 206) — Ancien nom ReseauRC

- **Unité.** `Building.enveloppe.ReseauRC` (absente de l'état par classe).
- **Fait.** Mention exécutée dans `001-heat_transfer/reseau_transitoire` : ancien nom, sous-classe de `ReseauTransitoire` sans ajout.
- **Mesuré.** `issubclass` → True ; `ReseauRC(0).noeud(500.0)` → 0. **Banc.** Page au cran 5 (6 blocs), 302 pages, aucun recul. Cliquet 0 nom faux. **Build.** 0 warning.
- **Suivant.** `NG_Boiler_Efficiency_EN1295X.HumidGasMixturePort`, `TimeSeries.SeriesInfo`, `Manifold.ManifoldPorts`.

## 2026-12-10 (soir, 207) — SeriesInfo des séries chronologiques

- **Unité.** `ThermodynamicCycles.Signals.TimeSeries.SeriesInfo` (absente de l'état par classe).
- **Fait.** `series_chronologiques` : `t.series`, liste de `SeriesInfo` (mêmes champs que `describe()`), exemple exécuté.
- **Mesuré.** charge_kW : 1 manquant, mean ; prix_EUR_MWh : 0 manquant, sum (le défaut fautif déjà signalé sur la page). **Banc.** Page au cran 5 (9 blocs), 302 pages, aucun recul. Cliquet 0 nom faux. **Build.** 0 warning.
- **Suivant.** `NG_Boiler_Efficiency_EN1295X.HumidGasMixturePort`, `Manifold.ManifoldPorts`.

## 2026-12-10 (soir, 208) — Distributeur et collecteur dans un réseau

- **Unité.** `ThermodynamicCycles.Hydraulic.Manifold.ManifoldPorts` et `add_manifold` (absents de l'état par classe).
- **Fait.** Variante « dans un réseau » de `collecteur_distributeur` : distributeur et collecteur DN300, trois circuits ζ 20/80/320, ports `feed`/`taps`/`tap_branches`/`header_branches`.
- **Mesuré.** Convergé ; débits 15,01 / 7,78 / 3,93 kg/s (Q ∝ 1/√ζ) ; alimentation 26,72 = somme. Repris du test `test_dans_un_reseau_la_repartition_suit_les_circuits_branches`. **Banc.** Page au cran 5 (4 blocs), 302 pages, aucun recul. Cliquet 0 nom faux. **Build.** 0 warning.
- **Suivant.** `NG_Boiler_Efficiency_EN1295X.HumidGasMixturePort` ; garde `API_FICTIVE` (décision de Zoheir).

## 2026-12-10 (soir, 209) — Port de fumées humides

- **Unité.** `ThermodynamicCycles.Combustion.NG_Boiler_Efficiency_EN1295X.HumidGasMixturePort` (absente de l'état par classe).
- **Fait.** `ng_boiler_efficiency`, exemple 3 : le port employé seul (composition, T, `calculate_properties`), piège « sans T, rien n'est calculé et rien n'est dit ».
- **Mesuré.** Fumées CO₂ 8,5 / H₂O 17 / N₂ 72 / O₂ 2,5 % à 120 °C : h 105,6 kJ/kg, cp 1 121 J/kg/K, 1,239 kg/Nm³, rosée 56,9 °C. Recalcul à la main : Psat⁻¹(17,2 kPa) = 56,86 °C (CoolProp) ; 27,77 / 22,414 = 1,239. **Banc.** Page au cran 5 (11 blocs), 302 pages, aucun recul. Cliquet 0 nom faux. **Build.** 0 warning.
- **Suivant.** Classes absentes restantes hors cœur ; garde `API_FICTIVE` (décision de Zoheir).

## 2026-12-10 (soir, 210) — Élément thermique personnalisé

- **Unité.** `HeatTransfer.ThermalNetwork.ThermalElement` (absente de l'état par classe).
- **Fait.** Variante de `reseau_thermique` : élément à loi propre Q = C·ΔT^1,25 par héritage (`heat_flow` rend Q et ses deux dérivées), relié en série à un film de convection.
- **Mesuré.** Convergé en 3 itérations ; 200,7 W, interface 40,07 °C, R sécante 0,1989 K/W. Recalcul : 10 × 20,07 = 200,7 ; 2 × 39,93^1,25 = 200,7. **Banc.** Page au cran 5 (4 blocs), 302 pages, aucun recul. Cliquet 0 nom faux. **Build.** 0 warning (soulignement de titre corrigé).
- **Suivant.** `branch_equivalent.BranchEquivalent`, `nodal_network.PidLoop` (garde `API_FICTIVE`) ; classes privées laissées sans objet.

## 2026-12-10 (soir, 211) — Propriétés de saturation de l'ébullition

- **Unité.** `HeatTransfer.FlowBoiling.SaturationProperties` (absente de l'état par classe).
- **Fait.** Piège exécuté dans `echangeur_tubes_segmentes` : vérifier les propriétés lues par les formules d'ébullition.
- **Mesuré.** R134a à 5 °C : h_lv 194,7 kJ/kg, ρ_l 1 278,1, ρ_v 17,13 kg/m³, Pr_l 3,77, P/P_crit 0,086. **Banc.** Page au cran 5 (6 blocs), 302 pages, aucun recul. Cliquet 0 nom faux. **Build.** 0 warning.
- **Suivant.** Hors cœur, il ne reste que des classes privées (sans objet) et la Pinch verrouillée ; le cœur `energysystemmodels.*` attend la décision sur la garde `API_FICTIVE`.

## 2026-12-11 (212) — Propagation de pression et ordonnanceur différé

- **Unité.** `ThermodynamicCycles.FluidPort.propagation` : `PropagationScheduler`, `TwoPortPressureMixin`, `propagation_context` (absents de l'état par classe).
- **Fait.** `004-hydraulic/propagation_pression` passe de la prose aux exemples : deux vannes en série, sens direct puis aval imposé ; bloc `propagation_context` (file, vidage, même résultat) ; table de personnalisation (`pressure_propagation`, `async_mode`, `max_steps`) ; variante `forward` ; pièges (source écrasée, coude écrêté à 1 bar, erreurs avalées par `solve()`, `max_steps` muet, tube droit).
- **Mesuré.** Pertes 99 924 + 40 284 Pa ; aval 2 bar → entrée V2 2,4028, entrée V1 3,4021 bar (= 2 + 0,403 + 0,999) ; différé : 1 en file, 3 recalculs, pressions identiques au synchrone. Coude : ΔP 3 830 Pa, sortie 100 000 au lieu de 98 170 Pa. Deux défauts dans `BUGS_LIB.md` (écrêtage `MIN_VALID_PRESSURE_PA`, `StraightPipe` réécrit l'aval imposé : 200 000,77 Pa). **Banc.** Page cran 0 → 5 (4 blocs), 302 pages, aucun recul. **Build.** 0 warning (`-W --keep-going`).
- **Suivant.** Le reste des classes absentes : privées (sans objet), Pinch verrouillée, cœur `energysystemmodels.*` (garde `API_FICTIVE`, décision de Zoheir). Banc lancé avec `py -3.13` (3.12 absent du lanceur).

## 2026-12-11 (213) — Résultat du cristalliseur évaporatif

- **Unité.** `Separation.EvaporativeCrystallizer.ResultatCristallisoir` (absente de l'état par classe).
- **Fait.** `separation`, section « Ce que contient le résultat » : table des attributs (masses, `saturee`, `fraction_molaire_eau`, `pression`, `to_frame`, `citation`), exemple exécuté, cas anhydre, refus de la fraction molaire sans masse molaire du sel.
- **Mesuré.** Seader Ex. 4.17 : cristaux 549,1 = 477,7 sel + 71,4 eau liée ; solution mère 1 450,9 à 0,36 ; bilan 5 000,0. Anhydre : 437,5 lb de cristaux (recalcul : 1 000 − 0,36 × 1 000 / 0,64). **Banc.** Page au cran 5 (11 blocs), 302 pages, aucun recul. **Build.** 0 warning (`-W --keep-going`).
- **Suivant.** `References.registry.Citation` / `Source` (méta, utilisées par `cite()`), puis classes privées sans objet, Pinch verrouillée, cœur `energysystemmodels.*` (décision de Zoheir).

## 2026-12-11 (214) — Registre des sources : Source, Citation

- **Unité.** `ThermodynamicCycles.References.registry.Source` et `Citation` (absentes de l'état par classe : déjà présentées dans `api.rst`, mais sans le nom du module).
- **Fait.** `api.rst`, section « Remonter à la source d'une valeur » complétée, pas de page nouvelle : module d'origine, `list_sources()` et `as_dict()` exécutés, pièges (source non détenue citée sans erreur, `chapter`/`page` en texte, `Source` figée).
- **Mesuré.** 141 sources, 5 non détenues (ashrae_dfdb_2016, imi_ta_fiches, iso_9906, miller_ifs, nf_en_1506) ; `cite("ashrae_dfdb_2016")` rend `available` False sans erreur ; `get_source(...).year = 2022` → `FrozenInstanceError`. **Banc.** `api.rst` au cran 5 (14 blocs), 302 pages, aucun recul. **Build.** 0 warning (`-W --keep-going`, relancé après un arrêt pour mémoire basse).
- **Suivant.** Il ne reste que des classes privées (sans objet), la Pinch verrouillée et le cœur `energysystemmodels.*` (garde `API_FICTIVE`, décision de Zoheir) ; puis les 🟡 partielles (illustration, encadré Validation).

## 2026-12-11 (215) — Encadré Validation de la convection naturelle sur plaque

- **Unité.** `HeatTransfer.PlateHeatTransfer.Object` (🟡 partielle : encadré Validation manquant).
- **Fait.** `transfert_chaleur` : encadré « Validation : Çengel & Ghajar 2015, exemple 9-2 » au format commun (source → montage → table publié / modèle / écart → chiffres → conclusion), bâti sur la variante déjà exécutée.
- **Mesuré.** Ra 7,649·10⁸ et 1,195·10⁷ retrouvés ; Q 114,6 / 128,4 / 64,2 W pour 115 / 128 / 64,2 publiés (± 0,3 %, arrondi de l'ouvrage) ; « legacy » 7 535,2 W en vertical (× 65,5) et 124,3 W face vers le bas (× 1,94). **Banc.** Page au cran 5, 302 pages, aucun recul. **Build.** 0 warning.
- **Suivant.** Autres 🟡 manquant seulement l'encadré Validation (6 classes au relevé, dont `FluidPort.UnknownHumidGasSpeciesError`), puis les 84 sans illustration.

## 2026-12-11 (216) — Figure de l'évaporateur multi-effets

- **Unité.** `ThermodynamicCycles.MultiEffectEvaporator.Object` (🟡 partielle : illustration manquante ; G4).
- **Fait.** `docs/generate_model_plots.py` : `generate_multi_effect_evaporator_plot()` calcule le cas du premier exemple de la page pour 1 à 6 effets (vapeur vive, ESC lus sur l'objet), figure `002_evaporateur_multi_effets.svg` insérée dans `dessalement_evaporation` avec une lecture : le modèle divise la vapeur par N exactement, idéalisation non validée au-delà du simple effet.
- **Mesuré.** Vapeur vive 0,931 / 0,465 / 0,310 / 0,233 / 0,186 / 0,155 kg/s, ESC 643 / 322 / 214 / 161 / 129 / 107 kWh/t (3 effets = sortie publiée de l'exemple, 0,31 et 214). **Banc.** Page au cran 5, 302 pages, aucun recul. **Build.** 0 warning.
- **⚠️ Mesure de l'outil F6.** Le verdict est par page : `MVR`, `ReverseOsmosis`, `MSF`, `SprayDryer` passent « complètes » grâce à cette seule figure, alors que leurs sections n'en ont pas. À traiter : une figure par section, puis rendre l'outil F6 sensible à la section.
- **Suivant.** Figure `MVR` (même voie, COP/ESC selon l'écart de température), puis osmose inverse, MSF, sécheur ; scènes IHM de dessalement à demander à la loop bibliothèque (G4).

## 2026-12-11 (217) — Figure du MVR selon le relèvement

- **Unité.** `ThermodynamicCycles.MVR.Object` (section sans figure propre, relevé de l'itération 216 ; G4).
- **Fait.** `generate_mvr_plot()` dans `docs/generate_model_plots.py` : MVR de l'exemple (eau, 1 bar, `eta_is` 0,75) pour un relèvement de 2 à 30 K ; figure `002_mvr_releve.svg` (électricité spécifique, surchauffe au refoulement) et lecture : comparaison au simple effet en énergie primaire ou en euros, désurchauffe non modélisée.
- **Mesuré.** 4,5 / 12,4 / 22,7 / 34,2 / 45,9 / 57,6 / 69,5 kWh/t à 2 / 5,5 / 10 / 15 / 20 / 25 / 30 K ; surchauffe 6,3 → 98,7 K ; refoulement 1,074 → 2,671 bar. **Banc.** Page au cran 5 (2 figures), 302 pages, aucun recul. **Build.** 0 warning.
- **Suivant.** Figures osmose inverse, MSF, sécheur (même page) ; puis rendre F6 sensible à la section.

## 2026-12-11 (218) — Figure de l'osmose inverse selon la conversion

- **Unité.** `ThermodynamicCycles.ReverseOsmosis.Object` (section sans figure propre ; G4).
- **Fait.** `generate_reverse_osmosis_plot()` : montage du bloc « Choisir le taux de conversion » (35 g/L, 1 kg/s, 65 bar, pompe 85 %, turbine supposée 80 %), conversion 10 à 60 % ; figure `002_osmose_conversion.svg` (kWh/m³ sans et avec turbine ; pression osmotique de la saumure contre la pression de pompe) et lecture : limite physique vers 54 % à 65 bar.
- **Mesuré.** Saumure 59,0 bar à 50 %, 64,0 à 54 %, 65,5 à 55 % ; consommations identiques au tableau publié de la page aux points communs. **Banc.** Page au cran 5 (3 figures), 302 pages, aucun recul. **Build.** 0 warning.
- **Suivant.** Figures MSF et sécheur ; puis F6 sensible à la section.

## 2026-12-11 (219) — Figure du MSF : étages et température de tête

- **Unité.** `ThermodynamicCycles.MSF.Object` (section sans figure propre ; G4).
- **Fait.** `generate_msf_plot()` : cas de l'exemple (1 kg/s, 90 → 40 °C) ; figure `002_msf_etages_tete.svg` (vapeur vive pour 1 à 24 étages, saumure recirculée pour une tête de 70 à 110 °C) et lecture : recirculation en 1/(T_top − T_bottom), GOR linéaire en n = idéalisation, majorant au-delà de quelques étages.
- **Mesuré.** Vapeur vive 1,621 / 0,540 / 0,270 / 0,135 / 0,068 kg/s à 1 / 3 / 6 / 12 / 24 étages (GOR 14,81 à 24) ; saumure 19,02 / 11,41 / 8,15 kg/s à 70 / 90 / 110 °C. Plage d'exploitation de la tête non citée : renvoyée au constructeur. **Banc.** Page au cran 5 (4 figures), 302 pages, aucun recul. **Build.** 0 warning.
- **Suivant.** Figure du sécheur par atomisation ; puis F6 sensible à la section.

## 2026-12-11 (220) — Figure du sécheur et refus sous la saturation

- **Unité.** `ThermodynamicCycles.SprayDryer.Object` (section sans figure propre ; G4).
- **Fait.** `generate_spray_dryer_plot()` : lait de l'exemple, air sec 1,45 à 4 kg/s ; figure `002_sechoir_debit_air.svg` (T et HR de sortie, consommation spécifique, zone de refus) ; piège exécuté (4 / 2,471 / 1,5 / 1,2 kg/s) et lecture du message CoolProp. Défaut dans `BUGS_LIB.md` : erreur CoolProp brute et sorties à moitié écrites sous 1,443 kg/s.
- **Mesuré.** 115,4 °C / 2,3 % / 2 717 kJ/kg à 4 kg/s ; 89,1 / 8,3 / 2 667 à 2,471 ; 46,6 / 78,4 / 2 585 à 1,5 ; seuil de saturation 1,443 kg/s (42,5 °C, HR 100 %) ; 1,2 kg/s → HR 392 %, refus. **Banc.** Page au cran 5 (5 figures), 302 pages, aucun recul. **Build.** 0 warning.
- **Suivant.** Les cinq sections de `dessalement_evaporation` ont leur figure. Ensuite : F6 sensible à la section (verdict par section), puis `hydrogene_piles` (4 classes sans figure).

## 2026-12-11 (221) — Outil F6 : la figure doit être dans la section de la classe

- **Unité.** `tools/etat_doc_par_classe.py` (relevé de l'itération 216 : une seule figure rendait « complètes » les cinq classes de `dessalement_evaporation`).
- **Fait.** Verdict d'illustration par section (titre souligné de `-`) : comptent les figures de l'introduction, celles des sections qui nomment la classe (nom seul, ou module pour `Object`), et celles des sections qui ne citent aucune autre classe de la page (scène IHM, synthèse). Page sans section : inchangé. Règle écrite dans la docstring.
- **Mesuré.** Avant : ✅ 290 / 🟡 86 / ❌ 55. Après : ✅ 239 / 🟡 137 / ❌ 55, 52 verdicts passés à « manque : illustration » (surtout `network.*` de `resolution_circuit`, `ThermalNetwork.*` hors exemple principal, éjecteur, distributeurs, exergie). Les cinq classes de `dessalement_evaporation` restent complètes, chacune par sa figure. Cas discutable gardé : la figure de la variante d'`equilibrage_reseau` ne compte pas pour `PumpElement` (la section cite `TAValveOptim`). **Banc.** Inchangé (outil seul), 302 pages. **Build.** Non concerné.
- **Suivant.** Reprendre les 🟡 « illustration » par page, en commençant par `hydrogene_piles` (4 classes), puis `resolution_circuit`.

## 2026-12-11 (222) — Figure `Electrolyzer` dans `hydrogene_piles`

- **Unité.** `Electrolyzer.Object`, première des quatre classes sans figure de `hydrogene_piles`.
- **Fait.** `generate_electrolyzer_plot` (`docs/generate_model_plots.py`, appelée dans `main()`) : 1 MW, rendement faradique 0,98, tension de cellule 1,5 à 2,2 V ; énergie spécifique (40,7 → 59,7 kWh/kg) et chaleur fatale (32 → 340 kW) lues sur l'objet. Figure `002_electrolyseur_tension.svg` sous la variante, légende : énergie ∝ V, chaleur = 1 MW × (1 − 1,481 × 0,98 / V), pas de courbe de polarisation dans le modèle.
- **Banc.** `hydrogene_piles` cran 5 (inchangé), 302 pages. **Build.** 0 warning.
- **Suivant.** `FuelCell`, `Reformer`, `Gasifier` de la même page.

## 2026-12-11 (223) — Figure `FuelCell` dans `hydrogene_piles`

- **Unité.** `FuelCell.Object`.
- **Fait.** `generate_fuel_cell_plot` (appelée dans `main()`) : 500 kW visés, `V_cell` 0,55 à 0,85 V ; H2 consommé (34,2 → 22,1 kg/h) et chaleur de cogénération (847 → 371 kW) lus sur l'objet. Figure `002_pile_tension.svg` en fin de section, zone 0,6–0,7 V (ordre de grandeur PEM déjà donné par la page) ; légende : pas de courbe de polarisation dans le modèle.
- **Banc.** `hydrogene_piles` cran 5 (inchangé), 302 pages. **Build.** 0 warning. **F6.** `Electrolyzer.Object` et `FuelCell.Object` complètes.
- **Suivant.** `Reformer`, puis `Gasifier`.

## 2026-12-11 (224) — Figure `Reformer` dans `hydrogene_piles`

- **Unité.** `Reformer.Object`.
- **Fait.** `generate_reformer_plot` (appelée dans `main()`) : méthode de la variante (conversion à l'équilibre par `GibbsReactor`, puis `Reformer` en shift exact), 3 mol de vapeur, 600 à 1 000 °C, 1 et 20 bar. Figure `002_reformeur_equilibre.svg` sous la variante : à 1 bar > 97 % reformé dès 700 °C, à 20 bar 92 % à 900 °C ; H2 par CH4 maximal à 3,36 (750 °C, 1 bar). Points 800 °C/20 bar identiques à la variante (74 %, 2,54).
- **Banc.** `hydrogene_piles` cran 5 (inchangé), 302 pages. **Build.** 0 warning.
- **Suivant.** `Gasifier`, dernière classe sans figure de la page.

## 2026-12-11 (225) — Figure `Gasifier` : `hydrogene_piles` illustrée classe par classe

- **Unité.** `Gasifier.Object`, dernière classe sans figure de `hydrogene_piles`.
- **Fait.** `generate_gasifier_plot` (appelée dans `main()`) : cellulose à 50 % d'humidité, 900 °C, λ de 0,2 à 0,5 ; efficacité gaz froid (89 → 54 %), PCI du gaz sec (7,2 → 3,3 MJ/Nm³) et composition sèche lus sur l'objet. Figure `002_gazeifieur_facteur_air.svg` en fin de section. Légende : température imposée, aucun bilan thermique dans le modèle (vérifié dans `Gasifier.py`) → les λ bas ne sont pas garantis autothermes.
- **Banc.** `hydrogene_piles` cran 5 (inchangé), 302 pages. **Build.** 0 warning. **F6.** Les quatre classes de la page complètes.
- **Suivant.** Autres 🟡 « illustration » de F6 : `resolution_circuit` (`network.*`), puis `reseau_thermique`.

## 2026-12-11 (226) — Figure du solveur nodal (`resolution_circuit`) ; F6 choisit la page par les figures de la classe

- **Unité.** `network.HydraulicNetwork` / `KvElement`, variante « deux départs en parallèle » de `resolution_circuit`.
- **Fait.** `generate_nodal_split_plot` (appelée dans `main()`) : même réseau, Kv de la vanne du départ proche de 20 à 2 ; débits des deux départs et pression du collecteur lus sur `solve()` (Kv 3,64 → 1,50 / 1,50 m³/h, 25,1 kPa, identiques à la sortie de la page ; Kv 2 → 1,15 / 1,85 m³/h, 38,1 kPa). Figure `004_solveur_nodal_equilibrage.svg` sous la lecture de la variante.
- **F6 corrigé.** L'ajout de cette figure faisait **reculer** 4 classes (`CheckValveElement`, `FunctionElement`, `HazenWilliamsPipeElement`, `LocalLossElement`) : `_verdict` départageait les pages par le nombre total de figures, donc choisissait `resolution_circuit` au lieu de la page qui illustre la classe. Le départage se fait maintenant sur les figures qui comptent pour la classe. Résultat : ✅ 239 → 244, aucun recul.
- **Banc.** `resolution_circuit` cran 5 (inchangé), 302 pages. **Build.** 0 warning.
- **Suivant.** Classes `network.*` restantes sans figure de section (`Branch`, `Node`, `TeeElement`…) : schéma nœuds/branches de la section « solveur nodal » ; puis `reseau_thermique`.

## 2026-12-11 (227) — Schéma nœuds/branches du solveur nodal

- **Unité.** `network.Node`, `network.Branch` (`resolution_circuit`, variante deux départs).
- **Fait.** `schema_solveur_nodal.svg` (dessiné à la main comme les autres `schema_*`) avant le code de la variante : nœud « depart » (`demand` = −3 m³/h), nœud « retour » (`fixed_pressure` 3 bar), deux `Branch` de `KvElement` (Kv 5,30 et 3,00 = 8 et 25 kPa à 1,5 m³/h, calculés). Légende : `add_node` / `add_branch`, au moins un nœud à pression imposée — vérifié par exécution (`ValueError` « aucun noeud a pression imposee »).
- **Mesuré.** F6 : ✅ 244 → 246 (`Branch`, `Node`). **Banc.** `resolution_circuit` cran 5, 302 pages. **Build.** 0 warning.
- **Suivant.** `network.*` restants (`TeeElement`, `ThreeWayValveElement`, `Tank`…) : chacun n'a qu'une mention dans la liste des classes ; à illustrer là où un exemple les emploie, sinon passer à `reseau_thermique`.

## 2026-12-11 (228) — Figure du tuyau calorifugé (`reseau_thermique`)

- **Unité.** `ThermalNetwork.CylindricalLayer`, `NaturalConvectionHorizontalCylinder`, `Radiation` (variante tuyau calorifugé).
- **Fait.** `generate_insulated_pipe_plot` (appelée dans `main()`) : même réseau DN50, laine de 5 à 100 mm ; convection naturelle + rayonnement empilés et surface de l'isolant lus sur le réseau (30 mm → 587,8 W et 26,11 °C, identiques à la sortie de la page ; 60 mm → 392 W). Figure `001_tuyau_calorifuge_epaisseur.svg`. Légende : `CylindricalLayer` prend des **diamètres** (vérifié dans le code : `ln(d_out/d_in)`), piège pour qui saisirait des rayons.
- **Mesuré.** F6 : ✅ 246 → 249. **Banc.** `reseau_thermique` cran 5, 302 pages. **Build.** 0 warning.
- **Suivant.** `RadiationExchange`, `ThermalElement`, `HeatPort`… de la même page.

## 2026-12-11 (229) — Figure `RadiationExchange` (`reseau_thermique`)

- **Unité.** `ThermalNetwork.RadiationExchange`.
- **Fait.** `generate_radiation_exchange_plot` (appelée dans `main()`) : plaques de Cengel ex. 13-7 (800/500 K), ε chaude 0,05 → 1, ε froide 0,7 puis 0,2 ; flux net lu sur l'objet (point 0,2 / 0,7 = 3 626 W/m², identique à la page). Figure `001_rayonnement_emissivite.svg` : avec ε froide 0,2 le flux plafonne à 3,9 kW/m² — la surface la moins émissive limite l'échange.
- **Mesuré.** F6 : ✅ 249 → 250. **Banc.** `reseau_thermique` cran 5, 302 pages. **Build.** 0 warning.
- **Suivant.** `ThermalElement` (section « un élément à sa propre loi »), puis classes restantes de la page.

## 2026-12-11 (230) — Figure `ThermalElement` (`reseau_thermique`)

- **Unité.** `ThermalNetwork.ThermalElement` (variante « un élément à sa propre loi »).
- **Fait.** `generate_thermal_element_plot` (appelée dans `main()`) : contact Q = 2 ΔT^1,25 + film 10 W/K, source de 30 à 150 °C ; flux et résistance sécante (`R_K_W`) lus sur le réseau résolu (80 °C → 200,7 W, 0,1989 K/W, identiques à la page ; 30 °C → 0,302 ; 150 °C → 0,167 K/W). Figure `001_element_non_lineaire.svg`.
- **Mesuré.** F6 : ✅ 250 → 251. **Banc.** `reseau_thermique` cran 5, 302 pages. **Build.** 0 warning.
- **Suivant.** Classes restantes de `reseau_thermique` (`HeatPort`, `FixedHeatFlow`, `SurfaceResistance`, `ThermalNetworkError`), puis éjecteur / distributeurs.

## 2026-12-11 (231) — Figure de l'éjecteur (`ejecteur_tour_refroidissement`)

- **Unité.** `Nozzle`, `Mixing_Chamber`, `Diffuser`, `Ejector` (section Éjecteur). `reseau_thermique` laissé de côté pour `HeatPort`, `FixedHeatFlow`, `SurfaceResistance`, `ThermalNetworkError` : cités seulement dans la table de paramètres et les pièges, une figure n'y illustrerait rien de propre.
- **Fait.** `generate_ejector_plot` (appelée dans `main()`) : chaîne de l'exemple (R134a, 10 → 3 bar), débit aspiré 0,005 à 0,08 kg/s ; taux de compression en fonction de l'entraînement lus sur les objets (0,02 → 0,48 / 1,059 et 0,04 → 0,96 / 1,027, identiques à la page ; de 1,158 à 1,010). Figure `002_ejecteur_entrainement.svg` ; légende renvoyant aux pièges (pas de choc, pas comparable à un supersonique).
- **Mesuré.** F6 : ✅ 251 → 255. **Banc.** page cran 5, 302 pages. **Build.** 0 warning.
- **Suivant.** `detente_distributeurs` (DCV_3_2, DCV_4_2, DCV_4_3_B), puis `exergie`.

## 2026-12-11 (232) — Schéma de routage des distributeurs (`detente_distributeurs`)

- **Unité.** `DCV_3_2`, `DCV_4_2`, `DCV_4_3_B`.
- **Fait.** Ces modèles recopient un port sans calcul physique : une courbe n'aurait rien montré, d'où un schéma `schema_distributeurs_routage.svg` (une case par position, chemins actifs). Les sept routes ont été relevées par exécution (`df['route']` pour chaque `u`) avant de dessiner. Placé dans l'introduction de la section « Distributeurs directionnels ».
- **Mesuré.** F6 : ✅ 255 → 258. **Banc.** page cran 5, 302 pages. **Build.** 0 warning.
- **Suivant.** `exergie` (`Exergy.Environment`, `ExergyBalance.ExergyBalanceError`), puis `perte_pression_lineaire` (`SteamLine`, `FluidRegime`).

## 2026-12-11 (233) — Barre de Grassmann de l'installation d'air comprimé (`exergie`)

- **Unité.** `Exergy.Environment`, `ExergyBalance.ExergyBalanceError`, `PlantExergyAnalysis` (section « Installation »).
- **Fait.** `generate_exergy_plant_plot` (appelée dans `main()`) rejoue l'installation de la page (compresseur 1 → 8 bar puis laminage à 6 bar, état mort 20 °C) et enregistre la sortie de `usine.plot_grassmann()` **sans retouche** : figure produite par la bibliothèque, pas redessinée. `002_exergie_grassmann.svg` : 79,3 % utiles, 13,0 % compresseur, 7,7 % vanne (identiques à la sortie de la page). Libellés de la lib sans accents, signalé dans la légende.
- **Banc.** `exergie` cran 5, 302 pages. **Build.** 0 warning.
- **Cadence.** À la demande de Zoheir (2026-12-11 soir) : délai entre itérations réduit à 60 s pour consommer le budget du jour avant le renouvellement de 01:07 ; l'arrêt à 90 % reste en place.
- **Suivant.** `perte_pression_lineaire` (`SteamLine`, `FluidRegime`), puis `equilibrage_reseau` (`TAValveOptim.*`).

## 2026-12-11 (234) — Figure `SteamLine` : épaisseur d'isolant d'une ligne vapeur

- **Unité.** `SteamLine.Object` (`perte_pression_lineaire`, variante « ce que rapporte l'isolant »).
- **Fait.** `generate_steam_line_plot` (appelée dans `main()`) : 100 m de DN80, vapeur saturée 10 bar, 0,5 kg/s, laine 0 à 100 mm ; énergie perdue sur 8 760 h et condensat lus sur l'objet (0 / 25 / 50 / 100 mm identiques à la page : 711,9 / 73,6 / 46,4 / 30,7 MWh/an). Figure `004_ligne_vapeur_isolant.svg` en échelles log.
- **Mesuré.** F6 : ✅ 259 → 260. **Banc.** page cran 5, 302 pages. **Build.** 0 warning.
- **Quota.** Consigne de Zoheir (2026-12-11, jour 7) : pas d'arrêt à 90 % aujourd'hui, consommer le quota de la semaine avant le renouvellement ; cadence 60 s.
- **Suivant.** `fluid_regime.FluidRegime` (section `detect_regime`), puis `equilibrage_reseau` (`TAValveOptim.*`).

## 2026-12-11 (235) — Une figure par classe : 18 pages en parallèle (12 agents)

- **Unité.** Classes « partielles, manque : illustration » de 18 pages : `pompe_reseau`, `vannes_regulation_reseau`, `reseau_transitoire`, `echangeur_tubes_segmentes` (2 figures), `convection_vent` (2), `batteries` (2), `equilibrage_reseau`, `capteur_signaux` (`OnOffController`), `groupe_froid_charge_partielle`, `pertes_cycle`, `condenseur_calandre`, `absorption_froid_negatif`, `condenseur_evaporateur` (`FrostedFinnedTubeHEX`), `enveloppe_orientee` (`MasseInterne`), `avant_projet`, `temperatures_reseau`, `dimensionnement_gaines` (`BranchState`), `retards_mesure`.
- **Fait.** 21 figures, chacune calculée par la bibliothèque sur le montage de l'exemple de sa page, insérée dans la section qui nomme la classe ; chaque courbe redonne au chiffre près une valeur imprimée par la page (ex. pompe 30,70 m³/h / 7,98 m ; chambre froide 8,1 °C à 21 h ; retard 312 s / sonde 431 s ; équilibrage 17,72 → 12,97 m³/h). 22 fonctions `generate_*` ajoutées à `docs/generate_model_plots.py` et appelées dans `main()`. `pompe_reseau` : l'appel à la méthode privée `net._context` remplacé par la loi du `KvElement` (ΔP = (Q/Kv)² bar). Aucun nouveau défaut de la lib (brise-charge sous la pression de coupure : warning « DISCONTINUITE » technique mais résultat cohérent, débit nul).
- **Mesuré.** F6 à sec sur les 10 premières pages : 36 verdicts 🟡 → ✅ (✅ 296). Écriture du fichier d'état par classe de la lib **interrompue par mémoire basse** (non relancée) : à refaire. **Banc.** les 18 pages cran 5. **Build.** 0 warning.
- **Suivant.** Réécrire l'état par classe (F6) ; classes encore sans figure : `SignalLink`, `part_load.CourbePLR`, `fluid_regime.FluidRegime`, `network.*` restants, `Exergy.Environment`, `propagation.*`.

## 2026-12-11 (236) — Figures `network.*`, `FluidRegime`, `Exergy.Environment` (3 agents)

- **Unité.** `resolution_circuit` (classes du module `network`), `perte_pression_lineaire` (`fluid_regime.FluidRegime`), `exergie` (`Exergy.Environment`).
- **Fait.** `004_elements_reseau_perte_debit.svg` : perte `dp(m, FlowContext)` de 9 éléments en eau DN 50 et 3 éléments en gaine d'air Ø 315, signatures réelles ; le `KvElement` Kv 5,30 redonne 8,000 kPa à 1,5 m³/h comme la page (`Tank` et `DpRegulatorElement` non tracés : pas de loi de perte hors solveur). `004_regime_eau_detect_regime.svg` : régime rendu par `detect_regime` à 10 bar (liquide jusqu'à 762,5 kJ/kg, diphasique jusqu'à 2 777,1) et carte (h, P) ; les trois états de la page redonnent leurs régimes (titre 0,9). `002_exergie_etat_mort.svg` : ψ et I selon T0 de −10 à 35 °C ; à 20 °C toutes les valeurs de la page (ψ 0,870 / 0,567 / 0,793 ; I 41,1 / 136,6 / 24,3 kW). 3 fonctions ajoutées à `generate_model_plots.py`.
- **Défauts lib.** Deux exemples de docstring de `network` qui ne s'exécutent pas (`AshraeFittingElement`, `AshraeTeeElement`) → BUGS_LIB.
- **Banc.** les 3 pages cran 5. **Build.** 0 warning. **F6.** écriture de l'état par classe toujours en attente (arrêtée par mémoire basse en 235, non relancée).
- **Suivant.** F6 à réécrire ; `SignalLink`, `part_load.CourbePLR`.

## 2026-12-11 (237) — Figures `Signals.SignalLink` et `part_load.CourbePLR`

- **Unité.** `capteur_signaux` (section `SignalLink`), `groupe_froid_charge_partielle` (section « Cas limites », `CourbePLR`).
- **Fait.** `002_lien_signal_temperature.svg` : valeur reçue selon valeur émise (0 à 60 °C, écart ≤ 3,4e-10 °C, venant de la relecture de `Ti_degC` par `Source.calculate()`), enthalpie de la cible avec `recompute=True` (105,01 kJ/kg à 25 °C) contre `recompute=False` (reste à 42,215 kJ/kg) ; le point à 25 °C redonne les deux valeurs imprimées. `002_courbe_plr_facteur.svg` : facteur EER/EER nominal et puissance compresseur selon la charge, arrêt ≤ 10 %, plat 10–15 % ; 1,0642 à 50 % (EER 5,32 du tableau), 19,1 % à 12 % (38,2 kW de la page) et points ASHRAE de la section Contrôle retrouvés. 2 fonctions ajoutées à `generate_model_plots.py`.
- **Banc.** 2 pages cran 5. **Build.** 0 warning. **F6.** écriture toujours en attente (mémoire).
- **Suivant.** F6 à réécrire ; classes restantes sans figure : `reseau_thermique` (HeatPort, FixedHeatFlow, SurfaceResistance), `noyau_calcul` (décision Zoheir).

## 2026-12-11 (238) — Figure `HeatPort` / `SurfaceResistance` / `FixedHeatFlow`

- **Unité.** `reseau_thermique`, section « Paramètres à personnaliser » (les trois classes n'avaient que table et pièges).
- **Fait.** `001_reseau_thermique_ports_flux_impose.svg` : à gauche, températures lues à chaque `HeatPort` à travers la paroi de l'exemple (films en `SurfaceResistance` 1/23 et 1/8) : 91,50 W et −10,00 / −9,60 / −8,29 / 18,62 / 18,86 / 20,00 °C, identiques à la page ; à droite, `FixedHeatFlow` de 0 à 500 W sur la face intérieure pour R_si 0,125 et 0,25 (face à 24,87 et 29,38 °C sous 500 W ; déperdition 91,50 → 110,57 W et 88,14 → 124,87 W). Fonction ajoutée à `generate_model_plots.py`.
- **Banc.** page cran 5. **Build.** 0 warning. **F6.** écriture toujours en attente (mémoire basse, 1,6 Go libres).
- **Suivant.** F6 à réécrire puis commit côté lib ; `noyau_calcul` (décision Zoheir).

## 2026-12-12 (239) — K5 : figure période de référence / période de suivi (IPMVP)

- **Unité.** `007-ipmvp/exemples` (option C), item K5 repris : le chantier « une figure par classe » est terminé hors `noyau_calcul`.
- **Fait.** `007_ipmvp_reference_suivi.svg` (fonction `generate_ipmvp_reference_suivi_plot`) : relevés mensuels de l'exemple, modèle de référence ajusté sur 47 mois (mars 2018 exclu, 57 970 kWh), prolongé sur les DJU du suivi ; zone d'économie ; nuage consommation / DJU avec la droite `7 751 + 53,36 × DJU`. Sommes contrôlées par `assert` contre `df_savings` : 355 534 kWh relevés, 423 204,74 kWh prédits, 15,99 % (valeurs de la page). Rendu relu sur aperçu PNG (légende sortie du graphe, étiquettes de période en bas).
- **Banc.** page cran 5. **Build.** 0 warning.
- **Quota.** Semaine renouvelée le 2026-12-12 à 01:00, jour 1 : règle normale (arrêt à 90 % du budget du jour).
- **Suivant.** K5 : `008-meteo/degres_jours` (pas de figure), puis achat d'énergie, CEE.

## 2026-12-12 (240) — K5 : DJU COSTIC selon l'amplitude du jour

- **Unité.** `008-meteo/degres_jours` (aucune figure jusqu'ici), section « Exemple : trois journées types ».
- **Fait.** `008_dju_costic_amplitude.svg` (fonction `generate_dju_costic_plot`) : DJU de chauffage (base 18 °C) et de rafraîchissement (base 23 °C) rendus par `DJU_costic` selon Tm, pour des amplitudes de 4, 10 et 20 K, contre la moyenne simple ; les trois journées de l'exemple redonnent 12,000 / 4,589 + 0,0244 / 4,0000. Rendu relu sur aperçu PNG.
- **Banc.** page cran 5. **Build.** 0 warning.
- **Suivant.** K5 : achat d'énergie (composantes d'une facture), puis CEE.

## 2026-12-12 (241) — K5 : composantes de la facture gaz T4

- **Unité.** `010-achat-energie/contrat_gaz` (aucune figure), section 4.1.
- **Fait.** `010_facture_gaz_composantes.svg` (fonction `generate_facture_gaz_plot`) : sortie de `ATR_calculation.plot()` enregistrée **sans retouche** pour la facture de l'exemple ; 93 603,98 / 34 590,92 / 12 051,91 EUR, total 140 246,81 EUR HT contrôlé par `assert` (valeur de la page). Format anglais des montants de la lib signalé dans la légende. Avertissement `plt.show()` sous Agg masqué dans la fonction.
- **Banc.** page cran 5. **Build.** 0 warning.
- **Suivant.** K5 : `prix_spot_prevision` (aucune figure), puis CEE.

## 2026-12-12 (242) — K5 : prix spot prévu contre réel ; page réalignée sur VB78

- **Unité.** `010-achat-energie/prix_spot_prevision`.
- **Fait.** `010_prix_spot_prevision_jour.svg` (fonction `generate_prix_spot_jour_plot`) : prévision `DayAheadPrice` du 10/06/2026 contre le prix réel, six heures choisies en vert ; moyenne prévue 43,45, réelle 33,49, heures choisies −0,04 EUR/MWh (valeurs de la page, `assert`). Le banc avait **reculé au cran 1** : la lib (VB78, 2026-12-11) refuse maintenant un facteur négatif, le bloc « signe faux : accepté » levait `SpotPriceError`. Bloc réécrit en refus exécuté + `out_of_range_share` pour 1,5 et 2,0 (20 % et 83 %). Piège « série modifiée sur place » retiré : la série doublée est relue (86,91 EUR/MWh), vérifié par exécution. BUGS_LIB : entrée `SpotPriceFR` passée à « partiellement corrigé » (constats 2 et 3 corrigés, constat 1 atténué par l'option `distribution='quantiles'`).
- **Banc.** page revenue au cran 5. **Build.** 0 warning.
- **Suivant.** Décrire l'option `distribution='quantiles'` de VB78 dans la page (gain sous 40 EUR/MWh) ; K5 : CEE.

## 2026-12-12 (243) — `AnnualHourlyPrice(distribution='quantiles')` décrit (VB78)

- **Unité.** `010-achat-energie/prix_spot_prevision`, section « Peut-on s'y fier pour un investissement ? » et table « Personnaliser ».
- **Fait.** Variante exécutée : même test (2025 prévue avec la météo de 2024, prix par mois réels), `'median'` contre `'quantiles'` : erreur horaire 25,9 → 27,3 EUR/MWh ; gain par MW sous 40 EUR/MWh 54 → 77 kEUR (87 réels), sous 20 EUR/MWh 14 → 28 (31 réels). Cas inverse de 2026 cité depuis la docstring de la classe (38,9 contre 46,5 pour 65,6 réels), sans recommandation tranchée. `distribution` et `quantile_months` ajoutés à la table des réglages.
- **Banc.** page cran 5. **Build.** 0 warning.
- **Suivant.** K5 : CEE.

## 2026-12-12 (244) — État par classe réécrit (F6)

- **Fait.** Réécriture de l'état par classe demandée par Zoheir (« oui », 2026-12-12), arrêtée par mémoire basse en 235 : ✅ 320 complète ; 🟡 56 partielle ; ❌ 55 absente ; 54 sans objet (✅ 260 à l'itération 234). Aucun recul. Fichier commité côté bibliothèque (`sprint/`).
- **Décision.** Zoheir accepte d'illustrer les classes de `noyau_calcul` (`energysystemmodels.*`) : ajoutées à la file, après K5 (CEE).
- **Suivant.** K5 : CEE ; puis `noyau_calcul`.

## 2026-12-12 (245) — K5 : rentabilité d'un projet (flux cumulés, VAN, TRI)

- **Unité.** `011-cee/rentabilite_projet` (aucune figure).
- **Fait.** `011_rentabilite_flux_van.svg` (fonction `generate_rentabilite_projet_plot`) : cumul brut et actualisé à 8 % (calculé par `npv` sur les flux tronqués), VAN selon le taux demandé de 0 à 25 % ; `assert` sur les valeurs de la page (VAN 46 952 €, TRI 15,8 %, retour brut 5,6 ans). Lu sur la courbe : cumul actualisé positif à la 8e année. Rendu relu sur aperçu PNG.
- **Banc.** page cran 5. **Build.** 0 warning.
- **Suivant.** K5 : pages de fiches CEE (principe : schéma du calcul de la prime ?) ; puis `noyau_calcul`.

## 2026-12-12 (246) — K5 clos : schéma de principe du calcul CEE

- **Unité.** `011-cee/principe`.
- **Fait.** `schema_cee_principe.svg` (fonction `generate_cee_principe_schema`) : fiche et date → version en vigueur (A14-1) → forfait × paramètres (1 930,0 MWh cumac) → bonification art. 4 (× 2, 3 860,0) → prix interne 5 €/MWh cumac (9 650 €), nombres recalculés par `calcul_CEE` et contrôlés par `assert`. Avertissement `DebutNonEtabliWarning` de la bonification 4, absent de la page, ajouté au texte avec son message exact. Rendu relu sur aperçu PNG (texte recadré dans les boîtes).
- **Banc.** page cran 5. **Build.** 0 warning.
- **ROADMAP.** K5 `fait`.
- **Suivant.** Figures des classes de `noyau_calcul` (décision de Zoheir du 2026-12-12).

## 2026-12-12 (247) — K6 : figure du noyau de calcul (rejeu en lot)

- **Unité.** `noyau_calcul` (38 classes `energysystemmodels.*`, une seule page).
- **Fait.** `noyau_calcul_lot_vanne_ta.svg` (fonction `generate_noyau_calcul_lot_plot`), dans l'introduction : la scène livrée « Pompe et vanne d'équilibrage » recalculée par `service.solve` pour 0,5 à 4 tours de la vanne TA STAD-DN50 ; 8 calculs `converged` (`assert`) ; débit 3,36 → 20,18 m³/h, Δp vanne 164,9 → 39,0 kPa, HMT 43,23 → 30,38 m ; points de fonctionnement face aux 3 points de courbe saisis (2/15/30 m³/h). Valeurs à 4 tours = sortie réelle de la page (`assert`).
- **Banc.** page cran 5. **Build.** 0 warning. **F6 à sec.** ✅ 321 ; les 38 classes du noyau perdent « illustration » de leur manque (reste « encadré Validation »).
- **Suivant.** K6 : encadré Validation de `noyau_calcul`.

## 2026-12-12 (248) — K6 clos : encadré Validation du noyau de calcul

- **Unité.** `noyau_calcul`.
- **Fait.** `.. admonition:: Validation`, avec les tests relancés (tous verts) : EPANET 2 Net1/Net2/Net3 (`test/Reference/test_epanet_net1_net2_net3.py`, 5 passés ; écarts 0,01/0,06/0,064 % et 7/3,5/15 mm), Menon 2010 éq. 2.38 (`test_hazen_williams_menon.py`, 9 passés, 2e-3), façade = appel direct (`test_service_facade.py`, 33 passés), scènes de « 3 - Hydraulique » (`test_examples_hydrauliques_valides.py`, 32 passés), noyaux = composants (`test_singularity_backend_kernels.py` + `test_hydraulic_kernels.py`, 47 passés). Vérifié avant d'écrire : EPANET et Menon exercent `HydraulicNetwork`, que `adapters/nodal_network.py` construit et résout — dit tel quel dans l'encadré.
- **Banc.** page cran 5. **Build.** 0 warning. **F6 à sec.** ✅ 359 ; 🟡 17 ; ❌ 55 ; 54 sans objet ; aucun recul.
- **ROADMAP.** K6 `fait`.
- **Suivant.** Réécrire le fichier d'état par classe côté bibliothèque, puis les 17 partielles restantes.

## 2026-12-12 (249) — K7 : encadré Validation de la propagation de pression

- **Unité.** `004-hydraulic/propagation_pression` (`PropagationScheduler`, `TwoPortPressureMixin`, `propagation_context`).
- **Fait.** État par classe réécrit côté bibliothèque (7a7d8238 : ✅ 359). Encadré Validation : mécanisme sans référence publiée, dit tel quel ; contrôles cités après relance (tous verts) : `test_pressure_propagation.py` (13), `test_backend_series_propagation.py` (3 ; aspiration à 1 Pa, HMT à 0,1 bar), `test_etat_global_par_thread.py` (7 ; `test_l_ordonnanceur_est_propre_au_thread`).
- **Banc.** page cran 5. **Build.** 0 warning. **F6 à sec.** ✅ 362 ; 🟡 14 ; aucun recul.
- **Suivant.** K7 : 14 partielles (voir ROADMAP).

## 2026-12-12 (250) — K7 : figure de la page dimensionnement des vannes

- **Unité.** `004-hydraulic/dimensionnement_vannes` (`OutOfRangeError`, `UnknownConstantError` ; page sans figure).
- **Fait.** `004_vanne_dp_max_temperature.svg` (fonction `generate_control_valve_dpmax_plot`) : `dp_max_liquid` sous 6 bar de 20 à 150 °C (pv CoolProp), FL 0,90 et 0,55 de la page, ligne des 3 bar demandés ; `assert` sur 2,83 et 1,06 bar à 130 °C (sortie réelle de la page). Lu : soupape 4,84 bar à 20 °C, sous 3 bar dès 128 °C ; papillon au plus 1,81 bar.
- **Banc.** page cran 5. **Build.** 0 warning. **F6 à sec.** ✅ 364 ; 🟡 12 ; aucun recul.
- **Suivant.** K7 : `date_validite` (CEE) et `openweathermap`, pages sans figure.

## 2026-12-12 (251) — K7 : fiches CEE applicables dans le temps

- **Unité.** `011-cee/date_validite` (`FicheNonApplicableWarning`, `VersionFicheWarning` ; page sans figure).
- **Fait.** `011_cee_fiches_applicables.svg` (fonction `generate_cee_fiches_applicables_plot`) : `fiches_applicables` au 1er de chaque mois, 2015-2026, total et industrie ; `assert` sur 199 / 214 / 32 de la page. Lu : maximum 232 au 01/01/2025 ; le 29/10/2026, 27 fiches cessent de s'appliquer (214 → 187, jour exact recherché jour par jour) ; 185 au 01/12/2026, dont 26 en industrie.
- **Banc.** page cran 5. **Build.** 0 warning. **F6 à sec.** ✅ 366 ; 🟡 10 ; aucun recul.
- **Suivant.** K7 : `openweathermap` (`MissingApiKeyError`).

## 2026-12-12 (252) — K7 : schéma d'appel OpenWeatherMap ; clé envoyée en http

- **Unité.** `008-meteo/openweathermap` (`MissingApiKeyError` ; page sans figure).
- **Fait.** `schema_openweathermap_appel.svg` (fonction `generate_openweathermap_schema`) : clé (variable d'environnement → `config.ini` → `MissingApiKeyError`), requête, réponse K/hPa, conversion (−273,15 ; ×100), tableau ; relevé dans `get_weather.py` et `OpenWeatherMap_call_location.py`, `assert` sur `ENV_API_KEY` et la classe d'erreur. Pas de courbe : l'exemple de la page fonctionne sur une réponse construite, une courbe montrerait des données inventées. Défaut trouvé en lisant le code : requête en `http://`, clé en clair → BUGS_LIB (ouvert) et piège ajouté à la page.
- **Banc.** page cran 5. **Build.** 0 warning. **F6 à sec.** ✅ 367 ; 🟡 9 ; aucun recul.
- **Suivant.** K7 : pinch (`HenCostModel`, `UtilitySpec`, `IsothermalStreamError` — pages de doc seulement, module non modifié), `UnknownHumidGasSpeciesError`, `registry`, `old/*`.

## 2026-12-12 (253) — K7 : point de rosée des fumées ; 0,0 °C pour un gaz sec

- **Unité.** `ports_connexions` (`UnknownHumidGasSpeciesError` : manquaient figure et encadré Validation). Pinch (`HenCostModel`, `UtilitySpec`, `IsothermalStreamError`) laissé : consigne de Zoheir (PinchAnalysis validé, passer à autre chose).
- **Fait.** `ports_fumees_point_rosee.svg` (fonction `generate_fumees_point_rosee_plot`) dans la section « Éprouver le modèle » : `T_condensation` du port (formule de type Tetens, `FluidPort.py` l. 829-838) contre Tsat CoolProp à p_H2O, 0,2 à 30 % de vapeur ; écart au plus 0,026 K au-dessus de 611 Pa ; `assert` sur 52,84 °C de l'exemple. Encadré Validation (comparaison CoolProp, cp/λ/μ non confrontés, dit). Défaut trouvé : gaz sec ou p_H2O ≤ 610,78 Pa → `T_condensation = 0.0` (0,4 % : CoolProp −5,52 °C) → BUGS_LIB (ouvert), texte de la page.
- **Banc.** page cran 5. **Build.** 0 warning. **F6 à sec.** ✅ 368 ; 🟡 8 ; aucun recul.
- **Suivant.** K7 : `registry.Citation`/`Source` (page `api`), puis `old/*` des CTA.

## 2026-12-12 (254) — K7 : registre des sources ; recul de la page api rattrapé

- **Unité.** `api` (`registry.Citation`, `registry.Source`).
- **Constat.** Banc de la page au cran 2 (recul) : le registre de la bibliothèque compte 146 sources (141 publiées). Sortie recalée par exécution.
- **Fait.** `api_registre_sources.svg` (fonction `generate_registre_sources_plot`) : sources par décennie, détenues ou non ; 5 sans année (`year = 0`) non tracées, nommées dans la légende. Encadré Validation : `test_registre_chemins_sources.py` (14 verts) et 132/132 chemins trouvés sur le disque au tracé.
- **Banc.** page cran 5 (était 2). **Build.** 0 warning. **F6 à sec.** ✅ 370 ; 🟡 6 ; aucun recul.
- **Risque noté.** D'autres pages peuvent avoir reculé de la même façon (bibliothèque modifiée par une autre session) : banc complet à relancer quand la mémoire le permet.
- **Suivant.** K7 : `old/*` des CTA (sans exemple exécuté) ; puis banc complet.

## 2026-12-12 (255) — Banc complet arrêté par mémoire basse

- **Fait.** `banc_doc.py --all` lancé (1,9 Go libres) pour chercher d'autres reculs du type de la page `api` ; arrêté par le système (mémoire basse) après 28 pages, **aucun recul** parmi elles ; `banc_doc.json` inchangé. Non relancé (accord de Zoheir requis).
- **Suivant.** K7 : `old/*` des CTA ; banc complet quand Zoheir le relance.

## 2026-12-12 (256) — K7 clos : anciennes versions des CTA « sans objet »

- **Unité.** `old/AirMix.Object`, `old/FreshAir.Object`, `old/Humidifier.Object` (`003-ahu_modules/composant_anciennes_versions`).
- **Décision.** Pas d'exemple ni de figure : ces modules sont remplacés et absents du paquet PyPI (dossiers `Old` sans `__init__.py`, revérifié) ; la page le dit et renvoie aux modules actuels. Les documenter comme utilisables serait faux.
- **Fait.** Règle ajoutée à `tools/etat_doc_par_classe.py` : une classe `old/*` citée par une page → « Sans objet — ancienne version remplacée, absente du paquet PyPI ; signalée comme telle dans `<page>` » (verdict ordinaire si aucune page ne la cite). Fichier d'état réécrit côté bibliothèque.
- **Mesuré.** ✅ 370 ; 🟡 3 (pinch, laissées) ; ❌ 55 ; 57 sans objet ; aucun recul.
- **ROADMAP.** K7 `fait`.
- **Suivant.** ❌ 55 classes absentes : les relever et les trier (documentables / sans objet), une page à la fois.

## 2026-12-12 (257) — K8 ouvert : anciennes batteries `AHU/Coil/old`

- **Unité.** `old/CoolingCoil`, `old/CoolingCoil_Expert`, `old/CoolingCoil_Sensible`, `old/CoolingCoil_Tc`, `old/HeatingCoil` (❌, aucune page ne les citait).
- **Vérifié avant d'écrire.** `AHU/Coil/old` sans `__init__.py` ; `find_packages(where="src")` ne rend que `AHU.Coil` ; aucun module de `src/` ni de `test/` ne l'importe ; fichiers différents des modules actuels de même nom.
- **Fait.** Section « Batteries — dossier `AHU/Coil/old` » dans `003-ahu_modules/composant_anciennes_versions` (renvoi à `batteries`). Les 5 passent « sans objet » par la règle de l'it. 256.
- **Banc.** page cran 0 (prose, inchangé). **Build.** 0 warning. **F6.** ✅ 370 ; 🟡 3 ; ❌ 50 ; 62 sans objet ; aucun recul ; fichier écrit côté bibliothèque.
- **Suivant.** K8 : infrastructure interne d'`energysystemmodels` (tri).

## 2026-12-12 (258) — K8 : classes internes du noyau décrites

- **Unité.** 32 classes ❌ d'`energysystemmodels` (`results`, `compiler`, `planning`, `execution`, `solver`, `runtime`, `nodal_network`, `legacy_pyqt`, `branch_equivalent`, `base`).
- **Fait.** Section « Sous le service : les classes du noyau » dans `noyau_calcul` : exemple exécuté `results.SolveRequest.create(modele)` → `adapters.NodalNetworkSolver().solve` → `SolveResult converged 0.0`, 10 `ComponentResult` ; table des rôles relevés dans les sources (docstrings et code : `ValidationSolver` compile et parcourt le plan sans calculer ; `SolveStatus` dont `failed` ; `BranchEquivalent` : Kv et puissance des éléments passifs).
- **Écueil.** Première écriture `from energysystemmodels.results import …` : banc au cran 1, `API_FICTIVE` contient `"energysystemmodels."` (règle du 2026-07-08, antérieure au paquet). Réécrit avec les noms publics (`from energysystemmodels import adapters, results`, `NodalNetworkSolver` dans `adapters.__all__`) ; banc non assoupli.
- **Banc.** page cran 5. **Build.** 0 warning. **F6.** ✅ 402 ; 🟡 3 ; ❌ 18 ; 62 sans objet ; aucun recul.
- **Suivant.** K8 : 18 restantes (classes privées `_…`, `SingularLossBase`, `SingularityKernel`, auxiliaires HEN/pinch laissées).

## 2026-12-12 (259) — K8 clos : classes internes « sans objet », SingularityKernel décrit

- **Unité.** 18 classes ❌ restantes.
- **Fait.** Règle ajoutée à `tools/etat_doc_par_classe.py` : une classe ❌ dont le nom ou le module commence par « _ » (convention Python : interne) → « Sans objet — classe interne… » ; jamais appliquée à une classe qu'une page cite. 13 classes concernées (dont `_singular_base.SingularLossBase`, que `005-aeraulic/effet_systeme` présente déjà comme base interne, et `calculation_optimal_HEN._StagewiseModel`, sans toucher au pinch). `hydraulic.SingularityKernel` (base de 7 noyaux de singularités, vitesse de référence publiée sous `velocity`, lu dans `kernels/hydraulic.py`) ajouté au tableau de `noyau_calcul`.
- **Banc.** `noyau_calcul` cran 5. **Build.** 0 warning. **F6.** ✅ 403 ; 🟡 3 ; ❌ 4 ; 75 sans objet ; aucun recul. Les 7 restantes (🟡 3 + ❌ 4) sont toutes pinch : laissées (consigne du 2026-12-01).
- **ROADMAP.** K8 `fait`.
- **Suivant.** Plus d'item ouvert hors pinch et hors G4/F10 (bloqués côté bibliothèque) : relire la feuille de route pour le prochain chantier ; banc complet à relancer avec l'accord de Zoheir.

## 2026-12-12 (260) — Cliquet : un nom faux de `api.rst` remplacé par le comportement réel du registre

- **Unité.** `docs/source/api.rst`, piège « une ``Source`` ne se modifie pas » (section du registre des sources).
- **Constat.** `tools/cliquet_noms.py` (lancé en début d'itération) : **1 nom faux** — `api.rst:236` citait `FrozenInstanceError`, absent du code de la bibliothèque ; la page écrivait aussi `get_source(...).year = 2022`, une méthode inventée. Exit 1.
- **Vérifié avant d'écrire.** `ThermodynamicCycles/References/registry.py` : `@dataclass(frozen=True)` sur `Source` (l. 104) et `Citation` (l. 121) ; `UnknownSourceError(KeyError)` (l. 100). Geste exécuté (PYTHONPATH vers `src`) : `Source.year = 2022` → `dataclasses.FrozenInstanceError: cannot assign to field 'year'` ; `get_source("aucune_source")` → `ThermodynamicCycles.References.registry.UnknownSourceError` (hérite de `KeyError`), message listant les sources connues.
- **Fait.** Piège réécrit : exemple copiable (format de `quickstart.rst` : à quoi ça sert → exemple → sortie réelle), sortie collée telle quelle, et refus d'une clé inconnue documenté (il ne l'était pas). Aucun nom inventé : `FrozenInstanceError` reste cité, mais comme **sortie réelle** d'un `except`.
- **Banc.** `api.rst` cran 5 (15 blocs, inchangé). **Cliquet.** 0 nom faux, 18 absences dites, exit 0. **Build.** `sphinx -W` rc 0. **F6.** ✅ 403 ; 🟡 3 ; ❌ 4 ; 75 sans objet ; 0 verdict changé.
- **Banc complet.** Relancé (`--all`, tâche de fond, `PYTHONIOENCODING=utf-8`) : voir l'entrée suivante pour son issue ; l'état `banc_doc.json` de cette itération est celui du `--page api.rst`.
- **Suivant.** Banc complet (`--all`) à conduire jusqu'au bout machine peu chargée : aucun recul de cran toléré ; puis reprendre les « comportements à dire au lecteur » de la feuille de route, section par section.

## 2026-12-12 (261) — Banc complet : 302 pages mesurées, deux reculs expliqués et résorbés (compteurs périmés)

- **Unité.** Banc complet (`tools/banc_doc.py --all`), relancé en début de session comme le demandait la fiche de reprise.
- **Mesuré.** Les 302 pages passent, sans arrêt mémoire. **Deux reculs** : `api.rst` et `gui_tools.rst`, cran 5 → 2, motif « ligne publiée absente de la sortie réelle ». Ce ne sont pas des erreurs de code : des compteurs que la bibliothèque a fait bouger (registre 146 → 151 sources, 5 non détenues, 135 chemins tous trouvés ; palette 185 → 194 éléments, 194 opcodes).
- **Fait.**
  - `api.rst` : sortie réelle `151 sources, 5 non détenues : …` ; légende et encadré Validation `135 chemins renseignés sur 151 sources` ; figure `api_registre_sources.svg` **régénérée** par `generate_registre_sources_plot()` (elle portait 146/132 en dur et contredisait la page).
  - `gui_tools.rst` : sortie réelle `194 éléments dans la palette` et renvoi `interface/noeuds` aligné.
- **Banc.** `--page api.rst --page gui_tools.rst` : **cran 5** pour les deux, exit 0. **Cliquet.** 0 nom faux. **Build.** `sphinx -W` rc 0. **F6.** ✅ 403 ; 🟡 3 ; ❌ 4 ; 75 sans objet.
- **Note d'état.** Pendant ce banc, une autre session modifie la bibliothèque sans commit (`src/ThermodynamicCycles/References/registry.py`, `calc_conf.py`, `calc_drag_listbox.py`, nœuds et scènes de cristalliseur) : elle est en lecture seule pour cette boucle, mais ses changements font bouger les compteurs des pages — d'où ces deux reculs, et pourquoi la règle « au banc, la bibliothèque a raison » reste la bonne.
- **Suivant.** Banc complet vert (à reconfirmer après la prochaine livraison de la bibliothèque) ; puis section « Comportements à dire au lecteur » de la feuille de route, un comportement par itération.

## 2026-12-15 (262) — Cliquet : `PinchAnalysis.Object` (chemin faux) remplacé par le chemin réel

- **Unité.** `docs/source/006-pinch_analysis/validations.rst`, tableau des validations, ligne Linnhoff & Hindmarsh 1983.
- **Constat.** `tools/cliquet_noms.py` (lancé en début d'itération) : **1 nom faux** — `006-pinch_analysis/validations.rst:28` citait `PinchAnalysis.Object` ; le paquet `PinchAnalysis` n'expose pas `Object` (`__init__.py` vide). Exit 1. Rien d'autre n'a bougé depuis l'it. 261 : banc complet 307/307 pages, 154 cran 5 / 153 cran 0, aucun recul.
- **Vérifié avant d'écrire.** `src/PinchAnalysis/PinchAnalysis.py` : `Object` existe dans le module `PinchAnalysis.PinchAnalysis` (les autres pages l'importent par `from PinchAnalysis import PinchAnalysis` puis `PinchAnalysis.Object(df)` ; `interface/noeuds.rst` cite déjà `PinchAnalysis.PinchAnalysis`).
- **Fait.** `validations.rst:28` : `PinchAnalysis.Object` → `PinchAnalysis.PinchAnalysis.Object`. Aucun autre changement. Le cliquet ne permet pas de déclarer ce nom dans `ABSENTS_DITS` (il n'est pas cité pour dire qu'il n'existe pas, il est censé exister).
- **Banc.** `--page docs/source/006-pinch_analysis/validations.rst` : cran 0 (page de prose, 0 bloc), exit 0. Complet `--resume` : 307/307 pages mesurées, 154 cran 5 / 153 cran 0, aucun recul. **Cliquet.** 3861 citations, 1361 noms distincts, 307 pages : **0 nom faux**, 18 absences dites, exit 0. **Build.** `sphinx -W --keep-going -q` rc 0. **F6.** ✅ 406 ; 🟡 1 ; ❌ 3 ; 75 sans objet — 0 verdict changé (état écrit dans `EnergySystemModels/sprint/sources-a-fournir-et-etat-doc-fr-par-classe-2026-12-05.md/.html`).
- **Note d'état.** Index pré-stagé par une autre session (fichiers `scratchpad/*` et `inventaire_modeles.json`) : commit par pathspec uniquement. Items encore ouverts (G4, F10) bloqués hors de ce dépôt : G4 attend des scènes PyqtSimulator absentes (`hydrogene_piles`, `dessalement_evaporation`, `echangeur_tubes_segmentes` : aucun JSON de scène correspondant dans `src/PyqtSimulator/json`, 170 JSON présents, dont 118 pages `interface/scenes` déjà couvertes).
- **Suivant.** Prochaine itération : relire la feuille de route ; aucun item ouvert hors G4/F10 (bloqués côté bibliothèque) — vérifier si de nouvelles scènes ou classes ont été livrées côté bibliothèque, sinon banc complet à reconfirmer et « comportements à dire au lecteur » (section par section).

## 2026-12-17 (263) — Figure : UA du double tube selon le débit, et la bande refusée du VDI

- **Unité.** `002-thermodynamic_cycles/echangeur_double_tube` (cran 5, aucune figure).
- **Fait.** Figure `002_double_tube_ua_debit.svg` (fonction `generate_double_tube_plot`, `docs/generate_model_plots.py`) : rejoue l'exemple de la page (tube inox 16/20 mm dans 32 mm, 6 m, eau 80 °C / 0,3 kg/s contre eau 15 °C) et fait varier le débit froid. Laminaire annulaire sous 0,107 kg/s, turbulent au-dessus de 0,464 kg/s ; **entre les deux, `VDIRangeError`** (2 300 < Re* < 10 000 non couvert par le VDI L1.2). `assert` sur UA = 703,8 W/K à 0,4 kg/s (valeur de la page) et sur le refus (`VDIRangeError`) à 0,10 et 0,30 kg/s. Le modèle refuse, il ne faut pas le contourner : dit dans la légende.
- **Banc.** `--page docs/source/002-thermodynamic_cycles/echangeur_double_tube.rst` : cran 5, figure détectée, 4 blocs, aucun recul (307/307 pages, 154 cran 5). **Cliquet.** 3861 citations, **0 nom faux**, 18 absences dites. **Build.** `sphinx -W --keep-going -q` rc 0.
- **Suivant.** Les 14 pages cran 5 restantes sans figure (pages CEE : pas de composant à tracer ; `quickstart`, `nomenclature` : pages transverses) — ou G4 si la bibliothèque livre les scènes manquantes.

## 2026-12-17 (264) — Figure : chaleur récupérable et surface selon le pincement

- **Unité.** `002-thermodynamic_cycles/echangeur_pincement` (cran 5, aucune figure).
- **Fait.** Figure `002_pinch_balance_pincement.svg` (`generate_pinch_balance_plot`) : gaz chauds d'une installation à l'ammoniac (110 °C, condensation 35 °C, 0,1 kg/s) contre eau 15 °C / 0,8 kg/s, U = 800 W/m².K, pincement de 0,5 à 20 K. Double axe : puissance récupérée (gauche) et surface (droite) ; puissance décroissante vérifiée par `assert` ; bascule de la position du pincement `internal` → `hot_outlet` entre 18 et 20 K, mesurée puis vérifiée par `assert` sur les extrémités. Légende : 20 → 1 K multiplie la puissance par 4 (20,9 → 84,7 kW), la surface passe de 0,6 à 14,5 m².
- **Banc.** `--page docs/source/002-thermodynamic_cycles/echangeur_pincement.rst` : cran 5, 4 blocs, 0 recul (307/307, 154 cran 5). **Cliquet.** 3861 citations, **0 nom faux**. **Build.** `sphinx -W --keep-going -q` rc 0.
- **Suivant.** `002-thermodynamic_cycles/refrigerant_transcritique` (cran 5 sans figure).

## 2026-12-17 (265) — Figure : pression optimale du CO2 transcritique selon tc

- **Unité.** `002-thermodynamic_cycles/refrigerant_transcritique` (cran 5, aucune figure).
- **Fait.** Figure `002_transcritical_co2_popt.svg` (`generate_transcritical_co2_plot`) : variante de la page (te = -5 °C, tc 32 → 48 °C) tracée en courbe, kc nul (rendement constant) contre kc = 0,2 K/C ; traits au point critique (31 °C) et à 120 bar (borne haute du domaine Liao 2000). `assert` sur les quatre valeurs publiées : 80,16 / 125,87 bar (kc nul) et 78,33 / 109,59 bar (kc 0,2).
- **Banc.** `--page …/refrigerant_transcritique.rst` : cran 5, 3 blocs, 0 recul. **Cliquet.** 0 nom faux. **Build.** rc 0.
- **Suivant.** `002-thermodynamic_cycles/refrigeration` (cran 5, 6 blocs, sans figure).

## 2026-12-17 (266) — Figure : chambre froide tout-ou-rien, T(t) et commande sur 6 h

- **Unité.** `002-thermodynamic_cycles/refrigeration` (cran 5, aucune figure).
- **Fait.** Figure `002_refrigeration_bangbang.svg` (`generate_refrigeration_bangbang_plot`) : simulation de couplage de la page rejouée (tank 60 L, 2 000 W d'apports, groupe 3 000 W, seuils −39 / −40 °C, pas 30 s, départ −25 °C sur 6 h). Deux panneaux : T(t) avec les deux seuils en pointillé, et l'état du groupe (arrêt/marche). `assert` sur la température finale −39,95 °C (valeur publiée).
- **Banc.** `--page …/refrigeration.rst` : cran 5, 6 blocs, 0 recul. **Cliquet.** 0 nom faux. **Build.** rc 0.
- **Suivant.** `003-ahu_modules/air_humide` (cran 5 sans figure, 5 blocs).

## 2026-12-17 (267) — Figure : diagramme psychrométrique tracé par AHU.air_humide

- **Unité.** `003-ahu_modules/air_humide` (cran 5, aucune figure).
- **Fait.** Figure `003_air_humide_psychrometrie.svg` (`generate_air_humide_plot`) : `w` contre `T_db` pour RH 100 / 50 / 20 %, calculées par `Air_w` ; rond rouge 25 °C / 50 % à 101 325 Pa (9,88 g/kg), losange vert à 84 560 Pa (11,88 g/kg). `assert` sur les deux valeurs publiées.
- **Banc.** `--page …/air_humide.rst` : cran 5, 5 blocs, 0 recul. **Cliquet.** 0 nom faux. **Build.** rc 0.
- **Suivant.** Les 10 pages restantes sans figure : pages CEE (pas de composant), `quickstart`, `usage/section-6-autres`, `006-pinch_analysis/limites` — à trier.

## 2026-12-17 (268) — F9 : les 32 scènes livrées depuis le 10/12 reçoivent leur page

- **Unité.** `tools/scenes_exemple.py` (F9) relancé : la bibliothèque a livré **32 nouvelles scènes** `PyqtSimulator` dans `4 - Composants et utilites` (Haydary 2019, Turton 2018, Al-Malah 2017, Foo 2023, Aspen HYSYS/Plus, Kremser, cristalliseurs, réacteurs piston, décanteurs, distillation courte…) depuis la dernière génération du 10/12.
- **Fait.** 118 → **150 pages de scène** (`docs/source/interface/scenes/`), 32 SVG `scene_*.svg` ajoutés, `interface/scenes.rst` régénéré : **59 → 90 scènes validées par un exemple publié** sur 150. Les 71 pages existantes dont la mesure a changé sont rejouées : ajout du champ « Débit (kg/h) » dans les observations (contenu de la mesure) et date de relevé au 2026-12-17.
- **Banc.** `--static` : **339/339 pages** mesurées (307 + 32 pages de scène, cran 0 comme les 118 autres), **154 cran 5**, 0 recul. **Cliquet.** 3 862 citations, **0 nom faux**, 18 absences dites, 339 pages. **Build.** `sphinx -W --keep-going -q` rc 0.
- **Note.** 3 SVG `scene_*.svg` orphelins antérieurs (`scene_machine_frigorifique_arrange`, `scene_regulation_debit_pid`, `scene_bache_niveau`) — hors du périmètre de cette itération.
- **Suivant.** G4 toujours bloqué côté bibliothèque ; reste 10 pages sans figure (prose/annexes/CEE) ; F6 inchangé (1 🟡 pinch laissée, 3 ❌ pinch laissées).

## 2026-12-17 (269) — Figure : les grilles TURPE MUDT en courbe (2018 à 2026)

- **Unité.** `010-achat-energie/grilles_turpe` (cran 5, aucune figure ; 254 grilles TURPE listées, 237 ko).
- **Fait.** Figure `010_grilles_turpe_mudt.svg` (`generate_grilles_turpe_plot`) : lit `Facture/coefficients_elec.json` (comme la page), trace les **neuf grilles MUDT publiées** (BT < 36 kVA, contrat unique) : prix HP et HC en c€/kWh (axe gauche) et part puissance ``b`` en €/kVA/an (axe droit). `assert` sur les **9 dates et les 27 valeurs** de la table de la variante (3,88 → 5,09 c€/kWh HP ; 7,2 → 13,9 €/kVA/an). Légende : +31 % sur HP, +93 % sur ``b`` en sept ans.
- **Banc.** `--page …/grilles_turpe.rst` : cran 5, 3 blocs, 0 recul (339/339, 154 cran 5). **Cliquet.** 3 862 citations, **0 nom faux**. **Build.** `sphinx -W --keep-going -q` rc 0.
- **Suivant.** `010-achat-energie/exemples/exemple_bt_p36_cu_facture_reelle` (cran 5 sans figure) ou pages CEE (barèmes, pas de modèle à tracer).

## 2026-12-17 (270) — Figure : décomposition d'une facture réelle BT > 36 kVA CU

- **Unité.** `010-achat-energie/exemples/exemple_bt_p36_cu_facture_reelle` (cran 5, aucune figure).
- **Fait.** Figure `010_facture_reelle_decomposition.svg` (`generate_facture_reelle_decomposition_plot`) : rejoue l'exemple (contrat unique BT > 36 kVA CU, 140 kVA ×4, 9 337 kWh HPH + 1 405 kWh HCH, `facturation_fixe="mois"`, 32 jours). Deux panneaux : barres des quatre postes du TTC (fourniture 1 100,65 €, acheminement 951,55 €, taxes 331,25 €, TVA 476,69 € = 2 860,14 €) et barre empilée du détail acheminement+t taxes (CG 18, CC 24, CS fixe 205, CS variable 704, CTA 54, accise 277). `assert` sur les **5 montants publiés**. Légende : CS variable + CS fixe = 96 % de l'acheminement.
- **Banc.** `--page …/exemple_bt_p36_cu_facture_reelle.rst` : cran 5, 2 blocs, 0 recul (339/339). **Cliquet.** 3 862 citations, **0 nom faux**. **Build.** rc 0.
- **Suivant.** Pages CEE (barèmes, pas de modèle à tracer) ou `006-pinch_analysis/limites` — fin des pages de modèle sans figure.

## 2026-12-17 (271) — Figure : les 31 fiches CEE du secteur industrie en barres

- **Unité.** `011-cee/industrie` (cran 5, aucune figure).
- **Fait.** Figure `011_cee_industrie_fiches.svg` (`generate_cee_industrie_plot`) : rejoue les **31 appels `calcul_CEE`** de la page (engagement 2026-09-28, paramètres extraits mécaniquement du code de la page) et trace les montants en MWh cumac sur échelle log, du plus petit (IND-UT-140, 0,5) au plus grand (IND-UT-141, 43 000). `assert` sur 4 valeurs publiées. Légende : IND-UT-141 vaut 33 × la somme des dix plus petites (1 287 MWh cumac) — chiffre vérifié avant d'écrire (première affirmation « autant que les dix plus petites » était fausse, corrigée).
- **Banc.** `--page …/industrie.rst` : cran 5, 4 blocs, 0 recul (339/339). **Cliquet.** 3 862 citations, **0 nom faux**. **Build.** rc 0.
- **Suivant.** `011-cee/tertiaire` (cran 5 sans figure), puis `residentiel`, `agriculture`, `reseaux_transport`.

## 2026-12-17 (272) — Figure : les 54 fiches CEE du secteur tertiaire, colorées par famille

- **Unité.** `011-cee/tertiaire` (cran 5, aucune figure).
- **Fait.** Figure `011_cee_tertiaire_fiches.svg` (`generate_cee_tertiaire_plot`) : rejoue les **54 appels `calcul_CEE`** de la page, barres sur échelle log, **colorées par famille** (BAT-EN bleu, BAT-EQ vert, BAT-SE orange, BAT-TH rouge). `assert` sur 4 valeurs publiées (1 248 / 1 152 / 8 550 / 2,6 MWh cumac). Légende : BAT-EQ-131 (8 550) est plus de 3 000 fois BAT-TH-115 (2,6) — chiffre corrigé avant commit (première rédaction « mille fois » fausse).
- **Banc.** `--page …/tertiaire.rst` : cran 5, 7 blocs, 0 recul (339/339). **Cliquet.** 3 862 citations, **0 nom faux**. **Build.** rc 0.
- **Suivant.** `011-cee/residentiel` (cran 5 sans figure), puis `agriculture`, `reseaux_transport`.

## 2026-12-17 (273) — Figure : les 56 fiches CEE du secteur résidentiel, colorées par famille

- **Unité.** `011-cee/residentiel` (cran 5, aucune figure).
- **Fait.** Figure `011_cee_residentiel_fiches.svg` (`generate_cee_residentiel_plot`) : rejoue les **56 appels `calcul_CEE`** de la page, barres sur échelle log, colorées par famille (BAR-EN/EQ/SE/TH). `assert` sur 4 valeurs publiées (153 / 520 / 1 426,7 / 0,2 MWh cumac). Légende : le plus gros montant est **BAR-TH-170 (82 300 MWh cumac)**, plus de 400 000 fois le plus petit (BAR-SE-106, 0,2) — deux rédactions fausses corrigées avant commit (BAR-TH-178 puis « 7 000 fois »).
- **Banc.** `--page …/residentiel.rst` : cran 5, 6 blocs, 0 recul (339/339). **Cliquet.** 3 862 citations, **0 nom faux**. **Build.** rc 0.
- **Suivant.** `011-cee/agriculture` (cran 5 sans figure), puis `reseaux_transport`.

## 2026-12-17 (274) — Figure : les 25 fiches CEE du secteur agriculture, colorées par famille

- **Unité.** `011-cee/agriculture` (cran 5, aucune figure).
- **Fait.** Figure `011_cee_agriculture_fiches.svg` (`generate_cee_agriculture_plot`) : rejoue les **25 appels `calcul_CEE`** de la page, barres sur échelle log, colorées par famille (AGRI-EQ, AGRI-SE, AGRI-TH, AGRI-UT). `assert` sur 4 valeurs publiées (415 / 1 450 / 5 300 / 20 MWh cumac). Légende : AGRI-EQ-109 (5 300) est 265 fois AGRI-EQ-106 (20).
- **Banc.** `--page …/agriculture.rst` : cran 5, 6 blocs, 0 recul (339/339). **Cliquet.** 3 862 citations, **0 nom faux**. **Build.** rc 0.
- **Suivant.** `011-cee/reseaux_transport` (cran 5 sans figure) — dernière page CEE de fiches.

## 2026-12-17 (275) — Figure : les 47 fiches CEE réseaux & transports, colorées par famille

- **Unité.** `011-cee/reseaux_transport` (cran 5, aucune figure).
- **Fait.** Figure `011_cee_reseaux_transport_fiches.svg` (`generate_cee_reseaux_transport_plot`) : rejoue les **47 appels `calcul_CEE`** de la page, barres sur échelle log, colorées par famille (RES-CH, RES-EC, TRA-EQ, TRA-SE). `assert` sur 4 valeurs publiées (1 155 / 7 067 / 18 600 / 1,3 MWh cumac). Légende : TRA-EQ-101 (18 600) est plus de 14 000 fois TRA-SE-111 (1,3).
- **Banc.** `--page …/reseaux_transport.rst` : cran 5, 6 blocs, 0 recul (339/339). **Cliquet.** 3 862 citations, **0 nom faux**. **Build.** rc 0.
- **Suivant.** Les 5 pages sans figure restantes : `quickstart`, `006-pinch_analysis/limites` (annexe), `usage/section-6-autres` (renvois) — pages transverses, pas de modèle à tracer ; F6 et G4 inchangés.

## 2026-12-17 (276) — Figure : profil de température dans le mur composite (quickstart)

- **Unité.** `quickstart.rst` (page de référence, cran 5, aucune figure).
- **Fait.** Figure `quickstart_profil_mur.svg` (`generate_quickstart_mur_plot`) : rejoue le premier exemple de la page (mur 10 m², he=23, hi=8, Ti=20, Te=−10, parpaings 20 cm + polystyrène 5 cm + plâtre 2 cm) et sa variante à 12 cm. Trace la température à travers les couches (points du `df`) pour les deux murs, avec la ligne du point de rosée. `assert` sur R 2,018 → 4,351 m².K/W, flux 148,66 → 68,94 W et −53,6 %. Légende corrigée avant commit : le passage au-dessus de 0 °C se fait **dans l'isolant** (entre −7,2 et 17,5 °C), pas à la sortie des parpaings.
- **Banc.** `--page …/quickstart.rst` : cran 5, 5 blocs, 0 recul (339/339). **Cliquet.** 3 862 citations, **0 nom faux**. **Build.** rc 0.
- **Suivant.** Les 2 pages restantes sans figure (`006-pinch_analysis/limites` annexe, `usage/section-6-autres` renvois) — pas de modèle à tracer ; F6 et G4 inchangés.

## 2026-12-17 (277) — Figure : GCC des cas limites (seuil contre pincement unique)

- **Unité.** `006-pinch_analysis/limites` (annexe pinch, cran 5, aucune figure).
- **Fait.** Figure `006_pinch_limites_gcc.svg` (`generate_pinch_limites_plot`) : les **deux cas limites publiés** de la page, en deux panneaux : le problème à **seuil** (GCC qui s'arrête à l'extrémité, Qh,min = 0, Qc,min = 170 kW) et le **pincement unique** (zéro à 110 °C, Qh,min = 170, Qc,min = 60 kW). Lue depuis `PinchAnalysis.Object.GCC` (T_shifted, cumulative_delta_H). `assert` sur `pinch_case`, Qh,min, Qc,min et Pinch_Temperatures — toutes valeurs publiées de la page. Le cas « multiple » n'a **pas** été tracé : la page ne publie pas de jeu de flux qui le produise (le fragment donné rend « unique »).
- **Banc.** `--page …/limites.rst` : cran 5, 8 blocs, 0 recul (339/339). **Cliquet.** 3 862 citations, **0 nom faux**. **Build.** rc 0.
- **Suivant.** `usage/section-6-autres` (renvois, dernière page sans figure) ou retour au programme (F6/F10/G4).

## 2026-12-19 (278) — Pages des deux scènes Energido Arras (échangeur EU/EG, PAC Carrier)

- **Unité.** `interface/scenes` (F9) : la bibliothèque a livré deux scènes de validation (VB89, Le Guilly 2015).
- **Fait.** Côté bibliothèque (loop ESM, `7ac0482c`, PyPI 202612190512) : les deux scènes inscrites à `validation_publications.CAS`, écarts déclarés. Ici : fiches et fonctions `obs_arras_echangeur`, `obs_arras_pac` dans `tools/scenes_exemple.py` (« À essayer » mesurés : EU à 60 m³/h → 105,4 kW, 13,99 °C ; approches 1/1 K et η_is 0,6256 → COP 4,47) ; pages et SVG générés par `scenes_exemple.py Energido` ; section Validation lue dans le catalogue (2/2 grandeurs dans la tolérance pour chacune ; COP 4,45 contre 3,84, +16 %, déclaré). La génération complète a été **tuée faute de mémoire** (1,1 Go libres) et n'est pas relancée : l'index `interface/scenes.rst` est complété à la main au format exact du générateur (152 scènes, 92 validées ; familles 2 et 4 : 28/13 et 87/70).
- **Banc.** 3 pages mesurées, 341/341, 0 recul. **Build.** rc 0 (`-W`).
- **Suivant.** Régénération complète des scènes quand la mémoire le permet (date de l'index inchangée au 17/12) ; G4 et F10 inchangés.

## 2026-12-19 (279) — Validation du compresseur volumétrique : PAC Carrier 61XWH-ZE 1501

- **Unité.** `002-thermodynamic_cycles/compressor` § `VolumetricCompressor` (F8, encadré Validation absent).
- **Fait.** Encadré Validation sur la table de puissance du 61XWH-ZE 1501 (Carrier 2016, p. 36, R1234ze, vis) et le COP du projet p. 40 : code exécuté (`PYTHONPATH=../EnergySystemModels/src`), sortie réelle (4 points : −3,0 / +1,1 / +0,8 / +5,5 % ; COP 3,80 pour 3,8), 2,7 % rms et 5,8 % au pire sur les 40 points, écarts déclarés (économiseur non modélisé, projet p. 38 non rejoué) ; renvoi au test de la bibliothèque (VB91, `f23a9469`). Au passage : phrase coupée par `bf3b518` rétablie dans l'avertissement (« …par l'exposant isentropique local et ``regime`` le signale. »).
- **Banc.** `--page …/compressor.rst` : cran 5, 19 blocs, 0 recul (341/341). **Build.** rc 0 (`-W`).
- **Suivant.** Encadrés Validation des cas du jour côté froid : `chiller` (groupe froid raccordé : PAC Energido Arras ; bi-étagé : Wojtan 2016) ; régénération complète des scènes quand la mémoire le permet.

## 2026-12-19 (280) — Validation du groupe froid : cinq fluides de Meunier 2010, tableau 3.19

- **Unité.** `002-thermodynamic_cycles/chiller` (F8, second cas de validation).
- **Fait.** Section « Validation chiffrée : cinq fluides de Meunier, tableau 3.19 » (`validation_chiller_meunier`) : code exécuté (`PYTHONPATH=../EnergySystemModels/src`, `py -3.13`), sortie réelle pour R-134a, R-22, R-600a, R-717 et R-718 (COP 6,212 / 6,125 / 6,375 / 6,184 / 5,695 pour 6,21 / 6,12 / 6,39 / 6,20 / 5,69 ; refoulement à 0,7 K au plus) ; rôle de `Tdischarge_target` expliqué ; renvoi aux scènes livrées le jour même par la bibliothèque (Meunier tab. 3.19, 4.1, 4.6 ; VB92, PyPI 202612191156 / 202612191309) et au résultat du 4.6 (échangeur interne : +5,5 % pour le R-134a, −9 % pour l'ammoniac), que `Chiller` ne sait pas faire. Ligne ajoutée à l'encadré Validation.
- **Banc.** `--page …/chiller.rst` : cran 5, 13 blocs, 341/341 mesurées. **Build.** rc 0 (`-W --keep-going`).
- **Suivant.** Pages des scènes Meunier (10 scènes) à générer par `scenes_exemple.py` quand la mémoire le permet (1,2 Go libres, REV8 en cours) ; `chiller` : PAC Energido Arras, bi-étagé Wojtan 2016.

## 2026-12-19 (281) — Centrale d'air comprimé (VB98) et pages des 26 scènes du jour

- **Unité.** Nouvelle page `002-thermodynamic_cycles/centrale_air_comprime` (module `ThermodynamicCycles.Compressor.compressed_air_plant`, livré par la bibliothèque le jour même, `230413e0`) ; catalogue des scènes `interface/scenes`.
- **Fait.** Page complète au format quickstart : à quoi ça sert, exemple copiable exécuté (`PYTHONPATH=../EnergySystemModels/src`, `py -3.13`) avec sa sortie réelle (224,9 l/s, condensats 7,72 g/s, salle 179,4 kW et 17,83 kg/s, récupération 113,4 kW et 1,353 kg/s), table des cinq fonctions, variante exécutée (altitude 308,9 l/s, travail isotherme 174,8 kJ/kg, cas limite refusé), pièges (débit normal / air libre, parts de chaleur = données constructeur, pressions absolues), encadré Validation Atlas Copco 2015 ch. 5 (7 grandeurs, écart des condensats +1,5 % expliqué), renvoi au nœud 718 et à sa scène, au P&ID (`IfcCompressor`). Ajoutée au sommaire après `compressor`. Régénération complète des scènes (`tools/scenes_exemple.py`) : 178 scènes dont 118 validées (152 / 92 avant), 26 pages nouvelles (Meunier tab. 2.1, 3.19, 4.1, 4.6, 9.2, p. 166-169, 188, 210 ; air comprimé), toutes à 100 % de leurs grandeurs ; pages existantes : seule la date du relevé change.
- **Banc.** `--page …/centrale_air_comprime.rst` : cran 5, 2 blocs ; 342/342 mesurées. **Build.** rc 0 (`-W --keep-going`).
- **Suivant.** Page de la scène R-407C (Meunier tab. 11.1, livrée après la régénération) ; encadré Validation des rendements de compresseur (Meunier p. 166-169) dans `compressor` ; symboles P&ID (VB116) côté images des scènes quand la bibliothèque les aura convergés.

## 2026-12-19 (282) — Compresseur : rendements volumétrique et effectif, Bitzer W2NA (Meunier 2010 p. 169)

- **Unité.** `002-thermodynamic_cycles/compressor` (F8, nouveau cas de validation).
- **Fait.** Section « Rendements d'un compresseur ouvert : Bitzer W2NA » : à quoi servent les deux rendements, code exécuté (`PYTHONPATH=../EnergySystemModels/src`, `py -3.13` ; `Compressor` à η = 1 pour la référence isentropique), sortie réelle (débit 0,02119 kg/s, 23,1 m³/h, ηv 0,826, wis 241,59 kJ/kg, T2is 129,69 °C, ηeff 0,788 pour 0,02109 / 23 / 0,82 / 241,63 / 129,07 / 0,784), écarts expliqués (h liquide du livre −0,46 %, REFPROP), piège (hermétique : puissance électrique seule), renvoi à la scène livrée le jour même (VB92, `f635bb98`), encadré Validation.
- **Banc.** `--page …/compressor.rst` : cran 5, 20 blocs, 0 recul. **Build.** rc 0 (`-W --keep-going`).
- **Suivant.** Page de la scène R-407C (Meunier tab. 11.1) à la prochaine régénération des scènes ; symboles P&ID dans les images des scènes quand VB116 aura changé les icônes des nœuds (étape 2).

## 2026-12-20 (283) — Scènes : symboles P&ID (VB116) et page R-407C

- Unité : pages et images des 179 scènes du menu Exemples, régénérées dossier par dossier après le passage des nœuds PyqtSimulator aux symboles P&ID de la plateforme (VB116 étape 6, ESM 202612200330) : dossiers 1 à 3 (`adf1675`), dossier 4 (`a441d57`), puis génération complète qui écrit l'index `interface/scenes.rst`.
- Ajout : page de la scène « Groupe R-407C deux régimes » (Meunier 2010, tab. 11.1), entrée dans l'index.
- Build : Sphinx strict, 0 avertissement.
- Suivant : reprise de la file ROADMAP (pages des items ESM suivants : VB99 sécheurs et réseau d'air comprimé quand il sera livré).

## 2026-12-22 (284) — Cuves et agitation, comptage, moteur et variateur

- **Unité.** Trois pages neuves pour des classes livrées le jour même (bibliothèque `d090991d`, version 202612222245) : `002-thermodynamic_cycles/cuve_discontinue_agitation`, `002-thermodynamic_cycles/comptage_mesure`, `012-electrical/moteur_variateur`.
- **Fait.** 10 blocs exécutés (Python 3.13, `PYTHONPATH=src`), sorties réelles collées, cas limites refusés montrés. 31 lignes calculé/publié reprises des tests de la bibliothèque (Kern 1950, Roustan 2002, Perry 2008, Webster 1999, Neuilly 1999, Spirax Sarco 2005, Çengel, Crane TP-410, Emadi 2005, Hughes et Drury 2013). Non validé écrit dans chaque page : variateur à débit réduit, ε des gaz, EN 1434, classes IE. Pas encore de nœud PyqtSimulator pour ces classes : dit dans les pages (VB117). Sommaires 002 et 012 complétés.
- **Au passage.** `centrale_air_comprime.rst` : la classe IFC « IfcCompressor » était comptée comme un nom faux par le cliquet ; elle n'est plus écrite comme un nom de la bibliothèque.
- **Banc.** Quatre pages mesurées (les trois neuves et `012-electrical/index`) : cran 5, 0 recul (345/345, 158 cran 5). **Cliquet.** 3 936 citations, **0 nom faux**. **Build.** `sphinx -W --keep-going -q` rc 0.
- **Suivant.** Pages des autres classes du même lot : séchoir convectif, dégazeur, chaudière vapeur, condenseur de surface, sécheurs d'air, pompe volumétrique, plancher chauffant ; puis VB109, VB110 et VB113 une fois publiés.

## 2026-12-23 (285) — Centrale vapeur, sécheurs, manutention des solides

- **Unité.** Trois pages neuves : `002-thermodynamic_cycles/centrale_vapeur`, `secheurs`, `solides_manutention` (bibliothèque `4737dddc`, version 202612230030).
- **Fait.** 16 blocs exécutés (Python 3.13, `PYTHONPATH=src`), sorties réelles, cas refusés montrés, tableaux calculé/publié repris des tests (Ganapathy 2003, Spirax Sarco 2007, Çengel 2015, Atlas Copco 2015, Perry 2008, Couper 2010, Saudemont 2002 ; ouvrages non rouverts). Pages cuve, comptage et moteur : la mention « pas de nœud » est remplacée par les nœuds PyqtSimulator livrés.
- **Bibliothèque.** Défauts trouvés en rédigeant et corrigés dans la version citée : refus injustifiés de la vis et de la bande, refus peu clairs des sécheurs, résultats périmés après un refus. Restes : VB118 du sprint.
- **Banc.** Six pages : cran 5 ; 347/347 mesurées, 160 au cran 5. **Cliquet.** 4 052 citations, 0 nom faux. **Build.** `sphinx -W --keep-going -q` rc 0.
- **Suivant.** Pompe volumétrique, plancher chauffant, ECS et vase d'expansion, cheminée et four, câbles et éclairage ; pages des dix scènes du 23/12.

## 2026-12-23 (286) — Pièges mis à jour après VB118

- **Fait.** `solides_manutention` (vitesse de bande contrôlée si la matière est donnée), `secheurs` (très bas points de rosée corrigés dans la bibliothèque, piège retiré), `centrale_vapeur` (fumées plus froides que l'eau refusées) ; bibliothèque 202612230130. Les 16 blocs des trois pages rejoués : sorties identiques.
- **Suivant.** Inchangé (it. 285).

## 2026-12-23 (287) — Câbles et éclairage, cheminée et four, eau chaude

- **Unité.** Trois pages neuves : `012-electrical/cables_batterie_eclairage`, `002-thermodynamic_cycles/cheminee_four_economiseur`, `002-thermodynamic_cycles/chauffage_eau_chaude` (bibliothèque `4a839483`, version 202612230300) ; `solides_manutention` complétée (pente de bande, phase dense).
- **Fait.** Tous les blocs exécutés (Python 3.13, `PYTHONPATH=src`) et rejoués sur la version publiée : sorties identiques. Sommaires 002 et 012 complétés.
- **Bibliothèque.** Défauts trouvés en rédigeant et corrigés dans cette version : condensat de l'économiseur, cheminée (kf négatif), ventilo-convecteur (local sursaturé), résultats périmés après un refus.
- **Banc.** Trois pages neuves au cran 5. **Cliquet.** 0 nom faux. **Build.** `sphinx -W --keep-going -q` rc 0.
- **Suivant.** Pages des classes de VB103 (pompes, vide), VB105 (séchoirs) et VB112 (séparateurs) ; pompe volumétrique, épaisseur économique ; pages des quatorze scènes du 23/12.

## 2026-12-23 (288) — Pompes et vide, séchoirs, séparateurs ; neuf pages corrigées

- **Unité.** Trois pages neuves : `002-thermodynamic_cycles/pompes_selection_vide`, `sechoirs_dimensionnement`, `separateurs_cyclones_filtres` (bibliothèque `78c6d297`, version 202612230430).
- **Corrigé.** Neuf pages dont les sorties ou les pièges décrivaient des défauts signalés le 10/12 et maintenant corrigés (VB30 à VB33, VB39, VB40, VB60, VB64) : `froid_absorption`, `absorption_froid_negatif`, `echangeur_pincement`, `pertes_cycle`, `groupe_froid_charge_partielle`, `pompe`, `composant_recuperateur_plaques`, `composant_recuperateur_roue`, `batteries`. Scènes d'absorption régénérées.
- **Bibliothèque.** Défauts trouvés en rédigeant et corrigés dans cette version : port de sortie gardant l'ancien calcul après un refus, goutte calculée présentée comme saisie, survitesse de pompe non signalée.
- **Banc.** Trois pages neuves mesurées, neuf pages remesurées sans recul. **Cliquet.** 4 378 citations, 0 nom faux. **Build.** `sphinx -W --keep-going -q` rc 0.
- **Reste.** `images/002_pinch_balance_pincement.svg` tracée avec l'ancien profil (écart de moins de 1 % en puissance, dit en légende).
- **Suivant.** Pages des quatorze scènes du 23/12 (génération complète de `scenes_exemple.py`), pompe volumétrique, épaisseur économique ; `batteries` et CTA après VB119 et VB58.

## 2026-12-23 (289) — Air neuf : altitude et balayage

- **Corrigé.** `003-ahu_modules/cta_air_neuf`, `composant_air_neuf`, `composant_humidificateur` : la pression `P` est prise en compte (VB58), un objet se recalcule (VB119). Exemple de balayage ajouté.
- **Bibliothèque.** `dacad1d7`, version 202612230530.
- **Suivant.** Page de la scène « Air chauffé dans une gaine (Moran 2003 ex. 10.2) » avec les quatorze scènes du 23/12 (génération complète de `scenes_exemple.py`) ; pompe volumétrique ; épaisseur économique.

## 2026-12-23 (290) — Treize pages remises à jour après quatorze corrections de la bibliothèque

- **Corrigé.** Batteries, air neuf, CTA à récupération, air humide, aéroréfrigérant, paroi composite (option `lame_air="ashrae"`), gaines, ventilateur, osmose inverse, flash multi-constituants, composants électriques PV, facture HTA (réactif calculé), appoint spot : pièges retirés, nouveaux réglages, refus rejoués.
- **Bibliothèque.** `1443c4e2`, version 202612230630. Une régression trouvée en rejouant la page du flash (kij par rang) et corrigée avant publication.
- **Non rejoué.** Blocs PVGIS de `009-pv-solaire` : service en ligne indisponible au moment du contrôle ; ils n'emploient pas les classes modifiées.
- **Banc.** Pages au cran 5, sans recul. **Cliquet.** 4 383 citations, 0 nom faux. **Build.** `sphinx -W --keep-going -q` rc 0.
- **Suivant.** Pages des quinze scènes du 23/12 (génération complète de `scenes_exemple.py`), pompe volumétrique, épaisseur économique.

## 2026-12-23 (291) — Soupape de sûreté et détendeur ; pages reprises après vingt-neuf corrections

- **Unité.** Deux pages neuves : `004-hydraulic/soupape_surete`, `004-hydraulic/detendeur_autonome`, et les pages de leurs deux scènes (bibliothèque `1181eeb2`, version 202612231030).
- **Corrigé.** Une cinquantaine de pages dont les sorties ou les pièges décrivaient des défauts maintenant corrigés : orifice, serpentin, calorifuge, vannes, équilibrage, plaques, condenseur en calandre, réseau transitoire, retards, séries chronologiques, degrés-jours, IPMVP, contrat de gaz, audit de facture, prix spot, CEE.
- **Outils.** `catalogue_noeuds.py` : un nœud d'un fichier partagé prend le modèle et la page de sa propre classe ; `interface/noeuds` régénérée (185 → 258 nœuds, icônes de la palette recopiées).
- **Bibliothèque.** Défauts trouvés en rédigeant et corrigés dans cette version : diamètre d'orifice négatif, perte supérieure à la pression amont, vanne fermée calculée ouverte avec `source="crane"`. Le reste est inscrit en VB131.
- **Banc.** 57 pages mesurées, aucun recul. **Cliquet.** 4 513 citations, 0 nom faux. **Build.** `sphinx -W --keep-going` rc 0.
- **Suivant.** Dix nœuds sans page (diamètre économique, flash triphasique, RadFrac, épaisseur économique, réacteurs piston et agité, transport pneumatique, bande, élévateur, pompe à anneau liquide) ; pompe volumétrique ; pages des quinze scènes du 23/12.

## 2026-12-23 (292) — Filtre, chaudière de récupération, alternateur, réducteur et paliers, oxyde de zinc, conduites enterrées

- **Unité.** Six pages neuves : `004-hydraulic/filtre_liquide`, `002-thermodynamic_cycles/chaudiere_recuperation`, `reducteur_paliers`, `lit_oxyde_zinc`, `012-electrical/alternateur`, `001-heat_transfer/conduite_enterree`. `comptage_mesure` complétée par `LowReynoldsFlowMeter`. Bibliothèque `460077f6`, version 202612231120.
- **Scènes.** Sept pages neuves, toutes convergées. Index : 181 → 188 scènes, dont 121 → 128 rejouant un exemple publié.
- **Nœuds.** `interface/noeuds` régénérée sur la version publiée : 258 → 273.
- **Outils.** `scenes_exemple.py` : sept scènes ajoutées. `catalogue_noeuds.py` : un module à plusieurs classes donne le rôle de chaque classe ; le séparateur « | » des réglages est échappé au lieu d'être changé en « / ».
- **Bibliothèque.** Quatre défauts inscrits dans `BUGS_LIB.md` : raccords superposés de la chaudière de récupération, repère de dimensionnement en carré noir, message d'un palier très peu chargé, titres de sorties tronqués.
- **Banc.** 358 → 364 pages, 169 → 175 au cran 5, aucun recul. **Cliquet.** 4 641 citations, 0 nom faux. **Build.** `sphinx -W --keep-going -q` rc 0.
- **Reste.** Réducteur à engrenages parallèles : débit d'huile sans cas publié. Quinze scènes livrées n'ont pas encore de page (203 livrées, 188 documentées). État par classe non régénéré.
- **Suivant.** Dix nœuds sans page (liste de l'it. 291) ; pages des quinze scènes ; pompe volumétrique.

## 2026-12-23 (293) — Résultats complets, signaux vers les afficheurs, version web

- **Unité.** `gui_tools` : version web https://www.energysystemmodels.eu, « Lire tous les résultats d'un composant » (`.df`, résultats du nœud, autres grandeurs). `signaux_operations` : grandeurs qu'un composant peut émettre, exemple exécuté sur la pompe d'une scène livrée. `creer_un_noeud` : publier `_model` ou `_signal_model`. Bibliothèque `3a125a8b`, version 202612231645.
- **Nœuds.** `interface/noeuds` régénérée sur la version **publiée** : 273 → 286 (`LIB_SRC` pointé sur l'extrait du commit : la copie de travail contenait 21 nœuds non publiés).
- **Bibliothèque.** Défaut trouvé et corrigé : le `.df` de `TwoStreamSteadyHEX` sortait sans libellés.
- **Page périmée.** `gui_tools`, « Boucles fermées » : la bibliothèque refuse maintenant un sous-refroidissement négatif ; sortie et texte repris.
- **Banc.** Trois pages remesurées, aucun recul ; le nombre de nœuds est retiré de l'exemple de `gui_tools`, il changeait à chaque version. **Cliquet.** 4 657 citations, 0 nom faux. **Build.** `sphinx -W --keep-going -q` rc 0.
- **Suivant.** 23 modèles sans page (liquéfaction, colonnes à garnissage, fours et foyers, audit énergétique, tarifs Sonelgaz, puis la liste de l'it. 291) ; pages des scènes livrées sans fiche. La loop doc séparée est supprimée : la suite se fait à l'étape 4 de la loop ESM.

## 2026-12-23 (294) — Garnissages, distillation discontinue, liquéfaction, foyers

- **Quatre pages neuves, sept classes, toutes au cran 5** : `colonne_garnissage` (`PackedColumn`, `PackedColumnDesign`, `PackedBedHeight`), `distillation_discontinue` (`BatchDistillation`), `liquefaction_gaz` (`GasLiquefier`), `foyer_rayonnant` (`RadiantFurnace`, `RadiantFurnaceDesign`). Sorties insérées par `publier_sorties.py`.
- **Scènes.** Fiches des cinq scènes de ces modèles ; les 217 fiches et l'index régénérés avec les liaisons à 90° de la version 202612231645.
- **Outils.** `ESM_LIB_ROOT` désigne la bibliothèque à lire (extraction `git archive` du commit publié) dans `banc_doc`, `publier_sorties`, `scenes_exemple`, `catalogue_noeuds`, `inventaire_modeles` et `cliquet_noms` : la copie de travail peut porter les modifications d'une autre session.
- **Catalogue.** 286 nœuds, 23 → 16 modèles sans page. **Cliquet.** 4 707 citations, 0 nom faux.
- **Suivant.** Audit énergétique et tarifs Sonelgaz (5 nœuds), rayonnement des fumées, puis diamètre et calorifuge économiques, réacteurs piston et agité, NRTL (flash triphasique, RadFrac), transport pneumatique, convoyeur, élévateur, pompe à anneau liquide.

## 2026-12-23 (295) — Audit énergétique, tarifs Sonelgaz, rayonnement des fumées

- **Quatre pages neuves, six classes, toutes au cran 5** : `007-ipmvp/droite_energie_production` (`EnergyProductionLine`), `010-achat-energie/rentabilite_actions` (`ProjectProfitability`, `ActionPlanSummary`), `010-achat-energie/etudes_tarifaires_sonelgaz` (`SonalgazTariffStudy`, `SonalgazGasTariffStudy`), `001-heat_transfer/rayonnement_fumees` (`FlueGasRadiation`). Sorties insérées par `publier_sorties.py`.
- **Scènes.** Sept scènes décrites (quatre « Audit », deux Sonelgaz, fumées). Les nombres comparés à un résultat publié gardent les décimales de la source, y compris dans les fiches de l'it. 294.
- **Réserve écrite dans la page.** Rayonnement des fumées : au-dessus de 1 100 °C, Leckner dépasse le cube du VDI de 29 % ; la page conseille les trois gaz gris.
- **Catalogue.** 286 nœuds, 16 → 10 modèles sans page. **Cliquet.** 4 732 citations, 0 nom faux.
- **Suivant.** Diamètre économique de conduite et épaisseur économique de calorifuge, réacteurs piston et agité, NRTL (flash triphasique, RadFrac), transport pneumatique, convoyeur, élévateur, pompe à anneau liquide.

## 2026-12-23 (296) — Optimums économiques, réacteurs, mélanges NRTL : plus aucun modèle sans page

- **Cinq pages neuves, toutes au cran 5** : `004-hydraulic/diametre_economique` (`EconomicPipeDiameter`), `001-heat_transfer/epaisseur_economique` (`EconomicInsulationThickness`), `002-thermodynamic_cycles/reacteurs_cinetiques` (`PlugFlowReactor`, `StirredTankReactor`), `decanteur_nrtl` (`ThreePhaseFlash`), `colonne_nrtl` (`ActivityCoefficientColumn`).
- **Outils.** `inventaire_modeles.py` ignorait les imports entre parenthèses sur plusieurs lignes et les classes nommées dans un titre de section : quatre modèles déjà documentés (transport pneumatique, bande, élévateur, pompe à anneau liquide) étaient comptés sans page.
- **Catalogue.** 286 nœuds, 10 → 0 modèle sans page. **Cliquet.** 0 nom faux.
- **Bibliothèque.** Deux défauts inscrits dans `BUGS_LIB.md` : `StirredTankReactor` échoue à 440 K sur l'exemple d'Al-Malah ; `ActivityColumn` lente ou non convergée quand un constituant disparaît.
- **Suivant.** Corriger ces deux défauts dans la bibliothèque ; fiches des scènes livrées encore décrites par la phrase générique ; scène pour l'épaisseur économique de calorifuge.

## it. 297 (23/12/2026, 19 h)

- **Pages reprises.** `colonne_nrtl` (exemple à 20 étages et pied d'eau pure, temps de calcul) et `reacteurs_cinetiques` (440 K ajouté) : les deux limites signalées à l'it. 296 sont levées par la version 202612231830. Sorties republiées sur cette version.
- **Contrôles.** Banc 188 pages au cran 5 sur 377, sans recul. Cliquet 0 nom faux. Sphinx 0 avertissement.
- **Bibliothèque.** Les deux entrées de `BUGS_LIB.md` sont closes.
- **Suivant.** Fiches de scènes à phrase générique ; scène pour l'épaisseur économique de calorifuge.

## it. 298 (23/12/2026, 21 h)

- **Demandes de Zoheir.** Réglages par module des CTA (`generic_ahu`), choix du pas d'agrégation (nœud et classe des séries chronologiques), nouvelle page `journal_erreurs` (retrouver les erreurs d'un calcul).
- **Scènes.** 218 fiches régénérées : l'observation donne les valeurs mesurées et publiées à la place de la phrase générique. Nouvelle fiche : épaisseur économique de calorifuge (Bahadori 2014).
- **Contrôles.** Banc 189 pages au cran 5 sur 378, sans recul. Cliquet 0 nom faux. Sphinx 0 avertissement.
- **Version.** 202612232200.

## it. 299 (23/12/2026, 22 h)

- **Demande de Zoheir.** Relier une colonne d'un fichier Excel à un équipement : nouvelle section de `noeud_series_chronologiques` (choix de la colonne, formes de classeur acceptées, simulation sur toute la série).
- **Contrôles.** Banc 189 pages au cran 5 sur 378, sans recul. Sphinx 0 avertissement.
- **Version.** 202612232330.

## it. 300 (24/12/2026, 4 h)

- **Demandes de Zoheir.** Tableau `df` complet des échangeurs (section `echangeurs-tableau` de `echangeurs`) ; livres d'audit énergétique : nouvelle page `remplacement_equipement` (cran 5) avec la liste des douze scènes rejouées.
- **Scènes.** 230 fiches régénérées, dont douze nouvelles (Krarti, Desai, Doty, Dutta, Ashok Kumar). Catalogue : 287 nœuds, 0 modèle sans page.
- **Contrôles.** Banc 190 pages au cran 5 sur 379, sans recul. Cliquet 0 nom faux. Sphinx 0 avertissement.
- **Version.** 202612240400.
- **Suivant.** Charge d'un moteur, eau de tour, tirage thermique, bain ouvert, et les scènes de Beggs et Capehart.

## it. 301 (24/12/2026, 6 h)

- **Demande de Zoheir.** Livres d'audit énergétique : huit pages neuves, toutes au cran 5 : `charge_moteur_mesuree`, `eau_tour_refroidissement`, `infiltration_tirage_thermique`, `bain_chaud_ouvert`, `chauffage_degres_jours`, `bilan_cogeneration`, `facture_generique`, `stockage_glace`.
- **Bibliothèque.** Sept défauts trouvés en documentant : six corrigés avant publication (vitesse d'air ignorée sans message, traitement plus cher non déduit, prime oubliée, profil NumPy refusé, changement d'énergie) ; reste : `IceStorageStrategy` exige les données de glace même sans stockage (dit dans la page).
- **Scènes.** 239 fiches, dont neuf nouvelles. Catalogue : 295 nœuds, 0 modèle sans page.
- **Contrôles.** Banc 198 pages au cran 5 sur 387, sans recul. Cliquet 0 nom faux. Sphinx 0 avertissement.
- **Version.** 202612240700.

## 2026-12-24 07:20 — it. 302 : débit variable et free-cooling à eau

- **Demande de Zoheir.** Livres d'audit énergétique : deux pages neuves au cran 5, `debit_variable` et `free_cooling_eau`, liées aux pages ventilateur, variateur, charge de moteur et tour de refroidissement.
- **Bibliothèque.** Trois défauts trouvés en documentant et corrigés avant publication : message « gain maximal » quand le variateur est le réglage actuel ; ventilateur de tour sous-estimé avec une approche calculée ; climat NumPy ou pandas refusé.
- **Scènes.** 242 fiches, dont trois nouvelles. Catalogue : 297 nœuds, 0 modèle sans page.
- **Contrôles.** Banc 200 pages au cran 5 sur 389, sans recul. Cliquet 0 nom faux. Sphinx 0 avertissement.
- **Version.** 202612240900.

## 2026-12-24 09:00 — it. 303 : transformateurs, moteurs, fumées, lumière du jour

- **Demande de Zoheir.** Livres d'audit énergétique : deux pages neuves au cran 5, `analyse_fumees` et `rendement_moteur_ue` ; complétées : les trois chaudières, `cables_batterie_eclairage`, `moteur_variateur`, `charge_moteur_mesuree`, `debit_variable`, `remplacement_equipement`. Deux schémas électriques redessinés.
- **Bibliothèque.** Défauts trouvés en documentant et corrigés avant publication : coefficient de Siegert d'un autre combustible accepté sans message ; composition de gaz différente de 100 % passée sous silence.
- **Scènes.** 245 fiches, dont trois nouvelles. Catalogue : 298 nœuds, 0 modèle sans page.
- **Contrôles.** Banc 202 pages au cran 5 sur 391, sans recul. Cliquet 0 nom faux. Sphinx 0 avertissement.
- **Version.** 202612241100.

## 2026-12-24 11:00 — it. 304 : un seul mélangeur, options du réseau d'échangeurs

- **Demande de Zoheir.** Les injections des cycles frigorifiques sont un seul modèle : section « Injection, port d'économiseur, aspiration commune : le même mélangeur » dans `melangeur_flash_stockage`, exemple R134a exécuté ; renvoi dans `raccords_fittings` ; fiches et images de 13 scènes refaites.
- **Demande de la loop article.** `yang2025` : pincement d'une utilité inutile (`idle_extreme`), exemple 330 → 400 kW vérifié à la main ; `implantation` : `utility_line_side`, `emissivity`.
- **Outil.** `catalogue_noeuds.py` n'attribue plus le mélangeur aux nœuds Substract, Multiply et Divide.
- **Contrôles.** Banc 202 pages au cran 5 sur 391, sans recul. Cliquet 0 nom faux. Sphinx 0 avertissement. 298 nœuds, 245 fiches de scène.
- **Version.** 202612241300.

## 2026-12-24 13:00 — it. 305 : bilans, signaux vers tout composant, simulation temporelle de toute scène

- **Demandes de Zoheir.** `noeud_series_chronologiques` : cible « Champ », données enregistrées dans la scène ; `simulation_temporelle` : unités de durée, mode pas à pas ; `gui_tools` : partir d'un schéma PDF, SVG ou image.
- **Bibliothèque.** Pages alignées sur les bilans corrigés : `pompe`, `melangeur_flash_stockage`, `echangeurs`, `raccords_fittings`, `batteries`.
- **Scènes.** 245 fiches relues, sans changement. Catalogue : 298 nœuds, 0 modèle sans page.
- **Contrôles.** Banc : 391 pages mesurées. Cliquet 0 nom faux. Sphinx 0 avertissement.
- **Versions.** 202612241500 et 202612241600.

## 2026-12-24 15:30 — it. 307 : courants reliés sur les nœuds de procédé

- **Demande SIE.** `ports_connexions` : raccords facultatifs, débits par espèce (`FluidPort.debits_especes`), courant à constituants affiché par la Sortie. Exemples reliés exécutés dans `reacteurs_cinetiques`, `decanteur_nrtl`, `separation`, `dessalement_evaporation` et `buildingrc` (radiateur à eau).
- **Scènes.** 246 fiches, dont une nouvelle : `procede_courants_a_constituants_relies_al_malah_2017_haydary_2019`. Images refaites pour les nœuds qui ont reçu des raccords.
- **Contrôles.** Banc 202 pages au cran 5 sur 391, sans recul. Cliquet 0 nom faux. Sphinx 0 avertissement.
- **Version.** 202612241800.

## 2026-12-24 18:05 — it. 308 : étanchéité à l'air, degrés-jours mensuels, eau chaude

- **Trois pages neuves**, au cran 5 : `003-batiment/etancheite_air`, `degres_jours_mensuels`, `economies_eau_chaude`. Trois nœuds (854 à 856) au catalogue : 301 nœuds.
- **Fiches de scène.** 247 fiches. 27 fiches d'audit disaient « aucun exemple publié » : c'était faux. `tools/scenes_exemple.py` lit maintenant les valeurs attendues des générateurs `generate_audit_*.py` et reprend les notes de la scène. 183 scènes validées sur 247 (155 sur 246 avant).
- **Outil.** Refaire quelques fiches (`scenes_exemple.py "morceau de nom"`) complète aussi l'index : une minute au lieu de vingt.
- **Contrôles.** Banc 205 pages au cran 5 sur 394, sans recul. Cliquet 0 nom faux. Sphinx 0 avertissement.
- **Version.** 202612242000.

## 2026-12-24 23:30 — it. 309 : capteurs et noms dans les exemples, cycles de Linde complets, lots VB142 à VB154

- **Fiches de scène.** 263 fiches (247 avant), refaites avec les capteurs et les noms affichés. 199 scènes validées par un exemple publié sur 263 (183 sur 247 avant).
- **Défaut corrigé dans l'outil.** Les 16 fiches des scènes neuves disaient « aucun exemple publié n'est rejoué » : c'était faux. `tools/scenes_exemple.py` lit maintenant le dictionnaire `SCENES` de tous les générateurs de la bibliothèque (froid et séchage, utilités, cryogénie de Gicquel), plus seulement `generate_audit_*.py`, et sait lire l'état d'un courant (débit, température, titre). Un générateur sans `SCENES` n'est pas importé : plusieurs écrivent leur scène dès l'import.
- **Pages neuves** (déjà poussées à 21 h 44) : 16 pages des lots VB142, VB144, VB145 et VB154, 81 blocs exécutés.
- **Catalogue.** 322 nœuds, aucun modèle sans page.
- **Contrôles.** Banc 205 pages au cran 5 sur 394, sans recul. Cliquet 0 nom faux. Sphinx 0 avertissement.
- **Version.** 202612250800. Le site reste en 202612242000 : un exemple d'air comprimé sort « non convergé » sous Linux, corrigé à l'itération 310.

## 2026-12-25 02:20 — it. 310 : afficheurs multi-signaux dans les exemples, six options neuves, lots Gicquel

- **Fiches de scène.** 332 fiches (263 avant), refaites avec l'afficheur « Essentiel des résultats ». 268 scènes validées par un exemple publié sur 332 (199 sur 263 avant).
- **Outil.** `tools/scenes_exemple.py` lit les cas des lots de Gicquel (objet `Cas`) par la fonction `ecarts` du test du lot, et retrouve une scène par son nom de fichier quand le menu Exemples la classe ailleurs que son générateur. Mémoire : la régénération complète en une fois a été arrêtée par le système ; la faire par familles (`scenes_exemple.py "1 - Cycles"`, puis « 2 - Froid », « 3 - Hydraulique », puis « 4 - Composants et utilites/A » à « /Z »).
- **Sections neuves**, dans des pages existantes : `FlashTank.single_phase`, `outlet_state` de l'échangeur mono-fluide, `Combustor.outlet_composition`, `Ejector.mixing_model`, `MultiEffectEvaporator.balance_model`, `Source.mixture_critical_point`. Six blocs exécutés, tableau publié / calculé / écart pour chacune.
- **Catalogue.** 322 nœuds, aucun modèle sans page.
- **Contrôles.** Banc 205 pages au cran 5 sur 394, sans recul. Cliquet 0 nom faux. Sphinx 0 avertissement.
- **Version.** 202612251200, en ligne sur le site.

## 2026-12-25 04:30 — Itération 311 de la loop ESM (version 202612251600)

- Fait : 25 fiches de scène refaites (capteurs de solution de l'absorption de Gicquel fig. 13.17,
  un afficheur « Essentiel des résultats » par ensemble, noms entiers) ; note du désurchauffeur
  corrigée dans `echangeurs.rst` (le port de sortie porte ses propriétés).
- Mesuré : 322 nœuds au catalogue, 0 modèle sans page ; 0 nom faux ; banc 205 pages
  personnalisables sur 394, sans recul ; Sphinx `-W` à 0 avertissement.

## 2026-12-25 06:20 — Itération 312 de la loop ESM (version 202612252000)

- Fait : 8 fiches de scène refaites (tracé « vertical d'abord » des liens d'afficheur dans sept scènes,
  nœud de bilan effet par effet dans l'évaporateur à triple effet de Gicquel fig. 17.4) ; paragraphe
  « Tracé des liens » ajouté à `signaux_operations.rst`.
- Mesuré : 322 nœuds au catalogue, 0 modèle sans page ; 0 nom faux ; banc 205 pages
  personnalisables sur 394, sans recul ; Sphinx `-W` à 0 avertissement.
