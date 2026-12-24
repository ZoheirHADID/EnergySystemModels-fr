.. _ng_boiler_efficiency:

Rendement de chaudière gaz — EN 12952-15
========================================

Le module ``NG_Boiler_Efficiency`` calcule le rendement d'une chaudière gaz naturel par la **méthode indirecte** (calcul des pertes) selon les normes EN12952-15 (tubes d'eau) et EN12953-11 (tubes de fumées). Il utilise CoolProp pour les enthalpies exactes des gaz de combustion.

.. figure:: ../images/schema_ng_boiler_efficiency.svg
   :alt: Rendement de chaudière gaz par méthode indirecte — 100 % d'énergie
         combustible, les pertes soustraites (fumées 1 516 kW, radiation
         98 kW, CO 0), rendement PCI 92,09 % et PCS 82,43 %
   :width: 100%
   :align: center

   La méthode indirecte : on ne mesure pas la chaleur utile, on **soustrait
   les pertes** de l'énergie du combustible. Sur le cas de référence
   (2 000 Nm³/h, fumées à 180 °C, O₂ mesuré 3,5 %), les fumées pèsent
   **1 516 kW** — soit tout le reste du rendement. La bande du bas montre le
   prix de l'excès d'air : 92,70 % à O₂ 1,5 %, 92,09 % à 3,5 %.

.. note::

   **PCI et PCS diffèrent de 10 points** ici (92,09 % contre 82,43 %) : la
   vapeur d'eau des fumées n'est pas récupérée. Afficher un rendement sans
   dire sur quel pouvoir calorifique il est pris est l'erreur la plus courante
   de ce calcul.


Fonctionnalités
---------------

* Rendement LHV et HHV par méthode indirecte
* Pertes : fumées (sensible), CO, radiation, condensation
* Port eau (``Inlet``/``Outlet``) compatible FluidPort — consigne de température
* Port fumées (``FG_Outlet``) avec composition, enthalpie, point de rosée
* Adaptation automatique du débit GN au besoin thermique côté eau

Paramètres
----------

.. list-table::
   :header-rows: 1

   * - Paramètre
     - Description
     - Unité
     - Défaut
   * - gas_composition
     - Composition molaire du gaz
     - dict
     - (obligatoire)
   * - ng_flow_Nm3h
     - Débit gaz naturel
     - Nm3/h
     - None (auto si To défini)
   * - flue_gas_temperature_C
     - Température fumées sortie chaudière
     - °C
     - 180
   * - O2_measured
     - O2 mesuré en sortie
     - fraction (ex: 0.035 = 3.5%)
     - 0.035
   * - O2_basis
     - Base de mesure O2
     - 'dry' ou 'wet'
     - 'dry'
   * - boiler_type
     - Type de chaudière
     - 'water_tube' ou 'fire_tube'
     - 'water_tube'
   * - design_useful_heat_kW
     - Puissance utile nominale
     - kW
     - 1000

Exemple 1 : Rendement à débit imposé
-------------------------------------

.. code-block:: python

    from ThermodynamicCycles.Combustion.NG_Boiler_Efficiency_EN1295X import (
        NG_Boiler_Efficiency
    )

    gas = {
        'CH4': 0.9489, 'C2H6': 0.01235, 'C3H8': 0.00935,
        'n-C4H10': 0.00614, 'i-C5H12': 0.00162, 'n-C6H14': 0.00056,
        'N2': 0.00839, 'CO2': 0.01269,
    }

    boiler = NG_Boiler_Efficiency(
        gas_composition=gas, ng_flow_Nm3h=2000,
        flue_gas_temperature_C=180, O2_measured=0.035,
        boiler_type='water_tube', design_useful_heat_kW=22000,
    )
    boiler.calculate()
    print(boiler.df)

Sortie :

