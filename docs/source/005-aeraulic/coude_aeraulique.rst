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
:math:`\Delta P = \xi \cdot \rho u^2 / 2`. Trois réglages pour le coefficient ``xi`` :

- ``model = 'idelchik_6_7'`` (**défaut** depuis le 09/12/2026) : le Diagramme
  6.7 d'Idel'chik complet, ζ = C₁·A·ζ_loc, A et ζ_loc lus dans les tables. Il
  connaît l'angle et, si on le donne, le rapport de forme (:ref:`gaine
  rectangulaire <coude_gaine_rectangulaire>`) : ni rayon de cintrage, ni gorges.
- ``model = 'idelchik'`` : l'ancien calcul, la seule forme approchée
  :math:`\xi = 0{,}95 \sin^2(\theta/2) + 2{,}05 \sin^4(\theta/2)`, sans le
  facteur A : −17 % à 90°. Conservé pour rejouer une étude antérieure.
- ``model = 'ashrae'`` : le coefficient est lu dans le catalogue de singularités
  ASHRAE (Handbook-Fundamentals 2001, ch. 34), par le **code de construction** du
  coude (``'CD3-1'`` embouti, ``'CD3-9'`` à gorges, ``'CR3-1'`` rectangulaire…).

L'écart entre Idel'chik et ASHRAE est de premier ordre (facteur 11 sur l'exemple ci-dessous) :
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
     - Angle de déviation : l'angle dont
       tourne l'air, entre le prolongement de l'axe d'entrée et l'axe de
       sortie — pas l'angle intérieur (schéma : :ref:`angle_deviation_coude`)
     - degrés, défaut ``90.0``
   * - ``model``
     - Source du coefficient
     - ``'idelchik_6_7'`` (défaut), ``'idelchik'`` (ancien calcul) ou ``'ashrae'``
   * - ``ashrae_code``
     - Type de coude du catalogue ASHRAE (mode ``'ashrae'`` seulement)
     - ``'CD3-1'``, ``'CD3-9'``, ``'CD3-17'``, ``'CR3-1'``…
   * - ``a0_over_b0``
     - Rapport de forme d'une gaine rectangulaire, modèle ``'idelchik_6_7'`` :
       ``b0`` est le côté **dans le plan où la gaine tourne**
     - 0,25 à 8 ; vide = gaine ronde ou carrée
   * - ``aspect_ratio``, ``r_over_W``
     - La même chose pour les codes ASHRAE ``CR3`` : H/W (W dans le plan du
       virage), et rayon à l'axe sur W
     - refusé s'il manque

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

.. _coude_gaine_rectangulaire:

Gaine rectangulaire : dans quel sens tourne-t-elle ?
----------------------------------------------------

Une gaine plate perd moins si elle tourne dans sa petite largeur. 3 000 m³/h dans une gaine de 600 × 200 mm, coude à 90° :

.. code-block:: python

    from ThermodynamicCycles.Aeraulic import EdgedBend
    from ThermodynamicCycles.Connect import Fluid_connect
    from ThermodynamicCycles.Source import Source

    def coude(**reglages):
        air = Source.Object()
        air.fluid, air.Ti_degC, air.Pi_bar, air.F_m3h = "air", 20, 1.01325, 3000
        air.calculate()
        c = EdgedBend()
        c.a, c.b = 0.60, 0.20                     # gaine 600 × 200 mm
        for nom, valeur in reglages.items():
            setattr(c, nom, valeur)
        Fluid_connect(c.Inlet, air.Outlet)
        c.calculate()
        return c

    embouti = dict(model="ashrae", ashrae_code="CR3-1")
    CAS = {
        "vif, rapport de forme oublié":       {},
        "vif, tourne dans la largeur 200 mm": dict(a0_over_b0=600 / 200),
        "vif, tourne dans la largeur 600 mm": dict(a0_over_b0=200 / 600),
        "arrondi r/W = 1, largeur 200 mm":    dict(embouti, r_over_W=1.0, aspect_ratio=600 / 200),
        "arrondi r/W = 1, largeur 600 mm":    dict(embouti, r_over_W=1.0, aspect_ratio=200 / 600),
    }
    for nom, reglages in CAS.items():
        c = coude(**reglages)
        print(f"{nom:36} xi = {c.xi():.3f}   {c.delta_P:5.1f} Pa   à {c.u:.2f} m/s")
    try:
        coude(a0_over_b0=10)
    except ValueError as erreur:
        print("rapport de 10 refusé :", erreur)

Sortie réelle :

.. code-block:: text

    vif, rapport de forme oublié         xi = 1.188    34.5 Pa   à 6.94 m/s
    vif, tourne dans la largeur 200 mm   xi = 0.986    28.6 Pa   à 6.94 m/s
    vif, tourne dans la largeur 600 mm   xi = 1.295    37.6 Pa   à 6.94 m/s
    arrondi r/W = 1, largeur 200 mm      xi = 0.180     5.2 Pa   à 6.94 m/s
    arrondi r/W = 1, largeur 600 mm      xi = 0.263     7.6 Pa   à 6.94 m/s
    rapport de 10 refusé : hors de la table : 10.0

* **Piège :** ``a`` **et** ``b`` **ne fixent que la section.** Ils ne disent pas dans quel sens la gaine tourne. Sans
  ``a0_over_b0``, le coefficient reste celui d'une gaine carrée : ici 21 % de trop ou 8 % de moins, sans message.
* **Le sens du virage compte** : 28,6 ou 37,6 Pa pour la même gaine.
* **Arrondir le coude compte bien plus** : 5,2 Pa avec un rayon égal à la largeur, au lieu de 28,6.

Contrôle : deux ouvrages, deux tables
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Le modèle par défaut lit Idel'chik. ASHRAE publie sa propre table pour le même coude vif rectangulaire. Chaque case donne le
modèle, puis la valeur imprimée par ASHRAE :

.. code-block:: python

    from ThermodynamicCycles.Aeraulic import EdgedBend

    # ASHRAE Fundamentals 2001 (SI), ch. 34, table CR3-6 p. 34.54 : coude vif rectangulaire, Co selon H/W
    RAPPORTS = (0.25, 1.0, 2.0, 4.0, 8.0)
    CR3_6 = {20: (0.08, 0.07, 0.07, 0.06, 0.05), 45: (0.38, 0.34, 0.31, 0.27, 0.24),
             60: (0.60, 0.55, 0.49, 0.43, 0.38), 90: (1.30, 1.18, 1.07, 0.92, 0.83)}
    print("H/W            " + "   ".join(f"{r:11.2f}" for r in RAPPORTS))
    for angle, publie in CR3_6.items():
        cases = []
        for r, co in zip(RAPPORTS, publie):
            c = EdgedBend()
            c.angle_deg, c.a0_over_b0 = angle, r          # modèle par défaut : Idel'chik, Diagramme 6.7
            cases.append(f"{c.xi():.3f} / {co:.2f}")
        print(f"{angle:3d}°           " + "    ".join(cases))

Sortie réelle :

.. code-block:: text

    H/W                   0.25          1.00          2.00          4.00          8.00
     20°           0.138 / 0.08    0.125 / 0.07    0.113 / 0.07    0.098 / 0.06    0.088 / 0.05
     45°           0.350 / 0.38    0.318 / 0.34    0.286 / 0.31    0.248 / 0.27    0.223 / 0.24
     60°           0.611 / 0.60    0.555 / 0.55    0.499 / 0.49    0.433 / 0.43    0.388 / 0.38
     90°           1.307 / 1.30    1.188 / 1.18    1.069 / 1.07    0.927 / 0.92    0.832 / 0.83

.. admonition:: Validation : coude vif rectangulaire, Idel'chik contre ASHRAE
   :class: validation

   **Source.** *ASHRAE Handbook — Fundamentals*, 2001 (SI), ch. 34, table CR3-6 p. 34.54. Modèle : Idel'chik, *Handbook of
   Hydraulic Resistance*, 4ᵉ éd., 2008, Diagramme 6.7 p. 433. Les deux pages ont été relues.

   **Montage.** Les 66 valeurs de la table : six angles, onze rapports de forme de 0,25 à 8.

   .. list-table::
      :header-rows: 1

      * - Angle
        - Écart du modèle à ASHRAE
      * - 90°
        - −0,1 à +0,7 %
      * - 75°
        - −1,0 à +0,1 %
      * - 60°
        - +0,1 à +2,5 %
      * - 45°
        - −8,5 à −5,8 %
      * - 30°
        - −6,8 à −0,8 %
      * - 20°
        - **+61 à +88 %**

   **Ce que disent les chiffres.** De 30 à 90°, les deux ouvrages s'accordent à 9 % près, quel que soit le rapport de forme.
   À 20°, ils se contredisent : 0,125 contre 0,07 en gaine carrée. La perte y est faible dans les deux cas.

   **Conclusion.** L'effet du rapport de forme est validé de 30 à 90°. À 20°, retenez la valeur la plus forte, celle du modèle.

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
