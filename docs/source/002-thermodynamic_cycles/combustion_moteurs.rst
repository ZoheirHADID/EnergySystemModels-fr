.. _combustion_moteurs:

Combustion et moteurs
=====================

Cette page documente les modules de ``ThermodynamicCycles`` relatifs à la
combustion et aux machines thermiques à combustion interne :

* ``Combustion.Combustor_cantera`` — combustion réelle par équilibre chimique (Cantera), pouvoirs calorifiques PCI/PCS ;
* ``ReciprocatingEngine`` — moteur alternatif air-standard (cycles Otto / Diesel) ;
* ``Combustion.Gaz_Boiler`` — ébauche de chaudière gaz, qui **refuse de calculer** (``NotImplementedError``) ;
* ``GasTurbine`` — cycle de Brayton complet (compresseur + chambre + turbine) ;
* ``GasTurbine.Combustor`` — chambre de combustion seule (apport du PCI, sans chimie) ;
* ``OxyCombustion`` — oxy-combustion stœchiométrique avec recyclage de fumées et captage du CO2.

.. figure:: ../images/schema_combustion_moteurs.svg
   :alt: Six modules de combustion rangés du plus réel au plus simple —
         Combustor_cantera, OxyCombustion, ReciprocatingEngine, GasTurbine,
         GasTurbine.Combustor, Gaz_Boiler
   :width: 100%
   :align: center

   Six modules, six niveaux de fidélité, classés de la **chimie réelle** (à
   gauche) à la **thermodynamique seule** (à droite). ``Combustor_cantera``
   passe par Cantera et ``gri30.yaml`` ; ``GasTurbine.Combustor`` se contente
   d'apporter le PCI sans chimie ; ``Gaz_Boiler`` (cadre pointillé) est une
   ébauche qui **refuse de calculer** par ``NotImplementedError``.

   Le patron est le même partout — ``Object()``, ports, ``calculate()``, puis
   ``.df``. Ce qui diffère d'un module à l'autre n'est pas le code, c'est ce
   qu'ils supposent du réel.


Tous ces modules suivent le patron ``ThermodynamicCycles`` : instanciation de
``Object()``, renseignement des ports/paramètres, appel de ``calculate()``, puis
lecture du DataFrame de synthèse ``.df``.


Combustion (Combustor_cantera)
------------------------------

**Rôle.** Le module ``Combustor_cantera`` calcule une combustion réelle à partir
du mécanisme cinétique ``gri30.yaml`` de Cantera. Il détermine les pouvoirs
calorifiques (PCI/PCS) du combustible, l'excès d'air / la richesse ``phi``, les
débits molaires d'oxydant, et la température d'équilibre adiabatique.

**Réactifs / produits.** Combustible fourni par ``fuel_Inlet`` (ex. ``"methane"``
→ ``CH4``), oxydant par ``oxidizer_Inlet`` (``"air"`` = ``O2:2, N2:7.52`` ou
``"oxygen"`` = ``O2:1``). Les produits pris pour le calcul du pouvoir calorifique
sont ``CO2``, ``H2O`` et ``N2`` (bilan élémentaire C/H/N).

**Équations réelles.**

Bilan élémentaire des produits (fractions molaires) :

.. math::

   X_{CO_2} = n_C, \quad
   X_{H_2O} = \tfrac{1}{2}\, n_H, \quad
   X_{N_2}  = \tfrac{1}{2}\, n_N

Pouvoirs calorifiques inférieur (PCI/LHV) et supérieur (PCS/HHV), en MJ/kg de
combustible, à partir des enthalpies massiques avant (``h1``) et après (``h2``)
réaction et de la fraction massique de combustible ``Y_fuel`` :

.. math::

   \mathrm{LHV} = -\frac{h_2 - h_1}{Y_{fuel}} \times 10^{-6}

.. math::

   \mathrm{HHV} = -\frac{h_2 - h_1 + (h_{liq} - h_{gaz})\, Y_{H_2O}}{Y_{fuel}} \times 10^{-6}

