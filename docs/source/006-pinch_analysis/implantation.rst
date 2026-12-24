.. _pinch_implantation:

6. Méthode de Hadid & Bouyahiaoui (2026) — implantation des échangeurs
======================================================================

À quoi ça sert
--------------

Les méthodes 4 et 5 chiffrent les échangeurs et les utilités, pas les tuyaux.
Sur un site réel, deux équipements distants de 100 m coûtent une ligne aller-
retour, du pompage et des déperditions : un appariement rentable sur le papier
peut ne plus l'être. Cette méthode ajoute le **coût d'implantation** à la
fonction objectif de Yang et al. (2025) :

- **tuyauterie** : longueur aller-retour (distance de Manhattan 3D entre
  équipements) × prix au mètre, fonction du diamètre ;
- **pompage** : perte de charge de la ligne × débit, sur l'année ;
- **déperditions** : chaleur perdue le long de la ligne.

Le résultat est le réseau de coût minimal **implantation comprise**.

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Appel
     - ``etude.hen_design(method="layout", model=modele, positions=...)`` ou
       ``HEN.solve_layout_aware(cas, layout, n_stages)``
   * - Optimise
     - TAC + coût annuel d'implantation
   * - Résultat
     - ``HEN.HenResult`` (``etude.hen_layout``) : ``tac``, ``layout_annual``,
       ``tac_with_layout``, ``layout_breakdown``
   * - Source
     - Hadid & Bouyahiaoui (2026, en rédaction), sur Yang et al. (2025) ;
       modèles de coût de Rathjens & Fieg (2019) et Souza et al. (2016) rejoués

Principe
--------

1. **Implantation** : position ``(x, y, z)`` en mètres de chaque courant et de
   chaque utilité (``HU``, ``CU`` : noms du modèle de coût), ou cas publié
   (``HEN.case_layout``), ou implantation synthétique de l'article
   (``HEN.synthetic_layout(cas, λ)``).
2. **Ligne d'un appariement** : longueur Manhattan aller-retour (ou tracé
   imposé), diamètre déduit du débit à 1 m/s, coût ``200 $/m × (DN/100)^0,6``,
   pompage à η = 0,70, déperditions à 1,5 W/(m·K) — valeurs par défaut de
   l'article, à remplacer par celles du site.
3. **Recherche** : le GA du chapitre 5 classe chaque individu sur
   ``tac + layout_annual``. ``λ = 0`` (implantation nulle) redonne exactement
   l'optimum de Yang : c'est le contrôle de réduction.

Deux solveurs complémentaires :

- ``HEN.solve_sequential`` : transbordement (chapitre 3) dont le MILP (P2) pondère
  chaque appariement par son coût de ligne, puis NLP par étages, essayé pour
  plusieurs ``ΔTmin`` (``hrat``). Indépendant du GA : il sert à contrôler le
  réseau trouvé.
- ``HEN.solve_layout_hybrid`` : les topologies du séquentiel (aveugle et avec
  implantation) amorcent le GA avec implantation ; le meilleur des trois est
  retenu (``résultat.search``).

Exemple 1 : le réseau du chapitre 5, implantation comprise
----------------------------------------------------------

.. code-block:: python

   import pandas as pd
   from PinchAnalysis import PinchAnalysis
   from PinchAnalysis.functions.calculation_optimal_HEN import HenCostModel

   flux = pd.DataFrame([
       {"id": 1, "name": "C1", "mCp": 2.0, "Ti": 20.0,  "To": 135.0, "dTmin2": 5.0},
       {"id": 2, "name": "H1", "mCp": 3.0, "Ti": 170.0, "To": 60.0,  "dTmin2": 5.0},
       {"id": 3, "name": "C2", "mCp": 4.0, "Ti": 80.0,  "To": 140.0, "dTmin2": 5.0},
       {"id": 4, "name": "H2", "mCp": 1.5, "Ti": 150.0, "To": 30.0,  "dTmin2": 5.0},
   ])
   etude = PinchAnalysis.Object(flux)
   modele = HenCostModel.yee_grossmann_1990_table1(dTmin=10.0)
   topo = [("H1", "C1", 1), ("H1", "C2", 2), ("H2", "C1", 2)]

   pos = {"H1": (0, 0, 0), "H2": (0, 30, 0), "C1": (50, 0, 0), "C2": (50, 30, 0),
          "HU": (-20, 0, 0), "CU": (80, 0, 0)}          # mètres
   rl = etude.hen_design(method="layout", model=modele, n_stages=2,
                         topology=topo, positions=pos)
   print(f"TAC {rl.tac:.0f} + implantation {rl.layout_annual:.0f} = {rl.tac_with_layout:.0f}")

