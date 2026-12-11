.. _resolution_circuit:

Résolution d'un circuit hydraulique
===================================

Assembler des modèles par ``Fluid_connect`` suffit à résoudre une **chaîne**
de composants : la pression imposée en aval remonte de composant en composant
(:doc:`propagation_pression`), et chaque raccordement applique la loi des nœuds
(:doc:`loi_des_noeuds`).

Circuit série : deux tubes entre une source et un puits
-------------------------------------------------------

.. figure:: ../images/schema_circuit_serie.svg
   :alt: Circuit série : source, deux tubes, puits, pressions mesurées
   :align: center
   :width: 100%

   Le circuit de l'exemple ci-dessous, avec les pressions **mesurées** à son exécution.

.. code-block:: python

   from ThermodynamicCycles.Source import Source
   from ThermodynamicCycles.Hydraulic import StraightPipe
   from ThermodynamicCycles.Connect import Fluid_connect

   src = Source.Object(); src.fluid = "water"; src.Ti_degC = 15
   src.Pi_bar = 5; src.F = 1.0; src.calculate()

   p1 = StraightPipe.Object(); p1.L = 10; p1.d_hyd = 0.05
   p2 = StraightPipe.Object(); p2.L = 20; p2.d_hyd = 0.05

   Fluid_connect(p1.Inlet, src.Outlet); p1.calculate()
   Fluid_connect(p2.Inlet, p1.Outlet); p2.calculate()

   # Le puits impose le POTENTIEL aval -> il remonte jusqu'à la source
   p2.Outlet.P = 3.0e5

   dP1 = p1.Inlet.P - p1.Outlet.P
   dP2 = p2.Inlet.P - p2.Outlet.P
   print("pression au nœud   : p1.Outlet.P =", round(p1.Outlet.P, 1), "Pa ; p2.Inlet.P =", round(p2.Inlet.P, 1), "Pa")
   print("mailles (KVL)      : P_amont - P_aval =", round(p1.Inlet.P - p2.Outlet.P, 1), "Pa ; dP1 + dP2 =", round(dP1 + dP2, 1), "Pa")
   print("nœuds (KCL)        : débits =", p1.Inlet.F, p1.Outlet.F, p2.Inlet.F, p2.Outlet.F, "kg/s")
   print("pression à la source remontée :", round(src.Outlet.P, 1), "Pa")

Sortie réelle :

.. code-block:: text

   pression au nœud   : p1.Outlet.P = 301307.2 Pa ; p2.Inlet.P = 301307.0 Pa
   mailles (KVL)      : P_amont - P_aval = 1960.3 Pa ; dP1 + dP2 = 1960.2 Pa
   nœuds (KCL)        : débits = 1.0 1.0 1.0 1.0 kg/s
   pression à la source remontée : 301960.6 Pa

Les trois lois sont vérifiées : le nœud entre les deux tubes a une pression
unique (à 0,2 Pa près), la somme des deux chutes égale l'écart total de
pression (à 0,1 Pa près), et le débit est le même partout. La pression imposée
au puits (3 bar) est remontée jusqu'à la source.

