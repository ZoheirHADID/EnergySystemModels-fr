.. _fuites-air-comprime:

Fuites d'air comprimé : orifice et essai de fuites
==================================================

Vous connaissez le diamètre d'un trou, ou le débit de fuite mesuré ? ``ThermodynamicCycles.Compressor.CompressedAirLeak`` rend
le débit perdu, la puissance électrique que le compresseur dépense pour le recomprimer, puis le volume et l'énergie perdus par an.
Vous n'avez qu'un essai sur le réseau, sans consommateur en service ? ``CompressedAirLeakTest`` rend la part de fuites et
l'énergie perdue.

.. math::

   \dot m = n \, C_d \, \frac{\pi d^2}{4} \, G(P, T, P_{amb}), \qquad
   W = \dot m \, \frac{n_e \, \gamma}{\gamma - 1} \, r \, T_1
   \left[ \left( \frac{P_{ref}}{P_{amb}} \right)^{\frac{\gamma - 1}{n_e \gamma}} - 1 \right]
   \frac{1}{\eta_{is} \, \eta_{mot}}

- ``G`` : débit massique surfacique d'une détente isentropique en gaz réel, critique ou non (CoolProp) ;
- *n*\ :sub:`e` : nombre d'étages (``stages``), refroidis à la température d'aspiration *T*\ :sub:`1` ;
- le débit « air libre » est ramené à la pression atmosphérique et à la température d'aspiration.

Premier calcul : un trou de 6,4 mm
----------------------------------

.. code-block:: python

    from ThermodynamicCycles.Compressor import CompressedAirLeak

    # Saidur et al. (2010), Table 6 : orifice de 0,64 cm, 689,5 kPa effectifs, marche continue
    fuite = CompressedAirLeak.Object()
    fuite.P_line = 689.5e3 + 101325     # Pa absolus
    fuite.d_hole = 0.0064               # m
    fuite.Cd = 0.634                    # arête vive
    fuite.eta_is = 0.80                 # compresseur
    fuite.eta_motor = 0.90
    fuite.calculate()
    print(f"Débit de fuite : {fuite.leak_mass_flow:.4f} kg/s, soit {fuite.leak_free_air:.1f} m³/h d'air libre")
    print(f"Écoulement critique : {fuite.choked}")
    print(f"Puissance électrique perdue : {fuite.power / 1000:.2f} kW")
    print(f"Par an : {fuite.volume_year:.0f} m³, {fuite.energy_year:.0f} kWh")

Sortie réelle :

.. code-block:: text

   Débit de fuite : 0.0382 kg/s, soit 114.2 m³/h d'air libre
   Écoulement critique : oui
   Puissance électrique perdue : 12.50 kW
   Par an : 1000215 m³, 109467 kWh

L'article publie 991 500 m³/an. Les rendements sont des valeurs d'exemple : l'article ne chiffre pas la puissance.

Le coefficient de débit n'a pas de défaut : 0,6 à 0,65 pour une arête vive, jusqu'à 1 pour un orifice arrondi. Sans lui, le
calcul est refusé (« Coefficient de débit (Cd) : valeur à renseigner »).

Partir d'un débit mesuré
------------------------

Donnez ``Q_measured`` en m³/h d'air libre : il remplace le diamètre et le coefficient de débit.

.. code-block:: python

    # L. Wang (2009), Example 5.2 : 290,38 m³/h de fuites mesurés, réseau à 800 kPa absolus
    mesure = CompressedAirLeak.Object()
    mesure.Q_measured = 290.38          # m³/h d'air libre : remplace l'orifice
    mesure.P_line = 800e3
    mesure.P_amb = 101.3e3
    mesure.T_suction_degC = 32.0
    mesure.eta_is = 0.82
    mesure.eta_motor = 0.90
    mesure.hours = 7200
    mesure.calculate()
    print(f"Puissance électrique perdue : {mesure.power / 1000:.1f} kW")
    print(f"Énergie perdue : {mesure.energy_year:.0f} kWh/an")

Sortie réelle :

.. code-block:: text

   Puissance électrique perdue : 31.2 kW
   Énergie perdue : 224790 kWh/an

Le livre publie 31,2 kW.

Variante : le même trou de 6,4 mm, compresseur à un puis deux étages.

