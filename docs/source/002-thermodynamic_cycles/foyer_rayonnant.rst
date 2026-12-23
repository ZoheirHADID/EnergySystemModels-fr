.. _foyer_rayonnant:

Foyer de four ou de chaudière : chaleur rayonnée et température de sortie
=========================================================================

.. figure:: ../images/scene_foyer_temperature_de_sortie_et_flux_vdi_2010_mullinger_2014.svg
   :alt: Scène PyqtSimulator : foyers du VDI Heat Atlas et de Mullinger
   :align: center
   :width: 385px

   La scène livrée : le foyer au méthane du VDI et le four de Mullinger.

À quoi ça sert
--------------

Dans un foyer, la flamme chauffe les parois surtout par rayonnement. Ces classes donnent la chaleur reçue par les parois et
la température des fumées qui partent vers les surchauffeurs, l'économiseur ou la cheminée :

.. list-table::
   :header-rows: 1
   :widths: 46 26 28

   * - Question
     - Classe
     - Résultat principal
   * - À quelle température sortent les fumées de mon foyer ?
     - ``RadiantFurnace``
     - ``T_out_degC``, ``Q_walls_W``, ``q_wall``
   * - Quelle taille de foyer pour une température de sortie visée ?
     - ``RadiantFurnaceDesign``
     - ``width``, ``height``, ``A_total``

Exemple : le foyer d'une chaudière à gaz de 10 MW
-------------------------------------------------

10 MW de gaz naturel (PCI), 4,4 kg/s de fumées, 60 m² de parois d'eau à 230 °C :

.. code-block:: python

   from ThermodynamicCycles.RadiantFurnace import RadiantFurnace, RadiantFurnaceDesign

   def bruler(f, **reglages):
       f.Q_fuel_W, f.F_gas_kg_s = 10e6, 4.4             # combustible (PCI), fumées
       f.cp_gas = 1270.0                                # moyenne entre 25 °C et la sortie (J/kg.K)
       f.T_wall_degC, f.eps_wall, f.h_conv = 230.0, 0.80, 6.0
       f.y_CO2, f.y_H2O, f.y_O2 = 0.085, 0.165, 0.025   # fumées humides (mol/mol)
       for nom, valeur in reglages.items():
           setattr(f, nom, valeur)
       f.calculate()
       return f

   existant = dict(A_cooled=60.0, L_beam=1.7)           # parois (m2), longueur de faisceau (m)
   f = bruler(RadiantFurnace.Object(), **existant)
   print(f.df.drop("Timestamp"))

Sortie réelle :

.. code-block:: text

                                       RadiantFurnace
   Fumées en sortie (°C)                  1140.755828
   Gaz rayonnant (°C)                     1140.755828
   Flamme adiabatique (°C)                1814.549034
   Reçu par les parois refroidies (kW)     3765.15643
   Flux moyen (kW/m2)                       62.752607
   Pertes du réfractaire (kW)                     0.0
   Rendement du foyer (%)                   37.651564
   Émissivité du gaz (-)                     0.289736
   Résidu (-)                                     0.0

* **Fumées en sortie** : 1 141 °C. C'est la température à donner au premier échangeur qui suit.
* **Flux moyen** : 63 kW/m². Comparez-le à la limite du constructeur ; le flux local peut être bien plus élevé.
* **Rendement du foyer** : 38 % de la chaleur est cédée dans le foyer. Le reste part avec les fumées.

La **longueur de faisceau** vaut 3,6 fois le volume du foyer divisé par la surface de ses parois.

Le foyer à charge partielle
---------------------------

.. code-block:: python

   print("puissance   fumées en sortie   rendement     flux")
   for MW in (3, 5, 7.5, 10, 12):
       f = bruler(RadiantFurnace.Object(), Q_fuel_W=MW*1e6, F_gas_kg_s=0.44*MW, **existant)
       print(f"{MW:5.1f} MW {f.T_out_degC:13.0f} °C {100*f.efficiency:12.0f} % {f.q_wall/1e3:9.0f} kW/m2")

Sortie réelle :

