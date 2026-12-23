Air humide — fonctions psychrométriques
=======================================

Le module ``AHU.air_humide`` fournit les fonctions psychrométriques de l'air
humide, basées sur l'ASHRAE Handbook — Fundamentals (Hyland & Wexler, 1983).
Chaque fonction accepte plusieurs combinaisons d'entrées (``T_db``, ``RH``,
``w``, ``h``, ``T_wb``…) et renvoie une grandeur en unités SI usuelles.

Import
------

.. code-block:: python

   from AHU.air_humide import air_humide as ah

Un exemple par fonction
-----------------------

Toutes les fonctions sont ici évaluées sur le **même état d'air** :
``T_db = 25 °C``, ``RH = 50 %``, ``P = 101325 Pa``.

.. code-block:: python

   from AHU.air_humide import air_humide as ah

   print("Pv_sat [Pa]      ", round(ah.Air_Pv_sat(T_db=25), 2))
   w = ah.Air_w(RH=50, T_db=25)
   print("w [g/kg]         ", w)
   print("RH [%]           ", ah.Air_RH(w=w, T_db=25))
   h = ah.Air_h(T_db=25, w=w)
   print("h [kJ/kg]        ", h)
   print("T_db [°C]        ", ah.Air_T_db(w=w, h=h))
   print("T_wb [°C]        ", ah.Air_T_wb(T_db=25, RH=50))
   print("T_wb Stull [°C]  ", ah.Air_T_wb_ROLAND_STULL(25, 50))
   print("T_dp [°C]        ", ah.Air_T_dp(T_db=25, RH=50))
   print("xH2O [-]         ", ah.Air_xH2O(T_db=25, RH=50))
   print("rho_hum [kg/m3]  ", round(ah.Air_rho_hum(T_db=25, RH=50), 4))
   print("v_hum [m3/kg]    ", round(ah.Air_v_hum(T_db=25, RH=50), 4))
   print("rho_dry [kg/m3]  ", round(ah.Air_rho_dry(T_db=25, RH=50), 4))
   print("v_dry [m3/kg_as] ", round(ah.Air_v_dry(T_db=25, RH=50), 4))

Sortie réelle :

.. code-block:: text

   Pv_sat [Pa]       3169.22
   w [g/kg]          9.882
   RH [%]            50.0
   h [kJ/kg]         50.324
   T_db [°C]         25.0
   T_wb [°C]         17.89
   T_wb Stull [°C]   17.998
   T_dp [°C]         13.86
   xH2O [-]          0.0156
   rho_hum [kg/m3]   1.177
   v_hum [m3/kg]     0.8496
   rho_dry [kg/m3]   1.1654
   v_dry [m3/kg_as]  0.858