.. code-block:: python

    # variante : la même fuite, compresseur à un puis deux étages
    for etages in (1, 2):
        fuite.stages = etages
        fuite.calculate()
        print(f"{etages} étage(s) : {fuite.power / 1000:.2f} kW, {fuite.energy_year:.0f} kWh/an")

Sortie réelle :

.. code-block:: text

   1 étage(s) : 12.50 kW, 109467 kWh/an
   2 étage(s) : 10.67 kW, 93460 kWh/an

La fuite est la même ; le refroidissement entre étages réduit le travail de recompression.

La fuite sur une conduite
-------------------------

Raccordée, la classe lit le fluide, la pression et l'enthalpie sur ``Inlet`` et rend sur ``Outlet`` le débit restant.
``P_line`` et ``T_line_degC`` ne servent que sans raccord.

.. code-block:: python

    from ThermodynamicCycles.FluidPort.FluidPort import FluidPort
    from CoolProp.CoolProp import PropsSI

    # la fuite raccordée à un réseau : 0,5 kg/s d'air à 8 bar absolus et 20 °C
    ligne = CompressedAirLeak.Object()
    ligne.Inlet = FluidPort(fluid='Air', h=PropsSI('H', 'P', 8e5, 'T', 293.15, 'Air'), F=0.5)
    ligne.Inlet.P = 8e5
    ligne.d_hole, ligne.Cd, ligne.eta_is, ligne.eta_motor = 5e-3, 0.65, 0.80, 0.90
    ligne.calculate()
    print(f"Fuite : {ligne.leak_mass_flow:.4f} kg/s ; air utile en sortie : {ligne.Outlet.F:.4f} kg/s à {ligne.Outlet.P / 1e5:.1f} bar")

Sortie réelle :

.. code-block:: text

   Fuite : 0.0242 kg/s ; air utile en sortie : 0.4758 kg/s à 8.0 bar

Une fuite supérieure au débit du réseau est refusée.

Essai de fuites : marche et arrêt
---------------------------------

Tous les consommateurs sont fermés. Un compresseur tout ou rien ne tourne que pour alimenter les fuites : la part de fuites
est son temps de marche divisé par la durée de l'essai.

.. code-block:: python

    from ThermodynamicCycles.Compressor import CompressedAirLeakTest

    # BREF ENE (2009), p. 223 : compresseur de 50 kW, 3000 h/an, en marche 2 min sur 10 sans consommateur
    essai = CompressedAirLeakTest.Object()
    essai.method = 'marche_arret'
    essai.t_on = 120                    # s
    essai.t_off = 480                   # s
    essai.Q_compressor = 500.0          # m³/h d'air libre, valeur d'exemple
    essai.P_electric = 50e3             # W
    essai.hours = 3000
    essai.calculate()
    print(f"Fuites : {essai.leak_fraction:.0%} du débit, soit {essai.leak_free_air:.0f} m³/h")
    print(f"Énergie perdue : {essai.energy_year:.0f} kWh/an")

Sortie réelle :

.. code-block:: text

   Fuites : 20% du débit, soit 100 m³/h
   Énergie perdue : 30000 kWh/an

Le document publie 30 000 kWh/an. Le débit du compresseur (500 m³/h) est une valeur d'exemple : sans lui, la part et l'énergie
sont calculées, pas le débit de fuite.

Essai de fuites : chute de pression
-----------------------------------

Compresseur arrêté, le réseau de volume ``V`` passe de *P*\ :sub:`1` à *P*\ :sub:`2` en un temps ``t`` :

.. math::

   Q = 1{,}25 \, \frac{V \, (P_1 - P_2)}{P_{amb} \, t}

.. code-block:: python

    # valeurs d'exemple : réseau de 10 m³, compresseur arrêté, 8 -> 4,5 bar absolus en 30 min
    chute = CompressedAirLeakTest.Object()
    chute.method = 'chute_pression'
    chute.V_system = 10.0               # m³
    chute.P1 = 8.0e5                    # Pa absolus
    chute.P2 = 4.5e5
    chute.t_drop = 1800                 # s
    chute.Q_compressor = 500.0
    chute.P_electric = 50e3
    chute.hours = 3000
    chute.calculate()
    print(f"Débit de fuite : {chute.leak_free_air:.0f} m³/h d'air libre")
    print(f"Fuites : {chute.leak_fraction:.0%} du débit, {chute.energy_year:.0f} kWh/an")

