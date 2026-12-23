.. _composant_humidificateur:

Humidificateur — ``Humidifier``
================================

L'humidification de l'air soufflé, par injection de vapeur ou
évaporation adiabatique.


.. figure:: ../images/schema_humidifier.svg
   :alt: Schéma de l'humidificateur Humidifier
   :align: center
   :width: 100%

   Forme, ports et raccordement ; paramètres sous leur nom de code, avec leur valeur par défaut.

**Rôle.** Porte l'humidité absolue de l'air à une consigne ``wo_target``. Deux
technologies : humidification **adiabatique** (à eau, enthalpie conservée) ou à
**vapeur** (apport d'enthalpie). L'état de sortie est résolu numériquement
(``scipy.optimize.fsolve``).

**Connecteurs.** ``Inlet``, ``Outlet`` (``AirPort``).

**Équations** (module ``AHU.Humidification.Humidifier``). L'humidification n'a
lieu que si ``wo_target > wi`` (sinon l'air traverse sans changement,
``F_water = 0``, ``Q_th = 0``).

*Adiabatique* — enthalpie conservée (:math:`h_o = h_i`). Le système résolu fixe
:math:`(P_{v,sat}, T_o, RH_o)` par :

.. math::

   P_{v,sat} = \mathrm{Air\_Pv\_sat}(T_o) \;,\quad
   w_{target} = \mathrm{Air\_w}(P_{v,sat}, RH_o, P_i) \;,\quad
   h_i = \mathrm{Air\_h}(T_o, w_{target})

où :math:`P_i` est la pression du port d'entrée.

*Vapeur* — apport d'enthalpie de la vapeur injectée (variable supplémentaire
:math:`h_o`) :

.. math::

   h_o - h_i = \frac{w_{target} - w_i}{1000}\,h_{vap}
   \qquad h_{vap} = h_g(T_{vap})\ \text{(CoolProp)} = 2675{,}6\ \mathrm{kJ/kg}\ \text{à 100 °C}

Dans les deux cas, débit d'air sec, consommation d'eau et puissance thermique :

.. math::

   \dot m_{dry} = \frac{F}{1 + w_i/1000}
   \qquad
   \dot m_{water} = \dot m_{dry}\,\frac{w_{target} - w_i}{1000}\ [\mathrm{kg/s}]

.. math::

   \dot Q_{th} = (h_o - h_i)\,\dot m_{dry}

Le port de sortie prend :math:`w_{out} = w_{target}`,
:math:`P_{out} = P_{in} - \Delta P`, :math:`h_{out} = h_o`.

**Paramètres** (``__init__``) :

.. list-table::
   :header-rows: 1
   :widths: 25 40 15 20

   * - Attribut
     - Description
     - Unité
     - Défaut
   * - ``HumidType``
     - ``"adiabatique"`` ou ``"vapeur"``
     - —
     - ``"adiabatique"``
   * - ``wo_target``
     - Humidité absolue de consigne
     - g/kg air sec
     - ``10``
   * - ``td_out_target``
     - Point de rosée de consigne, à la place de ``wo_target`` (pas les deux)
     - °C
     - ``None``
   * - ``RH_out_target``
     - **Sans effet** : réglez ``wo_target`` ou ``td_out_target``
     - %
     - ``60``
   * - ``P_drop``
     - Perte de charge
     - Pa
     - ``0``
   * - ``T_vap``
     - Température de la vapeur saturée injectée ; fixe ``h_vap`` (CoolProp)
     - °C
     - ``100``
   * - ``Llv``, ``Cpv``
     - Conservés pour compatibilité, **ne servent plus au calcul** depuis que
       ``h_vap`` vient de CoolProp
     - kJ/kg ; kJ/kg·K
     - ``2500.8`` ; ``1.8262``

**Exemple.**

.. code-block:: python

   from AHU.Humidification.Humidifier import Object as Humidifier
   from AHU.FreshAir.FreshAir import Object as FreshAir

   amont = FreshAir(); amont.T = 18; amont.RH = 20; amont.F_m3h = 10000; amont.calculate()

   hmd = Humidifier()
   hmd.HumidType = "adiabatique"
   hmd.wo_target = 5          # g/kg d'air sec, atteignable (voir ci-dessous)
   hmd.Inlet = amont.Outlet
   hmd.calculate()
   print(hmd.Outlet.T, hmd.Outlet.RH, hmd.F_water, hmd.Q_th)

Sortie réelle :

.. code-block:: text

   11.87 58.11 0.00823436244562168 0.0

