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

.. _validation_airmix_ashrae_ex4:

Validation chiffrée : ASHRAE 2021, ch. 1, exemple 4
---------------------------------------------------

**Résultat.** Le mélange de l'exemple rend 19,63 °C pour 19,5 publié et
14,56 °C humide pour 14,6 ; la part d'air repris (en air sec) vaut 0,742,
comme le livre.

**Source** (relue) : *ASHRAE Handbook — Fundamentals*, 2021 SI, ch. 1,
**Example 4 p. 1.14** : 2 m³/s à 4 °C sec / 2 °C humide, 6,25 m³/s à 25 °C /
50 % ; rapport 0,742 par l'éq. (44), puis t3 et t3* lus à la règle sur le
diagramme.

.. code-block:: python

   from AHU.air_humide import air_humide as ah
   from AHU.FreshAir.AirMix import Object as AirMix
   from AHU.FreshAir.FreshAir import Object as FreshAir

   # ASHRAE Fundamentals 2021 SI, ch. 1, Example 4 p. 1.14 : 2 m3/s d'air extérieur
   # à 4 °C sec / 2 °C humide, mélangés à 6,25 m3/s d'air repris à 25 °C / 50 %.
   # Publié (règle sur le diagramme) : t3 = 19,5 °C, t3* = 14,6 °C.
   neuf = FreshAir()
   neuf.T = 4
   neuf.RH = ah.Air_RH(T_db=4, T_wb=2)      # l'exemple donne la température humide
   neuf.F_m3h = 2 * 3600
   neuf.calculate()
   repris = FreshAir()
   repris.T, repris.RH, repris.F_m3h = 25, 50, 6.25 * 3600
   repris.calculate()

   mx = AirMix()
   mx.Inlet1 = neuf.Outlet
   mx.Inlet2 = repris.Outlet
   mx.calculate()
   print(f"part_air_repris {mx.F_dry2 / (mx.F_dry1 + mx.F_dry2):.3f}   (publié 0.742)")
   print(f"t3_C            {mx.Outlet.T:.2f}   (publié 19.5)")
   print(f"t3_wb_C         {ah.Air_T_wb(T_db=mx.Outlet.T, w=mx.Outlet.w):.2f}   (publié 14.6)")

Sortie réelle :

.. code-block:: text

   part_air_repris 0.742   (publié 0.742)
   t3_C            19.63   (publié 19.5)
   t3_wb_C         14.56   (publié 14.6)

**Pourquoi +0,13 K.** Le livre place le point 3 à la règle sur le diagramme
(au demi-degré) ; le modèle fait le bilan d'enthalpie exact. Le rapport des
débits d'air sec, seule valeur calculée par le livre, est identique.

**Piège.** Le mélange se pondère par le débit d'**air sec**, pas par le débit
volumique : 2 et 6,25 m³/s donnent 0,742 et non 6,25 / 8,25 = 0,758.

.. admonition:: Validation : ASHRAE Fundamentals 2021 SI, ch. 1, Ex. 4 p. 1.14, relu
   :class: validation

   **Montage** : 2 m³/s d'air extérieur (4 °C / 2 °C humide) et 6,25 m³/s
   d'air repris (25 °C / 50 %), mélange adiabatique.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - part_air_repris
        - 0,742
        - 0.742
        - 0
      * - t3_C
        - 19,5
        - 19.63
        - +0,13 K
      * - t3_wb_C
        - 14,6
        - 14.56
        - −0,04 K

   **Conclusion.** Mélange adiabatique validé à la précision de lecture du
   diagramme (détail : :ref:`validation_airmix_ashrae_ex4`).
