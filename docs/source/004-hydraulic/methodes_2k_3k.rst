.. _methodes_k:

Singularité quelconque — méthodes 2K et 3K
==========================================

.. figure:: ../images/schema_methodes_k.svg
   :alt: Schéma de HooperMethod2K : forme, ports et connexions
   :align: center
   :width: 100%

   Forme, ports et raccordement de ``HooperMethod2K`` ; paramètres sous leur
   nom de code, avec leur valeur par défaut.

À quoi ça sert
--------------

Cette page regroupe les outils pour chiffrer un raccord ou un robinet qui n'a
pas de modèle dédié :

* ``crane_valves`` et ``crane_data`` — les coefficients **publiés** de Crane
  (*Technical Paper No. 410*, éd. 2009) : pour un robinet à pleine ouverture,
  ``K = n × f_T``, avec ``n`` lu dans les tables p. A-28 à A-30 selon la
  famille, et ``f_T`` le facteur de frottement en turbulence complète de la
  taille nominale (p. A-27, acier commercial Schedule 40) ;
* ``HooperMethod2K`` (Hooper, 1981 : ``ζ = K1/Re + K∞ (1 + 1/D_pouces)``) et
  ``DarbyMethod3K`` (``ζ = K1/Re + K∞ (1 + Kd / D_pouces^0,3)``) — des
  composants à ports qui font dépendre ζ du Reynolds et de la taille. **Leurs
  coefficients ``K1``, ``K∞``, ``Kd`` sont à saisir** pour le raccord visé,
  depuis la publication d'origine : les valeurs par défaut n'ont pas de source
  (voir les pièges).