**Au-delà de la saturation, une exception.** En humidification adiabatique,
l'air suit une enthalpie constante et se refroidit en s'humidifiant ; il finit
par saturer. Une consigne ``wo_target`` qui mènerait au-delà de 100 % d'humidité
relative lève une ``ValueError`` qui chiffre l'état impossible (jusqu'au
28/09/2026, le modèle publiait sans alerte une HR de 113 % ou 153 %).

.. code-block:: python

   from AHU.Humidification.Humidifier import Object as Humidifier
   from AHU.FreshAir.FreshAir import Object as FreshAir

   # Éprouver le modèle : cibles croissantes depuis de l'air à 18 °C / 20 % HR
   for wo in (5, 6, 7, 8):          # g/kg d'air sec
       amont = FreshAir(); amont.T = 18; amont.RH = 20; amont.F_m3h = 10000; amont.calculate()
       hmd = Humidifier(); hmd.HumidType = "adiabatique"; hmd.wo_target = wo
       hmd.Inlet = amont.Outlet
       try:
           hmd.calculate()
           print(f"wo_target = {wo} g/kg -> T = {hmd.Outlet.T:5.2f} °C, RH = {hmd.Outlet.RH:6.2f} %")
       except ValueError as err:
           print(f"wo_target = {wo} g/kg -> ValueError : {err}")

Sortie réelle :

.. code-block:: text

   wo_target = 5 g/kg -> T = 11.87 °C, RH =  58.11 %
   wo_target = 6 g/kg -> T =  9.39 °C, RH =  82.13 %
   wo_target = 7 g/kg -> ValueError : Humidifier (adiabatique) : wo_target = 7 g/kg n'est pas atteignable depuis l'air d'entrée (w = 2.545 g/kg, h = 24.56 kJ/kg) : la sortie serait à HR = 113.2 % (T = 6.92 °C), au-delà de la saturation. Réduisez wo_target ou réchauffez l'air en amont.
   wo_target = 8 g/kg -> ValueError : Humidifier (adiabatique) : wo_target = 8 g/kg n'est pas atteignable depuis l'air d'entrée (w = 2.545 g/kg, h = 24.56 kJ/kg) : la sortie serait à HR = 153.2 % (T = 4.46 °C), au-delà de la saturation. Réduisez wo_target ou réchauffez l'air en amont.

