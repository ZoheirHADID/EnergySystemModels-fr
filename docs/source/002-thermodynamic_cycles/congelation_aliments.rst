.. _congelation-aliments:

Congélation d'un aliment : durée et froid à fournir
===================================================

Vous dimensionnez un tunnel, un surgélateur ou une cellule de congélation ? Donnez la forme et les dimensions du
produit, ses propriétés, le milieu froid et la température finale au centre.
``ThermodynamicCycles.Refrigeration.FoodFreezingTime`` rend la durée de congélation, la chaleur retirée par kilogramme
et, avec un débit de produit, la puissance à évacuer et la masse présente dans le congélateur.

.. math::

   t = \frac{\rho \, \Delta H}{T_f - T_{milieu}} \left( \frac{P \, D}{h} + \frac{R \, D^2}{k_s} \right)

- ``D`` : plus petite dimension (épaisseur ou diamètre), en entier ; *T*\ :sub:`f` : début de congélation ;
- ``P`` et ``R`` : facteurs de forme ; plaque 1/2 et 1/8, cylindre 1/4 et 1/16, sphère 1/6 et 1/24 ;
- *k*\ :sub:`s`, *ρ* : conductivité et masse volumique du produit **congelé**.

.. list-table::
   :header-rows: 1
   :widths: 24 76

   * - ``method``
     - Calcul
   * - ``plank``
     - ``ΔH = L_f`` : congélation seule, sans refroidissement avant ni après. Plaque, cylindre, sphère, brique
   * - ``nagaoka``, ``levy``
     - Plank avec ``ΔH' = (1 + 0,008 T_i) ΔH`` ou ``(1 + 0,008 (T_i − T_f)) ΔH``, chaleurs sensibles comprises
   * - ``cleland_earle``
     - ``P`` et ``R`` corrigés par les nombres de Plank, de Stefan et de Biot. Plaque, cylindre, sphère, brique
   * - ``cleland_earle_1984``
     - Plaque de Cleland et Earle, divisée par ``E``
   * - ``hung_thompson``
     - Plaque de Hung et Thompson, divisée par ``E``
   * - ``pham``
     - Pham 1986 : pré-refroidissement puis congélation, divisé par ``E``. C'est le défaut

``E`` est le rapport de la durée de la plaque à celle de la forme réelle. ``E_method`` le calcule de deux façons :
``cleland_1987`` (défaut) ou ``hossain``.

Premier calcul : des steaks hachés en tunnel
--------------------------------------------

.. code-block:: python

    from ThermodynamicCycles.Refrigeration.FoodFreezingTime import Object as Congelation

    # Smith (2011), exemple 11.4 : steaks hachés de 20 mm, 5 t en 16 h
    steak = Congelation()
    steak.shape, steak.method = "plaque", "levy"
    steak.D = 0.02                                   # épaisseur, m
    steak.T_initial, steak.T_freeze, steak.T_center = 18, -2, -15
    steak.T_medium, steak.h = -32, 200               # air à -32 °C
    steak.rho_s, steak.k_s = 950, 1.1                # produit congelé
    steak.L_f, steak.c_l, steak.c_s = 200e3, 2700, 1500
    steak.m_dot_product = 5000 / 16 / 3600           # kg/s
    steak.calculate()
    print(f"Durée : {steak.t_freeze:.0f} s, soit {steak.t_freeze / 60:.1f} min")
    print(f"P = {steak.P}, R = {steak.R}, Bi = {steak.Bi:.2f}")
    print(f"Chaleur retirée : {steak.q_removed / 1e3:.1f} kJ/kg")
    print(f"Puissance à évacuer : {steak.Q_removed / 1e3:.2f} kW")
    print(f"Masse dans le congélateur : {steak.holdup:.1f} kg")

Sortie réelle :

.. code-block:: text

   Durée : 959 s, soit 16.0 min
   P = 0.5, R = 0.125, Bi = 3.64
   Chaleur retirée : 273.5 kJ/kg
   Puissance à évacuer : 23.74 kW
   Masse dans le congélateur : 83.2 kg

Le livre publie 959 s et 23,7 kW. ``Bi`` est ici ``h D / k_s``, sur l'épaisseur entière.

Choisir la méthode
------------------

Les sept méthodes sur la même tranche :