Les fonctions sont : ``Air_Pv_sat`` (pression de vapeur saturante),
``Air_w`` (humidité absolue), ``Air_RH``, ``Air_h`` (enthalpie),
``Air_T_db`` (reconstruite depuis deux grandeurs, ici ``w`` et ``h``),
``Air_T_wb`` (éq. 31 d'ASHRAE 2021) et sa variante Roland Stull (2011),
``Air_T_dp`` (rosée), ``Air_xH2O`` (fraction molaire), puis masses volumiques
et volumes spécifiques de l'air humide et de l'air sec.

.. note::

   L'enthalpie de cet état est **50,324 kJ/kg** : une ancienne version de cette
   page publiait 50,132, valeur qui ne correspond plus à la bibliothèque.

.. figure:: ../images/003_air_humide_psychrometrie.svg
   :alt: Diagramme psychrométrique tracé par AHU.air_humide, avec les points à niveau de la mer et à 1 500 m

   Le diagramme psychrométrique tracé par ``Air_w`` : humidité absolue ``w``
   contre température sèche ``T_db``, pour les humidités relatives 100 %, 50 %
   et 20 %. Le ronde rouge est l'état de l'exemple (25 °C, 50 %, niveau de la
   mer : 9,88 g/kg) ; le losange vert le même air à 1 500 m de pression
   (84 560 Pa : 11,88 g/kg) — à humidité relative égale, l'air plus bas en
   pression contient **20 % d'eau en plus** par kg d'air sec. Toutes les
   courbes viennent du modèle, aucune n'est relevée à la main.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 22 26 52

   * - Paramètre
     - Plage essayée
     - Effet
   * - ``T_db``
     - −20 à 60 °C
     - Température sèche ; la formule Hyland & Wexler est la plus précise dans cette plage.
   * - ``RH``
     - 0 à 100 %
     - Humidité relative ; à 50 % et 25 °C, ``w`` = 9,882 g/kg.
   * - ``P``
     - 84 560 à 101 325 Pa
     - Pression atmosphérique (altitude) ; plus elle baisse, plus ``w`` monte à ``RH`` égale.
   * - ``method``
     - ``"legacy_isenthalpic"``
     - Ancien calcul du bulbe humide (enthalpie constante), 17,82 °C au lieu de 17,89 °C ici.

Variante : le même air à 1 500 m d'altitude
-------------------------------------------

À 1 500 m la pression est d'environ 84 560 Pa. Même température, même humidité
relative :

.. code-block:: python

   # variante : P = 84 560 Pa (≈ 1 500 m) au lieu de 101 325 Pa
   P = 84560
   w_alt = ah.Air_w(RH=50, T_db=25, P=P)
   print("w [g/kg]       ", w_alt)
   print("h [kJ/kg]      ", ah.Air_h(T_db=25, w=w_alt))
   print("rho_hum [kg/m3]", round(ah.Air_rho_hum(T_db=25, RH=50, P=P), 4))
   print("T_wb [°C]      ", ah.Air_T_wb(T_db=25, RH=50, P=P))

Sortie réelle :

.. code-block:: text

   w [g/kg]        11.878
   h [kJ/kg]       55.409
   rho_hum [kg/m3] 0.9811
   T_wb [°C]       17.46

À 1 500 m l'air contient **20 % d'eau en plus** par kg d'air sec (11,9 contre
9,9 g/kg) et sa masse volumique tombe à 0,979 kg/m³ : un ventilateur à débit
volumique constant déplace moins de masse.

Pièges : entrées hors domaine non refusées
------------------------------------------

Les fonctions ne contrôlent pas leurs entrées. Mesuré sur ``Air_w`` :

