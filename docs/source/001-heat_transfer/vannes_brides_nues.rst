.. _vannes-brides-nues:

Vannes et brides nues : chaleur économisée par une housse isolante
==================================================================

Le tube est calorifugé, les vannes et les brides sont restées nues ? ``HeatTransfer.BareFittingLoss`` rend la puissance
économisée par pièce une fois la housse posée, puis la chaleur et le combustible économisés par an.

Deux méthodes (``method``) :

- ``table`` (défaut) : économie par vanne à brides, housse de 25 mm, ambiance à 20 °C. C'est la Table 3.11 du BREF, interpolée en
  température et en diamètre. Il suffit de la température du fluide et du diamètre nominal.
- ``longueur_equivalente`` : chaque pièce compte comme une longueur de tube nu.

.. math::

   P = n \, L_{eq} \left[ q_{nu} - q_{\text{calorifugé}} \right], \qquad
   E_{combustible} = \frac{P \, t}{\eta}

``q`` en W/m vient de ``PipeInsulationAnalysis`` (:doc:`pipe_insulation_analysis`).

Premier calcul : une vanne de 150 mm
------------------------------------

.. code-block:: python

    from HeatTransfer import BareFittingLoss

    # BREF ENE (2009), annexe 7.10.2, p. 372 : vanne de 150 mm à 208 °C, housse de 25 mm, 8760 h, chaudière à 80 %
    vanne = BareFittingLoss.Object()
    vanne.method = 'table'
    vanne.T_fluid_degC = 208.0
    vanne.DN = 150
    vanne.n_fittings = 1
    vanne.eta_boiler = 0.80
    vanne.hours = 8760
    vanne.calculate()
    print(f"Puissance économisée : {vanne.saved_each:.0f} W par vanne")
    print(f"Chaleur économisée : {vanne.heat_saved:.2f} GJ/an")
    print(f"Combustible économisé : {vanne.fuel_saved:.2f} GJ/an")

Sortie réelle :

.. code-block:: text

   Puissance économisée : 1751 W par vanne
   Chaleur économisée : 55.22 GJ/an
   Combustible économisé : 69.02 GJ/an

Le document publie 1 751 W et 69,024 GJ/an.

Des brides : la longueur équivalente
------------------------------------

Reliez le fluide (débit, pression, enthalpie) sur ``Inlet`` et donnez ``L_equivalent``. Cette longueur n'a pas de défaut : c'est
une donnée. Le BEE (2016, p. 83) compte 0,6 m de tube nu par bride.

.. code-block:: python

    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.FluidPort.FluidPort import FluidPort

    # valeurs d'exemple : 5 brides nues DN 150 sur de la vapeur à 176 °C, 0,6 m de tube nu par bride
    P = PropsSI('P', 'T', 448.15, 'Q', 1, 'Water')          # saturation à 175 °C
    brides = BareFittingLoss.Object()
    brides.Inlet = FluidPort(fluid='Water', h=PropsSI('H', 'P', P, 'T', 449.15, 'Water'), F=1.0)
    brides.Inlet.P = P
    brides.method = 'longueur_equivalente'
    brides.L_equivalent = 0.6           # m de tube nu par bride (BEE 2016, p. 83)
    brides.n_fittings = 5
    brides.DN = 150
    brides.insulation_thickness = 0.025
    brides.T_amb_degC = 20.0
    brides.eta_boiler = 0.85
    brides.calculate()
    print(f"Par bride : {brides.loss_bare:.0f} W nue, {brides.loss_insulated:.0f} W isolée")
    print(f"Puissance économisée : {brides.power_saved:.0f} W pour {brides.n_fittings} brides")
    print(f"Combustible économisé : {brides.fuel_saved:.1f} GJ/an")

Sortie réelle :

.. code-block:: text

   Par bride : 778 W nue, 78 W isolée
   Puissance économisée : 3500 W pour 5 brides
   Combustible économisé : 129.8 GJ/an

Seule cette méthode tient compte de la température ambiante, de l'épaisseur d'isolant et de l'émissivité : prenez-la pour une
pièce à l'extérieur. L'isolant de la housse est de la laine minérale.

Variante : la table sur plusieurs diamètres
-------------------------------------------

.. code-block:: python

    # variante : la table sur plusieurs diamètres à 208 °C, 10 vannes
    vanne.n_fittings = 10
    for dn in (75, 100, 150, 200, 305):
        vanne.DN = dn
        vanne.calculate()
        print(f"DN {dn} : {vanne.saved_each:.0f} W par vanne, {vanne.fuel_saved:.0f} GJ/an pour 10")

Sortie réelle :

