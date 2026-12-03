.. _composant_recuperateur_plaques:

Récupérateur à plaques — ``Heat_plate_exchanger``
==================================================

Un échangeur air/air à plaques : l'air extrait cède sa chaleur à l'air
neuf, sans transfert d'humidité ni de polluant.


.. figure:: ../images/schema_heatplateexchanger.svg
   :alt: Schéma du récupérateur à plaques, quatre ports
   :align: center
   :width: 100%

   Forme, ports et raccordement ; paramètres sous leur nom de code, avec leur valeur par défaut.

**Rôle.** Échangeur air/air à plaques (récupération **sensible**). L'air neuf
(flux 1) est préchauffé/rafraîchi par l'air extrait (flux 2) sans transfert
d'humidité côté air neuf ; la condensation éventuelle est traitée côté air
extrait.

**Connecteurs.** ``Inlet1`` / ``Outlet1`` (air neuf), ``Inlet2`` / ``Outlet2``
(air extrait). Tous des ``AirPort``.

**Équations** (module ``AHU.HeatRecovery.Heat_plate_exchanger``). Débit d'air
sec limitant :

.. math::

   \dot m_{dry,min} = \min(F_{dry,1},\,F_{dry,2})

*Régime hivernal* (``Inlet2.T ≥ Inlet1.T`` et ``Inlet1.T ≤ T_target``) — avec
plafonnement de l'efficacité pour ne pas dépasser la consigne ``T_target`` :

.. math::

   \eta_{cible} = 100\,\frac{F_{dry,1}\,(T_{target} - T_{1i})}
                              {\dot m_{dry,min}\,(T_{2i} - T_{1i})}
   \qquad \eta_T \leftarrow \max\!\big(\min(\eta_T, \eta_{cible}),\,0\big)

Température de sortie de l'air neuf (l'humidité absolue reste constante,
:math:`w_{1o} = w_{1i}`) :

.. math::

   T_{1o} = T_{1i} + \frac{\dot m_{dry,min}\,(\eta_T/100)\,(T_{2i} - T_{1i})}{F_{dry,1}}
   \qquad h_{1o} = \mathrm{Air\_h}(T_{1o}, w_{1i})

Chaleur récupérée et efficacité enthalpique :

.. math::

   \dot Q = (h_{1o} - h_{1i})\,F_{dry,1}
   \qquad
   \eta_h = 100\,\frac{F_{dry,1}\,(h_{1o} - h_{1i})}
                       {\dot m_{dry,min}\,(h_{2i} - h_{1i})}

Enthalpie de sortie de l'air extrait (bilan de chaleur) et gestion de la
condensation par comparaison des températures de rosée :

.. math::

   h_{2o} = h_{2i} - \frac{\dot Q}{F_{dry,2}}

.. math::

   T_{dp,dry} = \mathrm{Air\_T\_dp}(w_{2i}) \qquad
   T_{dp,wet} = \mathrm{Air\_T\_dp}(h_{2o})

Si :math:`T_{dp,wet} \le T_{dp,dry}` → condensation :
:math:`w_{2o} = \mathrm{Air\_w}(h_{2o}, RH{=}100)` ; sinon :math:`w_{2o} = w_{2i}`.

*Régime estival* (``Inlet2.T < Inlet1.T``) : l'air neuf est refroidi,
:math:`T_{1o} = T_{1i} - \dot m_{dry,min}\,(\eta_T/100)\,(T_{1i} - T_{2i})/F_{dry,1}`,
sans condensation modélisée (:math:`w_{2o} = w_{2i}`). Entre les deux
(``Inlet1.T > T_target``) : aucun échange. Les débits d'air sec sont conservés.

**Paramètres** (``__init__``) :