.. code-block:: python

    # Sun (2012), exemple 6.5 : tranche de viande de 8 mm
    for methode in ("plank", "nagaoka", "levy", "cleland_earle", "cleland_earle_1984", "hung_thompson", "pham"):
        tranche = Congelation()
        tranche.method = methode
        tranche.D = 0.008
        tranche.T_initial, tranche.T_freeze, tranche.T_center = 15, -3, -10
        tranche.T_medium, tranche.h = -30, 100
        tranche.rho_s, tranche.k_s = 950, 1.0
        tranche.L_f, tranche.c_l, tranche.c_s = 216e3, 2800, 1650
        tranche.calculate()
        print(f"{methode} : {tranche.t_freeze:.1f} s")

Sortie réelle :

.. code-block:: text

   plank : 364.8 s
   nagaoka : 525.8 s
   levy : 537.0 s
   cleland_earle : 463.7 s
   cleland_earle_1984 : 475.2 s
   hung_thompson : 539.1 s
   pham : 464.2 s

Le livre publie 537 s (Levy), 475 s (Cleland et Earle) et 464 s (Pham). ``plank`` ne compte que la chaleur latente : il
donne la durée la plus courte, ne dimensionnez pas avec lui un produit qui entre chaud. Entre les six autres, l'écart
atteint 16 % : c'est la précision à attendre d'une durée de congélation.

Brique et fût : les formes à plusieurs dimensions
-------------------------------------------------

Donnez les dimensions dans l'ordre croissant. ``dH_vol`` remplace le calcul de l'écart d'enthalpie quand vous le lisez
dans des tables ; ``L_f`` reste alors vide.

.. code-block:: python

    # ASHRAE Refrigeration 2018, exemple 3 : brique de bœuf de 40 x 120 x 160 mm
    boeuf = Congelation()
    boeuf.shape, boeuf.method = "brique", "cleland_earle"
    boeuf.D, boeuf.D2, boeuf.D3 = 0.04, 0.12, 0.16
    boeuf.T_initial, boeuf.T_freeze, boeuf.T_center = 10, -1.7, -10
    boeuf.T_medium, boeuf.h = -30, 40
    boeuf.rho_s, boeuf.rho_l = 1018, 1075
    boeuf.c_l, boeuf.c_s, boeuf.k_s = 3520, 2110, 1.66
    boeuf.dH_vol = 1075 * 274.2e3 - 1018 * 83.4e3     # écart d'enthalpie lu dans les tables, J/m³
    boeuf.calculate()
    print(f"Bœuf : Bi = {boeuf.Bi:.3f}, Pk = {boeuf.Pk:.3f}, Ste = {boeuf.Ste:.3f}")
    print(f"Bœuf : P = {boeuf.P:.3f}, R = {boeuf.R:.3f}, durée {boeuf.t_freeze:.0f} s")

    # ASHRAE Refrigeration 2018, exemple 4 : fût de jus d'orange, diamètre 0,30 m, hauteur 0,45 m
    fut = Congelation()
    fut.shape, fut.method = "cylindre_fini", "hung_thompson"
    fut.D, fut.D2 = 0.30, 0.45
    fut.T_initial, fut.T_freeze, fut.T_center = 5, -0.4, -18
    fut.T_medium, fut.h = -35, 30
    fut.rho_s, fut.rho_l = 970, 1038
    fut.c_l, fut.c_s, fut.k_s = 3890, 1760, 2.19
    fut.dH_vol = 1038 * 381.5e3 - 970 * 40.8e3
    fut.calculate()
    print(f"Fût : P = {fut.P:.3f}, R = {fut.R:.3f}, E = {fut.E:.3f}")
    print(f"Fût : plaque {fut.t_slab:.0f} s, fût {fut.t_freeze:.0f} s, soit {fut.t_freeze / 3600:.1f} h")

Sortie réelle :

.. code-block:: text

   Bœuf : Bi = 0.964, Pk = 0.211, Ste = 0.290
   Bœuf : P = 0.467, R = 0.248, durée 5239 s
   Fût : P = 0.617, R = 0.165, E = 2.193
   Fût : plaque 135497 s, fût 61794 s, soit 17.2 h

Publié : 5 250 s pour le bœuf, 135 000 s puis 61 600 s pour le fût. ``t_slab`` est la durée de la plaque de même
épaisseur ; elle n'est rendue que par les trois méthodes qui divisent par ``E``.

