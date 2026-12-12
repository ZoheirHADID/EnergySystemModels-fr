.. _pinch_methodes_hen:

Réseaux d'échangeurs : toutes les méthodes et leurs validations
===============================================================

À quoi ça sert
--------------

Cette page recense **toutes** les méthodes de synthèse de réseaux d'échangeurs
(HEN, *heat exchanger network*) de la librairie, dit à quelle question chacune
répond, et montre pour chacune le cas publié qu'elle retrouve, avec l'ouvrage,
la table ou la figure, et l'écart mesuré.

Choisir la méthode se fait par un seul appel :
``PinchAnalysis.Object.hen_design(method=...)``. Les deux méthodes historiques
(graphique et superstructure étagée, :doc:`reseau_echangeurs`) rendent les
mêmes résultats qu'avant ; les méthodes ajoutées le 12/12/2026 sont des
options.

Installation de l'algorithme génétique (Yang 2025, implantation) :

.. code-block:: bash

   pip install energysystemmodels[hen]      # ajoute pymoo ; gekko/IPOPT est déjà requis

Sans ``pymoo``, l'appel lève ``MissingOptionalDependencyError`` : pas de repli
silencieux.

Les méthodes au choix
---------------------

.. list-table::
   :header-rows: 1
   :widths: 16 26 30 28

   * - ``method=``
     - Méthode et source
     - Question à laquelle elle répond
     - Résultat
   * - ``"graphical"`` (défaut)
     - Méthode graphique, réseau MER — Linnhoff & Hindmarsh (1983), Kemp (2007)
     - Utilité minimale et position du pincement
     - ``DataFrame`` (``etude.df_exchangers``)
   * - ``"transshipment"``
     - Transbordement LP + MILP — Papoulias & Grossmann (1983)
     - Utilités minimales, **nombre minimal d'unités**, appariements par
       sous-réseau
     - ``HEN.TransshipmentResult`` (``etude.hen_transshipment``)
   * - ``"stagewise"``
     - Superstructure étagée, SLSQP — Yee & Grossmann (1990)
     - Réseau de coût total annualisé (TAC) minimal
     - ``OptimalHENResult`` (``etude.optimal_hen``)
   * - ``"yang2025"``
     - Algorithme génétique (pymoo) + IPOPT (gekko) sur superstructure étendue —
       Yang et al. (2025)
     - TAC minimal avec **plusieurs utilités placées au mieux** dans le réseau
     - ``HEN.HenResult`` (``etude.hen_yang2025``)
   * - ``"layout"``
     - Yang (2025) + coût d'implantation (distance de Manhattan) — Hadid &
       Bouyahiaoui (2026, en rédaction)
     - TAC minimal **tuyauterie, pompage et déperditions compris**
     - ``HEN.HenResult`` (``etude.hen_layout``)

Deux solveurs complémentaires sont accessibles par l'API ``PinchAnalysis.HEN`` :

- ``HEN.solve_sequential`` : transbordement dont le MILP (P2) pénalise chaque
  appariement par le coût de sa ligne, puis NLP par étages. C'est un
  **deuxième solveur**, indépendant de l'algorithme génétique, pour contrôler
  le réseau trouvé en tenant compte de l'implantation.
- ``HEN.solve_layout_hybrid`` : les topologies du séquentiel (aveugle et avec
  implantation) servent d'amorces au génétique avec implantation ; le meilleur
  des trois candidats est retenu (``résultat.search``).

.. warning::

   Les méthodes ne répondent pas à la même question et leurs réseaux diffèrent
   légitimement. Pour la cible énergétique (``Qh,min``), lire
   ``Heating_duty`` : une méthode de coût peut placer un échangeur à travers le
   pincement si l'économie de surface le justifie (Yee & Grossmann 1990,
   p. 1183).

Exemple : un même procédé, quatre méthodes
------------------------------------------

