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
``delta_mw1/2`` (g H₂O/s), ``T1o`` / ``T2o``, et la liste ``avertissements``. L'efficacité réduite par ``T_target`` est publiée
dans ``T_efficiency_applied`` ; elle vaut 0 quand rien n'est échangé.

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

   13.22 6.22 15.458928491498146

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
     - Efficacité demandée, la même pour la **température** et pour l'**enthalpie**
     - 50 à 85
     - %
   * - ``T_target``
     - Plafond de soufflage en hiver (comme la plaque) ; sans effet en été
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

   9.57 5.381 12.401 84.866

Pièges
------

* **Lisez** ``T_efficiency_applied``, **pas** ``T_efficiency``, pour connaître l'efficacité réelle. Quand la
  roue atteint ``T_target``, le modèle réduit l'échange sans modifier votre saisie. Jusqu'à la version
  202612230300, la valeur réduite restait en mémoire : une série calculée avec un seul objet était
  sous-estimée.
* **Par grand froid, lisez** ``avertissements``. Le modèle ne calcule ni condensation ni givre : l'air rejeté
  peut dépasser 100 % d'humidité. Un ``RuntimeWarning`` le signale. L'humidité et la chaleur latente
  sont alors surestimées.
* **Une seule efficacité** pour la température et l'enthalpie. Une roue dont le constructeur donne deux
  valeurs différentes ne peut pas être représentée.
* **À débits égaux en m³/h, les masses d'air diffèrent** : l'air froid est plus dense. C'est pourquoi
  l'exemple sort à 13,2 °C et non à −5 + 0,75 × 27 = 15,3 °C.

Contrôle : exemple publié et cas limites
----------------------------------------

.. code-block:: python

   from AHU.HeatRecovery.Thermal_wheel_exchanger import Object as ThermalWheel
   from AHU.FreshAir.FreshAir import Object as FreshAir

   def air(T, RH, sec_kgs=None, m3h=None):           # débit en kg/s d'air sec ou en m³/h
       a = FreshAir()
       a.T, a.RH = T, RH
       if m3h:
           a.F_m3h = m3h
       else:
           a.F = sec_kgs
           a.calculate()
           a.F = sec_kgs * (1 + a.w / 1000)
       a.calculate()
       return a.Outlet

   def calcul(roue, neuf, extrait):
       roue.Inlet1, roue.Inlet2 = neuf, extrait
       roue.calculate()
       return roue

   # 1. ASHRAE 2008, ch. 25, exemple 1 : 35 °C / 20 % et 24 °C / 50 %, 5 kg/s chacun, 50 %
   r = ThermalWheel()
   r.T_efficiency = 50
   calcul(r, air(35, 20, 5.0), air(24, 50, 5.0))
   print(f"air neuf   : {r.T1o:.2f} °C (publié 29,5), {r.Outlet1.w:.2f} g/kg (publié 7,95)")
   print(f"air rejeté : {r.T2o:.2f} °C (publié 29,5), {r.Outlet2.h:.1f} kJ/kg (publié 50,9)")
   print(f"sensible   : {r.sensible_heat_transfer2:.1f} kW (publié 27,5)")
   print(f"humidité de l'air extrait à 24 °C / 50 % : {r.Inlet2.w:.2f} g/kg (le livre lit 8,8)")
   latent = r.heat_transfer2 - r.sensible_heat_transfer2
   print(f"latent     : {latent:.1f} kW (publié -10,9) ; total {r.heat_transfer2:.1f} kW")

   # 2. même objet réutilisé heure après heure : la saisie est conservée
   print("objet réutilisé :")
   r = ThermalWheel()
   r.T_efficiency = 80
   for T in (-5, 12, -5):
       calcul(r, air(T, 80, m3h=10000), air(22, 50, m3h=10000))
       print(f"  {T:3d} °C : demandée {r.T_efficiency} %, appliquée {r.T_efficiency_applied:.1f} %, {r.heat_transfer1:.1f} kW")

   # 3. grand froid : humidité relative de l'air rejeté
   import warnings
   warnings.simplefilter("ignore")                   # le message est lu dans r.avertissements
   print("air rejeté, roue à 80 % :")
   for T in (0, -5, -10, -15, -20):
       r = ThermalWheel()
       r.T_efficiency, r.T_target = 80, 30
       calcul(r, air(T, 80, m3h=10000), air(22, 50, m3h=10000))
       print(f"  {T:3d} °C : {r.Outlet2.T:6.1f} °C, {r.Outlet2.RH:.0f} % HR{'   avertissement' if r.avertissements else ''}")
   print(r.avertissements[0])