Sortie réelle :

.. code-block:: text

   Débit de fuite : 86 m³/h d'air libre
   Fuites : 17% du débit, 25907 kWh/an

Le facteur 1,25 (``pressure_factor``) ramène à la pression de service le débit moyen de la chute : la fuite baisse avec la
pression. Arrêtez l'essai vers la moitié de la pression de départ. Hors de 0,4 à 0,95 fois *P*\ :sub:`1` en pression effective,
le calcul est refusé.

Paramètres à personnaliser
--------------------------

``CompressedAirLeak`` :

.. list-table::
   :header-rows: 1
   :widths: 24 10 14 52

   * - Attribut
     - Unité
     - Défaut
     - Rôle
   * - ``P_line``
     - Pa
     - 800 000
     - Pression absolue du réseau, sans raccord
   * - ``T_line_degC``
     - °C
     - 20
     - Température du réseau, sans raccord
   * - ``d_hole``
     - m
     - vide
     - Diamètre d'un orifice
   * - ``n_holes``
     - —
     - 1
     - Nombre d'orifices
   * - ``Cd``
     - —
     - vide
     - Coefficient de débit ; à donner
   * - ``Q_measured``
     - m³/h
     - vide
     - Débit de fuite mesuré, air libre ; remplace l'orifice
   * - ``P_amb``
     - Pa
     - 101 325
     - Pression atmosphérique
   * - ``T_suction_degC``
     - °C
     - 20
     - Température d'aspiration du compresseur
   * - ``P_discharge``
     - Pa
     - vide
     - Pression absolue de refoulement ; vide = celle du réseau
   * - ``stages``
     - —
     - 1
     - Nombre d'étages de compression
   * - ``eta_is``, ``eta_motor``
     - —
     - vide
     - Rendement isentropique du compresseur, rendement du moteur ; à donner
   * - ``hours``
     - h
     - 8 760
     - Durée annuelle sous pression, et non durée de production

Résultats : ``leak_mass_flow`` (kg/s), ``leak_free_air`` (m³/h), ``choked`` (oui ou non), ``power`` (W), ``volume_year`` (m³),
``energy_year`` (kWh).

``CompressedAirLeakTest`` :

.. list-table::
   :header-rows: 1
   :widths: 24 10 14 52

   * - Attribut
     - Unité
     - Défaut
     - Rôle
   * - ``method``
     - —
     - ``marche_arret``
     - Essai : ``marche_arret`` ou ``chute_pression``
   * - ``t_on``, ``t_off``
     - s
     - vide
     - Durées totales en marche et à l'arrêt (marche et arrêt)
   * - ``Q_compressor``
     - m³/h
     - vide
     - Débit du compresseur, air libre
   * - ``V_system``
     - m³
     - vide
     - Volume du réseau et des réservoirs (chute de pression)
   * - ``P1``, ``P2``
     - Pa
     - vide
     - Pressions absolues initiale et finale (chute de pression)
   * - ``t_drop``
     - s
     - vide
     - Durée de la chute
   * - ``pressure_factor``
     - —
     - 1,25
     - Facteur de retour à la pression de service
   * - ``P_amb``
     - Pa
     - 101 325
     - Pression atmosphérique
   * - ``P_electric``
     - W
     - vide
     - Puissance électrique du compresseur en charge
   * - ``hours``
     - h
     - 8 760
     - Durée annuelle sous pression

Résultats : ``leak_fraction``, ``leak_free_air`` (m³/h), ``energy_year`` (kWh).

Limites
-------

- **Air sec.** L'humidité n'est pas comptée.
- **Pas de coefficient de débit par défaut.** Il fixe le résultat : donnez celui de l'orifice réel.
- **Durée.** ``hours`` est la durée sous pression : un réseau laissé sous pression la nuit fuit la nuit.
- **Essai par chute de pression** : température du réseau constante, débit d'air libre à la température du réseau.
- **Énergie de l'essai** : part de fuites × ``P_electric`` × ``hours``.

Dans PyqtSimulator et sur le site
---------------------------------

- Nœud « Fuite d'air comprimé » (487) : une entrée et une sortie de fluide ; l'entrée est facultative (sans raccord, le nœud
  calcule avec ``P_line`` et ``T_line_degC``).
