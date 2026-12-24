.. _decanteur_nrtl:

Décanteur : deux liquides et une vapeur
=======================================

.. figure:: ../images/scene_decanteur_acetone_eau_mibk_1er_etage_aspen_plus_al_malah_2017_ch_3.svg
   :alt: Scène PyqtSimulator : décanteur acétone, eau et MIBK
   :align: center
   :width: 385px

   La scène livrée : le solvant MIBK extrait l'acétone de l'eau.

À quoi ça sert
--------------

Certains liquides ne se mélangent pas, comme l'eau et un solvant. ``ThreePhaseFlash`` calcule, à température et pression
données, combien de phases se forment et ce que contient chacune : une vapeur éventuelle et un ou deux liquides.

Il sert à dimensionner un décanteur, ou une extraction par solvant à un étage.

Le modèle **NRTL** décrit les écarts au mélange idéal. Il demande des paramètres pour chaque couple de constituants.

Exemple : extraire l'acétone de l'eau
-------------------------------------

100 kg/h d'eau contenant 50 % d'acétone, mis en contact avec 100 kg/h de MIBK à 50 °C :

.. code-block:: python

   from Separation import ThreePhaseFlash

   A, W, M = "acetone", "water", "methyl isobutyl ketone"
   # (i, j) : a_ij, a_ji, b_ij, b_ji, c_ij -- notation d'Aspen Plus, T en K
   nrtl = {(A, W): (6.3981, 0.0544, -1808.99, 419.972, 0.3),
           (A, M): (-5.4452, 5.3013, 1833.52, -1735.91, 0.3),
           (W, M): (9.16294, -3.23048, -1248.74, 1208.88, 0.2)}

   def decanter(solvant=100.0, T_degC=50.0, **reglages):
       kg_h = {A: 50.0, W: 50.0, M: solvant}
       total = sum(kg_h.values())
       f = ThreePhaseFlash.Object()
       f.species, f.nrtl = [A, W, M], nrtl
       f.T, f.P = T_degC + 273.15, 101325.0
       f.Inlet.set_composition({k: v / total for k, v in kg_h.items()}, basis="mass", P=f.P, F=total / 3600)
       for nom, valeur in reglages.items():
           setattr(f, nom, valeur)
       f.calculate()
       return f

   f = decanter()
   print("phases :", f.phase_count, f.status)
   for phase, debits in f.mass_flows.items():
       print(phase, {k: round(3600 * v, 2) for k, v in debits.items()}, "kg/h")

Sortie réelle :

.. code-block:: text

   phases : 2 converged
   liquid1 {'acetone': 39.82, 'water': 7.13, 'methyl isobutyl ketone': 98.57} kg/h
   liquid2 {'acetone': 10.18, 'water': 42.87, 'methyl isobutyl ketone': 1.43} kg/h

``liquid1`` est la phase légère, riche en solvant ; ``liquid2`` la plus dense, riche en eau. Le solvant emporte 80 % de
l'acétone et seulement 14 % de l'eau.

Combien de solvant ?
--------------------

.. code-block:: python

   for solvant in (25, 50, 100, 200, 400):
       f = decanter(solvant)
       extrait = 3600 * f.mass_flows["liquid1"][A] / 50.0
       print(f"{solvant:3d} kg/h : {100*extrait:3.0f} % de l'acétone extraite, "
             f"eau à {100*f.mass_fractions['liquid2'][W]:.0f} % en sortie")

Sortie réelle :

.. code-block:: text

    25 kg/h :  52 % de l'acétone extraite, eau à 63 % en sortie
    50 kg/h :  67 % de l'acétone extraite, eau à 71 % en sortie
   100 kg/h :  80 % de l'acétone extraite, eau à 79 % en sortie
   200 kg/h :  89 % de l'acétone extraite, eau à 85 % en sortie
   400 kg/h :  94 % de l'acétone extraite, eau à 91 % en sortie

Doubler le solvant rapporte de moins en moins. Plusieurs étages successifs font mieux avec la même quantité.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Attribut
     - Rôle
   * - ``species``
     - Constituants, deux au moins, noms anglais ou numéros CAS
   * - ``nrtl``
     - Un tuple de cinq nombres par couple. **Tous** les couples sont exigés.
   * - ``T``, ``P``
     - Température (K) et pression (Pa) du décanteur
   * - ``Inlet``
     - Composition **massique** et débit total (kg/s)
   * - ``key_component_liquid2``
     - Constituant qui désigne la deuxième phase liquide. Vide : la plus dense.