.. note::
   Jusqu'à la version de la bibliothèque du 28/09/2026, ``StraightPipe``
   imprimait une vingtaine de traces à chaque recalcul (« StraightPipe: … »,
   « Détection d'un changement … »), étiquetées « bar » sur des pascals. Elles
   sont désormais muettes par défaut ; pour les revoir, en pascals :
   ``StraightPipe.DEBUG_STRAIGHTPIPE = True``.

Réseau maillé ou bouclé : le solveur nodal
------------------------------------------

La propagation par les ports converge sur des chaînes et de petits parallèles,
mais, comme le dit le code lui-même, **ne garantit rien sur un réseau maillé
ou une boucle fermée**. Pour ces réseaux, la bibliothèque fournit un solveur
nodal : inconnues = débit de chaque branche et pression de chaque nœud libre,
équations = chute de pression par branche et loi des nœuds, résolution par
Newton.

``network`` — solveur de reseau hydraulique en regime permanent (noeuds / branches).

.. code-block:: python

   import ThermodynamicCycles.Hydraulic.network

* **Fonctions publiques** : ``kv_density_factor``.
* **Classes** : ``AreaChangeElement``, ``AshraeFittingElement``, ``AshraeTeeElement``, ``Branch``, ``CheckValveElement``, ``CoilElement``, ``ControlValveElement``, ``CurvedBendElement``, ``DpRegulatorElement``, ``DuctElement``, ``EdgedBendElement``, ``Element``, ``FlowContext``, ``FunctionElement``, ``HazenWilliamsPipeElement``, ``HydraulicNetwork``, ``KvElement``, ``LocalLossElement``, ``ModelLossElement``, ``NetworkResult``, ``Node``, ``PipeElement``, ``PumpElement``, ``SimulationResult``, ``TAValveElement``, ``Tank``, ``TeeElement``, ``ThreeWayValveElement``.

.. figure:: ../images/004_elements_reseau_perte_debit.svg
   :alt: Perte de charge en fonction du débit pour les éléments du module network, en eau sur DN 50 et en air sur gaine de 315 mm
   :align: center
   :width: 652px

   Perte ``dp(m, ctx)`` rendue par chaque élément, hors solveur. Gauche : eau à 20 °C, DN 50
   (échelles log) ; les tés lisent un débit combiné double du débit tracé (q = 0,5). Le cercle
   redonne le départ proche de l'exemple ci-dessous : ``KvElement`` de Kv 5,30, 8,000 kPa à
   1,5 m³/h. À 12 m³/h, les éléments en Kv perdent 512 à 1 175 kPa, les singularités
   d'Idel'chik de 0,48 kPa (coude courbe) à 6,19 kPa (dérivation de té) : sur un même diamètre,
   une vanne coûte au moins 80 fois plus qu'un raccord. Droite : air, à 4 000 m³/h, 64,7 Pa pour 10 m de gaine,
   13,4 Pa pour le coude CD3-1, 272,5 Pa pour la dérivation ED5-1 en 200 mm.

Variante exécutée : deux départs en parallèle, avec le solveur nodal
--------------------------------------------------------------------

Deux départs sur un même collecteur, 3 m³/h au total. Le départ proche ne
présente que 8 kPa de résistance à 1,5 m³/h, l'éloigné 25 kPa. Chaque départ
est décrit par un ``KvElement`` (perte ``(Q/Kv)²`` bar) ; le collecteur est
un nœud qui reçoit le débit de la pompe (``demand`` négatif = injection) et le
retour un nœud à pression imposée.

.. figure:: ../images/schema_solveur_nodal.svg
   :alt: Deux nœuds reliés par deux branches de KvElement, l'une avec une vanne d'équilibrage
   :align: center
   :width: 652px

   Ce que le code ci-dessous construit. ``add_node`` crée un ``Node`` : soit un débit
   échangé (``demand``, négatif = injection), soit une pression imposée (``fixed_pressure``) ;
   il en faut au moins un à pression imposée. ``add_branch`` crée une ``Branch`` entre deux
   nœuds : une liste d'éléments en série (ici des ``KvElement``, Kv 5,30 et 3,00 pour 8 et
   25 kPa à 1,5 m³/h). Le solveur trouve le débit de chaque branche et la pression du nœud libre.

.. code-block:: python

    # variante : répartition entre deux départs, sans puis avec vanne d'équilibrage
    from ThermodynamicCycles.Hydraulic.network import HydraulicNetwork, KvElement

    Q_TOTAL = 3.0 / 3.6            # 3 m3/h d'eau -> kg/s (rho ~ 1 000)

    def collecteur(kv_vanne_proche=None):
        net = HydraulicNetwork(fluid="water", T_K=293.15)
        net.add_node("depart", demand=-Q_TOTAL)          # la pompe injecte 3 m3/h
        net.add_node("retour", fixed_pressure=3.0e5)     # référence de pression
        proche = [KvElement(1.5 / 0.08 ** 0.5, name="départ proche (8 kPa à 1,5 m3/h)")]
        if kv_vanne_proche is not None:
            proche.append(KvElement(kv_vanne_proche, name="vanne d'équilibrage"))
        net.add_branch("proche", "depart", "retour", proche)
        net.add_branch("eloigne", "depart", "retour",
                       [KvElement(1.5 / 0.25 ** 0.5, name="départ éloigné (25 kPa à 1,5 m3/h)")])
        return net.solve()

    for titre, kv in [("sans vanne", None), ("vanne Kv 3,64", 3.64)]:
        r = collecteur(kv)
        q = {b: r.flows[b] * 3.6 for b in ("proche", "eloigne")}
        print(f"{titre:14s}: proche {q['proche']:.2f} m3/h, éloigné {q['eloigne']:.2f} m3/h, "
              f"dP collecteur {r.branch_dp['eloigne'] / 1000:.1f} kPa, convergé {r.converged}")

Sortie réelle :

.. code-block:: text

   sans vanne    : proche 1.92 m3/h, éloigné 1.08 m3/h, dP collecteur 13.1 kPa, convergé True
   vanne Kv 3,64 : proche 1.50 m3/h, éloigné 1.50 m3/h, dP collecteur 25.1 kPa, convergé True

