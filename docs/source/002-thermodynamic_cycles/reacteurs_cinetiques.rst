.. _reacteurs_cinetiques:

Réacteur piston et réacteur agité
=================================

.. figure:: ../images/scene_reacteur_agite_ethylbenzene_al_malah_2017_ch_15.svg
   :alt: Scène PyqtSimulator : réacteur agité produisant de l'éthylbenzène
   :align: center
   :width: 385px

   La scène livrée : un réacteur agité qui produit de l'éthylbenzène.

À quoi ça sert
--------------

Ces deux modèles calculent ce qui sort d'un réacteur quand on connaît la **vitesse** des réactions :

.. list-table::
   :header-rows: 1
   :widths: 22 39 39

   * -
     - Réacteur piston
     - Réacteur agité continu
   * - Classe
     - ``PlugFlowReactor``
     - ``StirredTankReactor``
   * - Principe
     - Un tube : le gaz réagit en avançant
     - Une cuve parfaitement mélangée
   * - Phase
     - Gaz parfait
     - Liquide seul
   * - Température
     - Calculée (adiabatique, chauffé ou refroidi) ou imposée
     - Imposée

La vitesse suit une **loi de puissance** : :math:`r = A\, e^{-E/RT} \prod C_i^{n_i}`. ``A`` et ``E`` viennent d'un livre ou
d'essais ; la bibliothèque n'en propose aucun par défaut.

Exemple : craquage de l'acétone dans un tube
--------------------------------------------

L'acétone se décompose en cétène et méthane vers 760 °C. La réaction absorbe de la chaleur :

.. code-block:: python

   import math
   from ThermodynamicCycles.PlugFlowReactor import PlugFlowReactor

   def craquer(**reglages):
       p = PlugFlowReactor.Object()
       p.species = ["acetone", "ketene", "methane"]
       p.reactions = [{"nu": {"acetone": -1, "ketene": 1, "methane": 1},      # stœchiométrie
                       "orders": {"acetone": 1},                              # ordre 1
                       "A": math.exp(34.34), "E": 34222.0 * PlugFlowReactor.R}]      # 1/s, J/mol
       p.length, p.diameter = 3.0, 1.0
       p.Inlet.set_composition({"acetone": 1.0}, basis="mole", P=1.621e5, F=7850 / 3600)
       p.Inlet.T = 1035.0                                                     # K
       for nom, valeur in reglages.items():
           setattr(p, nom, valeur)
       p.calculate()
       return p

   p = craquer()
   print(f"conversion {100*p.conversion:.1f} %, sortie à {p.T_out - 273.15:.0f} °C ({p.status})")
   for L in (0.1, 1.0, 3.0, 12.0):
       p = craquer(length=L)
       print(f"{L:5.1f} m : conversion {100*p.conversion:4.1f} %, sortie {p.T_out - 273.15:3.0f} °C")

Sortie réelle :

.. code-block:: text

   conversion 22.4 %, sortie à 644 °C (converged)
     0.1 m : conversion  7.0 %, sortie 727 °C
     1.0 m : conversion 17.4 %, sortie 672 °C
     3.0 m : conversion 22.4 %, sortie 644 °C
    12.0 m : conversion 28.1 %, sortie 611 °C

Sans chauffage, le gaz se refroidit et la réaction s'éteint. Quadrupler la longueur ne fait gagner que 6 points.

La solution est de chauffer, avec beaucoup de petits tubes pour le même volume :

.. code-block:: python

   for nom, r in (("un tube de 1 m", {}), ("400 tubes de 50 mm", dict(diameter=0.05, n_tubes=400))):
       p = craquer(mode="coolant", T_coolant=1150.0, U=110.0, **r)
       print(f"{nom:19s}: {p.volume:.2f} m3, conversion {100*p.conversion:.0f} %, {p.Q_W/1e3:.0f} kW reçus")

Sortie réelle :

.. code-block:: text

   un tube de 1 m     : 2.36 m3, conversion 25 %, 207 kW reçus
   400 tubes de 50 mm : 2.36 m3, conversion 81 %, 2784 kW reçus

Exemple : éthylbenzène dans une cuve agitée
-------------------------------------------

L'éthylène réagit avec le benzène à 400 K. Une partie de l'éthylbenzène réagit encore et donne du diéthylbenzène :