* ``RH = 120`` renvoie ``24.255`` (pas d'erreur) ;
* ``RH = -5`` renvoie ``-0.971`` (humidité négative) ;
* ``T_db = 300`` renvoie ``None`` (hors du domaine de la formule).

Restez entre 0 et 100 % d'humidité relative et dans −100 à 200 °C, et testez
``None`` en sortie si la température peut sortir du domaine.

Les entrées sont interchangeables : par exemple ``Air_w`` accepte ``RH``,
``h`` ou ``T_wb`` en plus de ``T_db``, et ``Air_T_db`` reconstruit la
température à partir de deux grandeurs quelconques (ici ``w`` et ``h``).

.. note::

   ``T_sat(w_target)`` donne la température à laquelle l'air saturé contient ``w_target`` g/kg :
   10,7 °C pour 8 g/kg. C'est la température de surface à viser pour déshumidifier jusqu'à cette valeur.

Notes
-----

* **Unités** : températures en °C, pressions en Pa, humidité absolue ``w`` en
  g/kg d'air sec, enthalpie ``h`` en kJ/kg d'air sec, masse volumique en kg/m³,
  volume spécifique en m³/kg.
* **Pression** : par défaut ``P = 101325 Pa`` (niveau de la mer) ; ajuster le
  paramètre ``P`` pour une autre altitude.
* **Domaine de validité** : formule Hyland & Wexler de ``Pv_sat`` valable de
  −100 °C à 200 °C, plus précise entre −20 °C et 60 °C.
* **Bulbe humide** : ``Air_T_wb`` résout l'éq. (31) d'ASHRAE Fundamentals 2021
  (ch. 1 p. 1.10), définition de la température thermodynamique de bulbe
  humide ; ``Air_w`` / ``Air_RH`` depuis ``T_wb`` en sont la forme fermée
  (éq. 33, et 35 sous 0 °C). Écart à CoolProp ``HAPropsSI`` : 0,013 K au pire.
  L'ancien calcul à enthalpie constante, qui sous-estimait t* jusqu'à 0,2 K
  sur l'air chaud et sec, reste disponible : ``method='legacy_isenthalpic'``
  (``wet_bulb_method=`` pour ``Air_w`` et ``Air_RH``).
* **Références** : ASHRAE Handbook — Fundamentals (2013), ch. 1 Psychrometrics ;
  Hyland & Wexler (1983) ; Roland Stull (2011) pour la variante de ``T_wb``.

.. _air_humide_comprime:

Air humide sous pression — dans un ``FluidPort``
------------------------------------------------

Les fonctions ci-dessus traitent l'air **à pression atmosphérique**, avec les
équations ASHRAE et un port dédié (``AirPort``). Pour un **compresseur**, une
conduite d'air comprimé ou un ballon tampon sous 7 bar, il faut au contraire un
fluide que CoolProp sait calculer comme n'importe quel autre : c'est le rôle de
``ThermodynamicCycles.FluidPort.humid_air``.

L'air humide y est un **mélange CoolProp** azote / oxygène / argon / eau. Le
port reste un ``FluidPort`` ordinaire — compresseur, conduites et ballons le
calculent sans type de port nouveau. Les modèles de traitement d'air (``AHU``)
gardent leurs équations ASHRAE : deux fonctions font le pont.

Composition de l'air sec
~~~~~~~~~~~~~~~~~~~~~~~~

ASHRAE *Fundamentals* 2021, ch. 1 « Psychrometrics », p. 1.1 (Harrison 1965,
% volumiques) : azote 78,084 — oxygène 20,9476 — argon 0,934.

.. note::
   **Hypothèse déclarée** : les constituants mineurs (CO₂ ~0,04 %, néon…)
   sont reportés au prorata sur ces trois corps.

Fonctions
~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Fonction
     - Rôle
   * - ``humid_air_fluid(x_water)``
     - chaîne CoolProp du mélange, pour une fraction **molaire** d'eau
   * - ``set_humid_air(port, P, T, RH=…|W=…, F=…)``
     - prépare un ``FluidPort`` complet à (P, T) et humidité relative
       (ASHRAE/``HAPropsSI``) ou humidité absolue ; rend la chaîne de fluide
   * - ``W_from_fluid(fluid)`` / ``x_water_from_fluid(fluid)``
     - relisent l'humidité absolue (kg/kg air sec) et la fraction molaire
       depuis la chaîne CoolProp
   * - ``x_water_from_W(W)`` / ``W_from_x_water(x)``
     - conversions entre humidité absolue et fraction molaire
   * - ``condensate_PT(fluid, m_dot, P, T)``
     - **flash pression-température** : eau condensée (kg/s), fluide de la
       phase gazeuse restante et son débit

Exemple : condensation au refoulement d'un compresseur
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Cas d'Atlas Copco, *Compressed Air Manual*, § 5.4.1 « Condensation quantity
calculation », p. 118 : 445 l/s aspirés à 1 bar(a), 30 °C, 60 % HR, comprimés
à 8 bar(a) puis refroidis à +6 °C.

.. code-block:: python

    from CoolProp.HumidAirProp import HAPropsSI
    from ThermodynamicCycles.FluidPort import humid_air as HA
    from ThermodynamicCycles.FluidPort.FluidPort import FluidPort

    # air aspiré : 445 l/s à 1 bar, 30 °C, 60 % HR
    v = HAPropsSI("Vda", "T", 303.15, "P", 1e5, "R", 0.6)   # m³ / kg d'air sec
    W1 = HAPropsSI("W", "T", 303.15, "P", 1e5, "R", 0.6)
    m_tot = (0.445 / v) * (1.0 + W1)

    p = FluidPort()
    HA.set_humid_air(p, P=101325.0, T=303.15, RH=0.60, F=m_tot)

    # refroidissement à 6 °C sous 8 bar
    m_cond, fluid_gaz, m_gaz = HA.condensate_PT(p.fluid, m_tot, 8e5, 279.15)
    print("condensat = %.2f g/s = %.1f kg/h" % (m_cond * 1000, m_cond * 3600))

Sortie réelle :

.. code-block:: text

   condensat = 7.66 g/s = 27.6 kg/h

Validation
~~~~~~~~~~

* **Atlas Copco** (2015) § 5.4.1 p. 118 : condensat publié 7,6 g/s ≈ 27,4 kg/h,
  retrouvé à **0,8 %** en calcul massique.
* **Recoupement ASHRAE** (``HAPropsSI``, RP-1485) : humidité absolue reconstruite
  à 1e-9 ; hausse d'enthalpie à la compression (30 °C / 1 bar → 604,5 K /
  8 bar) à **0,03 %** — l'air **sec** de CoolProp s'en écarte de 1,4 %.

