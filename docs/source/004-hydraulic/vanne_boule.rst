.. _ball_valve:

Vanne à boule
=============

.. figure:: ../images/schema_ballvalve.svg
   :alt: Schéma de BallValve : forme, ports et connexions
   :align: center
   :width: 100%

   Forme, ports et raccordement de ``BallValve`` ; paramètres sous leur
   nom de code, avec leur valeur par défaut.

À quoi ça sert
--------------

``BallValve`` donne la perte de charge d'un robinet à tournant sphérique (vanne
à boule, quart de tour), passage standard ou intégral, avec deux jeux de
coefficients :

* ``source = "legacy"`` (défaut) — forme 2K ``ζ = K1/Re + K∞ (1 + 1/D_pouces)``
  avec des coefficients internes, et un facteur d'ouverture partielle ;
* ``source = "crane"`` — le coefficient publié par Crane TP-410 (p. A-29) :
  ``K = 3 f_T``, à **pleine ouverture** seulement (voir :doc:`methodes_2k_3k`).

Exemple : robinet sphérique DN50 ouvert, 10 m³/h d'eau
------------------------------------------------------

.. code-block:: python

    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Connect import Fluid_connect
    from ThermodynamicCycles.Hydraulic import BallValve

    def source(debit_m3h=10.0):
        s = Source.Object()
        s.fluid, s.Ti_degC, s.Pi_bar = "water", 20, 3.0
        s.F_m3h = debit_m3h
        s.calculate()
        return s

    def boule(ouverture_pct=100, source_coeff="legacy", passage="standard"):
        v = BallValve.Object()
        v.d_hyd, v.D_in_pouces = 0.0525, 2.0      # DN50 (2"), diamètre intérieur Sch40
        v.bore_type, v.source = passage, source_coeff
        Fluid_connect(v.Inlet, source().Outlet)    # raccorder AVANT set_opening
        v.set_opening(ouverture_pct)               # règle l'ouverture et recalcule
        return v

    for src in ["legacy", "crane"]:
        v = boule(100, src)
        print(f"source {src:6s}: V {v.V:.2f} m/s, zeta {v.zeta:.3f}, dP {v.delta_P:.0f} Pa")

Sortie réelle :

.. code-block:: text

   source legacy: V 1.28 m/s, zeta 0.375, dP 308 Pa
   source crane : V 1.28 m/s, zeta 0.057, dP 47 Pa

Les deux sources diffèrent d'un facteur **6,6** pour le même robinet grand
ouvert. Le docstring attribue les coefficients ``legacy`` à Hooper (1988) et à
Crane TP-410, mais Crane, tel que tabulé dans la bibliothèque, donne 0,057.
**Pour un robinet ouvert, préférez** ``source = "crane"``.

Fiche du modèle
---------------

* **Ports** : ``Inlet``, ``Outlet`` (voir :doc:`../ports_connexions`).
* **Nœud de l'IHM** : « Vanne à boule (Ball) ».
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
   * - ``bore_type``
     - ``'standard'``
     - 'standard' ou 'full-bore'
   * - ``source``
     - ``'legacy'``
     - ``'legacy'`` (coefficients internes) ou ``'crane'`` (Crane TP-410)
   * - ``coeff_base``
     - ``(table interne)``
     - coefficients internes ``K1`` et ``K_inf`` de chaque variante, lus avec ``source = 'legacy'``
   * - ``K1``
     - ``None``
     - **résultat**, recalculé à chaque appel : coefficient laminaire, lu dans ``coeff_base``
   * - ``K_inf``
     - ``None``
     - **résultat**, recalculé à chaque appel : coefficient turbulent, lu dans ``coeff_base``

Lignes du ``df`` de sortie : ``fluid``, ``Bore type``, ``Ouverture (%)``, ``Angle (°)``, ``V (m/s)``, ``Re``, ``ζ (-)``, ``ΔP (Pa)``, ``P_in (Pa)``, ``P_out (Pa)``.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 30 46

   * - Grandeur
     - Valeur à saisir
     - Effet sur le résultat
   * - ``source``
     - ``"crane"`` (sourcé, pleine ouverture) ou ``"legacy"`` (défaut)
     - Facteur 6,6 entre les deux à pleine ouverture.
   * - ``set_opening(pourcentage)``
     - ouverture de 0 à 100 %, **après** le raccordement (la méthode recalcule)
     - Mode ``legacy`` seulement ; ignoré en mode ``crane``.
   * - ``bore_type``
     - ``"standard"`` ou ``"full-bore"`` (passage intégral)
     - Change les coefficients ``legacy`` ; en mode ``crane``, les deux
       donnent la même famille Crane.
   * - ``d_hyd``, ``D_in_pouces``
     - diamètre intérieur (m) et taille nominale (pouces), **cohérents**
     - Vitesse ; facteur de taille de la forme 2K et ``f_T`` de Crane.

Variante exécutée : ouverture partielle
---------------------------------------

.. code-block:: python

    # variante : ouverture partielle (à la suite)
    import warnings
    warnings.simplefilter("ignore")                # avertissement du mode crane, repris plus bas
    print("ouverture   zeta legacy   dP legacy (Pa)   zeta crane")
    for pct in [100, 75, 50, 25, 10]:
        l, c = boule(pct, "legacy"), boule(pct, "crane")
        print(f"  {pct:3d} %     {l.zeta:9.3f}   {l.delta_P:12.0f}     {c.zeta:7.3f}")