.. code-block:: text

   puissance   fumées en sortie   rendement     flux
     3.0 MW           832 °C           55 %        27 kW/m2
     5.0 MW           958 °C           48 %        40 kW/m2
     7.5 MW          1064 °C           42 %        52 kW/m2
    10.0 MW          1141 °C           38 %        63 kW/m2
    12.0 MW          1190 °C           35 %        70 kW/m2

À 3 MW, les fumées sortent 300 °C plus froides qu'à 10 MW. Une vapeur surchauffée en aval sera donc moins chaude à charge
partielle.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 30 20 50

   * - Attribut
     - Défaut
     - Rôle
   * - ``Q_fuel_W``, ``Q_preheat_W``
     - à saisir ; ``0``
     - Chaleur du combustible sur PCI, et chaleur apportée par l'air préchauffé (W)
   * - ``F_gas_kg_s``, ``cp_gas``
     - à saisir
     - Débit de fumées et chaleur massique **moyenne** entre l'ambiance et la sortie
   * - ``A_cooled``, ``L_beam``
     - à saisir
     - ``RadiantFurnace`` : surface refroidie (m²) et longueur de faisceau (m)
   * - ``A_refractory``, ``U_loss``
     - ``0``
     - Surface de réfractaire (m²) et sa déperdition (W/m²·K)
   * - ``T_wall_degC``, ``eps_wall``
     - à saisir
     - Température et émissivité des parois refroidies
   * - ``h_conv``
     - ``0``
     - Convection vers les parois (W/m²·K)
   * - ``y_CO2``, ``y_H2O``, ``y_O2``
     - à saisir ; ``0``
     - Composition des fumées humides ; elle fixe leur émissivité
   * - ``radiation``
     - ``'Leckner'``
     - Émissivité calculée (``'Leckner'``, ``'trois gaz gris'``) ou ``'émissivité donnée'`` avec ``eps_gas_given``
   * - ``exit_model``
     - ``'bien mélangé'``
     - ``'Hottel (4/3)'`` : fumées plus froides en sortie qu'au cœur du foyer
   * - ``T_out_design_degC``
     - à saisir
     - ``RadiantFurnaceDesign`` : température de sortie visée
   * - ``depth_ratio``, ``height_ratio``, ``cooled_fraction``
     - ``1`` ; à saisir ; ``1``
     - ``RadiantFurnaceDesign`` : proportions de la chambre et part de surface refroidie

``Outlet`` porte les fumées à la température de sortie, si leur composition est donnée.

Variante : dimensionner le foyer, préchauffer l'air
---------------------------------------------------

.. code-block:: python

   # variante : sortir à 1 100 °C, chambre deux fois plus profonde que large
   d = bruler(RadiantFurnaceDesign.Object(), T_out_design_degC=1100.0, height_ratio=1.0, depth_ratio=2.0)
   print(f"chambre {d.width:.2f} x {d.width*d.depth_ratio:.2f} x {d.height:.2f} m, {d.A_total:.0f} m2 de parois")
   print(f"dégagement : {d.q_volume/1e3:.0f} kW/m3")

   cas = {
       "référence": {},
       "air préchauffé, + 1,05 MW": dict(Q_preheat_W=1.05e6),
       "plus d'excès d'air": dict(F_gas_kg_s=5.4, y_CO2=0.069, y_H2O=0.139, y_O2=0.055),
       "flamme lumineuse, émissivité 0,6": dict(radiation="émissivité donnée", eps_gas_given=0.6),
   }
   for nom, reglages in cas.items():
       f = bruler(RadiantFurnace.Object(), **existant, **reglages)
       print(f"{nom:34s} parois {f.Q_walls_W/1e6:.2f} MW   sortie {f.T_out_degC:.0f} °C")

Sortie réelle :

.. code-block:: text

   chambre 2.60 x 5.21 x 2.60 m, 68 m2 de parois
   dégagement : 283 kW/m3
   référence                          parois 3.77 MW   sortie 1141 °C
   air préchauffé, + 1,05 MW          parois 4.41 MW   sortie 1214 °C
   plus d'excès d'air                 parois 2.92 MW   sortie 1058 °C
   flamme lumineuse, émissivité 0,6   parois 4.63 MW   sortie 986 °C