Exemple : coefficients Crane des robinets en DN50 (2")
------------------------------------------------------

.. code-block:: python

    from ThermodynamicCycles.Hydraulic import crane_valves, crane_data

    NPS = 2                                          # diamètre nominal en pouces (DN50)
    f_T = crane_data.friction_factor_turbulent(NPS)  # Crane TP-410 p. A-27
    print(f"f_T({NPS}\") = {f_T}")
    for famille in ["ball", "gate", "globe_y", "swing_check", "globe_z", "lift_check"]:
        n = crane_valves.n_factor(famille)
        print(f"{famille:12s} K = {n:3d} x f_T = {crane_valves.zeta(famille, NPS):6.3f}")

Sortie réelle :

.. code-block:: text

   f_T(2") = 0.019
   ball         K =   3 x f_T =  0.057
   gate         K =   8 x f_T =  0.152
   globe_y      K =  55 x f_T =  1.045
   swing_check  K = 100 x f_T =  1.900
   globe_z      K = 340 x f_T =  6.460
   lift_check   K = 600 x f_T = 11.400

Familles disponibles : robinet à tournant sphérique (``ball``), robinet-vanne
(``gate``), robinet à soupape droit (``globe_z``) ou incliné (``globe_y``),
clapets à battant (``swing_check``) et à soulèvement (``lift_check``). Les
papillons et clapets à disque inclinable ont leurs propres fonctions
(``butterfly_zeta``, ``tilting_check_zeta``). ``crane_valves.citation(famille)``
rend la page et la figure exactes de la source.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 30 46

   * - Grandeur
     - Valeur à saisir
     - Effet sur le résultat
   * - ``famille`` (``crane_valves.zeta``)
     - l'une des familles listées ci-dessus
     - Fixe ``n`` : de 3 (sphérique) à 600 (clapet à soulèvement).
   * - ``nps_inch``
     - taille nominale en **pouces**, dans les plages de la table A-27
     - Fixe ``f_T`` : K baisse légèrement quand la taille augmente.
   * - ``K1``, ``K_inf`` (et ``Kd`` pour 3K)
     - coefficients publiés du raccord (Hooper 1981, Darby)
     - Sans eux, les composants 2K / 3K ne calculent qu'un ζ arbitraire.
   * - ``D_in_pouces`` et ``d_hyd``
     - **la même** taille, l'une en pouces, l'autre en mètres
     - Le modèle ne vérifie pas leur cohérence.

Variante exécutée : ce que coûte chaque robinet
-----------------------------------------------

À 10 m³/h d'eau dans un DN50 (diamètre intérieur Schedule 40 : 52,5 mm), et K
du robinet à soupape selon la taille :

.. code-block:: python

    # variante : perte de charge de chaque robinet sur 10 m3/h d'eau en DN50 (à la suite)
    import math
    rho, Q, d = 998.0, 10.0 / 3600, 0.0525           # eau, m3/s, diamètre intérieur Sch40 2"
    V = Q / (math.pi * d ** 2 / 4)
    print(f"V = {V:.2f} m/s")
    for famille in ["ball", "gate", "globe_y", "swing_check", "globe_z", "lift_check"]:
        K = crane_valves.zeta(famille, NPS)
        print(f"{famille:12s} dP = {K * rho * V ** 2 / 2:7.0f} Pa")
    for nps in [1, 4, 8, 12]:
        print(f"robinet à soupape droit {nps:2d}\" : K = {crane_valves.zeta('globe_z', nps):5.2f}")

Sortie réelle :

.. code-block:: text

   V = 1.28 m/s
   ball         dP =      47 Pa
   gate         dP =     125 Pa
   globe_y      dP =     859 Pa
   swing_check  dP =    1561 Pa
   globe_z      dP =    5308 Pa
   lift_check   dP =    9367 Pa
   robinet à soupape droit  1" : K =  7.48
   robinet à soupape droit  4" : K =  5.44
   robinet à soupape droit  8" : K =  4.76
   robinet à soupape droit 12" : K =  4.42

Lecture : sur le même débit, un robinet à soupape droit perd 110 fois plus
qu'un robinet à tournant sphérique (5,3 kPa contre 47 Pa) ; un clapet à
soulèvement, 200 fois plus. Remplacer des robinets d'isolement à soupape par
des robinets sphériques sur une boucle est une économie de pompage directe.

Cas limites refusés
-------------------

.. code-block:: python

    # à la suite : saisies refusées
    for famille, nps in [("vanne", 2), ("gate", 100)]:
        try:
            crane_valves.zeta(famille, nps)
        except ValueError as erreur:
            print(f"({famille!r}, {nps}) refusé : {str(erreur)[:90]}")

Sortie réelle :

.. code-block:: text

   ('vanne', 2) refusé : unknown Crane valve family 'vanne'. Known families: ball, gate, globe_y, globe_z, lift_che
   ('gate', 100) refusé : nominal size 100" is not tabulated in Crane TP-410 p. A-27 (the table is piecewise constan

Pièges
------

.. code-block:: python

    # à la suite : la méthode 2K avec ses coefficients par défaut
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Connect import Fluid_connect
    from ThermodynamicCycles.Hydraulic import HooperMethod2K

    src = Source.Object()
    src.fluid, src.Ti_degC, src.Pi_bar, src.F_m3h = "water", 20, 3.0, 10.0
    src.calculate()
    H = HooperMethod2K.Object()                      # K1 = 0,5 ; K_inf = 0,3 par défaut
    Fluid_connect(H.Inlet, src.Outlet)
    H.calculate()
    print(f"défauts : K1 = {H.K1}, K_inf = {H.K_inf}, D_in = {H.D_in_pouces} -> zeta = {H.zeta:.4f}")
    H.D_in_pouces = 8.0                              # incohérent avec d_hyd = 0,05 m
    H.calculate()
    print(f"D_in = 8 pouces pour d_hyd = {H.d_hyd} m : zeta = {H.zeta:.4f} (accepté)")

Sortie réelle :

.. code-block:: text

   défauts : K1 = 0.5, K_inf = 0.3, D_in = 2.0 -> zeta = 0.4500
   D_in = 8 pouces pour d_hyd = 0.05 m : zeta = 0.3375 (accepté)

* **Les coefficients par défaut de HooperMethod2K et DarbyMethod3K n'ont pas
  de source** : avec ``K1 = 0,5``, le terme visqueux est négligeable à tout
  Reynolds réaliste, et ζ = 0,45 ne correspond à aucun raccord identifié.
  Saisissez ``K1`` et ``K_inf`` de la publication pour votre raccord.
* **D_in_pouces et d_hyd sont indépendants** : un DN50 déclaré à 8 pouces
  passe sans message et change ζ de 25 %.
* **Crane ne vaut qu'à pleine ouverture** (``beta = 1``) et en turbulence
  complète : pour une vanne partiellement fermée ou un robinet à passage
  réduit, les formules de la p. A-27 ne sont pas implémentées.

.. _validation_2k_3k:

Validation : ce qui est vérifié pour 2K et 3K, et ce qui ne l'est pas
----------------------------------------------------------------------

**Les publications d'origine ne sont pas détenues.** Hooper (*Chemical
Engineering*, 17 août 1981) et Darby (1999), ni le Perry qui reproduit leurs
constantes, ne figurent dans la bibliothèque de référence (recherche du
08/12/2026). Aucune valeur n'en est donc citée ici, et **aucune constante K1 /
K∞ / Kd n'est fournie par la bibliothèque** : c'est l'utilisateur qui les saisit.

**Ce qui peut être vérifié : la formule.** On la recoupe contre une
implémentation **indépendante**, la bibliothèque ``fluids`` (C. Bell, version
1.3.1), qui porte les tables de constantes de Hooper et de Darby. Ce n'est pas une
validation par un cas publié : c'est la preuve que les deux modèles appliquent
la même formule qu'un code tiers, aux mêmes constantes.

**Montage.** Coude à 90° soudé, R/D = 1, DN50 (2"), eau à 20 °C, débit de 0,01 à
10 kg/s pour balayer Re de 240 (laminaire, où le terme K1/Re domine) à 2,4·10⁵.

.. code-block:: python

   from fluids.fittings import Hooper, Darby, Hooper2K, Darby3K
   from ThermodynamicCycles.Source import Source
   from ThermodynamicCycles.Hydraulic import HooperMethod2K, DarbyMethod3K
   from ThermodynamicCycles.Connect import Fluid_connect

   NOM_H = "Elbow, 90°, Standard (R/D = 1), Flanged/welded"   # coude 90° soudé, R/D = 1
   NOM_D = "Elbow, 90°, flanged, welded, bends, (r/D = 1)"   # le même, nommé par Darby
   K1_H, KINF_H = Hooper[NOM_H]
   K1_D, KI_D, KD_D = Darby[NOM_D]
   print(f"Constantes reprises de fluids : Hooper K1 = {K1_H}, K∞ = {KINF_H} ; "
         f"Darby K1 = {K1_D}, Ki = {KI_D}, Kd = {KD_D}")

   def singularite(classe, debit, **constantes):
       src = Source.Object()
       src.fluid = "water"; src.Pi_bar = 3.0; src.Ti_degC = 20; src.F = debit
       src.calculate()
       s = classe.Object()
       Fluid_connect(s.Inlet, src.Outlet)
       s.d_hyd = 0.0525           # m : DN50, schedule 40 (52,5 mm intérieur)
       s.D_in_pouces = 2.0
       for k, v in constantes.items():
           setattr(s, k, v)
       s.calculate()
       return s

   print("  débit kg/s     Re     2K modèle  2K fluids    3K modèle  3K fluids")
   for F in (0.01, 0.1, 1.0, 10.0):
       h = singularite(HooperMethod2K, F, K1=K1_H, K_inf=KINF_H)
       d = singularite(DarbyMethod3K, F, K1=K1_D, K_inf=KI_D, Kd=KD_D)
       print(f"  {F:8.2f}  {h.Re:9.0f}   {h.zeta:8.4f}  {Hooper2K(Di=2.0, Re=h.Re, K1=K1_H, Kinfty=KINF_H):8.4f}"
             f"     {d.zeta:8.4f}  {Darby3K(NPS=2.0, Re=d.Re, K1=K1_D, Ki=KI_D, Kd=KD_D):8.4f}")

Sortie réelle :

.. code-block:: text

   Constantes reprises de fluids : Hooper K1 = 800.0, K∞ = 0.25 ; Darby K1 = 800.0, Ki = 0.091, Kd = 4.0
     débit kg/s     Re     2K modèle  2K fluids    3K modèle  3K fluids
         0.01        242     3.6787    3.6787       3.6904    3.6904
         0.10       2422     0.7054    0.7054       0.7170    0.7170
         1.00      24215     0.4080    0.4080       0.4197    0.4197
        10.00     242150     0.3783    0.3783       0.3900    0.3900

**Ce que les chiffres disent.** Les deux modèles rendent le coefficient de
``fluids`` **à 10⁻⁴ près** sur quatre décades de Reynolds : la formule est
correctement appliquée. Le même coude coûte 3,7 en laminaire et 0,38 en
turbulent : c'est tout l'intérêt de ces méthodes par rapport à un K constant.

**Piège.** La documentation de ``fluids`` définit le diamètre de Hooper comme le
diamètre **intérieur** en pouces, et celui de Darby comme le diamètre
**nominal** ; les deux modèles appellent ``D_in_pouces`` un « diamètre
nominal ». En DN50 série 40 (2,067" intérieur), l'écart sur le terme turbulent
de Hooper est de 1,1 %. À trancher sur la publication de Hooper, non détenue.

**Conclusion.** Formules 2K et 3K **conformes** à une implémentation
indépendante ; **non validées** contre les publications d'origine, absentes de
la bibliothèque — sources à fournir. Les coefficients Crane de la même page
sont, eux, validés page à page : :doc:`vanne_isolement`, :doc:`vanne_soupape`,
:doc:`vanne_boule`, :doc:`clapet_anti_retour`, :doc:`vanne_papillon`.

Fiches des modèles
------------------

``HooperMethod2K`` — Singularité hydraulique utilisant la méthode 2K de Hooper.

.. code-block:: python

   from ThermodynamicCycles.Hydraulic import HooperMethod2K
   modele = HooperMethod2K.Object()

* **Ports** : ``Inlet``, ``Outlet`` (voir :doc:`../ports_connexions`).
* **Nœud de l'IHM** : « Singularité Hooper 2K ».

.. list-table::
   :header-rows: 1
   :widths: 26 26 48

   * - Entrée
     - Défaut
     - Commentaire du code
   * - ``d_hyd``
     - ``0.05``
     - Diamètre hydraulique (m)
   * - ``D_in_pouces``
     - ``2.0``
     - Diamètre nominal en pouces
   * - ``K1``
     - ``0.5``
     - Coefficient régime laminaire (augmente perte à faible Re)
   * - ``K_inf``
     - ``0.3``
     - Coefficient régime turbulent asymptotique

Lignes du ``df`` de sortie : ``fluid``, ``V (m/s)``, ``Re``, ``ζ (-)``, ``ΔP (Pa)``, ``P_in (Pa)``, ``P_out (Pa)``.

``DarbyMethod3K`` — Singularité hydraulique utilisant la méthode 3K de Darby.

.. code-block:: python

   from ThermodynamicCycles.Hydraulic import DarbyMethod3K
   modele = DarbyMethod3K.Object()

* **Ports** : ``Inlet``, ``Outlet`` (voir :doc:`../ports_connexions`).
* **Nœud de l'IHM** : « Singularité Darby 3K ».

.. list-table::
   :header-rows: 1
   :widths: 26 26 48

   * - Entrée
     - Défaut
     - Commentaire du code
   * - ``d_hyd``
     - ``0.05``
     - Diamètre hydraulique (m)
   * - ``D_in_pouces``
     - ``2.0``
     - Diamètre nominal en pouces
   * - ``K1``
     - ``0.5``
     - Coefficient régime laminaire
   * - ``K_inf``
     - ``0.3``
     - Coefficient régime turbulent asymptotique
   * - ``Kd``
     - ``1.0``
     - Coefficient de correction géométrique

Lignes du ``df`` de sortie : ``fluid``, ``V (m/s)``, ``Re``, ``ζ (-)``, ``ΔP (Pa)``, ``P_in (Pa)``, ``P_out (Pa)``.

``crane_valves`` — Crane TP-410 resistance coefficients for valves: K = n * f_T.

.. code-block:: python

   import ThermodynamicCycles.Hydraulic.crane_valves

* **Fonctions publiques** : ``butterfly_n_factor``, ``butterfly_zeta``, ``citation``, ``n_factor``, ``zeta``.

``crane_data`` — Crane TP-410 friction data: turbulent friction factor f_T and absolute roughness.

.. code-block:: python

   import ThermodynamicCycles.Hydraulic.crane_data

* **Fonctions publiques** : ``absolute_roughness``, ``friction_factor_source``, ``friction_factor_table``, ``friction_factor_turbulent``, ``list_materials``, ``material_info``, ``roughness_source``.

Voir :doc:`index` pour la liste de tous les modèles hydrauliques.

.. admonition:: Validation : Crane validé ; 2K et 3K recoupés, sans publication détenue
   :class: validation

   - **Coefficients Crane** (``crane_valves``, ``crane_data``) : Crane TP-410
     éd. 2009, p. A-26 à A-29, relus ; modèle à écart nul (pages des robinets).
   - **2K (Hooper 1981) et 3K (Darby 1999)** : publications non détenues. Formules
     recoupées contre ``fluids`` 1.3.1 : écart < 10⁻⁴ sur ζ de Re = 240 à 2,4·10⁵
     (:ref:`validation_2k_3k`).

   **Conclusion.** Les formules sont conformes ; la validation contre les cas
   publiés de Hooper et de Darby reste à faire, sources à fournir.
