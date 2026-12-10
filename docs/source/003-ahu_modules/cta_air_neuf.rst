.. _cta_air_neuf:

CTA d'air neuf
==============

Utilisation
-----------

.. image:: ../images/schema_cta_air_neuf.svg
   :alt: CTA d'air neuf : FreshAir, HeatingCoil et Humidifier reliés par Air_connect
   :width: 100%
   :align: center

.. code-block:: python

    from AHU import FreshAir, HeatingCoil
    from AHU.Humidification import Humidifier
    from AHU.Connect import Air_connect
    from AHU.air_humide import PsychrometricChart

    # Air neuf
    AN = FreshAir.Object()
    AN.F_m3h = 3000
    AN.T = 5
    AN.RH = 80
    AN.calculate()

    # Batterie de chauffage
    BC = HeatingCoil.Object()
    BC.To_target = 20
    Air_connect(BC.Inlet, AN.Outlet)
    BC.calculate()

    # Humidificateur
    HMD = Humidifier.Object()
    HMD.wo_target = 8
    Air_connect(HMD.Inlet, BC.Outlet)
    HMD.HumidType = "vapeur"
    HMD.calculate()

    print(BC.df.to_string())
    print(HMD.df.to_string())

    # Diagramme psychrométrique
    chart = PsychrometricChart.Object(figsize=(12, 4))
    chart.set_title('CTA batterie chaude & Humidificateur vapeur')
    
    custom_points = [
        {'h': BC.Inlet.h, 'w': BC.Inlet.w},
        {'h': BC.Outlet.h, 'w': BC.Outlet.w},
        {'h': HMD.Outlet.h, 'w': HMD.Outlet.w}
    ]
    chart.add_points(custom_points)
    chart.show(draw_arrows=True)

**Diagramme psychrométrique** :

.. image:: ../images/003_cta_air_neuf_psychrometrique.svg
   :alt: Diagramme psychrométrique
   :width: 100%
   :align: center

**Sortie réelle** (``print(BC.df)`` puis ``print(HMD.df)``) :

.. code-block:: text

                         HeatingCoil
    ID                         2.000
    Outlet.T (C)              20.000
    Outlet.RH (%)             29.800
    Outlet.F (kg/s)            1.055
    Outlet.F_dry (kg/s)        1.050
    Outlet.P (Pa)         101325.000
    Outlet.P/10^5 (bar)        1.000
    Outlet.h (kJ/kg)          31.100
    Outlet.w (g/kgdry)         4.314
    Outlet.Pv_sat (Pa)      2338.800
    Q_th (kW)                 16.000
                        Humidifier
    ID                        None
    Outlet.T (C)              20.5
    Outlet.RH (%)             53.3
    Outlet.F (kg/s)          1.059
    Outlet.F_dry (kg/s)       1.05
    Outlet.P (Pa)           101325
    Outlet.P/10^5 (bar)        1.0
    Outlet.h (kJ/kg)          40.9
    Outlet.w (g/kgdry)           8
    Outlet.Pv_sat (Pa)      2412.2
    HumidType               vapeur
    F_water (kg/s)        0.003871
    Q_th (kW)               10.358

Lecture : pour réchauffer 3 000 m³/h d'air de 5 °C à 20 °C il faut **16,0 kW** ;
pour amener ensuite l'air à 8 g/kg il faut injecter **0,0039 kg/s de vapeur**
(≈ 14 kg/h), soit une dérive de température de seulement 0,5 K.

**Lecture de ``Q_th (kW)``.** La vapeur apporte aussi de l'énergie :
10,3 kW (1,050 kg/s × (40,9 − 31,1) kJ/kg), dans la même unité que la
batterie. Avant la version 516db3e3 de la bibliothèque, le tableau de
l'humidificateur affichait cette ligne divisée par 1000 (0.01).

Paramètres possibles
--------------------

**FreshAir (Air neuf)** :

- ``F_m3h`` : Débit volumique [m³/h]
- ``T`` : Température [°C]
- ``RH`` : Humidité relative [%]
- ``Inlet.P`` : Pression atmosphérique [Pa] (défaut : 101325). Le champ ``P`` est ignoré : voir
  :ref:`cta_air_neuf_altitude`.

