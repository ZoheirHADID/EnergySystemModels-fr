.. _sechage-diffusion-interne:

Séchage par diffusion interne : durée selon l'épaisseur
=======================================================

Votre produit (bois, viande, pâte) sèche lentement parce que l'eau doit traverser le solide ? Donnez la forme, les
dimensions, la diffusivité et les teneurs. ``ThermodynamicCycles.ProcessDryer.DiffusionDrying`` rend la durée pour une
teneur visée, ou la teneur moyenne et au centre après une durée.

.. math::

   E = \frac{X - X_{eq}}{X_0 - X_{eq}}, \qquad Fo = \frac{D\,t}{(L/2)^2}, \qquad Bi = \frac{h_m\,(L/2)}{D}

- ``E`` : part de l'eau évaporable restante, solution exacte en série de la deuxième loi de Fick ;
- brique et cylindre fini : produit des solutions simples, avec une diffusivité par direction ;
- dimensions **complètes** (épaisseur, diamètre), échange sur les deux faces ; teneurs ``X`` en kg d'eau par kg de solide
  **sec**.

``DryingKinetics`` traite la vitesse constante et la décroissance linéaire (:doc:`sechoirs_dimensionnement`). Prenez
``DiffusionDrying`` quand la durée dépend du carré de l'épaisseur.

Premier calcul : une plaque de bois
-----------------------------------

.. code-block:: python

    from ThermodynamicCycles.ProcessDryer import DiffusionDrying

    # Seader, Henley et Roper (2011), Example 18.13 : plaque de bois de 25,4 mm
    plaque = DiffusionDrying.Object()
    plaque.shape = "plaque"
    plaque.L_1 = 0.0254              # épaisseur COMPLÈTE, m
    plaque.D_1 = 9e-10               # m2/s
    plaque.X_0, plaque.X_eq = 0.45, 0.06
    plaque.X_target = 0.10           # teneur MOYENNE visée
    plaque.calculate()
    print(f"Durée : {plaque.t / 3600:.1f} h, Fourier {plaque.Fo:.3f}, Biot {plaque.Bi}")
    print(f"Teneur moyenne {100 * plaque.X_mean:.1f} %, au centre {100 * plaque.X_center:.1f} %")

Sortie réelle :

.. code-block:: text

   Durée : 41.7 h, Fourier 0.838, Biot inf
   Teneur moyenne 10.0 %, au centre 12.3 %

Le livre publie 41,8 h et un nombre de Fourier de 0,839. ``Biot inf`` : ``h_m`` est vide, la surface est à l'équilibre dès
le départ.

Bois anisotrope : une diffusivité par direction
-----------------------------------------------

.. code-block:: python

    # Seader (2011), Example 3.12 : bois anisotrope
    bois = DiffusionDrying.Object()
    bois.shape = "brique"
    bois.L_1, bois.L_2, bois.L_3 = 0.05, 0.10, 0.20
    bois.D_1, bois.D_2, bois.D_3 = 4e-10, 4e-10, 2e-9      # le fil du bois dans la direction 3
    bois.X_0, bois.X_eq, bois.X_target = 0.20, 0.02, 0.05
    bois.m_solid = 12.0                                    # kg de bois sec
    bois.calculate()
    print(f"5 % en moyenne après {bois.t / 3600:.1f} h, {bois.m_water:.2f} kg d'eau évaporée")
    print(f"Au centre à cet instant : {100 * bois.X_center:.1f} %")
    bois.solve, bois.t_drying = "etat", 136 * 3600
    bois.calculate()
    print(f"Après 136 h : moyenne {100 * bois.X_mean:.2f} %, centre {100 * bois.X_center:.1f} %")

Sortie réelle :

.. code-block:: text

   5 % en moyenne après 135.3 h, 1.80 kg d'eau évaporée
   Au centre à cet instant : 11.9 %
   Après 136 h : moyenne 4.98 %, centre 11.8 %

