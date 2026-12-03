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
   w_{target} = \mathrm{Air\_w}(P_{v,sat}, RH_o, 101325) \;,\quad
   h_i = \mathrm{Air\_h}(T_o, w_{target})

*Vapeur* — apport d'enthalpie de la vapeur injectée (variable supplémentaire
:math:`h_o`) :

.. math::

   h_o - h_i = \frac{w_{target} - w_i}{1000}\,h_{vap}
   \qquad h_{vap} = C_{pv}\,T_{vap} + L_{lv} \approx 2676\ \mathrm{kJ/kg}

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
   * - ``RH_out_target``
     - Humidité relative de consigne
     - %
     - ``60``
   * - ``P_drop``
     - Perte de charge
     - Pa
     - ``0``
   * - ``Llv``
     - Chaleur latente de vaporisation
     - kJ/kg
     - ``2500.8``
   * - ``T_vap``
     - Température vapeur injectée
     - °C
     - ``100``
   * - ``Cpv``
     - Chaleur massique vapeur
     - kJ/kg·K
     - ``1.8262``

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

   11.87 58.11 0.008216740601793176 0.0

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
   * - ``T_vap``, ``Llv``, ``Cpv``
     - Vapeur injectée : utiles seulement en ``"vapeur"``
     - 100 ; 2500,8 ; 1,8262
     - °C ; kJ/kg ; kJ/kg·K

Variante : même consigne, humidification vapeur
-----------------------------------------------

Même consigne (5 g/kg), autre technologie : l'adiabatique refroidit l'air
(11,87 degres C, enthalpie conservée, ``Q_th = 0``), la vapeur le réchauffe
(18,36 degres C) en apportant 22,05 kW. L'eau consommée est identique - c'est la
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

   18.36 38.27 0.008217 22.05

.. admonition:: Validation : l'exemple publié
   :class: validation

   **Humidification adiabatique** : l'état de sortie suit une ligne d'enthalpie constante (ASHRAE ch.1).

   Source : **ASHRAE Handbook — Fundamentals, 2021 SI**, ch.1.