**HeatingCoil (Batterie de chauffage)** :

- ``To_target`` : Température de sortie cible [°C]
- ``Inlet`` : Connecté via ``Air_connect()``
- Calcule automatiquement ``Q_th`` (puissance thermique) [kW]

**Humidifier** :

- ``wo_target`` : Humidité absolue de sortie cible [g/kg_air_sec]
- ``HumidType`` : Type d'humidification
  
  - ``"adiabatique"`` (défaut) : Humidification par évaporation d'eau
  - ``"vapeur"`` : Injection de vapeur

- ``Inlet`` : Connecté via ``Air_connect()``
- Calcule automatiquement ``F_water`` (débit d'eau) [kg/s] et ``Q_th`` [kW]

**PsychrometricChart** :

- ``figsize`` : Dimensions du graphique (largeur, hauteur)
- ``set_title()`` : Définir le titre du diagramme
- ``add_points()`` : Liste de points avec coordonnées ``{'h': enthalpie, 'w': humidité}``
- ``show(draw_arrows=True)`` : Afficher avec flèches de transformation

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 18 24 20 38

   * - Paramètre
     - Où
     - Plage essayée
     - Effet
   * - ``F_m3h``
     - ``FreshAir``
     - 500 à 20 000 m³/h
     - Proportionnel : puissance de chauffe et débit de vapeur suivent le débit.
   * - ``T`` / ``RH``
     - ``FreshAir``
     - −10 à 35 °C, 0 à 100 %
     - Fixent l'état de l'air à traiter ; plus l'air est froid, plus la chauffe est forte.
   * - ``To_target``
     - ``HeatingCoil``
     - 15 à 35 °C
     - Consigne de la batterie ; si l'air entre déjà plus chaud, ``Q_th = 0``.
   * - ``wo_target``
     - ``Humidifier``
     - 5 à 12 g/kg
     - Humidité absolue de sortie ; **refusée** si elle dépasse la saturation.
   * - ``HumidType``
     - ``Humidifier``
     - ``"vapeur"`` ou ``"adiabatique"``
     - Vapeur : la température monte à peine. Adiabatique : l'air se **refroidit**.

Variante : humidification adiabatique et air d'été
--------------------------------------------------

Même chaîne, mais avec un air plus chaud (12 °C) et une humidification
adiabatique (évaporation d'eau, enthalpie constante) :

.. code-block:: python

    # variante : air neuf 12 °C / 60 %, consigne 22 °C, humidification adiabatique à 9 g/kg
    AN2 = FreshAir.Object()
    AN2.F_m3h, AN2.T, AN2.RH = 3000, 12, 60
    AN2.calculate()

    BC2 = HeatingCoil.Object()
    BC2.To_target = 22
    Air_connect(BC2.Inlet, AN2.Outlet)
    BC2.calculate()

    HMD2 = Humidifier.Object()
    HMD2.wo_target = 9
    HMD2.HumidType = "adiabatique"
    Air_connect(HMD2.Inlet, BC2.Outlet)
    HMD2.calculate()
    print(BC2.df.loc["Q_th (kW)"].iloc[0], HMD2.df.loc["Outlet.T (C)"].iloc[0])

.. code-block:: text

    10.4 12.6

La batterie fournit **10,4 kW** ; l'humidificateur adiabatique ramène l'air à
**12,6 °C** (contre 22 °C en entrée) avec ``Q_th = 0`` : l'eau s'évapore aux
dépens de la chaleur sensible de l'air. L'humidité relative en sortie est de
**99,2 %** : l'air est presque saturé, ce qui est la limite physique de
l'humidification adiabatique à 9 g/kg.

Piège : une consigne inatteignable est refusée
----------------------------------------------

Demander 8 g/kg à un air resté trop froid (la batterie réglée à 2 °C au lieu de
20 °C) lève une ``ValueError`` qui nomme la cause : la sortie serait à
**HR = 141 %**, au-delà de la saturation. Remède : relever ``To_target`` ou
baisser ``wo_target``.

.. code-block:: text

    ValueError: Humidifier (vapeur) : wo_target = 8 g/kg n'est pas atteignable depuis
    l'air d'entrée (w = 4.314 g/kg, h = 15.86 kJ/kg) : la sortie serait à HR = 141.2 %
    (T = 5.62 °C), au-delà de la saturation. Réduisez wo_target ou réchauffez l'air en amont.

Deux autres pièges, mesurés : une consigne ``wo_target`` **inférieure** à
l'humidité de l'air entrant n'humidifie rien (``F_water = 0``, l'air traverse
inchangé) ; et ``RH`` n'est **pas contrôlé** à l'entrée (120 % est accepté
sans erreur) — restez entre 0 et 100.

.. _cta_air_neuf_altitude:

Piège : en altitude, réglez ``Inlet.P`` et non ``P``
----------------------------------------------------

.. code-block:: python

    # à la suite : la même CTA à 1 500 m d'altitude (84 556 Pa)
    def cta(reglage):
        air = FreshAir.Object()
        air.F_m3h, air.T, air.RH = 3000, 5, 80
        reglage(air)
        air.calculate()
        batterie = HeatingCoil.Object()
        batterie.To_target = 20
        Air_connect(batterie.Inlet, air.Outlet)
        batterie.calculate()
        vapeur = Humidifier.Object()
        vapeur.HumidType, vapeur.wo_target = "vapeur", 8
        Air_connect(vapeur.Inlet, batterie.Outlet)
        vapeur.calculate()
        return (f"air sec {batterie.Outlet.F_dry:.3f} kg/s   batterie {batterie.Q_th:.1f} kW   "
                f"vapeur {3600 * vapeur.F_water:.1f} kg/h")

    print("niveau de la mer  :", cta(lambda air: None))
    print("P = 84556         :", cta(lambda air: setattr(air, "P", 84556)))
    print("Inlet.P = 84556   :", cta(lambda air: setattr(air.Inlet, "P", 84556)))

Sortie réelle :

.. code-block:: text

    niveau de la mer  : air sec 1.050 kg/s   batterie 16.0 kW   vapeur 13.9 kg/h
    P = 84556         : air sec 1.050 kg/s   batterie 16.0 kW   vapeur 13.9 kg/h
    Inlet.P = 84556   : air sec 0.875 kg/s   batterie 13.3 kW   vapeur 8.9 kg/h

* **Le champ** ``P`` **est remplacé sans message** par la pression du port d'entrée. À 1 500 m, la batterie serait
  choisie 20 % trop grande et le générateur de vapeur 57 % trop grand.
* **Dans l'interface**, la pression du nœud « Air Supply » corrige bien le débit, mais ni l'humidité absolue ni
  l'enthalpie : le débit de vapeur reste faux en altitude.
* **La limite de saturation de l'humidificateur reste celle du niveau de la mer.** En altitude, il refuse certaines
  consignes qui seraient possibles.

Ces défauts sont signalés à la bibliothèque.

Explication du modèle
----------------------

Ce modèle simule une Centrale de Traitement d'Air (CTA) simple composée de trois éléments en série :

1. **Prise d'air neuf** : Introduction d'air extérieur avec conditions définies (T, RH, débit)
2. **Batterie de chauffage** : Réchauffage de l'air à température constante d'humidité absolue
3. **Humidificateur** : Ajout d'humidité par injection de vapeur ou évaporation adiabatique

Le module utilise les propriétés de l'air humide pour calculer :

- Les transformations sur le diagramme psychrométrique (h, w)
- Les puissances thermiques nécessaires
- Les débits de fluides (air sec, air humide, eau d'humidification)

La fonction ``Air_connect()`` permet de chaîner les composants en connectant la sortie d'un composant à l'entrée du suivant.

**Transformations psychrométriques** :

- **Chauffage** : Ligne horizontale (w constant) vers la droite (T augmente)
- **Humidification vapeur** : Ligne quasi-horizontale (T légèrement augmente)
- **Humidification adiabatique** : Ligne isoenthalpique (h constant)

Contrôle : un chauffage et une injection de vapeur publiés
----------------------------------------------------------

.. code-block:: python

    from AHU.air_humide import air_humide

    # 1. Chauffage : 150 m³/min d'air à 10 °C et 80 %, porté à 30 °C sous 1 bar
    air = FreshAir.Object()
    air.Inlet.P = 100000                                 # et non air.P : voir le piège ci-dessus
    air.F_m3h, air.T, air.RH = 150 * 60, 10, 80
    air.calculate()
    batterie = HeatingCoil.Object()
    batterie.To_target = 30
    Air_connect(batterie.Inlet, air.Outlet)
    batterie.calculate()
    print(f"chauffage   : air sec {60 * batterie.Outlet.F_dry:.1f} kg/min   w {batterie.Outlet.w:.2f} g/kg   "
          f"{60 * batterie.Q_th:.0f} kJ/min   HR {batterie.Outlet.RH:.1f} %")

    # 2. Vapeur : 52 kg/h à 110 °C dans 90 kg/min d'air sec à 22 °C, w = 2 g/kg
    air = FreshAir.Object()
    air.Inlet.P, air.T = 100000, 22
    air.RH = air_humide.Air_RH(Pv_sat=air_humide.Air_Pv_sat(22), w=2.0, P=100000)
    air.F = 90 / 60 * 1.002                              # débit humide, en kg/s
    air.calculate()
    vapeur = Humidifier.Object()
    vapeur.HumidType, vapeur.T_vap = "vapeur", 110
    vapeur.wo_target = air.Outlet.w + 1000 * (52 / 60) / 90
    Air_connect(vapeur.Inlet, air.Outlet)
    vapeur.calculate()
    print(f"vapeur      : air sec {60 * vapeur.Outlet.F_dry:.1f} kg/min   w {vapeur.Outlet.w:.2f} g/kg   "
          f"vapeur {3600 * vapeur.F_water:.1f} kg/h   h {vapeur.Outlet.h:.1f} kJ/kg   T {vapeur.Outlet.T:.1f} °C")

Sortie réelle :

.. code-block:: text

    chauffage   : air sec 182.7 kg/min   w 6.17 g/kg   3719 kJ/min   HR 23.1 %
    vapeur      : air sec 90.0 kg/min   w 11.63 g/kg   vapeur 52.0 kg/h   h 53.1 kJ/kg   T 23.4 °C

.. admonition:: Validation : Moran et al. 2003, exemples 10.2 et 10.4
   :class: validation

   **Source** : M. J. Moran, H. N. Shapiro, B. R. Munson, D. P. DeWitt, *Introduction to Thermal Systems Engineering*,
   Wiley, 2003, chapitre 10 : exemple 10.2 (chauffage de l'air humide) et exemple 10.4 (injection de vapeur).
   **Montage** : code ci-dessus, sous 1 bar. Pour la vapeur, l'humidité d'entrée de 2 g/kg est celle que Moran lit sur
   le diagramme.

   .. list-table::
      :header-rows: 1
      :widths: 46 18 18 18

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - Chauffage : air sec (kg/min)
        - 182,9
        - 182,7
        - −0,1 %
      * - Chauffage : humidité absolue (g/kg)
        - 6,16
        - 6,17
        - +0,2 %
      * - Chauffage : puissance (kJ/min)
        - 3 717
        - 3 719
        - +0,1 %
      * - Chauffage : humidité relative de sortie (%)
        - 23,1
        - 23,1
        - 0
      * - Vapeur : humidité absolue de sortie (g/kg)
        - 11,6
        - 11,63
        - +0,3 %
      * - Vapeur : température de sortie (°C)
        - 23,5 (diagramme), 24 (tables)
        - 23,4
        - −0,1 à −0,6 K

   **Ce que disent les chiffres.** Le chauffage est retrouvé à 0,2 % près. Pour la vapeur, l'écart de température est
   celui de la lecture : Moran donne deux valeurs selon qu'il lit le diagramme ou les tables.

   **Conclusion.** La batterie et l'humidificateur à vapeur sont contrôlés chacun sur un exemple, pas enchaînés dans un
   même exemple publié. L'humidification adiabatique n'est pas contrôlée ici. Autres contrôles :
   :ref:`air neuf <validation_freshair_ashrae_ex2>` et :ref:`vapeur <validation_humidifier_ashrae_ex5>`, sur ASHRAE.
