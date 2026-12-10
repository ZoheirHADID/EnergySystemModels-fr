.. _movable_flap:

Clapet à volet mobile
=====================

.. figure:: ../images/schema_movableflap.svg
   :alt: Schéma de MovableFlap : forme, ports et connexions
   :align: center
   :width: 100%

   Forme, ports et raccordement de ``MovableFlap`` ; paramètres sous leur
   nom de code, avec leur valeur par défaut.

À quoi ça sert
--------------

``MovableFlap`` donne la perte de charge d'un clapet ou d'un volet mobile
(clapet à battant, volet d'obturation) selon son **angle d'ouverture**, son
type (un volet articulé en haut, deux volets, volet à axe central) et ses
proportions. Les coefficients ζ viennent des tables d'Idel'chik (*Handbook of
Hydraulic Resistance*, 4ᵉ éd., diagramme 4.23, p. 270-272), interpolées
linéairement ; la perte vaut ``ΔP = ζ ρ V² / 2``, avec ``V`` la vitesse dans la
section de diamètre ``d_hyd``.

Exemple : clapet à battant DN200, 100 m³/h d'eau
-------------------------------------------------

.. code-block:: python

    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Connect import Fluid_connect
    from ThermodynamicCycles.Hydraulic import MovableFlap

    SOURCE = Source.Object()
    SOURCE.fluid = "water"
    SOURCE.Ti_degC = 20
    SOURCE.Pi_bar = 3.0
    SOURCE.F_m3h = 100                 # 100 m3/h
    SOURCE.calculate()

    CLAPET = MovableFlap.Object()
    CLAPET.d_hyd = 0.20                # DN200
    CLAPET.flap_type = "single_top_hinged"   # un volet articulé en haut
    CLAPET.alpha_deg = 45.0            # angle d'ouverture du volet
    CLAPET.l_over_b = 1.0              # volet carré (longueur / largeur)
    Fluid_connect(CLAPET.Inlet, SOURCE.Outlet)
    CLAPET.calculate()

    print(f"V = {CLAPET.V:.3f} m/s, zeta = {CLAPET.ksi_loc:.2f}, dP = {CLAPET.delta_P:.0f} Pa")

Sortie réelle :

.. code-block:: text

   V = 0.884 m/s, zeta = 3.00, dP = 1171 Pa

Entrées du modèle
-----------------


* **Ports** : ``Inlet``, ``Outlet`` (voir :doc:`../ports_connexions`).
* **Nœud de l'IHM** : « Clapet à volet mobile ».
* **Exceptions levées par le code** : ``ValueError``.

.. list-table::
   :header-rows: 1
   :widths: 26 26 48

   * - Entrée
     - Défaut
     - Rôle
   * - ``d_hyd``
     - ``0.2``
     - m, diamètre hydraulique de la gaine
   * - ``flap_type``
     - ``'single_top_hinged'``
     - single_top_hinged \| double_top_hinged \| single_center_hinged \| double_top_bottom_hinged
   * - ``alpha_deg``
     - ``45.0``
     - degrés, angle d'ouverture du volet
   * - ``l_over_b``
     - ``1.0``
     - longueur / largeur du volet
   * - ``apply_handbook_corrections``
     - ``False``
     - ``True`` applique les deux facteurs ci-dessous à ζ
   * - ``handbook_roughness_multiplier``
     - ``None``
     - facteur de rugosité sur ζ, ex. 1.2 ; ``None`` = 1,1 si Re > 40 000, sinon 1
   * - ``handbook_aspect_ratio``
     - ``None``
     - rapport a/b d'une section non circulaire ; hors de 0,6 à 1,7, ζ est majoré de 5 %

Lignes du ``df`` de sortie : ``fluid``, ``F_kgs``, ``d_hyd_mm``, ``flap_type``, ``alpha_deg``, ``l_over_b``, ``V_ms``, ``Re``, ``ksi_loc_base``, ``ksi_loc``, ``dP_Pa``, ``dP_mbar``.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 30 46

   * - Grandeur
     - Valeur à saisir
     - Effet sur le résultat
   * - ``alpha_deg``
     - angle d'ouverture du volet (°), **entre 15 et 90°** (domaine du
       tableau)
     - Premier facteur : ζ passe de 11 à 2 entre 15 et 90° pour un volet
       carré articulé en haut.
   * - ``flap_type``
     - ``"single_top_hinged"``, ``"double_top_hinged"``,
       ``"single_center_hinged"`` ou ``"double_top_bottom_hinged"``
     - Change la table de ζ.
   * - ``l_over_b``
     - longueur / largeur du volet (1 à 10 ; au-delà, traité comme 10)
     - Un volet allongé freine davantage aux petits angles.
   * - ``d_hyd``
     - diamètre de la section où l'on définit la vitesse (m)
     - ``ΔP`` varie comme ``1/d⁴`` à débit donné.
   * - ``apply_handbook_corrections``
     - ``False`` par défaut
     - Facteurs correctifs du module ``HandbookCorrections`` (voir
       :doc:`coudes_tes_singularites`).

