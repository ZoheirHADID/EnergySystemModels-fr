.. _refroidissement-aliments:

Refroidissement d'un aliment : durée et froid à fournir
=======================================================

Vous devez refroidir un produit sans le congeler (jambon, carcasse, fruit, plat cuisiné) ? Donnez sa forme, ses dimensions,
ses propriétés, le milieu froid et la température visée. ``ThermodynamicCycles.Refrigeration.FoodCoolingTime`` rend la
durée, la chaleur retirée par kilogramme et, avec un débit de produit, la puissance à évacuer.

.. math::

   Y = \frac{T_{final} - T_{milieu}}{T_{initial} - T_{milieu}}, \qquad
   Bi = \frac{h \, L}{k}, \qquad
   t = \frac{3 \, \rho \, c \, L^2}{\omega^2 \, k \, E} \, \ln \frac{j}{Y}

- ``L`` : demi-épaisseur ou rayon, soit ``D / 2`` ; ``ω`` : racine de ``ω cot ω + Bi − 1 = 0`` ;
- ``E`` : dimension équivalente de la forme ; ``j`` : facteur de retard, au centre ou en moyenne ;
- ``Y`` : part de l'écart initial qui reste à la fin.

.. list-table::
   :header-rows: 1
   :widths: 18 82

   * - ``method``
     - Calcul
   * - ``lin``
     - Formule ci-dessus (Lin et al.), toutes les formes. C'est le défaut
   * - ``hayakawa``
     - ``t = f / 2,303 × ln(j / Y)`` avec un indice de géométrie ; ``ellipsoide`` et température moyenne seulement
   * - ``serie``
     - Solution exacte en série ; brique et cylindre fini par produit des solutions ; pas d'ellipsoïde

Premier calcul : un jambon refroidi à l'air
-------------------------------------------

Donnez les dimensions dans l'ordre croissant : ``D`` est la plus petite.

.. code-block:: python

    from ThermodynamicCycles.Refrigeration.FoodCoolingTime import Object as Refroidissement

    # ASHRAE Refrigeration 2018, exemple 1 : jambon refroidi à l'air
    jambon = Refroidissement()
    jambon.shape = "ellipsoide"
    jambon.D, jambon.D2, jambon.D3 = 0.102, 0.165, 0.279    # m, dans l'ordre croissant
    jambon.T_initial, jambon.T_final = 70, 10               # °C
    jambon.where = "moyenne"                                # 10 °C en moyenne dans la masse
    jambon.T_medium, jambon.h = -1, 48                      # air à -1 °C, 48 W/m²/K
    jambon.rho, jambon.c, jambon.k = 1080, 3740, 0.379
    jambon.calculate()
    print(f"Bi = {jambon.Bi:.2f}, écart restant Y = {jambon.Y:.3f}")
    print(f"E = {jambon.E:.3f}, j = {jambon.j:.3f}")
    print(f"Durée : {jambon.t_cool:.0f} s, soit {jambon.t_cool / 3600:.2f} h")
    print(f"Chaleur retirée : {jambon.q_removed / 1e3:.1f} kJ/kg")

Sortie réelle :

.. code-block:: text

   Bi = 6.46, écart restant Y = 0.155
   E = 1.453, j = 0.719
   Durée : 12189 s, soit 3.39 h
   Chaleur retirée : 224.4 kJ/kg

Le manuel publie E = 1,45, j = 0,721 et 12 228 s : écart de −0,3 %.

La même pièce par la seconde méthode du manuel :

.. code-block:: python

    jambon.method = "hayakawa"
    jambon.calculate()
    print(f"hayakawa : {jambon.t_cool:.0f} s, f = {jambon.f:.0f} s, j = {jambon.j:.3f}")

Sortie réelle :

.. code-block:: text

   hayakawa : 12470 s, f = 17818 s, j = 0.776

Publié : 12 400 s et f = 17 700 s, arrondis à trois chiffres. Les deux méthodes s'accordent à 2,3 %.

Centre ou moyenne, formule ou série
-----------------------------------

``where`` choisit la température visée : ``centre`` (défaut) ou ``moyenne``. ``method = "serie"`` sert de contrôle.

.. code-block:: python

    # Dincer 2003, exemple 6.3 : brique de 200 x 300 x 400 mm, 30 à 5 °C au centre
    for methode in ("lin", "serie"):
        for position in ("centre", "moyenne"):
            brique = Refroidissement()
            brique.shape, brique.method, brique.where = "brique", methode, position
            brique.D, brique.D2, brique.D3 = 0.2, 0.3, 0.4
            brique.T_initial, brique.T_final, brique.T_medium, brique.h = 30, 5, 0, 20
            brique.rho, brique.c, brique.k = 1000, 3900, 0.5
            brique.calculate()
            print(f"{methode}, {position} : {brique.t_cool:.0f} s, soit {brique.t_cool / 3600:.1f} h")

