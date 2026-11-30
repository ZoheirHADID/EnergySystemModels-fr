.. _composants_cta_capteur_air:

Capteur d'air — ``AirSensor``
==============================

La mesure d'un état d'air : température, humidité relative ou débit
volumique, dans l'unité demandée.


**Rôle.** Capteur **passif** (observateur) qui lit un ``AirPort`` sans modifier
son état et restitue une grandeur choisie parmi dix types de mesure. Utile pour
instrumenter n'importe quel point de la CTA.

**Connecteurs.** ``Inlet`` (``AirPort`` observé, non modifié). ``calculate()``
retourne ``self.value`` (la grandeur sélectionnée) et renseigne ``self.df``.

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

   5000.0 m³/h