.. code-block:: text

                                                   Value
    Parameter
    --- INPUTS ---
    NG flow (Nm3/h)                                 2000
    LHV (kWh/Nm3)                                10.2127
    HHV (kWh/Nm3)                                11.3258
    T flue gas (C)                                   180
    O2 dry (%)                                       3.5
    Boiler type                               water_tube
    --- COMBUSTION ---
    Air/fuel ratio (Nm3/Nm3)                      11.713
    Excess air (%)                                  18.0
    Flue gas flow (Nm3/h)                        25483.8
    Condensation T (C)                              57.2
    --- HEAT BALANCE (LHV) ---
    NG heat input (kW)                           20425.5
    Flue gas loss (kW)                            1516.3
    CO loss (kW)                                     0.0
    Radiation loss (kW)                            98.35
    Condensation recovery (kW)                       0.0
    FG sensible to amb (kW)                      1485.06
    FG latent to amb (kW)                        2028.08
    FG total to amb (kW)                         3513.14
    Total losses (kW)                             1614.7
    Heat credits (kW)                                0.0
    Useful heat (kW)                             18810.8
    Efficiency LHV (%)                             92.09
    --- HEAT BALANCE (HHV) ---
    Efficiency HHV (%)                             82.43
    --- FG COOLING SEGMENTS (to ambient) ---
    FG seg 01 Ti (C)                               180.0
    FG seg 01 To (C)                                60.0
    FG seg 01 debit*Cp (kW/K)                       9.82
    FG seg 01 Puissance (kW)                   1178.3949
    FG seg 02 Ti (C)                                60.0
    FG seg 02 To (C)                                25.0
    FG seg 02 debit*Cp (kW/K)                     66.707
    FG seg 02 Puissance (kW)                   2334.7466

Exemple 2 : Consigne température eau
-------------------------------------

La chaudière adapte automatiquement le débit de gaz pour chauffer l'eau de 60°C à 90°C :

.. code-block:: python

    from CoolProp.CoolProp import PropsSI

    boiler = NG_Boiler_Efficiency(
        gas_composition=gas,
        flue_gas_temperature_C=180, O2_measured=0.035,
        boiler_type='water_tube', design_useful_heat_kW=5000,
    )
    boiler.Inlet.P = 500000          # 5 bar
    boiler.Inlet.F = 10.0            # 10 kg/s
    boiler.Inlet.h = PropsSI('H', 'P', 500000, 'T', 333.15, 'water')
    boiler.To = 90                   # consigne sortie 90 degC

    boiler.calculate()
    print(boiler.df)

Le débit GN est calculé automatiquement à partir du Qth demandé et de l'efficacité.

Exemple 3 : Port fumées et dimensionnement économiseur
-------------------------------------------------------

``FG_Outlet`` est un ``HumidGasMixturePort`` : un port de fumées humides
(CO₂, H₂O, N₂, O₂, Ar, SO₂, HCl, CO) qui calcule enthalpie, cp, masse volumique
normale et point de rosée par espèce (EN 12952-15). Il s'emploie aussi seul, pour
des fumées dont on connaît la composition :

.. code-block:: python

   from ThermodynamicCycles.Combustion.NG_Boiler_Efficiency_EN1295X import HumidGasMixturePort

   fg = HumidGasMixturePort()
   fg.set_composition({"CO2": 0.085, "H2O": 0.17, "N2": 0.72, "O2": 0.025})   # fumées de gaz naturel
   fg.calculate_properties()                     # T non renseignée : rien n'est calculé
   print("sans T :", fg.h, fg.T_condensation)

   fg.T = 273.15 + 120.0
   fg.calculate_properties()
   print(f"h = {fg.h / 1000:.1f} kJ/kg (réf. 25 °C), cp = {fg.cp:.0f} J/kg/K")
   print(f"rho_Nm3 = {fg.rho_Nm3:.3f} kg/Nm3, point de rosée = {fg.T_condensation:.1f} °C")

Sortie réelle :

.. code-block:: text

   sans T : None None
   h = 105.6 kJ/kg (réf. 25 °C), cp = 1121 J/kg/K
   rho_Nm3 = 1.239 kg/Nm3, point de rosée = 56.9 °C

**Sans température, ``calculate_properties()`` ne calcule rien et ne prévient pas** :
les grandeurs restent à ``None``. Renseignez ``T`` (en K) d'abord. Contrôle à la
main : 17 % de vapeur d'eau à 1 atm, pression partielle 17,2 kPa, rosée à 56,9 °C ;
masse molaire 27,77 g/mol, soit 27,77 / 22,414 = 1,239 kg/Nm³.

Le port ``FG_Outlet`` permet de dimensionner un économiseur en aval :