Deux flux chauds, deux flux froids, ``ΔTmin = 10 °C``, coûts de la Table 1 de
Yee & Grossmann (1990).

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
   print("Qh,min / Qc,min :", etude.Heating_duty, etude.Cooling_duty)

   # 1. Transbordement : utilités minimales et nombre minimal d'unités
   t = etude.hen_design(method="transshipment", model=modele)
   print(t.status, "| unités :", t.n_units, "| pincement :", t.pinches)
   print(t.df_matches)

   # 2. Yang 2025, topologie imposée (déterministe)
   topo = [("H1", "C1", 1), ("H1", "C2", 2), ("H2", "C1", 2)]
   r = etude.hen_design(method="yang2025", model=modele, n_stages=2, topology=topo)
   print(f"TAC {r.tac:.0f} (exact {r.tac_exact:.0f}) ; {r.n_units} unités")

   # 3. Même réseau, implantation comprise (positions en mètres)
   pos = {"H1": (0, 0, 0), "H2": (0, 30, 0), "C1": (50, 0, 0), "C2": (50, 30, 0),
          "HU": (-20, 0, 0), "CU": (80, 0, 0)}          # HU, CU : utilités du modèle
   rl = etude.hen_design(method="layout", model=modele, n_stages=2,
                         topology=topo, positions=pos)
   print(f"TAC {rl.tac:.0f} + implantation {rl.layout_annual:.0f} = {rl.tac_with_layout:.0f}")

Sortie réelle (12/12/2026) :

.. code-block:: text

   Qh,min / Qc,min : 20.0 60.0
   P2 optimal | unités : 6 | pincement : [85.0]
     hot cold  subnetwork      Q
   0  H1   C2           0  240.0
   1  H2   C1           0   90.0
   2  HU   C1           0   20.0
   3  H1   C1           1   90.0
   4  H2   C1           1   30.0
   5  H2   CU           1   60.0
   TAC 11933 (exact 11932) ; 6 unités
   TAC 11933 + implantation 40277 = 52209

Lecture :

- Le transbordement retrouve les utilités de la cascade (20 / 60 kW) et
  découpe le problème en deux sous-réseaux de part et d'autre du pincement
  (85 °C décalé) : 6 unités au minimum, utilités comprises.
- ``tac`` utilise la moyenne logarithmique approchée de Chen (1987) ;
  ``tac_exact`` la vraie LMTD. L'écart (1 $/an ici) est celui de
  l'approximation.
- Avec les positions données, la tuyauterie coûte **3,4 fois** le réseau
  lui-même : c'est ce que la méthode ``"layout"`` met dans la fonction
  objectif quand on la laisse chercher la topologie.

Sans ``topology=``, l'algorithme génétique cherche la topologie
(``pop_size``, ``max_gen``, ``seed``). ``r.df_exchangers`` a les colonnes de
la méthode graphique et se dessine avec ``draw_hen_from_df`` ; chauffeurs et
refroidisseurs sont dans ``r.df_utilities``.

Ce qu'on personnalise
---------------------

.. list-table::
   :header-rows: 1
   :widths: 30 50 20

   * - Paramètre
     - Effet
     - Défaut
   * - ``n_stages``
     - Nombre d'étages de la superstructure
     - ``max(N_chauds, N_froids)``
   * - ``topology=[(chaud, froid, étage), …]``
     - Impose les appariements ; seul le NLP (IPOPT) tourne
     - ``None`` (GA)
   * - ``pop_size``, ``max_gen``, ``seed``, ``workers``
     - Taille, durée et graine du GA ; ``workers`` parallélise sans changer le
       résultat
     - —
   * - ``extreme_utility={"H1": "CW"}``, ``extreme_utility_gene=True``
     - Utilité placée en bout de courant, imposée ou laissée au GA
     - —
   * - Colonne ``h`` du tableau des flux [kW/(m²·K)]
     - Coefficient de film par courant ; ``U = 1/(1/h1 + 1/h2)`` (Yang 2025).
       Sans colonne, ``h = 2·u_process`` du ``HenCostModel``
     - aucune valeur devinée
   * - ``positions={nom: (x, y, z)}`` (``"layout"``)
     - Implantation réelle en mètres
     - obligatoire
   * - ``physics="article"`` / ``"esm"``
     - Lignes chiffrées par les formules de l'article ou par les classes de la
       librairie (DN nominal ``PipeInsulationAnalysis``, perte de charge
       ``StraightPipe.line_pressure_drop``, eau CoolProp, isolant 40 mm)
     - ``"article"``
   * - ``routing=``
     - Tracé : Manhattan 3D, ``HEN.ImposedPaths``, ``HEN.RackGraph``,
       ``HEN.DistanceMatrix``, ``HEN.DetourFactor``, ``HEN.UtilityHeader``
     - Manhattan 3D
   * - ``reoptimize=True``
     - Réoptimise les débits avec le coût d'implantation dans le NLP
     - ``False``
   * - ``pipe_cost_per_m``, ``dn_exponent``, ``dn_cost_table``, ``u_loss``,
       ``max_dp_pa``, ``pump_capex_coeffs``
     - Coûts et hydraulique de la tuyauterie : à remplacer par les données du
       site
     - 200 $/m au DN100, exposant 0,6, 1,5 W/(m·K)

