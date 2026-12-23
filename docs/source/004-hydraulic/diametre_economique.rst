.. _diametre_economique:

Diamètre économique d'une conduite
==================================

.. figure:: ../images/scene_diametre_economique_de_conduite_aspen_plus_al_malah_2017_ch_9.svg
   :alt: Scène PyqtSimulator : diamètre économique d'une conduite d'eau
   :align: center
   :width: 385px

   La scène livrée : une conduite d'eau de 2 km.

À quoi ça sert
--------------

Une petite conduite coûte peu à l'achat, mais cher en pompage. Une grosse conduite, l'inverse. Le module
``EconomicPipeDiameter`` cherche le diamètre qui rend minimale la somme des deux coûts, sur un an.

Deux fonctions suffisent :

* ``optimum_diameter`` : le diamètre le moins cher ;
* ``annual_costs`` : les coûts d'un diamètre donné, pour comparer les tubes du commerce.

Exemple : 50 m³/h d'eau sur 500 m
---------------------------------

Aucun prix n'est fourni par défaut : ceux ci-dessous sont des ordres de grandeur, à remplacer par votre devis.

.. code-block:: python

   import math
   from ThermodynamicCycles.Hydraulic.EconomicPipeDiameter import annual_costs, optimum_diameter

   prix = {"X": 250.0, "x": 1.3,        # tube : 250 € x D^1,3 par mètre (D en m)
           "F": 1.5,                    # vannes, raccords et pose : 1,5 fois le prix du tube
           "a": 0.10, "b": 0.02,        # amortissement et entretien, par an
           "Y": 6000.0, "C_en": 0.15,   # heures par an, prix du kWh
           "J": 0.3, "E": 0.65,         # pertes singulières / linéaires, rendement du pompage
           "M": 0.11, "m": 0.25}        # frottement : 0,11 (rugosité / D)^0,25

   def optimum(m3_h=50.0, longueur=500.0, **changements):
       return optimum_diameter(longueur, m3_h / 3.6, 998.0, 4.6e-5, {**prix, **changements},
                               D_min=0.02, D_max=0.60)

   def vitesse(m3_h, D):
       return m3_h / 3600 / (math.pi * D**2 / 4)

   D, cout = optimum()
   print(f"diamètre économique : {1000*D:.0f} mm, {vitesse(50, D):.2f} m/s, {cout:.0f} €/an")

Sortie réelle :

.. code-block:: text

   diamètre économique : 134 mm, 0.99 m/s, 3430 €/an

La vitesse trouvée, autour de 1 m/s, est habituelle pour l'eau.

Choisir un tube du commerce
---------------------------

.. code-block:: python

   print("  D (mm)   v (m/s)   tube   pompage   total (€/an)")
   for D in (0.065, 0.080, 0.100, 0.125, 0.150):
       tube, pompage, total = annual_costs(D, 500.0, 50 / 3.6, 998.0, 4.6e-5, prix)
       print(f"{1000*D:8.0f} {vitesse(50, D):9.2f} {tube:6.0f} {pompage:9.0f} {total:8.0f}")

Sortie réelle :

.. code-block:: text

     D (mm)   v (m/s)   tube   pompage   total (€/an)
         65      4.19   1074     30343    31417
         80      2.76   1406     10201    11607
        100      1.77   1879      3161     5041
        125      1.13   2512       980     3492
        150      0.79   3184       376     3560

Près de l'optimum, le coût varie peu : 125 et 150 mm se valent à 2 % près. Prenez alors le plus gros, qui laisse de la
marge. En dessous, l'erreur coûte cher : le 80 mm revient trois fois plus cher par an.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 76

   * - Donnée
     - Rôle
   * - ``L``
     - Longueur (m). Elle ne change pas le diamètre, seulement le coût.
   * - ``mass_flow``, ``rho``
     - Débit (kg/s) et masse volumique (kg/m³)
   * - ``roughness``
     - Rugosité du tube (m) : 4,6e-5 pour l'acier neuf
   * - ``D_min``, ``D_max``
     - Intervalle de recherche (m)
   * - ``X``, ``x``
     - Prix du tube par mètre : :math:`X D^x`
   * - ``F``
     - Vannes, raccords et pose, en fraction du prix du tube
   * - ``a``, ``b``
     - Amortissement et entretien, en fraction de l'investissement par an
   * - ``Y``, ``C_en``
     - Heures de marche par an et prix du kWh électrique
   * - ``J``, ``E``
     - Pertes singulières rapportées au frottement, rendement global de la pompe
   * - ``M``, ``m``
     - Loi de frottement :math:`\xi = M (\varepsilon / D)^m`

