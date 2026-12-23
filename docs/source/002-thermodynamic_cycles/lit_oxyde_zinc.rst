.. _lit_oxyde_zinc:

Lit d'oxyde de zinc
===================

.. figure:: ../images/scene_lit_d_oxyde_de_zinc_gaz_naturel_higman_2003.svg
   :alt: Scène PyqtSimulator : un lit d'oxyde de zinc existant et la charge nécessaire pour un an
   :align: center
   :width: 385px

   La scène livrée : la durée d'un lit de 50 t, puis la charge nécessaire pour un an.

À quoi ça sert
--------------

Un lit d'oxyde de zinc retient les dernières traces de soufre d'un gaz, avant un catalyseur ou un réacteur. L'oxyde se transforme
en sulfure (ZnO + H₂S → ZnS + H₂O) et ne se régénère pas : il faut le remplacer. Choisissez la classe selon votre question :

.. list-table::
   :header-rows: 1
   :widths: 46 26 28

   * - Question
     - Classe
     - Résultat principal
   * - Quelle charge pour tenir un an ?
     - ``ZincOxideBedDesign``
     - ``m_ZnO``, ``L_bed``
   * - Combien de temps tient mon lit ?
     - ``ZincOxideBed``
     - ``life_h``, ``remaining_h``

Exemple : une charge pour 8 000 h
---------------------------------

.. code-block:: python

   from CoolProp.CoolProp import PropsSI
   from ThermodynamicCycles.Separation import ZincOxideBed, ZincOxideBedDesign

   def raccorder(lit, T_C=375.0, **reglages):
       """397 kmol/h de gaz naturel (pris comme du méthane) à 36 bar, 100 ppmv de soufre."""
       lit.Inlet.fluid, lit.Inlet.P, lit.Inlet.F = "Methane", 36e5, 397 * 16.0428 / 3600
       lit.Inlet.h = PropsSI("H", "P", 36e5, "T", T_C + 273.15, "Methane")
       lit.S_in_ppmv = 100.0
       for nom, valeur in reglages.items():
           setattr(lit, nom, valeur)
       lit.calculate()
       return lit

   garnissage = dict(D_bed=3.0, d_particle=4e-3, void_fraction=0.4)     # données du fournisseur
   d = raccorder(ZincOxideBedDesign.Object(), duration_h=8000.0, bulk_density=1100.0, **garnissage)
   print(d.df.drop("Timestamp"))

Sortie réelle :

.. code-block:: text

                        ZincOxideBedDesign
   Masse de ZnO (t)               50.91922
   Soufre retenu (kg/h)           1.272981
   Volume du lit (m3)              46.2902
   Hauteur du lit (m)             6.548724
   Perte de charge (Pa)         328.747264

* **Masse** : 51 t pour retenir 1,27 kg/h de soufre pendant 8 000 h.
* **Hauteur** : 6,5 m pour 3 m de diamètre. Elle n'est donnée que si vous saisissez ``bulk_density`` et ``D_bed``.
* **Perte de charge** : 0,3 kPa, par l'équation d'Ergun. Elle demande ``D_bed``, ``d_particle`` et ``void_fraction``.

La masse volumique, la porosité et la taille des grains de l'exemple sont des ordres de grandeur choisis : prenez celles du
fournisseur.

Suivre un lit existant
----------------------

50 t en place, 3 000 h déjà faites :

.. code-block:: python

   lit = raccorder(ZincOxideBed.Object(), m_ZnO=50e3, hours_run=3000.0, hours_per_year=8000.0)
   print(lit.df.drop("Timestamp"))

Sortie réelle :

.. code-block:: text

                         ZincOxideBed
   Soufre retenu (kg/h)      1.272981
   Soufre retenu (t/an)     10.183844
   ZnO consommé (t/an)       50.91922
   Durée du lit neuf (h)  7855.579877
   Part consommée            0.381894
   Durée restante (h)     4855.579877
   Perte de charge (Pa)          None

Le lit est consommé à 38 % ; il reste 4 856 h. La perte de charge vaut ``None`` : aucune donnée de garnissage n'est saisie.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 28 16 56

   * - Attribut
     - Défaut
     - Rôle
   * - ``Inlet``
     - à saisir
     - Gaz : fluide, pression, enthalpie, débit (kg/s)
   * - ``S_in_ppmv``, ``S_out_ppmv``
     - à saisir ; ``0``
     - Teneurs en soufre à l'entrée et à la sortie, en ppm **en volume**
   * - ``duration_h``
     - à saisir
     - Dimensionnement : durée entre deux remplacements (h)
   * - ``m_ZnO``, ``hours_run``
     - à saisir ; ``0``
     - Lit existant : masse d'oxyde (kg) et heures déjà faites
   * - ``hours_per_year``
     - ``8760``
     - Lit existant : heures de marche par an, pour les bilans annuels
   * - ``capacity``
     - ``None``
     - kg de soufre par kg d'oxyde. Vide : 0,20, valable de 350 à 400 °C. Au plus 0,394, limite de la réaction.
   * - ``utilization``
     - ``1``
     - Part de la capacité utilisée avant que le soufre ne passe
   * - ``M_gas``
     - ``None``
     - Masse molaire du gaz (g/mol), à saisir pour un mélange assimilé à un corps pur
   * - ``bulk_density``
     - ``None``
     - Dimensionnement : masse volumique apparente du lit (kg/m³)
   * - ``D_bed``, ``L_bed``, ``d_particle``, ``void_fraction``
     - ``None``
     - Géométrie du lit (m) et porosité, pour la perte de charge. ``L_bed`` est un résultat du dimensionnement.