.. important::
   La validation Atlas Copco correspond à l'air d'aspiration à **1 bar** ;
   au-delà, la composition se conserve mais le mélange n'est plus dans le
   domaine recommandé pour un usage quantitatif fin.

.. warning::
   **Limite mesurée** : le flash pression-**enthalpie** diphasique de CoolProp
   se trompe de **0,77 K** (mesuré à 8 bar / 6 °C). Un ballon tampon doit donc
   calculer sa condensation **à température connue**
   (``condensate_PT``), pas par un flash enthalpique.

.. _validation_air_humide_ashrae_ex1:

Validation chiffrée : ASHRAE 2021, ch. 1, exemple 1
---------------------------------------------------

**Résultat.** Air à 40 °C sec et 20 °C humide : les fonctions retrouvent les
valeurs lues sur le diagramme psychrométrique à la précision de lecture, et
``Air_T_wb`` revient exactement à 20 °C.

**Source** (relue) : *ASHRAE Handbook — Fundamentals*, 2021 SI, ch. 1
« Psychrometrics », **Example 1 p. 1.12** (40 °C, 20 °C humide thermodynamique,
101,325 kPa ; lu sur le diagramme n° 1 : W = 6,5 g/kg, h = 56,7 kJ/kg,
t_d = 7 °C, φ = 14 %, v = 0,896 m³/kg air sec).

.. code-block:: python

   from AHU.air_humide import air_humide as ah

   # ASHRAE Fundamentals 2021 SI, ch. 1, Example 1 p. 1.12 : air à 40 °C sec,
   # 20 °C humide (thermodynamique), 101,325 kPa ; valeurs lues sur le diagramme n° 1.
   w = ah.Air_w(T_db=40, T_wb=20)
   RH = ah.Air_RH(w=w, T_db=40)
   print(f"w_g/kg   {w:.2f}   (lu 6.5)")
   print(f"h_kJ/kg  {ah.Air_h(T_db=40, w=w):.2f}   (lu 56.7)")
   print(f"T_dp_C   {ah.Air_T_dp(w=w):.2f}   (lu 7)")
   print(f"RH_%     {RH:.1f}   (lu 14)")
   print(f"v_m3/kg  {ah.Air_v_dry(T_db=40, w=w):.4f}   (lu 0.896, par kg d'air sec)")
   print(f"T_wb_C   {ah.Air_T_wb(T_db=40, w=w):.3f}   (retour : 20)")

Sortie réelle :

.. code-block:: text

   w_g/kg   6.40   (lu 6.5)
   h_kJ/kg  56.73   (lu 56.7)
   T_dp_C   7.44   (lu 7)
   RH_%     14.0   (lu 14)
   v_m3/kg  0.8962   (lu 0.896, par kg d'air sec)
   T_wb_C   20.000   (retour : 20)

**Pourquoi les écarts.** Le livre lit le diagramme (W à 0,1 g/kg près, t_d au
degré) ; le modèle calcule. L'humidité absolue 6,40 g/kg est sous la lecture
6,5 : c'est elle qui place la rosée à 7,44 °C au lieu de « 7 ».

**Piège.** ``v`` publié est le volume **par kg d'air sec** : comparez-le à
``Air_v_dry``, pas à ``Air_v_hum`` (par kg d'air humide).

Voir aussi
----------

* :doc:`cta_air_neuf` — centrale de traitement d'air neuf (classes ``FreshAir``,
  ``HeatingCoil``, ``Humidifier``…)
* :doc:`nomenclature` — symboles et unités
* :doc:`index` — index des modules AHU

.. admonition:: Validation : ASHRAE Fundamentals 2021 SI, ch. 1, Ex. 1 p. 1.12, relu
   :class: validation

   **Montage** : air à 40 °C sec, 20 °C humide, 101,325 kPa ; valeurs du livre
   lues sur le diagramme n° 1.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - w_g/kg
        - 6,5
        - 6.40
        - −0,10
      * - h_kJ/kg
        - 56,7
        - 56.73
        - +0,03
      * - RH_%
        - 14
        - 14.0
        - 0
      * - v_m3/kg
        - 0,896
        - 0.8962
        - +0,02 %

   **Conclusion.** Psychrométrie validée à la précision de lecture du
   diagramme (détail : :ref:`validation_air_humide_ashrae_ex1`). La température
   humide (éq. 31 p. 1.10) est aussi recoupée avec ``HAPropsSI`` : 0,013 K au
   pire.