Variante : prix de l'énergie, durée de marche, débit
----------------------------------------------------

.. code-block:: python

   # variante : un paramètre à la fois
   for nom, r in (("kWh à 0,10 €", dict(C_en=0.10)), ("kWh à 0,30 €", dict(C_en=0.30)),
                  ("2 000 h/an", dict(Y=2000.0)), ("8 760 h/an", dict(Y=8760.0))):
       print(f"{nom:13s} : {1000*optimum(**r)[0]:4.0f} mm")
   for m3_h in (10, 50, 200):
       D, _ = optimum(m3_h)
       print(f"{m3_h:4d} m3/h     : {1000*D:4.0f} mm, {vitesse(m3_h, D):.2f} m/s")

Sortie réelle :

.. code-block:: text

   kWh à 0,10 €  :  126 mm
   kWh à 0,30 €  :  149 mm
   2 000 h/an    :  113 mm
   8 760 h/an    :  142 mm
     10 m3/h     :   64 mm, 0.86 m/s
     50 m3/h     :  134 mm, 0.99 m/s
    200 m3/h     :  253 mm, 1.11 m/s

Tripler le prix de l'électricité n'ajoute que 23 mm. Le débit compte bien plus.

Cas refusés
-----------

.. code-block:: python

   essais = [
       ("intervalle trop étroit", lambda: optimum_diameter(500.0, 14.0, 998.0, 4.6e-5, prix, 0.15, 0.60)),
       ("prix manquants", lambda: annual_costs(0.1, 500.0, 14.0, 998.0, 4.6e-5, {"X": 250.0})),
       ("diamètre nul", lambda: annual_costs(0.0, 500.0, 14.0, 998.0, 4.6e-5, prix)),
       ("rendement nul", lambda: optimum(E=0)),
   ]
   for nom, essai in essais:
       try:
           essai()
           print(nom, ": accepté")
       except ValueError as e:
           print(f"{nom} : {e}")

Sortie réelle :

.. code-block:: text

   intervalle trop étroit : Diametre economique : le minimum est sur une borne (0.15 m) ; elargir [D_min, D_max].
   prix manquants : Diametre economique : coefficients manquants x, F, a, b, Y, C_en, J, E, M, m (aucun defaut ; jeu publie : COEFFICIENTS_AL_MALAH_2015).
   diamètre nul : Diametre economique : D, L, debit et rho > 0, rugosite >= 0.
   rendement nul : Diametre economique : E doit etre > 0, recu 0.

Pièges
------

* **Frottement simplifié.** La loi ne dépend pas de la vitesse. Elle convient à un écoulement très turbulent et sous-estime
  les pertes à faible vitesse. Vérifiez le tube retenu avec :doc:`perte_pression_lineaire`.
* **Hauteur à monter non comptée** : elle ne dépend pas du diamètre.
* **Vitesse limite non vérifiée** : bruit, érosion et coups de bélier peuvent imposer un tube plus gros.
* **Cohérence des monnaies** : ``X`` et ``C_en`` dans la même unité.

Dans PyqtSimulator
------------------

Le nœud **« Diamètre économique de conduite »** (op 531) est autonome.

Scène livrée : :doc:`../interface/scenes/diametre_economique_de_conduite_aspen_plus_al_malah_2017_ch_9`.

.. admonition:: Validation : Al-Malah 2017, chapitre 9, figures 9.15 et 9.16, p. 260
   :class: validation

   Eau, 36 000 kg/h, 2 000 m, acier au carbone. Valeurs reprises du test ``test/Hydraulic/test_economic_pipe_diameter.py`` de
   la bibliothèque.

   .. list-table::
      :header-rows: 1
      :widths: 46 20 20 14

      * - Grandeur
        - Publié (Aspen Plus)
        - Modèle
        - Écart
      * - Diamètre économique
        - 283,4 mm
        - 285,0 mm
        - +0,6 %
      * - Coût annuel
        - 92 729 $
        - 92 744 $
        - +0,02 %

   **Erreur du livre.** Ces valeurs contiennent une erreur d'unités : le pompage y est compté 1 000 fois trop cher (watts pris
   pour des kilowatts). La bibliothèque corrige par défaut et trouve alors **102 mm**, soit 1,23 m/s.
   ``convention_eq_9_4=True`` rejoue le calcul du livre, pour comparaison seulement.

Voir aussi
----------

* :doc:`perte_pression_lineaire` : perte de charge du tube retenu ;
* :doc:`../001-heat_transfer/epaisseur_economique` : la même démarche pour le calorifuge ;
* :doc:`../010-achat-energie/rentabilite_actions` : retour, VAN et TRI.
