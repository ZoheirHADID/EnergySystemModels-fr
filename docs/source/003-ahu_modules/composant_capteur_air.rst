.. _composant_capteur_air:

Capteur d'air — ``AirSensor``
==============================

La mesure d'un état d'air : température, humidité relative ou débit
volumique, dans l'unité demandée.


**Rôle.** Capteur **passif** (observateur) qui lit un ``AirPort`` sans modifier
son état et restitue une grandeur choisie parmi onze types de mesure. Utile pour
instrumenter n'importe quel point de la CTA.

**Connecteurs.** ``Inlet`` (``AirPort`` observé, non modifié). ``calculate()``
retourne ``self.value`` (la grandeur sélectionnée) et renseigne ``self.df``.

.. figure:: ../images/scene_air_humide_melange_adiabatique_ashrae_2021_ex_4.svg
   :alt: Deux airs mélangés, un capteur de température sur l'air mélangé
   :align: center
   :width: 475px

   Dans l'interface, le capteur se branche en dérivation sur la sortie à mesurer ; il affiche ici la
   température du mélange, 19,63 °C. Scène livrée
   :doc:`../interface/scenes/air_humide_melange_adiabatique_ashrae_2021_ex_4`.

**Deux grandeurs sur un capteur.** ``measurement_type = "Température et humidité"`` met la température dans ``value``
et l'humidité relative (%) dans ``second_value``. L'afficheur les écrit sur deux lignes.

**Types de mesure** (attribut ``measurement_type``) : ``Température`` (°C),
``Humidité absolue`` (g/kg air sec), ``Humidité relative`` (%),
``Débit air humide`` (kg/s), ``Débit air humide kg/h`` (kg/h),
``Débit air sec`` (kg air sec/s), ``Débit volumique`` (m³/h),
``Débit normal`` (Nm³/h), ``Enthalpie`` (kJ/kg air sec), ``Pression`` (bar).

**Équations** (module ``AHU.Sensor.AirSensor``). Le port doit être complet
(``w``, ``h``, ``F``, ``P`` non nuls, sinon ``ValueError``). Masses volumiques
humide et normale :

.. math::

   \rho = \mathrm{Air\_rho\_hum}(T, RH, P)
   \qquad
   \rho_N = \mathrm{Air\_rho\_hum}(T_N, RH_N, P_N)

Débits dérivés :

.. math::

   \dot m_{dry} = \frac{F}{1 + w/1000}
   \qquad
   \dot V = \frac{F}{\rho}\,3600\ [\mathrm{m^3/h}]
   \qquad
   \dot V_N = \frac{F}{\rho_N}\,3600\ [\mathrm{Nm^3/h}]

Les autres mesures sont des recopies directes du port :
:math:`T`, :math:`w`, :math:`RH`, :math:`F` (kg/s et ×3600 en kg/h),
:math:`h`, :math:`P/10^5` (bar).

**Paramètres** (``__init__``) :

.. list-table::
   :header-rows: 1
   :widths: 30 40 15 15

   * - Attribut
     - Description
     - Unité
     - Défaut
   * - ``measurement_type``
     - Grandeur à restituer
     - —
     - ``"Température"``
   * - ``Timestamp``
     - Horodatage (reporté dans ``df``)
     - —
     - ``None``
   * - ``normal_temperature_degC``
     - Température des conditions normales
     - °C
     - ``0.0``
   * - ``normal_relative_humidity_percent``
     - Humidité relative des conditions normales
     - %
     - ``0.0``
   * - ``normal_pressure_Pa``
     - Pression des conditions normales
     - Pa
     - ``101325.0``

**Exemple.**

.. code-block:: python

   from AHU.Sensor.AirSensor import Object as AirSensor
   from AHU.FreshAir.FreshAir import Object as FreshAir

   air = FreshAir(); air.T = 20; air.RH = 50; air.F_m3h = 5000; air.calculate()

   capteur = AirSensor()
   capteur.Inlet = air.Outlet
   capteur.measurement_type = "Débit volumique"
   debit = capteur.calculate()
   print(debit, capteur.unit)   # m³/h

Sortie réelle :

.. code-block:: text

   5000.000000000001 m³/h

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 42 20 14

   * - Paramètre
     - Effet
     - Plage usuelle
     - Unité
   * - ``measurement_type``
     - Grandeur restituée (dix valeurs, voir la liste ci-dessus)
     - ``"Température"`` … ``"Pression"``
     - —
   * - ``normal_temperature_degC``, ``normal_pressure_Pa``…
     - Conditions **normales** du débit normal (Nm³/h) ; sans effet sur les
       autres mesures
     - 0 ; 0 ; 101 325
     - °C ; % ; Pa
   * - ``Inlet``
     - Port observé, **jamais modifié** : un capteur ne perturbe pas la CTA
     - port complet
     - ``AirPort``

Variante : plusieurs grandeurs sur le même état d'air
-----------------------------------------------------

Un capteur par grandeur, tous branchés sur le même port : c'est ainsi
qu'on instrumente une CTA sans la modifier (l'état d'air de ``FreshAir``
reste celui d'entrée).

