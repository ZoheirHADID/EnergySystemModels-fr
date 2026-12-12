.. _pinch_reseau:

Réseaux d'échangeurs : deux méthodes, deux questions
====================================================

À quoi ça sert
--------------

Savoir qu'il existe 602,5 kW à récupérer ne dit pas **comment** les récupérer.
Le module propose deux réseaux d'échangeurs, et c'est ici qu'il faut choisir :

.. list-table::
   :header-rows: 1
   :widths: 22 26 26 26

   * - Méthode
     - Question à laquelle elle répond
     - Ce qu'elle optimise
     - Référence
   * - ``graphical_hen_design()``
     - « Quelle est la consommation d'utilité minimale, et où est le goulot ? »
     - l'énergie (utilités)
     - Kemp 2007
   * - ``optimal_hen_design(modele)``
     - « Quel réseau coûte le moins cher ? »
     - le coût total annualisé (utilités + surface)
     - Yee & Grossmann 1990

Trois autres méthodes (transbordement de Papoulias & Grossmann 1983,
algorithme hybride de Yang et al. 2025, implantation) sont décrites avec leurs
validations dans :doc:`methodes_hen`.

Les deux réponses **divergent légitimement** : Yee & Grossmann montrent
(p. 1183) que les réseaux optimaux en coût placent parfois un échangeur *à
travers* le pincement, ce que la règle heuristique interdit. Payer un peu plus
d'utilité pour économiser beaucoup de surface peut être optimal — et c'est
invisible pour une méthode qui ne regarde que l'utilité.

.. warning::

   Ne cherchez pas à « corriger » l'une par l'autre : aligner l'une sur l'autre
   détruirait la validité de celle qu'on aligne. Le choix appartient à
   l'ingénieur, selon la question posée.

Méthode graphique — le réseau à utilité minimale
------------------------------------------------

.. code-block:: python

   import pandas as pd
   from PinchAnalysis import PinchAnalysis

   df = pd.DataFrame({
       'id': [1, 2, 3, 4],
       'name': ['H1', 'H2', 'C1', 'C2'],
       'Ti': [200, 125, 50, 45],
       'To': [50, 45, 250, 195],
       'mCp': [3.0, 2.5, 2.0, 4.0],
       'dTmin2': [5, 5, 5, 5],
       'integration': [True, True, True, True],
   })
   pinch = PinchAnalysis.Object(df)          # U = 1000 W/m²·K par défaut

   reseau = pinch.graphical_hen_design()     # plot=True pour dessiner
   print(reseau[['HS_name', 'CS_name', 'HeatExchanged', 'delta_tlm', 'ExchangeArea']].round(2))
   print(f"récupéré : {pinch.total_heat_recovered} kW "
         f"({pinch.percent_recovered:.1f} % de la cible)")

Sortie réelle :

.. code-block:: text

     HS_name CS_name  HeatExchanged  delta_tlm  ExchangeArea
   0      H1      C2         420.00      23.27         18.05
   1      H2      C1         130.00      15.61          8.33
   2      H1      C2          15.00      10.61          1.41
   3      H2      C2           3.12      10.23          0.31
   récupéré : 568.125 kW (94.3 % de la cible)