.. list-table::
   :header-rows: 1
   :widths: 25 45 15 15

   * - Attribut
     - Description
     - Unité
     - Défaut
   * - ``id``
     - Identifiant
     - —
     - ``2``
   * - ``T_efficiency``
     - Efficacité en température de l'échangeur
     - %
     - ``80``
   * - ``T_target``
     - Consigne de température de l'air neuf préchauffé (plafonne l'échange)
     - °C
     - ``16``
   * - ``h_efficiency``
     - Efficacité enthalpique (calculée)
     - %
     - ``None``
   * - ``T_efficiency_target``
     - Efficacité maxi admissible pour tenir ``T_target`` (calculée)
     - %
     - ``None``

**Exemple.**

.. code-block:: python

   from AHU.HeatRecovery.Heat_plate_exchanger import Object as PlateExchanger
   from AHU.FreshAir.FreshAir import Object as FreshAir

   neuf = FreshAir(); neuf.T = -5; neuf.RH = 80; neuf.F_m3h = 10000; neuf.calculate()
   extrait = FreshAir(); extrait.T = 22; extrait.RH = 50; extrait.F_m3h = 10000; extrait.calculate()

   hx = PlateExchanger()
   hx.T_efficiency = 75
   hx.Inlet1 = neuf.Outlet
   hx.Inlet2 = extrait.Outlet
   hx.calculate()
   print(hx.Outlet1.T, hx.heat_transfer, hx.h_efficiency)

Sortie réelle :

.. code-block:: text

   hiver
   condensation
   13.22 66.89734277373128 47.39700554449382

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 42 20 14

   * - Paramètre
     - Effet
     - Plage usuelle
     - Unité
   * - ``T_efficiency``
     - Efficacité de température demandée ; bornée par le plafond ci-dessous
     - 50 à 85
     - %
   * - ``T_target``
     - Plafond de soufflage : l'efficacité est bridée pour ne pas le dépasser
     - 14 à 20
     - °C
   * - débits des deux entrées
     - Le flux le plus faible limite l'échange (``F_dry_min``) : équilibrer
       les débits maximise la récupération
     - selon la CTA
     - m³/h

Variante : efficacité abaissée à 60 %
-------------------------------------

Moins d'efficacité, moins de récupération : l'air neuf sort à 9,57 degres C au
lieu de 16,6 degres C, l'air extrait à 8,84 degres C, et le transfert tombe à 53,5 W.
Le plafond ``T_target`` ne joue pas ici : l'efficacité demandée est déjà
plus faible que celle qu'il imposerait.

.. code-block:: python

   # variante : efficacité 60 % au lieu de 80 %, plafond de soufflage à 14 °C
   from AHU.HeatRecovery.Heat_plate_exchanger import Object as HeatPlate
   from AHU.FreshAir.FreshAir import Object as FreshAir

   neuf = FreshAir(); neuf.T = -5; neuf.RH = 80; neuf.F_m3h = 10000; neuf.calculate()
   extrait = FreshAir(); extrait.T = 22; extrait.RH = 50; extrait.F_m3h = 10000; extrait.calculate()

   plaque = HeatPlate()
   plaque.T_efficiency = 60
   plaque.T_target = 14
   plaque.Inlet1 = neuf.Outlet
   plaque.Inlet2 = extrait.Outlet
   plaque.calculate()
   print(round(plaque.Outlet1.T, 2), round(plaque.Outlet2.T, 2),
         round(plaque.T_efficiency, 2), round(plaque.heat_transfer, 3))

Sortie réelle :

.. code-block:: text

   hiver
   condensation
   9.57 8.84 60 53.519

.. admonition:: Validation : l'exemple publié
   :class: validation

   **Récupérateur à plaques** : efficacité ε et NUT de Kays & London, appliquée aux deux courants d'air.

   Vérifié par ``test/ThermodynamicCycles/HEX/test_eps_ntu_arrangements.py``.

   Source : **Kays & London, *Compact Heat Exchangers* 3e éd.** ; **Shah & Sekulic (2003)**, Table 3.3.