Sortie réelle :

.. code-block:: text

   ouverture   zeta legacy   dP legacy (Pa)   zeta crane
     100 %         0.375            308       0.057
      75 %         0.705            579       0.057
      50 %         1.715           1410       0.057
      25 %         7.754           6372       0.057
      10 %        51.304          42165       0.057

.. warning::

   **L'ouverture partielle n'est pas fiable.**

   * En mode ``legacy``, le facteur d'ouverture (``ouverture^2,2`` du code) n'a pas
     de source citée.
   * En mode ``crane``, l'ouverture est **ignorée**, avec un avertissement : ζ reste
     celui de la pleine ouverture, faute de données Crane pour les ouvertures
     partielles.

   Un robinet sphérique est un organe d'isolement, pas de réglage : modélisez-le
   ouvert (``crane``) ou retirez la branche quand il est fermé. Pour du réglage,
   voir :doc:`TA_valve` ou :doc:`valve_3_voies`.

Cas limites refusés
-------------------

.. code-block:: python

    # à la suite : source de coefficients inconnue, puis vanne fermée sur un débit
    for pct, src in [(100, "idelchik"), (0, "legacy"), (0, "crane")]:
        try:
            boule(pct, src)
        except ValueError as erreur:
            print("Refusé :", erreur)

    # mode crane à demi ouvert : calculé, mais signalé
    with warnings.catch_warnings(record=True) as messages:
        warnings.simplefilter("always")
        boule(50, "crane")
    print("Averti :", messages[-1].message)

Sortie réelle :

.. code-block:: text

   Refusé : source 'idelchik' inconnue ; attendu 'legacy' ou 'crane'
   Refusé : BallValve fermée : aucun débit possible, reçu 2.77305 kg/s
   Refusé : BallValve fermée : aucun débit possible, reçu 2.77305 kg/s
   Averti : BallValve source='crane' : ouverture = 0.5 ignoree, Crane TP-410 ne publie K que grande ouverte

Pièges
------

.. code-block:: python

    # à la suite : régler l'ouverture avant de raccorder
    v = BallValve.Object()
    try:
        v.set_opening(50)                          # set_opening appelle calculate()
    except TypeError:
        print("set_opening avant Fluid_connect : TypeError (ports encore vides)")

Sortie réelle :

.. code-block:: text

   set_opening avant Fluid_connect : TypeError (ports encore vides)

* **set_opening recalcule immédiatement** : appelez-le après
  ``Fluid_connect``, sinon une ``TypeError`` de CoolProp signale des ports
  vides.
* **Une vanne fermée est refusée si un débit la traverse**, dans les deux modes.
  Retirez la branche du circuit.
* **D_in_pouces et d_hyd ne sont pas reliés** : déclarez la même taille dans
  les deux unités.

Voir :doc:`index` pour la liste de tous les modèles hydrauliques.

.. admonition:: Validation : coefficients publiés par Crane (tableau à la section suivante)
   :class: validation

   **Crane TP-410, p. A-29, BALL VALVES** : K₁ = 3 f_T à pleine ouverture (β = 1, θ = 0), f_T de la table de la p. A-27.
   Le modèle en mode ``source='crane'`` contre le défaut ``legacy`` : section
   suivante.

   Vérifié par ``test/Hydraulic/test_crane_valve_coefficients.py``.

   Source : **Crane Co., Technical Paper No. 410, éd. 2009**, p. A-27 à A-29.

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
       print(taille, round(crane_valves.zeta("ball", taille), 3))

Sortie réelle :

.. code-block:: text

   2.0 0.057
   4.0 0.048
   6.0 0.045

.. list-table:: Vanne à boisseau sphérique grande ouverte (Crane p. A-29 : K₁ = 3 f_T)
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
     - 3
     - 0,019
     - 0,057
     - **0,057**
     - **0**
     - 0,375
     - **+558 %** (×6,58)
   * - 4"
     - 3
     - 0,016
     - 0,048
     - **0,048**
     - **0**
     - 0,313
     - **+551 %** (×6,51)
   * - 6"
     - 3
     - 0,015
     - 0,045
     - **0,045**
     - **0**
     - 0,292
     - **+548 %** (×6,48)

**Ce que les chiffres disent.** En mode ``crane``, le modèle rend le K publié
**exactement** (écart nul aux trois tailles) : c'est une transcription contrôlée de
la table, pas une corrélation ajustée. C'est l'écart le plus fort des cinq familles : le défaut ``legacy`` donne à la vanne à boisseau **6,5 fois** la résistance publiée, plus que l'opercule selon Crane — l'ordre physique des familles (bille < opercule < soupape) est inversé. ``source = 'crane'`` le rétablit.

**Conclusion.** Validé contre Crane TP-410 en mode ``source='crane'`` (écart
nul). Le **défaut** ``legacy`` n'est **pas** validé et s'écarte de la
source dans les proportions ci-dessus ; il est conservé pour ne pas changer les
résultats des scènes existantes (décision de la bibliothèque). Pour un calcul de projet, poser ``source = 'crane'``.