Variante exécutée : angle d'ouverture et type de volet
------------------------------------------------------

Même débit, même DN ; on fait varier l'angle et le type de volet.

.. code-block:: python

    # variante : angle d'ouverture et type de volet (à la suite de l'exemple)
    print("angle   un volet haut   deux volets haut   axe central   (dP en Pa)")
    for angle in [15, 20, 30, 45, 60, 90]:
        ligne = []
        for type_volet in ["single_top_hinged", "double_top_hinged", "single_center_hinged"]:
            CLAPET.flap_type = type_volet
            CLAPET.alpha_deg = angle
            CLAPET.calculate()
            ligne.append(CLAPET.delta_P)
        print(f"{angle:4d}°   {ligne[0]:12.0f}   {ligne[1]:15.0f}   {ligne[2]:11.0f}")

Sortie réelle :

.. code-block:: text

   angle   un volet haut   deux volets haut   axe central   (dP en Pa)
     15°           4293              5463         17951
     20°           2458              3512         10146
     30°           1561              1912          4293
     45°           1171              1483          1951
     60°            976              1171          1171
     90°            780               937           780

Lecture : un clapet entrouvert à 15° perd 5,5 fois plus qu'ouvert à 90° (4,3
contre 0,8 kPa ici) ; un volet pivotant au centre, 23 fois plus (18 kPa). Pour un clapet anti-retour, c'est le débit qui fixe
l'angle d'ouverture : à faible débit, le volet reste peu ouvert et la perte
relative est la plus forte. Le modèle ne calcule pas cet équilibre : l'angle
est une **donnée**.

Cas limites refusés
-------------------

.. code-block:: python

    # à la suite : saisies refusées
    for nom, reglage in [("type inconnu", dict(flap_type="clapet_a_bille")),
                         ("angle nul", dict(flap_type="single_top_hinged", alpha_deg=0.0))]:
        for attribut, valeur in reglage.items():
            setattr(CLAPET, attribut, valeur)
        try:
            CLAPET.calculate()
        except ValueError as erreur:
            print(f"{nom:13s} refusé : {erreur}")

Sortie réelle :

.. code-block:: text

   type inconnu  refusé : flap_type invalide
   angle nul     refusé : alpha_deg doit etre > 0

Pièges
------

.. code-block:: python

    # à la suite : angles hors du tableau (15 à 90°) ramenés à la borne
    CLAPET.flap_type = "single_top_hinged"
    for angle in [5.0, 15.0, 90.0, 120.0]:
        CLAPET.alpha_deg = angle
        CLAPET.calculate()
        print(f"alpha {angle:5.1f}° : zeta = {CLAPET.ksi_loc:5.2f}")

Sortie réelle :

.. code-block:: text

   alpha   5.0° : zeta = 11.00
   alpha  15.0° : zeta = 11.00
   alpha  90.0° : zeta =  2.00
   alpha 120.0° : zeta =  2.00

* **Hors de 15 à 90°, l'angle est ramené à la borne sans message** : un volet
  ouvert à 5° reçoit le ζ de 15°, donc une perte **sous-estimée** d'autant
  plus que le volet est fermé. De même ``l_over_b`` au-delà de 10.
* **Le message « flap_type invalide » ne donne pas la liste** des types
  acceptés : ce sont les trois noms de la table ci-dessus.
* **L'angle n'est pas calculé à partir du débit** : pour un clapet
  anti-retour réel, il dépend du poids du volet et du débit, ce que le modèle
  ne représente pas.

