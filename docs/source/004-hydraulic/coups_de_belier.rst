.. _transient:

Coups de bélier
===============

.. figure:: ../images/schema_coup_de_belier.svg
   :alt: Schéma de transient : forme, ports et connexions
   :align: center
   :width: 100%

   Forme, ports et raccordement de ``transient`` ; paramètres sous leur
   nom de code, avec leur valeur par défaut.

Régime transitoire d'un réseau de liquide : la surpression d'un coup de bélier, par exemple à la fermeture d'une vanne.

À quoi ça sert
--------------

Avant de simuler un réseau, l'ingénieur veut l'ordre de grandeur : **quelle
surpression maximale** si une vanne se ferme brusquement, et **en combien de
temps** une fermeture cesse d'être « brusque ». Le module ``transient`` fournit
pour cela trois fonctions tirées de M. Frelin, *Coups de bélier*, Techniques de
l'Ingénieur BM 4 176 (2002) :

* ``liquid_bulk_modulus(fluid, T_K, P_Pa)`` — module d'élasticité du liquide
  ε = ρ a² (éq. 13), à partir de CoolProp ;
* ``wave_speed(rho, bulk_modulus, D_inner, wall_thickness, young_modulus)`` —
  célérité des ondes dans une conduite **mince** déformable (éq. 40) ;
* ``joukowsky_head(c, delta_V)`` — surpression d'un arrêt brusque, Δh = c ΔV / g
  (éq. 9).

La simulation complète d'un réseau (méthode des caractéristiques, fermeture
progressive, cavitation détectée) est décrite dans
:doc:`../013-simulation-temporelle/coup_de_belier`, à partir d'une scène de
l'IHM. Cette page ne la répète pas.

Exemple : surpression maximale dans une conduite acier DN200
------------------------------------------------------------

.. code-block:: python

    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.Hydraulic.transient import (
        liquid_bulk_modulus, wave_speed, joukowsky_head)

    T, P = 293.15, 3e5                       # eau à 20 °C, 3 bar
    rho = PropsSI("D", "T", T, "P", P, "water")
    eps = liquid_bulk_modulus("water", T, P) # module d'élasticité du liquide (Pa)

    c = wave_speed(rho, eps, D_inner=0.2101, wall_thickness=0.0063,
                   young_modulus=210e9)      # acier DN200, 6,3 mm
    dH = joukowsky_head(c, delta_V=1.5)      # arrêt brusque d'une vitesse de 1,5 m/s

    print(f"epsilon = {eps / 1e9:.2f} GPa, célérité c = {c:.0f} m/s")
    print(f"surpression de Joukowsky = {dH:.0f} m de colonne = {rho * 9.80665 * dH / 1e5:.1f} bar")
    print(f"fermeture « brusque » si plus rapide que 2L/c = {2 * 1000 / c:.2f} s (L = 1 000 m)")

Sortie réelle :

.. code-block:: text

   epsilon = 2.19 GPa, célérité c = 1277 m/s
   surpression de Joukowsky = 195 m de colonne = 19.1 bar
   fermeture « brusque » si plus rapide que 2L/c = 1.57 s (L = 1 000 m)

Une vanne qui se ferme en moins de 1,6 s sur 1 000 m de conduite produit la
surpression complète de 19 bar, quelle que soit sa loi de fermeture ; au-delà,
la surpression diminue et seule la simulation la chiffre.

Contenu du module
-----------------

* **Fonctions publiques** : ``K_from_kv``, ``check_valve_reversals``, ``from_hydraulic_network``, ``joukowsky_head``, ``linear_closure``, ``liquid_bulk_modulus``, ``wave_speed``.
* **Classes** : ``ConversionReport``, ``TransientNetwork``, ``TransientNode``, ``TransientPipe``, ``TransientResult``, ``TransientValve``.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 30 46

   * - Grandeur
     - Valeur à saisir
     - Effet sur le résultat
   * - ``D_inner``, ``wall_thickness``
     - diamètre intérieur et épaisseur de la fiche du tube (m)
     - Un tube mince et souple ralentit les ondes. Hypothèse de la source :
       épaisseur petite devant le diamètre.
   * - ``young_modulus``
     - module d'Young du matériau de la conduite (Pa), sur la fiche du tube
     - Premier facteur : un plastique divise la célérité par 3,5 à 4,5.
   * - ``liquid_bulk_modulus(fluid, T, P)``
     - fluide et température réels
     - ~2,2 GPa pour l'eau à 20 °C.
   * - ``delta_V``
     - variation de vitesse : la vitesse en service pour une fermeture
       totale
     - Surpression proportionnelle.

Variante exécutée : le matériau de la conduite
----------------------------------------------

Même diamètre intérieur, même vitesse ; les épaisseurs et modules d'Young
ci-dessous sont des **valeurs indicatives** à remplacer par celles de la fiche
du tube.