.. code-block:: python

   from chemicals import CAS_from_any, MW
   from ThermodynamicCycles.FluidPort.FluidPort import FluidPort
   from ThermodynamicCycles.StirredTankReactor import StirredTankReactor

   E, B, EB, DEB = "ethylene", "benzene", "ethylbenzene", "1,3-diethylbenzene"

   def alimentation(espece, mol_s, T):
       f = FluidPort()
       f.set_composition({espece: 1.0}, basis="mole", P=15e5, F=mol_s * MW(CAS_from_any(espece)) / 1000)
       f.T = T
       return f

   def agiter(benzene=200.0, **reglages):
       c = StirredTankReactor.Object()
       c.species = [E, B, EB, DEB]
       c.reactions = [                                      # A en m3/(mol.s), E en J/mol
           {"nu": {E: -1, B: -1, EB: 1}, "orders": {E: 1, B: 1}, "A": 1528.0, "E": 71160.0},
           {"nu": {E: -1, EB: -1, DEB: 1}, "orders": {E: 1, EB: 1}, "A": 27.78, "E": 83680.0},
           {"nu": {B: -1, DEB: -1, EB: 2}, "orders": {B: 1, DEB: 1}, "A": 4.167e-4, "E": 62760.0}]
       c.Inlets = [alimentation(E, 100.0, 346.3), alimentation(B, benzene, 350.2)]
       c.volume, c.T, c.P, c.eos = 60.0, 400.0, 15e5, "SRK"
       for nom, valeur in reglages.items():
           setattr(c, nom, valeur)
       c.calculate()
       return c

   c = agiter()
   for espece, debit in zip(c.species, c.F_out_mol):
       print(f"{espece:20s}{debit:8.2f} mol/s")
   print(f"conversion {100*c.conversion:.1f} %, séjour {c.residence_time/60:.0f} min, à évacuer {-c.Q_W/1e6:.1f} MW")

Sortie réelle :

.. code-block:: text

   ethylene               12.48 mol/s
   benzene               112.51 mol/s
   ethylbenzene           87.47 mol/s
   1,3-diethylbenzene      0.03 mol/s
   conversion 87.5 %, séjour 37 min, à évacuer 8.2 MW

La réaction dégage 8,2 MW : le refroidissement de la cuve est aussi important que son volume.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Attribut
     - Rôle
   * - ``species``
     - Tous les constituants, noms anglais ou numéros CAS
   * - ``reactions``
     - Par réaction : ``nu`` (stœchiométrie, négatif pour un réactif), ``orders``, ``A``, ``E`` (J/mol)
   * - ``length``, ``diameter``, ``n_tubes``
     - Piston : géométrie (m)
   * - ``mode``
     - Piston : ``'adiabatic'``, ``'coolant'`` (avec ``T_coolant`` en K et ``U`` en W/m².K) ou ``'profile'`` (avec
       ``T_profile``)
   * - ``Inlet``
     - Piston : composition molaire, débit (kg/s), pression (Pa) et ``T`` (K)
   * - ``Inlets``
     - Agité : liste des alimentations
   * - ``volume``, ``T``, ``P``
     - Agité : volume de liquide (m³), température (K) et pression (Pa) imposées
   * - ``eos``
     - Agité : ``'SRK'`` ou ``'PR'``, à choisir, pour les propriétés du liquide
   * - ``Hf_override``
     - Remplace une enthalpie de formation (J/mol)

Résultats communs : ``conversion`` (du premier réactif), ``F_out_mol``, ``Q_W`` et ``status``. Le réacteur piston donne aussi
``profile`` : volume, débits et température le long du tube.

Le réacteur piston accepte aussi la cinétique sur catalyseur (Langmuir-Hinshelwood, ``'kinetics': 'lhhw'``) : voir la scène
du méthanol plus bas.

Variante : volume et température de la cuve
-------------------------------------------

.. code-block:: python

   # variante : une grandeur à la fois
   for volume in (45.0, 60.0, 120.0, 240.0):
       print(f"{volume:4.0f} m3 : conversion {100*agiter(volume=volume).conversion:.1f} %")
   for T in (400.0, 420.0, 440.0):
       print(f"{T:.0f} K  : conversion {100*agiter(T=T).conversion:.1f} %")

Sortie réelle :

.. code-block:: text

     45 m3 : conversion 84.3 %
     60 m3 : conversion 87.5 %
    120 m3 : conversion 93.1 %
    240 m3 : conversion 96.4 %
   400 K  : conversion 87.5 %
   420 K  : conversion 94.6 %
   440 K  : conversion 97.6 %

Vingt degrés de plus font mieux qu'un volume doublé.

Cas refusés
-----------