.. code-block:: python

    boiler.calculate()
    fg = boiler.FG_Outlet
    print(fg.df)

    # Gain economiseur : fumees 180C -> 80C
    h_in = fg.enthalpy_at(180)
    h_out = fg.enthalpy_at(80)
    Q_eco = (h_in - h_out) * fg.F_Nm3h
    print(f"Gain economiseur : {Q_eco:.0f} kW")

    # Gain condenseur : fumees 180C -> 50C (sous point de rosee)
    Q_cond, kg_cond = fg.condensation_heat(50)
    Q_cond_total = Q_cond * fg.F_Nm3h
    print(f"Gain condensation : {Q_cond_total:.0f} kW")
    print(f"Condensat : {kg_cond * fg.F_Nm3h:.0f} kg/h")

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 26 26 48

   * - Grandeur
     - Valeur à saisir
     - Effet sur le résultat
   * - ``gas_composition``
     - composition molaire du gaz livré (bulletin du fournisseur), somme = 1
     - Fixe PCI, PCS, air stœchiométrique et point de rosée des fumées.
   * - ``ng_flow_Nm3h``
     - débit lu au compteur (Nm³/h) ; ou ``None`` avec une consigne d'eau
       (exemple 2)
     - Puissance entrante ; les pertes et la chaleur utile en découlent.
   * - ``flue_gas_temperature_C``
     - température mesurée au carneau, en sortie chaudière
     - Premier poste de pertes ; c'est elle qu'un économiseur abaisse.
   * - ``O2_measured`` et ``O2_basis``
     - O₂ de l'analyseur de combustion, en fraction (0,035 = 3,5 %), sur
       fumées sèches ou humides
     - Fixe l'excès d'air donc le débit de fumées.
   * - ``boiler_type``
     - ``'water_tube'`` ou ``'fire_tube'``
     - Choisit la norme (EN 12952-15 ou EN 12953-11) et la perte par
       rayonnement.
   * - ``design_useful_heat_kW``
     - puissance utile nominale de la chaudière
     - Sert à la perte par rayonnement.
   * - ``CO_ppm``
     - CO de l'analyseur, en ppm sur fumées sèches ; 0 par défaut
     - Perte par imbrûlés.
   * - ``air_temperature_C``
     - air comburant préchauffé ; vide = air ambiant
     - Lire ``efficiency_fuel_LHV`` : ``efficiency_LHV`` compte la chaleur de
       l'air au dénominateur et ne bouge presque pas.
   * - ``CO2_measured``
     - CO₂ sur fumées sèches, en fraction (0,098 = 9,8 %) ; vide par défaut
     - Contrôle l'O₂. Avec ``O2_measured=None``, fixe l'excès d'air.
   * - ``CO2_tolerance``
     - 0,005 par défaut, soit 0,5 point de CO₂
     - Écart à partir duquel ``message`` signale une contradiction.
   * - ``excess_air_entered_pct``
     - excès d'air relevé par ailleurs, en % ; vide par défaut
     - Contrôle seulement : ne change pas le bilan.
   * - ``siegert_fuel``, ``siegert_coefficient``
     - ``Aucun`` par défaut ; gaz du BREF, ou ``Coefficient saisi`` et sa valeur
     - Ajoute les pertes et le rendement de Siegert, à côté du bilan.
   * - ``CO_in_excess_air``
     - ``True`` si le CO est élevé ; ``False`` par défaut
     - Corrige l'excès d'air du CO mesuré.

Variante exécutée : économiseur ou condenseur sur les fumées
------------------------------------------------------------

Même chaudière de 22 MW que l'exemple 1. Combien de chaleur récupère-t-on en
refroidissant les fumées à 140 °C (économiseur prudent), à 80 °C (économiseur
poussé) ou à 50 °C (condenseur, sous le point de rosée) ?

.. code-block:: python

    # variante : économiseur ou condenseur sur les fumées, trois températures de sortie
    from ThermodynamicCycles.Combustion.NG_Boiler_Efficiency_EN1295X import (
        NG_Boiler_Efficiency
    )

    gas = {
        'CH4': 0.9489, 'C2H6': 0.01235, 'C3H8': 0.00935,
        'n-C4H10': 0.00614, 'i-C5H12': 0.00162, 'n-C6H14': 0.00056,
        'N2': 0.00839, 'CO2': 0.01269,
    }
    boiler = NG_Boiler_Efficiency(
        gas_composition=gas, ng_flow_Nm3h=2000,
        flue_gas_temperature_C=180, O2_measured=0.035,
        boiler_type='water_tube', design_useful_heat_kW=22000,
    )
    boiler.calculate()
    fg = boiler.FG_Outlet
    print(f"point de rosée : {fg.T_condensation:.1f} °C, fumées : {fg.F_Nm3h:.0f} Nm3/h")

    for T_sortie in [140, 80, 50]:
        sensible = (fg.enthalpy_at(180) - fg.enthalpy_at(T_sortie)) * fg.F_Nm3h
        q_lat, kg_lat = fg.condensation_heat(T_sortie)
        print(f"fumées 180 -> {T_sortie:3d} °C : sensible {sensible:6.0f} kW, "
              f"latent {q_lat * fg.F_Nm3h:5.0f} kW, condensat {kg_lat * fg.F_Nm3h:6.0f} kg/h")