Validations : les cas publiés retrouvés
---------------------------------------

Chaque méthode est confrontée aux valeurs publiées par un test de
``test/PinchAnalysis/``. Les écarts sont ceux mesurés le 12/12/2026.

.. list-table::
   :header-rows: 1
   :widths: 20 20 34 14 12

   * - Référence
     - Modèle ESM
     - Cas publié → valeur ESM
     - Écart
     - Test
   * - Linnhoff & Hindmarsh 1983, Tables 1-2 p. 746-747
     - ``PinchAnalysis.Object`` (cascade)
     - TC3 : utilités minimales 107,5 / 40 kW → 107,5 / 40 kW
     - 0
     - ``test_linnhoff_hindmarsh_1983.py``
   * - Papoulias & Grossmann 1983, Tables 1-3 p. 715-717
     - ``HEN.transshipment``
     - 4SP1 : 128 / 250 kW, 5 unités ; H2-C1 interdit : 260 / 382 kW, 5 unités ;
       7SP4 : 8 390 / 6 618, 10 unités ; 10SP1 : 1 877 kW, 10 unités
     - < 1 kW, unités exactes
     - ``test_papoulias_grossmann_1983.py``
   * - Yee & Grossmann 1990, Table 1 et Ex. 1
     - ``optimal_hen_design`` (SLSQP)
     - TAC 80 274 $/an → 100 213 $/an (relaxation sans binaires)
     - +25 % (déclaré)
     - ``test_calculation_optimal_HEN.py``
   * - Yee & Grossmann 1990, Fig. 6 (réseau publié)
     - ``HEN.published_network_tac``, ``HEN.solve_published``
     - 80 274 $/an → 80 259 ; topologie réoptimisée 80 479
     - −0,02 % ; +0,25 %
     - ``test_yee_grossmann_1990.py``
   * - Toffolo 2009, Fig. 7
     - ``HEN.network_tac`` (topologie libre)
     - 4SP : 82 363 → 82 359 $/an ; 6SP : 573,2 → 573,1 k$/an
     - < 0,05 %
     - ``test_toffolo_2009.py``
   * - Huang, Al-mutairi & Karimi 2012, Table 1 et Fig. 3-5 p. 36
     - ``HEN.solve_yang2025(..., substream_bounds="huang2012")``
     - Ex1 76 327 → 76 358 ; Ex2 95 643 → 95 665 ; Ex3 128 169 → 128 224
     - < 0,05 %
     - ``test_huang_karimi_2012.py``
   * - Yang et al. 2025, Table 5 et Fig. 6
     - ``HEN.solve_yang2025`` (GA + IPOPT)
     - Ex2 : 1 116 852 → 1 116 853 $/an ; Ex1 par le GA : 96 041 → 96 466
     - 0 ; +0,44 %
     - ``test_hen_yang2025_layout.py``
   * - Rathjens & Fieg 2019, 10SP1 Ex1b, éq. 22-23, Fig. 3
     - ``HEN.case_layout(cost_model="rathjens2019")``
     - réseau publié 68 476 → 68 410 $/an
     - −0,10 %
     - ``test_rathjens_fieg_2019.py``
   * - Souza, Khanam & Mohanty 2016, Table 7
     - ``HEN.case_layout(cost_model="souza2016")``, ``HEN.UtilityHeader``
     - 8 distances sur 8 ; configuration A 468 249 → 468 677 $/an
     - +0,09 %
     - ``test_souza_2016.py``
   * - Caballero et al. 2021, Table 1, ex. 6
     - cas ``yang2025_ex3`` (donnée de comparaison)
     - meilleur réseau publié : 2 891 064 $/an (avant : 2 892 924)
     - référence, non rejouée
     - —
   * - Hadid & Bouyahiaoui 2026 (en rédaction)
     - ``HEN.solve_layout_aware``, ``HEN.layout_sweep``
     - 80 réseaux du balayage d'origine rechiffrés → identiques ; gain 29,75 %
       à λ = 1, 200 $/m (graine 1)
     - 0
     - ``test_layout_manhattan_article.py``

