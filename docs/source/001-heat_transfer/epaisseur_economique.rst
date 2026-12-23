.. _epaisseur_economique:

Épaisseur économique d'un calorifuge
====================================

À quoi ça sert
--------------

Plus le calorifuge est épais, moins on perd de chaleur, mais plus il coûte. ``EconomicInsulationThickness`` trouve
l'épaisseur qui rend minimale la somme des deux sur la durée choisie.

Deux méthodes :

* ``'tabulation'`` : vous saisissez les prix posés du devis, épaisseur par épaisseur. C'est la méthode à préférer ;
* ``'algebrique'`` : vous donnez un seul prix par m³ d'isolant, avant d'avoir un devis.

Exemple : une conduite de vapeur DN 100
---------------------------------------

Vapeur à 180 °C, 8 000 h par an pendant 5 ans, chaleur à 60 €/MWh. Les prix posés sont des exemples, à remplacer par votre
devis :

.. code-block:: python

   from HeatTransfer import EconomicInsulationThickness, PipeInsulationAnalysis

   def calorifuger(**reglages):
       o = EconomicInsulationThickness.Object()
       o.do_mm, o.k_isolant = 114.3, 0.045               # tube, laine minérale
       o.T_chaud, o.T_amb = 180.0, 15.0
       o.duree_h, o.prix_chaleur_MWh = 5 * 8000.0, 60.0
       o.epaisseurs_mm = [30, 40, 50, 60, 80, 100, 120, 150]
       o.couts_poses_m = [38, 43, 49, 56, 72, 92, 115, 152]           # €/m posé
       for nom, valeur in reglages.items():
           setattr(o, nom, valeur)
       o.calculate()
       return o

   o = calorifuger()
   print(o.tableau.round(1).to_string(index=False))
   print(f"épaisseur économique : {o.epaisseur_mm} mm, {o.q_W_m:.0f} W/m perdus")
   nu = EconomicInsulationThickness.perte_lineique(114.3, 0.0, 0.045, 180.0, 15.0)
   print(f"tube nu : {nu:.0f} W/m")

Sortie réelle :

.. code-block:: text

    epaisseur_mm  q_W_m  cout_chaleur_m  cout_pose_m  cout_total_m
              30   98.5           236.4           38         274.4
              40   80.9           194.1           43         237.1
              50   69.6           167.0           49         216.0
              60   61.7           148.1           56         204.1
              80   51.4           123.3           72         195.3
             100   44.9           107.6           92         199.6
             120   40.3            96.8          115         211.8
             150   35.6            85.5          152         237.5
   épaisseur économique : 80 mm, 51 W/m perdus
   tube nu : 592 W/m

* **80 mm** est le moins cher sur 5 ans.
* **100 mm** coûte 2 % de plus au total et perd 13 % de chaleur en moins : un bon choix si l'énergie risque d'augmenter.
* **Le tube nu** perd plus de dix fois plus.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 28 18 54

   * - Attribut
     - Défaut
     - Rôle
   * - ``do_mm``
     - ``219.1``
     - Diamètre extérieur du tube (mm)
   * - ``k_isolant``
     - ``0.09``
     - Conductivité de l'isolant à sa température moyenne (W/m.K)
   * - ``T_chaud``, ``T_amb``
     - ``500.0``, ``20.0``
     - Températures du tube et de l'air (°C)
   * - ``h_ext``
     - ``10.0``
     - Échange avec l'air (W/m².K)
   * - ``duree_h``
     - ``40000.0``
     - Heures de fonctionnement sur toute la durée étudiée
   * - ``prix_chaleur_MWh``
     - ``41.04``
     - Prix de la chaleur **utile** : prix du combustible divisé par le rendement
   * - ``epaisseurs_mm``, ``couts_poses_m``
     - exemple publié
     - Devis : épaisseurs croissantes et prix posé par mètre
   * - ``methode``
     - ``'tabulation'``
     - ``'tabulation'`` ou ``'algebrique'``
   * - ``C_m3``
     - ``450.0``
     - Méthode algébrique : prix d'un m³ d'isolant supplémentaire

Variante : prix de la chaleur et durée de marche
------------------------------------------------

.. code-block:: python

   # variante : un paramètre à la fois
   for prix in (30.0, 60.0, 120.0):
       print(f"chaleur à {prix:3.0f} €/MWh : {calorifuger(prix_chaleur_MWh=prix).epaisseur_mm} mm")
   print(f"2 000 h par an      : {calorifuger(duree_h=5 * 2000.0).epaisseur_mm} mm")

   # sans devis détaillé : prix d'un m3 d'isolant, tiré de deux lignes de prix
   C = EconomicInsulationThickness.cout_incremental(72, 92, 80, 100, 114.3)
   o = calorifuger(methode="algebrique", C_m3=C)
   print(f"algébrique ({C:.0f} €/m3) : {o.epaisseur_mm:.0f} mm")