Le livre publie 136 h et 11,8 % au centre. La masse de 12 kg est une donnée de cette page, pas de l'exemple. La moyenne
est à 5 % quand le centre est encore à 11,8 % : choisissez ``where = "centre"`` si c'est le cœur qui doit être sec.

L'épaisseur compte au carré
---------------------------

.. code-block:: python

    # l'épaisseur
    for mm in (12.7, 25.4, 50.8):
        plaque.L_1 = mm / 1000
        plaque.calculate()
        print(f"{mm:.1f} mm : {plaque.t / 3600:.1f} h")

Sortie réelle :

.. code-block:: text

   12.7 mm : 10.4 h
   25.4 mm : 41.7 h
   50.8 mm : 166.8 h

Doublez l'épaisseur, la durée est multipliée par quatre. Trancher le produit est le premier levier.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 20 14 12 54

   * - Attribut
     - Unité
     - Défaut
     - Rôle
   * - ``shape``
     - —
     - ``plaque``
     - ``plaque``, ``cylindre``, ``sphere``, ``brique`` ou ``cylindre_fini``
   * - ``L_1``
     - m
     - vide
     - Épaisseur ou diamètre, dimension complète
   * - ``L_2``
     - m
     - vide
     - Deuxième dimension de la brique, ou hauteur du cylindre fini
   * - ``L_3``
     - m
     - vide
     - Troisième dimension de la brique
   * - ``D_1``
     - m²/s
     - vide
     - Diffusivité dans la direction 1
   * - ``D_2``, ``D_3``
     - m²/s
     - vide
     - Diffusivité dans les directions 2 et 3 ; vide = celle de la direction 1
   * - ``h_m``
     - m/s
     - vide
     - Coefficient de transfert de masse, rapporté à la teneur du solide ; vide = surface à l'équilibre
   * - ``X_0``, ``X_eq``
     - kg/kg sec
     - vide
     - Teneur en eau initiale et teneur d'équilibre
   * - ``X_target``
     - kg/kg sec
     - vide
     - Teneur visée, lue quand ``solve = "duree"``
   * - ``t_drying``
     - s
     - vide
     - Durée, lue quand ``solve = "etat"``
   * - ``m_solid``
     - kg
     - vide
     - Masse de solide sec ; vide = eau évaporée non calculée
   * - ``solve``
     - —
     - ``duree``
     - ``duree`` : durée pour ``X_target`` ; ``etat`` : teneurs après ``t_drying``
   * - ``where``
     - —
     - ``moyenne``
     - ``X_target`` est une teneur ``moyenne`` ou au ``centre``

Résultats : ``t`` (s), ``X_mean``, ``X_center``, ``E_mean``, ``Fo``, ``Bi``, ``m_water`` (kg) et le tableau ``df``.

Variante : la résistance de l'air comptée
-----------------------------------------

Donnez ``h_m`` quand l'air freine aussi le séchage. Il se rapporte à la teneur du **solide** (m/s) : un coefficient côté
air se convertit d'abord par le coefficient de partage du produit.

.. code-block:: python

    # Dincer et Zamfirescu (2015), Example 5.3 : cylindre, résistance de l'air comptée
    cyl = DiffusionDrying.Object()
    cyl.shape, cyl.where = "cylindre", "centre"
    cyl.L_1, cyl.D_1 = 0.01, 5.2e-9          # diamètre 10 mm
    cyl.h_m = 6.6e-7                         # m/s, rapporté à la teneur du solide
    cyl.X_0, cyl.X_eq, cyl.X_target = 1.0, 0.0, 0.2
    cyl.calculate()
    print(f"Biot {cyl.Bi:.3f}, durée {cyl.t:.0f} s")
    cyl.h_m = None
    cyl.calculate()
    print(f"Surface à l'équilibre : {cyl.t:.0f} s")

Sortie réelle :

.. code-block:: text

   Biot 0.635, durée 7695 s
   Surface à l'équilibre : 1730 s

Avec un Biot de 0,63, négliger l'air divise la durée par plus de quatre : ne laissez ``h_m`` vide que si le séchage est
vraiment limité par le solide.