Lecture :

* **Sans équilibrage, le départ proche prend 64 % du débit** et l'éloigné
  reste à 72 % de son besoin. La répartition est un **résultat** du solveur,
  pas une donnée.
* **Une vanne de Kv 3,64 sur le départ proche rétablit 1,5 / 1,5 m³/h** : c'est
  exactement le Kv calculé dans :doc:`TA_valve` pour dissiper les
  17 kPa d'écart. Le choix du diamètre et de la position de la vanne se fait
  sur cette page.
* **Le collecteur doit fournir 25,1 kPa au lieu de 13,1** : équilibrer ne
  supprime pas de perte, il impose à la pompe la pression du départ le plus
  défavorable. C'est cette hauteur qui sert à choisir la pompe.
* **À partir de trois départs**, laissez :doc:`equilibrage_reseau` chercher les
  réglages.

.. figure:: ../images/004_solveur_nodal_equilibrage.svg
   :alt: Débits des deux départs et pression du collecteur selon le Kv de la vanne d'équilibrage
   :align: center
   :width: 652px

   Même réseau, vanne du départ proche de Kv 20 à Kv 2. Tirets : Kv 3,64, où les deux départs
   reçoivent 1,5 m³/h. Une vanne trop ouverte (Kv 10 : 1,83 / 1,17 m³/h) n'équilibre presque rien ;
   trop fermée (Kv 2 : 1,15 / 1,85 m³/h), elle renverse le déséquilibre et monte la pression du
   collecteur à 38,1 kPa.

Paramètres à personnaliser (solveur nodal)
------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 26 30 44

   * - Grandeur
     - Valeur à saisir
     - Effet sur le résultat
   * - ``HydraulicNetwork(fluid, T_K, P_ref)``
     - fluide CoolProp, température, pression de référence (ou ``rho`` /
       ``mu`` imposés)
     - Fixe masse volumique et viscosité de tout le réseau.
   * - ``add_node(nom, fixed_pressure=…, demand=…)``
     - au moins **un** nœud à pression imposée ; ``demand`` en kg/s
       (> 0 soutiré, < 0 injecté)
     - Les pressions des autres nœuds sont des résultats.
   * - ``add_branch(nom, amont, aval, [éléments], fixed_flow=…)``
     - une liste d'éléments en série (``PipeElement``, ``KvElement``,
       ``LocalLossElement``, ``PumpElement``…), jamais vide
     - Les débits de branche sont des résultats, sauf ``fixed_flow``. Pour choisir la
       courbe d'une pompe : :doc:`pompe_reseau`. Vannes automatiques, buses et fuites :
       :doc:`vannes_regulation_reseau`. Puissances et températures : :doc:`temperatures_reseau`.
   * - ``solve(initial_flow, tol, max_iter)``
     - défauts 0,5 kg/s, 1e-8, 500
     - Rend un ``NetworkResult`` : ``flows``, ``pressures``, ``branch_dp``,
       ``breakdown`` (perte par élément), ``converged``, ``residual_max``.

Cas limites refusés (solveur nodal)
-----------------------------------

.. code-block:: python

    # à la suite : réseaux refusés
    cas = []
    net = HydraulicNetwork(fluid="water")
    net.add_node("a", fixed_pressure=3.0e5)
    net.add_node("b")
    try:
        net.add_branch("vide", "a", "b", [])                  # branche sans élément
    except ValueError as erreur:
        print("branche vide      refusée :", erreur)

    net = HydraulicNetwork(fluid="water")
    net.add_node("a", demand=-0.5)
    net.add_node("b", demand=0.5)
    net.add_branch("t", "a", "b", [KvElement(5.0)])
    try:
        net.solve()                                          # aucune pression imposée
    except ValueError as erreur:
        print("sans référence    refusé  :", str(erreur)[:80])

Sortie réelle :

