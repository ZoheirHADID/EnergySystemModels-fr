.. _composants_cta_melange:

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