Compter l'emballage
-------------------

``x_pack`` et ``k_pack`` ajoutent la résistance de l'emballage : ``1/U = 1/h + x/k``.

.. code-block:: python

    # Smith (2011), exemples 11.2 et 11.3 : filet de poisson de 20 mm, nu puis sous 1 mm de carton
    poisson = Congelation()
    poisson.method = "plank"
    poisson.D, poisson.T_freeze, poisson.T_medium, poisson.h = 0.02, -2, -30, 80
    poisson.rho_s, poisson.L_f, poisson.k_s = 880, 280e3, 1.5
    poisson.calculate()
    print(f"Nu : {poisson.t_freeze:.0f} s")
    poisson.x_pack, poisson.k_pack = 1e-3, 0.07
    poisson.calculate()
    print(f"Sous carton : {poisson.t_freeze:.0f} s")

Sortie réelle :

.. code-block:: text

   Nu : 1393 s
   Sous carton : 2650 s

Un millimètre de carton double presque la durée. Le livre publie 1 393 s et 2 653 s.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 26 14 16 44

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
   * - ``T_initial``
     - °C
     - vide
     - Température d'entrée du produit ; sans effet pour ``plank``
   * - ``T_freeze``
     - °C
     - vide
     - Début de congélation
   * - ``T_center``
     - °C
     - vide
     - Température finale au centre ; sans effet pour ``plank``
   * - ``T_medium``
     - °C
     - vide
     - Température du milieu ; sans effet si un courant est relié à ``Medium_Inlet``
   * - ``h``
     - W/m²/K
     - vide
     - Coefficient d'échange en surface
   * - ``x_pack``, ``k_pack``
     - m, W/m/K
     - vide
     - Emballage ; vide = produit nu
   * - ``rho_s``, ``rho_l``
     - kg/m³
     - vide
     - Masse volumique congelé, puis avant congélation (vide = celle du congelé)
   * - ``L_f``
     - J/kg
     - vide
     - Chaleur latente de congélation
   * - ``c_l``, ``c_s``
     - J/kg/K
     - vide
     - Chaleur massique avant congélation, puis congelé
   * - ``k_s``
     - W/m/K
     - vide
     - Conductivité du produit congelé
   * - ``dH_vol``
     - J/m³
     - vide
     - Écart d'enthalpie de la méthode ; vide = calculé. Refusé avec ``plank``, ``nagaoka``, ``levy``, ``pham``
   * - ``m_dot_product``
     - kg/s
     - vide
     - Débit de produit ; vide = ni puissance ni masse en cours
   * - ``method``
     - –
     - ``pham``
     - Voir le tableau des méthodes
   * - ``E_method``
     - –
     - ``cleland_1987``
     - ``cleland_1987`` ou ``hossain``

Résultats : ``t_freeze`` (s), ``t_slab`` (s), ``E``, ``Bi``, ``Ste``, ``Pk``, ``P``, ``R``, ``q_removed`` (J/kg),
``Q_removed`` (W), ``holdup`` (kg), ``T_medium_out`` (°C).

Variante : un gros bloc, par quatre calculs.

.. code-block:: python

    # Sun (2012), exemples 6.1, 6.2 et 6.4 : brique de bœuf de 0,25 x 0,6 x 1 m
    def bloc(**choix):
        b = Congelation()
        b.shape = "brique"
        b.D, b.D2, b.D3 = 0.25, 0.6, 1.0
        b.T_initial, b.T_freeze, b.T_center = 5, -1.75, -10
        b.T_medium, b.h = -30, 30
        b.rho_s, b.L_f, b.k_s = 1050, 333220 * 0.745, 1.108
        b.c_l, b.c_s = 3520, 2050
        for nom, valeur in choix.items():
            setattr(b, nom, valeur)
        b.calculate()
        return b

    for methode in ("plank", "nagaoka", "levy"):
        b = bloc(method=methode)
        print(f"{methode} : {b.t_freeze / 3600:.2f} h, P = {b.P:.3f}, R = {b.R:.4f}")
    b = bloc(method="pham", E_method="hossain", T_center=-15, c_s=2500)
    print(f"pham, hossain, -15 °C : plaque {b.t_slab / 3600:.2f} h, E = {b.E:.3f}, brique {b.t_freeze / 3600:.1f} h")
    b = bloc(method="pham", E_method="cleland_1987", T_center=-15, c_s=2500)
    print(f"pham, cleland_1987, -15 °C : E = {b.E:.3f}, brique {b.t_freeze / 3600:.1f} h")
    try:
        bloc(method="pham", E_method="hossain", T_center=-15, c_s=3520)
    except ValueError as refus:
        print(refus)

