.. _edged_bend_air:

Coude aéraulique — EdgedBend
============================

.. figure:: ../images/schema_edgedbend_air.svg
   :alt: Schéma du coude aéraulique : Source, EdgedBend, Sink, angle_deg et modèle
   :align: center
   :width: 100%

   Forme, ports et raccordement ; paramètres sous leur nom de code, avec leur valeur par défaut.

À quoi ça sert
--------------

Chiffrer la perte de charge singulière d'un **coude de gaine** : on donne la
section, l'angle de déviation et le débit d'air ; le modèle rend
:math:`\Delta P = \xi \cdot \rho u^2 / 2`. Deux sources pour le coefficient ``xi`` :

- ``model = 'idelchik_6_7'`` (**défaut** depuis le 09/12/2026) : le Diagramme
  6.7 d'Idel'chik complet, ζ = C₁·A·ζ_loc, A et ζ_loc lus dans les tables. Il ne
  connaît **que l'angle** : ni rayon de cintrage, ni gorges.
- ``model = 'idelchik'`` : l'ancien calcul, la seule forme approchée
  :math:`\xi = 0{,}95 \sin^2(\theta/2) + 2{,}05 \sin^4(\theta/2)`, sans le
  facteur A : −17 % à 90°. Conservé pour rejouer une étude antérieure.
- ``model = 'ashrae'`` : le coefficient est lu dans le catalogue de singularités
  ASHRAE (Handbook-Fundamentals 2001, ch. 34), par le **code de construction** du
  coude (``'CD3-1'`` embouti, ``'CD3-9'`` à gorges, ``'CR3-1'`` rectangulaire…).

L'écart entre les deux est de premier ordre (facteur 9 sur l'exemple ci-dessous) :
pour un coude réel de catalogue, préférez ``'ashrae'``.

.. warning::

   Ce coude prend l'angle en **degrés** (``angle_deg``). Son homologue
   hydraulique ``Hydraulic.EdgedBend`` le prend en **radians** (``delta``).
   Confondre les deux ne lève aucune erreur.

Exemple minimal
---------------

Coude à 90° sur une gaine Ø 250 mm, 1000 m³/h d'air à 20 °C. Le composant amont
est une ``Source`` d'air (ports fluide ``FluidPort``, voir :doc:`../ports_connexions`).

.. code-block:: python

    from ThermodynamicCycles.Aeraulic import EdgedBend
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Sink import Sink
    from ThermodynamicCycles.Connect import Fluid_connect

    SOURCE = Source.Object()
    SOURCE.fluid = "air"
    SOURCE.Ti_degC = 20           # °C
    SOURCE.Pi_bar = 1.01325       # bar
    SOURCE.F_m3h = 1000           # débit volumique [m³/h]
    SOURCE.calculate()

    COUDE = EdgedBend()           # le paquet Aeraulic exporte la classe elle-même
    COUDE.d_hyd = 0.250           # diamètre de la gaine [m]
    COUDE.angle_deg = 90          # angle de déviation [degrés]

    Fluid_connect(COUDE.Inlet, SOURCE.Outlet)
    COUDE.calculate()
    SINK = Sink.Object()
    Fluid_connect(SINK.Inlet, COUDE.Outlet)
    SINK.calculate()

    print("xi =", round(COUDE.xi(), 4))
    print(COUDE.df)

Sortie réelle :

.. code-block:: text

   xi = 1.188
                                  EdgedBend
   Timestamp     2026-09-28 12:43:06.665712
   section (m2)                    0.049087
   rho (kg/m3)                     1.204575
   Qv (m3/s)                       0.277778
   u (m/s)                         5.658842
   delta_P (Pa)                   22.912662
   P_in_Pa                         101325.0
   P_out_Pa                   101302.087338

Ce qu'on personnalise
---------------------

