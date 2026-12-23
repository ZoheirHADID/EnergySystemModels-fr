.. _butterfly_valve:

Vanne papillon
==============

.. figure:: ../images/schema_butterflyvalve.svg
   :alt: Schéma de ButterflyValve : forme, ports et connexions
   :align: center
   :width: 100%

   Forme, ports et raccordement de ``ButterflyValve`` ; paramètres sous leur
   nom de code, avec leur valeur par défaut.

.. figure:: ../images/schema_rectangularbutterflyvalve.svg
   :alt: Schéma de RectangularButterflyValve : forme, ports et connexions
   :align: center
   :width: 100%

   Forme, ports et raccordement de ``RectangularButterflyValve`` ; paramètres sous leur
   nom de code, avec leur valeur par défaut.

À quoi ça sert
--------------

``ButterflyValve`` donne la perte de charge d'une vanne papillon en conduite
circulaire, avec deux jeux de coefficients :

* ``source = "legacy"`` (défaut) — forme 2K avec des coefficients internes
  (disque ``"centered"`` ou ``"eccentric"``) et un facteur d'ouverture ;
* ``source = "crane"`` — Crane TP-410 (p. A-29) : ``K = n f_T``, avec ``n``
  selon le **type de disque** (``crane_disc_type`` : ``"centric"``,
  ``"double_offset"``, ``"triple_offset"``) et la plage de taille, à
  **pleine ouverture**.

