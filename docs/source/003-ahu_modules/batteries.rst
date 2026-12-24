.. _batteries:

Batteries de CTA — chauffage et refroidissement
===============================================

Le sous-paquet ``AHU.Coil`` regroupe les **batteries** d'une Centrale de
Traitement d'Air (CTA) : composants qui réchauffent, refroidissent et,
éventuellement, déshumidifient l'air. Chaque batterie s'insère en série dans la
CTA — la sortie d'un composant alimente l'entrée du suivant via
``AHU.Connect.Air_connect``.

Toutes les grandeurs psychrométriques (enthalpie ``h``, humidité absolue ``w``,
température ``T``, humidité relative ``RH``, pression de vapeur saturante) sont
calculées avec ``AHU.air_humide`` (voir :doc:`air_humide`).

Modules disponibles
-------------------

.. list-table::
   :header-rows: 1
   :widths: 26 20 54

   * - Module
     - Classe
     - Rôle
   * - ``HeatingCoil``
     - ``Object``
     - Batterie chaude **sensible** : réchauffe l'air à humidité absolue
       constante jusqu'à une température de consigne.
   * - ``HeatingCoilNUT``
     - ``HeatingCoilNUT``
     - Batterie chaude **à eau**, dimensionnée par la méthode **NUT-ε**
       (efficacité d'échangeur) avec un port fluide caloporteur.
   * - ``CoolingCoil``
     - ``Object``
     - Batterie froide avec **déshumidification** (droite de saturation +
       facteur de bypass).
   * - ``CoolingCoil_Tc``
     - ``Object``
     - Batterie froide **sensible** : refroidit jusqu'à une température de
       consigne, sans condensation.
   * - ``CoolingCoil_Sensible``
     - ``Object``
     - Transformation **sensible** (chauffage ou refroidissement) à ``w``
       constant vers une température cible.
   * - ``CoolingCoil_Expert``
     - ``Object``
     - Variante « Expert » : état de sortie résolu numériquement pour une
       **humidité relative de sortie imposée**.

Connecteurs communs
-------------------

Chaque batterie expose deux ports air ``AirPort`` :

* ``Inlet`` — air entrant (``h``, ``w``, ``P``, ``F``, ``F_dry``) ;
* ``Outlet`` — air traité, calculé par ``calculate()``.

``HeatingCoilNUT`` ajoute deux ports **fluide caloporteur** ``FluidPort`` (eau) :
``Water_Inlet`` et ``Water_Outlet``.

La perte de charge côté air ``P_drop`` [Pa] est retranchée à la pression :
``Outlet.P = Inlet.P - P_drop`` (nulle par défaut). Le débit d'air sec est
conservé : ``F_dry = F / (1 + w/1000)`` [kg air sec/s]. Après calcul, chaque
batterie remplit un ``DataFrame`` ``df`` récapitulant l'état de sortie et la
puissance thermique.

.. note::
   **Convention de signe** de ``Q_th`` : ``Q_th = (h_out - h_in) · F_dry``.
   Elle est **positive** pour un chauffage (apport de chaleur) et **négative**
   pour un refroidissement (chaleur extraite).

Batterie chaude sensible — ``HeatingCoil``
------------------------------------------

.. figure:: ../images/schema_heatingcoil.svg
   :alt: Schéma de la batterie chaude HeatingCoil
   :align: center
   :width: 100%

   Forme, ports et raccordement ; paramètres sous leur nom de code, avec leur valeur par défaut.

**Rôle** — réchauffe l'air jusqu'à ``To_target`` sans modifier son humidité
absolue (chauffage **sensible**, ``w`` constant). Si l'air entre déjà plus chaud
que la consigne, la batterie reste inactive (``Q_th = 0``).

**Équations** :

.. math::

   w_{out} = w_{in}, \qquad
   h_{out} = h(T_{o,target},\, w_{in})

.. math::

   Q_{th} = (h_{out} - h_{in}) \cdot \dot m_{dry}, \qquad
   RH_{out} = f\big(P_{v,sat}(T_{o,target}),\, w_{in},\, P_{out}\big)

Si ``To_target <= T_in`` : ``h_out = h_in``, ``Q_th = 0`` et ``RH_out`` reste celle de l'air entrant.

**Paramètres** (``__init__``) :

.. list-table::
   :header-rows: 1
   :widths: 24 18 58

   * - Attribut
     - Défaut
     - Description
   * - ``To_target``
     - ``20``
     - Température de consigne en sortie [°C]
   * - ``P_drop``
     - ``0``
     - Perte de charge air [Pa]
   * - ``Inlet`` / ``Outlet``
     - ``AirPort()``
     - Ports air (connectés via ``Air_connect``)

**Exemple** :

.. code-block:: python

   from AHU.FreshAir import FreshAir
   from AHU.Coil import HeatingCoil
   from AHU.Connect import Air_connect

   AN = FreshAir.Object()
   AN.T = 5; AN.RH = 80; AN.F_m3h = 3000
   AN.calculate()

   HC = HeatingCoil.Object()
   HC.To_target = 20
   Air_connect(HC.Inlet, AN.Outlet)
   HC.calculate()
   print(HC.df)

Sortie réelle (air neuf 5 °C / 80 % HR, 3000 m³/h) :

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

L'humidité absolue reste à 4,314 g/kg (chauffage sensible) ; la HR chute de 80 %
à 29,8 % et la batterie fournit 16,0 kW.

Batterie chaude à eau (NUT-ε) — ``HeatingCoilNUT``
--------------------------------------------------

**Rôle** — batterie chaude alimentée par un **fluide caloporteur (eau)**. La
puissance n'est pas imposée par une consigne d'air mais **dimensionnée** par la
méthode du Nombre d'Unités de Transfert (NUT-ε), à partir de la surface
d'échange ``S`` et du coefficient global ``U``. Le chauffage reste **sensible**
(``w`` constant).

**Connecteurs** : ports air ``Inlet`` / ``Outlet`` **et** ports eau
``Water_Inlet`` / ``Water_Outlet`` (``FluidPort(fluid='Water')``). Les propriétés
de l'eau (``cp``, ``ρ``) sont évaluées via **CoolProp**.

**Équations** — débits calorifiques et efficacité :

.. math::

   C_{eau} = \dot m_{eau}\, c_{p,eau}, \qquad
   C_{air} = \dot m_{dry}\, \cdot 1006

.. math::

   C_{min} = \min(C_{eau}, C_{air}), \qquad
   C_r = \frac{C_{min}}{C_{max}}, \qquad
   NUT = \frac{U\,S}{C_{min}}

L'efficacité ε vient de NUT, de :math:`C_r` et de l'arrangement des courants.

.. warning::

   **Jusqu'à la version 202612230530, les réglages par défaut donnaient une puissance fausse** (54,9 kW au lieu
   de 62,9 sur l'exemple publié de Çengel). Le défaut est maintenant juste :

   * ``arrangement = "crossflow_both_unmixed"`` : courants croisés, fluides non brassés (batterie à ailettes
     courante) ;
   * ``cp_water_model = "liquid"`` : chaleur massique de l'eau liquide (4 196 J/(kg.K) à 80 °C).

   ``arrangement = None`` et ``cp_water_model = "cp0_legacy"`` rendent l'ancien calcul. Une scène enregistrée avec
   les choix « historique » les garde : passez-les à « croisés, deux non brassés » et « eau liquide ».

Puissance échangée puis état de sortie de l'air :

.. math::

   Q_{max} = C_{min}\,(T_{eau,in} - T_{in}), \qquad
   Q_{th} = \frac{\varepsilon\, Q_{max}}{1000}\ \text{[kW]}

.. math::

   \Delta T = \frac{Q_{th}\cdot 1000}{\dot m_{dry}\cdot 1006}, \qquad
   T_{out} = T_{in} + \Delta T, \qquad h_{out} = h(T_{out},\, w_{in})

Côté eau, l'enthalpie de sortie est mise à jour par bilan
(``h_water_out = h_water_in - Q_th·1000 / ṁ_eau``) et ``T_water_out`` en est
déduite. Si ``To_target <= T_in``, ``Q_th = 0``.

**Paramètres** (``__init__``) :

.. list-table::
   :header-rows: 1
   :widths: 24 16 60

   * - Attribut
     - Défaut
     - Description
   * - ``S``
     - ``10``
     - Surface d'échange [m²]
   * - ``U``
     - ``50``
     - Coefficient d'échange global [W/m².K]
   * - ``To_target``
     - ``20``
     - Seuil de marche [°C] : batterie à l'arrêt si l'air entre plus chaud. Ne limite la température de sortie
       qu'avec ``limiter_a_la_consigne``
   * - ``limiter_a_la_consigne``
     - ``False``
     - ``True`` : la puissance est réduite pour que l'air ne dépasse pas ``To_target``
   * - ``arrangement``
     - ``"crossflow_both_unmixed"``
     - Circulation des deux fluides ; ``"counterflow"``, ``"crossflow_cmin_mixed"``, ``"crossflow_cmax_mixed"`` ou
       ``None`` (ancien calcul)
   * - ``cp_water_model``
     - ``"liquid"``
     - Chaleur massique de l'eau ; ``"cp0_legacy"`` pour l'ancien calcul
   * - ``P_drop``
     - ``0``
     - Perte de charge air [Pa]
   * - ``T_water_in`` / ``T_water_out``
     - ``80`` / ``60``
     - Températures eau [°C] (recalculées depuis ``Water_Inlet`` / le bilan)
   * - ``P_water``
     - ``3e5``
     - Pression eau [Pa] (lue sur ``Water_Inlet``)
   * - ``m_water``
     - ``0``
     - Débit eau [kg/s] (lu sur ``Water_Inlet``)

**Exemple** (source d'eau chaude ``ThermodynamicCycles.Source``) :

.. code-block:: python

   from AHU.FreshAir import FreshAir
   from AHU.Connect import Air_connect
   from AHU.Coil.HeatingCoilNUT import HeatingCoilNUT
   from ThermodynamicCycles.Source import Source

   # Source d'eau chaude (fluide caloporteur)
   water = Source.Object()
   water.fluid = "Water"; water.Ti_degC = 80; water.Pi_bar = 3; water.F_m3h = 1.0
   water.calculate()

   # Air neuf
   AN = FreshAir.Object()
   AN.T = 5; AN.RH = 90; AN.F_m3h = 5000
   AN.calculate()

   # Batterie NUT-ε
   HC = HeatingCoilNUT()
   HC.S = 10; HC.U = 50; HC.To_target = 20
   Air_connect(HC.Inlet, AN.Outlet)     # côté air
   HC.Water_Inlet = water.Outlet        # côté eau
   HC.calculate()
   print(HC.df)

Sortie réelle (air 5 °C / 90 % HR, 5000 m³/h ; eau 80 °C, 1 m³/h ; S=10, U=50) :

.. code-block:: text

                        HeatingCoilNUT
   ID                            2.000
   Outlet.T (C)                 20.400
   Outlet.RH (%)                32.700
   Outlet.F (kg/s)               1.757
   Outlet.F_dry (kg/s)           1.749
   Outlet.P (Pa)            101325.000
   Outlet.P/10^5 (bar)           1.000
   Outlet.h (kJ/kg)             32.900
   Outlet.w (g/kgdry)            4.858
   Outlet.Pv_sat (Pa)         2400.300
   Q_th (kW)                    27.100
   NUT (-)                       0.440
   Effectiveness (-)             0.320
   T_water_out (C)              56.000

L'air sort à 20,4 °C pour 27,1 kW, et l'eau à 56,0 °C. L'air dépasse la consigne de 20 °C, car le modèle ne
module pas la puissance par défaut. Pour tenir la consigne :

.. code-block:: python

   # à la suite : puissance bornée à la consigne de 18 °C
   HC.To_target = 18
   HC.limiter_a_la_consigne = True
   HC.calculate()
   print(f"air {HC.Outlet.T:.1f} °C   {HC.Q_th:.1f} kW   retour d'eau {HC.T_water_out:.1f} °C")

Sortie réelle :

.. code-block:: text

   air 18.0 °C   22.9 kW   retour d'eau 59.8 °C

.. figure:: ../images/003_batterie_nut_debit_eau.svg
   :alt: Puissance de HeatingCoilNUT et températures de sortie d'air et d'eau selon le débit d'eau
   :align: center
   :width: 652px

   Même montage, débit d'eau de 0,25 à 3 m³/h. À 1 m³/h on retrouve l'exemple : 27,1 kW, air à 20,4 °C,
   eau à 56,0 °C. L'air n'atteint 20 °C qu'entre 0,85 et 0,9 m³/h (19,9 et 20,1 °C) ; à 0,25 m³/h il sort
   à 14,5 °C. Au-delà de 1 m³/h la puissance gagne peu (30,7 kW à 3 m³/h, 32,6 kW à 100 m³/h) : c'est
   alors le produit U·S qui limite l'échange, pas l'eau.

Batterie froide avec déshumidification — ``CoolingCoil``
--------------------------------------------------------

.. figure:: ../images/schema_coolingcoil.svg
   :alt: Schéma de la batterie froide CoolingCoil
   :align: center
   :width: 100%

   Forme, ports et raccordement ; paramètres sous leur nom de code, avec leur valeur par défaut.

**Rôle** — batterie froide qui **refroidit et déshumidifie**. Le modèle repose
sur la **droite de saturation** : l'air non traité (bypass) se mélange à l'air
saturé au contact de la batterie (point de rosée ``T_sat``), pondéré par
le **facteur de contact** ``Eff`` et son complément le **facteur de bypass** ``FB = 1 - Eff``.

**État de la batterie** :

.. math::

   w_{sat} = w(T_{sat}, RH{=}100\%,\, P), \qquad
   h_{sat} = h(T_{sat},\, w_{sat})

Le calcul distingue plusieurs cas selon la position de l'air d'entrée :

* **Déshumidification** (``w_in >= w_target >= w_sat``) :

  .. math::

     Eff = \frac{w_{in} - w_{target}}{w_{in} - w_{sat}}, \qquad
     h_{out} = h_{in} - Eff\,(h_{in} - h_{sat})

* **Cas intermédiaire** (``w_sat < w_in <= w_target`` et ``T_in >= T_target``) :

  .. math::

     Eff = \frac{T_{in} - T_{target}}{T_{in} - T_{sat}}, \quad
     h_{out} = h_{sat} + FB\,(h_{in} - h_{sat}), \quad
     w_{out} = w_{sat} + FB\,(w_{in} - w_{sat})

  L'air sort à ``T_target`` en perdant de l'eau, car la surface est sous son point de rosée.
* **Refroidissement sensible** (``w_in <= w_sat`` et ``T_in >= T_target``) :
  ``w_out = w_in``, sortie amenée à ``T_target`` (pas de condensation), même formule pour ``Eff``.
* **Sinon** : aucune action (``Eff = 0``, ``h_out = h_in``).

Puis ``Q_th = (h_out - h_in) · F_dry`` (négatif).

**Consigne sous la température de surface** (``T_target < T_sat``) : l'air ne peut pas l'atteindre. Le cas intermédiaire est
refusé (``ValueError``) ; le cas sensible rend quand même ``T_target``, avec un ``RuntimeWarning``.

.. note::

   Jusqu'à la version 202612230300, le cas intermédiaire pouvait **ajouter** de l'eau à l'air et manquer ``T_target`` : à
   20 °C / 50 % (7,26 g/kg), avec une consigne de 18 °C, il rendait 16,4 °C et 7,72 g/kg. Il rend maintenant 18,0 °C et
   7,10 g/kg. ``bypass_model = "legacy"`` redonne l'ancien calcul. La déshumidification n'a pas changé.

**Paramètres** (``__init__``) :

.. list-table::
   :header-rows: 1
   :widths: 24 20 56

   * - Attribut
     - Défaut
     - Description
   * - ``w_target``
     - ``8``
     - Humidité absolue de consigne en sortie [g/kg air sec]
   * - ``T_target``
     - ``0``
     - Température de consigne [°C], **sans effet en déshumidification** ; à toujours donner :
       :ref:`piege_t_target_batterie_froide`
   * - ``T_sat``
     - ``7``
     - Température de surface (point de rosée) de la batterie froide [°C]
   * - ``Déshutype``
     - ``"Droite_sat"``
     - **Sans effet** : le code ne le lit pas
   * - ``Eff`` / ``FB``
     - ``0.8`` / ``0.2``
     - Facteur de contact / facteur de bypass : **résultats**, une valeur saisie est écrasée
   * - ``bypass_model``
     - ``"mixing_line"``
     - ``"legacy"`` : calcul des versions jusqu'à 202612230300 quand l'air entre plus sec que ``w_target``
   * - ``P_drop``
     - ``0``
     - Perte de charge air [Pa]

**Exemple** (air estival 30 °C / 60 % HR) :

.. code-block:: python

   from AHU.FreshAir import FreshAir
   from AHU.Coil import CoolingCoil
   from AHU.Connect import Air_connect

   AN = FreshAir.Object()
   AN.T = 30; AN.RH = 60; AN.F_m3h = 5000
   AN.calculate()          # w_in ≈ 16.0 g/kg

   CC = CoolingCoil.Object()
   CC.w_target = 8      # consigne humidité absolue [g/kg]
   CC.T_target = 14     # consigne température [°C]
   CC.T_sat    = 7      # point de rosée de la batterie [°C]
   Air_connect(CC.Inlet, AN.Outlet)
   CC.calculate()
   print(CC.df)

Sortie réelle :

.. code-block:: text

                        CoolingCoil
   Outlet.T (C)              11.200
   Outlet.RH (%)             96.500
   Outlet.F (kg/s)            1.589
   Outlet.F_dry (kg/s)        1.577
   Outlet.P (Pa)         101325.000
   Outlet.h (kJ/kg)          31.500
   Outlet.w (g/kgdry)         8.000
   Q_th (kW)                -62.600
   Eff                        0.818
   FB                         0.182

L'humidité passe de 16,0 à 8,0 g/kg (déshumidification), l'air ressort à 11,2 °C
proche de la saturation (96,5 % HR) ; la batterie extrait 62,6 kW pour une
efficacité de 0,818 (facteur de bypass 0,182).

.. _piege_t_target_batterie_froide:

Piège : ``T_target`` ne règle pas la température de l'air séché
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   # à la suite : l'air séché à 8 g/kg, puis réchauffé à 14 °C par une batterie chaude
   from AHU.Coil import HeatingCoil

   for t_target in (14, 20):
       froide = CoolingCoil.Object()
       froide.w_target, froide.T_sat, froide.T_target = 8, 7, t_target
       Air_connect(froide.Inlet, AN.Outlet)
       froide.calculate()
       print(f"T_target = {t_target} : sortie {froide.Outlet.T:.1f} °C   {froide.Q_th:.1f} kW")

   rechauffe = HeatingCoil.Object()
   rechauffe.To_target = 14
   Air_connect(rechauffe.Inlet, froide.Outlet)
   rechauffe.calculate()
   print(f"après réchauffe : {rechauffe.Outlet.T:.1f} °C   {rechauffe.Outlet.RH:.0f} %   {rechauffe.Q_th:.1f} kW")

   # air de mi-saison, T_target oublié
   mi_saison = FreshAir.Object()
   mi_saison.T, mi_saison.RH, mi_saison.F_m3h = 28, 32, 5000
   mi_saison.calculate()
   oubli = CoolingCoil.Object()
   Air_connect(oubli.Inlet, mi_saison.Outlet)
   try:
       oubli.calculate()
   except ValueError as refus:
       print("T_target oublié :", refus)
   oubli.T_target = 14
   oubli.calculate()
   print(f"T_target = 14 : sortie {oubli.Outlet.T:.1f} °C   {oubli.Outlet.w:.2f} g/kg   {oubli.Q_th:.1f} kW")

Sortie réelle :

.. code-block:: text

   T_target = 14 : sortie 11.2 °C   -62.6 kW
   T_target = 20 : sortie 11.2 °C   -62.6 kW
   après réchauffe : 14.0 °C   80 %   4.4 kW
   T_target oublié : CoolingCoil : T_target = 0 °C est sous la température de surface T_sat = 7 °C : l'air ne peut pas l'atteindre. Relevez T_target ou abaissez T_sat (w_target = 8 g/kg ne commande rien ici : l'air entrant est à 7.519 g/kg).
   T_target = 14 : sortie 14.0 °C   6.65 g/kg   -26.5 kW

* **Quand la batterie sèche l'air**, ``w_target`` et ``T_sat`` fixent la sortie. Pour souffler à 14 °C, ajoutez une
  batterie chaude : ici 4,4 kW.
* **Donnez toujours** ``T_target``. Dès que l'air entre plus sec que ``w_target``, c'est lui qui commande, et son défaut
  est 0 °C, sous la surface de la batterie : le calcul est refusé. Si l'air est encore plus sec (sous l'humidité de
  saturation à ``T_sat``), vous n'avez qu'un avertissement et l'air sort à 0 °C.

Batterie froide sensible (consigne T) — ``CoolingCoil_Tc``
----------------------------------------------------------

**Rôle** — refroidissement **sensible** (``w`` constant) jusqu'à une consigne de
température ``T_target``, **sans condensation**. Efficacité et facteur de bypass
sont calculés relativement à la température de surface ``T_sat``.

**Équations** (si ``T_in >= T_target``) :

.. math::

   Eff = \frac{T_{in} - T_{target}}{T_{in} - T_{sat}}, \qquad FB = 1 - Eff

.. math::

   w_{out} = w_{in}, \qquad
   h_{out} = h_s(T_{target},\, P,\, w_{in}), \qquad
   Q_{th} = (h_{out} - h_{in})\, \dot m_{dry}

Sinon, aucune action. Réglages utiles : ``T_target`` et ``P_drop``. ``T_sat`` ne change que
``Eff`` et ``FB``, pas la puissance. ``w_target`` existe mais reste sans effet.

.. warning::
   Modèle **purement sensible** : aucune déshumidification n'est modélisée. Si
   ``T_target`` descend sous le point de rosée de l'air entrant, l'humidité
   absolue conservée conduit à une **HR de sortie > 100 %** (état non physique).
   Réserver ce modèle à l'air peu humide ou aux refroidissements restant
   au-dessus du point de rosée.

**Exemple** :

.. code-block:: python

   from AHU.Coil import CoolingCoil_Tc

   CCt = CoolingCoil_Tc.Object()
   CCt.T_target = 18; CCt.T_sat = 7
   Air_connect(CCt.Inlet, AN.Outlet)   # AN : air neuf 30 °C / 60 %
   CCt.calculate()
   print(CCt.df)

Sortie réelle :

.. code-block:: text

                        CoolingCoil_Tc
   Outlet.T (C)                 18.000
   Outlet.RH (%)               123.400
   Outlet.F (kg/s)               1.602
   Outlet.F_dry (kg/s)           1.577
   Outlet.P (Pa)            101325.000
   Outlet.h (kJ/kg)             58.800
   Outlet.w (g/kgdry)           16.042
   Q_th (kW)                   -19.600
   Eff                           0.522
   FB                            0.478

Batterie sensible à ``w`` constant — ``CoolingCoil_Sensible``
-------------------------------------------------------------

**Rôle** — transformation **sensible** simple vers ``To_target`` à humidité
absolue constante. Le sens est déterminé par ``To_target`` : refroidissement si
``To_target < T_in`` (``Q_th`` négatif), chauffage sinon. Contrairement à
``HeatingCoil``, aucune condition n'annule le calcul (la transformation est
toujours appliquée).

**Équations** :

.. math::

   w_{out} = w_{in}, \quad
   h_{out} = h(T_{o,target},\, w_{in}), \quad
   Q_{th} = (h_{out} - h_{in})\,\dot m_{dry}

**Paramètres** : ``To_target`` (défaut ``20``), ``P_drop`` (``0``).

.. note::
   Le code affecte ``Outlet.F = Inlet.F`` (annoté « à corriger » dans la
   source) ; le débit d'air sec ``Outlet.F_dry`` reste correct.

**Exemple** (refroidissement sensible 30 → 24 °C) :

.. code-block:: python

   from AHU.Coil import CoolingCoil_Sensible

   CS = CoolingCoil_Sensible.Object()
   CS.To_target = 24
   Air_connect(CS.Inlet, AN.Outlet)    # AN : air neuf 30 °C / 60 %
   CS.calculate()
   print(CS.df)

Sortie réelle :

.. code-block:: text

                       CoolingCoil_Sensible
   T_in (C)                          30.000
   To_target (C)                     24.000
   Outlet.F (kg/s)                    1.602
   F_dry (kg/s)                       1.577
   Outlet.P (Pa)                 101325.000
   ho (kJ/kg)                        65.000
   Outlet.w (g/kgdry)                16.042
   Q_th (kW)                         -9.800
   RH_out (%)                        85.300

.. figure:: ../images/003_batterie_sensible_consigne.svg
   :alt: Puissance et humidité relative de sortie de CoolingCoil_Sensible selon la consigne
   :align: center
   :width: 652px

   Même air (30 °C / 60 % HR, 5000 m³/h), consigne ``To_target`` de 14 à 36 °C. À 24 °C on retrouve
   l'exemple : −9,8 kW et 85,3 % HR. La puissance varie linéairement (3,3 kW par 2 K), nulle à 30 °C
   et positive au-dessus (chauffage). Sous 22 °C la HR de sortie dépasse 100 % (102,4 % à 21 °C,
   159,4 % à 14 °C) : le modèle ne condense pas, réservez-le aux consignes au-dessus du point de rosée.

Batterie froide « Expert » — ``CoolingCoil_Expert``
---------------------------------------------------

.. figure:: ../images/schema_coolingcoil_expert.svg
   :alt: Schéma de la batterie froide CoolingCoil_Expert
   :align: center
   :width: 100%

   Forme, ports et raccordement ; paramètres sous leur nom de code, avec leur valeur par défaut.

**Rôle** — variante qui fixe l'état de sortie par une **humidité relative de
sortie imposée** plutôt que par un facteur de bypass. En déshumidification
(``w_in >= w_target >= w_sat``), elle calcule la température de sortie telle
que l'air, ramené à ``w_target``, sorte à ``Outlet_RH`` (90 % par défaut, 100 %
si l'air entrant dépasse déjà 90 % HR) : la pression de vapeur saturante visée
vaut ``Pv(w_target) / Outlet_RH``, et la température s'en déduit par inversion
directe de ``Pv_sat(T)`` ; l'enthalpie de sortie vaut alors
``h(T_out, w_target)``. Deux autres cas sont prévus : refroidissement
**sensible** jusqu'à ``T_target`` quand l'air est déjà assez sec
(``w_in <= w_target``), et **aucune action** quand l'air est plus sec et plus
froid que les consignes. Une consigne ``w_target`` inférieure à ``w_sat``,
l'humidité de l'air saturé à ``T_sat``, lève une ``ValueError`` : la batterie
ne peut pas l'atteindre.

Dans l'IHM, c'est le nœud **« Cooling Coil Expert »** (famille *Chaîne d'air*) :
ses réglages sont la perte de charge **en bar** (convertie en Pa par le nœud),
la température d'eau glacée ``T_sat`` et le poids d'eau visé ``w_target``.

**Paramètres** (``__init__``) :

.. list-table::
   :header-rows: 1
   :widths: 24 18 58

   * - Attribut
     - Défaut
     - Description
   * - ``w_target``
     - ``8``
     - Humidité absolue visée en sortie [g/kg air sec]
   * - ``Outlet_RH``
     - ``90``
     - Humidité relative de sortie imposée en déshumidification [%]
   * - ``T_sat``
     - ``7``
     - Température de surface de la batterie (point de rosée) [°C]
   * - ``T_target``
     - ``15``
     - Consigne de température du cas sensible [°C]
   * - ``P_drop``
     - ``0``
     - Perte de charge air [Pa]

**Déshumidification.** Sur l'air estival de l'exemple ``CoolingCoil``
ci-dessus (30 °C / 60 % HR, 16 g/kg), la batterie Expert, réglée comme la
batterie standard :

.. code-block:: python

   from AHU.Coil import CoolingCoil_Expert

   CCE = CoolingCoil_Expert.Object()
   CCE.w_target = 8      # g/kg d'air sec
   CCE.T_sat = 7         # °C
   Air_connect(CCE.Inlet, AN.Outlet)     # AN : air neuf 30 °C / 60 %, 5000 m3/h
   CCE.calculate()
   print(CCE.df)

Sortie réelle :

.. code-block:: text

                        CoolingCoil_Expert
   Outlet.T (C)                     12.300
   Outlet.RH (%)                    90.000
   Outlet.F (kg/s)                   1.589
   Outlet.F_dry (kg/s)               1.577
   Outlet.P (Pa)                101325.000
   Outlet.h (kJ/kg)                 32.600
   Outlet.w (g/kgdry)                8.000
   Q_th (kW)                       -60.900
   Eff                               0.818
   FB                                0.182

L'air sort à 8 g/kg et 90 % HR, soit 12,3 °C, pour 60,9 kW extraits — à 2 kW
près la puissance de ``CoolingCoil`` sur le même air. ``Eff`` est rapportée à
la teneur en eau : ``(w_in − w_out)/(w_in − w_sat)``.

.. note::
   Jusqu'au 28/09/2026, ce cas s'arrêtait sur ``ValueError: math domain
   error`` : le point de sortie était cherché par ``fsolve`` sur
   ``air_humide.Air_RH``, qui **arrondit** l'humidité relative à deux
   décimales — une fonction en escalier sur laquelle la recherche divergeait
   (plus de 1 300 °C sous zéro, mesuré). L'inversion directe de la pression de
   vapeur saturante a remplacé la résolution numérique.

**Refroidissement sensible.** Sur de l'air sec (30 °C / 20 % HR, 5,3 g/kg), la
batterie refroidit jusqu'à ``T_target`` :

.. code-block:: python

   AS = FreshAir.Object()
   AS.T = 30; AS.RH = 20; AS.F_m3h = 5000
   AS.calculate()

   CCE = CoolingCoil_Expert.Object()
   CCE.w_target = 8; CCE.T_target = 18; CCE.T_sat = 7
   Air_connect(CCE.Inlet, AS.Outlet)
   CCE.calculate()
   print(CCE.df)

Sortie réelle :

.. code-block:: text

                        CoolingCoil_Expert
   Outlet.T (C)                     18.000
   Outlet.RH (%)                    41.100
   Outlet.F (kg/s)                   1.612
   Outlet.F_dry (kg/s)               1.604
   Outlet.P (Pa)                101325.000
   Outlet.h (kJ/kg)                 31.400
   Outlet.w (g/kgdry)                5.257
   Q_th (kW)                       -19.500
   Eff                               0.522
   FB                                0.478

La sortie à 18 °C et la puissance sont celles de ``CoolingCoil_Tc``. ``Eff``
suit la définition du facteur de bypass, ``T_out = T_sat + FB·(T_in − T_sat)``,
soit ``Eff = (T_in − T_target)/(T_in − T_sat)`` = 12/23 = 0,522. Jusqu'au
28/09/2026, ``Eff`` valait ``(T_sat − T_target)/(T_in − T_sat)`` = −0,478 et
``FB`` dépassait 1 ; en déshumidification, elles restaient à 0,8 et 0,2.

**Consigne hors d'atteinte : une exception.** Avec une batterie à 11 °C, l'air
saturé à son contact contient déjà 8,16 g/kg : 8 g/kg est inatteignable.

.. code-block:: python

   CCE = CoolingCoil_Expert.Object()
   CCE.w_target = 8; CCE.T_sat = 11
   Air_connect(CCE.Inlet, AN.Outlet)
   try:
       CCE.calculate()
   except ValueError as exc:
       print("ValueError :", exc)

Sortie réelle :

.. code-block:: text

   ValueError : CoolingCoil_Expert : w_target = 8 g/kg est inférieure à la teneur en eau à saturation à T_sat = 11 °C (w_sat = 8.164 g/kg) : consigne de déshumidification inatteignable. Abaissez T_sat ou relevez w_target.

``CoolingCoil``, lui, ne prévient pas dans ce cas (voir la variante plus bas).

Paramètres à personnaliser
--------------------------

Les réglages qui pilotent une batterie, et leur effet :

.. list-table::
   :header-rows: 1
   :widths: 20 44 20 16

   * - Paramètre
     - Effet
     - Plage usuelle
     - Unité
   * - ``To_target`` (``HeatingCoil``)
     - Consigne de soufflage : fixe la puissance de chauffe à débit donné
     - 16 à 35
     - °C
   * - ``T_sat`` (batteries froides)
     - Température de surface, liée à l'eau glacée (≈ départ + 1 à 3 K) : plus
       elle est basse, plus la batterie peut sécher l'air
     - 5 à 12
     - °C
   * - ``w_target``
     - Humidité absolue visée ; au-dessus de ``w_in``, la batterie ne déshumidifie pas
     - 7 à 10
     - g/kg as
   * - ``T_target``
     - Consigne des cas sensibles ; sans effet quand la batterie sèche l'air
     - 12 à 20
     - °C
   * - ``P_drop``
     - Perte de charge côté air, retranchée à la pression
     - 50 à 250
     - Pa
   * - ``F_m3h`` de l'air amont
     - Débit d'air : la puissance lui est proportionnelle
     - selon la CTA
     - m³/h

Variante : température de batterie froide
-----------------------------------------

Quelle température d'eau glacée faut-il pour sécher l'air estival à 8 g/kg ? On
rejoue l'exemple ``CoolingCoil`` pour quatre ``T_sat`` :

.. code-block:: python

   # variante : T_sat de 5 à 11 °C, même air (30 °C / 60 %) et même consigne w_target = 8
   print("T_sat   T sortie   HR sortie   Q_th (kW)   Eff")
   for t_sat in (5, 7, 9, 11):
       CCv = CoolingCoil.Object()
       CCv.w_target = 8; CCv.T_target = 14; CCv.T_sat = t_sat
       Air_connect(CCv.Inlet, AN.Outlet)
       CCv.calculate()
       print(f"{t_sat:5d}   {CCv.Outlet.T:8.1f}   {CCv.Outlet.RH:9.1f}   {CCv.Q_th:9.1f}   {CCv.Eff:.3f}")

Sortie réelle :

.. code-block:: text

   T_sat   T sortie   HR sortie   Q_th (kW)   Eff
       5       11.2        96.8       -62.7   0.756
       7       11.2        96.5       -62.6   0.818
       9       11.1        97.5       -62.9   0.902
      11       30.0        60.0         0.0   0.000

Ce qui fixe l'air soufflé, c'est ``w_target`` : de 5 à 9 °C, la sortie reste à
11,2 °C et la puissance à 62,6 kW environ. ``T_sat`` ne change que
l'**efficacité** demandée à la batterie — plus elle est chaude, moins elle peut
laisser passer d'air non traité (0,76 à 0,90). À 11 °C, l'air saturé au contact
de la batterie contient déjà plus de 8 g/kg : la consigne est hors d'atteinte,
et le modèle ne fait **rien**, sans prévenir (``Q_th = 0``, air inchangé).
Vérifiez donc que ``w_target`` reste au-dessus de l'humidité de saturation à
``T_sat``.

Variantes historiques (``old/``)
--------------------------------

Le dossier ``AHU/Coil/old/`` conserve des versions antérieures
(``HeatingCoil.py``, ``CoolingCoil.py``, ``CoolingCoil_Sensible.py``,
``CoolingCoil_Tc.py``, ``CoolingCoil_Expert.py``, ``helpers.py``). Elles sont
maintenues pour référence historique et **remplacées** par les modules décrits
ci-dessus ; ne pas les utiliser dans un nouveau modèle. Elles ne sont d'ailleurs
**pas livrées par PyPI** : le dossier n'a pas de fichier ``__init__.py`` et le
paquet publié (vérifié sur la version ``20260924003``) ne le contient pas — un
``import`` de ``AHU.Coil.old`` échoue chez un utilisateur de
``pip install energysystemmodels``.

Contrôle : six exemples publiés
-------------------------------

.. code-block:: python

   from AHU.AirPort.AirPort import AirPort
   from AHU.air_humide import air_humide as ah
   from AHU.Coil import (CoolingCoil, CoolingCoil_Expert, CoolingCoil_Sensible, CoolingCoil_Tc,
                         HeatingCoil)

   def air(T, w, sec_kgs):                          # °C, g/kg d'air sec, kg/s d'air sec
       port = AirPort()
       port.P, port.w, port.h = 101325.0, w, ah.Air_h(T_db=T, w=w)
       port.F, port.F_dry = sec_kgs * (1 + w / 1000), sec_kgs
       return port

   def calcul(module, entree, **reglages):
       b = module.Object()
       b.Inlet = entree
       for nom, valeur in reglages.items():
           setattr(b, nom, valeur)
       b.calculate()
       return b

   def ligne(nom, publie, modele):
       print(f"{nom:46s} publié {publie:6.1f} kW  modèle {modele:6.1f} kW  {100 * (modele / publie - 1):+.1f} %")

   # ASHRAE Fundamentals 2021, ch. 1, exemple 2 : air saturé à 2 °C, 10 m³/s, chauffé à 40 °C
   w1 = ah.Air_w(T_db=2, RH=100)
   b = calcul(HeatingCoil, air(2, w1, 10 / ah.Air_v_dry(T_db=2, w=w1)), To_target=40)
   ligne("HeatingCoil", 490, b.Q_th)

   # même chapitre, exemple 3 : 30 °C / 50 %, 5 m³/s, refroidi à 10 °C saturé
   w1, w2 = ah.Air_w(T_db=30, RH=50), ah.Air_w(T_db=10, RH=100)
   b = calcul(CoolingCoil, air(30, w1, 5 / ah.Air_v_dry(T_db=30, w=w1)), T_sat=10, w_target=w2)
   ligne("CoolingCoil", 197, -b.Q_th)

   # ASHRAE HVAC Systems and Equipment 2008, ch. 22, exemples 3, 1 et 2
   b = calcul(CoolingCoil_Expert, air(27, 11.2, 1.2 * 3.2), w_target=9.7, Outlet_RH=100, T_sat=6.5)
   ligne("CoolingCoil_Expert", 67.6, -b.Q_th)
   b = calcul(CoolingCoil_Sensible, air(29.5, 0, 1.2 * 4.2), To_target=24)
   ligne("CoolingCoil_Sensible", 27.7, -b.Q_th)
   b = calcul(CoolingCoil_Tc, air(35, 0, 1.2 * 4.0), T_target=35 - 0.441 * 22, T_sat=13)
   ligne("CoolingCoil_Tc", 46.6, -b.Q_th)

   # Çengel & Ghajar 2015, exemple 11-6 : eau 0,6 kg/s à 90 °C, air chauffé de 20 à 40 °C
   for nom, options in (("par défaut", ("crossflow_both_unmixed", "liquid")),
                        ("ancien calcul", (None, "cp0_legacy"))):
       b = HeatingCoilNUT()
       b.S, b.U, b.To_target = 0.408, 3347.0, 100
       b.arrangement, b.cp_water_model = options
       b.Inlet = air(20, 0, 62930 / (20 * 1006))
       eau = Source.Object()
       eau.fluid, eau.Ti_degC, eau.Pi_bar, eau.F = "Water", 90, 3, 0.6
       eau.calculate()
       b.Water_Inlet = eau.Outlet
       b.calculate()
       ligne(f"HeatingCoilNUT, {nom}", 62.93, b.Q_th)

   # air plus sec que w_target = 8 g/kg, consigne 18 °C : CoolingCoil sèche un peu, Expert garde l'humidité
   entree = air(20, ah.Air_w(T_db=20, RH=50), 1.6)
   for module in (CoolingCoil, CoolingCoil_Expert):
       b = calcul(module, entree, w_target=8, T_target=18, T_sat=7)
       print(f"{module.__name__.split('.')[-1]:18s} : entrée {entree.w:.2f} g/kg, "
             f"sortie {b.Outlet.T:.1f} °C, {b.Outlet.w:.2f} g/kg")

Sortie réelle :

.. code-block:: text

   HeatingCoil                                    publié  490.0 kW  modèle  490.9 kW  +0.2 %
   CoolingCoil                                    publié  197.0 kW  modèle  199.1 kW  +1.1 %
   CoolingCoil_Expert                             publié   67.6 kW  modèle   67.5 kW  -0.2 %
   CoolingCoil_Sensible                           publié   27.7 kW  modèle   27.9 kW  +0.7 %
   CoolingCoil_Tc                                 publié   46.6 kW  modèle   46.8 kW  +0.5 %
   HeatingCoilNUT, par défaut                     publié   62.9 kW  modèle   62.9 kW  -0.0 %
   HeatingCoilNUT, ancien calcul                  publié   62.9 kW  modèle   54.9 kW  -12.7 %
   CoolingCoil        : entrée 7.26 g/kg, sortie 18.0 °C, 7.10 g/kg
   CoolingCoil_Expert : entrée 7.26 g/kg, sortie 18.0 °C, 7.26 g/kg

.. admonition:: Validation : ASHRAE 2021, ASHRAE 2008 et Çengel 2015
   :class: validation

   **Sources** : ASHRAE Handbook *Fundamentals* 2021 (SI), ch. 1, exemples 2 et 3, p. 1.13-1.14 ;
   ASHRAE Handbook *HVAC Systems and Equipment* 2008 (SI), ch. 22, exemples 1 et 2 p. 22.8, exemple 3
   p. 22.13 ; Çengel & Ghajar, *Heat and Mass Transfer*, 5e éd., 2015, exemple 11-6 p. 671. Les valeurs
   sont celles transcrites dans les tests de la bibliothèque.
   **Montage** : section ci-dessus (code exécuté).

   .. list-table::
      :header-rows: 1
      :widths: 34 22 14 14 16

      * - Batterie
        - Exemple
        - Publié
        - Modèle
        - Écart
      * - ``HeatingCoil``
        - ASHRAE 2021, ex. 2
        - 490 kW
        - 490,9 kW
        - +0,2 %
      * - ``CoolingCoil``, déshumidification
        - ASHRAE 2021, ex. 3
        - 197 kW
        - 199,1 kW
        - +1,1 %
      * - ``CoolingCoil_Expert``
        - ASHRAE 2008, ex. 3
        - 67,6 kW
        - 67,5 kW
        - −0,2 %
      * - ``CoolingCoil_Sensible``
        - ASHRAE 2008, ex. 1
        - 27,7 kW
        - 27,9 kW
        - +0,7 %
      * - ``CoolingCoil_Tc``
        - ASHRAE 2008, ex. 2
        - 46,6 kW
        - 46,8 kW
        - +0,5 %
      * - ``HeatingCoilNUT``
        - Çengel, ex. 11-6
        - 62,93 kW
        - 62,9 kW
        - moins de 0,1 %
      * - ``HeatingCoilNUT``, ancien calcul en option
        - Çengel, ex. 11-6
        - 62,93 kW
        - 54,9 kW
        - −12,7 %

   **Ce que disent les chiffres.** ``CoolingCoil`` ne retranche pas l'énergie emportée par l'eau
   condensée, d'où une partie du +1,1 %. Les exemples 1 et 2 d'ASHRAE 2008 arrondissent la chaleur
   massique de l'air à 1,0 au lieu de 1,006 kJ/(kg.K).

   **Conclusion.** Les puissances sont justes à environ 1 % près, sauf ``HeatingCoilNUT`` avec l'ancien
   calcul. Pour les batteries à sortie imposée, seul le bilan d'énergie est contrôlé : elles ne
   dimensionnent pas la surface. L'exemple de Çengel donne U et S à partir du résultat ; il contrôle la
   formule, pas la valeur de U.

Voir aussi
----------

* :doc:`cta_air_neuf` — chaîne complète air neuf (``FreshAir`` → batterie →
  humidificateur)
* :doc:`generic_ahu` — CTA paramétrable sur série chronologique
* :doc:`air_humide` — fonctions psychrométriques
* :doc:`nomenclature` — symboles et unités