Variante : teneur en soufre et marge avant percée
-------------------------------------------------

.. code-block:: python

   # variante : teneur en soufre et part de la capacité utilisée avant percée
   print("soufre     utilisée   charge pour 8 000 h   durée de 50 t")
   for ppmv in (20.0, 100.0, 300.0):
       for part in (1.0, 0.7):
           r = dict(S_in_ppmv=ppmv, utilization=part)
           d = raccorder(ZincOxideBedDesign.Object(), duration_h=8000.0, **r)
           lit = raccorder(ZincOxideBed.Object(), m_ZnO=50e3, **r)
           print(f"{ppmv:4.0f} ppmv   {100*part:4.0f} %   {d.m_ZnO/1000:12.1f} t   {lit.life_h:16.0f} h")

Sortie réelle :

.. code-block:: text

   soufre     utilisée   charge pour 8 000 h   durée de 50 t
     20 ppmv    100 %           10.2 t              39278 h
     20 ppmv     70 %           14.5 t              27495 h
    100 ppmv    100 %           50.9 t               7856 h
    100 ppmv     70 %           72.7 t               5499 h
    300 ppmv    100 %          152.8 t               2619 h
    300 ppmv     70 %          218.2 t               1833 h

* La charge est proportionnelle à la teneur en soufre. À 300 ppmv, il faut 153 t pour 8 000 h : retirez d'abord le gros du soufre
  par un lavage aux amines.
* ``utilization`` vaut 1 par défaut : c'est le cas le plus optimiste. Avec 0,7, prévoyez 43 % d'oxyde en plus.

Cas refusés
-----------

.. code-block:: python

   essais = [
       ("gaz à 200 °C", dict(T_C=200.0)),
       ("lit épuisé", dict(hours_run=9000.0)),
       ("capacité de 0,5", dict(capacity=0.5)),
       ("grains sans hauteur de lit", dict(d_particle=4e-3, void_fraction=0.4, D_bed=2.0)),
   ]
   for nom, reglages in essais:
       try:
           raccorder(ZincOxideBed.Object(), **dict(dict(m_ZnO=50e3), **reglages))
           print(nom, ": accepté")
       except ValueError as e:
           print(f"{nom} : {e}")

Sortie réelle :

.. code-block:: text

   gaz à 200 °C : gaz à 200 °C : la capacité de 20 % n'est publiée que de 350 à 400 °C ; saisir capacity
   lit épuisé : lit saturé depuis 1144 h (durée 7856 h) : la teneur de sortie n'est plus tenue
   capacité de 0,5 : capacity = 0.500 : au-delà de la stoechiométrie ZnO -> ZnS (0.394)
   grains sans hauteur de lit : L_bed : valeur > 0 exigée (reçu None)

Pièges
------

* **Un lit réel perce avant la saturation.** Le modèle fait un bilan ; il ne calcule ni le front de réaction ni la vitesse
  spatiale. Demandez ``utilization`` au fournisseur, ou montez deux lits en série.
* **H₂S seulement.** Le COS et les mercaptans doivent d'abord être convertis en H₂S par hydrogénation (Higman et van der Burgt 2003,
  p. 312).
* **Température** : hors de 350 à 400 °C, la capacité par défaut est refusée. Saisissez celle du fournisseur.
* **ppm en volume.** Une teneur en mg/Nm³ se convertit avant la saisie : 1 ppmv de soufre vaut 1,43 mg de soufre par Nm³.

Dans PyqtSimulator
------------------

Deux nœuds : **« Lit d'oxyde de zinc (existant) »** (op 788) et **« Lit d'oxyde de zinc (dimensionnement) »** (op 789), pré-remplis
avec l'exemple de Higman.

Scène livrée : :doc:`../interface/scenes/lit_d_oxyde_de_zinc_gaz_naturel_higman_2003`.

.. admonition:: Validation : Higman et van der Burgt 2003
   :class: validation

   **Source** : *Gasification*, 2003, p. 312 et table 7-5 p. 253. Valeurs reprises du test
   ``test/Reference/test_vb130_zinc_oxide_bed.py`` de la bibliothèque.

   .. list-table::
      :header-rows: 1
      :widths: 52 18 18 12

      * - Cas : 397 kmol/h de gaz naturel, 100 ppmv
        - Publié
        - Modèle
        - Écart
      * - Soufre retenu
        - environ 10 t/an
        - 10,2 t/an
        - +2 %
      * - Oxyde de zinc consommé
        - environ 50 t/an
        - 50,9 t/an
        - +2 %

   La source arrondit et ne donne pas les heures de marche : 8 000 h/an sont supposées. À 8 760 h/an, le modèle donne 11,2 et 55,8 t/an.
   La perte de charge vient de ``ErgunPackedBed``, validé à part (:doc:`../004-hydraulic/lit_grains`).

Voir aussi
----------

* :doc:`../004-hydraulic/lit_grains` : perte de charge d'un lit de grains ;
* :doc:`separation` : absorption et colonnes ;
* :doc:`hydrogene_piles` : production d'hydrogène en aval.
