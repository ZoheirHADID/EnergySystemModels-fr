.. _rayonnement_fumees:

Rayonnement des fumées vers une paroi
=====================================

.. figure:: ../images/scene_rayonnement_des_fumees_four_cylindrique_et_cube_cengel_2015_vdi_2010.svg
   :alt: Scène PyqtSimulator : rayonnement des fumées dans un four cylindrique et dans un cube
   :align: center
   :width: 385px

   La scène livrée : le four cylindrique de Çengel et le cube du VDI.

À quoi ça sert
--------------

Au-dessus de 600 °C environ, les fumées chauffent surtout par rayonnement. Seuls la vapeur d'eau et le CO₂ rayonnent ;
l'azote et l'oxygène sont transparents. ``FlueGasRadiation`` calcule ce flux à partir de la composition des fumées, de leur
température et de la taille du volume.

Deux méthodes :

* ``'Leckner'`` : large domaine de températures et de pressions. C'est le choix par défaut ;
* ``'trois gaz gris'`` : à la pression atmosphérique, de 700 à 1 800 K.

Exemple : un carneau de fumées
------------------------------

Fumées de gaz naturel à 900 °C dans un carneau de 1 m de diamètre et 10 m de long, parois à 250 °C :

.. code-block:: python

   import math
   from ThermodynamicCycles.FlueGasRadiation import FlueGasRadiation

   def rayonner(**reglages):
       r = FlueGasRadiation.Object()
       r.y_CO2, r.y_H2O = 0.085, 0.165                 # fumées humides (mol/mol)
       r.T_gas_degC, r.T_wall_degC, r.eps_wall = 900.0, 250.0, 0.80
       r.shape, r.dimension = "cylindre infini (diamètre)", 1.0
       r.A_wall = math.pi * 1.0 * 10.0                 # paroi (m2)
       for nom, valeur in reglages.items():
           setattr(r, nom, valeur)
       r.calculate()
       return r

   r = rayonner()
   print(r.df.drop("Timestamp"))
   print(f"coefficient équivalent : {r.h_rad:.0f} W/m2.K")

Sortie réelle :

.. code-block:: text

                            FlueGasRadiation
   Longueur de faisceau (m)             0.94
   Émissivité du gaz (-)             0.26159
   Absorptivité du gaz (-)          0.364377
   Flux net (kW/m2)                24.332049
   Puissance (kW)                 764.413879
   coefficient équivalent : 37 W/m2.K

Le **coefficient équivalent** se compare directement à un coefficient de convection. Ajoutez les deux pour calculer
l'échange total.

La température et la taille
---------------------------

.. code-block:: python

   print("fumées      flux        coefficient")
   for T in (400.0, 600.0, 900.0, 1200.0):
       r = rayonner(T_gas_degC=T)
       print(f"{T:5.0f} °C {r.q_net/1e3:6.1f} kW/m2 {r.h_rad:8.0f} W/m2.K")

   print("diamètre   émissivité    flux")
   for D in (0.1, 0.5, 1.0, 3.0):
       r = rayonner(dimension=D)
       print(f"{D:5.1f} m {r.eps_gas:12.2f} {r.q_net/1e3:9.1f} kW/m2")

Sortie réelle :

.. code-block:: text

   fumées      flux        coefficient
     400 °C    2.0 kW/m2       14 W/m2.K
     600 °C    7.6 kW/m2       22 W/m2.K
     900 °C   24.3 kW/m2       37 W/m2.K
    1200 °C   52.3 kW/m2       55 W/m2.K
   diamètre   émissivité    flux
     0.1 m         0.09       8.4 kW/m2
     0.5 m         0.20      18.6 kW/m2
     1.0 m         0.26      24.3 kW/m2
     3.0 m         0.38      34.1 kW/m2

Un gros volume de fumées rayonne plus qu'un petit à la même température. C'est pourquoi le rayonnement domine dans un foyer
et compte peu entre des tubes serrés.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 26 26 48

   * - Attribut
     - Défaut
     - Rôle
   * - ``y_CO2``, ``y_H2O``
     - à saisir
     - Fractions molaires des fumées **humides**
   * - ``P_gas``
     - ``101325.0``
     - Pression absolue (Pa)
   * - ``T_gas_degC``, ``T_wall_degC``
     - à saisir
     - Températures des fumées et de la paroi
   * - ``eps_wall``
     - à saisir
     - Émissivité de la paroi, entre 0 et 1
   * - ``shape``, ``dimension``
     - ``'quelconque (3,6 V/A)'``
     - Forme du volume et sa dimension (m) : sphère, cylindres, cube, lame plane…
   * - ``V_gas``, ``A_wall``
     - ``None``
     - Volume et surface : exigés pour une forme quelconque. Sans ``A_wall``, seul le flux par m² est donné.
   * - ``method``
     - ``'Leckner'``
     - ``'Leckner'`` ou ``'trois gaz gris'``

La **longueur de faisceau** ``L_beam`` est la distance moyenne parcourue par le rayonnement dans le gaz.