Ce que montrent ces validations :

- **Cibles énergétiques et nombre d'unités** (Linnhoff, Papoulias) : retrouvés
  exactement ; ce sont des LP/MILP, l'optimum est global.
- **Chiffrage d'un réseau publié** (Toffolo, Yee Fig. 6, Rathjens, Souza) :
  à moins de 0,1 % ; le modèle de coût de chaque article est rejoué tel quel.
- **Recherche du réseau** (Yang, Huang, Yee Ex. 1) : l'optimum est local. Le
  GA retrouve Ex2 de Yang au dollar près, Ex1 à +0,44 % ; la superstructure
  SLSQP reste à +25 % de l'optimum MINLP de Yee & Grossmann.

Limites déclarées
-----------------

- **Toffolo 2009** : seul le chiffrage des réseaux publiés est reproduit, pas
  son algorithme (GA sur graphe).
- **Huang 2012** : les réseaux publiés sont imposés (topologie des figures),
  IPOPT règle débits et températures. Sans les bornes relâchées des branches,
  le réseau de l'Ex3 est hors d'atteinte (283 135 $/an).
- **Souza 2016** : deux coûts de la Table 7 sont intervertis dans la source ; le
  test l'écrit.
- **Optimum local** : le GA et le NLP ne garantissent pas l'optimum global.
  ``HEN.layout_sweep(...).envelope()`` donne l'écart au meilleur réseau connu,
  borne inférieure de la sous-optimalité.
- **Tuyauterie** : les paramètres par défaut (200 $/m au DN100, 1 m/s,
  η = 0,70, 0,10 $/kWh, 8 000 h, 1,5 W/(m·K)) sont des ordres de grandeur de
  l'article, pas des constantes. Avec ``physics="esm"`` (5 graines, λ = 1) :
  tuyauterie +4 à +9 %, pompage −26 à −51 %, déperditions −55 à −63 %, gain de
  la méthode 21,7 à 32,0 % au lieu de 24,4 à 32,3 %.
- **Garde-fou** : un point « solved » d'IPOPT dont un courant ne ferme pas son
  bilan ``F·(T_in − T_out)`` est refusé (statut ``failed: bilan non fermé``).

Pièges
------

- **Ne pas comparer ``tac`` d'une méthode à ``tac_exact`` d'une autre** :
  l'un utilise l'approximation de Chen, l'autre la vraie LMTD.
- **Le GA est long** : quelques minutes pour Ex1 de Yang (Ns = 8, 6 × 3,
  graine 1, ~1,5 min). Pour un résultat reproductible, fixer ``seed`` ou
  imposer ``topology``.
- **λ = 0 doit redonner l'optimum de Yang** : c'est le contrôle de réduction de
  ``HEN.synthetic_layout(cas, 0)`` ; s'il échoue, l'implantation est mal
  saisie.
- **Une utilité sans position** dans ``positions`` est refusée : les clés
  ``HU`` et ``CU`` sont les noms d'utilités du modèle de coût.

Cas publiés embarqués
---------------------

``HEN.load_case(nom)`` charge les données des articles :
``yang2025_ex1`` à ``yang2025_ex4``, ``yang2025_ex1_published_network``,
``huang2012_ex1`` à ``huang2012_ex5``, ``toffolo2009_4sp``,
``toffolo2009_6sp``, ``rathjens2019_10sp1``, ``souza2016_4sp``,
``yee_grossmann1990_ex1``.

