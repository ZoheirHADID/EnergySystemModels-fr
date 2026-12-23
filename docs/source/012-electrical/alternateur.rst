.. _alternateur:

Alternateur : rendement, pertes et réfrigérants
===============================================

.. figure:: ../images/scene_alternateur_et_reducteur_pertes_bernot_2003_shigley_2024.svg
   :alt: Scène PyqtSimulator : un alternateur de 900 MW à deux régimes, et une roue et vis
   :align: center
   :width: 385px

   La scène livrée : un alternateur à pleine charge et à mi-charge, à côté d'un réducteur à roue et vis.

À quoi ça sert
--------------

``SynchronousGenerator`` calcule les pertes d'un alternateur à partir des valeurs de sa fiche d'essai. Il répond à trois questions :

- **quel rendement** à cette charge et à ce cos φ ?
- **quelle puissance à l'arbre** faut-il pour livrer cette puissance électrique ?
- **quelle chaleur** évacuer aux réfrigérants, et avec quel débit d'eau ?

Trois familles de pertes s'ajoutent : paliers et ventilation, constants ; stator, comme le carré de la puissance apparente ;
excitation, comme le carré du courant d'excitation. Ce courant dépend du cos φ : le modèle le déduit du diagramme de Potier.

Exemple : un alternateur hydraulique de 49,5 MW
-----------------------------------------------

.. code-block:: python

   from CoolProp.CoolProp import PropsSI
   from Electrical import SynchronousGenerator

   def hydraulique(P_MW=49.5, cos_phi=0.9, **reglages):
       """Alternateur hydraulique de 55 MVA, cos phi 0,9 (D 3 552, tableau 1, machine 5)."""
       a = SynchronousGenerator.Object()
       a.S_nominal_kVA, a.cos_phi_nominal = 55000.0, 0.9
       a.P_bearings_kW, a.P_constant_kW = 8.4, 436.0         # paliers ; ventilation, fer
       a.P_stator_n_kW = 633.3                               # Joule du stator, au nominal
       a.P_rotor_n_kW, a.P_exciter_n_kW = 139.4, 24.6        # rotor et excitatrice, au nominal
       a.I_exc_0, a.I_exc_n = 532.0, 1093.0                  # courants d'excitation à vide et nominal
       a.P_el_kW, a.cos_phi = 1000 * P_MW, cos_phi
       for nom, valeur in reglages.items():
           setattr(a, nom, valeur)
       return a

   a = hydraulique()
   a.Inlet.fluid, a.Inlet.P = "Water", 4e5
   a.Inlet.h = PropsSI("H", "P", 4e5, "T", 298.15, "Water")  # eau à 25 °C ; débit laissé vide
   a.calculate()
   print(a.df.drop("Timestamp"))

Sortie réelle :

.. code-block:: text

                                      SynchronousGenerator
   Puissance électrique (kW)                       49500.0
   Taux de charge S/Sn                                 1.0
   Rendement                                      0.975529
   Puissance à l'arbre (kW)                        50741.7
   Pertes totales (kW)                              1241.7
   Pertes du stator (kW)                             633.3
   Pertes d'excitation (kW)                          164.0
   Chaleur aux réfrigérants (kW)                    1208.7
   Chaleur à l'huile (kW)                              8.4
   Débit d'eau de réfrigération (t/h)           173.517476