.. list-table::
   :header-rows: 1

   * - Paramètre
     - Effet
     - Valeur / plage
   * - ``d_hyd`` (ou ``a``, ``b``)
     - Section : fixe la vitesse ``u``, donc ``delta_P`` en :math:`u^2`
     - m ; ``a × b`` pour une gaine rectangulaire
   * - ``angle_deg``
     - Angle de déviation, seule entrée du modèle Idel'chik : l'angle dont
       tourne l'air, entre le prolongement de l'axe d'entrée et l'axe de
       sortie — pas l'angle intérieur (schéma : :ref:`angle_deviation_coude`)
     - degrés, défaut ``90.0``
   * - ``model``
     - Source du coefficient
     - ``'idelchik_6_7'`` (défaut), ``'idelchik'`` (ancien calcul) ou ``'ashrae'``
   * - ``ashrae_code``
     - Type de coude du catalogue ASHRAE (mode ``'ashrae'`` seulement)
     - ``'CD3-1'``, ``'CD3-9'``, ``'CD3-17'``, ``'CR3-1'``…

Variante : le même coude décrit comme un coude embouti ASHRAE ``CD3-1``.

.. code-block:: python

    from ThermodynamicCycles.Aeraulic import EdgedBend
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Sink import Sink
    from ThermodynamicCycles.Connect import Fluid_connect

    SOURCE = Source.Object()
    SOURCE.fluid = "air"
    SOURCE.Ti_degC = 20           # °C
    SOURCE.Pi_bar = 1.01325       # bar
    SOURCE.F_m3h = 1000           # débit volumique [m³/h]
    SOURCE.calculate()

    COUDE = EdgedBend()           # le paquet Aeraulic exporte la classe elle-même
    COUDE.d_hyd = 0.250           # diamètre de la gaine [m]
    COUDE.angle_deg = 90
    # variante : coude embouti du catalogue ASHRAE (r/D = 1,5)
    COUDE.model = "ashrae"
    COUDE.ashrae_code = "CD3-1"

    Fluid_connect(COUDE.Inlet, SOURCE.Outlet)
    COUDE.calculate()
    SINK = Sink.Object()
    Fluid_connect(SINK.Inlet, COUDE.Outlet)
    SINK.calculate()

    print("xi =", round(COUDE.xi(), 4))
    print(COUDE.df.to_string())   # tableau complet, citation comprise

Sortie réelle :

.. code-block:: text

   xi = 0.11
                                                                          EdgedBend
   Timestamp                                             2026-09-28 12:43:17.238009
   section (m2)                                                            0.049087
   rho (kg/m3)                                                             1.204575
   Qv (m3/s)                                                               0.277778
   u (m/s)                                                                 5.658842
   delta_P (Pa)                                                            2.121543
   P_in_Pa                                                                 101325.0
   P_out_Pa                                                           101322.878457
   Co (-)                                                                      0.11
   ASHRAE fitting                                                             CD3-1
   citation        ASHRAE Handbook-Fundamentals (2001), ch.34, table CD3-1, p.34.29