.. code-block:: python

   from PinchAnalysis import HEN
   cas = HEN.load_case("yang2025_ex2")
   r = HEN.solve_yang2025(cas, 3,
                          topology=[("H2", "C1", 1), ("H1", "C2", 1), ("H1", "C3", 1)],
                          extreme_utility={"H1": "CW"})
   print(f"exact {r.tac_exact:.1f} ; Chen {r.tac:.0f}")

Sortie réelle :

.. code-block:: text

   exact 1116853.1 ; Chen 1119899

Publié (Yang et al. 2025, Table 5) : **1 116 852 $/an**.

Références
----------

- B. Linnhoff, E. Hindmarsh, *The pinch design method for heat exchanger
  networks*, Chem. Eng. Sci. 38(5) (1983) 745-763.
- I. C. Kemp, *Pinch Analysis and Process Integration*, 2ᵉ éd.,
  Butterworth-Heinemann, 2007.
- S. A. Papoulias, I. E. Grossmann, *A structural optimization approach in
  process synthesis — II. Heat recovery networks*, Comput. Chem. Eng. 7(6)
  (1983) 707-721.
- T. F. Yee, I. E. Grossmann, *Simultaneous optimization models for heat
  integration — II. Heat exchanger network synthesis*, Comput. Chem. Eng.
  14(10) (1990) 1165-1184.
- A. Toffolo, *The synthesis of cost optimal heat exchanger networks with
  unconstrained topology*, Appl. Therm. Eng. 29(17-18) (2009) 3518,
  doi:10.1016/j.applthermaleng.2009.06.009.
- K. F. Huang, E. M. Al-mutairi, I. A. Karimi, *Heat exchanger network
  synthesis using a stagewise superstructure with non-isothermal mixing*,
  Chem. Eng. Sci. 73 (2012) 30-43.
- M. Rathjens, G. Fieg, *Cost-optimal heat exchanger network synthesis based
  on a flexible cost functions framework*, Energies 12(5) (2019) 784,
  doi:10.3390/en12050784.
- R. D. Souza, S. Khanam, B. Mohanty, *Synthesis of heat exchanger network
  considering pressure drop and layout of equipment exchanging heat*, Energy
  101 (2016) 484-495, doi:10.1016/j.energy.2016.02.040.
- J. A. Caballero, L. V. Pavão, C. B. B. Costa, M. A. S. S. Ravagnani, *A novel
  sequential approach for the design of heat exchanger networks*, Front. Chem.
  Eng. 3 (2021) 733186, doi:10.3389/fceng.2021.733186.
- L. Yang, Z. Yang, N. Akram, C. Chang, W. Mo, W. Shen, N. Zhang, R. Smith,
  *A hybrid algorithm framework for heat exchanger networks synthesis
  considering the optimal locations of multiple utilities*, Chem. Eng. Sci.
  301 (2025) 120732, doi:10.1016/j.ces.2024.120732.
- Z. Hadid, Z. Bouyahiaoui, *Synthèse de réseaux d'échangeurs de chaleur
  tenant compte de l'implantation*, article en rédaction (2026).

Pour aller plus loin
--------------------

- Les deux méthodes historiques, en détail : :doc:`reseau_echangeurs`.
- La cascade et le pincement : :doc:`methode`.
- Les cas limites : :doc:`limites`.

.. admonition:: Validation : les exemples publiés
   :class: validation

   **Dix références rejouées** : cibles (Linnhoff & Hindmarsh 1983,
   Papoulias & Grossmann 1983), réseaux publiés chiffrés (Yee & Grossmann 1990
   Fig. 6, Toffolo 2009, Rathjens & Fieg 2019, Souza 2016), réseaux recherchés
   (Huang 2012, Yang et al. 2025 Table 5) et implantation
   (Hadid & Bouyahiaoui 2026). Tests : ``test/PinchAnalysis/``.

   Source : **L. Yang et al., Chem. Eng. Sci. 301 (2025) 120732** ;
   **S. A. Papoulias & I. E. Grossmann, Comput. Chem. Eng. 7 (1983) 707-721** ;
   **T. F. Yee & I. E. Grossmann, Comput. Chem. Eng. 14 (1990) 1165-1184**.
