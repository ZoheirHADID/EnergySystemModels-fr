.. _orifice:

Orifice
=======

.. figure:: ../images/schema_orifice.svg
   :alt: Schéma de Orifice : forme, ports et connexions
   :align: center
   :width: 100%

   Forme, ports et raccordement de ``Orifice`` ; paramètres sous leur
   nom de code, avec leur valeur par défaut.

À quoi ça sert
--------------

``Orifice`` donne la perte de charge d'un trou calibré dans une paroi : diaphragme
de réglage ou de limitation de débit, orifice de mesure, trou dans une tôle. Trois
modes, avec ``β = d / D1`` :

* ``orifice_type = "thin"`` (défaut, tôle mince à arête vive) : perte d'Idel'chik
  (*Handbook of Hydraulic Resistance*, 4ᵉ éd., 2008, Diagramme 4.14 p. 259),
  ``ζ = [(1 − β²) + 0,707 √(1 − β²)]²``, valable pour ``Re ≥ 10⁵`` et une épaisseur
  d'au plus 1,5 % du diamètre du trou ;
* ``orifice_type = "crane"`` : perte permanente de Crane, avec le coefficient de
  décharge ``Cd`` que vous donnez ;
* ``orifice_type = "thick"`` avec ``L > d`` : contraction ``0,5 (1 − β²)²`` +
  frottement dans le trou ``f L/d`` + ré-expansion ``(1 − β²)²``.

ζ est rapporté à la vitesse **dans le trou**. En mode mince ou Crane, ``K_pipe``
donne le même coefficient rapporté à la vitesse dans la conduite.

Exemple : trou de 25 mm dans une conduite DN50, 10 m³/h d'eau
-------------------------------------------------------------

.. code-block:: python

    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Connect import Fluid_connect
    from ThermodynamicCycles.Hydraulic import Orifice

    def source(debit_m3h=10.0):
        s = Source.Object()
        s.fluid, s.Ti_degC, s.Pi_bar = "water", 20, 3.0
        s.F_m3h = debit_m3h
        s.calculate()
        return s

    def orifice(d, orifice_type="thin", L=0.002, D1=0.05):
        o = Orifice.Object()
        o.D1, o.d, o.L, o.orifice_type = D1, d, L, orifice_type
        Fluid_connect(o.Inlet, source().Outlet)
        o.calculate()
        return o

    o = orifice(0.025)                        # DN50, trou de 25 mm, tôle de 2 mm
    print(f"V orifice {o.V:.2f} m/s, zeta {o.zeta_total:.4f} (rapporté à V orifice), "
          f"dP {o.delta_P:.0f} Pa")

Sortie réelle :

.. code-block:: text

   V orifice 5.66 m/s, zeta 1.8558 (rapporté à V orifice), dP 29663 Pa

Fiche du modèle
---------------

* **Ports** : ``Inlet``, ``Outlet`` (voir :doc:`../ports_connexions`).
* **Nœud de l'IHM** : « Orifice ».

.. list-table::
   :header-rows: 1
   :widths: 26 26 48

   * - Entrée
     - Défaut
     - Commentaire du code
   * - ``D1``
     - ``0.05``
     - Diamètre amont (m)
   * - ``d``
     - ``0.025``
     - Diamètre orifice (m)
   * - ``L``
     - ``0.002``
     - Épaisseur paroi / longueur orifice (m)
   * - ``orifice_type``
     - ``'thin'``
     - ``'thin'``, ``'thick'`` ou ``'crane'``
   * - ``zeta_model``
     - ``'idelchik'``
     - perte de l'orifice mince : ``'idelchik'`` ou ``'legacy'`` (ancien calcul)
   * - ``Cd``
     - ``None``
     - coefficient de décharge, mode ``'crane'`` seulement