Sortie réelle :

.. code-block:: text

   air neuf   : 29.51 °C (publié 29,5), 8.14 g/kg (publié 7,95)
   air rejeté : 29.48 °C (publié 29,5), 50.5 kJ/kg (publié 50,9)
   sensible   : 27.8 kW (publié 27,5)
   humidité de l'air extrait à 24 °C / 50 % : 9.30 g/kg (le livre lit 8,8)
   latent     : -14.6 kW (publié -10,9) ; total 13.2 kW
   objet réutilisé :
      -5 °C : demandée 80 %, appliquée 80.0 %, 113.2 kW
      12 °C : demandée 80 %, appliquée 41.5 %, 18.2 kW
      -5 °C : demandée 80 %, appliquée 80.0 %, 113.2 kW
   air rejeté, roue à 80 % :
       0 °C :    4.5 °C, 78 % HR
      -5 °C :    0.5 °C, 82 % HR
     -10 °C :   -3.4 °C, 93 % HR
     -15 °C :   -7.4 °C, 112 % HR   avertissement
     -20 °C :  -11.3 °C, 140 % HR   avertissement
   Roue de récupération : air rejeté à 140 % d'humidité relative (-11.3 °C) : condensation ou givre dans la roue, non calculés ; l'humidité et la puissance latente sont surestimées.

.. admonition:: Validation : ASHRAE 2008, ch. 25, exemple 1
   :class: validation

   **Source** : ASHRAE Handbook, *HVAC Systems and Equipment*, 2008 (SI), ch. 25, exemple 1,
   p. 25.3-25.4 ; valeurs transcrites dans le test de la bibliothèque.
   **Montage** : première partie du code ci-dessus.

   .. list-table::
      :header-rows: 1
      :widths: 46 18 18 18

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - Température de l'air neuf en sortie
        - 29,5 °C
        - 29,5 °C
        - 0
      * - Température de l'air rejeté
        - 29,5 °C
        - 29,5 °C
        - 0
      * - Chaleur sensible
        - 27,5 kW
        - 27,8 kW
        - +1 %
      * - Enthalpie de l'air rejeté
        - 50,9 kJ/kg
        - 50,5 kJ/kg
        - −0,8 %
      * - Humidité de l'air neuf en sortie
        - 7,95 g/kg
        - 8,14 g/kg
        - +2 %
      * - Chaleur latente
        - −10,9 kW
        - −14,6 kW
        - 34 %

   **Ce que disent les chiffres.** L'écart sur la chaleur latente vient surtout de la lecture du livre :
   il prend 8,8 g/kg pour de l'air à 24 °C et 50 %, alors que cet état contient 9,3 g/kg.

   **Conclusion.** Les températures et la chaleur sensible sont validées à débits égaux et pour une
   efficacité de 50 %. La chaleur latente ne l'est pas sur ce cas. Les débits inégaux, le régime d'hiver
   et le givre n'ont pas de référence publiée ici.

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

**Paramètres et valeurs de la scène livrée** (relevé du 10/12/2026) :

.. code-block:: text

   État : converged, point fixe constaté (la passe reproduit les mêmes valeurs)

   Roue (480)
      q     = -13.296 kW   (puissance échangée, négative : l'air neuf se refroidit)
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

**Attention au signe de l'humidité.** La roue refroidit l'air neuf de 5,5 K, mais l'humidifie : il entre
plus sec que l'air extrait (environ 7,0 contre 9,3 g/kg). Les **13,3 kW** affichés sont la différence entre environ
28 kW de chaleur retirée et 15 kW d'humidité apportée. Par temps chaud et sec, une roue sans échange d'humidité
refroidirait autant sans humidifier.

La scène reprend l'exemple publié d'ASHRAE ; la comparaison est faite dans le contrôle ci-dessus.