.. _validation_clapet_volet:

Validation chiffrée : les tables du Diagramme 4.23 d'Idel'chik
--------------------------------------------------------------

**Source.** I. E. Idel'chik, *Handbook of Hydraulic Resistance*, 4ᵉ éd. revue et
augmentée, Begell House, 2008, **Diagramme 4.23 « Movable flaps », p. 270-272**
de l'ouvrage (relu le 08/12/2026 ; le module cite « p. 306-308 », numéros du
fichier PDF et non de l'ouvrage). Cinq graphes, chacun avec sa table de ζ en
fonction de l'angle α et de l/b :

- **a** — extraction, volet simple articulé en haut (l/b = 1,0 ; 2,0 ; ∞) ;
- **b** — volet simple articulé en haut, sans légende de type dans l'exemplaire
  (l/b = 1,0 ; 2,0) ;
- **c** — volet simple pivotant au centre (« single center-hinged », l/b = 1,0 ; ∞) ;
- **d** — deux volets articulés en haut (« double, top-hinged », l/b = 1,0 ; 2,0) ;
- **e** — deux volets, l'un en haut, l'autre en bas (l/b = 1,0 ; 2,0 ; ∞).

**Montage.** Chaque type du modèle est confronté au graphe que son nom désigne,
sur les sept angles imprimés.

.. code-block:: python

   from ThermodynamicCycles.Source import Source
   from ThermodynamicCycles.Connect import Fluid_connect
   from ThermodynamicCycles.Hydraulic import MovableFlap

   # Idel'chik 2008, Diagramme 4.23, p. 270-272 : zeta en fonction de alpha (deg)
   ANGLES = (15, 20, 25, 30, 45, 60, 90)
   PUBLIE = {   # (type du modèle, graphe de la source, l/b) : ligne imprimée
       ("single_top_hinged", "a, volet simple articulé en haut", 1.0): (11, 6.3, 4.5, 4.0, 3.0, 2.5, 2.0),
       ("single_top_hinged", "a, volet simple articulé en haut", 2.0): (17, 12, 8.5, 6.9, 4.0, 3.1, 2.5),
       ("single_center_hinged", "c, volet simple pivotant au centre", 1.0): (46, 26, 16, 11, 5.0, 3.0, 2.0),
       ("single_center_hinged", "c, volet simple pivotant au centre", 10.0): (59, 35, 21, 14, 5.0, 3.0, 2.4),
       ("double_top_hinged", "d, deux volets articulés en haut", 1.0): (14, 9.0, 6.0, 4.9, 3.8, 3.0, 2.4),
       ("double_top_hinged", "d, deux volets articulés en haut", 2.0): (31, 21, 14, 9.8, 5.2, 3.5, 2.4),
       ("double_top_bottom_hinged", "e, deux volets, haut et bas", 1.0): (19, 13, 8.5, 6.3, 3.8, 3.0, 2.4),
       ("double_top_bottom_hinged", "e, deux volets, haut et bas", 2.0): (44, 24, 15, 11, 6.0, 4.0, 2.8),
       ("double_top_bottom_hinged", "e, deux volets, haut et bas", 10.0): (59, 36, 24, 17, 8.6, 5.7, 2.8),
   }
   # l/b = 10 : la ligne « ∞ » imprimée (le modèle la place à l/b = 10)

   def zeta(type_volet, l_sur_b, angle):
       src = Source.Object()
       src.fluid = "water"; src.Ti_degC = 20; src.Pi_bar = 3.0; src.F_m3h = 100
       src.calculate()
       c = MovableFlap.Object()
       c.d_hyd = 0.20
       c.flap_type, c.l_over_b, c.alpha_deg = type_volet, l_sur_b, angle
       Fluid_connect(c.Inlet, src.Outlet)
       c.calculate()
       return c.ksi_loc_base

   for (type_volet, graphe, l_sur_b), ligne in PUBLIE.items():
       modele = [zeta(type_volet, l_sur_b, a) for a in ANGLES]
       print(f"{type_volet}, l/b = {l_sur_b:g} — graphe {graphe}")
       print("  publié :", "  ".join(f"{z:5.1f}" for z in ligne))
       print("  modèle :", "  ".join(f"{z:5.1f}" for z in modele))