Sortie réelle :

.. code-block:: text

   TAC 11933 + implantation 40277 = 52209


.. figure:: ../images/006_hen_schema_implantation.svg
   :alt: Implantation en plan
   :align: center
   :width: 100%

   Vue en plan de l'exemple : équipements aux positions données, lignes tracées en distance de Manhattan, longueur et charge de chaque ligne. Schéma de principe tracé par ``docs/figures_pinch_hen.py`` à partir des résultats de la librairie.

Avec ces distances, la tuyauterie coûte **3,4 fois** le réseau lui-même. Sans
``topology=``, le GA cherche alors un réseau à moins d'appariements longs : sur
Ex1 de Yang à λ = 1, 7 unités au lieu de 13, TAC thermodynamique 98 760 $/an
et implantation 235 920 $/an.

Exemple 2 : les cas publiés avec tuyauterie
-------------------------------------------

.. code-block:: python

   # variante : réseaux publiés d'autres articles, avec leur modèle de tuyauterie
   from PinchAnalysis import HEN

   ra = HEN.published_network_tac("rathjens2019_10sp1")   # Rathjens & Fieg 2019, Fig. 3a
   print(round(ra.tac), round(ra.layout_annual), round(ra.tac_with_layout), ra.n_units)
   so = HEN.published_network_tac("souza2016_4sp")        # Souza et al. 2016, config. A
   print(round(so.tac_with_layout), so.utility_loads)

Sortie réelle :

.. code-block:: text

   44264 24146 68410 11
   468677 {'CU': 2620.0, 'HU': 2700.0}

.. code-block:: python

   fig = HEN.plot_network(ra)

.. figure:: ../images/006_hen_plot_rathjens2019.svg
   :alt: Réseau publié de Rathjens & Fieg 2019
   :align: center
   :width: 100%

   Sortie réelle de ``HEN.plot_network`` sur le réseau publié de Rathjens & Fieg (2019, Fig. 3a) : 11 unités, 4 divisions, eau de refroidissement seule.

Publié : **68 476 $/an** (Rathjens & Fieg 2019, Ex1b ; la tuyauterie y pèse
35 %) et **468 249 $/an** (Souza 2016, Table 7). Chaque article a son modèle de
tuyauterie, rejoué tel quel : par appariement, éq. 22-23 pour Rathjens
(``cost_model="rathjens2019"``), par courant avec collecteur d'utilités pour
Souza (``cost_model="souza2016"``, ``HEN.UtilityHeader``).

Exemple 3 : le balayage de l'article
------------------------------------

.. code-block:: python

   cas = HEN.load_case("yang2025_ex1")
   balayage = HEN.layout_sweep(cas, scales=(0.0, 1.0), prices=(200.0,), seeds=(1,))
   print(balayage.summary())     # gain du réseau avec implantation sur l'optimum aveugle rechiffré
   print(balayage.envelope())    # écart au meilleur réseau connu

Séquentiel et long (plusieurs minutes par point). Résultat de l'article : gain
de **29,75 %** à λ = 1, 200 $/m, graine 1 ; les 80 réseaux du balayage
d'origine sont rechiffrés à l'identique.

Ce qu'on personnalise
---------------------