Sortie réelle :

.. code-block:: text

   plank : 18.65 h, P = 0.300, R = 0.0847
   nagaoka : 22.57 h, P = 0.300, R = 0.0847
   levy : 22.88 h, P = 0.300, R = 0.0847
   pham, hossain, -15 °C : plaque 40.06 h, E = 1.183, brique 33.9 h
   pham, cleland_1987, -15 °C : E = 1.101, brique 36.4 h
   pham : Ste = 0.401 hors du domaine publié (0.11 à 0.36)

Les deux dernières lignes de calcul diffèrent de 7 % par le seul choix de ``E``. La dernière ligne est un refus : hors du
domaine d'une corrélation, la classe ne rend rien. Les écarts de ce cas avec le livre sont détaillés plus bas.

Limites
-------

- **Domaine de chaque corrélation contrôlé** (Biot, Stefan, Plank, dimensions) : au-delà, refus nommé et résultats vidés.
- **Propriétés à fournir** : la classe ne les calcule pas depuis la composition du produit.
- **Milieu à température constante**, celle d'entrée du courant relié, sur toute la durée.
- **Ni décongélation, ni perte de masse.**
- ``plank``, ``nagaoka`` et ``levy`` : plaque, cylindre, sphère et brique seulement. ``cleland_earle`` : les mêmes formes.
- La correction de température finale (``cleland_earle``, ``cleland_earle_1984``, ``hung_thompson``) est empirique : elle
  porte ``1,65 Ste / k_s`` avec *k*\ :sub:`s` en W/m/K, comme l'écrivent les deux sources.

Dans PyqtSimulator et sur le site
---------------------------------

Nœud « Congélation d'un aliment (durée) » (832). Une entrée facultative à gauche (``Medium_Inlet``, le milieu froid) et une
sortie à droite (``Medium_Outlet``, le milieu réchauffé de la puissance évacuée). Le nœud s'ouvre sur les steaks hachés
de l'exemple 11.4 de Smith.

Scène « Froid - refroidissement et congelation des aliments (ASHRAE 2018, Sun 2012) », dans
**Exemples > 2 - Froid et pompes à chaleur > Aliments, chambres froides et stockage**. Quatre nœuds 832 : « Bœuf en
brique », « Fût de jus d'orange », « Viande en tranches de 8 mm » et « Steaks hachés, 5 t en 16 h ». Le dernier reçoit
l'air du tunnel à −32 °C (5 kg/s) ; sa sortie va au puits « Air rendu à l'évaporateur » et à un capteur de
température.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 52 16 16 16

   * - Cas
     - Publié
     - Calculé
     - Écart
   * - ASHRAE 2018, ch. 20, exemple 3, p. 20.13 (``cleland_earle``) : ``P`` ; ``R``
     - 0,468 ; 0,248
     - 0,467 ; 0,248
     - arrondi
   * - Même exemple : durée
     - 5 250 s
     - 5 239 s
     - −0,2 %
   * - ASHRAE 2018, ch. 20, exemple 4, p. 20.14 (``hung_thompson``) : ``E``
     - 2,193
     - 2,193
     - nul
   * - Même exemple : durée
     - 61 600 s
     - 61 794 s
     - +0,3 %
   * - Sun 2012, exemple 6.1, p. 135 et 136 (``plank``, brique)
     - 18,7 h
     - 18,65 h
     - arrondi
   * - Sun 2012, exemple 6.2, même brique : ``nagaoka``
     - 22,41 h
     - 22,57 h
     - +0,7 %
   * - Sun 2012, exemple 6.2 : ``levy``
     - 22,41 h
     - 22,88 h
     - **+2,1 %**
   * - Sun 2012, exemple 6.3 (``cleland_earle_1984``, agneau 25 mm)
     - 2,289 h
     - 2,290 h
     - arrondi
   * - Sun 2012, exemple 6.4, p. 139 et 140 (``pham``) : plaque
     - 41,37 h
     - 40,06 h
     - **−3,2 %**
   * - Même exemple : ``E`` (``hossain``) ; brique
     - 1,494 ; 27,7 h
     - 1,183 ; 33,9 h
     - **source fautive**
   * - Sun 2012, exemple 6.5, p. 140 et 141 : ``levy`` ; ``cleland_earle_1984`` ; ``pham``
     - 537 ; 475 ; 464 s
     - 537,0 ; 475,2 ; 464,2 s
     - nul
   * - Smith 2011, exemple 11.2, p. 288
     - 1 393 s
     - 1 393 s
     - nul
   * - Smith 2011, exemple 11.3 (carton de 1 mm)
     - 2 653 s
     - 2 650 s
     - −0,1 %
   * - Smith 2011, exemple 11.4, p. 289 et 290 (``levy``) : durée ; puissance
     - 959 s ; 23,7 kW
     - 959,0 s ; 23,74 kW
     - nul
   * - Fellows 2000, problème 21.1, p. 424 et 425 : cube de 5 cm
     - 2 648 s
     - 2 648 s
     - nul
   * - Même problème : bloc de 10 cm sous carton
     - 26 700 s
     - 26 845 s
     - +0,5 %
   * - Même problème : cube de 2,5 cm
     - 1 226 s
     - 1 238 s
     - +1,0 %
   * - Wilhelm 2004, exemple 8.5, p. 203 et 204 : galette de 1 cm
     - 1 429 s
     - 1 430 s
     - arrondi
   * - Lewis 1996, p. 312 : filet de 2,5 cm
     - 6 045 s
     - 6 108 s
     - +1,0 %