.. code-block:: python

    # variante : matériau de la conduite (à la suite de l'exemple)
    tubes = [  # (nom, épaisseur m, module d'Young Pa) -- valeurs indicatives
        ("acier 6,3 mm",    0.0063, 210e9),
        ("fonte ductile 6 mm", 0.006, 170e9),
        ("PVC 9,6 mm",      0.0096, 3.0e9),
        ("PEHD 18,2 mm",    0.0182, 1.0e9),
    ]
    for nom, e, E in tubes:
        c_tube = wave_speed(rho, eps, D_inner=0.2101, wall_thickness=e, young_modulus=E)
        dH_tube = joukowsky_head(c_tube, delta_V=1.5)
        print(f"{nom:19s}: c = {c_tube:5.0f} m/s, surpression {dH_tube:4.0f} m "
              f"({rho * 9.80665 * dH_tube / 1e5:4.1f} bar), 2L/c = {2000 / c_tube:4.1f} s")

Sortie réelle :

.. code-block:: text

   acier 6,3 mm       : c =  1277 m/s, surpression  195 m (19.1 bar), 2L/c =  1.6 s
   fonte ductile 6 mm : c =  1230 m/s, surpression  188 m (18.4 bar), 2L/c =  1.6 s
   PVC 9,6 mm         : c =   359 m/s, surpression   55 m ( 5.4 bar), 2L/c =  5.6 s
   PEHD 18,2 mm       : c =   289 m/s, surpression   44 m ( 4.3 bar), 2L/c =  6.9 s

Lecture : une conduite plastique encaisse 3,5 à 4,5 fois moins de surpression
qu'une conduite métallique pour la même manœuvre, mais une fermeture y reste
« brusque » 3,5 à 4,5 fois plus longtemps (2L/c de 5,6 à 6,9 s au lieu de 1,6 s).
Remplacer un tronçon acier par du PEHD change donc à la fois la surpression et
le temps de fermeture minimal à imposer aux vannes.

Cas limite refusé
-----------------

.. code-block:: python

    # à la suite : épaisseur nulle refusée
    try:
        wave_speed(rho, eps, D_inner=0.2101, wall_thickness=0.0, young_modulus=210e9)
    except ValueError as erreur:
        print("Refusé :", erreur)

Sortie réelle :

.. code-block:: text

   Refusé : wave_speed : wall_thickness doit etre > 0, recu 0.0

Pièges
------

.. code-block:: python

    # à la suite : ce que la formule ne vérifie pas
    print("vitesse négative  :", round(joukowsky_head(c, delta_V=-1.5)), "m")
    print("tube très épais   :", round(wave_speed(rho, eps, D_inner=0.05, wall_thickness=0.05,
                                                 young_modulus=210e9)), "m/s")

Sortie réelle :

.. code-block:: text

   vitesse négative  : -195 m
   tube très épais   : 1475 m/s

* **La formule de tube mince est appliquée à tout tube** : une épaisseur égale
  au diamètre (cas absurde ci-dessus) est acceptée. La source donne, pour un
  tube épais, une constante correctrice (tableau 1) non implémentée ; restez
  dans le domaine épaisseur ≪ diamètre.
* **Joukowsky donne un maximum, pas une évolution** : c'est la surpression
  d'une fermeture plus rapide que ``2L/c``. Pour une fermeture plus lente,
  une pompe qui s'arrête ou un réseau maillé, utilisez la simulation de
  :doc:`../013-simulation-temporelle/coup_de_belier`.
* **Le signe de ``delta_V`` donne le sens** : une baisse de vitesse en amont
  d'une vanne crée une surpression, en aval une dépression (risque de
  cavitation), que la fonction rend négative sans commentaire.
* **Ajoutez la pression de service** : la surpression s'ajoute à la pression
  statique en régime permanent pour vérifier la tenue (PN) de la conduite.

.. _validation_coups_de_belier_frelin:

Validation chiffrée : l'exemple résolu de Frelin
------------------------------------------------

**Source.** M. Frelin, « Coups de bélier », *Techniques de l'Ingénieur*, traité
Génie mécanique, **BM 4 176**, 2002 : énoncé au §4.5 p. 12-13, solution exacte par
la méthode des caractéristiques sans frottement, **tableau 7 p. 25**. C'est la
source primaire du module (``transient.py``), relue par la bibliothèque le
24/09/2026. Les valeurs ci-dessous sont celles que le test de la bibliothèque
(``test/Hydraulic/test_coup_de_belier.py``) transcrit de ce tableau ; le PDF n'a pas
été retrouvé dans la bibliothèque lors de la rédaction de cette page, la
transcription n'a donc pas été relue une seconde fois ici.

**Énoncé.** Conduite d'alimentation de 600 m, D = 0,5 m, célérité 1 200 m/s, charge
153 m au réservoir ; la vanne aval se ferme en 2,1 s selon ξ = 635 q²/(1 − t/T)².
Les anciennes références de cette page (Allievi, Joukowsky, Wylie & Streeter)
n'étaient pas rejouées : elles sont remplacées par cet exemple.