Sortie réelle :

.. code-block:: text

   single_top_hinged, l/b = 1 — graphe a, volet simple articulé en haut
     publié :  11.0    6.3    4.5    4.0    3.0    2.5    2.0
     modèle :  11.0    6.3    4.5    4.0    3.0    2.5    2.0
   single_top_hinged, l/b = 2 — graphe a, volet simple articulé en haut
     publié :  17.0   12.0    8.5    6.9    4.0    3.1    2.5
     modèle :  17.0   12.0    8.5    6.9    4.0    3.1    2.5
   single_center_hinged, l/b = 1 — graphe c, volet simple pivotant au centre
     publié :  46.0   26.0   16.0   11.0    5.0    3.0    2.0
     modèle :  46.0   26.0   16.0   11.0    5.0    3.0    2.0
   single_center_hinged, l/b = 10 — graphe c, volet simple pivotant au centre
     publié :  59.0   35.0   21.0   14.0    5.0    3.0    2.4
     modèle :  59.0   35.0   21.0   14.0    5.0    3.0    2.4
   double_top_hinged, l/b = 1 — graphe d, deux volets articulés en haut
     publié :  14.0    9.0    6.0    4.9    3.8    3.0    2.4
     modèle :  14.0    9.0    6.0    4.9    3.8    3.0    2.4
   double_top_hinged, l/b = 2 — graphe d, deux volets articulés en haut
     publié :  31.0   21.0   14.0    9.8    5.2    3.5    2.4
     modèle :  31.0   21.0   14.0    9.8    5.2    3.5    2.4
   double_top_bottom_hinged, l/b = 1 — graphe e, deux volets, haut et bas
     publié :  19.0   13.0    8.5    6.3    3.8    3.0    2.4
     modèle :  19.0   13.0    8.5    6.3    3.8    3.0    2.4
   double_top_bottom_hinged, l/b = 2 — graphe e, deux volets, haut et bas
     publié :  44.0   24.0   15.0   11.0    6.0    4.0    2.8
     modèle :  44.0   24.0   15.0   11.0    6.0    4.0    2.8
   double_top_bottom_hinged, l/b = 10 — graphe e, deux volets, haut et bas
     publié :  59.0   36.0   24.0   17.0    8.6    5.7    2.8
     modèle :  59.0   36.0   24.0   17.0    8.6    5.7    2.8

**Résultat.** Les quatre types reproduisent leur graphe exactement, sur les sept
angles et toutes les lignes l/b imprimées (graphes a, c, d, e).

**Graphe b non modélisé** : volet simple articulé en haut, sans légende de type
dans l'exemplaire ; ses valeurs restent accessibles en lisant la table p. 271.

**Limite.** Hors des lignes imprimées, le modèle refuse : ``double_top_hinged``
avec l/b = 3 lève ``ValueError`` (graphe d publié jusqu'à 2). La ligne « ∞ » est
placée à l/b = 10.

*Historique* : jusqu'au 08/12/2026, ``single_center_hinged`` et ``double_top_hinged``
portaient les tables d'autres graphes (−70 % à 15° pour le volet pivotant) ;
corrigé dans la bibliothèque (commit 7b9733b2).

Voir :doc:`index` pour la liste de tous les modèles hydrauliques.

.. admonition:: Validation : Idel'chik, Diagramme 4.23 p. 270-272, relu
   :class: validation

   **Source** : I. E. Idel'chik, *Handbook of Hydraulic Resistance*, 4ᵉ éd., Begell
   House, 2008, Diagramme 4.23, graphes a, c, d, e. **Montage** : ζ du modèle aux
   sept angles imprimés, pour chaque type et chaque l/b.

   .. list-table::
      :header-rows: 1

      * - Type (graphe)
        - Publié à 15°
        - Modèle
        - Écart
      * - ``single_top_hinged`` (a), l/b 1
        - 11
        - 11
        - 0
      * - ``single_center_hinged`` (c), l/b 1
        - 46
        - 46
        - 0
      * - ``double_top_hinged`` (d), l/b 2
        - 31
        - 31
        - 0
      * - ``double_top_bottom_hinged`` (e), l/b ∞
        - 59
        - 59
        - 0

   **Conclusion.** Validé pour les quatre types (détail : :ref:`validation_clapet_volet`).