L'échangeur principal **H1 → C2** récupère 420 kW au-dessus du pincement,
**H2 → C1** en récupère 130 kW, et deux petits appariements complètent la
récupération en dessous. Chaque ligne fournit le ``ΔT`` logarithmique, l'aire
``ExchangeArea`` et le produit ``UA`` (avec ``U`` = 1000 W/m²·K par défaut,
modifiable par l'argument ``U`` de ``Object`` ou de ``graphical_hen_design``).

Le réseau ne récupère que **94,3 %** de la cible : les 5,7 % restants
(34,4 kW) sont l'écart assumé de la construction graphique, qui n'apparie que
les combinaisons permises par les règles du pincement.

.. figure:: ../images/006_pinch_plot_hen.svg
   :alt: Réseau d'échangeurs de chaleur (sortie réelle)
   :align: center

   Sortie réelle de ``graphical_hen_design(plot=True)``. Chaque flux chaud (H1,
   H2) chemine à travers ses échangeurs vers les flux froids (C1, C2), avec les
   températures d'entrée/sortie à chaque nœud et la puissance échangée.

Superstructure étagée — le réseau au coût le plus faible
--------------------------------------------------------

La superstructure de Yee & Grossmann (1990) place ``n_stages`` étages de
mélange entre les courants et optimise simultanément les appariements, leurs
charges et les utilités. Le modèle de coût est **fourni** — aucun coefficient
n'est deviné : soit la Table 1 publiée, soit vos propres coûts.

.. code-block:: python

   from PinchAnalysis.functions.calculation_optimal_HEN import HenCostModel

   modele = HenCostModel.yee_grossmann_1990_table1(dTmin=10.0)
   resultat = pinch.optimal_hen_design(modele)

   print(resultat.df_exchangers[['stage k', 'HS_name', 'CS_name',
                                 'HeatExchanged', 'ExchangeArea']].round(2))
   print(f"TAC retenu     : {resultat.tac:,.0f}   ({resultat.provenance})")
   print(f"TAC graphique  : {resultat.tac_graphical:,.0f}")
   print(f"Gain           : {resultat.gain_vs_graphical:,.0f} "
         f"({resultat.gain_vs_graphical_pct:+.1f} %)")

Sortie réelle :

.. code-block:: text

     stage k HS_name CS_name  HeatExchanged  ExchangeArea
   0        1      H1      C2         230.82         15.81
   1        0      H1      C2         135.40          4.90
   2        1      H2      C1         113.32         10.30
   3        0      H1      C1          53.78          1.46
   4        1      H2      C2          49.18          4.99
   TAC retenu     : 38,509   (superstructure etagee (Yee & Grossmann 1990))
   TAC graphique  : 39,181
   Gain           : 672 (+1.7 %)

Sur ce cas, la superstructure gagne **1,7 %** de coût total. Elle accepte
**5 unités au lieu de 4** et **37,5 m² au lieu de 28,1 m²**, mais économise
davantage d'utilité : ``Qh`` passe de 417,5 à 507,5 kW et ``Qc`` de 87,5 à
67,5 kW par rapport au réseau graphique — le surcoût de surface (≈ 800 $/an à
30 $/m²·an) est largement couvert. C'est exactement l'arbitrage que la méthode
graphique ignore, et il est chiffré ici avec **le même modèle de coût** pour les
deux réseaux.

Ce que l'on obtient d'autre
---------------------------

- ``resultat.df_exchangers`` — le réseau, **aux mêmes colonnes** que
  ``df_exchangers`` de la méthode graphique : ``draw_hen_from_df`` le dessine
  sans adaptation, à partir de ``PinchAnalysis.functions.draw_hen_from_df``.
- ``resultat.df_utilities`` — une ligne par chauffeur / refroidisseur
  (courant, puissance, coût annuel).
- ``resultat.breakdown`` — la décomposition du TAC : ``opex_utilities``,
  ``capex_fixed``, ``capex_area``, ``n_units``, ``area_m2``,
  ``max_dt_violation`` (0 = réseau conforme au ``ΔTmin``).
- ``resultat.solver`` — le journal des optimisations : deux passes (lisse puis
  contrainte), trois départs déterministes pour la passe lisse.
- ``resultat.provenance`` — le réseau retenu : superstructure ou méthode
  graphique. La proposition graphique est **incluse parmi les candidats**, donc
  l'optimum ne peut jamais être pire qu'elle sur le même modèle
  (``gain_vs_graphical >= 0`` par construction). Elle n'est jamais écrasée :
  ``pinch.df_exchangers`` reste intact.

Ce qu'on personnalise
---------------------

.. list-table::
   :header-rows: 1
   :widths: 24 56 20

   * - Paramètre
     - Effet
     - Valeur / plage
   * - ``U`` (``Object``, ``graphical_hen_design``)
     - Coefficient d'échange procédé-procédé de la méthode graphique
     - W/m²·K, défaut ``1000.0``
   * - ``HenCostModel.yee_grossmann_1990_table1(dTmin=…, ca=…, beta=…, kf=…, cf=…)``
     - Jeu de coûts **publié** : vapeur 450 K à 80 $/(kW·an), eau 20 $/(kW·an),
       ``U`` = 0,8 / 1,2 kW/(m²·K), exposant 0,6 ; les surcharges ``kf`` et
       ``cf`` ne figurent pas dans la Table 1 et restent modifiables
     - ``dTmin`` > 0 ; ``ca`` ≥ 0 ; ``kf`` > 0
   * - ``HenCostModel(hot_utility=…, cold_utility=…, cf, ca, beta, kf, u_process, u_utility, dTmin)``
     - Modèle de coût complet, avec vos utilités (``UtilitySpec`` : nom,
       température d'entrée, coût, température de sortie pour une utilité
       sensible)
     - toutes les valeurs en unités cohérentes
   * - ``n_stages`` (``optimal_hen_design``)
     - Nombre d'étages de la superstructure ; défaut
       ``max(N_chauds, N_froids)``, la borne usuelle
     - entier ≥ 1
   * - ``include_graphical=False``
     - N'ajoute pas le réseau graphique aux candidats (l'optimum peut alors lui
       être supérieur)
     - ``True`` (défaut) / ``False``

Variante : le cas publié Yee & Grossmann 1990 (Exemple 1)
---------------------------------------------------------