.. code-block:: python

   import math
   from ThermodynamicCycles.Hydraulic.transient import (
       TransientNetwork, linear_closure, joukowsky_head)

   # Frelin, BM 4 176 (2002), §4.5 p. 12 : conduite 600 m, D 0,5 m, c 1 200 m/s,
   # charge 153 m, vanne fermée en 2,1 s selon xi = 635 q²/(1 - t/T)², sans frottement
   net = TransientNetwork(fluid="water", T_K=293.15)
   net.add_node("R", head=153.0)          # réservoir
   net.add_node("V")                      # vanne
   net.add_node("ATM", head=0.0)          # rejet à l'atmosphère
   net.add_pipe("conduite", "R", "V", L=600.0, D=0.5, c=1200.0, friction_factor=0.0)
   net.add_valve("vanne", "V", "ATM", linear_closure(635.0, 2.1))
   dt = 0.025
   r = net.run(5.0, dt=dt)

   # Tableau 7 p. 25 : hauteur (m) et débit (m³/s) à la vanne
   TABLEAU_7 = [(0.5, 195.46, 0.423), (1.0, 252.87, 0.331), (1.5, 259.99, 0.183),
                (2.0, 240.79, 0.029), (2.5, 159.90, 0.0), (3.0, 83.48, 0.0),
                (4.0, 222.52, 0.0)]
   print("  t (s)   H publié   H modèle   écart (m)   q publié   q modèle")
   for t, h, q in TABLEAU_7:
       k = round(t / dt)
       H, Q = r.node_heads["V"][k], r.valve_flows["vanne"][k]
       print(f"  {t:4.1f}   {h:8.2f}   {H:8.2f}   {H - h:+8.2f}    {q:7.3f}    {Q:7.3f}")

   A = math.pi * 0.5**2 / 4
   print(f"Surpression max. (loi progressive) : {r.max_head('V') - 153:.1f} m")
   print(f"Joukowsky, fermeture instantanée : {joukowsky_head(1200.0, math.sqrt(153/635)/A):.1f} m")

Sortie réelle :

.. code-block:: text

     t (s)   H publié   H modèle   écart (m)   q publié   q modèle
      0.5     195.46     195.47      +0.01      0.423      0.423
      1.0     252.87     252.90      +0.03      0.331      0.331
      1.5     259.99     260.03      +0.04      0.183      0.183
      2.0     240.79     240.84      +0.05      0.029      0.029
      2.5     159.90     159.91      +0.01      0.000      0.000
      3.0      83.48      83.44      -0.04      0.000      0.000
      4.0     222.52     222.56      +0.04      0.000      0.000
   Surpression max. (loi progressive) : 107.2 m
   Joukowsky, fermeture instantanée : 305.9 m

.. list-table:: Synthèse
   :header-rows: 1
   :widths: 46 18 18 18

   * - Grandeur
     - Publié
     - Modèle
     - Écart
   * - Hauteur à la vanne, 7 dates du tableau 7
     - 83,48 à 259,99 m
     - 83,44 à 260,03 m
     - **≤ 0,05 m**
   * - Débit à la vanne
     - 0,423 à 0 m³/s
     - identique au millième
     - **0**
   * - Surpression de Joukowsky (fermeture instantanée, p. 13)
     - 306 m
     - 305,9 m
     - **−0,03 %**

**Ce que les chiffres disent.**

- La méthode des caractéristiques du module retrouve la solution exacte à
  **5 cm près** sur 250 m de hauteur, soit moins de 0,02 %. Frelin arrondit g à
  9,81 et ses coefficients à quatre chiffres : l'écart est de cet ordre.
- La fermeture progressive en 2,1 s limite la surpression à **107 m**, contre
  306 m pour une fermeture instantanée : c'est la conclusion chiffrée de l'exemple.
- Le frottement est nul dans cet exemple ; la loi avec perte de Darcy
  (éq. 90-91) n'est pas confrontée à un cas publié.

**Conclusion.** Validé sur l'exemple résolu de Frelin (tableau 7), écart maximal
0,05 m sur la hauteur et nul sur le débit, sans frottement.

Voir :doc:`index` pour la liste de tous les modèles hydrauliques.

.. admonition:: Validation : Frelin, BM 4 176, tableau 7 p. 25
   :class: validation

   **Source** : M. Frelin, « Coups de bélier », *Techniques de l'Ingénieur* BM 4 176,
   2002, §4.5 p. 12-13 et tableau 7 p. 25. **Montage** : conduite de 600 m, vanne
   fermée en 2,1 s, méthode des caractéristiques sans frottement.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - H vanne à 1,5 s
        - 259,99 m
        - 260,03 m
        - +0,04 m
      * - H vanne à 3,0 s
        - 83,48 m
        - 83,44 m
        - −0,04 m
      * - Joukowsky instantané
        - 306 m
        - 305,9 m
        - −0,03 %

   **Conclusion.** Validé, écart ≤ 0,05 m sur la hauteur (détail :
   :ref:`validation_coups_de_belier_frelin`).