- **ASHRAE**, *Handbook, Refrigeration*, édition SI, 2018, ch. 20, éq. 27 à 65, table 5, exemples 3 et 4, p. 20.7 à 20.14.
- **D.-W. Sun** (dir.), *Handbook of Frozen Food Processing and Packaging*, 2e éd., CRC Press, 2012, ch. 6, exemples 6.1 à
  6.5, p. 131 à 141.
- **P. G. Smith**, *Introduction to Food Process Engineering*, 2e éd., Springer, 2011, ch. 11, exemples 11.2 à 11.4,
  p. 288 à 290.
- **P. J. Fellows**, *Food Processing Technology: Principles and Practice*, 2e éd., Woodhead / CRC Press, 2000, ch. 21,
  problème 21.1, p. 424 et 425.
- **L. R. Wilhelm, D. A. Suter, G. H. Brusewitz**, *Food & Process Engineering Technology*, ASAE, 2004, ch. 8,
  exemple 8.5, p. 203 et 204.
- **M. J. Lewis**, *Physical Properties of Foods and Food Processing Systems*, Woodhead Publishing, 1996, ch. 10,
  p. 311 et 312.
- Sun 6.1 : le livre lit ``P`` = 0,3 et ``R`` = 0,085 sur un abaque ; la classe calcule 0,3 et 0,0847.
- Lewis : écart dû aux arrondis du livre.
- Tests : ``test/Reference/test_vb142_food_freezing.py``.

.. warning::

   Quatre fautes relevées dans les sources :

   - **Sun, exemple 6.2** : le ``ΔH'`` imprimé, 297,59 kJ/kg, ne vaut ni 1,04 ni 1,054 fois les 288,9 kJ/kg de la
     formule. D'où +2,1 % avec ``levy``.
   - **Sun, exemple 6.4, plaque** : le livre calcule avec 3 520 J/kg/K pour le produit congelé, son énoncé donne 2 500.
     Avec 3 520, les 41,37 h sont retrouvées, mais le nombre de Stefan sort du domaine de la méthode : la classe refuse.
   - **Sun, exemple 6.4, E** : l'expression numérique que le livre imprime vaut 1,183, pas 1,494. La brique demande
     33,9 h, pas 27,7 h.
   - **Smith, exemple 11.3** : l'énoncé imprime 0,7 W/m/K pour le carton, le calcul du livre prend 0,07. 0,07 est
     retenu ici.

Voir aussi
----------

- :doc:`refroidissement_aliments` : refroidissement sans congélation ;
- :doc:`chambre_froide` : bilan de la chambre de stockage ;
- :doc:`givrage` : givre sur l'évaporateur du tunnel ;
- :doc:`refrigeration` : cycle de la machine frigorifique.