.. list-table::
   :header-rows: 1
   :widths: 32 48 20

   * - Paramètre
     - Effet
     - Défaut
   * - ``positions={nom: (x, y, z)}``
     - Implantation réelle, en mètres
     - obligatoire (ou ``layout=``)
   * - ``pipe_cost_per_m``, ``dn_exponent``, ``dn_cost_table={DN mm: $/m}``
     - Prix des tubes : loi en puissance ou catalogue du site
     - 200 $/m au DN100, 0,6
   * - ``u_loss``, ``loss_side="both"|"hot"|"cold"``
     - Déperditions linéiques et fluide transporté
     - 1,5 W/(m·K), ``"both"``
   * - ``physics="article"`` / ``"esm"``
     - ``"esm"`` : DN nominal de ``HeatTransfer.PipeInsulationAnalysis``,
       perte de charge ``Hydraulic.StraightPipe.line_pressure_drop`` (eau
       CoolProp, 20 bar), déperditions par isolant réel (40 mm de laine
       minérale, Cengel & Ghajar 2015) ; ``u_loss`` y est refusé
     - ``"article"``
   * - ``utility_line_side="max"`` / ``"process"``
     - Courant porté par la ligne d'un chauffeur ou d'un refroidisseur.
       ``"max"`` : le plus gros des deux débits. ``"process"`` : le courant
       procédé, l'appareil étant au collecteur d'utilité. Prenez
       ``"process"`` si l'utilité est saisie avec 1 K d'écart : son débit
       ``Q / 1 K`` est fictif et grossit la ligne
     - ``"max"``
   * - ``emissivity``
     - Émissivité de la surface isolée, avec ``physics="esm"`` ; 0,9 pour un
       revêtement peint ou non métallique
     - ``None`` (0,01, presque aucun rayonnement)
   * - ``routing=``
     - Tracé : Manhattan 3D, ``HEN.ImposedPaths`` (chemin relevé),
       ``HEN.RackGraph`` (racks), ``HEN.DistanceMatrix``,
       ``HEN.DetourFactor``, ``HEN.UtilityHeader`` (collecteur)
     - Manhattan 3D
   * - ``series_header="hot"|"cold"``
     - Nourrice en série (un tour fermé par courant)
     - —
   * - ``stream_properties={nom: {"rho", "cp", "mu"}}``, ``max_dp_pa``,
       ``pump_capex_coeffs=(a, b, n)``
     - Hydraulique : propriétés des fluides, perte de charge maximale
       (diamètre agrandi), coût des pompes
     - eau à 25 °C
   * - ``reoptimize=True``
     - Réoptimise les débits avec le coût d'implantation dans le NLP ;
       −5,1 à −13,2 % du coût total sur les 5 graines (λ = 1, 200 $/m)
     - ``False``

Pièges
------

- **Les paramètres de tuyauterie par défaut ne sont pas des constantes** :
  200 $/m, 1 m/s, η = 0,70, 0,10 $/kWh, 8 000 h, 1,5 W/(m·K) sont des ordres de
  grandeur de l'article. Avec ``physics="esm"`` (5 graines, λ = 1) :
  tuyauterie +4 à +9 %, pompage −26 à −51 %, déperditions −55 à −63 %, gain de
  la méthode 21,7 à 32,0 % au lieu de 24,4 à 32,3 %.
- **Une utilité sans position** est refusée : donner ``HU`` et ``CU``.
- **λ = 0 doit redonner l'optimum de Yang** ; sinon l'implantation est mal
  saisie.
- **``reoptimize=True``** n'accepte que le modèle de l'article
  (``physics="article"``, ``cost_model="dn"``, sans catalogue ni option
  hydraulique) ; sinon refus explicite.
- **Unités fantômes** : le TAC publié ne compte pas le coût fixe des utilités
  candidates mises à zéro (Souza 2016 : +68 400 $/an évités).

Ce qui est vérifié, validé, et ce qui ne l'est pas
--------------------------------------------------

Le modèle d'implantation (Hadid & Bouyahiaoui, 2026) est **nouveau** : aucun
article n'a publié de résultat avec ce coût de tuyauterie dans cette
superstructure. Il n'existe donc pas de valeur publiée à laquelle comparer le
modèle entier. On procède en trois temps.

**1. Vérification : la librairie calcule bien le modèle de l'article.**

- Les 80 réseaux du balayage d'origine (code de recherche de l'article) sont
  rechiffrés par ``PinchAnalysis.HEN`` avec un écart relatif de **0**. Cela
  prouve la fidélité du portage, pas la justesse du modèle.
- **λ = 0 redonne l'optimum de Yang et al. au bit près** sur les 5 graines :
  sans distances, le modèle se réduit exactement à la méthode du chapitre 5.

Tests : ``test_layout_manhattan_article.py``, ``test_hen_sequentiel_implantation.py``.

**2. Validation : chaque brique du modèle contre une source publiée.**

.. list-table::
   :header-rows: 1
   :widths: 28 34 26 12

   * - Brique
     - Source
     - Publié → ESM
     - Écart
   * - Synthèse sans implantation (λ = 0)
     - Yang et al. 2025, Ex2, Table 5 et Fig. 6
     - 1 116 852 → 1 116 853 $/an
     - 0,0001 %
   * - Tuyauterie par appariement, éq. 22-23
     - Rathjens & Fieg 2019, 10SP1 Ex1b, Fig. 3a
     - 68 476 → 68 410 $/an (tuyauterie 35 %)
     - −0,10 %
   * - Distances de Manhattan, tuyauterie par courant, Δp de ligne
     - Souza, Khanam & Mohanty 2016, Tables 7, 9, 14
     - 8 distances sur 8 ; configuration A 468 249 → 468 677 $/an
     - +0,09 %
   * - Frottement de Colebrook-White
     - bibliothèque ``fluids`` (``friction.Colebrook``)
     - Re 5·10³ à 10⁶
     - < 10⁻⁸