.. code-block:: python

   essais = [
       ("chauffage sans U", lambda: craquer(mode="coolant")),
       ("espèce oubliée", lambda: craquer(species=["acetone", "ketene"])),
       ("cuve trop petite", lambda: agiter(volume=20.0)),
       ("trop peu de benzène", lambda: agiter(benzene=120.0)),
       ("propriétés non choisies", lambda: agiter(eos=None)),
   ]
   for nom, essai in essais:
       try:
           essai()
           print(nom, ": accepté")
       except ValueError as e:
           print(f"{nom} : {e}")

Sortie réelle :

.. code-block:: text

   chauffage sans U : mode 'coolant' : T_coolant et U obligatoires.
   espèce oubliée : reaction 0 : especes ['methane'] absentes de species.
   cuve trop petite : sortie diphasique a T, P imposees (V/F = 0.0692) : phase liquide seule impossible.
   trop peu de benzène : sortie diphasique a T, P imposees (V/F = 0.0512) : phase liquide seule impossible.
   propriétés non choisies : eos non renseigne.

Une cuve trop petite laisse trop d'éthylène : le mélange se mettrait à bouillir. Le modèle refuse plutôt que de donner un
résultat faux.

Pièges
------

* **Unités de A.** Elles dépendent de l'ordre : 1/s pour l'ordre 1, m³/(mol.s) pour l'ordre 2. Une constante publiée en
  m³/(kmol.s) se divise par 1 000.
* **Pas de perte de charge** dans le réacteur piston.
* **Réacteur agité isotherme.** La température est imposée ; l'emballement thermique n'est pas étudié.
* **Avant la version 202612231830**, le réacteur agité échouait quand la réaction était rapide (440 K dans cet exemple). Mettez
  la bibliothèque à jour.

Dans PyqtSimulator
------------------

Deux nœuds : **« Réacteur piston (gaz) »** (op 823) et **« Réacteur agité continu (liquide) »** (op 825).

* **Sans liaison**, ils calculent avec leurs champs.
* **Reliés** (version 202612241800 et suivantes), ils lisent la composition, le débit, T et P du courant : une entrée pour
  le réacteur piston, deux pour le réacteur agité. La sortie porte le mélange calculé.

Saisissez la composition sur la source, par exemple ``ethylene:1`` en base ``mole``. Une espèce absente des constituants du
réacteur est refusée.

Scènes livrées :

* :doc:`../interface/scenes/reacteur_piston_craquage_de_l_acetone_aspen_plus_al_malah_2017_ch_6` ;
* :doc:`../interface/scenes/reacteur_piston_lhhw_synthese_du_methanol_aspen_plus_al_malah_2017_ch_7` ;
* :doc:`../interface/scenes/reacteur_agite_ethylbenzene_al_malah_2017_ch_15` ;
* :doc:`../interface/scenes/procede_courants_a_constituants_relies_al_malah_2017_haydary_2019`.

.. admonition:: Validation : Al-Malah 2017, *Aspen Plus*, chapitres 6, 7 et 15
   :class: validation

   Valeurs reprises des tests ``test/ThermodynamicCycles/PlugFlowReactor/`` et ``test/ThermodynamicCycles/AlMalah/`` de la
   bibliothèque.

   .. list-table::
      :header-rows: 1
      :widths: 50 18 18 14

      * - Cas
        - Aspen Plus
        - Modèle
        - Écart
      * - Craquage de l'acétone, conversion (fig. 6.16)
        - 20,64 %
        - 22,37 %
        - **+8,4 %**
      * - Même cas, température de sortie
        - 641,2 °C
        - 644,2 °C
        - +3,0 °C
      * - Éthylbenzène, conversion de l'éthylène (p. 415)
        - 87 %
        - 87,5 %
        - +0,5 point
      * - Éthylbenzène, puissance à évacuer (p. 420)
        - 8,083 MW
        - 8,185 MW
        - +1,3 %

   **Écart sur l'acétone** : il vient de l'enthalpie de formation du cétène, différente dans la base d'Aspen. Avec
   −37,9 kJ/mol au lieu de −48,57, le modèle retrouve la conversion d'Aspen.

   **Méthanol sur catalyseur** (chapitre 7) : les cinq débits de sortie sont retrouvés à 0,4 kmol/h près sur 36 962. La
   puissance échangée, elle, est sous-estimée de 15 % (54,3 MW contre 63,6), car le gaz est supposé parfait à 110 bar.

Voir aussi
----------

* :doc:`cuve_discontinue_agitation` : puissance d'agitation et chauffage d'une cuve ;
* :doc:`combustion_moteurs` : réactions de combustion ;
* :doc:`decanteur_nrtl` : séparer les produits liquides.