À débit et section identiques, le coefficient tombe de 1,188 (coude vif,
Idel'chik) à 0,11 (``CD3-1`` embouti au diamètre de 250 mm) : la perte de charge
passe de 22,91 Pa à 2,12 Pa.

Éprouver le modèle
------------------

Un ``model`` inconnu n'est pas remplacé en silence par le défaut : il est refusé.

.. code-block:: python

    from ThermodynamicCycles.Aeraulic import EdgedBend

    COUDE = EdgedBend()
    COUDE.d_hyd = 0.250
    COUDE.model = "ashrea"        # faute de frappe
    try:
        COUDE.xi()
    except ValueError as e:
        print("refusé :", e)

Sortie réelle :

.. code-block:: text

   refusé : model='ashrea' inconnu : attendu 'idelchik_6_7' (defaut), 'idelchik' ou 'ashrae'. Pas de repli silencieux sur le defaut -- une faute de frappe rendrait un resultat plausible et non demande.

.. _validation_coude_aeraulique:

Validation chiffrée : Idel'chik, Diagramme 6.7
----------------------------------------------

**Résultat.** Le défaut ``'idelchik_6_7'`` retrouve la table exactement, de 20°
à 180°. L'ancien calcul ``'idelchik'`` sous-estime : −17 % à 90°, −42 % à 45°.

**Source** (relue le 08/12/2026) : I. E. Idel'chik, *Handbook of Hydraulic
Resistance*, 4ᵉ éd., Begell House, 2008, **Diagramme 6.7, p. 433** : coude à
angle vif, ζ = C₁·A·ζ_loc, A et ζ_loc imprimés en table.

.. code-block:: python

    from ThermodynamicCycles.Aeraulic import EdgedBend

    # Idel'chik 2008, Diagramme 6.7 p. 433 : coude vif, zeta = C1 . A . zeta_loc (C1 = 1, gaine ronde)
    PUBLIE = {20: (2.50, 0.05), 45: (1.87, 0.17), 60: (1.50, 0.37), 90: (1.20, 0.99), 180: (1.20, 3.00)}

    print(" angle   publié A·zeta_loc   'idelchik' (ancien)   'idelchik_6_7' (défaut)")
    for angle, (A, zloc) in PUBLIE.items():
        pub = A * zloc
        xi = {}
        for model in ("idelchik", "idelchik_6_7"):
            c = EdgedBend()
            c.d_hyd = 0.250
            c.angle_deg = angle
            c.model = model
            xi[model] = c.xi()
        print(f"  {angle:3d}°   {A:.2f} × {zloc:.2f} = {pub:.3f}"
              f"     {xi['idelchik']:.3f} ({100 * (xi['idelchik'] / pub - 1):+5.1f} %)"
              f"      {xi['idelchik_6_7']:.3f} ({100 * (xi['idelchik_6_7'] / pub - 1):+5.1f} %)")

Sortie réelle :

.. code-block:: text

     angle   publié A·zeta_loc   'idelchik' (ancien)   'idelchik_6_7' (défaut)
       20°   2.50 × 0.05 = 0.125     0.031 (-75.6 %)      0.125 ( +0.0 %)
       45°   1.87 × 0.17 = 0.318     0.183 (-42.4 %)      0.318 ( +0.0 %)
       60°   1.50 × 0.37 = 0.555     0.366 (-34.1 %)      0.555 ( +0.0 %)
       90°   1.20 × 0.99 = 1.188     0.988 (-16.9 %)      1.188 ( +0.0 %)
      180°   1.20 × 3.00 = 3.600     3.000 (-16.7 %)      3.600 ( +0.0 %)

**Pourquoi.** L'ancien calcul ne donne que ζ_loc, par sa forme approchée, sans
le facteur A (1,20 dès 90°, 1,87 à 45°). Le défaut lit A et ζ_loc dans les
tables de la p. 433 (bibliothèque c414e3ef, 09/12/2026).

**Consigne.** Coude vif de gaine : garder le défaut. Coude de catalogue
(embouti, à gorges) : ``model = 'ashrae'``.

Pour aller plus loin
--------------------

- :doc:`perte_pression_lineaire` — la gaine droite, même raccordement.
- Sources : Idel'chik, *Handbook of Hydraulic Resistance*, 4e éd. (2008) ;
  ASHRAE Handbook-Fundamentals 2001 (SI), ch. 34.

.. admonition:: Validation : Idel'chik 2008, Diagramme 6.7 p. 433, relu
   :class: validation

   **Source** : Idel'chik, *Handbook of Hydraulic Resistance*, 4ᵉ éd., 2008.
   **Montage** : gaine Ø 250 mm, ξ comparé à A·ζ_loc imprimé.

   .. list-table::
      :header-rows: 1

      * - Cas
        - Publié
        - Modèle
        - Écart
      * - 90°, ``'idelchik'`` (ancien calcul)
        - 1,188
        - 0,988
        - −16,9 %
      * - 90°, ``'idelchik_6_7'`` (défaut)
        - 1,188
        - 1,188
        - 0
      * - 45°, ``'idelchik_6_7'``
        - 0,318
        - 0,318
        - 0

   **Conclusion.** Le défaut ``'idelchik_6_7'`` est validé de 20° à 180° ; l'ancien calcul ``'idelchik'`` omet A
   (détail : :ref:`validation_coude_aeraulique`). Les coefficients ASHRAE sont
   vérifiés par ``test/ThermodynamicCycles/Aeraulic/test_ashrae_elbows.py``
   (ASHRAE Fundamentals 2001 ch. 34 p. 34.29-34.31).