Tests : ``test_hen_yang2025_layout.py``, ``test_rathjens_fieg_2019.py``,
``test_souza_2016.py``.

**3. Non validé : le gain de la méthode.**

Le gain au point de base (Ex1, λ = 1, 200 $/m, 5 graines, ``physics="esm"``)
vaut **27,77 %** en moyenne : c'est un **résultat** du modèle, sans référence
externe. On le borne seulement :

- **optimum local** : le GA ne garantit pas l'optimum global. Comparé au
  meilleur réseau connu (tous les réseaux trouvés, rechiffrés sur la même
  implantation), l'écart des 5 graines vaut 7,25 / 6,36 / 5,57 / 0 / 7,27 % ;
- **paramètres de tuyauterie** (prix, exposant, vitesse, isolant) : ordres de
  grandeur, testés en sensibilité, à remplacer par les données du site.

Les deux réseaux d'une graine, tracés par ``plot_hen`` (GA réduit 10 × 4 pour
que l'exemple s'exécute en quelques minutes ; ce n'est pas le budget de
l'article) :

.. code-block:: python

   from PinchAnalysis import HEN
   import PinchAnalysis

   cas = HEN.load_case("yang2025_ex1")
   plan = HEN.synthetic_layout(cas, 1.0, pipe_cost_per_m=200.0, physics="esm",
                               insulation_thickness=0.04)
   aveugle = HEN.solve_yang2025(cas, n_stages=8, pop_size=10, max_gen=4, seed=1)
   avec = HEN.solve_layout_aware(cas, plan, n_stages=8, pop_size=10, max_gen=4, seed=1)
   lay_aveugle = HEN.network_layout_cost(aveugle.exchangers, plan).total_annual
   print("aveugle", round(aveugle.tac), round(lay_aveugle), round(aveugle.tac + lay_aveugle), aveugle.n_units)
   print("avec", round(avec.tac), round(avec.layout_annual), round(avec.tac_with_layout), avec.n_units)
   etude = PinchAnalysis.Object(HEN.case_to_dataframe(cas))
   fig_a = etude.plot_hen(aveugle)
   fig_b = etude.plot_hen(avec)

Sortie réelle (energysystemmodels 202612181713, 18/12/2026) :

.. code-block:: text

   aveugle 96466 364800 461266 14
   avec 100979 234891 335871 9

Le réseau avec implantation paie 4 513 $/an de plus en échangeurs et en
utilités, et 129 909 $/an de moins en lignes : 335 871 contre 461 266 $/an
(−27,19 % sur cette graine), avec 9 unités au lieu de 14.

.. figure:: ../images/006_hen_plot_implantation_aveugle.svg
   :alt: Optimum aveugle de Yang 2025 Ex1
   :align: center
   :width: 100%

   Optimum aveugle (Yang 2025 Ex1, graine 1) : TAC 96 466 + lignes 364 800 =
   461 266 $/an, 14 unités. Sortie réelle de ``plot_hen``.

.. figure:: ../images/006_hen_plot_implantation_avec.svg
   :alt: Optimum avec implantation, Yang 2025 Ex1
   :align: center
   :width: 100%

   Optimum avec implantation (même graine) : TAC 100 979 + lignes 234 891 =
   335 871 $/an, 9 unités. Sortie réelle de ``plot_hen``.

.. admonition:: Sources
   :class: validation

   Source : **L. Yang et al., Chem. Eng. Sci. 301 (2025) 120732,
   doi:10.1016/j.ces.2024.120732** ;
   **M. Rathjens & G. Fieg, Energies 12(5) (2019) 784,
   doi:10.3390/en12050784** ; **R. D. Souza, S. Khanam & B. Mohanty, Energy 101
   (2016) 484-495, doi:10.1016/j.energy.2016.02.040** ; **Z. Hadid &
   Z. Bouyahiaoui, *Synthèse de réseaux d'échangeurs de chaleur tenant compte de
   l'implantation*, en rédaction (2026)**.