Ce cas est celui qui montre *pourquoi* les deux méthodes divergent : la règle
heuristique n'y est pas optimale. Températures publiées en K (converties ici
en °C, les écarts sont identiques), ``ΔTmin = 1 K``.

.. code-block:: python

   # variante : le cas publié Yee & Grossmann 1990, Exemple 1 (ΔTmin = 1 K)
   from PinchAnalysis.functions.calculation_optimal_HEN import UtilitySpec

   K = 273.15
   df_yg = pd.DataFrame({
       'id': [1, 2, 3, 4], 'name': ['H1', 'H2', 'C1', 'C2'],
       'Ti': [443.0 - K, 423.0 - K, 293.0 - K, 353.0 - K],
       'To': [333.0 - K, 303.0 - K, 408.0 - K, 413.0 - K],
       'mCp': [30.0, 15.0, 20.0, 40.0], 'dTmin2': [0.5] * 4})
   etude_yg = PinchAnalysis.Object(df_yg, U=800.0)
   modele_yg = HenCostModel(
       hot_utility=UtilitySpec(name="HU 450 K", t_in=450.0 - K, cost=80.0),
       cold_utility=UtilitySpec(name="CU 293-313 K", t_in=293.0 - K, t_out=313.0 - K,
                                cost=20.0),
       cf=0.0, ca=1000.0, beta=0.6, kf=1.0, u_process=0.8, u_utility=0.8, dTmin=1.0)
   res_yg = etude_yg.optimal_hen_design(modele_yg)
   print(f"Qh,min / Qc,min : {etude_yg.Heating_duty:.1f} / {etude_yg.Cooling_duty:.1f} kW")
   print(f"TAC retenu      : {res_yg.tac:,.0f}   TAC graphique : {res_yg.tac_graphical:,.0f}")
   print(f"Gain            : {res_yg.gain_vs_graphical:,.0f} "
         f"({res_yg.gain_vs_graphical_pct:+.1f} %)")

Sortie réelle :

.. code-block:: text

   Qh,min / Qc,min : 0.0 / 400.0 kW
   TAC retenu      : 100,213   TAC graphique : 174,146
   Gain            : 73,932 (+42.5 %)

Le réseau graphique coûte **174 146 $/an**, l'optimum de la superstructure
**100 213 $/an** : **−42,5 %**. Le TAC publié par Yee & Grossmann (MINLP
DICOPT, p. 1177) est de **80 274 $/an** : l'écart de **+25 %** est le prix
d'une relaxation lisse sans variables binaires, et il est **documenté** plutôt
que masqué (voir :doc:`limites`).

Pièges
------

- **N'appelez pas ``optimal_hen_design`` pour connaître ``Qh,min``** : le modèle
  de coût y arbitre utilité contre surface et peut placer un échangeur à
  travers le pincement. Pour la cible énergétique, c'est ``Heating_duty``.
- **Une superstructure mal fournie donne un faux optimum.** ``cf``, ``ca``,
  ``beta`` et ``kf`` doivent être cohérents entre eux et avec l'unité monétaire
  du prix des utilités — un ``kf`` laissé à 1 au lieu de 0,298 fait préférer la
  surface à l'énergie.
- **L'optimum est local** : la fonction objectif n'est pas convexe (coût d'aire
  en ``LMTD^-β``). Le point de départ est déterministe, donc deux appels sur les
  mêmes données rendent le même réseau — mais un autre jeu de départs peut
  donner un meilleur optimum. Les trois départs internes limitent ce risque,
  sans le supprimer.
- **``n_stages`` trop grand** alourdit le NLP sans garantir un meilleur
  résultat ; le défaut ``max(N_chauds, N_froids)`` est la borne usuelle.
- **Un seul type de courant** : sans au moins un flux chaud *et* un flux froid,
  ``optimal_hen_design`` lève ``ValueError`` (message nommé).

Pour aller plus loin
--------------------

- La méthode énergétique (cascade, pincement) : :doc:`methode`.
- Les limites assumées de l'optimisation : :doc:`limites`.
- Les tests de référence de la bibliothèque :
  ``test/PinchAnalysis/test_calculation_optimal_HEN.py`` (bilans, ``ΔTmin``,
  déterminisme, cas Yee & Grossmann).
- L'article : T. F. Yee & I. E. Grossmann, *Computers chem. Engng* 14(10)
  (1990) 1165-1184 — Table 1 p. 1171 (coûts), éq. 9 (LMTD de Chen).

.. admonition:: Validation : l'exemple publié
   :class: validation

   **Yee & Grossmann (1990) : superstructure et MINLP**, et l'écart publié de l'optimisation par superstructure assumé par la documentation.

   Source : **T. F. Yee & I. E. Grossmann, *Simultaneous optimization models for heat integration - II*, Comput. Chem. Eng. 14 (1990) 1165-1184**.