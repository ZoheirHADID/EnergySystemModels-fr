.. _composant_melange:

Mélange air neuf / air repris — ``AirMix``
===========================================

La chambre de mélange : deux flux d'air (neuf et repris) réunis en un
seul, à la température et à l'humidité résultantes.

.. figure:: ../images/schema_airmix.svg
   :alt: AirMix — un flux d'air neuf froid et un flux d'air repris chaud
         entrent dans une chambre de mélange qui rend un air mélangé, par bilan
         massique et enthalpique
   :width: 100%
   :align: center

   Le mélange n'est pas un réglage : la température et l'humidité de sortie
   **découlent** des deux débits d'entrée. La part d'air neuf vaut
   ``F_neuf / F_tot`` — elle se constate, elle ne s'impose pas au composant.
   Sur l'exemple ci-dessous, 3 000 m³/h à −5 °C et 7 000 m³/h à 20 °C donnent
   12,03 °C.



**Rôle.** Mélange adiabatique de deux flux d'air humide (typiquement air neuf +
air repris). Le mélange se fait par bilan sur l'air sec.

**Connecteurs.** ``Inlet1``, ``Inlet2`` (``AirPort``), ``Outlet`` (``AirPort``).

**Équations** (module ``AHU.FreshAir.AirMix``). Débits d'air sec de chaque
flux :

.. math::

   \dot m_{dry,i} = \frac{F_i}{1 + w_i/1000}

Humidité absolue et enthalpie du mélange (moyennes pondérées par le débit d'air
sec) :

.. math::

   w_{out} = \frac{w_1\,\dot m_{dry,1} + w_2\,\dot m_{dry,2}}
                   {\dot m_{dry,1} + \dot m_{dry,2}}
   \qquad
   h_{out} = \frac{h_1\,\dot m_{dry,1} + h_2\,\dot m_{dry,2}}
                   {\dot m_{dry,1} + \dot m_{dry,2}}

Débit d'air humide et pression :

.. math::

   F_{out} = F_1 + F_2 \qquad P_{out} = \min(P_1, P_2)

Si un seul flux est renseigné, la sortie reprend cet unique flux.

**Paramètres.** Aucun paramètre de réglage : ``Inlet1``, ``Inlet2``, ``Outlet``,
``id`` (défaut ``1``). Les débits d'air sec ``F_dry1`` / ``F_dry2`` sont déduits.

**Exemple.**

.. code-block:: python

   from AHU.FreshAir.AirMix import Object as AirMix
   from AHU.FreshAir.FreshAir import Object as FreshAir

   neuf = FreshAir(); neuf.T = -5; neuf.RH = 80; neuf.F_m3h = 3000; neuf.calculate()
   repris = FreshAir(); repris.T = 20; repris.RH = 45; repris.F_m3h = 7000; repris.calculate()

   mx = AirMix()
   mx.Inlet1 = neuf.Outlet
   mx.Inlet2 = repris.Outlet
   mx.calculate()
   print(mx.Outlet.T, mx.Outlet.w, mx.Outlet.F)

Sortie réelle :

.. code-block:: text

   12.03 5.069486167212098 3.4206027177893485

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 42 20 14

   * - Paramètre
     - Effet
     - Plage usuelle
     - Unité
   * - part d'air neuf (rapport des débits)
     - Se règle par les débits des deux ``FreshAir`` ; plus d'air neuf,
       mélange plus froid l'hiver
     - 10 à 100
     - %
   * - ``T``, ``RH`` des entrées
     - États amont ; fixent ``w`` et ``h`` du mélange
     - −15 à 35 ; 20 à 95
     - °C ; %
   * - ``P_out`` (déduite)
     - Pression du mélange : ``min(P1, P2)``
     - —
     - Pa

Variante : la part d'air neuf du mélange
----------------------------------------

À débit total constant, chaque tranche de 10 pourcent d'air neuf refroidit le
mélange d'environ 2,5 K par ce temps d'hiver : de 17,3 degres C à 10 pourcent d'air neuf
à - 5 degres C en tout air neuf. C'est la batterie chaude en aval qui paie l'écart.

.. code-block:: python

   # variante : part d'air neuf de 10 à 100 % sur 10 000 m3/h
   from AHU.FreshAir.AirMix import Object as AirMix
   from AHU.FreshAir.FreshAir import Object as FreshAir

   print("air neuf   T mélange   w mélange")
   for part in (0.1, 0.3, 0.5, 1.0):
       neuf = FreshAir(); neuf.T = -5; neuf.RH = 80; neuf.F_m3h = 10000 * part; neuf.calculate()
       repris = FreshAir(); repris.T = 20; repris.RH = 45
       repris.F_m3h = max(10000 * (1 - part), 1e-6); repris.calculate()
       mx = AirMix(); mx.Inlet1 = neuf.Outlet; mx.Inlet2 = repris.Outlet
       mx.calculate()
       print(f"{100 * part:6.0f} %   {mx.Outlet.T:7.2f} °C   {mx.Outlet.w:6.3f} g/kg")

Sortie réelle :

.. code-block:: text

   air neuf   T mélange   w mélange
       10 %     17.29 °C    6.032 g/kg
       30 %     12.03 °C    5.069 g/kg
       50 %      6.95 °C    4.144 g/kg
      100 %     -5.00 °C    1.979 g/kg

.. admonition:: Validation : l'exemple publié
   :class: validation

   **Mélange de deux flux d'air humide** : bilan de masse et d'enthalpie ASHRAE ch.1 (le point de mélange est sur le segment des deux états).

   Source : **ASHRAE Handbook — Fundamentals, 2021 SI**, ch.1.