Lignes du ``df`` de sortie : ``fluid``, ``V (m/s)``, ``Re``, ``ζ_total (-)``, ``ΔP (Pa)``, ``P_in (Pa)``, ``P_out (Pa)``.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 22 30 48

   * - Grandeur
     - Valeur à saisir
     - Effet sur le résultat
   * - ``d``
     - diamètre du trou (m), plus petit que ``D1``
     - Premier facteur : passer de 25 à 20 mm triple la perte.
   * - ``D1``
     - diamètre intérieur de la conduite amont (m)
     - Entre dans ``β = d / D1``.
   * - ``orifice_type``
     - ``"thin"``, ``"thick"`` ou ``"crane"``
     - Change la formule (voir ci-dessus) ; toute autre valeur est refusée.
   * - ``Cd``
     - lu sur l'abaque A-21 de Crane, obligatoire avec ``"crane"``
     - Perte permanente de l'orifice de mesure.
   * - ``zeta_model``
     - ``"idelchik"`` (défaut) ; ``"legacy"`` pour retrouver un ancien calcul
     - ``"legacy"`` ne compte que la contraction : perte 6 à 10 fois trop faible.
   * - ``L``
     - épaisseur de la paroi (m) ; le mode épais n'est pris que si ``L > d``
     - Frottement dans le trou en mode épais.

Variante exécutée : diamètre du trou, mince contre épais
--------------------------------------------------------

.. code-block:: python

    # variante : diamètre du trou, orifice mince contre épais (à la suite)
    print("d (mm)  beta   dP mince (Pa)   dP épais L=3d (Pa)   épais / mince")
    for d_mm in [20, 25, 30, 35, 40]:
        d = d_mm / 1000
        mince = orifice(d, "thin")
        epais = orifice(d, "thick", L=3 * d)
        print(f"{d_mm:5d}   {d / 0.05:4.2f}   {mince.delta_P:12.0f}   {epais.delta_P:17.0f}"
              f"   {epais.delta_P / mince.delta_P:10.2f}")

Sortie réelle :

.. code-block:: text

   d (mm)  beta   dP mince (Pa)   dP épais L=3d (Pa)   épais / mince
      20   0.40          86401               43238         0.50
      25   0.50          29663               14306         0.48
      30   0.60          11204                5143         0.46
      35   0.70           4286                1849         0.43
      40   0.80           1500                 610         0.41

* **Un orifice épais perd environ deux fois moins qu'un orifice mince** de même
  trou : le jet se recolle dans le trou. Une tôle percée se calcule donc en mode
  mince, un trou plus long que son diamètre en mode épais.
* **Passer de 25 à 20 mm triple la perte** : 86 kPa sur les 300 kPa disponibles.

Seuls les modes mince et Crane sont contrôlés contre une source
(:ref:`validation_orifice_crane`) ; le mode épais ne l'est pas.

Cas limites : ce qui est refusé, ce qui est averti
--------------------------------------------------

.. code-block:: python

    # à la suite : saisies refusées, et un cas calculé avec un avertissement
    import warnings
    for nom, kw in [("type 'epais' (faute de frappe)", dict(d=0.025, orifice_type="epais", L=0.075)),
                    ("trou plus grand que la conduite", dict(d=0.060)),
                    ("trou de 0 mm", dict(d=0.0)),
                    ("trou de 15 mm", dict(d=0.015)),
                    ("diamètre négatif", dict(d=-0.020)),
                    ("épais mais L < d", dict(d=0.025, orifice_type="thick", L=0.010))]:
        with warnings.catch_warnings(record=True) as avertis:
            warnings.simplefilter("always")
            try:
                print(f"{nom} : dP {orifice(**kw).delta_P:.0f} Pa, averti : {avertis[-1].message}")
            except ValueError as erreur:
                print(f"{nom} : refusé, {erreur}")

Sortie réelle :

