
Paramètres à personnaliser
--------------------------

Les réglages des composants de cette page qui pilotent le traitement de l'air :

.. list-table::
   :header-rows: 1
   :widths: 24 42 20 14

   * - Paramètre
     - Effet
     - Plage usuelle
     - Unité
   * - ``T``, ``RH`` (``FreshAir``)
     - État de l'air extérieur ou repris ; fixe ``w`` et ``h`` de tout l'aval
     - −15 à 35 ; 20 à 95
     - °C ; %
   * - ``F_m3h`` (``FreshAir``)
     - Débit d'air ; toutes les puissances lui sont proportionnelles
     - selon la CTA
     - m³/h
   * - part d'air neuf (``AirMix``)
     - Se règle par les débits des deux ``FreshAir`` ; plus d'air neuf, mélange
       plus froid l'hiver
     - 10 à 100
     - %
   * - ``T_efficiency`` (récupérateurs)
     - Efficacité de température du récupérateur
     - 50 à 85
     - %
   * - ``T_target`` (récupérateurs)
     - Plafond de soufflage : l'efficacité est bridée pour ne pas le dépasser
     - 14 à 20
     - °C
   * - ``HumidType``, ``wo_target`` (``Humidifier``)
     - Technologie et consigne d'humidité ; rester sous la saturation
     - 4 à 9
     - g/kg as

Variante : la part d'air neuf du mélange
----------------------------------------

Même CTA qu'à l'exemple ``AirMix`` (air neuf −5 °C / 80 %, air repris 20 °C /
45 %, 10 000 m³/h au total), en faisant varier la part d'air neuf :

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

À débit total constant, chaque tranche de 10 % d'air neuf refroidit le mélange
d'environ 2,5 K par ce temps d'hiver : de 17,3 °C à 10 % d'air neuf à −5 °C en
tout air neuf. C'est la batterie chaude en aval qui paie l'écart — d'où
l'intérêt d'un récupérateur sur l'air extrait quand la part d'air neuf est
imposée par l'hygiène.

Voir aussi
----------

- :doc:`../batteries` — batteries chaudes et froides ;
- :doc:`../cta_air_neuf` — chaîne complète air neuf → batterie → humidificateur ;
- :doc:`../generic_ahu` — CTA complètes sur série temporelle ;
- :doc:`../../interface/noeuds` — les nœuds *Chaîne d'air* de l'interface.