.. code-block:: text

   branche vide      refusée : la branche 'vide' n'a aucun element
   sans référence    refusé  : aucun noeud a pression imposee : le niveau de pression est indetermine (ajouter

.. _validation_solveur_nodal_crane:

Validation chiffrée : coefficients en série et en parallèle (Crane éq. 6-24)
----------------------------------------------------------------------------

**Résultat.** Le solveur nodal retrouve exactement la perte de charge et la
répartition des débits calculées à la main par les règles de Crane.

**Source** (relue le 08/12/2026) : Crane Co., *Flow of Fluids through Valves,
Fittings and Pipe*, Technical Paper No. 410, 2009, **éq. 6-24, p. 6-5** : en série
1/Cv_tot² = Σ 1/Cv_i², en parallèle Cv_tot = Σ Cv_i (mêmes relations en Kv).

.. code-block:: python

   import math
   from ThermodynamicCycles.Hydraulic.network import HydraulicNetwork, KvElement

   # Crane TP-410 (2009), éq. 6-24, p. 6-5 : coefficients en série et en parallèle,
   #   série     1/Cv_tot² = Σ 1/Cv_i²
   #   parallèle Cv_tot    = Σ Cv_i
   # (mêmes relations en Kv). Montage : branche A = Kv 5 puis Kv 8 en série,
   # branche B = Kv 6, A et B en parallèle, 10 m³/h d'eau à 20 °C.
   KV_A = 1 / math.sqrt(1 / 5**2 + 1 / 8**2)
   KV_TOT = KV_A + 6
   Q = 10.0                                   # m³/h
   net = HydraulicNetwork(fluid="water", T_K=293.15)
   RHO = net.rho                              # kg/m³, eau à 20 °C (CoolProp)
   net.add_node("amont", demand=-Q * RHO / 3600)
   net.add_node("aval", fixed_pressure=3.0e5)
   net.add_branch("A", "amont", "aval", [KvElement(5), KvElement(8)])
   net.add_branch("B", "amont", "aval", [KvElement(6)])
   r = net.solve()

   dp_modele = r.branch_dp["B"]
   dp_crane = (Q / KV_TOT) ** 2 * 1e5          # définition du Kv : m³/h d'eau sous 1 bar
   qa = r.flows["A"] * 3600 / RHO
   print(f"Kv équivalent (Crane)  : A {KV_A:.3f}, total {KV_TOT:.3f}")
   print(f"dP amont-aval : Crane {dp_crane:.0f} Pa / solveur {dp_modele:.0f} Pa")
   print(f"débit branche A : Crane {Q * KV_A / KV_TOT:.3f} m³/h / solveur {qa:.3f} m³/h")
   print(f"convergé {r.converged}")

Sortie réelle :

.. code-block:: text

   Kv équivalent (Crane)  : A 4.240, total 10.240
   dP amont-aval : Crane 95368 Pa / solveur 95368 Pa
   débit branche A : Crane 4.141 m³/h / solveur 4.141 m³/h
   convergé True

**Pourquoi c'est exact.** Pour des Kv purs, la loi dp = (Q/Kv)²·1 bar donne les
mêmes équations que la règle de Crane ; le solveur ne fait aucune approximation
de plus.

**Piège de la source.** La même page imprime, pour K en parallèle,
1/K_tot = Σ 1/K_i. Avec K ∝ 1/Cv², la règle Cv_tot = Σ Cv_i donne
1/√K_tot = Σ 1/√K_i : se fier à la relation en Cv.

**Limite.** Ce cas ne valide que l'algèbre des Kv (aucun frottement de conduite) ;
les lois de conduite sont validées sur leurs pages (:doc:`perte_pression_lineaire`).

Pièges
------

* **Lisez converged et residual_max** avant d'exploiter un résultat :
  ``converged`` est calculé sur le résidu des équations et peut valoir
  ``False``.
* **Les débits sont en kg/s** (``flows``) ; divisez par la masse volumique
  pour des m³/s. Ci-dessus, la conversion ``× 3,6`` suppose ρ ≈ 1 000 kg/m³.
* **Les ports et le solveur sont deux moteurs** : un composant à ports
  (``StraightPipe``, ``TA_Valve``…) ne s'ajoute pas tel quel à
  ``HydraulicNetwork`` ; on y emploie les éléments du module ``network``
  (``PipeElement``, ``TAValveElement``…), ou une scène de l'IHM, qui fait la
  conversion.
* **Rebrancher un port** dans une chaîne à ports empile les débits : voir
  :doc:`lit_grains` (``detach_port``).


Des réseaux complets, prêts à ouvrir, sont livrés avec l'IHM : voir la liste des
17 scènes en fin de :doc:`index`.

.. admonition:: Validation : Crane TP-410, éq. 6-24 p. 6-5, relue
   :class: validation

   **Source** : Crane TP-410 (2009), éq. 6-24. **Montage** : Kv 5 et 8 en série,
   en parallèle avec Kv 6, 10 m³/h d'eau, résolu par ``HydraulicNetwork``.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Crane (à la main)
        - Solveur
        - Écart
      * - ΔP amont-aval
        - 95 368 Pa
        - 95 368 Pa
        - 0
      * - Débit branche série
        - 4,141 m³/h
        - 4,141 m³/h
        - 0

   **Conclusion.** Validé (détail : :ref:`validation_solveur_nodal_crane`).
