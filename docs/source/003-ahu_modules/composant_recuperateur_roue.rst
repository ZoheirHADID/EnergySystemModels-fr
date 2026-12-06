.. _composant_recuperateur_roue:

Récupérateur à roue — ``Thermal_wheel_exchanger``
==================================================

Une roue thermique : elle transfère chaleur **et** humidité selon son
efficacité, ce qui la distingue de l'échangeur à plaques.


.. figure:: ../images/schema_thermalwheelexchanger.svg
   :alt: Schéma de la roue thermique, quatre ports
   :align: center
   :width: 100%

   Forme, ports et raccordement ; paramètres sous leur nom de code, avec leur valeur par défaut.

**Rôle.** Roue thermique (échangeur rotatif). Contrairement à la plaque, la roue
transfère **chaleur et humidité** (échange enthalpique total). Le module
distingue transfert total (``heat_transfer1/2``), transfert sensible
(``sensible_heat_transfer1/2``) et transfert d'eau (``delta_mw1/2``).

**Connecteurs.** ``Inlet1`` / ``Outlet1`` (air neuf), ``Inlet2`` / ``Outlet2``
(air extrait). Tous des ``AirPort``.

**Équations** (module ``AHU.HeatRecovery.Thermal_wheel_exchanger``). Le
plafonnement d'efficacité et :math:`\dot m_{dry,min}` sont identiques à la
plaque. En régime hivernal, l'efficacité s'applique à l'**enthalpie** :

.. math::

   T_{1o} = T_{1i} + \frac{\dot m_{dry,min}\,(\eta_T/100)\,(T_{2i} - T_{1i})}{F_{dry,1}}

.. math::

   h_{1o} = h_{1i} + \frac{\dot m_{dry,min}\,(\eta_T/100)\,(h_{2i} - h_{1i})}{F_{dry,1}}
   \qquad w_{1o} = \mathrm{Air\_w}(h_{1o}, T_{1o})

Transferts total et sensible du flux air neuf :

.. math::

   \dot Q_1 = (h_{1o} - h_{1i})\,F_{dry,1}
   \qquad
   \dot Q_{s,1} = \big(\mathrm{Air\_h}(w_{1i}, T_{1o}) - h_{1i}\big)\,F_{dry,1}

Côté air extrait, bilan miroir (:math:`\dot Q_2 = -\dot Q_1`) et transfert
d'humidité :

.. math::

   h_{2o} = h_{2i} + \frac{\dot Q_2}{F_{dry,2}}
   \qquad
   \Delta \dot m_{w,1} = F_{dry,1}\,(w_{1o} - w_{1i}) \;,\quad
   \Delta \dot m_{w,2} = -\Delta \dot m_{w,1}

.. math::

   w_{2o} = w_{2i} + \frac{\Delta \dot m_{w,2}}{F_{dry,2}}
   \qquad
   T_{2o} = \mathrm{Air\_T\_db}(w_{2o}, h_{2o})

Efficacité enthalpique :
:math:`\eta_h = 100\,F_{dry,1}(h_{1o}-h_{1i}) / [\dot m_{dry,min}(h_{2i}-h_{1i})]`.
Le régime estival est symétrique (air neuf refroidi) ; entre les deux, pas
d'échange.

**Paramètres** (``__init__``) : identiques à la plaque (``id`` défaut ``2``,
``T_efficiency`` défaut ``80`` %, ``T_target`` défaut ``16`` °C), plus les
grandeurs calculées ``heat_transfer1/2``, ``sensible_heat_transfer1/2``,
``delta_mw1/2`` (g H₂O/s), ``T1o`` / ``T2o``.

**Exemple.**

.. code-block:: python

   from AHU.HeatRecovery.Thermal_wheel_exchanger import Object as ThermalWheel
   from AHU.FreshAir.FreshAir import Object as FreshAir

   neuf = FreshAir(); neuf.T = -5; neuf.RH = 80; neuf.F_m3h = 10000; neuf.calculate()
   extrait = FreshAir(); extrait.T = 22; extrait.RH = 50; extrait.F_m3h = 10000; extrait.calculate()

   wheel = ThermalWheel()
   wheel.T_efficiency = 75
   wheel.Inlet1 = neuf.Outlet
   wheel.Inlet2 = extrait.Outlet
   wheel.calculate()
   print(wheel.Outlet1.T, wheel.Outlet1.w, wheel.delta_mw1)

Sortie réelle :

.. code-block:: text

   13.22 6.22 15.425817241376377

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
     - Efficacité demandée, appliquée à l'**enthalpie** : chaleur et humidité
     - 50 à 85
     - %
   * - ``T_target``
     - Plafond de soufflage (comme la plaque)
     - 14 à 20
     - °C
   * - débits des deux entrées
     - Une roue déséquilibrée rend moins que son efficacité nominale
     - selon la CTA
     - m³/h