- Nœud « Essai de fuites d'air comprimé » (488) : autonome, ni entrée ni sortie.

Scène « Air comprime - fuites et essai de fuites (Saidur 2010, Wang 2009, BREF 2009) », dans
**Exemples > 7 - Air comprimé et vide** : le trou de 6,4 mm sur un réseau à 7,9 bar, les fuites mesurées de Wang et l'essai du
BREF.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 46 20 20 14

   * - Cas
     - Publié
     - Calculé
     - Écart
   * - Saidur 2010, Table 6, p. 1142, orifice de 0,16 cm
     - 62 890 m³/an
     - 62 513 m³/an
     - −0,6 %
   * - Saidur 2010, Table 6, orifice de 0,32 cm
     - 249 290 m³/an
     - 250 054 m³/an
     - +0,3 %
   * - Saidur 2010, Table 6, orifice de 0,64 cm
     - 991 500 m³/an
     - 1 000 215 m³/an
     - +0,9 %
   * - Saidur 2010, Table 6, orifice de 0,96 cm
     - 2 237 960 m³/an
     - 2 250 483 m³/an
     - +0,6 %
   * - Wang 2009, Example 5.2, p. 111 et 112, puissance (débit publié imposé)
     - 31,2 kW
     - 31,2 kW
     - nul
   * - Thumann et Mehta 2001, Example 15.8, puissance (débit publié imposé)
     - 2,42 hp
     - 2,42 hp
     - nul
   * - BREF ENE 2009, p. 223, essai marche et arrêt
     - 30 000 kWh/an
     - 30 000 kWh/an
     - nul

Le coefficient de débit de Saidur n'est pas publié : 0,634 est déduit de la première ligne de la table, puis gardé pour les
quatre. Conditions : 689,5 kPa effectifs, arête vive, marche continue, 20 °C.

La chute de pression n'a aucun exemple chiffré publié : Saidur (éq. 6 et 7) et le BREF donnent la même équation, sans cas.
Vérification indépendante du test : un réservoir isotherme de 10 m³ vidé de 8 à 4,5 bar absolus par un col sonique de surface
connue. La formule rend 95 % du débit réel à *P*\ :sub:`1` ; sans le facteur 1,25, 76 %.

- **R. Saidur, N. Rahim, M. Hasanuzzaman**, « A review on compressed-air energy use and energy savings », *Renewable and
  Sustainable Energy Reviews* 14(4), 2010, p. 1135 à 1153, Table 6 et éq. 6 et 7, p. 1142.
- **L. Wang**, *Energy Efficiency and Management in Food Processing Facilities*, CRC Press, 2009, ch. 5, éq. 5.2 et 5.3,
  Example 5.2, p. 111 et 112.
- **A. Thumann, D. P. Mehta**, *Handbook of Energy Engineering*, 5e éd., Fairmont Press, 2001, ch. 15, Example 15.8.
- **Commission européenne**, *Reference Document on Best Available Techniques for Energy Efficiency* (BREF ENE), 2009,
  § 3.7.6, p. 222 et 223.
- Tests : ``test/Reference/test_vb144_compressed_air_leaks.py``.

.. warning::

   Deux débits d'orifice publiés ne sont pas retrouvés, et l'écart vient des sources.

   - Wang, Example 5.2 (5 trous de 5 mm, 800 kPa absolus) : 290,38 m³/h publiés, 459 m³/h calculés avec ``Cd`` = 0,8. La
     constante 7,3587 de son éq. 5.2 contient deux fois le rapport de masse volumique au col.
   - Thumann et Mehta, Example 15.8 (trou de 1/16 pouce, C = 0,6) : 8,66 cfm publiés, 5,0 cfm calculés. Leur formule omet le
     rapport de masse volumique ; elle équivaut à ``Cd`` = 1,04.

   Les puissances de ces deux exemples sont retrouvées quand on impose le débit publié.

Voir aussi
----------

- :doc:`centrale_air_comprime` : bilan de la centrale (air libre, condensats, chaleur récupérable) ;
- :doc:`compressor` : la compression elle-même ;
- :doc:`melangeur_flash_stockage` : réservoir d'air comprimé et purge ;
- :doc:`../010-achat-energie/rentabilite_actions` : VAN et TRI de la réparation.