.. code-block:: text

   type 'epais' (faute de frappe) : refusé, orifice_type 'epais' inconnu ; attendu 'thin', 'thick' ou 'crane'
   trou plus grand que la conduite : refusé, orifice : 0 < d <= D1 requis, reçu d = 0.06 et D1 = 0.05 m
   trou de 0 mm : refusé, orifice : 0 < d <= D1 requis, reçu d = 0.0 et D1 = 0.05 m
   trou de 15 mm : refusé, orifice : perte de charge 3.096 bar >= pression amont 3 bar (absolue) ; ce debit ne passe pas dans d = 0.015 m
   diamètre négatif : refusé, orifice : 0 < d <= D1 requis, reçu d = -0.02 et D1 = 0.05 m
   épais mais L < d : dP 29663 Pa, averti : orifice 'thick' avec L = 0.01 m <= d = 0.025 m : calcule comme un orifice mince

Pièges
------

* **Un trou trop petit pour le débit arrête le calcul.** À 10 m³/h, un trou de
  15 mm perdrait 310 kPa, plus que les 300 kPa de l'amont : le refus donne les deux
  pressions. Agrandissez le trou, ou baissez le débit.
* **Une paroi plus mince que le trou** (``L < d``) fait retomber le mode épais sur
  le mode mince, avec un avertissement.
* **Au-dessous de Re = 10⁵**, la formule sort de son domaine, sans message : lisez
  ``Re`` dans le ``df`` (88 000 pour le trou de 40 mm ci-dessus).
* **ζ est rapporté à la vitesse dans le trou**, pas à celle de la conduite :
  ne le mélangez pas avec un ζ de catalogue rapporté à la conduite.

.. _validation_orifice_crane:

Validation chiffrée : l'exemple 7-12 de Crane
---------------------------------------------

**Source.** Crane Co., *Flow of Fluids Through Valves, Fittings and Pipe*, Technical
Paper No. 410, éd. 2009, **Example 7-12, p. 7-7** (relu le 08/12/2026) : diamètre
d'un orifice mince à placer dans une conduite 12" Sch. 40 (d = 11,938 in) pour
limiter l'eau à 10 ft/s. Étape 7 : perte permanente de l'orifice, rapportée à la
vitesse dans la conduite,

    K = [ √(1 − β⁴(1 − Cd²)) / (Cd β²) − 1 ]²,  avec Cd = C √(1 − β⁴),

C étant lu sur l'abaque A-21. Étapes 8 à 10 : trois essais de β avec leur Cd et
leur K publiés.

**Montage.** ``Orifice`` avec ``orifice_type = "crane"`` ; ``Cd`` est une **donnée** à saisir (lue sur l'abaque A-21, sans
valeur par défaut : un oubli lève ``ValueError``). ``K_pipe`` publie K rapporté à
la conduite. Le défaut ``"thin"`` est calculé aux mêmes β, sans ``Cd``.

.. code-block:: python

   import math
   from ThermodynamicCycles.Source import Source
   from ThermodynamicCycles.Connect import Fluid_connect, reset_network
   from ThermodynamicCycles.Hydraulic import Orifice

   # Crane TP-410 (2009), Example 7-12 p. 7-7 : orifice mince centré dans une conduite
   # 12" Sch. 40 (d = 11,938 in), eau à 60 °F, 10 ft/s dans la conduite.
   # Étapes 8 à 10 : (beta, Cd lu via l'abaque A-21, K publié rapporté à la conduite)
   D = 11.938 * 0.0254
   ETAPES = [(0.70, 0.6102, 4.34), (0.65, 0.6073, 7.14), (0.67, 0.6094, 5.84)]
   debit = math.pi * D**2 / 4 * 3.048 * 3600          # 10 ft/s -> m3/h

   def orifice(beta, type_, Cd=None):
       reset_network()
       s = Source.Object()
       s.fluid, s.Ti_degC, s.Pi_bar, s.F_m3h = "water", (60 - 32) / 1.8, 2.0, debit
       s.calculate()
       o = Orifice.Object()
       o.D1, o.d, o.orifice_type = D, beta * D, type_
       if Cd is not None:
           o.Cd = Cd
       Fluid_connect(o.Inlet, s.Outlet)
       o.calculate()
       return o

   print("beta   Cd       K publié   K 'crane'   écart")
   for beta, cd, k in ETAPES:
       o = orifice(beta, "crane", cd)
       print(f"{beta:.2f}  {cd:.4f}   {k:6.2f}     {o.K_pipe:7.3f}   {(o.K_pipe / k - 1) * 100:+.2f} %")
   o = orifice(0.67, "crane", 0.6094)
   print(f"perte à beta 0,67 : {o.delta_P / 1000:.1f} kPa")
   print("beta   K publié   K défaut 'thin'   écart")
   for beta, cd, k in ETAPES:
       o = orifice(beta, "thin")
       print(f"{beta:.2f}   {k:6.2f}      {o.K_pipe:7.3f}       {(o.K_pipe / k - 1) * 100:+.1f} %")