Résultats : ``phase_count``, ``vapor_fraction`` (molaire), ``mass_flows`` (kg/s) et ``mass_fractions`` par phase, ``status``.
Les trois sorties sont ``Outlet_vapor``, ``Outlet_liquid1`` et ``Outlet_liquid2``.

Variante : chauffer le mélange
------------------------------

.. code-block:: python

   # variante : température du décanteur
   for T in (20.0, 50.0, 70.0, 80.0, 95.0):
       f = decanter(T_degC=T)
       phases = ", ".join(f"{p} {3600*sum(d.values()):.0f}" for p, d in f.mass_flows.items())
       print(f"{T:3.0f} °C : {f.phase_count} phase(s) -- {phases} kg/h")

Sortie réelle :

.. code-block:: text

    20 °C : 2 phase(s) -- liquid1 140, liquid2 60 kg/h
    50 °C : 2 phase(s) -- liquid1 146, liquid2 54 kg/h
    70 °C : 2 phase(s) -- liquid1 149, liquid2 51 kg/h
    80 °C : 3 phase(s) -- vapor 105, liquid1 63, liquid2 32 kg/h
    95 °C : 1 phase(s) -- vapor 200 kg/h

Vers 80 °C, le mélange bout : une vapeur apparaît et la décantation ne suffit plus.

Cas refusés
-----------

.. code-block:: python

   essais = [
       ("couple manquant", dict(nrtl={k: v for k, v in nrtl.items() if k != (W, M)})),
       ("constituant oublié", dict(species=[A, W])),
       ("température absente", dict(T=None)),
   ]
   for nom, reglages in essais:
       try:
           decanter(**reglages)
           print(nom, ": accepté")
       except ValueError as e:
           print(f"{nom} : {e}")

Sortie réelle :

.. code-block:: text

   couple manquant : Parametres NRTL manquants pour (water, methyl isobutyl ketone) : les fournir (banque, regression) ou declarer le couple ideal avec des zeros.
   constituant oublié : Couple NRTL (acetone, methyl isobutyl ketone) : constituant absent de species ['acetone', 'water']
   température absente : Flash3 : T (K) et P (Pa) sont imposees, les fournir.

Pièges
------

* **Paramètres NRTL.** Ils font tout le résultat. Prenez-les dans une source qui couvre votre température, et si possible
  ajustés sur des mesures liquide-liquide.
* **Équilibre atteint.** Un vrai décanteur n'y arrive que si le temps de séjour suffit ; la taille de la cuve n'est pas
  calculée.
* **Vapeur idéale** : à réserver aux faibles pressions.
* **Puissance thermique non calculée** : ``Q_W`` reste vide.

Dans PyqtSimulator
------------------

Dans le nœud **« Flash triphasique (NRTL) »**, les alimentations se saisissent en kg/h par constituant. Depuis la version
202612241800, vous pouvez aussi relier un courant à l'entrée : il remplace ce champ. Trois sorties : vapeur, première et
seconde phases liquides. T et P restent celles du nœud.

Scènes livrées :

* :doc:`../interface/scenes/decanteur_acetone_eau_mibk_1er_etage_aspen_plus_al_malah_2017_ch_3` ;
* :doc:`../interface/scenes/decanteur_acetone_eau_mibk_aspen_plus_al_malah_2017_ch_4` ;
* :doc:`../interface/scenes/decanteur_acetate_d_ethyle_aspen_plus_haydary_2019_ch_8`.

.. admonition:: Validation : Al-Malah 2017, *Aspen Plus*, chapitres 3 et 4
   :class: validation

   Le premier exemple de cette page est le cas du chapitre 3 (p. 90). Valeurs reprises du test
   ``test/Separation/test_three_phase_flash.py`` de la bibliothèque.

   .. list-table::
      :header-rows: 1
      :widths: 56 16 16 12

      * - Phase aqueuse du premier étage (fig. 4.2, p. 100)
        - Aspen Plus
        - Modèle
        - Écart
      * - Acétone (kg/h)
        - 10,177
        - 10,177
        - 0
      * - Eau (kg/h)
        - 42,865
        - 42,865
        - 0
      * - MIBK (kg/h)
        - 1,428
        - 1,428
        - 0

   Au second étage, les six débits sont retrouvés à 0,002 kg/h près.

   Cette comparaison valide le calcul, pas les paramètres NRTL eux-mêmes : Aspen et le modèle utilisent les mêmes.

Voir aussi
----------

* :doc:`separation` : extraction à plusieurs étages ;
* :doc:`melangeur_flash_stockage` : flash d'un fluide pur ;
* :doc:`distillation` : séparer par ébullition.