.. warning::

   Le livre publie 7 363 s, la classe 7 695 s, soit +4,5 %. La source emploie une corrélation de la première racine et de
   la constante ; la classe calcule la racine exacte de la série. L'écart est connu et gardé.

Refus
-----

.. code-block:: python

    plaque.L_1, plaque.solve, plaque.t_drying = 0.0254, "etat", 0.1
    try:
        plaque.calculate()
    except ValueError as e:
        print("refusé :", e)

Sortie réelle :

.. code-block:: text

   refusé : Fo = 5.580011160022321e-07 : au moins 1e-05 (ou 0) avec 200 termes

Une durée trop courte sort du domaine de la série : donnez 0 ou une durée plus longue.

Limites
-------

- **Diffusivité constante et isotherme**, sans retrait du produit.
- **X_eq donné.** La période à vitesse constante doit être finie : c'est ``DryingKinetics`` qui la traite.
- **h_m côté solide**, voir ci-dessus.
- **Nombre de Fourier d'au moins 1e-5** (ou 0) : en dessous, la série de 200 termes est refusée.

Dans PyqtSimulator
------------------

Nœud « Séchage par diffusion interne » (835). Ni entrée ni sortie : c'est un nœud de calcul seul. Il s'ouvre sur la plaque
de bois de l'exemple 18.13.

Scène « Sechage - lit epais et diffusion (Bala 2017, Seader 2011) », dans **Exemples > 7 - Air comprimé et vide** : deux
nœuds 835, « Plaque de bois » (25,4 mm, 45 à 10 %) et « Bois anisotrope » (brique de 5 × 10 × 20 cm, 20 à 5 %), à côté de
trois nœuds 834 (:doc:`sechage_lit_epais`).

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 50 16 16 18

   * - Cas
     - Publié
     - Calculé
     - Écart
   * - Seader 18.13, p. 758 et 759, plaque de bois 25,4 mm, 45 à 10 % : Fourier
     - 0,839
     - 0,838
     - −0,1 %
   * - Seader 18.13 : durée
     - 41,8 h
     - 41,7 h
     - −0,2 %
   * - Seader 3.12, p. 105 et 106, bois anisotrope 5 × 10 × 20 cm, 20 à 5 % : durée
     - 136 h
     - 135,3 h
     - −0,5 %
   * - Seader 3.12 : teneur au centre après 136 h
     - 11,8 %
     - 11,8 %
     - nul
   * - Dincer et Zamfirescu 5.3, p. 205, cylindre de 10 mm, centre : durée
     - 7 363 s
     - 7 695 s
     - +4,5 %, déclaré

Les racines et constantes de la série sont celles de Çengel et Ghajar, table 4-2 (plaque, cylindre, sphère, Biot de 0,1 à
l'infini), retrouvées à 1,3e-4 près.

- **J. D. Seader, E. J. Henley, D. K. Roper**, *Separation Process Principles - Chemical and Biochemical Operations*,
  3e éd., Wiley, 2011, § 3.3, éq. 3-80 à 3-87, p. 103 à 106 (Example 3.12) et § 18.4, p. 758 et 759 (Example 18.13).
- **I. Dincer, C. Zamfirescu**, *Drying Phenomena: Theory and Applications*, Wiley, 2015, ch. 5, Example 5.3, p. 205.
- **Y. A. Çengel, A. J. Ghajar**, *Heat and Mass Transfer: Fundamentals and Applications*, 5e éd. (SI), 2015, ch. 4,
  table 4-2, p. 251.
- Tests : ``test/Reference/test_vb145_diffusion_drying.py``.

Voir aussi
----------

- :doc:`sechage_lit_epais` : grains en couche épaisse traversée par l'air ;
- :doc:`sechoirs_dimensionnement` : ``DryingKinetics``, vitesse constante puis décroissante ;
- :doc:`secheurs` : bilan d'air et de chaleur d'un séchoir.