* Trop d'air refroidit la flamme : les parois reçoivent près d'un quart de chaleur en moins.
* Une flamme chargée de suie rayonne plus que des gaz propres. Un passage du fioul au gaz naturel décale donc la chaleur du
  foyer vers les échangeurs.

Cas refusés
-----------

.. code-block:: python

   essais = [
       ("fumées non décrites", dict(y_CO2=None)),
       ("émissivité impossible", dict(eps_wall=1.2)),
       ("flamme trop froide", dict(Q_fuel_W=1e5)),
       ("gaz gris avec réfractaire", dict(A_refractory=20.0, radiation="trois gaz gris")),
   ]
   for nom, reglages in essais:
       try:
           bruler(RadiantFurnace.Object(), **existant, **reglages)
           print(nom, ": accepté")
       except ValueError as e:
           print(f"{nom} : {e}")

Sortie réelle :

.. code-block:: text

   fumées non décrites : y_CO2 et y_H2O exigés, ou « émissivité donnée »
   émissivité impossible : émissivité de paroi dans ]0 ; 1] exigée
   flamme trop froide : flamme à 43 °C, pas plus chaude que la paroi
   gaz gris avec réfractaire : trois gaz gris avec réfractaire : non traité par la source ; Leckner ou émissivité donnée

Pièges
------

* **La chaleur massique** ``cp_gas`` **est une moyenne**, pas la valeur à la sortie. Avec un ``cp`` trop bas, la flamme calculée est trop chaude.
* **Suie, cendres et charbon** ne sont pas calculés. Donnez l'émissivité de la flamme.
* **Une seule température de gaz.** Le modèle ne dit rien des points chauds ni du profil de flux.
* **La méthode de Leckner surestime** le cas publié par le VDI de 10 % (voir la validation). Gardez cette marge.

Dans PyqtSimulator
------------------

Deux nœuds : **« Foyer de four ou de chaudière (existant) »** (op 808) et **« Foyer de four ou de chaudière
(dimensionnement) »** (op 809). Leur sortie se raccorde, par exemple, à une chaudière de récupération.

Scène livrée : :doc:`../interface/scenes/foyer_temperature_de_sortie_et_flux_vdi_2010_mullinger_2014`.

.. admonition:: Validation : VDI Heat Atlas 2010, Mullinger et Jenkins 2014
   :class: validation

   Valeurs reprises du test ``test/Reference/test_radiant_furnace.py`` de la bibliothèque.

   .. list-table::
      :header-rows: 1
      :widths: 56 18 14 12

      * - Cas
        - Publié
        - Modèle
        - Écart
      * - Méthane, 117 MW : fumées en sortie (VDI 2010, K5 § 3.2, p. 1010-1011)
        - 1 567 K
        - 1 567 K
        - 0
      * - Même cas : chaleur rayonnée
        - 28,38 MW
        - 28,38 MW
        - 0
      * - Même cas à l'envers : chambre
        - 5 × 5 × 15 m
        - 5,00 × 5,00 × 15,0 m
        - 0
      * - Four au gaz naturel : chaleur utile (Mullinger 2014, exemple 6.1, p. 222-226)
        - 21,42 MW
        - 21,42 MW
        - 0
      * - Four au charbon : chaleur utile, même exemple
        - 24,18 MW
        - 24,44 MW
        - +1,1 %

   Ces cas utilisent l'émissivité donnée par la source. Si elle est **calculée** par Leckner, le cas du VDI donne 31,3 MW
   rayonnés au lieu de 28,4 (+10 %) et 1 526 K en sortie au lieu de 1 567.

Voir aussi
----------

* :doc:`chaudiere_recuperation` : l'échangeur qui suit le foyer ;
* :doc:`cheminee_four_economiseur` : bilan d'un four industriel, tirage, économiseur ;
* :doc:`ng_boiler_efficiency` : rendement d'une chaudière à gaz.