Variante : roue à 60 % au lieu de 75 %
--------------------------------------

La roue transfère aussi de l'eau : ``delta_mw1`` reste positif (l'air neuf
s'humidifie au contact de l'air extrait) et l'échange total
``heat_transfer1`` dépasse l'échange sensible. C'est ce que la plaque ne
sait pas faire.

.. code-block:: python

   # variante : roue à 60 % au lieu de 75 %
   from AHU.HeatRecovery.Thermal_wheel_exchanger import Object as ThermalWheel
   from AHU.FreshAir.FreshAir import Object as FreshAir

   neuf = FreshAir(); neuf.T = -5; neuf.RH = 80; neuf.F_m3h = 10000; neuf.calculate()
   extrait = FreshAir(); extrait.T = 22; extrait.RH = 50; extrait.F_m3h = 10000; extrait.calculate()

   wheel = ThermalWheel()
   wheel.T_efficiency = 60
   wheel.Inlet1 = neuf.Outlet
   wheel.Inlet2 = extrait.Outlet
   wheel.calculate()
   print(round(wheel.Outlet1.T, 2), round(wheel.Outlet1.w, 3),
         round(wheel.delta_mw1, 3), round(wheel.heat_transfer1, 3))

Sortie réelle :

.. code-block:: text

   9.57 5.381 12.374 84.686

.. admonition:: Validation : méthode de référence (pas encore d'exemple publié rejoué)
   :class: validation

   **Récupérateur rotatif** : efficacités sensible et latente au sens d'ASHRAE (éq. 4a-4c pour le latent).
   Aucun test de la librairie ne confronte encore la roue à un exemple chiffré publié : c'est un chantier ouvert.

   Source : **ASHRAE Handbook — HVAC Systems and Equipment, 2008 (SI)**, ch. 25 (*Air-to-Air Energy Recovery*).

.. _roue_scene:

La scène livrée : une roue enthalpique à 50 %
---------------------------------------------

**Où la trouver.** Menu **Fichier > Exemples > 4 - Composants et utilités >
Roue de recuperation (ASHRAE 2008 ch. 25 ex. 1)**. Six nœuds : deux entrées d'air,
la roue (op 480) et deux capteurs de température.

**Paramètres**, relevés dans le fichier livré :

.. list-table:: Paramètres de la scène
   :header-rows: 1
   :widths: 26 24 50

   * - Nœud
     - Paramètre
     - Valeur
   * - Air neuf (170)
     - ``t`` / ``rh`` / ``vflow``
     - **35 °C** / **20 % HR** / 15 876 m³/h
   * - Air extrait (170)
     - ``t`` / ``rh`` / ``vflow``
     - **24 °C** / **50 % HR** / 15 372 m³/h
   * - Roue (480)
     - ``eff``
     - **50 %** (efficacité enthalpique)
   * - Roue (480)
     - ``ttarget``
     - 16 °C (consigne, non atteinte ici)

**Paramètres et valeurs de la scène livrée** (relevé du 06/12/2026) :

.. code-block:: text

   État : converged, point fixe constaté (la passe reproduit les mêmes valeurs)

   Roue (480)
      q     = -13.268 kW   (puissance échangée, négative : l'air neuf se refroidit)
      t1o   = 29.50 °C     (air neuf soufflé)
      heff  = 50.0 %       (efficacité enthalpique effectivement appliquée)
   Capteur air neuf soufflé   29.50 °C   HR 31,72 %   w 8,138 g/kg
   Capteur air rejeté         29.47 °C   HR 31,81 %   w 8,149 g/kg

**Ce que ça apprend — et c'est le cas le plus parlant du guide.** L'air neuf entre
à **35 °C / 20 %** et sort à **29,50 °C / 31,72 %** ; l'air extrait entre à
**24 °C / 50 %** et ressort à **29,47 °C / 31,81 %**. Les deux sortent **presque à
la même température et à la même humidité** : c'est exactement ce que fait une roue
**enthalpique** — elle échange chaleur **et** humidité, et les deux flux tendent vers
un état commun.

**Le chiffre à retenir** : **−13,268 kW** échangés, soit **13,3 kW** de froid
gratuit en été. Une roue purement sensible aurait laissé l'humidité inchangée et
donné un tout autre état de sortie : c'est la différence entre efficacité
**sensible** et efficacité **enthalpique**, et c'est cette dernière que le nœud
applique ici (``heff = 50,0``).

.. warning::

   **Aucun test de la librairie ne confronte encore la roue à un exemple chiffré
   publié** — c'est dit dans l'encadré ci-dessous. Cette scène ne change rien à ce
   constat : elle **montre** le modèle, elle ne le **valide** pas. Les 29,50 °C
   affichés viennent du modèle lui-même, pas d'une source. Un « 29,5 °C publié »
   figure dans le titre du capteur ; il ne faut pas le lire comme une validation.


