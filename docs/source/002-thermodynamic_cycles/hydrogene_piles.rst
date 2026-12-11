.. _hydrogene_piles:

Hydrogène et piles à combustible
================================

Cette page documente les quatre modules « chaîne hydrogène » d'*EnergySystemModels*
(paquet ``ThermodynamicCycles``) :

* :ref:`Electrolyzer <hp_electrolyzer>` — électrolyse de l'eau (power-to-hydrogen) ;
* :ref:`FuelCell <hp_fuelcell>` — pile à combustible H2/O2 (hydrogen-to-power) ;
* :ref:`Reformer <hp_reformer>` — reformage vapeur du méthane (SMR, production d'H2) ;
* :ref:`Gasifier <hp_gasifier>` — gazéification de la biomasse (gaz de synthèse).

Tous suivent le patron ``ThermodynamicCycles`` : une classe ``Object`` dont on règle
les attributs, une méthode ``calculate()``, des ports ``FluidPort`` et un DataFrame
de synthèse ``obj.df``. Ce sont des modèles de type **bilan** (stœchiométrie,
thermochimie, loi de Faraday, équilibre water-gas shift) — sans cinétique détaillée
ni courbe de polarisation — adaptés au niveau « système énergétique »
(dimensionnement power-to-X, cogénération, décarbonation).

.. _hp_electrolyzer:

Electrolyzer (électrolyseur de l'eau)
-------------------------------------

Rôle
~~~~

Convertit une puissance électrique en hydrogène (et oxygène) par électrolyse.
La puissance électrique est reliée aux débits par la loi de Faraday et un rendement ;
la chaleur fatale se déduit par bilan d'énergie.

Réaction :

.. math::

   \mathrm{H_2O(l) \;\rightarrow\; H_2(g) + \tfrac{1}{2}\,O_2(g)}

Grandeurs de référence (constantes du module)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* Constante de Faraday : ``F`` = 96485,332 C/mol ;
* PCS : ``HHV(H2)`` = 141,80 MJ/kg ; PCI : ``LHV(H2)`` = 119,96 MJ/kg ;
* Tension thermoneutre PCS : ``V_tn(HHV)`` = ``HHV·M_H2/(2F)`` ≈ 1,481 V (au-dessus,
  la cellule dégage de la chaleur ; référence du rendement HHV) ;
* Stœchiométrie massique : 1 kg H2 ← 8,94 kg H2O, → 7,94 kg O2 (le ratio
  ``kg O2 / kg H2 = 0,5·M_O2/M_H2 ≈ 7,94``).

Bilans masse & énergie
~~~~~~~~~~~~~~~~~~~~~~~~

Le rendement PCS effectif ``η`` est soit imposé (``eta_HHV``), soit calculé à partir
de la tension de cellule si ``V_cell`` est défini (prioritaire) :

.. math::

   \eta = \frac{V_{tn}(HHV)}{V_{cell}}\;\eta_{faraday}
   \qquad
   \eta_{LHV} = \eta\,\frac{LHV}{HHV}

Débits (loi de définition du rendement PCS ``η = HHV·ṁ_{H2}/P_{el}``) :

.. math::

   \dot m_{H_2} = \frac{\eta\,P_{el}}{HHV}, \quad
   \dot m_{O_2} = 7{,}94\;\dot m_{H_2}, \quad
   \dot m_{H_2O} = \dot m_{H_2} + \dot m_{O_2}

L'eau consommée est obtenue par **conservation exacte de la masse**
(``ṁ_H2O = ṁ_H2 + ṁ_O2``). Chaleur fatale (puissance non convertie en PCS d'H2) :

.. math::

   Q_{fatale} = P_{el} - \dot m_{H_2}\,HHV

Si ``V_cell`` est fourni : courant de pile ``I_stack = P_el/(V_cell·n_cells)``.
Consommation spécifique : ``spec_energy_kWh_per_kg = (P_el/ṁ_H2)/3,6·10⁶``.

Ports (``FluidPort``) : ``H2O_Inlet`` (water), ``H2_Outlet`` (hydrogen),
``O2_Outlet`` (oxygen). Les enthalpies de sortie sont calculées via CoolProp
(``PropsSI``) à ``T_out_degC`` / ``P_out_bar``.

Paramètres (``__init__``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 25 45 15 15

   * - Attribut
     - Description
     - Unité
     - Défaut
   * - ``P_el_W``
     - Puissance électrique absorbée
     - W
     - 1,0e6
   * - ``eta_HHV``
     - Rendement PCS imposé
     - -
     - 0,70
   * - ``V_cell``
     - Tension de cellule (si défini, prioritaire sur ``eta_HHV``)
     - V
     - None
   * - ``n_cells``
     - Nombre de cellules en série
     - -
     - 1
   * - ``eta_faraday``
     - Rendement faradique (0..1)
     - -
     - 1,0
   * - ``T_out_degC``
     - Température des flux produits
     - °C
     - 60,0
   * - ``P_out_bar``
     - Pression de production (H2 sous pression PEM)
     - bar
     - 30,0

Sorties principales : ``eta_HHV_out``, ``eta_LHV_out``, ``mdot_H2``, ``mdot_O2``,
``mdot_H2O`` (kg/s), ``Q_waste`` (W), ``I_stack`` (A), ``spec_energy_kWh_per_kg``.

Exemple
~~~~~~~

.. code-block:: python

    from ThermodynamicCycles.Electrolyzer import Electrolyzer

    ez = Electrolyzer.Object()
    ez.P_el_W = 1.0e6          # 1 MW électrique
    ez.eta_HHV = 0.70          # rendement PCS 70 %
    ez.T_out_degC = 60
    ez.P_out_bar = 30
    ez.calculate()

    print(ez.df)
    # ou, en imposant la tension de cellule :
    ez2 = Electrolyzer.Object()
    ez2.P_el_W = 1.0e6
    ez2.V_cell = 1.85          # V/cellule -> eta = 1.481/1.85
    ez2.eta_faraday = 0.98
    ez2.calculate()

Sortie réelle :

.. code-block:: text

                        Electrolyzer
   Timestamp                     NaN
   P_electrique_kW         1000.0000
   eta_HHV                    0.7000
   eta_LHV                    0.5922
   H2_produit_kg_h           17.7715
   O2_coproduit_kg_h        141.0433
   H2O_consommee_kg_h       158.8148
   Q_fatale_kW              300.0000
   Conso_kWh_par_kg_H2       56.2700
   I_stack_A                     NaN

Index du DataFrame ``ez.df`` (clé ``'Electrolyzer'``) : ``Timestamp``,
``P_electrique_kW``, ``eta_HHV``, ``eta_LHV``, ``H2_produit_kg_h``,
``O2_coproduit_kg_h``, ``H2O_consommee_kg_h``, ``Q_fatale_kW``,
``Conso_kWh_par_kg_H2``, ``I_stack_A``.

Paramètres à personnaliser (Electrolyzer)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 22 28 50

   * - Grandeur
     - Valeur à saisir
     - Effet sur le résultat
   * - ``P_el_W``
     - puissance électrique absorbée par la pile (W, ≥ 0)
     - Tous les débits et la chaleur lui sont proportionnels.
   * - ``eta_HHV``
     - rendement PCS de la fiche constructeur (défaut 0,70)
     - Utilisé seulement si ``V_cell`` est vide.
   * - ``V_cell``
     - tension moyenne d'une cellule au point de fonctionnement (V) ; elle
       monte avec la charge et avec le vieillissement
     - Prioritaire : rendement = 1,481 / ``V_cell`` × ``eta_faraday``.
   * - ``eta_faraday``
     - part du courant qui produit réellement de l'H2 (0 à 1)
     - Multiplie le rendement.
   * - ``n_cells``
     - nombre de cellules en série
     - Ne sert qu'au courant ``I_stack`` ; sans effet sur les débits.
   * - ``T_out_degC``, ``P_out_bar``
     - conditions de sortie des gaz
     - Fixent les enthalpies des ports ; sans effet sur le bilan.

Variante exécutée : ce que coûte un dixième de volt
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La tension de cellule est le chiffre que l'exploitant suit : elle augmente
quand on pousse la charge et quand la pile vieillit. Pour 1 MW électrique :

.. code-block:: python

    # variante : tension de cellule (vieillissement, charge) et chaleur à valoriser
    from ThermodynamicCycles.Electrolyzer import Electrolyzer

    print("V_cell  eta_PCS  kWh/kg  H2 (kg/h)  chaleur (kW)  courant (A)")
    for v in [1.70, 1.85, 2.00, 2.20]:
        ez = Electrolyzer.Object()
        ez.P_el_W = 1.0e6              # 1 MW électrique
        ez.V_cell = v                  # tension moyenne d'une cellule
        ez.n_cells = 300               # cellules en série dans la pile
        ez.eta_faraday = 0.98
        ez.calculate()
        print(f"{v:5.2f}   {ez.eta_HHV_out:6.3f}  {ez.spec_energy_kWh_per_kg:6.1f}  "
              f"{ez.mdot_H2 * 3600:8.2f}  {ez.Q_waste / 1000:11.0f}  {ez.I_stack:10.0f}")

Sortie réelle :

.. code-block:: text

   V_cell  eta_PCS  kWh/kg  H2 (kg/h)  chaleur (kW)  courant (A)
    1.70    0.854    46.1     21.68          146        1961
    1.85    0.785    50.2     19.92          215        1802
    2.00    0.726    54.3     18.43          274        1667
    2.20    0.660    59.7     16.75          340        1515

Lecture : de 1,70 à 2,00 V, chaque 0,15 V de plus par cellule coûte environ
4 kWh par kg d'H2 (+8 à 9 %) et transforme 60 à 70 kW de plus en chaleur. Cette chaleur (ici 15 à
34 % de la puissance électrique) sort au niveau de température de la pile :
c'est elle qu'un projet cherche à valoriser (préchauffage, pompe à chaleur).

.. figure:: ../images/002_electrolyseur_tension.svg
   :alt: Énergie spécifique et chaleur fatale d'un électrolyseur de 1 MW en fonction de la tension de cellule
   :align: center
   :width: 652px

   Même calcul, de 1,5 à 2,2 V par cellule (1 MW, rendement faradique 0,98). Tirets : la
   tension de l'exemple, 1,85 V. L'énergie spécifique est proportionnelle à la tension ; la
   chaleur vaut 1 MW × (1 − 1,481 × 0,98 / V). Le modèle ne contient pas de courbe de
   polarisation : c'est l'exploitant (ou le constructeur) qui fournit la tension.

Cas limites refusés (Electrolyzer)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    from ThermodynamicCycles.Electrolyzer import Electrolyzer

    for reglage in [dict(P_el_W=-5.0), dict(V_cell=0.0)]:
        ez = Electrolyzer.Object()
        for nom, valeur in reglage.items():
            setattr(ez, nom, valeur)
        try:
            ez.calculate()
        except ValueError as erreur:
            print(f"{str(reglage):18s} refusé : {erreur}")

Sortie réelle :

.. code-block:: text

   {'P_el_W': -5.0}   refusé : Electrolyzer: P_el_W (puissance electrique >= 0) requis
   {'V_cell': 0.0}    refusé : Electrolyzer: V_cell doit etre > 0

Pièges (Electrolyzer)
~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    from ThermodynamicCycles.Electrolyzer import Electrolyzer

    # 1) tension sous le seuil d'électrolyse (1,23 V) : acceptée
    ez = Electrolyzer.Object()
    ez.V_cell = 1.0
    ez.calculate()
    print("V_cell 1,0 V : eta_PCS", round(ez.eta_HHV_out, 3),
          "; chaleur", round(ez.Q_waste / 1000, 1), "kW")

    # 2) rendement imposé supérieur à 1 : accepté
    ez = Electrolyzer.Object()
    ez.eta_HHV = 1.2
    ez.calculate()
    print("eta_HHV 1,2 : chaleur", round(ez.Q_waste / 1000, 1), "kW")

    # 3) n_cells laissé à 1 : le courant est celui d'une cellule unique
    ez = Electrolyzer.Object()
    ez.V_cell = 1.85
    ez.calculate()
    print("n_cells 1 : I_stack", round(ez.I_stack), "A")

Sortie réelle :

.. code-block:: text

   V_cell 1,0 V : eta_PCS 1.481 ; chaleur -481.3 kW
   eta_HHV 1,2 : chaleur -200.0 kW
   n_cells 1 : I_stack 540541 A

* **Une tension sous le seuil d'électrolyse est acceptée.** Sous 1,23 V
  (tension réversible de l'eau), il n'y a pas d'électrolyse ; le modèle rend
  pourtant un rendement PCS de 1,481 et une « chaleur fatale » négative. Entre
  1,23 et 1,481 V, un rendement PCS supérieur à 1 est physique (la cellule
  absorbe de la chaleur), mais hors du domaine habituel d'une pile industrielle.
* **Un rendement imposé supérieur à 1** (ou ``eta_faraday`` > 1) passe sans
  message.
* **n_cells vaut 1 par défaut** : ``I_stack`` est alors le courant d'une seule
  cellule recevant toute la puissance (540 kA). Saisissez le nombre réel de
  cellules dès que vous lisez le courant ; ``n_cells = 0`` lève une
  ``ZeroDivisionError``.
* **Le modèle est un bilan**, pas une courbe de polarisation : la tension ne se
  déduit pas de la charge, c'est à vous de la saisir pour chaque point.

.. _hp_fuelcell:

FuelCell (pile à combustible H2/O2)
-----------------------------------

Rôle
~~~~

Réaction inverse de l'électrolyse : convertit l'hydrogène en électricité et chaleur
(hydrogen-to-power, cogénération, stockage power-to-power).

.. math::

   \mathrm{H_2(g) + \tfrac{1}{2}\,O_2(g) \;\rightarrow\; H_2O + électricité + chaleur}

Grandeurs de référence : ``HHV(H2)`` = 141,80 MJ/kg ; ``LHV(H2)`` = 119,96 MJ/kg ;
``V_tn(HHV)`` = 1,481 V ; ``V_rev`` ≈ 1,229 V (25 °C) ; une pile PEM délivre
≈ 0,6–0,7 V/cellule. Stœchiométrie : 1 kg H2 consomme 7,94 kg O2 → 8,94 kg H2O.

Bilans masse & énergie
~~~~~~~~~~~~~~~~~~~~~~~~

Rendement PCS effectif — imposé (``eta_HHV``) ou déduit de la tension (``V_cell``
prioritaire) :

.. math::

   \eta = \frac{V_{cell}}{V_{tn}(HHV)}
   \qquad
   \eta_{LHV} = \eta\,\frac{HHV}{LHV}

Le point de fonctionnement se fixe par le débit d'hydrogène (``mdot_H2_in``) **ou**
par la puissance électrique cible (``P_el_target_W``) :

.. math::

   P_{el} = \eta\,\dot m_{H_2}\,HHV
   \qquad\text{ou}\qquad
   \dot m_{H_2} = \frac{P_{el,cible}}{\eta\,HHV}

Puis ``ṁ_O2 = 7,94·ṁ_H2`` et ``ṁ_H2O = ṁ_H2 + ṁ_O2`` (conservation de la masse).
Chaleur fatale valorisable (cogénération) :

.. math::

   Q_{cogé} = \dot m_{H_2}\,HHV - P_{el}

Ports : ``H2_Inlet`` (hydrogen), ``O2_Inlet`` (oxygen), ``H2O_Outlet`` (water,
enthalpie CoolProp à ``T_out_degC`` / ``P_out_bar``).

Paramètres (``__init__``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 25 45 15 15

   * - Attribut
     - Description
     - Unité
     - Défaut
   * - ``mdot_H2_in``
     - Débit d'hydrogène (si None, déduit de la puissance cible)
     - kg/s
     - None
   * - ``P_el_target_W``
     - Puissance électrique cible (alternative à ``mdot_H2_in``)
     - W
     - None
   * - ``eta_HHV``
     - Rendement PCS imposé (défaut PEM ≈ 0,5)
     - -
     - 0,50
   * - ``V_cell``
     - Tension de cellule (si défini, prioritaire)
     - V
     - None
   * - ``T_out_degC``
     - Température de l'eau produite
     - °C
     - 60,0
   * - ``P_out_bar``
     - Pression de l'eau produite
     - bar
     - 1,5

Au moins l'un de ``mdot_H2_in`` ou ``P_el_target_W`` doit être défini, sinon
``calculate()`` lève ``ValueError``.

Sorties : ``eta_HHV_out``, ``eta_LHV_out``, ``P_el_W`` (W), ``mdot_H2``,
``mdot_O2``, ``mdot_H2O`` (kg/s), ``Q_waste`` (W).

Exemple
~~~~~~~

.. code-block:: python

    from ThermodynamicCycles.FuelCell import FuelCell

    fc = FuelCell.Object()
    fc.P_el_target_W = 500e3      # viser 500 kW électriques
    fc.eta_HHV = 0.55
    fc.T_out_degC = 60
    fc.calculate()

    print(fc.df)                  # débit H2 requis, O2, eau, chaleur cogénération
    print("H2 :", fc.mdot_H2 * 3600, "kg/h")

Sortie réelle :

.. code-block:: text

                      FuelCell
   Timestamp               NaN
   H2_consomme_kg_h    23.0799
   eta_HHV              0.5500
   eta_LHV              0.6501
   P_electrique_kW    500.0000
   Q_cogeneration_kW  409.0910
   O2_consomme_kg_h   183.1731
   H2O_produite_kg_h  206.2530
   H2 : 23.07988203615848 kg/h

Index de ``fc.df`` (clé ``'FuelCell'``) : ``Timestamp``, ``H2_consomme_kg_h``,
``eta_HHV``, ``eta_LHV``, ``P_electrique_kW``, ``Q_cogeneration_kW``,
``O2_consomme_kg_h``, ``H2O_produite_kg_h``.

.. figure:: ../images/002_pile_tension.svg
   :alt: Hydrogène consommé et chaleur de cogénération d'une pile de 500 kW en fonction de la tension de cellule
   :align: center
   :width: 652px

   500 kW électriques visés (``P_el_target_W``), ``V_cell`` de 0,55 à 0,85 V au lieu de
   ``eta_HHV`` : rendement PCS = V / 1,481. Zone grisée : 0,6 à 0,7 V, ordre de grandeur
   d'une pile PEM donné plus haut. À 0,65 V, 28,9 kg/h d'H2 et 640 kW de chaleur ; à
   0,85 V, 22,1 kg/h et 371 kW. Le modèle ne relie pas la tension au courant : la perte de
   tension avec la charge (courbe de polarisation) est à fournir par le constructeur.

.. _hp_reformer:

Reformer (reformage vapeur du méthane, SMR)
-------------------------------------------

Rôle
~~~~

Produit de l'hydrogène à partir de gaz naturel (≈ méthane) et de vapeur d'eau, en
amont d'une pile (SOFC, PEMFC) ou pour la production d'H2. Référence : R. Gicquel,
*Energy Systems*, chap. 18 (convertisseurs électrochimiques), Éq. 18.7/18.14/18.16.

Réactions modélisées
~~~~~~~~~~~~~~~~~~~~~~

.. math::

   \text{(R1)}\quad & \mathrm{CH_4 + H_2O \rightarrow CO + 3\,H_2}
     && \Delta H^0 = +206\,140\ \mathrm{kJ/kmol}\ \text{(endothermique)} \\
   \text{(WGS)}\quad & \mathrm{CO + H_2O \rightleftharpoons CO_2 + H_2}
     && \Delta H^0 = -41\,200\ \mathrm{kJ/kmol}\ \text{(exothermique)}

Bilan global si WGS complet : ``CH4 + 2 H2O → CO2 + 4 H2`` (ΔH = +164 940 kJ/kmol).
Le reformage exige de l'eau (rapport vapeur/carbone ``SC = H2O/CH4 > 1`` pour tout
convertir) et de la **chaleur** (endothermique).

Bilans molaire & énergie
~~~~~~~~~~~~~~~~~~~~~~~~~~

Flux de méthane : ``n_CH4_in`` (mol/s, prioritaire) ou ``mdot_CH4/M_CH4``.
Reformage de la fraction ``X_reform`` du CH4 ; ``n_reform = X_reform·n_CH4``.
Water-gas shift : fraction ``x_wgs`` du CO déplacée ; ``n_shift = x_wgs·n_reform``.
Si ``use_wgs_equilibrium = True``, ``x_wgs`` est calculé à l'équilibre à ``T`` ; sinon ``x_wgs = X_wgs``
(paramètre). Le calcul par défaut, ``Kp/(1+Kp)``, est une approximation : préférez ``wgs_method = 'exact'``
(voir :ref:`reformeur_equilibre`).

Bilan molaire des espèces en sortie :

.. math::

   n_{H_2} &= 3\,n_{reform} + n_{shift} \\
   n_{CO} &= n_{reform} - n_{shift} \\
   n_{CO_2} &= n_{shift} \\
   n_{H_2O,out} &= SC\cdot n_{CH_4} - n_{reform} - n_{shift}

(``ValueError`` si ``n_H2O_out < 0`` : vapeur insuffisante.)
Rendement H2 : ``H2_yield = n_H2/n_CH4`` (mol H2 par mol CH4 alimenté).
Chaleur nette de réaction (endothermique R1 − exothermique WGS) :

.. math::

   Q_{reform} = n_{reform}\,\Delta H_{R1} + n_{shift}\,\Delta H_{WGS}

La constante d'équilibre WGS est ``wgs_Kp(T) = exp(4577,8/T − 4,33)`` (T en K ;
WGS exothermique → Kp décroît avec T). Un bilan atomique interne C/H/O vérifie la
conservation (``_atom_balance_ok``). Ports : ``Fuel_Inlet`` (methane),
``Steam_Inlet`` (water), ``Syngas_Outlet`` (débit massique total du gaz reformé
H2 + CO + CO2 + H2O + CH4 résiduel).

.. note::

   Une SOFC tolère le CO → ``X_wgs = 0`` est un choix courant ; un PEMFC exige
   ``X_wgs → 1`` (H2 le plus pur possible).

Paramètres (``__init__``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 25 45 15 15

   * - Attribut
     - Description
     - Unité
     - Défaut
   * - ``mdot_CH4``
     - Débit de méthane
     - kg/s
     - None
   * - ``n_CH4_in``
     - Flux molaire de méthane (prioritaire si défini)
     - mol/s
     - None
   * - ``steam_carbon_ratio``
     - Rapport vapeur/carbone SC = mol H2O / mol CH4 (>1 requis)
     - -
     - 3,0
   * - ``X_reform``
     - Taux de conversion du CH4 (1,0 = complet)
     - -
     - 1,0
   * - ``X_wgs``
     - Fraction de CO déplacée par WGS (0 = SOFC tolère CO)
     - -
     - 0,0
   * - ``T_reactor_degC``
     - Température réacteur (info + équilibre WGS)
     - °C
     - 800,0
   * - ``use_wgs_equilibrium``
     - Si True, ``x_wgs`` calculé depuis l'équilibre à T
     - bool
     - False
   * - ``wgs_method``
     - ``'legacy'`` : approximation ``Kp/(1+Kp)`` ; ``'exact'`` : équilibre résolu
     - -
     - ``'legacy'``
   * - ``wgs_Kp_method``
     - Constante d'équilibre : ``'correlation'``, ou ``'cantera'`` (données NASA, paquet ``cantera`` requis)
     - -
     - ``'correlation'``

Sorties (mol/s) : ``n_CH4_out``, ``n_H2``, ``n_CO``, ``n_CO2``, ``n_H2O_out`` ;
``mdot_H2`` (kg/s), ``H2_yield``, ``Q_reform_W`` (W), ``Kp_wgs``.

Exemple
~~~~~~~

.. code-block:: python

    from ThermodynamicCycles.Reformer import Reformer

    rf = Reformer.Object()
    rf.n_CH4_in = 1.0             # 1 mol/s de méthane
    rf.steam_carbon_ratio = 3.0   # SC = 3
    rf.X_reform = 1.0             # conversion complète
    rf.X_wgs = 0.0               # SOFC : on laisse le CO
    rf.T_reactor_degC = 800
    rf.calculate()

    print(rf.df)
    print("Rendement H2 :", rf.H2_yield, "mol H2 / mol CH4")
    print("Chaleur reformage :", rf.Q_reform_W / 1000, "kW")

Sortie réelle :

.. code-block:: text

                          Reformer
   Timestamp                   NaN
   CH4_in_mol_h          3600.0000
   SC_ratio                 3.0000
   X_reform                 1.0000
   X_wgs                    0.0000
   H2_yield_mol_per_CH4     3.0000
   H2_produit_kg_h         21.7728
   Q_reform_kW            206.1400
   Kp_wgs                   0.9378
   Rendement H2 : 3.0 mol H2 / mol CH4
   Chaleur reformage : 206.14 kW

Index de ``rf.df`` (clé ``'Reformer'``) : ``Timestamp``, ``CH4_in_mol_h``,
``SC_ratio``, ``X_reform``, ``X_wgs``, ``H2_yield_mol_per_CH4``, ``H2_produit_kg_h``,
``Q_reform_kW``, ``Kp_wgs``.

.. _reformeur_equilibre:

Quelle conversion saisir : la calculer à l'équilibre
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Par défaut, tout le méthane réagit (``X_reform = 1``). C'est vrai à basse pression et haute température, faux sous pression.
Le reformeur ne connaît pas la pression : calculez la conversion avec le réacteur d'équilibre (:ref:`gibbs_reactor`), puis
saisissez-la.

.. code-block:: python

    from ThermodynamicCycles.GibbsReactor import GibbsReactor
    from ThermodynamicCycles.Reformer import Reformer

    ESPECES = ["CH4", "H2O", "CO", "H2", "CO2"]

    def conversion_equilibre(T_degC, P_Pa, vapeur_carbone):
        """Part du méthane reformée à l'équilibre, et composition (fractions molaires)."""
        g = GibbsReactor.Object(species=ESPECES)
        g.Inlet.set_composition({"CH4": 1.0, "H2O": vapeur_carbone}, basis="mole", P=P_Pa, F=1.0)
        g.mode, g.T_out_K = "TP", T_degC + 273.15
        g.calculate()
        y = g.composition_out
        return (y["CO"] + y["CO2"]) / (y["CH4"] + y["CO"] + y["CO2"]), y

    def reformeur(T_degC, vapeur_carbone, **reglages):
        rf = Reformer.Object()
        rf.n_CH4_in, rf.steam_carbon_ratio, rf.T_reactor_degC = 1.0, vapeur_carbone, T_degC
        for nom, valeur in reglages.items():
            setattr(rf, nom, valeur)
        rf.calculate()
        return rf

    EXACT = dict(use_wgs_equilibrium=True, wgs_method="exact", wgs_Kp_method="cantera")

    # Gmehling et al. (2019), exemple 12.6 : 1 100 K, 40 atm, 3,2 mol de vapeur par mol de méthane
    T, P, SC = 1100 - 273.15, 40 * 101325, 3.2
    X, y = conversion_equilibre(T, P, SC)
    rf = reformeur(T, SC, X_reform=X, **EXACT)
    PUBLIE = {"CH4": 0.06074, "H2O": 0.40162, "CO": 0.06308, "H2": 0.41749, "CO2": 0.05707}
    print(f"part du méthane reformée : {X:.4f} (publié : {1 - 0.33580:.4f})")
    for e in ESPECES:
        print(f"{e:4} publié {PUBLIE[e]:.5f}   réacteur de Gibbs {y[e]:.5f}   reformeur {rf.Syngas_Outlet.composition[e]:.5f}")

Sortie réelle :

.. code-block:: text

    part du méthane reformée : 0.6687 (publié : 0.6642)
    CH4  publié 0.06074   réacteur de Gibbs 0.05983   reformeur 0.05983
    H2O  publié 0.40162   réacteur de Gibbs 0.39877   reformeur 0.39877
    CO   publié 0.06308   réacteur de Gibbs 0.06240   reformeur 0.06240
    H2   publié 0.41749   réacteur de Gibbs 0.42064   reformeur 0.42064
    CO2  publié 0.05707   réacteur de Gibbs 0.05836   reformeur 0.05836

.. admonition:: Validation : Gmehling et al. 2019, exemple 12.6
   :class: validation

   **Source.** J. Gmehling, M. Kleiber, B. Kolbe, J. Rarey, *Chemical Thermodynamics for Process Simulation*, 2e éd., 2019,
   exemple 12.6 p. 531-534 et tableau 12.3 p. 535.

   **Montage.** 1 mol de méthane et 3,2 mol de vapeur, 1 100 K, 40 atm, gaz parfaits (code ci-dessus).

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - Part du méthane reformée
        - 0,6642
        - 0,6687
        - +0,7 %
      * - CH₄
        - 0,06074
        - 0,05983
        - −1,5 %
      * - H₂O
        - 0,40162
        - 0,39877
        - −0,7 %
      * - CO
        - 0,06308
        - 0,06240
        - −1,1 %
      * - H₂
        - 0,41749
        - 0,42064
        - +0,8 %
      * - CO₂
        - 0,05707
        - 0,05836
        - +2,3 %

   **Ce que disent les chiffres.** Les cinq fractions sont retrouvées à 2,3 % près. Le livre et le modèle n'utilisent pas les
   mêmes données thermodynamiques.

   **Conclusion.** L'équilibre est validé sur ce point. Un réacteur réel reste un peu en dessous : la vitesse de réaction et le
   catalyseur ne sont pas décrits.

Variante : température, pression et chaleur du four
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # variante : 1 mol/s de méthane, 3 de vapeur, selon la température et la pression
    print("                 reformé   H2 par CH4   chaleur (kW)")
    for T, bar in ((800, 1), (800, 20), (900, 20), (700, 20)):
        X, _ = conversion_equilibre(T, bar * 1e5, 3.0)
        rf = reformeur(T, 3.0, X_reform=X, **EXACT)
        print(f"{T} °C, {bar:2d} bar    {100 * X:4.0f} %      {rf.H2_yield:4.2f}        {rf.Q_reform_W / 1000:5.1f}")

    # conversion du CO dans un réacteur de shift à 400 °C : approximation et calcul exact
    for nom, reglages in (("approximation (défaut)", dict(use_wgs_equilibrium=True)), ("exact", EXACT)):
        print(f"CO converti à 400 °C, {nom:22} : {100 * reformeur(400, 3.0, **reglages).n_CO2:.0f} %")

    # chaleur du four, alimentation préchauffée à 500 °C
    g = GibbsReactor.Object(species=ESPECES)
    g.Inlet.set_composition({"CH4": 1.0, "H2O": 3.0}, basis="mole", P=20e5, F=0.016043 + 3 * 0.018015)
    g.Inlet.T, g.mode, g.T_out_K = 773.15, "TP", 1073.15
    g.calculate()
    print(f"four à 800 °C et 20 bar, gaz entrant à 500 °C : {g.Q_W / 1000:.0f} kW")

    for nom, reglages in (("0,8 mol de vapeur", dict(steam_carbon_ratio=0.8)),
                          ("1,5 mol, shift complet", dict(steam_carbon_ratio=1.5, X_wgs=1.0))):
        try:
            reformeur(800, 3.0, **reglages)
        except ValueError as erreur:
            print(nom, "->", erreur)

Sortie réelle :

.. code-block:: text

                     reformé   H2 par CH4   chaleur (kW)
    800 °C,  1 bar     100 %      3.34        191.3
    800 °C, 20 bar      74 %      2.54        137.9
    900 °C, 20 bar      92 %      3.05        177.9
    700 °C, 20 bar      48 %      1.77         86.5
    CO converti à 400 °C, approximation (défaut) : 92 %
    CO converti à 400 °C, exact                  : 80 %
    four à 800 °C et 20 bar, gaz entrant à 500 °C : 212 kW
    0,8 mol de vapeur -> Reformer: rapport vapeur/carbone SC doit etre > 1 (tout convertir)
    1,5 mol, shift complet -> Reformer: vapeur insuffisante (augmenter steam_carbon_ratio)

* **La pression réduit la conversion** : à 800 °C, 100 % du méthane réagit à 1 bar, 74 % à 20 bar. Il faut chauffer plus.
* **L'approximation par défaut surestime le shift** : 92 % du CO converti à 400 °C, contre 80 % à l'équilibre. Le gaz garde
  donc 2,6 fois plus de CO qu'annoncé, ce qui compte pour une pile PEMFC.

.. figure:: ../images/002_reformeur_equilibre.svg
   :alt: Part du méthane reformée et hydrogène produit en fonction de la température, à 1 et 20 bar
   :align: center
   :width: 652px

   Même méthode que la variante (3 mol de vapeur par mol de méthane, conversion à l'équilibre
   par ``GibbsReactor``, puis ``Reformer`` en shift exact), de 600 à 1 000 °C. À 1 bar, le
   méthane est reformé à plus de 97 % dès 700 °C ; à 20 bar, il faut 900 °C pour 92 %.
   L'hydrogène par mole de méthane passe par un maximum (3,36 à 750 °C, 1 bar) : plus chaud,
   le shift recule et rend du CO.

**Pièges.**

* ``Q_reform_W`` **n'est pas la puissance du four.** C'est la chaleur de réaction à 25 °C : 138 kW à 800 °C et 20 bar. Avec
  des gaz qui entrent à 500 °C, il en faut 212. Prenez ``Q_W`` du réacteur d'équilibre, en renseignant ``Inlet.T``. La
  production de vapeur et le rendement du four s'ajoutent.
* **Laissez une marge de vapeur.** Sous 1 mol par mol de méthane, le calcul est refusé ; avec un shift complet, il en faut 2.
  Le modèle ne prévoit pas le dépôt de carbone, qui impose souvent davantage.

.. _hp_gasifier:

Gasifier (gazéification de la biomasse)
---------------------------------------

Rôle
~~~~

Reproduit la conversion thermochimique de la biomasse en **gaz de synthèse** (riche
en CO et H2) par oxydation partielle (défaut d'air, facteur d'air λ < 1). Référence :
R. Gicquel, *Energy Systems*, chap. 16 (cycles thermiques renouvelables), section
« gasifier » (p. 462-467, classe Thermoptim ``BiomassCombustion``). Le PCI du syngas
vaut ≈ 70–75 % de celui de la biomasse initiale.

Réaction globale (par mole de carbone, biomasse sèche ``CH_h O_o``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. math::

   \mathrm{CH_h O_o + w\,H_2O + a\,(O_2 + 3{,}76\,N_2)
   \rightarrow n_{H_2} H_2 + n_{CO} CO + n_{CO_2} CO_2 + n_{CH_4} CH_4
   + n_{H_2O} H_2O + 3{,}76\,a\,N_2}

Bilans molaire & énergie
~~~~~~~~~~~~~~~~~~~~~~~~~~

Le système est résolu par mole de carbone, avec :

* bilans atomiques C / H / O / N (masses molaires dérivées des masses atomiques →
  conservation exacte) ;
* fermeture par l'équilibre water-gas shift ``CO + H2O ⇌ CO2 + H2`` à la température
  de réaction (``wgs_Kp(T) = exp(4577,8/T − 4,33)``, Kp(900 °C) ≈ 0,65) ;
* CH4 résiduel **non** prédit par l'équilibre à 900 °C : fixé par le rendement
  cinétique ``x_CH4_per_C`` (mol CH4 / mol C).

Bilans par mole de C (``h = H/C``, ``o = O/C``, ``w`` = humidité réactive) :

.. math::

   \text{C :}\ & n_{CO} + n_{CO_2} + n_{CH_4} = 1 \\
   \text{H :}\ & 2 n_{H_2} + 2 n_{H_2O} + 4 n_{CH_4} = h + 2w \\
   \text{O :}\ & n_{CO} + 2 n_{CO_2} + n_{H_2O} = o + w + 2a \\
   \text{WGS :}\ & n_{CO_2}\,n_{H_2} = K_1\,n_{CO}\,n_{H_2O}

L'air stœchiométrique vaut ``a_stoich = 1 + h/4 − o/2`` (mol O2/mol C) et l'air réel
``a = ER·a_stoich`` avec ``ER = equivalence_ratio`` (λ, ]0,1[). La fermeture WGS mène
à une **équation quadratique en n_CO** (linéaire si K1 ≈ 1) dont on retient la racine
physique.

Indicateurs énergétiques (PCI molaires : H2 241,8 ; CO 283,0 ; CH4 802,3 kJ/mol) :

* ``LHV_syngas_raw_MJkg`` — PCI du gaz brut humide (base du livre ≈ 3,4 MJ/kg) ;
* ``LHV_syngas_dry_MJNm3`` — PCI base sèche (Table 16.2 ≈ 4–6 MJ/Nm³) ;
* PCS/PCI de la biomasse par la **corrélation de Channiwala & Parikh** (analyse
  élémentaire massique) : ``HHV = 0,3491 C + 1,1783 H + 0,1005 S − 0,1034 O −
  0,0151 N − 0,0211 ash`` (MJ/kg), puis ``LHV = HHV − 0,2198·H`` ;
* **efficacité gaz froid** ``cold_gas_efficiency = PCI(syngas)/PCI(biomasse)``
  (livre : 70–75 %).

Composition volumique base sèche ``syngas_vol_dry`` (%vol H2/CO/CO2/CH4/N2). Bilans
atomique et massique vérifiés en interne (``_atom_balance_ok``,
``_mass_balance_ok``). Ports (masse) : ``Biomass_Inlet`` (biomasse sèche +
humidité), ``Air_Inlet``, ``Syngas_Outlet`` (gaz brut) ; l'entrée = la sortie en
masse.

Paramètres (``__init__``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 25 45 15 15

   * - Attribut
     - Description
     - Unité
     - Défaut
   * - ``C_atoms`` / ``H_atoms`` / ``O_atoms`` / ``N_atoms``
     - Composition élémentaire biomasse sèche (nb d'atomes ; défaut = cellulose C6H10O5)
     - -
     - 6 / 10 / 5 / 0
   * - ``mdot_biomass_dry``
     - Débit de biomasse sèche
     - kg/s
     - None
   * - ``n_C_in``
     - Flux de carbone (prioritaire si défini)
     - mol/s
     - None
   * - ``moisture``
     - Fraction massique d'eau de la biomasse humide
     - -
     - 0,5
   * - ``moisture_reactive_frac``
     - Fraction de l'humidité participant à la réaction
     - -
     - 0,5
   * - ``equivalence_ratio``
     - ER = air réel / air stœchiométrique (λ, ]0,1[)
     - -
     - 0,33
   * - ``x_CH4_per_C``
     - Rendement CH4 (mol CH4 / mol C, cinétique)
     - -
     - 0,09
   * - ``T_gasif_degC``
     - Température de réaction / quenching
     - °C
     - 900,0
   * - ``P_atm``
     - Pression (WGS insensible à P, dn=0)
     - atm
     - 1,0

Si ni ``mdot_biomass_dry`` ni ``n_C_in`` ne sont fournis, le calcul se fait pour
``n_C = 1`` mol (base par mole de carbone).

Sorties (mol/s) : ``n_H2``, ``n_CO``, ``n_CO2``, ``n_CH4``, ``n_H2O``, ``n_N2`` ;
indicateurs : ``syngas_vol_dry`` (dict %vol), ``LHV_syngas_raw_MJkg``,
``LHV_syngas_dry_MJNm3``, ``HHV_biomass_MJkg``, ``LHV_biomass_MJkg``,
``cold_gas_efficiency``, ``air_fuel_stoich``, ``lambda_air``, ``Kp_wgs``.

Exemple
~~~~~~~

.. code-block:: python

    from ThermodynamicCycles.Gasifier import Gasifier

    gz = Gasifier.Object()
    # biomasse par défaut = cellulose C6H10O5 ; on garde les valeurs du livre
    gz.moisture = 0.5             # 50 % d'humidité
    gz.equivalence_ratio = 0.33   # lambda = 0,33 (défaut d'air)
    gz.x_CH4_per_C = 0.09
    gz.T_gasif_degC = 900
    gz.calculate()

    print(gz.df)
    print("Syngas %vol sec :", gz.syngas_vol_dry)
    print("Cold gas efficiency :", 100 * gz.cold_gas_efficiency, "%")

Sortie réelle :

.. code-block:: text

                          Gasifier
   Timestamp                   NaN
   C_in_mol_h             3600.000
   lambda_air                0.330
   T_gasif_degC            900.000
   H2_%vol_dry              19.320
   CO_%vol_dry              15.960
   CO2_%vol_dry             16.800
   CH4_%vol_dry              3.240
   N2_%vol_dry              44.670
   LHV_syngas_raw_MJ_kg      3.295
   LHV_syngas_dry_MJ_Nm3     5.260
   LHV_biomass_MJ_kg        16.374
   cold_gas_efficiency_%    74.000
   Syngas %vol sec : {'H2': 19.322790005244173, 'CO': 15.960888053868956, 'CO2': 16.802527286736094, 'CH4': 3.2403377809389613, 'N2': 44.673456873211805}
   Cold gas efficiency : 74.00106562915894 %

Index de ``gz.df`` (clé ``'Gasifier'``) : ``Timestamp``, ``C_in_mol_h``,
``lambda_air``, ``T_gasif_degC``, ``H2_%vol_dry``, ``CO_%vol_dry``, ``CO2_%vol_dry``,
``CH4_%vol_dry``, ``N2_%vol_dry``, ``LHV_syngas_raw_MJ_kg``,
``LHV_syngas_dry_MJ_Nm3``, ``LHV_biomass_MJ_kg``, ``cold_gas_efficiency_%``.

Fonctions utilitaires du module : ``wgs_Kp(T_K)`` (constante d'équilibre WGS) et
``channiwala_HHV_MJkg(C, H, O, N, S, ash)`` (PCS d'un solide par analyse élémentaire
massique, base sèche).

.. figure:: ../images/002_gazeifieur_facteur_air.svg
   :alt: Efficacité gaz froid, PCI et composition du gaz de synthèse en fonction du facteur d'air
   :align: center
   :width: 652px

   Exemple ci-dessus (cellulose à 50 % d'humidité, 900 °C), facteur d'air de 0,2 à 0,5 ; tirets :
   0,33, la valeur du livre. Plus d'air brûle plus de gaz : l'efficacité gaz froid passe de 89 %
   à 54 % et le PCI du gaz sec de 7,2 à 3,3 MJ/Nm³, l'azote montant de 31 à 58 %. Le modèle impose
   la température et n'a pas de bilan thermique : il ne dit pas si 900 °C sont tenus avec peu
   d'air. Les λ bas sont donc à confronter au constructeur.

Cinq installations chiffrées du chapitre 18
-------------------------------------------

La liste des cas est donnée ci-dessus ; voici ce que la classe rend réellement,
cas par cas.

.. list-table:: Chapitre 18 de Gicquel, contre le calcul
   :header-rows: 1
   :widths: 30 22 24 24

   * - Grandeur
     - Publié
     - Calculé
     - Écart
   * - **SOFC** 100 kWe, puissance électrique (Table 18.1, p. 501)
     - 101,16 kW
     - **101,34 kW**
     - **+0,18 %**
   * - **SOFC**, rendement sur PCI
     - 0,44
     - **0,4400**
     - imposé (entrée)
   * - **SOFC**, rendement sur H₂ total (p. 501)
     - 23 %
     - **21,12 %** (τ·ε)
     - −1,9 pt, base différente
   * - **Reformage** CH₄, H₂ par CH₄
     - 4
     - **4,000000**
     - **0**
   * - Reformage, chaleur absorbée (10 g/s)
     - endothermique
     - **102,8 kW**
     - *(signe vérifié)*
   * - **SOFC + turbine à gaz**, rendement électrique
     - 45,4 %
     - 230 / 506 = 45,45 %
     - non calculé par la bibliothèque
   * - **SOFC + turbine à gaz**, rendement global
     - 89,5 %
     - 453 / 506 = 89,53 %
     - non calculé par la bibliothèque
   * - **SOEC** haute température
     - 2,6 kWh/Nm³
     - **28,92 kWh/kg**
     - *(base)*

**Le piège de cette page : le rendement compte double.** Le livre annonce
**48 %** en ne comptant que l'hydrogène **utilisé** (τ = 0,48), et **23 %** en
comptant **tout** l'hydrogène entrant (p. 501) : 23 = 0,48 × 48. La classe, elle,
rend τ·ε = 0,48 × 0,44 = **21,1 %** : les 48 % du livre sont ceux du modèle avec
thermocoupleur, dont la base n'est pas détaillée à la page. Le chiffre de 48 % n'est pas faux — il suppose que
l'hydrogène non consommé est valorisé en aval. Sur une installation réelle, c'est
la **turbine à gaz** qui joue ce rôle, et c'est pourquoi le couplage SOFC + GT
atteint **89,5 %** en cogénération. Citer « 48 % » sans dire sur quelle base, c'est
le même piège que le PCS et le PCI des chaudières.

**La chaîne gaz naturel → électricité.** 10 g/s de méthane, reformés avec un
rapport vapeur/carbone de 3 et une conversion complète (WGS inclus), donnent
**5,026 g/s d'H₂** — soit exactement **4 H₂ par CH₄**, le rendement
stœchiométrique de CH₄ + 2 H₂O → CO₂ + 4 H₂. La SOFC en convertit la fraction τ et
produit **127,35 kW**. Le reformage absorbe **102,8 kW** de chaleur, ce qui est
cohérent avec son caractère endothermique.

**Ce que le SOEC gagne en haute température.** 2,6 kWh/Nm³ contre 5 kWh/Nm³ en
basse température, soit **28,92 contre 55,62 kWh/kg** — une **division par 1,92**
de l'électricité consommée. La raison est thermodynamique : à haute température
l'eau entre **gazeuse** (246 kJ/mol au lieu de 285 pour l'eau liquide), et
l'électrolyseur **absorbe de la chaleur** au lieu d'en fournir. Il paie en
électricité ce qu'il reçoit en chaleur — d'où l'intérêt de le coupler à une source
chaude.

**Conclusion.** Seule la SOFC est confrontée à un résultat publié : **101,34 kW
pour 101,16** (+0,18 %). Le rendement sur PCI est une entrée ; le reformage à
4 H₂/CH₄ est la stœchiométrie ; la cogénération SOFC + GT et l'électrolyseur SOEC
sont de l'arithmétique sur les chiffres du livre, que la bibliothèque ne calcule
pas. Le point à retenir n'est pas la
précision mais **la base des rendements** : 48 % et 23 % décrivent la même pile, et
seul le contexte de valorisation de l'hydrogène non consommé dit lequel citer.

.. _validation_sofc_gicquel:

Validation chiffrée : SOFC 100 kWe de Gicquel, Table 18.1
---------------------------------------------------------

**Résultat.** Avec les données d'entrée du livre (4 g/s d'H₂, τ = 0,48,
ε = 0,44), ``FuelCell`` rend 101,34 kW pour 101,16 kW publiés : +0,18 %.

**Source** (relue) : R. Gicquel, *Energy Systems*, 2021, ch. 18, **p. 497**
(4 g/s d'H₂, τ, ε) et **Table 18.1, p. 501** (électricité 101,16 kW).

.. code-block:: python

    from ThermodynamicCycles.FuelCell.FuelCell import Object as FuelCell

    # Gicquel (2021), ch. 18 p. 497 et 501 : SOFC Westinghouse 100 kWe, 4 g/s d'H2 entrant,
    # taux d'utilisation tau = 0,48, rendement de conversion eps = 0,44 (sur le PCI).
    # Table 18.1 p. 501 : électricité produite 101,16 kW.
    HHV, LHV = 141.80e6, 119.96e6           # J/kg, constantes du module (PCS, PCI de l'H2)
    tau, eps = 0.48, 0.44

    fc = FuelCell()
    fc.mdot_H2_in = tau * 4.0e-3             # seul l'H2 utilisé réagit [kg/s]
    fc.eta_HHV = eps * LHV / HHV             # la classe attend un rendement sur PCS
    fc.calculate()

    print(f"P_el = {fc.P_el_W / 1e3:.2f} kW (publié 101.16)")
    print(f"eta_PCI = {fc.eta_LHV_out:.4f} (publié 0.44, imposé)")
    print(f"eta_H2_total = {fc.P_el_W / (4.0e-3 * LHV):.4f} (publié 0.23 si l'H2 non utilisé est perdu)")

Sortie réelle :

.. code-block:: text

    P_el = 101.34 kW (publié 101.16)
    eta_PCI = 0.4400 (publié 0.44, imposé)
    eta_H2_total = 0.2112 (publié 0.23 si l'H2 non utilisé est perdu)

**Consigne.** ``FuelCell`` attend un rendement sur **PCS** (``eta_HHV``). Pour un
rendement publié sur PCI, multiplier par PCI/PCS = 119,96/141,80, et ne donner
en débit que l'hydrogène **utilisé** (τ × débit entrant).

**Pourquoi 0,18 %.** Cause non établie : la classe applique un PCI constant de
119,96 MJ/kg, le livre ne détaille pas son calcul (Thermoptim).

.. admonition:: Validation : Gicquel 2021, ch. 18 p. 497 et Table 18.1 p. 501, relu
   :class: validation

   **Source** : Gicquel, *Energy Systems*, 2021. **Montage** : ``FuelCell``,
   1,92 g/s d'H₂ utilisé, rendement 0,44 sur PCI.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - P_el
        - 101,16 kW
        - 101.34
        - +0,18 %
      * - eta_H2_total
        - 0,23
        - 0.2112
        - base différente (voir plus haut)

   **Conclusion.** Puissance de la SOFC validée (détail :
   :ref:`validation_sofc_gicquel`). Couplage turbine à gaz et SOEC non calculés
   par la bibliothèque.