Sortie réelle :

.. code-block:: text

   lin, centre : 65535 s, soit 18.2 h
   lin, moyenne : 43549 s, soit 12.1 h
   serie, centre : 65588 s, soit 18.2 h
   serie, moyenne : 40519 s, soit 11.3 h

Au centre, la formule de Lin suit la série à 0,1 %. En moyenne, elle donne 7,5 % de plus sur cette brique : prenez la
série quand la durée en moyenne décide d'un équipement.

Puissance à évacuer et air de refroidissement
---------------------------------------------

Donnez ``m_dot_product`` pour obtenir la puissance. Un courant relié à ``Medium_Inlet`` fixe la température du milieu ;
``T_medium`` n'est alors plus lu.

.. code-block:: python

    from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI

    jambon.method = "lin"
    jambon.T_medium = None                    # le courant relié donne la température
    jambon.m_dot_product = 0.05               # kg/s de jambon, soit 180 kg/h
    air = jambon.Medium_Inlet
    air.fluid, air.F, air.P = "Air", 4.0, 101325.0
    air.h = ThermoPropsSI("H", "P", air.P, "T", 272.15, "Air")     # -1 °C
    jambon.calculate()
    print(f"Puissance à évacuer : {jambon.Q_removed / 1e3:.2f} kW")
    print(f"Masse en refroidissement : {jambon.holdup:.0f} kg")
    print(f"Air en sortie : {jambon.T_medium_out:.2f} °C")

Sortie réelle :

.. code-block:: text

   Puissance à évacuer : 11.22 kW
   Masse en refroidissement : 609 kg
   Air en sortie : 1.79 °C

``holdup`` est la masse présente dans la cellule : débit × durée. La durée reste calculée avec la température
d'entrée de l'air, −1 °C.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 26 14 14 46

   * - Attribut
     - Unité
     - Défaut
     - Rôle
   * - ``shape``
     - –
     - ``plaque``
     - ``plaque``, ``cylindre``, ``sphere``, ``brique``, ``cylindre_fini``, ``ellipsoide``
   * - ``D``
     - m
     - vide
     - Épaisseur ou diamètre : la plus petite dimension
   * - ``D2``, ``D3``
     - m
     - vide
     - Autres dimensions, ``D <= D2 <= D3`` ; ``cylindre_fini`` : ``D`` diamètre, ``D2`` hauteur
   * - ``T_initial``, ``T_final``
     - °C
     - vide
     - Températures du produit, avec ``T_milieu < T_final < T_initial``
   * - ``where``
     - –
     - ``centre``
     - ``T_final`` visée au ``centre`` ou en ``moyenne``
   * - ``T_medium``
     - °C
     - vide
     - Température du milieu ; sans effet si un courant est relié
   * - ``h``
     - W/m²/K
     - vide
     - Coefficient d'échange en surface
   * - ``x_pack``, ``k_pack``
     - m, W/m/K
     - vide
     - Emballage : ``1/U = 1/h + x/k`` ; vide = produit nu
   * - ``rho``, ``c``, ``k``
     - kg/m³, J/kg/K, W/m/K
     - vide
     - Propriétés du produit, constantes
   * - ``m_dot_product``
     - kg/s
     - vide
     - Débit de produit ; vide = ni puissance ni masse en cours
   * - ``method``
     - –
     - ``lin``
     - ``lin``, ``hayakawa`` ou ``serie``

Résultats : ``t_cool`` (s), ``Bi``, ``Y``, ``E``, ``j``, ``f`` (s, durée d'une division par dix de l'écart), ``q_removed``
(J/kg), ``Q_removed`` (W), ``holdup`` (kg), ``T_medium_out`` (°C). ``df`` reprend le tout en un tableau.

Variante : la même matière en 100 mm, sous trois formes.

.. code-block:: python

    # variante : même matière, 100 mm, trois formes simples
    for forme in ("plaque", "cylindre", "sphere"):
        piece = Refroidissement()
        piece.shape, piece.D = forme, 0.1
        piece.T_initial, piece.T_final, piece.T_medium, piece.h = 30, 5, 0, 20
        piece.rho, piece.c, piece.k = 1000, 3900, 0.5
        piece.calculate()
        t_lin = piece.t_cool
        piece.method = "serie"
        piece.calculate()
        print(f"{forme} : lin {t_lin / 3600:.2f} h, série {piece.t_cool / 3600:.2f} h")