* **Rendement** : 97,55 %, la valeur publiée pour cette machine.
* **Puissance à l'arbre** : 50,7 MW. C'est elle qu'il faut demander à la turbine.
* **Chaleur aux réfrigérants** : 1,2 MW, soit 174 t/h d'eau pour 6 K d'échauffement. Si vous donnez ``Inlet.F``, c'est
  l'échauffement qui est calculé (``T_water_out``).

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 30 16 54

   * - Attribut
     - Défaut
     - Rôle
   * - ``P_el_kW``, ``cos_phi``
     - à saisir
     - Point de marche : puissance électrique livrée (kW) et facteur de puissance
   * - ``reactive``
     - ``'fournie'``
     - ``'fournie'`` : la machine livre du réactif au réseau ; ``'absorbee'`` : elle en consomme
   * - ``S_nominal_kVA``, ``cos_phi_nominal``
     - à saisir
     - Plaque de la machine
   * - ``P_bearings_kW``
     - à saisir
     - Pertes des paliers, évacuées par l'huile
   * - ``P_constant_kW``
     - à saisir
     - Autres pertes constantes : ventilation, fer
   * - ``P_stator_n_kW``
     - à saisir
     - Pertes Joule du stator et pertes supplémentaires, au régime nominal
   * - ``P_rotor_n_kW``, ``P_exciter_n_kW``
     - à saisir ; ``0``
     - Pertes Joule du rotor et pertes de l'excitatrice, au régime nominal
   * - ``I_exc_0``, ``I_exc_n``
     - à saisir
     - Courants d'excitation (A) à vide sous tension nominale, et au régime nominal. Seul leur rapport compte pour les pertes.
   * - ``exciter``
     - ``'separee'``
     - ``'separee'`` ou ``'dans le circuit de refroidissement'`` : dans le second cas, sa chaleur va aux réfrigérants
   * - ``Inlet``, ``dT_water``
     - vide ; ``6``
     - Eau de réfrigération, facultative. Sans débit, celui-ci est calculé pour ``dT_water`` (K).

Autres résultats : ``losses_kW``, ``stator_losses_kW``, ``excitation_losses_kW``, ``Q_oil_kW``, ``load``, ``Q_kvar``, ``I_exc``,
``x_equivalent``, ``P_best_kW``, ``water_flow`` (kg/s).

Variante : charge partielle et cos φ
------------------------------------

.. code-block:: python

   # variante : charge et cos phi
   print("charge      cos phi 0,9                 cos phi 1")
   for charge in (0.25, 0.50, 0.75, 1.00):
       ligne = f"{100*charge:4.0f} %"
       for cos_phi in (0.9, 1.0):
           a = hydraulique(49.5 * charge, cos_phi)
           a.calculate()
           ligne += f"   {100*a.eta:6.2f} %  {a.losses_kW:6.0f} kW"
       print(ligne)
   print(f"rendement maximal à cos phi 1 : {a.P_best_kW/1000:.1f} MW")

   a = hydraulique(24.75, 0.95, reactive="absorbee")
   a.calculate()
   print(f"24,75 MW, réactif absorbé {-a.Q_kvar/1000:.1f} Mvar : excitation {a.I_exc:.0f} A, rendement {100*a.eta:.2f} %")

Sortie réelle :

.. code-block:: text

   charge      cos phi 0,9                 cos phi 1
     25 %    95.82 %     540 kW    95.97 %     519 kW
     50 %    97.31 %     685 kW    97.53 %     627 kW
     75 %    97.58 %     919 kW    97.87 %     807 kW
    100 %    97.55 %    1242 kW    97.91 %    1059 kW
   rendement maximal à cos phi 1 : 45.4 MW
   24,75 MW, réactif absorbé 8.1 Mvar : excitation 540 A, rendement 97.53 %

* **Cos φ** : livrer du réactif coûte 0,2 à 0,4 point de rendement à mi-charge et au-delà. À pleine puissance, passer de 0,9 à 1
  économise 183 kW.
* **Charge partielle** : le rendement reste plat de 50 à 100 %, puis chute. À 25 %, les pertes constantes dominent.
* **Réactif absorbé** : le courant d'excitation baisse, mais la machine approche de sa limite de stabilité.

Cas refusés
-----------

.. code-block:: python

   essais = [
       ("55 MW à cos phi 0,9", dict(P_MW=55.0)),
       ("cos phi 0,6 à 32 MW", dict(P_MW=32.0, cos_phi=0.6)),
       ("40 Mvar absorbés", dict(P_MW=5.0, cos_phi=0.12, reactive="absorbee")),
       ("pertes du stator absentes", dict(P_stator_n_kW=None)),
   ]
   for nom, reglages in essais:
       a = hydraulique(**reglages)
       try:
           a.calculate()
           print(nom, ": accepté", a.eta)
       except ValueError as e:
           print(f"{nom} : {e}")

