.. _pinch_validations:

Annexe A — Validations et références bibliographiques
=====================================================

À quoi ça sert
--------------

Cette page réunit, pour les méthodes 1 à 6, les cas publiés que la librairie
retrouve : la référence (table, figure ou page), la valeur publiée, la valeur
calculée, l'écart et le test qui la rejoue dans ``test/PinchAnalysis/``. Les
écarts sont ceux mesurés le 12/12/2026. Chaque page de méthode reprend ses
propres lignes dans son encadré « Validation ».

Tableau des cas publiés
-----------------------

.. list-table::
   :header-rows: 1
   :widths: 20 20 34 14 12

   * - Référence
     - Modèle ESM
     - Cas publié → valeur ESM
     - Écart
     - Test
   * - Linnhoff & Hindmarsh 1983, Tables 1-2 p. 746-747
     - ``PinchAnalysis.PinchAnalysis.Object`` (cascade)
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

Réseaux publiés rejoués
-----------------------

``HEN.solve_published`` impose la topologie de la figure publiée et part des
charges publiées ; ``plot_hen`` trace le réseau obtenu.

.. code-block:: python

   from PinchAnalysis import HEN
   import PinchAnalysis

   for nom in ("yee_grossmann1990_ex1", "huang2012_ex1"):
       cas = HEN.load_case(nom)
       r = HEN.solve_published(cas)
       print(nom, r.status, round(r.tac_exact), r.n_units)
       fig = PinchAnalysis.Object(HEN.case_to_dataframe(cas)).plot_hen(r)

Sortie réelle (energysystemmodels 202612181713, 18/12/2026) :

.. code-block:: text

   yee_grossmann1990_ex1 solved 80479 5
   huang2012_ex1 solved 76358 3

``tac_exact`` recalcule les surfaces avec la moyenne logarithmique exacte ;
``tac``, l'objectif du NLP (approximation de Chen), vaut 81 000 et 76 445 $/an.

.. figure:: ../images/006_hen_plot_publie_yee1990.svg
   :alt: Réseau publié de Yee & Grossmann 1990 rejoué
   :align: center
   :width: 100%

   Yee & Grossmann 1990, Fig. 6 : topologie publiée réoptimisée, 80 479 $/an
   pour 80 274 publiés (+0,25 %), 5 unités. Sortie réelle de ``plot_hen``.

.. figure:: ../images/006_hen_plot_publie_huang2012_ex1.svg
   :alt: Réseau publié de Huang et al. 2012 Ex1 rejoué
   :align: center
   :width: 100%

   Huang, Al-mutairi & Karimi 2012, Ex1 : 76 358 $/an pour 76 327 publiés
   (+0,04 %), 3 unités. Sortie réelle de ``plot_hen``.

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

- Les méthodes, une par page : :doc:`methode`, :doc:`graphique`,
  :doc:`transbordement`, :doc:`superstructure`, :doc:`yang2025`,
  :doc:`implantation`.
- Les cas limites et les refus : :doc:`limites`.