Sortie réelle :

.. code-block:: text

   plaque : lin 9.22 h, série 9.14 h
   cylindre : lin 4.48 h, série 4.41 h
   sphere : lin 2.94 h, série 2.87 h

Une sphère refroidit trois fois plus vite qu'une plaque de même épaisseur : elle échange par toute sa surface.

Limites
-------

- **Fin de refroidissement seulement** pour ``lin`` et ``hayakawa`` : il faut ``Y < 0,7`` au centre et ``Y < 0,55`` en
  moyenne. Au-delà la classe refuse et renvoie vers la série, qui n'a pas cette limite :

  .. code-block:: python

      jambon.Medium_Inlet.fluid = None
      jambon.T_medium = -1
      jambon.T_final = 60
      try:
          jambon.calculate()
      except ValueError as refus:
          print(refus)
      print(jambon.t_cool)

  .. code-block:: text

     écart restant Y = 0.859 : l'approximation à un terme demande moins de 0.55 (moyenne) ; method='serie'
     None

  Après un refus, tous les résultats sont vidés.
- **Propriétés constantes, milieu à température constante** : celle d'entrée du courant relié.
- **Ni évaporation en surface, ni respiration.**
- **Pas de congélation** : en dessous du point de congélation, voir :doc:`congelation_aliments`.

Dans PyqtSimulator et sur le site
---------------------------------

Nœud « Refroidissement d'un aliment (durée) » (831). Une entrée facultative à gauche (``Medium_Inlet``, le milieu froid) et
une sortie à droite (``Medium_Outlet``, le milieu réchauffé). Le nœud s'ouvre sur le jambon de l'exemple 1.

Scène « Froid - refroidissement et congelation des aliments (ASHRAE 2018, Sun 2012) », dans
**Exemples > 2 - Froid et pompes à chaleur > Aliments, chambres froides et stockage** : le nœud « Jambon, 70 à 10 °C »,
à côté de quatre congélations.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 46 18 18 18

   * - Cas
     - Publié
     - Calculé
     - Écart
   * - ASHRAE 2018, ch. 20, exemple 1, p. 20.5 et 20.6 : ``Bi``
     - 6,46
     - 6,46
     - nul
   * - Même exemple : ``E``
     - 1,45
     - 1,453
     - arrondi
   * - Même exemple : ``j`` en moyenne
     - 0,721
     - 0,719
     - −0,3 %
   * - Même exemple : durée
     - 12 228 s
     - 12 189 s
     - −0,3 %
   * - ASHRAE 2018, ch. 20, exemple 2, p. 20.6 et 20.7 (``hayakawa``) : ``f``
     - 17 700 s
     - 17 818 s
     - +0,7 %
   * - Même exemple : durée
     - 12 400 s
     - 12 470 s
     - +0,6 %
   * - Dincer 2003, exemple 6.3, p. 450 : brique, centre
     - 63 860 s
     - 65 535 s
     - +2,6 %
   * - Même brique, solution exacte en série, centre
     - –
     - 65 588 s
     - ``lin`` : −0,1 %
   * - Même brique, solution exacte en série, moyenne
     - –
     - 40 519 s
     - ``lin`` : +7,5 %

- **ASHRAE**, *Handbook, Refrigeration*, édition SI, 2018, ch. 20, éq. 1 à 26, table 4, exemples 1 et 2, p. 20.1 à 20.7.
- **I. Dincer**, *Refrigeration Systems and Applications*, Wiley, 2003, ch. 6, exemple 6.3, p. 449 et 450.
- Exemple 2 : le manuel arrondit ses résultats à trois chiffres.
- Tests : ``test/Reference/test_vb142_food_cooling.py``.

.. warning::

   Exemple 6.3 de Dincer : le livre écrit ``1,85 / 2,617`` au lieu de ``1,85 / 2,167``. 2,167 est son propre ``E0`` :
   deux chiffres sont inversés. Il obtient ``E = 1,387`` au lieu de 1,353, d'où ses 63 860 s. Les 65 535 s calculés
   sont confirmés par la solution exacte, 65 588 s.

Voir aussi
----------

- :doc:`congelation_aliments` : durée de congélation du même produit ;
- :doc:`chambre_froide` : bilan frigorifique de la chambre qui reçoit le produit ;
- :doc:`refrigeration` : cycle de la machine qui fournit le froid.