``RectangularButterflyValve`` traite un volet papillon en gaine rectangulaire
(Idel'chik, diagramme 9.18) ; il n'a pas de variante sur cette page.

Exemple : papillon DN100 ouvert, 30 m³/h d'eau, selon le type de disque
------------------------------------------------------------------------

.. code-block:: python

    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Connect import Fluid_connect
    from ThermodynamicCycles.Hydraulic import ButterflyValve

    def source(debit_m3h=30.0):
        s = Source.Object()
        s.fluid, s.Ti_degC, s.Pi_bar = "water", 20, 3.0
        s.F_m3h = debit_m3h
        s.calculate()
        return s

    def papillon(ouverture_pct=100, source_coeff="legacy", disque=None):
        v = ButterflyValve.Object()
        v.d_hyd, v.D_in_pouces = 0.1023, 4.0      # DN100 (4"), diamètre intérieur Sch40
        v.source, v.crane_disc_type = source_coeff, disque
        Fluid_connect(v.Inlet, source().Outlet)    # raccorder AVANT set_opening
        v.set_opening(ouverture_pct)               # règle l'ouverture et recalcule
        return v

    for src, disque in [("legacy", None), ("crane", "centric"),
                        ("crane", "double_offset"), ("crane", "triple_offset")]:
        v = papillon(100, src, disque)
        print(f"{src:6s} {str(disque):14s}: V {v.V:.2f} m/s, zeta {v.zeta:.3f}, dP {v.delta_P:.0f} Pa")

Sortie réelle :

.. code-block:: text

   legacy None          : V 1.01 m/s, zeta 0.375, dP 192 Pa
   crane  centric       : V 1.01 m/s, zeta 0.720, dP 369 Pa
   crane  double_offset : V 1.01 m/s, zeta 1.184, dP 607 Pa
   crane  triple_offset : V 1.01 m/s, zeta 3.488, dP 1790 Pa

Le type de disque compte plus que tout : un papillon triple excentré, choisi
pour son étanchéité, perd **cinq fois** plus qu'un papillon centré ouvert. Le
coefficient ``legacy`` est deux fois plus faible que celui de Crane pour un
papillon centré. **Préférez** ``source = "crane"`` avec le type de disque de
la fiche.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 30 46

   * - Grandeur
     - Valeur à saisir
     - Effet sur le résultat
   * - ``source``, ``crane_disc_type``
     - ``"crane"`` et le type de disque de la fiche (``"centric"``,
       ``"double_offset"``, ``"triple_offset"``)
     - Facteur 5 entre centré et triple excentré.
   * - ``set_opening(pourcentage)``
     - ouverture de 0 à 100 %, **après** le raccordement
     - Mode ``legacy`` seulement ; ignoré en mode ``crane``.
   * - ``center_type``
     - ``"centered"`` ou ``"eccentric"`` (mode ``legacy``)
     - Sans ``crane_disc_type``, le mode ``crane`` les traduit en
       ``centric`` / ``double_offset``.
   * - ``d_hyd``, ``D_in_pouces``
     - diamètre intérieur (m) et taille nominale (pouces), cohérents
     - Vitesse et ``f_T`` de Crane.

Variante exécutée : ouverture partielle
---------------------------------------

.. code-block:: python

    # variante : ouverture partielle, legacy et Crane (à la suite)
    import warnings
    warnings.simplefilter("ignore")                # avertissement du mode crane, repris plus bas
    print("ouverture   zeta legacy   dP legacy (Pa)   zeta crane centric")
    for pct in [100, 75, 50, 25, 10]:
        l, c = papillon(pct, "legacy"), papillon(pct, "crane", "centric")
        print(f"  {pct:3d} %     {l.zeta:9.3f}   {l.delta_P:12.0f}     {c.zeta:7.3f}")

Sortie réelle :

.. code-block:: text

   ouverture   zeta legacy   dP legacy (Pa)   zeta crane centric
     100 %         0.375            192       0.720
      75 %         0.475            244       0.720
      50 %         1.058            543       0.720
      25 %         6.574           3373       0.720
      10 %        77.669          39851       0.720

.. warning::

   **L'ouverture partielle n'est pas fiable**, comme pour la vanne à boule
   (:doc:`vanne_boule`). En mode ``legacy``, la loi d'ouverture en ``1/cos³`` du
   code n'a pas de source citée. En mode ``crane``, l'ouverture est ignorée, avec
   un avertissement. Modélisez la vanne ouverte avec Crane, et une vanne de réglage
   avec un modèle prévu pour (:doc:`TA_valve`, :doc:`valve_3_voies`).

Cas limites refusés
-------------------

.. code-block:: python

    # à la suite : saisies refusées
    for nom, pct, kw in [("source inconnue", 100, dict(source_coeff="idelchik")),
                         ("disque inconnu", 100, dict(source_coeff="crane", disque="centrique")),
                         ("vanne fermée", 0, dict()),
                         ("fermée, crane", 0, dict(source_coeff="crane", disque="centric"))]:
        try:
            papillon(pct, **kw)
        except ValueError as erreur:
            print(f"{nom:16s} refusé : {str(erreur)[:80]}")

    # mode crane à demi ouvert : calculé, mais signalé
    with warnings.catch_warnings(record=True) as messages:
        warnings.simplefilter("always")
        papillon(50, "crane", "centric")
    print("averti :", messages[-1].message)

Sortie réelle :

.. code-block:: text

   source inconnue  refusé : source 'idelchik' inconnue ; attendu 'legacy' ou 'crane'
   disque inconnu   refusé : unknown butterfly disc type 'centrique'; expected 'centric', 'double_offset' or
   vanne fermée     refusé : ButterflyValve fermée : aucun débit possible, reçu 8.31915 kg/s
   fermée, crane    refusé : ButterflyValve fermée : aucun débit possible, reçu 8.31915 kg/s
   averti : ButterflyValve source='crane' : ouverture = 0.5 ignoree, Crane TP-410 ne publie K que grande ouverte

Pièges
------

* **set_opening recalcule immédiatement** : à appeler après
  ``Fluid_connect`` (sinon ``TypeError``, comme pour la vanne à boule).
* **Une vanne fermée est refusée si un débit la traverse**, dans les deux modes.
  Retirez la branche du circuit.
* **RectangularButterflyValve** utilise, pour la part quadratique de ζ, une
  corrélation analytique que son docstring présente comme « cohérente avec la
  tendance » de la courbe d'Idel'chik, pas comme une valeur publiée :
  vérifiez-la sur le diagramme 9.18 avant un dimensionnement.

Fiches des modèles
------------------

``ButterflyValve`` — Vanne papillon (butterfly valve).

.. code-block:: python

   from ThermodynamicCycles.Hydraulic import ButterflyValve
   modele = ButterflyValve.Object()

* **Ports** : ``Inlet``, ``Outlet`` (voir :doc:`../ports_connexions`).
* **Nœud de l'IHM** : « Vanne papillon (Butterfly) ».
* **Exceptions levées par le code** : ``ValueError``.

.. list-table::
   :header-rows: 1
   :widths: 26 26 48

   * - Entrée
     - Défaut
     - Rôle
   * - ``d_hyd``
     - ``0.05``
     - Diamètre hydraulique (m)
   * - ``D_in_pouces``
     - ``2.0``
     - Diamètre nominal (pouces)
   * - ``center_type``
     - ``'centered'``
     - 'centered' ou 'eccentric'
   * - ``source``
     - ``'legacy'``
     - ``'legacy'`` (coefficients internes) ou ``'crane'`` (Crane TP-410)
   * - ``crane_disc_type``
     - ``None``
     - ``'centric'``, ``'double_offset'`` ou ``'triple_offset'``, avec ``source = 'crane'`` ; ``None`` = déduit de ``center_type``
   * - ``coeff_base``
     - ``(table interne)``
     - coefficients internes ``K1`` et ``K_inf`` de chaque variante, lus avec ``source = 'legacy'``
   * - ``K1``
     - ``None``
     - **résultat**, recalculé à chaque appel : coefficient laminaire, lu dans ``coeff_base``
   * - ``K_inf``
     - ``None``
     - **résultat**, recalculé à chaque appel : coefficient turbulent, lu dans ``coeff_base``

Lignes du ``df`` de sortie : ``fluid``, ``Center type``, ``Ouverture (%)``, ``Angle (°)``, ``V (m/s)``, ``Re``, ``ζ (-)``, ``ΔP (Pa)``, ``P_in (Pa)``, ``P_out (Pa)``.

``RectangularButterflyValve`` — vanne papillon rectangulaire (Idelchik 9.18).

.. code-block:: python

   from ThermodynamicCycles.Hydraulic import RectangularButterflyValve
   modele = RectangularButterflyValve.Object()

* **Ports** : ``Inlet``, ``Outlet`` (voir :doc:`../ports_connexions`).
* **Nœud de l'IHM** : « Papillon rectangulaire ».
* **Exceptions levées par le code** : ``ValueError``.

.. list-table::
   :header-rows: 1
   :widths: 26 26 48

   * - Entrée
     - Défaut
     - Rôle
   * - ``d_hyd``
     - ``0.1``
     - m
   * - ``delta_deg``
     - ``0.0``
     - deg, 0 ouverte -> 90 fermee

Lignes du ``df`` de sortie : ``fluid``, ``F_kgs``, ``d_hyd_mm``, ``delta_deg``, ``V_ms``, ``Re``, ``ksi_loc_lam``, ``ksi_loc_quad``, ``ksi_loc``, ``dP_Pa``.

Voir :doc:`index` pour la liste de tous les modèles hydrauliques.

.. admonition:: Validation : coefficients publiés par Crane (tableau à la section suivante)
   :class: validation

   **Crane TP-410, p. A-29, BUTTERFLY VALVES** : matrice n(type de disque, plage de taille) — centré 45 / 35 / 25, double excentration 74 / 52 / 43, triple excentration 218 / 96 / 55 f_T ; f_T de la table de la p. A-27.
   Le modèle en mode ``source='crane'`` contre le défaut ``legacy`` : section
   suivante.

   Vérifié par ``test/Hydraulic/test_crane_valve_coefficients.py``.

   Source : **Crane Co., Technical Paper No. 410, éd. 2009**, p. A-27 à A-29. Idel'chik, diagramme 9.18 :
   cité par le module, non rejoué ici.

Validation chiffrée : les K de Crane TP-410
-------------------------------------------

**Ce qui est confronté.** Crane ne publie pas un exemple résolu pour chaque
robinet : il publie un **coefficient** K = n·f_T, avec n lu sur le dessin de la
famille et f_T (frottement en turbulence complète, acier Sch 40) lu dans la table
de la p. A-27 (pages relues le 08/12/2026). Le modèle est évalué à 2", 4" et
6" sur de l'eau à 20 °C à 2 m/s (Re de 1,05·10⁵ à 3,07·10⁵, turbulent), dans ses
deux modes : ``source='crane'`` et le défaut ``source='legacy'``.

.. code-block:: python

   from ThermodynamicCycles.Hydraulic import crane_valves

   for taille in (2.0, 4.0, 6.0):                  # pouces
       print(taille, round(crane_valves.butterfly_zeta("centric", taille), 3))

Sortie réelle :

.. code-block:: text

   2.0 0.855
   4.0 0.72
   6.0 0.675

.. list-table:: Vanne papillon à disque centré (Crane p. A-29 : K = 45 f_T de 2" à 8")
   :header-rows: 1
   :widths: 10 8 8 14 14 10 14 14

   * - Taille
     - n (Crane)
     - f_T (A-27)
     - K publié = n·f_T
     - K modèle ``source='crane'``
     - Écart
     - K modèle par défaut (``legacy``)
     - Écart du défaut
   * - 2"
     - 45
     - 0,019
     - 0,855
     - **0,855**
     - **0**
     - 0,450
     - **−47 %** (×0,53)
   * - 4"
     - 45
     - 0,016
     - 0,720
     - **0,720**
     - **0**
     - 0,375
     - **−48 %** (×0,52)
   * - 6"
     - 45
     - 0,015
     - 0,675
     - **0,675**
     - **0**
     - 0,350
     - **−48 %** (×0,52)

**Ce que les chiffres disent.** En mode ``crane``, le modèle rend le K publié
**exactement** (écart nul aux trois tailles) : c'est une transcription contrôlée de
la table, pas une corrélation ajustée. Le défaut ``legacy`` donne la moitié (×0,52) de la valeur publiée pour le disque centré, et il ne connaît pas le disque à **triple excentration**, dont Crane publie un K **4,8 fois** plus fort à 4" (218 contre 45 f_T) : le type de disque n'est pas un détail. ``source = 'crane'`` avec ``crane_disc_type`` le prend en compte.

**Conclusion.** Validé contre Crane TP-410 en mode ``source='crane'`` (écart
nul). Le **défaut** ``legacy`` n'est **pas** validé et s'écarte de la
source dans les proportions ci-dessus ; il est conservé pour ne pas changer les
résultats des scènes existantes (décision de la bibliothèque). Pour un calcul de projet, poser ``source = 'crane'``.
