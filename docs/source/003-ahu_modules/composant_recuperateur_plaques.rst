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
   \qquad \eta_{app} = \max\!\big(\min(\eta_T, \eta_{cible}),\,0\big)

:math:`\eta_{app}` est publiée dans ``T_efficiency_applied`` ; l'entrée ``T_efficiency`` n'est pas modifiée.

Température de sortie de l'air neuf (l'humidité absolue reste constante,
:math:`w_{1o} = w_{1i}`) :

.. math::

   T_{1o} = T_{1i} + \frac{\dot m_{dry,min}\,(\eta_{app}/100)\,(T_{2i} - T_{1i})}{F_{dry,1}}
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
(``Inlet1.T > T_target``) : aucun échange, puissance et efficacité appliquée nulles, air extrait rejeté tel quel. Les débits d'air sec sont conservés.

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
   * - ``T_efficiency_applied``
     - Efficacité réellement appliquée (calculée) : réduite si ``T_target`` limite l'échange
     - %
     - ``None``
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

   13.22 67.04093676388445 47.39796950262319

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
     - Efficacité de température demandée ; bornée par le plafond ci-dessous.
       La valeur saisie est conservée d'un calcul à l'autre ; lisez l'efficacité réelle dans
       ``T_efficiency_applied``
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

Même échangeur, plusieurs températures extérieures
--------------------------------------------------

.. code-block:: python

   # variante : le même objet, de l'hiver à la mi-saison (T_target = 16 °C)
   for T in (-5, 12, 18, -5):
       neuf = FreshAir(); neuf.T = T; neuf.RH = 80; neuf.F_m3h = 10000; neuf.calculate()
       hx.Inlet1 = neuf.Outlet
       hx.calculate()
       print(f"{T:3d} °C : demandée {hx.T_efficiency} %, appliquée {hx.T_efficiency_applied:.1f} %, "
             f"soufflage {hx.Outlet1.T:.1f} °C, {hx.heat_transfer:.1f} kW")

Sortie réelle :

.. code-block:: text

    -5 °C : demandée 75 %, appliquée 75.0 %, soufflage 13.2 °C, 67.0 kW
    12 °C : demandée 75 %, appliquée 41.5 %, soufflage 16.0 °C, 13.9 kW
    18 °C : demandée 75 %, appliquée 0.0 %, soufflage 18.0 °C, 0.0 kW
    -5 °C : demandée 75 %, appliquée 75.0 %, soufflage 13.2 °C, 67.0 kW

À 12 °C, l'efficacité est réduite pour ne pas dépasser 16 °C. À 18 °C, l'air neuf est déjà au-dessus de la consigne : rien
n'est échangé. Jusqu'à la version 202612230300, ``T_efficiency`` gardait la valeur réduite pour les calculs suivants, et la
puissance du calcul précédent restait affichée quand rien n'était échangé.

Variante : efficacité abaissée à 60 %
-------------------------------------

Moins d'efficacité, moins de récupération : l'air neuf sort à 9,57 degres C au
lieu de 14,43 degres C avec 80 %, l'air extrait à 8,84 degres C, et le transfert tombe à 53,6 kW.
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

   9.57 8.84 60 53.631

.. _validation_heatplate_ashrae_ex5:

Validation chiffrée : ASHRAE HVAC S&E 2024, ch. 26, exemple 5
-------------------------------------------------------------

**Résultat.** La récupération sensible d'hiver de l'exemple rend 6,60 °C au
soufflage pour 6,7 publiés, −1,54 °C au rejet pour −1,7 et 148,6 kW pour 148.

**Source** (relue) : *ASHRAE Handbook — HVAC Systems and Equipment*, 2024 SI,
ch. 26, **Example 5 p. 26.33-26.34** : 6 kg/s d'air extrait à 23 °C / 10 %
préchauffent 6 kg/s d'air neuf à −18 °C / 60 %, efficacité mesurée 60 %,
pas de transfert latent ; le livre prend c_p = 1 kJ/kg·K : q_max = 246 kW,
q = 148 kW, t2 = 6,7 °C, t4 = −1,7 °C.

.. code-block:: python

   from AHU.air_humide import air_humide as ah
   from AHU.FreshAir.FreshAir import Object as FreshAir
   from AHU.HeatRecovery.Heat_plate_exchanger import Object as HeatPlate

   # ASHRAE HVAC Systems and Equipment 2024 SI, ch. 26, Example 5 p. 26.33-26.34 :
   # récupération sensible en hiver, 6 kg/s de chaque côté, efficacité 60 %.
   # Air neuf -18 °C / 60 %, air extrait 23 °C / 10 %, cp de l'air pris à 1 kJ/kg·K.
   # Publié : t2 = 6,7 °C, t4 = -1,7 °C, q = 148 kW.
   def air(T, RH, F_sec):
       a = FreshAir()
       a.T, a.RH = T, RH
       a.F = F_sec * (1 + ah.Air_w(T_db=T, RH=RH) / 1000)   # 6 kg/s d'air sec
       a.calculate()
       return a

   neuf, extrait = air(-18, 60, 6.0), air(23, 10, 6.0)
   plaque = HeatPlate()
   plaque.T_efficiency = 60
   plaque.T_target = 30          # plafond hors d'atteinte : efficacité non bridée
   plaque.Inlet1 = neuf.Outlet
   plaque.Inlet2 = extrait.Outlet
   plaque.calculate()
   print(f"t2_C   {plaque.Outlet1.T:.2f}   (publié 6.7)")
   print(f"t4_C   {plaque.Outlet2.T:.2f}   (publié -1.7)")
   print(f"q_kW   {plaque.heat_transfer:.1f}   (publié 148)")

Sortie réelle :

.. code-block:: text

   t2_C   6.60   (publié 6.7)
   t4_C   -1.54   (publié -1.7)
   q_kW   148.6   (publié 148)

**Pourquoi −0,10 K au soufflage.** L'efficacité porte sur les températures :
t2 = −18 + 0,6 × 41 = 6,6 °C. Le livre arrondit d'abord q = 0,6 × 246 =
147,6 à 148 kW, puis calcule t2 = −18 + 148/6 = 6,67, soit 6,7.

**Pourquoi +0,16 K au rejet et +0,4 % sur q.** Le livre prend c_p = 1 kJ/kg·K ;
le modèle travaille en enthalpies d'air humide (c_p ≈ 1,006 plus la vapeur) :
148,6 kW côté air neuf, puis t4 par le bilan en enthalpie côté air extrait,
−1,54 °C contre −1,7 au c_p constant.

**Piège.** ``heat_transfer`` est en **kW** (Δh en kJ/kg × kg/s d'air sec) ;
avant la version 3e760e1e de la bibliothèque, le commentaire du code annonçait
des W.

.. admonition:: Validation : ASHRAE HVAC S&E 2024 SI, ch. 26, Ex. 5 p. 26.33-26.34, relu
   :class: validation

   **Montage** : deux ``FreshAir`` à 6 kg/s d'air sec, efficacité 60 %,
   ``T_target`` hors d'atteinte (30 °C).

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - t2_C
        - 6,7
        - 6.60
        - −0,10 K (q arrondi à 148 dans le livre)
      * - t4_C
        - −1,7
        - −1.54
        - +0,16 K (c_p constant du livre)
      * - q_kW
        - 148
        - 148.6
        - +0,4 %

   **Conclusion.** Efficacité sensible et bilan des deux flux validés (détail :
   :ref:`validation_heatplate_ashrae_ex5`). Le modèle **impose** l'efficacité
   (donnée constructeur, comme dans l'exemple) : il ne la calcule pas par
   ε-NUT.