.. code-block:: text

   DN 75 : 865 W par vanne, 341 GJ/an pour 10
   DN 100 : 1029 W par vanne, 406 GJ/an pour 10
   DN 150 : 1751 W par vanne, 690 GJ/an pour 10
   DN 200 : 2505 W par vanne, 987 GJ/an pour 10
   DN 305 : 3775 W par vanne, 1488 GJ/an pour 10

Hors de la table, le calcul est refusé et les résultats sont vidés :

.. code-block:: python

    # hors de la table : refus, pas d'extrapolation
    vanne.T_fluid_degC = 350.0
    try:
        vanne.calculate()
    except ValueError as erreur:
        print(erreur)
    print(vanne.power_saved)

Sortie réelle :

.. code-block:: text

   hors de la Table 3.11 (95 à 315 °C, DN 75 à 305) : 350 °C, DN 305
   None

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 26 10 12 52

   * - Attribut
     - Unité
     - Défaut
     - Rôle
   * - ``method``
     - —
     - ``table``
     - ``table`` ou ``longueur_equivalente``
   * - ``T_fluid_degC``
     - °C
     - vide
     - Température du fluide, sans raccord
   * - ``DN``
     - mm
     - 150
     - Diamètre nominal
   * - ``n_fittings``
     - —
     - 1
     - Nombre de vannes ou de brides
   * - ``L_equivalent``
     - m
     - vide
     - Longueur de tube nu équivalente à une pièce (``longueur_equivalente``) ; à donner
   * - ``insulation_thickness``
     - m
     - 0,025
     - Épaisseur d'isolant (``longueur_equivalente``)
   * - ``emissivity``
     - —
     - 0,9
     - Émissivité de la surface nue (``longueur_equivalente``)
   * - ``T_amb_degC``
     - °C
     - 20
     - Température ambiante (``longueur_equivalente``)
   * - ``eta_boiler``
     - —
     - vide
     - Rendement de la chaudière ; à donner
   * - ``hours``
     - h
     - 8 760
     - Durée annuelle

Résultats : ``saved_each`` (W par pièce), ``power_saved`` (W), ``loss_bare`` et ``loss_insulated`` (W par pièce, méthode
``longueur_equivalente``), ``heat_saved`` et ``fuel_saved`` (GJ/an).

Limites
-------

- **Table : 95 à 315 °C et DN 75 à 305.** Refus au-delà, pas d'extrapolation.
- **Table établie à 20 °C d'ambiance**, sans correction : ``T_amb_degC`` n'y est pas lu.
- **Longueur équivalente : le fluide doit être relié.** Sans raccord, le calcul est refusé.
- **La longueur équivalente est une donnée du relevé**, pas un résultat du modèle.

Dans PyqtSimulator et sur le site
---------------------------------

Nœud « Vannes et brides nues » (493) : une entrée de fluide ``Inlet``, facultative pour la méthode ``table``, obligatoire pour
``longueur_equivalente`` ; pas de sortie.

Scène « Vapeur - purge, condensats, purgeurs et vannes nues (BREF 2009) », dans
**Exemples > 4 - Chaufferie, vapeur et combustion > Réseau de vapeur et condensats** : la vanne de 150 mm à 208 °C.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 46 20 20 14

   * - Cas
     - Publié
     - Calculé
     - Écart
   * - BREF ENE 2009, p. 372 : vanne de 150 mm à 208 °C, puissance
     - 1 751 W
     - 1 751 W
     - nul
   * - BREF, p. 372 : combustible, 8 760 h, chaudière à 80 %
     - 69,024 GJ/an
     - 69,02 GJ/an
     - nul

``longueur_equivalente`` : aucun exemple publié exploitable. Le test vérifie seulement que la pièce isolée perd moins de 30 % de
la pièce nue et que le total vaut le nombre de pièces fois l'écart. Le calcul du tube est validé dans
:doc:`pipe_insulation_analysis`.

- **Commission européenne**, *Reference Document on Best Available Techniques for Energy Efficiency* (BREF ENE), 2009,
  § 3.2.11, Table 3.11, p. 154 ; annexe 7.10.2, p. 372.
- **Bureau of Energy Efficiency**, *Energy Efficiency in Thermal Utilities*, BEE, Inde, 2016, ch. 3, p. 83 : 0,6 m de tube nu
  par bride.
- Tests : ``test/Reference/test_vb154_steam_savings.py``.

Voir aussi
----------

- :doc:`pipe_insulation_analysis` : perte d'un tube nu ou calorifugé ;
- :doc:`epaisseur_economique` : épaisseur économique de calorifuge ;
- :doc:`../002-thermodynamic_cycles/purge_condensats_economies` : purge de chaudière et retour de condensats ;
- :doc:`../004-hydraulic/releve_purgeurs` : relevé de purgeurs ;
- :doc:`../010-achat-energie/rentabilite_actions` : VAN et TRI de l'action.