Variante : comparer les deux méthodes
-------------------------------------

.. code-block:: python

   # variante : les deux méthodes, puis une paroi réfléchissante
   for T in (700.0, 1000.0, 1300.0):
       a, b = (rayonner(T_gas_degC=T, T_wall_degC=450.0, method=m) for m in ("Leckner", "trois gaz gris"))
       print(f"{T:5.0f} °C : Leckner {a.q_net/1e3:5.1f} kW/m2, trois gaz gris {b.q_net/1e3:5.1f} kW/m2")
   for eps in (0.95, 0.80, 0.30):
       print(f"paroi d'émissivité {eps:.2f} : {rayonner(eps_wall=eps).q_net/1e3:.1f} kW/m2")

Sortie réelle :

.. code-block:: text

     700 °C : Leckner   8.8 kW/m2, trois gaz gris   6.9 kW/m2
    1000 °C : Leckner  29.2 kW/m2, trois gaz gris  21.9 kW/m2
    1300 °C : Leckner  60.9 kW/m2, trois gaz gris  43.7 kW/m2
   paroi d'émissivité 0.95 : 26.0 kW/m2
   paroi d'émissivité 0.80 : 24.3 kW/m2
   paroi d'émissivité 0.30 : 14.3 kW/m2

Les deux méthodes s'écartent à haute température. Si le résultat commande un choix important, calculez les deux et gardez
l'écart comme incertitude.

Cas refusés
-----------

.. code-block:: python

   essais = [
       ("fractions impossibles", dict(y_CO2=0.6, y_H2O=0.6)),
       ("fumées trop froides", dict(T_gas_degC=80.0)),
       ("volume trop petit", dict(dimension=0.005)),
       ("trois gaz gris sous pression", dict(method="trois gaz gris", P_gas=5e5)),
       ("paroi impossible", dict(eps_wall=1.3)),
   ]
   for nom, reglages in essais:
       try:
           rayonner(**reglages)
           print(nom, ": accepté")
       except ValueError as e:
           print(f"{nom} : {e}")

Sortie réelle :

.. code-block:: text

   fractions impossibles : CO2 et H2O : fractions >= 0, somme dans ]0 ; 1] exigées
   fumées trop froides : Leckner : température du gaz de 373 à 2473 K exigée (reçu 353 K)
   volume trop petit : CO2 : pL = 0.0405 bar.cm, relation de Leckner tracée de 0.1 à 500
   trois gaz gris sous pression : trois gaz gris : pression de 0.95 à 1.05 bar exigée (reçu 5)
   paroi impossible : émissivité de paroi dans ]0 ; 1] exigée

Pièges
------

* **Fumées humides, pas sèches.** Un analyseur donne souvent le CO₂ sur fumées sèches : convertissez-le.
* **La suie n'est pas comptée.** Une flamme jaune rayonne bien plus que ce calcul.
* **La convection n'est pas incluse.** Le flux donné est le rayonnement seul.
* **Température uniforme.** Dans un long carneau, découpez en tronçons.

Dans PyqtSimulator
------------------

Le nœud **« Rayonnement des fumées (CO2, H2O) »** (op 807) est autonome.

Scène livrée : :doc:`../interface/scenes/rayonnement_des_fumees_four_cylindrique_et_cube_cengel_2015_vdi_2010`.

.. admonition:: Validation : Çengel 2015, Lienhard 2000, VDI Heat Atlas 2010
   :class: validation

   Valeurs reprises du test ``test/Reference/test_flue_gas_radiation.py`` de la bibliothèque.

   .. list-table::
      :header-rows: 1
      :widths: 54 18 16 12

      * - Cas
        - Publié
        - Modèle
        - Écart
      * - Cylindre de 5 m, 1 200 K, 2 atm, Leckner (Çengel 2015, exemples 13-14 et 13-15, p. 807-809)
        - 5,69 MW
        - 5,36 MW
        - −6 %
      * - Cylindre de 0,4 m, 1 200 °C, Leckner (Lienhard 2000, exemple 10.11, p. 525)
        - 25,1 kW/m²
        - 24,0 kW/m²
        - −4 %
      * - Cube de 1 m, 1 400 °C, trois gaz gris (VDI 2010, K3, exemple 1, p. 986)
        - 238 kW
        - 242 kW
        - +2 %
      * - Même cube, Leckner
        - 238 kW
        - 308 kW
        - **+29 %**

   **À retenir** : au-dessus de 1 100 °C environ, Leckner dépasse les abaques repris par le VDI. Pour des fumées très chaudes
   à la pression atmosphérique, préférez ``'trois gaz gris'``.

Voir aussi
----------

* :doc:`../002-thermodynamic_cycles/foyer_rayonnant` : température de sortie d'un foyer, qui utilise ce modèle ;
* :doc:`../002-thermodynamic_cycles/chaudiere_recuperation` : échange par convection après le foyer ;
* :doc:`reseau_thermique` : assembler plusieurs échanges.