Sortie réelle :

.. code-block:: text

   chaleur à  30 €/MWh : 60 mm
   chaleur à  60 €/MWh : 80 mm
   chaleur à 120 €/MWh : 100 mm
   2 000 h par an      : 50 mm
   algébrique (1082 €/m3) : 82 mm

Partir d'un calcul de déperditions
----------------------------------

``depuis_conduite`` reprend le diamètre, l'isolant et les températures d'un calcul déjà fait avec
:doc:`pipe_insulation_analysis` :

.. code-block:: python

   conduite = PipeInsulationAnalysis.Object("Water", 90, 20, 100, insulation_thickness=0.05, emissivity=0.9)
   conduite.calculate()
   o = EconomicInsulationThickness.Object.depuis_conduite(conduite)
   o.duree_h, o.prix_chaleur_MWh = 40000.0, 60.0
   o.epaisseurs_mm = [20, 30, 40, 50, 60, 80, 100]
   o.couts_poses_m = [28, 32, 37, 43, 50, 66, 85]
   o.calculate()
   print(f"eau à 90 °C : {o.epaisseur_mm} mm, {o.cout_total_m:.0f} €/m sur la durée")

Sortie réelle :

.. code-block:: text

   eau à 90 °C : 60 mm, 106 €/m sur la durée

Cas refusés
-----------

.. code-block:: python

   essais = [
       ("conduite froide", dict(T_chaud=6.0, T_amb=20.0)),
       ("devis trop court", dict(epaisseurs_mm=[30, 40, 50], couts_poses_m=[38, 43, 49])),
       ("prix manquants", dict(couts_poses_m=[38, 43])),
       ("chaleur gratuite", dict(prix_chaleur_MWh=0.0)),
   ]
   for nom, reglages in essais:
       try:
           calorifuger(**reglages)
           print(nom, ": accepté")
       except ValueError as e:
           print(f"{nom} : {e}")

Sortie réelle :

.. code-block:: text

   conduite froide : conduite à 6.0 °C dans une ambiance à 20.0 °C : l'épaisseur économique ne traite que les conduites chaudes ; en froid, dimensionner contre la condensation.
   devis trop court : coût total minimal au bord du devis (50 mm) : l'optimum est hors de la plage, ajouter des épaisseurs.
   prix manquants : tabulation : autant de coûts que d'épaisseurs, et au moins trois (reçu 8 et 2).
   chaleur gratuite : prix_chaleur_MWh strictement positif attendu (reçu 0.0).

Pièges
------

* **Prix constants** : ni actualisation, ni hausse de l'énergie. Une hausse pousse vers plus épais.
* **Vannes, brides et coudes ignorés.** Une vanne nue perd autant que plusieurs mètres de tube : calorifugez-la à part.
* **Sécurité des personnes.** L'épaisseur économique ne garantit pas une surface assez froide au toucher : vérifiez la
  température de surface avec :doc:`pipe_insulation_analysis`.
* **Conduites froides refusées** : leur épaisseur dépend de la condensation, pas du coût.

Dans PyqtSimulator
------------------

Le nœud **« Épaisseur économique de calorifuge »** (op 772) est autonome. Le devis se saisit dans ses champs, avec un point
décimal. Exemple livré : :doc:`../interface/scenes/epaisseur_economique_de_calorifuge_bahadori_2014`.

.. admonition:: Validation : Bahadori 2014, § 1.6 à 1.7.4, p. 54-64
   :class: validation

   Tube de 219,1 mm, 500 °C, 40 000 h. Valeurs reprises du test ``test/Reference/test_bahadori_epaisseur_economique.py`` de la
   bibliothèque.

   .. list-table::
      :header-rows: 1
      :widths: 52 18 18 12

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - Épaisseur économique, tabulation (tableau 1.16, p. 55)
        - 210 mm
        - 210 mm
        - 0
      * - Coût total par mètre, même tableau
        - 597,59
        - 600,95
        - +0,6 %
      * - Perte avec 50 mm
        - 624 W/m
        - 627,8 W/m
        - +0,6 %
      * - Épaisseur, méthode algébrique (p. 60)
        - 192,4 mm
        - 192,4 mm
        - 0

   Les 15 épaisseurs du tableau 1.18 (400 à 600 °C) sont retrouvées à 1,7 mm près. La source contient plusieurs erreurs
   d'impression, listées dans la documentation de la classe.

   **Non validé** : ``depuis_conduite`` n'a pas de valeur publiée.

Voir aussi
----------

* :doc:`pipe_insulation_analysis` : déperditions et température de surface ;
* :doc:`conduite_enterree` : conduite calorifugée dans le sol ;
* :doc:`../004-hydraulic/diametre_economique` : diamètre économique d'une conduite.