Sortie réelle :

.. code-block:: text

   point de rosée : 57.2 °C, fumées : 25484 Nm3/h
   fumées 180 -> 140 °C : sensible    396 kW, latent     0 kW, condensat      0 kg/h
   fumées 180 ->  80 °C : sensible    983 kW, latent     0 kW, condensat      0 kg/h
   fumées 180 ->  50 °C : sensible   1274 kW, latent   815 kW, condensat   1187 kg/h

Lecture : tant que les fumées restent au-dessus de 57,2 °C, seule la chaleur
sensible est récupérée (983 kW au mieux, 4,8 % de la puissance entrante).
Descendre à 50 °C ajoute 815 kW de chaleur latente : 2 089 kW au total, soit
plus de deux fois l'économiseur à 80 °C, mais il faut un retour d'eau sous le
point de rosée, un échangeur résistant aux condensats acides et une évacuation
de 1,2 t/h de condensat.

Variante exécutée : réglage de l'excès d'air
--------------------------------------------

À la suite du bloc précédent (``gas`` et l'import sont repris) :

.. code-block:: python

    # variante : réglage de l'excès d'air (O2 mesuré en sortie)
    for o2 in [0.015, 0.025, 0.035, 0.05, 0.07]:
        b = NG_Boiler_Efficiency(
            gas_composition=gas, ng_flow_Nm3h=2000,
            flue_gas_temperature_C=180, O2_measured=o2,
            boiler_type='water_tube', design_useful_heat_kW=22000,
        )
        b.calculate()
        print(f"O2 {o2:5.1%} : excès d'air {b.excess_air_pct:5.1f} %, "
              f"pertes fumées {b.flue_gas_loss:6.0f} kW, rendement PCI {b.efficiency_LHV:6.2%}")

Sortie réelle :

.. code-block:: text

   O2  1.5% : excès d'air   6.9 %, pertes fumées   1392 kW, rendement PCI 92.70%
   O2  2.5% : excès d'air  12.2 %, pertes fumées   1451 kW, rendement PCI 92.42%
   O2  3.5% : excès d'air  18.0 %, pertes fumées   1516 kW, rendement PCI 92.09%
   O2  5.0% : excès d'air  28.2 %, pertes fumées   1630 kW, rendement PCI 91.54%
   O2  7.0% : excès d'air  45.1 %, pertes fumées   1820 kW, rendement PCI 90.61%

Lecture : à 180 °C de fumées, ramener l'O₂ de 7 à 3,5 % gagne 1,5 point de
rendement (300 kW sur cette chaudière) ; descendre sous 2 % suppose une
régulation O₂ et une surveillance du CO. Le calcul ne prévoit pas le CO : la
perte reste nulle tant que vous ne saisissez pas ``CO_ppm``.

Option : exploiter un relevé d'analyseur
----------------------------------------

Pour comparer au rendement affiché par l'analyseur, partir du CO₂ au lieu de l'O₂, ou contrôler un relevé douteux : ajoutez
les options d'analyse des fumées. Il faut la température des fumées, et l'O₂ ou le CO₂ des fumées **sèches**.

.. code-block:: python

    # à la suite : le relevé donne 180 °C, CO2 10 %, et un excès d'air de 38 % calculé sur les débits
    from ThermodynamicCycles.Combustion import FlueGasAnalysis as F

    r = NG_Boiler_Efficiency(gas_composition=gas, ng_flow_Nm3h=2000, design_useful_heat_kW=22000,
                             flue_gas_temperature_C=180, O2_measured=None, CO2_measured=0.10,
                             excess_air_entered_pct=38, siegert_fuel=F.GAZ_HAUT)
    r.calculate()
    print(f"excès d'air d'après le CO2 : {r.excess_air_pct:.1f} %")
    print(f"pertes de Siegert {r.siegert_loss_pct:.2f} %, rendement de Siegert {r.siegert_efficiency_pct:.1f} %")
    print(f"bilan complet : {r.efficiency_fuel_LHV:.1%} du PCI du gaz")
    print(r.message)

Sortie réelle :

.. code-block:: text

   excès d'air d'après le CO2 : 18.0 %
   pertes de Siegert 7.38 %, rendement de Siegert 92.6 %
   bilan complet : 92.1% du PCI du gaz
   Excès d'air relevé et le CO2 mesuré se contredisent : avec 38 % d'excès d'air, le CO2 devrait être 8,44 % et non 10 % (18 % d'excès d'air).

Le message dit qu'une des deux saisies est fausse. Le calcul garde le CO₂, qui fixe ici l'excès d'air. Siegert ne compte pas
les pertes par les parois : son rendement dépasse celui du bilan complet.

Choix du coefficient, correction du CO, air préchauffé, limites et validation : :doc:`analyse_fumees`.

Variante exécutée : récupération sur les fumées d'un four de 500 kW
-------------------------------------------------------------------

Même modèle et même gaz, appliqués à un four de 500 kW PCI (50 Nm³/h) dont les
fumées sortent à 350 °C. Que rapporte un récupérateur qui les refroidit à 300,
250, 200, 150 ou 120 °C ?

.. code-block:: python

    # variante : récupération sur les fumées d'un four de 500 kW
    from ThermodynamicCycles.Combustion.NG_Boiler_Efficiency_EN1295X import NG_Boiler_Efficiency

    gas = {
        'CH4': 0.9489, 'C2H6': 0.01235, 'C3H8': 0.00935,
        'n-C4H10': 0.00614, 'i-C5H12': 0.00162, 'n-C6H14': 0.00056,
        'N2': 0.00839, 'CO2': 0.01269,
    }

    def rendement(T_fumees, o2=0.035):
        b = NG_Boiler_Efficiency(gas_composition=gas, ng_flow_Nm3h=50,       # ~500 kW PCI
                                 flue_gas_temperature_C=T_fumees, O2_measured=o2,
                                 boiler_type='water_tube', design_useful_heat_kW=500)
        b.calculate()
        return b

    base = rendement(350.0)
    print(f"fumées 350 °C, O2 3,5 % : rendement PCI {base.efficiency_LHV:.1%}")
    print("T rejet   rendement   économie de gaz   hausse de chaleur utile")
    for T in (300, 250, 200, 150, 120):
        r = rendement(float(T))
        economie = 1 - base.efficiency_LHV / r.efficiency_LHV       # à chaleur utile constante
        hausse = r.efficiency_LHV / base.efficiency_LHV - 1         # à gaz constant
        print(f" {T:4d} °C    {r.efficiency_LHV:6.1%}        {economie:6.1%}             {hausse:6.1%}")

Sortie réelle :

.. code-block:: text

   fumées 350 °C, O2 3,5 % : rendement PCI 82.8%
   T rejet   rendement   économie de gaz   hausse de chaleur utile
     300 °C     85.3%          3.0%               3.0%
     250 °C     87.8%          5.7%               6.0%
     200 °C     90.2%          8.3%               9.0%
     150 °C     92.7%         10.7%              11.9%
     120 °C     94.1%         12.0%              13.7%

Lecture :

* **Deux grandeurs à ne pas confondre.** À chaleur utile constante (le four
  doit toujours fournir la même puissance), l'économie de gaz vaut
  ``1 − η₀/η₁`` : **12,0 %** en refroidissant les fumées jusqu'à 120 °C. Le
  rapport ``η₁/η₀ − 1`` (13,7 %) mesure autre chose : la hausse de chaleur
  utile **à débit de gaz constant**. C'est la première qui se facture.
* **Le gain de 15 à 25 % souvent annoncé est hors d'atteinte ici** : même à
  120 °C, limite basse avant la condensation acide, on plafonne à 12 %. On ne
  récupère que la chaleur sensible entre la température des fumées et celle
  du rejet : un pourcentage annoncé sans température de rejet ne veut rien
  dire.
* **Réserve** : le modèle applique la norme des chaudières (EN 12952-15) avec
  son forfait de pertes par les parois ; celles d'un four industriel sont plus
  élevées, le rendement absolu est donc surestimé. Les **écarts** entre deux
  températures de fumées, qui portent la conclusion, n'en dépendent pas.

Le réglage de l'excès d'air, lui, ne rapporte pas la même chose selon la
température des fumées :

.. code-block:: python

    # à la suite : le réglage de l'excès d'air selon la température des fumées
    print("T fumées   O2 3,5 %   O2 1,5 %   économie de gaz")
    for T in (200, 350, 500, 800, 1000):
        a, b = rendement(float(T), 0.035), rendement(float(T), 0.015)
        print(f" {T:5d} °C   {a.efficiency_LHV:6.1%}     {b.efficiency_LHV:6.1%}       "
              f"{1 - a.efficiency_LHV / b.efficiency_LHV:5.1%}")

Sortie réelle :

.. code-block:: text

   T fumées   O2 3,5 %   O2 1,5 %   économie de gaz
      200 °C    90.2%      90.9%        0.8%
      350 °C    82.8%      84.1%        1.5%
      500 °C    75.0%      76.9%        2.5%
      800 °C    58.6%      61.9%        5.2%
     1000 °C    47.2%      51.3%        8.1%

Les 5 à 10 % d'économie souvent annoncés pour une sonde O₂ ne se voient qu'au-
delà de 800 °C de fumées ; sur un four à 200–400 °C, comptez 1 à 2 %. Chaque
mètre cube d'air en excès traverse le four et sort à la température des
fumées : ce qu'il emporte croît avec elle.

Cas limite refusé : type de chaudière inconnu
---------------------------------------------

.. code-block:: python

    try:
        NG_Boiler_Efficiency(
            gas_composition=gas, ng_flow_Nm3h=2000,
            boiler_type='fonte',              # type inconnu
        ).calculate()
    except ValueError as erreur:
        print("Refusé :", erreur)

Sortie réelle :

.. code-block:: text

   Refusé : boiler_type inconnu : 'fonte' (choix : ['fire_tube', 'water_tube'])

Pièges
------

.. code-block:: python

    # des saisies hors domaine : avertissement, refus, ou rien
    import warnings
    for nom, reglage in [("fumées à 10 °C", dict(flue_gas_temperature_C=10)),
                         ("O2 négatif", dict(O2_measured=-0.01)),
                         ("composition à 50 %", dict(gas_composition={'CH4': 0.5}))]:
        d = dict(gas_composition=gas, ng_flow_Nm3h=2000, flue_gas_temperature_C=180,
                 O2_measured=0.035, boiler_type='water_tube', design_useful_heat_kW=22000)
        d.update(reglage)
        with warnings.catch_warnings(record=True) as avis:
            warnings.simplefilter("always")
            try:
                b = NG_Boiler_Efficiency(**d)
                b.calculate()
                print(f"{nom:20s}: rendement PCI {b.efficiency_LHV:6.2%}, {len(avis)} avertissement")
            except ValueError as e:
                print(f"{nom:20s}: refusé, {e}")

Sortie réelle :

.. code-block:: text

   fumées à 10 °C      : rendement PCI 111.98%, 1 avertissement
   O2 négatif          : refusé, NG_Boiler_Efficiency : O2_measured = -0.01, fraction entre 0 et 0.2095 (teneur de l'air) attendue ; 0.035 pour 3,5 %
   composition à 50 %  : rendement PCI 91.58%, 1 avertissement

* **Des fumées plus froides que l'ambiance** donnent un rendement PCI de 112 %
  avec un simple avertissement : vérifiez que ``flue_gas_temperature_C`` est
  bien la température au carneau.
* **Une composition qui ne somme pas à 1** donne un avertissement, au-delà
  de 1 % d'écart : le résultat est faux, corrigez la somme.
* **Un O₂ négatif, ou au-dessus de celui de l'air**, est refusé.
* **O2_measured est une fraction**, pas un pourcentage : 3,5 % s'écrit
  ``0.035``.
* **Le point de rosée et le condensat** reposent sur une formule de pression
  de vapeur saturante écrite dans ``FlueGasPort.condensation_heat`` ; la
  chaleur latente au-dessous de 57 °C est une estimation, pas une mesure.

Méthodes FlueGasPort
---------------------

.. list-table::
   :header-rows: 1

   * - Méthode
     - Description
     - Retour
   * - ``set_composition(dict)``
     - Définir la composition volumique
     -
   * - ``calculate_properties()``
     - Calcule h, Cp, rho, T_condensation
     -
   * - ``enthalpy_at(T_C)``
     - Enthalpie à T en kW/(Nm3/h)
     - float
   * - ``condensation_heat(T_C)``
     - Chaleur récupérable par condensation
     - (kW/(Nm3/h), kg/(Nm3/h))

.. _validation_ng_boiler_normes:

Validation chiffrée : pertes par rayonnement, EN 12953-11 et EN 12952-15
------------------------------------------------------------------------

**Résultat.** Validation **partielle** : la perte par rayonnement et convection
suit exactement la loi des deux normes. Le bilan complet n'est confronté à aucun
exemple publié : les deux normes n'en donnent pas.

**Sources** (relues) : NF EN 12953-11:2003, **éq. (8.5-4), p. 20** (tubes de
fumées, Q_RC = 0,0072 Q_E^0,6) ; NF EN 12952-15:2003, **éq. (8.3-42), p. 40**
(tubes d'eau, Q_RC = 0,0113 Q_N^0,7). Q en MW, C pour le fioul et le gaz naturel.

.. code-block:: python

    from ThermodynamicCycles.Combustion.NG_Boiler_Efficiency_EN1295X import NG_Boiler_Efficiency

    # Pertes par rayonnement et convection des normes :
    # NF EN 12953-11:2003 éq. (8.5-4) p. 20 (tubes de fumées) : Q_RC = 0,0072 Q_E^0,6
    # NF EN 12952-15:2003 éq. (8.3-42) p. 40 (tubes d'eau)   : Q_RC = 0,0113 Q_N^0,7
    # Q en MW ; C pour le fioul et le gaz naturel.
    gas = {'CH4': 0.9489, 'C2H6': 0.01235, 'C3H8': 0.00935, 'n-C4H10': 0.00614,
           'i-C5H12': 0.00162, 'n-C6H14': 0.00056, 'N2': 0.00839, 'CO2': 0.01269}
    NORME = {'fire_tube': (0.0072, 0.6), 'water_tube': (0.0113, 0.7)}

    for type_, (C, n) in NORME.items():
        for Q_MW in (2.0, 22.0):
            b = NG_Boiler_Efficiency(gas_composition=gas, ng_flow_Nm3h=2000,
                                     flue_gas_temperature_C=180, O2_measured=0.035,
                                     boiler_type=type_, design_useful_heat_kW=Q_MW * 1000)
            b.calculate()
            print(f"{type_}_{Q_MW:.0f}MW : Q_RC = {b.radiation_loss:.2f} kW "
                  f"(norme {C * Q_MW ** n * 1000:.2f})")

Sortie réelle :

.. code-block:: text

    fire_tube_2MW : Q_RC = 10.91 kW (norme 10.91)
    fire_tube_22MW : Q_RC = 46.00 kW (norme 46.00)
    water_tube_2MW : Q_RC = 18.36 kW (norme 18.36)
    water_tube_22MW : Q_RC = 98.35 kW (norme 98.35)

**Consigne.** Renseigner ``design_useful_heat_kW`` avec la puissance **nominale**
(tubes de fumées) ou **utile maximale** (tubes d'eau), pas la charge du moment :
la perte par rayonnement en dépend directement.

**Pourquoi c'est un écart déclaré.** Les normes définissent Q_E et Q_N
différemment ; la classe prend une seule entrée pour les deux.

.. admonition:: Validation : NF EN 12953-11 éq. 8.5-4 p. 20 et NF EN 12952-15 éq. 8.3-42 p. 40, relues
   :class: validation

   **Montage** : ``NG_Boiler_Efficiency``, chaudières de 2 et 22 MW, deux types.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié (loi de la norme)
        - Modèle
        - Écart
      * - fire_tube_22MW
        - 46,00 kW
        - 46.00
        - 0
      * - water_tube_22MW
        - 98,35 kW
        - 98.35
        - 0

   **Conclusion.** Pertes par rayonnement validées (détail :
   :ref:`validation_ng_boiler_normes`). Pertes par les fumées, imbrûlés et
   condensation : confrontées au seul classeur EN 1295X de 2019, pas à un exemple
   publié.

.. _chaudiere_scene:

La scène livrée : une chaudière GN de 5 MW, et son capteur
----------------------------------------------------------

**Où la trouver.** Menu **Fichier > Exemples > 4 - Composants et utilités >
Chaudiere**. Six nœuds : la chaudière (op 510), une source d'eau, deux capteurs,
une sortie et un afficheur multi-signaux. C'est la scène la plus courte du guide,
et celle qui publie le plus de grandeurs — **trente-cinq signaux**.

**Paramètres**, relevés dans le fichier livré :

.. list-table:: Paramètres de la scène
   :header-rows: 1
   :widths: 24 26 50

   * - Paramètre
     - Valeur
     - Sens
   * - ``qdesign``
     - **5 000 kW**
     - charge de dimensionnement
   * - ``to`` / ``tfg``
     - **180 °C** / **120 °C**
     - eau chaude 180 °C, fumées refroidies à 120 °C
   * - ``o2``
     - **3,5 %**
     - excès d'air (mesuré en sortie)
   * - ``choice_profile``
     - *Gaz naturel standard*
     - composition CH₄ 90 %, C₂H₆ 5 %, N₂ 3 %, CO₂ 2 %
   * - ``choice_boiler_type``
     - *water_tube*
     - tubes d'eau (EN 12952) et non tubes de fumées (EN 12953)
   * - ``tamb`` / ``rh``
     - 25 °C / 50 %
     - air comburant de référence
   * - Source (10)
     - ``f``
     - 0,2778 kg/s (= 1 m³/h d'eau)

**Paramètres et valeurs de la scène livrée** (relevé du 06/12/2026) :

.. note::

   Les rendements ci-dessous (**91,33 % PCI**) ne sont **pas** ceux du cas de
   référence du début de page (**92,09 %**) : le débit de gaz diffère (85,5 Nm³/h
   ici contre 2 000 Nm³/h là). Les deux sont justes, mais ils ne portent pas sur
   le même point de fonctionnement — c'est exactement le genre de confusion qu'un
   chiffre recopié d'une page à l'autre provoque.

.. code-block:: text

   État : converged, point fixe constaté (la passe reproduit les mêmes valeurs)

   Composition        CH4 90,000 % ; C2H6 5,000 % ; N2 3,000 % ; CO2 2,000 %
   eta_lhv = 91.33 %     eta_hhv = 81.74 %
   q_demand       = 770.22 kW      q_useful_lhv = 770.22 kW
   q_input_lhv    = 843.36 kW      q_input_hhv  = 935.41 kW
   LHV = 9.8600 kWh/Nm3            HHV = 10.9362 kWh/Nm3
   ng_used        = 85.533 Nm3/h   fg_flow      = 1055.22 kg/h
   fg_flow_dry    = 873.30 kg/h    air_fuel     = 11.312
   excess_air     = 18.09 %
   loss_fg        = 38.27 kW       loss_co      = 0.00 kW
   loss_rad       = 34.86 kW       cond_recovery = 0.00 kW
   loss_total_lhv = 73.13 kW       loss_total_hhv = 172.34 kW
   fg_cooling_sensible = 36.96 kW  fg_cooling_latent = 83.84 kW
   fg_cooling_total    = 120.80 kW t_cond = 57.16 °C
   eau 15,00 → 180,00 °C à 0,2778 kg/s

**Ce que ça apprend, en trois temps.**

1. **Le rendement est publié aux deux bases** : **91,33 % PCI** et **81,74 % PCS**.
   L'écart de **9,6 points** est la chaleur latente des fumées, qui n'est pas
   récupérée ici (``cond_recovery = 0``). C'est cette différence qui fait vendre
   une chaudière à condensation.
2. **Les pertes se lisent ligne à ligne** : 38,27 kW par les fumées sensibles,
   34,86 kW par le rayonnement, 0 par le CO. Le total **73,13 kW** referme le
   bilan : 843,36 − 770,22 = 73,14. La **dégradation annoncée** (91,33 %) n'est
   donc pas un chiffre posé, c'est 770,22 / 843,36.
3. **La condensation est chiffrée alors qu'elle n'a pas lieu** :
   ``fg_cooling_total = 120,80 kW`` dont **83,84 de latent**. La température de
   rosée est **57,16 °C**, et les fumées sortent à 120 °C : elles sont **au-dessus**,
   donc rien ne condense. C'est ce qui permet de dire *combien* rapporterait un
   économiseur — la page :doc:`../002-thermodynamic_cycles/ng_boiler_efficiency`
   reprend ce calcul.

.. admonition:: Ce que cette section ne prétend pas
   :class: note

   La scène **montre** une chaudière en fonctionnement. La validation porte sur
   les pertes par rayonnement des normes (:ref:`validation_ng_boiler_normes`) ;
   le reste du bilan, sur le seul classeur EN 1295X.