Sortie réelle :

.. code-block:: text

   beta   Cd       K publié   K 'crane'   écart
   0.70  0.6102     4.34       4.336   -0.10 %
   0.65  0.6073     7.14       7.136   -0.06 %
   0.67  0.6094     5.84       5.838   -0.04 %
   perte à beta 0,67 : 27.1 kPa
   beta   K publié   K défaut 'thin'   écart
   0.70     4.34        4.290       -1.2 %
   0.65     7.14        6.962       -2.5 %
   0.67     5.84        5.745       -1.6 %

.. list-table:: Synthèse
   :header-rows: 1
   :widths: 34 22 22 22

   * - Réglage
     - Publié
     - Modèle
     - Écart
   * - ``"crane"``, trois β (étapes 8-10)
     - 4,34 ; 7,14 ; 5,84
     - 4,336 ; 7,136 ; 5,838
     - **≤ 0,10 %**
   * - ``"thin"`` (défaut), trois β
     - 4,34 ; 7,14 ; 5,84
     - 4,290 ; 6,962 ; 5,745
     - **≤ 2,5 %**

**Ce que les chiffres disent.**

- L'option ``"crane"`` retrouve les trois K de l'exemple à l'arrondi de
  l'ouvrage près (deux décimales).
- Le défaut ``"thin"`` les retrouve à 2,5 % près, sans ``Cd`` à fournir : deux
  ouvrages indépendants, Idel'chik et Crane, donnent donc la même perte.
- La formule imprimée au Diagramme 4.14 porte un exposant 0,375 qui ne redonne pas
  la table de la même page. La bibliothèque emploie l'exposant 0,5, qui la suit à
  3,3 % près (4 % à F0/F1 = 0,95).

**Conclusion.** Prenez le défaut ``"thin"`` si vous n'avez pas le ``Cd`` ; prenez
``"crane"`` avec le ``Cd`` de l'abaque A-21 si vous l'avez. La table d'Idel'chik est
vérifiée par ``test/Reference/test_vb8_9_10_defauts.py``.

Voir :doc:`index` pour la liste de tous les modèles hydrauliques.

.. admonition:: Validation : Crane TP-410, Example 7-12 p. 7-7, relu
   :class: validation

   **Source** : Crane Co., *Flow of Fluids*, TP-410, éd. 2009, Example 7-12, p. 7-7,
   étapes 7 à 10. **Montage** : ``orifice_type = "crane"``, Cd de l'abaque A-21 ;
   puis le défaut ``"thin"``, sans Cd (Idel'chik 2008, Diagramme 4.14 p. 259).

   .. list-table::
      :header-rows: 1

      * - β
        - K publié
        - Modèle
        - Écart
      * - 0,70
        - 4,34
        - 4,336
        - −0,10 %
      * - 0,67
        - 5,84
        - 5,838
        - −0,04 %
      * - 0,67, défaut ``thin``
        - 5,84
        - 5,745
        - −1,6 %

   **Conclusion.** Validé avec l'option ``crane`` et avec le défaut ``thin`` (détail :
   :ref:`validation_orifice_crane`).