Depuis 18 °C / 20 % HR (2,545 g/kg), la saturation est franchie entre 6 et
7 g/kg. Pour aller plus loin, réchauffez l'air en amont (batterie chaude) ou
passez en humidification ``"vapeur"``, qui apporte aussi de l'enthalpie. Dans
une CTA complète (:doc:`generic_ahu`), une ligne dont la consigne est
inatteignable apparaît avec des ``NaN`` et son message dans la colonne
``Erreur``.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 42 20 14

   * - Paramètre
     - Effet
     - Plage usuelle
     - Unité
   * - ``HumidType``
     - ``"adiabatique"`` (eau, enthalpie conservée) ou ``"vapeur"``
       (apport d'enthalpie)
     - deux valeurs
     - —
   * - ``wo_target``
     - Humidité absolue visée ; doit rester **sous la saturation** à la
       température de sortie
     - 4 à 9
     - g/kg air sec
   * - ``P_drop``
     - Perte de charge de la section
     - 0 à 100
     - Pa
   * - ``T_vap``
     - Vapeur saturée injectée : utile seulement en ``"vapeur"``
     - 100 à 180
     - °C

Variante : même consigne, humidification vapeur
-----------------------------------------------

Même consigne (5 g/kg), autre technologie : l'adiabatique refroidit l'air
(11,87 degres C, enthalpie conservée, ``Q_th = 0``), la vapeur le réchauffe
(18,34 degres C) en apportant 22,03 kW. L'eau consommée est identique - c'est la
même masse à évaporer.

.. code-block:: python

   # variante : humidification vapeur, même consigne de 5 g/kg
   from AHU.Humidification.Humidifier import Object as Humidifier
   from AHU.FreshAir.FreshAir import Object as FreshAir

   amont = FreshAir(); amont.T = 18; amont.RH = 20; amont.F_m3h = 10000; amont.calculate()

   hmd = Humidifier()
   hmd.HumidType = "vapeur"
   hmd.wo_target = 5
   hmd.Inlet = amont.Outlet
   hmd.calculate()
   print(round(hmd.Outlet.T, 2), round(hmd.Outlet.RH, 2),
         round(hmd.F_water, 6), round(hmd.Q_th, 2))

Sortie réelle :

.. code-block:: text

   18.34 38.32 0.008234 22.03

.. _validation_humidifier_ashrae_ex5:

Validation chiffrée : ASHRAE 2021, ch. 1, exemple 5 (vapeur)
------------------------------------------------------------

**Résultat.** L'humidification à la vapeur de l'exemple rend 21,13 °C pour
21 °C publiés et 15,11 g/s de vapeur pour 15,0.

**Source** (relue) : *ASHRAE Handbook — Fundamentals*, 2021 SI, ch. 1,
**Example 5 p. 1.15** : air à 20 °C sec / 8 °C humide, 2 kg/s d'air sec,
porté à une rosée de 13 °C par vapeur saturée à 110 °C (h_g = 2 691,07 kJ/kg,
Table 3) ; lu sur le diagramme : W1 = 0,0018, W2 = 0,0093, t2 = 21 °C ;
vapeur 2 × 1000 × (0,0093 − 0,0018) = 15,0 g/s.

.. code-block:: python

   from AHU.air_humide import air_humide as ah
   from AHU.FreshAir.FreshAir import Object as FreshAir
   from AHU.Humidification.Humidifier import Object as Humidifier

   # ASHRAE Fundamentals 2021 SI, ch. 1, Example 5 p. 1.15 : air à 20 °C sec / 8 °C humide,
   # 2 kg/s d'air sec, porté à une rosée de 13 °C par injection de vapeur saturée à 110 °C.
   # Publié (diagramme) : W1 = 1,8 g/kg, W2 = 9,3 g/kg, t2 = 21 °C, vapeur 15,0 g/s.
   RH1 = ah.Air_RH(T_db=20, T_wb=8)
   w1 = ah.Air_w(T_db=20, RH=RH1)
   amont = FreshAir()
   amont.T, amont.RH = 20, RH1
   amont.F = 2.0 * (1 + w1 / 1000)          # kg/s d'air humide pour 2 kg/s d'air sec
   amont.calculate()

   hmd = Humidifier()
   hmd.HumidType = "vapeur"
   hmd.T_vap = 110                          # vapeur saturée à 110 °C
   hmd.td_out_target = 13                 # consigne en point de rosée
   hmd.Inlet = amont.Outlet
   hmd.calculate()
   print(f"W1_g/kg     {w1:.2f}   (publié 1.8)")
   print(f"W2_g/kg     {hmd.wo_target:.2f}   (publié 9.3)")
   print(f"h_vap_kJ/kg {hmd.h_vap:.2f}   (Table 3 : 2691.07)")
   print(f"t2_C        {hmd.Outlet.T:.2f}   (publié 21)")
   print(f"vapeur_g/s  {1000 * hmd.F_water:.2f}   (publié 15.0)")

Sortie réelle :

.. code-block:: text

   W1_g/kg     1.78   (publié 1.8)
   W2_g/kg     9.33   (publié 9.3)
   h_vap_kJ/kg 2691.06   (Table 3 : 2691.07)
   t2_C        21.13   (publié 21)
   vapeur_g/s  15.11   (publié 15.0)

**Pourquoi +0,13 K et +0,7 %.** Le livre lit W1 et W2 sur le diagramme au
dixième de g/kg ; le modèle les calcule (1,78 et 9,33). L'enthalpie de la
vapeur, elle, est exacte : 2 691,06 kJ/kg (CoolProp) pour 2 691,07 en Table 3.
Le bilan refait à la main avec les W calculés donne aussi 21,14 °C : l'écart
vient de la lecture du diagramme.

**Piège.** Donnez ``wo_target`` (humidité absolue, g/kg) **ou**
``td_out_target`` (point de rosée, °C), pas les deux : le modèle refuse
(``ValueError``).

.. admonition:: Validation : ASHRAE Fundamentals 2021 SI, ch. 1, Ex. 5 p. 1.15, relu
   :class: validation

   **Montage** : 2 kg/s d'air sec à 20 °C / 8 °C humide, vapeur saturée à
   110 °C jusqu'à une rosée de 13 °C, ``HumidType = "vapeur"``.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - W2_g/kg
        - 9,3
        - 9.33
        - +0,03
      * - t2_C
        - 21
        - 21.13
        - +0,13 K
      * - vapeur_g/s
        - 15,0
        - 15.11
        - +0,7 %

   **Conclusion.** Humidification à la vapeur validée à la précision de lecture
   du diagramme (détail : :ref:`validation_humidifier_ashrae_ex5`). Le mode
   adiabatique suit la même chaîne à enthalpie constante (h_o = h_i).