.. code-block:: python

   # variante : six grandeurs mesurées sur le même état d'air
   from AHU.Sensor.AirSensor import Object as AirSensor
   from AHU.FreshAir.FreshAir import Object as FreshAir

   air = FreshAir(); air.T = 20; air.RH = 50; air.F_m3h = 5000; air.calculate()
   for grandeur in ("Température", "Humidité relative", "Débit volumique",
                    "Débit air sec", "Enthalpie", "Pression"):
       capteur = AirSensor()
       capteur.Inlet = air.Outlet
       capteur.measurement_type = grandeur
       valeur = capteur.calculate()
       print(f"{grandeur:22s} {valeur:.3f} {capteur.unit}")

Sortie réelle :

.. code-block:: text

   Température            20.000 °C
   Humidité relative      50.000 %
   Débit volumique        5000.000 m³/h
   Débit air sec          1.653 kg air sec/s
   Enthalpie              38.552 kJ/kg air sec
   Pression               1.013 bar

.. _validation_airsensor_ashrae_ex1:

Validation chiffrée : ASHRAE 2021, ch. 1, exemple 1 (état d'air)
----------------------------------------------------------------

**Résultat.** Enthalpie et humidité relative mesurées sur l'air de l'exemple
sont retrouvées (56,73 kJ/kg pour 56,7 ; 14,0 % pour 14). L'humidité absolue
est à −1,5 % de la lecture sur diagramme. Le volume massique est retrouvé
(0,8962 pour 0,896).

**Source** (relue) : *ASHRAE Handbook — Fundamentals*, 2021 SI, ch. 1,
**Example 1 p. 1.12** : air à 40 °C sec, 20 °C humide, 101,325 kPa ; lu sur le
diagramme : W = 6,5 g/kg, h = 56,7 kJ/kg, HR = 14 %, v = 0,896 m³/kg d'air
sec. Volume massique : éq. (28) p. 1.10,
v = 0,287 042 (t + 273,15)(1 + 1,607 858 W)/p.

.. code-block:: python

   from AHU.air_humide import air_humide as ah
   from AHU.FreshAir.FreshAir import Object as FreshAir
   from AHU.Sensor.AirSensor import Object as AirSensor

   # ASHRAE Fundamentals 2021 SI, ch. 1, Example 1 p. 1.12 : air à 40 °C sec,
   # 20 °C humide, 101,325 kPa. Publié (diagramme) : W = 6,5 g/kg, h = 56,7 kJ/kg,
   # HR = 14 %, v = 0,896 m³/kg d'air sec.
   air = FreshAir()
   air.T, air.RH = 40.0, ah.Air_RH(T_db=40, T_wb=20)   # état fixé par T sèche et T humide
   air.F_m3h = 3600                                    # 1 m³/s
   air.calculate()

   mesure = {}
   for grandeur in ("Humidité absolue", "Enthalpie", "Humidité relative",
                    "Débit volumique", "Débit air sec"):
       capteur = AirSensor()
       capteur.Inlet = air.Outlet
       capteur.measurement_type = grandeur
       mesure[grandeur] = capteur.calculate()

   print(f"W_g/kg    {mesure['Humidité absolue']:.2f}   (publié 6.5)")
   print(f"h_kJ/kg   {mesure['Enthalpie']:.2f}   (publié 56.7)")
   print(f"HR_%      {mesure['Humidité relative']:.1f}   (publié 14)")
   v = mesure["Débit volumique"] / 3600 / mesure["Débit air sec"]
   print(f"v_m3/kg   {v:.4f}   (publié 0.896)")

Sortie réelle :

.. code-block:: text

   W_g/kg    6.40   (publié 6.5)
   h_kJ/kg   56.73   (publié 56.7)
   HR_%      14.0   (publié 14)
   v_m3/kg   0.8962   (publié 0.896)

**Pourquoi W = 6,40 et non 6,5.** L'humidité absolue tirée de la température
humide suit l'éq. (35) d'ASHRAE (gaz parfaits), qui donne 6,40 g/kg ; le
diagramme se lit au demi-g/kg près. L'enthalpie publiée, 56,7 kJ/kg, est
cohérente avec 6,40 et non avec 6,5 (qui donnerait 57,0).

**Volume massique : défaut corrigé le 09/12/2026.** ``Air_rho_hum`` prenait
pour l'air sec R = 287,66 J/kg·K, sans source, et donnait 0,8982 m³/kg (+0,22 %).
Depuis la bibliothèque 52a74ab0, il prend les constantes de l'éq. (28) d'ASHRAE
(287,042 et 461,523 J/kg·K) et rend 0,8962. Toutes les conversions m³/h ↔ kg/s
(``FreshAir.F_m3h``, ``Débit volumique``, ``Débit normal``) en profitent.
L'ancien calcul reste disponible avec ``constantes_gaz="historique"``.

**Piège.** Le capteur lit le port sans rien recalculer : il rend la précision
du composant amont, pas plus.

.. admonition:: Validation : ASHRAE Fundamentals 2021 SI, ch. 1, Ex. 1 p. 1.12, relu
   :class: validation

   **Montage** : ``FreshAir`` à 40 °C (HR tirée de la température humide de
   20 °C), cinq ``AirSensor`` branchés sur son ``Outlet``.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - h_kJ/kg
        - 56,7
        - 56.73
        - +0,03
      * - HR_%
        - 14
        - 14.0
        - 0
      * - W_g/kg
        - 6,5
        - 6.40
        - −1,5 % (lecture du diagramme)
      * - v_m3/kg
        - 0,896
        - 0.8962
        - +0,02 %

   **Conclusion.** Enthalpie, humidité relative et volume massique validés
   (détail :
   :ref:`validation_airsensor_ashrae_ex1`).