Sortie réelle :

.. code-block:: text

   55 MW à cos phi 0,9 : puissance apparente de 61111 kVA au-dessus du nominal (55000 kVA)
   cos phi 0,6 à 32 MW : courant d'excitation de 1197 A au-dessus du nominal (1093 A) : cos phi 0.6 trop bas à cette charge
   40 Mvar absorbés : réactif absorbé de 41366 kvar : au-delà de la limite de stabilité (angle interne de 90°)
   pertes du stator absentes : P_stator_n_kW : valeur >= 0 exigée (reçu None)

Pièges
------

* **Prenez les pertes de la fiche d'essai.** Un rendement seul ne suffit pas : il ne dit pas quelle part des pertes est constante.
* **``P_constant_kW`` ne contient pas les paliers.** Une fiche donne souvent un total des pertes constantes : retranchez les paliers.
* **Machines refroidies à l'air** : la source publie une chaleur à évacuer par le gaz **supérieure** aux pertes totales, sans
  l'expliquer. Le modèle ne la reproduit pas ; gardez une marge sur les réfrigérants.
* **Tension nominale seulement.** La saturation et la saillance du rotor sont négligées.
* **Petites machines** : la source couvre plus de 10 MW. En dessous, la forme des équations reste valable si vos pertes viennent
  d'un essai.

Dans PyqtSimulator
------------------

Le nœud **« Alternateur : rendement et réfrigérants »** (op 793) est pré-rempli avec le turboalternateur de 900 MW. L'eau de
réfrigération est facultative : sans liaison, le nœud donne seulement la chaleur à évacuer.

Scène livrée : :doc:`../interface/scenes/alternateur_et_reducteur_pertes_bernot_2003_shigley_2024`.

.. admonition:: Validation : Bernot et Heuillard, Techniques de l'Ingénieur
   :class: validation

   **Source** : *Alternateurs synchrones de grande puissance*, D 3 552 (2003), tableau 1 p. 2 et figure 4 p. 8 ; D 3 551 (2003),
   tableau 5 p. 20 ; D 3 550 (2002), tableau 1 p. 2. Valeurs reprises du test
   ``test/Reference/test_vb126_synchronous_generator.py`` de la bibliothèque.

   .. list-table::
      :header-rows: 1
      :widths: 52 18 18 12

      * - Cas
        - Publié
        - Modèle
        - Écart
      * - Rendement à pleine charge, sept machines de 40 à 1 008 MW
        - 96,77 à 98,94 %
        - identique
        - 0,01 point au plus
      * - 900 MW, cos φ 1, 50 % de charge
        - 99,02 %
        - 99,05 %
        - +0,03 point
      * - 900 MW, cos φ 0,9, 50 % de charge
        - 98,83 %
        - 98,89 %
        - +0,06 point
      * - 49,5 MW, cos φ 1, 100 % de charge
        - 97,82 %
        - 97,91 %
        - +0,09 point
      * - 39,9 MW, cos φ 1, 50 % de charge
        - 96,81 %
        - 96,71 %
        - −0,10 point
      * - Chaleur aux réfrigérants, 900 MW
        - 9 969 kW
        - 10 060 kW
        - +0,9 %
      * - Débit d'eau pour 6 K, 900 MW
        - 1 431 t/h
        - 1 442 t/h
        - +0,8 %

   Les rendements à charge partielle sont lus sur une courbe, à 0,05 point près.

Voir aussi
----------

* :doc:`moteur_variateur` : moteur asynchrone à charge partielle ;
* :doc:`../002-thermodynamic_cycles/turbine` : puissance disponible à l'arbre ;
* :doc:`../002-thermodynamic_cycles/reducteur_paliers` : réducteur et paliers entre la turbine et l'alternateur.