où :math:`h_{liq}` et :math:`h_{gaz}` sont les enthalpies de l'eau liquide et
vapeur à 298 K (chaleur latente de condensation de l'eau des fumées). La chaleur
latente totale vaut :math:`\mathrm{HHV} - \mathrm{LHV}`.

Puissances de combustion (kW) pour un débit combustible :math:`\dot m_{fuel}`
(kg/s) : :math:`Q_{comb,LHV} = \mathrm{LHV}\cdot \dot m_{fuel}\cdot 10^3` et de
même pour ``HHV``.

Conversions volumiques (kWh/Nm³ à 0 °C, kWh/Sm³ à 20 °C) via la masse volumique
CoolProp :math:`\rho` : :math:`\mathrm{LHV}_{kWh/m^3} = \mathrm{LHV}\cdot\rho/3{,}6`.

Richesse et excès d'air. À partir du rapport molaire d'O2 dans les produits :

.. math::

   \phi_{air} = \frac{1}{1 + 3{,}76 / r_{O_2}}, \qquad
   \phi_{O_2} = \frac{1}{1 + 1 / r_{O_2}}

.. math::

   \phi = \frac{1}{1 + \text{AIR\_EXCESS}}, \qquad
   \text{AIR\_EXCESS} = \frac{1}{\phi} - 1

La méthode ``heat_losses()`` reconstruit le mélange (``CH4`` + ``O2``/``N2``),
l'équilibre à ``HP`` (enthalpie/pression constantes) et évalue les pertes
thermiques comme la variation d'enthalpie du gaz refroidi jusqu'à 25 °C,
multipliée par le débit massique total :math:`\dot m = \dot m_{fuel} + \dot m_{ox}`.

**Paramètres** (lus dans ``__init__``) :

.. list-table::
   :header-rows: 1

   * - Paramètre
     - Description
     - Défaut / Unité
   * - fuel_Inlet
     - Port combustible (``FluidPort``)
     - -
   * - oxidizer_Inlet
     - Port oxydant (``FluidPort``)
     - -
   * - gas
     - Solution Cantera
     - ``gri30.yaml``
   * - fuel_name
     - Nom du combustible
     - ``"H2"``
   * - oxidizer_name
     - Composition oxydant Cantera
     - ``"O2:1.0"``
   * - oxidizer_F_kgs
     - Débit oxydant
     - 1.0 kg/s
   * - phi
     - Richesse (calculée ou imposée)
     - None
   * - AIR_EXCESS
     - Excès d'air (calculé ou imposé)
     - None
   * - products_O2_molRatio
     - Rapport molaire O2 des produits
     - None

**Exemple.**

.. note::

   ``Combustor_cantera`` a besoin du paquet ``cantera``, qui **n'est pas installé**
   par ``pip install energysystemmodels`` : installez-le à part
   (``pip install cantera``). Sans lui, le module s'importe mais
   ``Combustor_cantera.Object()`` lève une ``ImportError`` qui dit quoi
   installer (depuis le 28/09/2026 ; auparavant l'import lui-même échouait avec
   ``ModuleNotFoundError``, sans indication).

.. code-block:: python

    from ThermodynamicCycles.Combustion import Combustor_cantera
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Connect import Fluid_connect

    fioul_SOURCE = Source.Object()
    oxidizer_SOURCE = Source.Object()
    COMB = Combustor_cantera.Object()

    fioul_SOURCE.F = 1
    fioul_SOURCE.fluid = "methane"
    fioul_SOURCE.Ti_degC = -5.0
    fioul_SOURCE.Pi_bar = 1.01325 + 0.030   # 30 mbar

    oxidizer_SOURCE.fluid = "air"           # ou "oxygen"
    oxidizer_SOURCE.F = 17.2
    oxidizer_SOURCE.Ti_degC = 15.0
    oxidizer_SOURCE.Pi_bar = 1.01325 + 0.2

    fioul_SOURCE.calculate()
    oxidizer_SOURCE.calculate()

    Fluid_connect(COMB.fuel_Inlet, fioul_SOURCE.Outlet)
    Fluid_connect(COMB.oxidizer_Inlet, oxidizer_SOURCE.Outlet)
    COMB.calculate()

    print(COMB.df)   # PCI/PCS, Q_comb, débits molaires O2/N2

Sortie réelle :

.. code-block:: text

                                                    Source
   Timestamp                    2026-12-06 15:40:10.328138
   fuel_name                                           CH4
   oxidizer_name                              O2:2,N2:7.52
   comb_LHV (MJ/kg)                              50.025488
   comb_HHV (MJ/kg)                              55.511325
   Total_Latent_heat_MJ_kgFuel                    5.485837
   LHV_kWh_Nm3                                    9.969785
   HHV_kWh_Nm3                                    11.06308
   LHV_kWh_Sm3                                    9.284728
   HHV_kWh_Sm3                                   10.302899
   Q_comb_LHV (kW)                            50025.488116
   Q_comb_HHV (kW)                            55511.324751
   oxidizer (mol/s)                             596.178967
   N2_mols (mol/s)                              470.981384
   O2_mols (mol/s)                              125.197583
   oxidizer (kg/s)                                    17.2
   N2_F_kgs (kg/s)                               13.193828
   O2_F_kgs (kg/s)                                4.006172

L'horodatage change à chaque exécution ; le banc documentaire le neutralise.
Jusqu'au 28/09/2026, le simple import du module exécutait en plus un exemple
complet et en imprimait tous les résultats : ce n'est plus le cas. Les traces de
mise au point (``M_air=``, ``h1=``, composition, équilibrage, rapport Cantera) ont
**aussi disparu** de la sortie — vérifié par ré-exécution le 06/12/2026 — et ne
sont donc plus publiées ici. Les grandeurs utiles sont dans ``COMB.df`` :
PCI 50,03 MJ/kg et PCS 55,51 MJ/kg pour le méthane.

Index du DataFrame ``COMB.df`` : ``comb_LHV (MJ/kg)``, ``comb_HHV (MJ/kg)``,
``Total_Latent_heat_MJ_kgFuel``, ``LHV_kWh_Nm3``, ``HHV_kWh_Nm3``,
``LHV_kWh_Sm3``, ``HHV_kWh_Sm3``, ``Q_comb_LHV (kW)``, ``Q_comb_HHV (kW)``,
``oxidizer (mol/s)``, ``N2_mols (mol/s)``, ``O2_mols (mol/s)``, etc.

.. note::

   Le paquet ``Combustion`` fournit aussi des utilitaires : ``NG_Heating_Value``
   (PCI/PCS, indice de Wobbe et masse volumique d'un mélange de gaz naturel à
   partir de sa composition molaire) et ``NG_Boiler_Efficiency_EN1295X``
   (rendement chaudière gaz selon EN 1295X) ; ``Gaz_Boiler`` n'est qu'une
   ébauche qui refuse de calculer (voir plus bas).


Chaudière gaz — Gaz_Boiler (ébauche, refusée)
---------------------------------------------

**Ce que fait réellement le modèle.** ``ThermodynamicCycles.Combustion.Gaz_Boiler``
porte trois ports — ``air_Inlet`` (air comburant), ``Inlet`` et ``Outlet`` (eau)
— mais **ne modélise ni la combustion, ni la sortie d'eau**. Jusqu'au
28/09/2026, son ``calculate()`` lisait la température de l'air comburant et
s'arrêtait là, en laissant ``Outlet.T`` et ``Outlet.F`` à ``None`` sans rien
dire : une chaîne qui le traversait s'interrompait en silence. Il **refuse
désormais de calculer** et nomme les modèles à employer à la place :
:doc:`ng_boiler_efficiency` (rendement selon EN 12952-15 / EN 12953-11) et
:doc:`ng_heating_value` (PCI/PCS du gaz). Aucun nœud ``PyqtSimulator`` ne
l'expose.

.. code-block:: python

    from ThermodynamicCycles.Combustion import Gaz_Boiler

    CHAUD = Gaz_Boiler.Object()
    try:
        CHAUD.calculate()
    except NotImplementedError as refus:
        print("Refus :", refus)
    print("Eau en sortie : T =", CHAUD.Outlet.T, "/ F =", CHAUD.Outlet.F)

Sortie réelle :

.. code-block:: text

    Refus : Gaz_Boiler est une ebauche : ni la combustion ni la sortie d'eau ne sont modelisees (Outlet.T et Outlet.F resteraient a None). Utiliser NG_Boiler_Efficiency_EN1295X.NG_Boiler_Efficiency (rendement par la methode des pertes) et NG_Heating_Value.NG_Heating_Value (PCI/PCS), du paquet ThermodynamicCycles.Combustion, puis poser le bilan eau Q = rendement x debit_gaz x PCI.
    Eau en sortie : T = None / F = None

Le refus est voulu : un modèle qui ne calcule rien doit le dire, pas rendre un
``df`` d'allure normale. Le module n'importe plus ``thermochem`` (il le faisait
sans s'en servir, et son import échouait sans ce paquet).


ReciprocatingEngine (moteur alternatif)
---------------------------------------

**Rôle.** Modélise un moteur alternatif à combustion interne en cycle
air-standard **fermé** (transformations sur le volume, pas sur le débit). Deux
cycles théoriques :

* **Otto / Beau de Rochas** (allumage commandé) : apport de chaleur à **volume constant** ;
* **Diesel** (allumage par compression) : apport de chaleur à **pression constante**.

**Réactifs / produits.** Modèle air-standard : le fluide de travail est de l'air
(``Inlet.fluid = 'air'``) dont les propriétés réelles (U, H, S) proviennent de
CoolProp — plus précis que l'hypothèse gaz parfait à :math:`\gamma` constant. Pas
de chimie explicite : la combustion est représentée par un apport de chaleur.

**Équations réelles.** Enchaînement des états :

* **1 → 2** compression isentropique, taux volumétrique :math:`r = v_1/v_2` donc :math:`v_2 = v_1/r`, :math:`s_2 = s_1` ;
* **2 → 3** apport de chaleur jusqu'à :math:`T_3` imposée :

  .. math::

     \text{Otto (V=cste)} : \quad Q_{in} = u_3 - u_2, \quad v_3 = v_2

  .. math::

     \text{Diesel (P=cste)} : \quad Q_{in} = h_3 - h_2, \quad P_3 = P_2

* **3 → 4** détente isentropique, :math:`v_4 = v_1`, :math:`s_4 = s_3` ;
* **4 → 1** rejet de chaleur à volume constant : :math:`Q_{out} = u_4 - u_1`.

Travail net, rendement et rapport de coupure (Diesel) :

.. math::

   W_{net} = Q_{in} - Q_{out}, \qquad
   \eta = \frac{W_{net}}{Q_{in}}, \qquad
   \text{cutoff} = \frac{v_3}{v_2}

Repère gaz parfait (avec :math:`\gamma = c_p/c_v` de l'air à l'admission) :

.. math::

   \eta_{ideal} = 1 - \frac{1}{r^{\gamma - 1}}

**Paramètres** (lus dans ``__init__``) :

.. list-table::
   :header-rows: 1

   * - Paramètre
     - Description
     - Défaut / Unité
   * - Inlet
     - Port d'admission, état 1 (``FluidPort(fluid='air')``)
     - -
   * - compression_ratio
     - Taux volumétrique :math:`r = v_1/v_2`
     - 9.0
   * - cycle
     - ``'otto'`` (V=cste) ou ``'diesel'`` (P=cste)
     - ``'otto'``
   * - T3_degC
     - Température max (fin de combustion)
     - 1800.0 °C
   * - T1_degC
     - Température d'admission (si Inlet vide)
     - 25.0 °C
   * - P1_bar
     - Pression d'admission
     - 1.0 bar

**Exemple.**

.. code-block:: python

    from ThermodynamicCycles.ReciprocatingEngine.ReciprocatingEngine import Object as Engine

    eng = Engine()
    eng.cycle = 'otto'           # ou 'diesel'
    eng.compression_ratio = 10.0
    eng.T1_degC = 25.0
    eng.P1_bar = 1.0
    eng.T3_degC = 1800.0
    eng.calculate()

    print(eng.df)
    print(f"Rendement : {eng.eta*100:.1f} %  (ideal {eng.eta_ideal*100:.1f} %)")

Sortie réelle :

.. code-block:: text

                     ReciprocatingEngine
   Timestamp                        None
   cycle                            otto
   taux_compression                 10.0
   Rendement_%                    54.726
   Rendement_ideal_%              60.349
   W_net_kJ_kg                   664.397
   Q_in_kJ_kg                   1214.046
   T2_degC                         456.2
   P2_bar                          24.69
   P3_bar                          70.39
   T3_degC                        1800.0
   T4_degC                         730.6
   rapport_coupure                   1.0
   Rendement : 54.7 %  (ideal 60.3 %)

Index du DataFrame ``eng.df`` : ``cycle``, ``taux_compression``, ``Rendement_%``,
``Rendement_ideal_%``, ``W_net_kJ_kg``, ``Q_in_kJ_kg``, ``T2_degC``, ``P2_bar``,
``P3_bar``, ``T3_degC``, ``T4_degC``, ``rapport_coupure``.

.. admonition:: Validation : le moteur gaz industriel de Gicquel (ch. 9)
   :class: validation

   **Où le cas est publié.** R. Gicquel, *Energy Systems*, 2\ :sup:`e` éd. (2021),
   **ch. 9 « Conventional internal combustion engines », p. 235-237** (PDF
   p. 276-278, DOI 10.1201/9781003175629-9). Le cycle complet du **moteur gaz
   industriel MAN E 2842** sert d'exemple guidé (exploration C-M2-V5b) : système
   fermé, **taux de compression fixé à 12** (non calculé), efficacité isentropique
   0,95, mélange à **richesse 1,6**, chambre à rendement 0,79. Gicquel publie deux
   grandeurs de fin de combustion : **91,6 bar** et **1 834 °C**.

   **Ce que la classe retrouve** — même taux (12), même température de fin de
   combustion (1 834 °C), air à 25 °C / 1 bar :

   .. code-block:: python

       from ThermodynamicCycles.ReciprocatingEngine.ReciprocatingEngine import Object as Engine

       moteur = Engine()
       moteur.cycle = "otto"            # combustion à volume constant
       moteur.compression_ratio = 12.0  # r fixé, comme dans l'exemple guidé
       moteur.T1_degC = 25.0
       moteur.P1_bar = 1.0
       moteur.T3_degC = 1834.0          # fin de combustion publiée
       moteur.calculate()

       print(moteur.df.to_string())

   Sortie réelle :

   .. code-block:: text

                        ReciprocatingEngine
      Timestamp                        None
      cycle                            otto
      taux_compression                 12.0
      Rendement_%                    57.498
      Rendement_ideal_%              63.149
      W_net_kJ_kg                   694.049
      Q_in_kJ_kg                    1207.09
      T2_degC                         506.3
      P2_bar                          31.74
      P3_bar                          86.06
      T3_degC                        1834.0
      T4_degC                         687.6
      rapport_coupure                   1.0

   ``to_string()`` sert uniquement à déplier la colonne : ``print(moteur.df)``
   affiche les mêmes valeurs, tronquées en largeur par ``pandas``.

   ========================  ============  =====================  ==========
   Grandeur                  Publié        Classe                 Écart
   ========================  ============  =====================  ==========
   T de fin de combustion    1 834 °C      1 834 °C (imposée)     0
   P de fin de combustion    **91,6 bar**  **86,06 bar**          **−6,0 %**
   ========================  ============  =====================  ==========

   **L'écart est déclaré, pas masqué.** Il ne mesure pas une erreur de calcul
   mais **l'écart des deux modèles**, et il est cohérent avec ce que la source dit
   elle-même : Gicquel modélise ce moteur par un cycle **en trois temps** (apport
   de chaleur en trois phases, Thelliez 1989, p. 238) avec **recirculation de
   3,3 % de gaz brûlés** et une **chambre à rendement 0,79** — trois effets que le
   cycle d'Otto air-standard n'a pas. Le rendement de la classe sur ce point vaut
   **57,50 %** (repère gaz parfait : 63,15 %) ; Gicquel ne publie pas ce chiffre
   pour ce moteur, il ne peut donc pas être confronté.

   **Comment lire l'écart.** Le cycle d'Otto sous-estime la pression de fin de
   combustion parce qu'il ajoute toute la chaleur **à volume constant** au lieu
   de la répartir en trois phases : une partie de la dilatation due à la
   combustion est ainsi perdue. Le sens de l'écart est donc **attendu**, et son
   amplitude (6 %) reste dans ce que la source annonce (les modèles à deux temps
   « s'écartent fortement de la réalité », p. 238).

   **Ce que ce cas valide**, en revanche, sans ambiguïté : le taux de compression
   imposé pilote bien l'état 2, et la température maximale imposée pilote bien
   l'état 3 — les deux grandeurs d'entrée de l'exemple se retrouvent intactes en
   sortie. La pression de fin de combustion est le seul point de comparaison
   publié, et il est reproduit à 6 % près par un modèle délibérément plus simple.

   **Plage de taux de compression** (même point d'entrée, T3 = 1 834 °C) :

   ======  ==========  ===========  ===============
   r       P3 (bar)    T2 (°C)      Rendement (%)
   ======  ==========  ===========  ===============
   9       64,31       428,5        52,91
   10      71,54       456,2        54,64
   11      78,79       482,1        56,16
   **12**  **86,06**   **506,3**    **57,50**
   13      93,34       529,1        58,70
   14      100,65      550,8        59,78
   20      144,84      661,7        64,66
   ======  ==========  ===========  ===============


GasTurbine (cycle de Brayton)
-----------------------------

**Rôle.** Assemble un cycle de Brayton complet à partir de trois sous-composants :
un **compresseur volumétrique** (``VolumetricCompressor``), une **chambre de
combustion** (``GasTurbine.Combustor``) et une **turbine** (``Turbine``).
Compresseur et turbine partagent la même fréquence de rotation d'arbre.

**Réactifs / produits.** Air ambiant admis par ``Inlet`` (``port_a``), gaz brûlés
rejetés par ``Outlet`` (``port_b``). La chambre n'effectue pas de chimie explicite :
elle ajoute la puissance thermique du combustible via son PCI (LHV).

**Équations réelles.** Chambre de combustion (``Combustor.py``) :

.. math::

   P_{fuel} = \dot m_{fuel}\, \mathrm{LHV}\, \eta_{comb}

.. math::

   \dot m_b = \dot m_a + \dot m_{fuel}, \qquad P_b = P_a \ (\text{iso-pression})

.. math::

   h_b = h_a + \frac{P_{fuel} - Q_{cooling}}{\dot m_b}

Bilans de la turbine à gaz :

.. math::

   P_{net} = P_{turbine} - P_{compresseur}, \qquad
   \eta_{thermique} = \frac{P_{net}}{P_{fuel}}

où :math:`P_{compresseur}` (consommé) et :math:`P_{turbine}` (produit) sont issus
des sous-composants. La turbine détend les gaz de la pression chambre jusqu'à
``Outlet.P`` avec un rendement isentropique :math:`\varepsilon_{s,tur}`.

**Paramètres** (lus dans ``__init__``) :

.. list-table::
   :header-rows: 1

   * - Paramètre
     - Description
     - Défaut / Unité
   * - Inlet / Outlet
     - Ports air ambiant / échappement
     - -
   * - f_rotor
     - Fréquence de rotation de l'arbre
     - 50.0 Hz
   * - P_combustor
     - Pression chambre de combustion
     - 8e5 Pa
   * - epsilon_v_comp
     - Rendement volumétrique compresseur
     - 1.0
   * - epsilon_s_comp
     - Rendement isentropique compresseur
     - 0.7
   * - V_s_comp
     - Cylindrée compresseur (défaut porté de 1e-4 à 0,06 m³ le 28/09/2026 :
       l'ancien débitait 6 g/s d'air pour 70 g/s de combustible et plantait)
     - 0.06 m³
   * - LHV
     - Pouvoir calorifique inférieur combustible
     - 43e6 J/kg
   * - eta_combustion
     - Rendement de combustion
     - 1.0
   * - m_fuel
     - Débit de combustible
     - 0.07 kg/s
   * - epsilon_s_tur
     - Rendement isentropique turbine
     - 0.7
   * - V_s_tur
     - Cylindrée turbine
     - 1e-4 m³

**Exemple.**

.. code-block:: python

    from ThermodynamicCycles.GasTurbine.GasTurbine import Object as GasTurbine
    from CoolProp.CoolProp import PropsSI

    gt = GasTurbine()
    gt.Inlet.fluid = "air"
    gt.Inlet.P = 1.013e5
    gt.Inlet.h = PropsSI('H', 'T', 288.15, 'P', 1.013e5, 'air')
    gt.Outlet.P = 1.013e5        # échappement atmosphérique

    gt.P_combustor = 8e5
    gt.m_fuel = 0.07
    gt.LHV = 43e6
    gt.f_rotor = 50.0
    gt.V_s_comp = 0.06           # m³ par tour : ~3,7 kg/s d'air (le défaut, depuis le 28/09/2026)
    gt.calculate()

    print(gt.df)
    print(f"Puissance nette : {gt.P_ext/1000:.1f} kW, rendement {gt.eta_thermal*100:.1f} %")

Sortie réelle :

.. code-block:: text

                      GasTurbine
   Timestamp                None
   fluid                     air
   m_air_kgs             3.67571
   m_fuel_kgs               0.07
   T_combustor_degC   1050.15017
   P_compr_kW        1222.792505
   P_fuel_kW              3010.0
   P_turbine_kW      1613.586564
   P_net_kW           390.794058
   eta_thermal          0.129832
   Puissance nette : 390.8 kW, rendement 13.0 %

Jusqu'au 28/09/2026 ce même exemple affichait 398,4 kW : la turbine ignorait
``Outlet.P`` et ``epsilon_s_tur`` (elle détendait toujours jusqu'à 1 bar avec un
rendement de 0,7, ses propres défauts). Les deux sont maintenant transmis — la
détente s'arrête bien à 1,013 bar, d'où 7,6 kW de moins. Avec l'ancien défaut
``V_s_comp = 1e-4``, ``calculate()`` lève ``Combustor.CombustionRichnessError``
(chambre trop riche) au lieu de l'erreur brute de CoolProp.

Index du DataFrame ``gt.df`` : ``fluid``, ``m_air_kgs``, ``m_fuel_kgs``,
``T_combustor_degC``, ``P_compr_kW``, ``P_fuel_kW``, ``P_turbine_kW``,
``P_net_kW``, ``eta_thermal``.


Chambre de combustion seule — Combustor
---------------------------------------

**À quoi ça sert.** ``ThermodynamicCycles.GasTurbine.Combustor`` est la chambre
utilisée à l'intérieur de ``GasTurbine`` ; on peut l'employer seule pour
connaître la **température de sortie d'une chambre** (turbine, four, brûleur de
postcombustion) à partir du débit d'air, du débit de combustible et de son PCI.
Il n'y a pas de chimie : le combustible apporte
:math:`P_{fuel} = \dot m_{fuel}\,\mathrm{LHV}\,\eta_{comb}` et les gaz brûlés
sont traités **comme de l'air** (même fluide CoolProp que l'entrée), à pression
constante. Nœud IHM : « Combusteur ».

.. code-block:: python

    import contextlib, io
    from ThermodynamicCycles.GasTurbine import Combustor
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Connect import Fluid_connect

    # Air sortant d'un compresseur : 8 bar, 300 °C, 3,5 kg/s
    AIR_HP = Source.Object()
    AIR_HP.fluid, AIR_HP.Pi_bar, AIR_HP.Ti_degC, AIR_HP.F = "air", 8, 300, 3.5
    with contextlib.redirect_stdout(io.StringIO()):
        AIR_HP.calculate()

    CC = Combustor.Object()
    Fluid_connect(CC.Inlet, AIR_HP.Outlet)
    CC.m_fuel = 0.06          # kg/s de gaz naturel
    CC.LHV = 43e6             # J/kg (défaut)
    CC.calculate()

    print(CC.df.drop("Timestamp"))
    print(f"Pression de sortie : {CC.Outlet.P/1e5:.1f} bar (sans perte de charge)")

Sortie réelle :

.. code-block:: text

                                                    Combustor
    fluid                                                 air
    m_air_kgs                                             3.5
    m_fuel_kgs                                           0.06
    m_out_kgs                                            3.56
    Ti_degC                                             300.0
    To_degC                                         948.21369
    P_fuel_kW                                          2580.0
    eta_comb                                              1.0
    AFR_kg_kg                                       58.333333
    flue_gas_model  proprietes de air (fumees non modelisees)
    Pression de sortie : 8.0 bar (sans perte de charge)

Avec 2,58 MW de combustible pour 3,5 kg/s d'air, les gaz atteignent 948 °C —
l'ordre de grandeur d'une entrée de turbine industrielle ancienne. Le rapport
air/combustible vaut 58, soit 3,4 fois l'air
stœchiométrique du méthane (17,2 kg/kg).

Personnaliser Combustor
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 22 50 28

   * - Attribut
     - Effet
     - Défaut / plage
   * - ``m_fuel``
     - Débit de combustible ; c'est le levier de la température de sortie
     - 0 kg/s
   * - ``LHV``
     - PCI du combustible (J/kg) : gaz naturel ≈ 47e6 à 50e6, fioul ≈ 42,6e6
     - 43e6
   * - ``eta_combustion``
     - Fraction du PCI réellement libérée (imbrûlés)
     - 1,0 ; 0,98 à 0,995
   * - ``Q_cooling``
     - Chaleur retirée par le refroidissement des parois (W)
     - 0

.. code-block:: python

    # variante : combustion imparfaite (98 %) et 50 kW évacués par les parois
    CC2 = Combustor.Object()
    Fluid_connect(CC2.Inlet, AIR_HP.Outlet)
    CC2.m_fuel = 0.06
    CC2.eta_combustion = 0.98
    CC2.Q_cooling = 50e3
    CC2.calculate()
    print(f"Puissance combustible : {CC.P_fuel/1000:.0f} -> {CC2.P_fuel/1000:.0f} kW")
    print(f"Température de sortie : {CC.To_degC:.1f} -> {CC2.To_degC:.1f} °C")

Sortie réelle :

.. code-block:: text

    Puissance combustible : 2580 -> 2528 kW
    Température de sortie : 948.2 -> 924.0 °C

.. warning::

   - **Gardes sur la richesse** (depuis le 28/09/2026) : un ``Inlet.F`` absent
     lève ``ValueError`` (il comptait pour un débit d'air nul) ; un débit
     d'air nul avec du combustible, ou une enthalpie de sortie hors du domaine
     de l'air, lève ``Combustor.CombustionRichnessError``. La bibliothèque ne
     fournit **pas** de rapport stœchiométrique par défaut (aucune source
     citable détenue) : renseignez ``CC.AFR_stoich`` pour votre combustible
     (≈ 17 kg/kg pour le gaz naturel) et tout rapport inférieur est refusé.
     Le rapport réel est publié dans ``df`` (``AFR_kg_kg``).
   - Les gaz brûlés gardent les propriétés de l'**air** — écart documenté, non
     corrigé, rappelé par la ligne ``flue_gas_model`` du ``df`` : la
     température est légèrement surestimée par rapport à des fumées réelles
     (cp plus élevé). L':ref:`option outlet_composition <combustor_flue_gas>`
     lève cet écart. Pour une combustion chimiquement résolue :
     ``Combustor_cantera``.

.. _combustor_flue_gas:

Option ``outlet_composition = 'flue_gas'`` : la sortie porte les fumées
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Prenez ``outlet_composition = "flue_gas"`` dès que la température de sortie compte, ou qu'une turbine ou une chaudière
de récupération suit la chambre. La sortie porte alors la composition des fumées (bilan par constituant, combustion
complète) et leur enthalpie ; le fluide de sortie est un mélange Peng-Robinson de CoolProp. Il faut la composition du
combustible : ``fuel_composition``, ou un corps pur relié à ``fuel_Inlet``.

Bilan autour de l'état de référence du PCI (``T_ref_LHV_degC``, 25 °C, constituants gazeux, eau vapeur) :

.. math::

   \dot m_b \left[ h_f(T_b, P) - h_f(T_{ref}) \right] = \dot m_a \left[ h_a - h_a(T_{ref}) \right]
   + \dot m_{fuel} \left[ \mathrm{PCI}\,\eta + h_c - h_c(T_{ref}) \right] - Q_{cooling}

- ``a`` : comburant, ``c`` : combustible, ``f`` : fumées, ``b`` : sortie ;
- enthalpie du combustible : celle du port ``fuel_Inlet`` ; sans port, ``T_fuel_degC`` ; sans rien, combustible pris à
  ``T_ref`` (écrit dans ``df``, ligne ``fuel_enthalpy_source``) ;
- comburant : l'air sec de la bibliothèque si ``Inlet.fluid`` vaut « air », sinon la composition lue dans le fluide
  d'entrée. Une seconde chambre alimentée par des fumées brûle donc avec l'oxygène qui reste.

.. code-block:: python

    from ThermodynamicCycles.Combustion.NG_Heating_Value import NG_Heating_Value
    from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI
    from ThermodynamicCycles.GasTurbine import Combustor

    # gaz naturel de Montoir (Gicquel 2021, ch. 4, p. 97), fractions molaires
    MONTOIR = {"CH4": 0.871, "C2H6": 0.088, "C3H8": 0.025, "n-C4H10": 0.008, "N2": 0.008}
    GAZ_MONTOIR = "PR::Methane[0.871]&Ethane[0.088]&n-Propane[0.025]&n-Butane[0.008]&Nitrogen[0.008]"
    pouvoir = NG_Heating_Value([NG_Heating_Value.GasComponent(k, x) for k, x in MONTOIR.items()])
    PCI_MONTOIR = pouvoir.LHV_mol() / pouvoir.M_mix() * 1e6        # J/kg


    def chambre_fig_12_1_18(sortie):
        # Gicquel (2011), fig. 12.1.18 p. 396 : air 1 kg/s à 442,62 °C et 16 bar,
        # gaz 0,0183 kg/s à 15 °C et 20 bar ; gaz brûlés publiés à 1 150 °C
        ch = Combustor.Object()
        ch.outlet_composition = sortie
        ch.fuel_composition, ch.LHV = MONTOIR, PCI_MONTOIR
        ch.Inlet.fluid, ch.Inlet.F, ch.Inlet.P = "Air", 1.0, 16e5
        ch.Inlet.h = ThermoPropsSI("H", "T", 442.62 + 273.15, "P", 16e5, "Air")
        ch.fuel_Inlet.fluid, ch.fuel_Inlet.F, ch.fuel_Inlet.P = GAZ_MONTOIR, 0.0183, 20e5
        ch.fuel_Inlet.h = ThermoPropsSI("H", "T", 15 + 273.15, "P", 20e5, GAZ_MONTOIR)
        ch.calculate()
        return ch


    print(f"PCI du gaz : {PCI_MONTOIR / 1e6:.3f} MJ/kg")
    for sortie in ("inlet", "flue_gas"):
        ch = chambre_fig_12_1_18(sortie)
        print(f"{sortie:8s} : {ch.To_degC:7.1f} °C, fluide de sortie {ch.Outlet.fluid[:44]}")
    print("Fumées (mol) : " + ", ".join(f"{k} {100 * v:.2f} %" for k, v in ch.flue_gas_composition.items()))
    print(f"Facteur d'air {ch.lambda_air:.2f}, débit de sortie {ch.Outlet.F:.4f} kg/s")

Sortie réelle :

.. code-block:: text

   PCI du gaz : 48.733 MJ/kg
   inlet    :  1201.3 °C, fluide de sortie Air
   flue_gas :  1149.5 °C, fluide de sortie PR::CarbonDioxide[0.03253967209657934]&Water
   Fumées (mol) : CO2 3.25 %, H2O 5.99 %, O2 14.10 %, N2 75.77 %, Ar 0.89 %
   Facteur d'air 3.27, débit de sortie 1.0183 kg/s

Le livre publie 1 150 °C. Avec les propriétés de l'air, la sortie est 51 K trop chaude : les fumées, plus riches en eau
et en CO₂, ont une chaleur massique plus élevée.

.. list-table:: Validation : température de sortie de chambre, gaz naturel de Montoir, débit de combustible imprimé
   :header-rows: 1
   :widths: 36 18 12 12 10 12

   * - Cas (Gicquel)
     - Combustible
     - Publié
     - Calculé
     - Écart
     - Défaut (air)
   * - Fig. 12.1.18, 1re éd. 2011, p. 396 : turbine à gaz simple
     - 0,0183 kg/kg d'air
     - 1 150 °C
     - 1 149,5 °C
     - −0,5 K
     - 1 201,3 °C
   * - Fig. 9.4, 2e éd. 2021, p. 220 : régénération
     - 0,0164 kg/kg d'air
     - 1 150 °C
     - 1 147,9 °C
     - −2,1 K
     - 1 195,5 °C
   * - Fig. 9.6, 2021, p. 221 : compression refroidie
     - 0,0242 kg/kg d'air
     - 1 150 °C
     - 1 148,6 °C
     - −1,4 K
     - 1 211,3 °C
   * - Fig. 9.7, 2021, p. 222 : combustion séquentielle, première chambre
     - 9,78 kg/s pour 549 kg/s
     - 1 255 °C
     - 1 253,2 °C
     - −1,8 K
     - 1 310,9 °C
   * - Fig. 9.8, 2021, p. 223 : turbine à air refroidi
     - 0,0191 kg/kg d'air
     - 1 150 °C
     - 1 150,0 °C
     - 0,0 K
     - 1 203,5 °C
   * - Fig. 10.5, 2021, p. 269 : cycle combiné
     - 9,57 kg/s pour 550 kg/s
     - 1 120 °C
     - 1 118,4 °C
     - −1,6 K
     - 1 166,2 °C
   * - Fig. 9.7, seconde chambre : comburant = fumées de la première (558,78 kg/s à 1 067,89 °C, 15 bar)
     - 3,01 kg/s
     - 1 255 °C
     - 1 254,9 °C
     - −0,1 K
     - —

Gaz à 15 °C et 20 bar (35 bar pour la fig. 9.7, 18 °C pour la fig. 10.5). Dans l'autre sens, le débit de combustible
qui donne la température publiée est retrouvé de 0,00 à +0,37 % (+0,05 % pour la seconde chambre). Un débit imprimé à
trois chiffres pèse à lui seul ±1,9 K.

**Écart connu, non corrigé.** Biais de −1,6 à −1,8 K sur les deux cas imprimés à quatre chiffres (fig. 9.7 et 10.5) :
Thermoptim traite l'air et les fumées en gaz parfaits ; ici la sortie est un gaz réel (Peng-Robinson) et l'air d'entrée
celui de CoolProp. Le PCI n'est pas imprimé dans le livre : il vient de ``NG_Heating_Value`` (48,733 MJ/kg).

**Limites.** Ni dissociation (CO, OH, NO) ni imbrûlés : négligeables jusqu'aux 1 255 °C validés ; au-delà,
``Combustor_cantera`` ou ``GibbsReactor``. Refus : option sans composition du combustible (``ValueError``, pas de repli
sur l'air), espèce autre que CO₂, H₂O, O₂, N₂, Ar dans le comburant, manque d'oxygène
(``CombustionRichnessError``). Sans combustible, la sortie reste le fluide d'entrée.

- **R. Gicquel**, *Energy Systems: A New Approach to Engineering Thermodynamics*, CRC Press : 1re éd., 2011,
  fig. 12.1.18, p. 396 ; 2e éd., 2021, ch. 4, p. 95 (état de référence) et p. 97 (gaz de Montoir), fig. 9.4 à 9.8,
  p. 220 à 223, fig. 10.5, p. 269.
- Tests : ``test/ThermodynamicCycles/GasTurbine/test_combustor_sortie_fumees.py``.

**Dans PyqtSimulator.** Nœud « Combusteur ». Choix « Fluide de sortie » : « Fluide d'entrée (historique) » (défaut) ou
« Fumées (composition calculée) ». Deux champs ne servent qu'à ce choix : « Sortie fumées : température de référence
du PCI (°C) » et « Sortie fumées : T du combustible non relié (°C, vide = référence) ». La composition se saisit dans
« Composition du combustible (facultatif, ex. CH4:0.95, N2:0.05) ».

Le défaut reste le calcul historique : ``outlet_composition = "inlet"``, sortie de même fluide que l'entrée, valeurs
inchangées au bit près.


OxyCombustion (oxy-combustion + captage CO2)
--------------------------------------------

**Rôle.** Reproduit la brique commune des cycles à oxy-combustion (R. Gicquel,
*Energy Systems*, chap. 15). L'oxy-combustion remplace l'air par de l'**oxygène
pur** : les fumées sont alors quasi exclusivement du CO2 et de l'H2O, le CO2 est
capturable par simple condensation de l'eau (émissions nettes de GES nulles), et
les NOx disparaissent. Comme la combustion à l'O2 pur serait trop chaude, une
partie des fumées (CO2 / H2O) est **recyclée** comme diluant thermique — rôle
tenu par l'azote dans une turbine à gaz classique.

**Réactifs / produits.** Combustion **stœchiométrique** d'un combustible
:math:`C_x H_y O_z` par l'O2 pur :

.. math::

   C_x H_y O_z + \left(x + \tfrac{y}{4} - \tfrac{z}{2}\right) O_2
   \;\longrightarrow\; x\, CO_2 + \tfrac{y}{2}\, H_2O

Ports : ``Fuel_Inlet`` (methane par défaut), ``Oxygen_Inlet`` (O2 pur),
``Recycle_Inlet`` (fumées recyclées CO2 + H2O), ``FlueGas_Outlet`` (fumées).
Combustibles connus : ``methane`` (1,4,0), ``hydrogen`` (0,2,0),
``carbon monoxide`` (1,0,1).

**Équations réelles.** Coefficient stœchiométrique et débits :

.. math::

   a_{stoich} = x + \tfrac{y}{4} - \tfrac{z}{2}, \qquad
   n_{O_2} = a_{stoich}\, n_{fuel}\,(1 + \text{O2\_excess})

.. math::

   n_{CO_2} = x\, n_{fuel}, \qquad
   n_{H_2O} = \tfrac{y}{2}\, n_{fuel}

Chaleur de réaction à partir du PCI molaire :

.. math::

   Q_{comb} = n_{fuel}\, \mathrm{LHV}_{mol}

Température adiabatique de fin de combustion :math:`T_{flame}` — résolue par
bilan enthalpique (``scipy.optimize.brentq``, propriétés CoolProp) : la chaleur
:math:`Q_{comb}` chauffe l'ensemble [CO2 total + H2O total (+ O2 en excès)] de
:math:`T_{in}` à :math:`T_{flame}` :

.. math::

   h_{prod}(T_{flame}) - h_{prod}(T_{in}) = Q_{comb}

La masse est conservée exactement (masses molaires dérivées des masses
atomiques) ; un bilan atomique interne C/H/O est vérifié.

Fonctions module (coût de la séparation de l'O2, *ASU* cryogénique) :

* ``oxygen_separation_work(...)`` — travail de séparation cryogénique de l'O2 (≈ 1335 kJ/kg O2), via un COP de Carnot inverse :math:`\text{COP} = T_{boil}/(T_{amb}-T_{boil})` corrigé du rendement exergétique ;
* ``net_efficiency(gross_eff, mO2, Qfuel, ...)`` — rendement **net** = brut − pénalité de séparation O2.

**Paramètres** (lus dans ``__init__``) :

.. list-table::
   :header-rows: 1

   * - Paramètre
     - Description
     - Défaut / Unité
   * - Fuel_Inlet / Oxygen_Inlet
     - Ports combustible / O2 pur
     - methane / oxygen
   * - Recycle_Inlet / FlueGas_Outlet
     - Ports fumées recyclées / fumées sortie
     - CO2
   * - fuel
     - Combustible
     - ``'methane'``
   * - LHV_mol
     - PCI molaire (J/mol ; déduit si None)
     - None
   * - fuel_formula
     - Formule (x, y, z) ; déduite si None
     - None
   * - mdot_fuel
     - Débit massique combustible
     - None kg/s
   * - n_fuel_in
     - Débit molaire combustible (prioritaire)
     - None mol/s
   * - O2_excess
     - Excès d'O2 (0 = stœchiométrique)
     - 0.0
   * - mdot_recycle_CO2
     - Débit de CO2 recyclé (diluant)
     - 0.0 kg/s
   * - mdot_recycle_H2O
     - Débit d'H2O recyclée (diluant)
     - 0.0 kg/s
   * - T_inlet_degC
     - Température oxydant/diluant en entrée chambre
     - 300.0 °C
   * - P_comb_bar
     - Pression de combustion (info CoolProp)
     - 40.0 bar

**Exemple.**

.. code-block:: python

    from ThermodynamicCycles.OxyCombustion.OxyCombustion import Object as OxyCombustion

    oxy = OxyCombustion()
    oxy.fuel = 'methane'
    oxy.n_fuel_in = 1.0             # mol/s
    oxy.O2_excess = 0.0            # stœchiométrique
    oxy.mdot_recycle_CO2 = 0.20    # diluant thermique
    oxy.T_inlet_degC = 300.0
    oxy.P_comb_bar = 40.0
    oxy.calculate()

    print(oxy.df)
    print(f"T flamme : {oxy.T_flame_degC:.0f} °C, "
          f"CO2 capturé : {oxy.mdot_CO2_captured:.3f} kg/s")

Sortie réelle :

.. code-block:: text

                     OxyCombustion
   Timestamp                  None
   fuel                    methane
   fuel_kg_h               57.7548
   O2_kg_s                   0.064
   Q_comb_MW                0.8023
   T_flame_degC             2238.0
   flue_kg_s                  0.28
   CO2_captured_kg_s         0.044
   flue_CO2_%mass            87.13
   flue_H2O_%mass            12.87
   T flamme : 2238 °C, CO2 capturé : 0.044 kg/s

Index du DataFrame ``oxy.df`` : ``fuel``, ``fuel_kg_h``, ``O2_kg_s``,
``Q_comb_MW``, ``T_flame_degC``, ``flue_kg_s``, ``CO2_captured_kg_s``,
``flue_CO2_%mass``, ``flue_H2O_%mass``.

.. _validation_oxycombustion:

Validation chiffrée : coût de l'oxygène, Gicquel Table 15.3
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Résultat.** ``oxygen_separation_work`` et ``net_efficiency`` retrouvent les
rendements nets des quatre cycles publiés à 0,01 point près.

**Source** (relue) : R. Gicquel, *Energy Systems*, 2ᵉ éd., CRC Press, 2021,
**p. 432-433** (travail de séparation, 1 335 kJ/kg d'O₂) et **Table 15.3,
p. 434** (rendements brut et net de quatre cycles oxy-combustion).

.. code-block:: python

    from ThermodynamicCycles.OxyCombustion.OxyCombustion import oxygen_separation_work, net_efficiency

    # Gicquel (2021), Energy Systems, p. 432-433 : 211 kW pour condenser 1 kg/s d'O2 à 85 K,
    # COP de Carnot 85/(300-85) = 0,395, rendement exergétique 40 % -> 1 335 kJ/kg d'O2.
    w = oxygen_separation_work()
    print(f"Travail de séparation : {w:.0f} kJ/kg O2 (publié 1 335)")

    # Table 15.3 p. 434 : (rendement brut, débit d'O2 kg/s, puissance achetée kW, rendement net publié)
    TABLE = {"OxyFuel": (0.607, 4.4, 55143, 0.5004), "Water Cycle": (0.5954, 58, 734449, 0.49),
             "Graz": (0.5640, 56.1, 701815, 0.4573), "Matiant": (0.5666, 7.5, 84363, 0.4479)}
    for cycle, (brut, m_o2, q_kw, net_pub) in TABLE.items():
        net, perte = net_efficiency(brut, m_o2, q_kw / 1000)
        print(f"{cycle:12s} O2 {w * m_o2:7.0f} kW   net {100 * net:5.2f} % (publié {100 * net_pub:5.2f} %)"
              f"   perte {100 * perte:5.2f} points")

Sortie réelle :

.. code-block:: text

    Travail de séparation : 1334 kJ/kg O2 (publié 1 335)
    OxyFuel      O2    5871 kW   net 50.05 % (publié 50.04 %)   perte 10.65 points
    Water Cycle  O2   77387 kW   net 49.00 % (publié 49.00 %)   perte 10.54 points
    Graz         O2   74852 kW   net 45.73 % (publié 45.73 %)   perte 10.67 points
    Matiant      O2   10007 kW   net 44.80 % (publié 44.79 %)   perte 11.86 points

**Pourquoi 1 334 et non 1 335.** Le livre arrondit le COP de Carnot à 0,395 ; le
code prend 85/215 = 0,3953.

**Limite.** Ce cas valide le coût de la séparation, pas la chambre : la
température de flamme (2 238 °C dans l'exemple ci-dessus) n'est confrontée à
aucune valeur publiée. Le livre ne donne que des températures de fin de
combustion « d'environ » 1 350 °C, sur des cycles complets.

.. admonition:: Validation : Gicquel 2021, p. 432-434 (Table 15.3), relu
   :class: validation

   **Source** : Gicquel, *Energy Systems*, 2021. **Montage** : travail de
   séparation de l'O₂ et rendement net des quatre cycles de la Table 15.3.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - Travail de séparation (kJ/kg O₂)
        - 1 335
        - 1 334
        - −0,07 %
      * - OxyFuel, rendement net (%)
        - 50,04
        - 50,05
        - +0,01 point
      * - Matiant, rendement net (%)
        - 44,79
        - 44,80
        - +0,01 point

   **Conclusion.** Coût de l'oxygène validé ; température de flamme non confrontée
   (détail : :ref:`validation_oxycombustion`).

.. _gibbs_reactor:

Réacteur d'équilibre de Gibbs — ``GibbsReactor``
------------------------------------------------

**Module documenté :** ``ThermodynamicCycles.GibbsReactor.GibbsReactor``.

**Rôle.** Trouver la **composition d'équilibre** d'un mélange à une température et
une pression données, sans écrire la moindre constante d'équilibre : on minimise
l'enthalpie libre sous contrainte de conservation des éléments. **Cantera** fait le
calcul (``equilibrate``), le module ne fait que l'encadrer.

**Deux modes**, et c'est le seul choix à faire :

* ``mode = 'TP'`` — température et pression imposées (``T_out_K`` requis) : four,
  chambre refroidie, réacteur dont on connaît la température ;
* ``mode = 'HP'`` — enthalpie et pression conservées : c'est la **combustion
  adiabatique**, la température d'équilibre sort du calcul.

**Ce qu'il publie** : ``composition_out`` (fractions molaires), ``T_eq_K``,
``Q_W`` (chaleur échangée) et ``element_balance_error`` — le **défaut de bouclage
élémentaire**, publié et non supposé nul.

Exemple : le cas publié de White, Johnson & Dantzig (1958)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Le cas de référence de la littérature sur la minimisation de Gibbs : un mélange
**1/2 N₂H₄ + 1/2 O₂** (H 2, N 1, O 1 atomes) à **3 500 K et 750 psi**, avec **dix
espèces**. L'équilibre (T, P) ne dépend pas de la façon d'écrire l'alimentation.

Pour être **comparable à l'article**, la phase gaz est construite avec **les F⁰/RT
de sa Table I** (p. 753) — pas avec les données NASA modernes, qui donneraient un
écart de **données**, pas d'algorithme.

.. code-block:: python

   import cantera as ct
   from ThermodynamicCycles.GibbsReactor import GibbsReactor as GR

   T, P = 3500.0, 750.0 * 6894.757
   F0_RT = {'H': -10.021, 'H2': -21.096, 'H2O': -37.986, 'N': -9.846,
            'N2': -28.653, 'NH': -18.918, 'NO': -28.032, 'O': -14.640,
            'O2': -30.594, 'OH': -26.111}
   FORMULES = {'H': 'H: 1', 'H2': 'H: 2', 'H2O': 'H: 2, O: 1', 'N': 'N: 1',
               'N2': 'N: 2', 'NH': 'N: 1, H: 1', 'NO': 'N: 1, O: 1',
               'O': 'O: 1', 'O2': 'O: 2', 'OH': 'O: 1, H: 1'}

   R = ct.gas_constant / 1000.0
   N_TOT = 1.6383            # somme de la Table III : les moles de l'article
   especes = "\n".join(
       "- name: %s\n  composition: {%s}\n  thermo: {model: constant-cp, T0: %r,"
       " h0: %r J/mol, s0: 0.0 J/mol/K, cp0: 0.0 J/mol/K}"
       % (s, FORMULES[s], T, F0_RT[s] * R * T) for s in F0_RT)
   yaml = ("phases:\n- name: wjd\n  thermo: ideal-gas\n  elements: [H, N, O]\n"
           "  species: [%s]\n  state: {T: %r, P: 1 atm}\nspecies:\n%s\n"
           % (", ".join(F0_RT), T, especes))

   r = GR.Object(solution=ct.Solution(yaml=yaml))
   r.Inlet.set_composition({'H2': 1.0, 'N2': 0.5, 'O2': 0.5},
                           basis='mole', P=P, F=1.0)
   r.mode, r.T_out_K = 'TP', T
   r.calculate()
   print(f"T_eq = {r.T_eq_K:.1f} K, bouclage = {r.element_balance_error:.1e}")
   print(f"H2O = {r.composition_out['H2O'] * N_TOT:.6f} mol")   # N_TOT = 1.6383

Sortie réelle :

.. code-block:: text

   T_eq = 3500.0 K, bouclage = 2.0e-15
   H2O = 0.783134 mol

**Attention à la base.** ``composition_out`` donne des **fractions molaires**
(H₂O = 0,478016, somme 1,00), alors que la Table III de l'article donne des
**moles** rapportées à la mole d'alimentation (H₂O = 0,783153, somme **1,6383**).
Les deux colonnes du tableau ci-dessous sont donc en moles : c'est
``composition_out[s] * 1,6383`` que l'on compare, pas ``composition_out[s]``.
Oublier ce facteur fait croire à un écart de **39 %** là où il est de 0,002 %.

**Les dix espèces retrouvées**, en mol pour la base de l'article (somme 1,6383) :

.. list-table:: Table III de l'article, contre le calcul
   :header-rows: 1
   :widths: 16 28 28 28

   * - Espèce
     - Table III (p. 755)
     - Calculé
     - Écart
   * - H
     - 0,040668
     - 0,040652
     - −0,04 %
   * - H2
     - 0,147730
     - 0,147700
     - −0,02 %
   * - H2O
     - 0,783153
     - 0,783134
     - −0,002 %
   * - N
     - 0,001414
     - 0,001414
     - −0,02 %
   * - N2
     - 0,485247
     - 0,485215
     - −0,007 %
   * - NH
     - 0,000693
     - 0,000693
     - +0,01 %
   * - NO
     - 0,027399
     - 0,027395
     - −0,01 %
   * - O
     - 0,017947
     - 0,017940
     - −0,04 %
   * - O2
     - 0,037314
     - 0,037306
     - −0,02 %
   * - OH
     - 0,096872
     - 0,096851
     - −0,02 %

**Ce que ça apprend — et c'est un des rares cas vraiment validés du guide.** Les
dix espèces tombent à **0,04 % près au plus**, et le bouclage élémentaire vaut
**2,0 × 10⁻¹⁵** : ce n'est pas un accord approximatif, c'est la même solution
numérique. Le test asservit chaque espèce à **1e-4 mol**.

**L'écart qui compte est ailleurs.** Avec les données **NASA (gri30)** au lieu des
tables NBS de 1947, le même calcul donne H₂O et N₂ à **0,6 %**, puis H₂ **−3 %**,
OH **+4,6 %**, NO **−5,6 %**, O₂ **−6,2 %**, O **−8 %**, et le **N atomique
effondré** de 1,4 × 10⁻³ à 3 × 10⁻⁵ mol. C'est un **écart de données
thermodynamiques**, pas d'algorithme : les tables de 1947 et les données modernes
ne décrivent pas le même système. Le test le **borne et le documente** (tolérance
9 % sur ces espèces) au lieu de le masquer.

**Conséquence pratique** : citer un réacteur de Gibbs sans dire **quelles données
thermodynamiques** ont servi est une citation incomplète. En mode HP, la même
classe donne **3 000 à 3 200 K** pour une flamme H₂/O₂ stoechiométrique à 1 atm —
l'ordre de grandeur publié de la température de flamme.

.. admonition:: Ce que cette section ne prétend pas
   :class: note

   Le cas valide la **minimisation de Gibbs** sur **un** jeu de données, celui de
   l'article. Il ne valide pas les données NASA, et il ne dit rien de la
   cinétique : un réacteur d'équilibre suppose la réaction terminée.

.. admonition:: Validation : White, Johnson & Dantzig 1958, Table III p. 755
   :class: validation

   **Source** : W. B. White, S. M. Johnson, G. B. Dantzig, *J. Chem. Phys.* 28, 1958.
   **Montage** : 1/2 N₂H₄ + 1/2 O₂, 3 500 K, 750 psi, dix espèces, F⁰/RT de la Table I.

   .. list-table::
      :header-rows: 1

      * - Espèce (mol)
        - Publié
        - Modèle
        - Écart
      * - H2O
        - 0,783153
        - 0,783134
        - −0,002 %
      * - OH
        - 0,096872
        - 0,096851
        - −0,02 %

   **Conclusion.** Validé : dix espèces à 0,04 % près au plus, bouclage élémentaire
   2·10⁻¹⁵ (données de l'article ; avec gri30, écarts de données jusqu'à 8 %).

.. _gibbs_scene:

La scène livrée : l'équilibre de White, Johnson & Dantzig dans l'interface
---------------------------------------------------------------------------

**Où la trouver.** Menu **Fichier > Exemples > 4 - Composants et utilités >
Reacteur de Gibbs (White Johnson Dantzig 1958)**. Deux nœuds seulement : le
réacteur (op 821) et une note de référence.

**Paramètres**, relevés dans le fichier livré :

.. list-table:: Paramètres de la scène
   :header-rows: 1
   :widths: 22 26 52

   * - Paramètre
     - Valeur
     - Sens
   * - ``feed``
     - **``H2:1, N2:0.5, O2:0.5``**
     - l'alimentation, en kmol — **H 2, N 1, O 1** atomes
   * - ``choice_mode``
     - *T imposée*
     - le mode TP (et non HP adiabatique)
   * - ``t``
     - **3 500 K**
     - la température de l'exemple
   * - ``p``
     - **51,7106775 bar**
     - 750 psi, converti une fois
   * - ``tin``
     - 300 K
     - température d'entrée du flux, sans effet en mode T imposée
   * - ``f``
     - 1,0
     - débit molaire

**Paramètres et valeurs de la scène livrée** (relevé du 06/12/2026) :

.. code-block:: text

   État : converged, point fixe constaté (la passe reproduit les mêmes valeurs)

   Équilibre (821)
      teq   = 3500.00 K
      q     = -5587.853 kW
      major = H2O (0.4811)
      bal   = 2.8e-16      (défaut de bouclage élémentaire)

**Ce que la scène apprend en plus du cas Python.** Elle affiche **H₂O à 0,4811 en
fraction molaire** et la **chaleur échangée, −5 587,9 kW** : en mode T imposée, le
réacteur doit **retirer** de la chaleur pour rester à 3 500 K (d'où le signe
négatif). Le bouclage élémentaire affiché, **2,8 × 10⁻¹⁶**, est celui de la même
solution que le cas Python de la section précédente.

**Ce que la scène ne montre pas** : les données thermodynamiques employées. Le nœud
utilise la base de **Cantera par défaut** (gri30), et non les tables NBS de 1947 de
l'article — d'où un écart de quelques pour cent sur les espèces mineures, documenté
dans la section précédente. Pour retrouver la Table III exactement, il faut passer par
le **Python** et construire la phase avec les F⁰/RT de l'article.
