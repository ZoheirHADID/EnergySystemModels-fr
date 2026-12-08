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
de réglage ou de limitation de débit, orifice de mesure, trou dans une tôle. Deux
modes :

* ``orifice_type = "thin"`` (défaut, tôle mince) : ``ζ = 0,5 (1 − β²)² + 0,5/Re``,
  avec ``β = d / D1`` ;
* ``orifice_type = "thick"`` avec ``L > d`` : contraction ``0,5 (1 − β²)²`` +
  frottement dans le trou ``f L/d`` + ré-expansion ``(1 − β²)²``.

ζ est rapporté à la vitesse **dans le trou**. Lisez la réserve de la variante
avant de dimensionner un diaphragme avec ce modèle.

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

   V orifice 5.66 m/s, zeta 0.2813 (rapporté à V orifice), dP 4496 Pa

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
     - 'thin' ou 'thick'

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
     - Premier facteur : la perte varie à peu près comme ``1/d⁴``.
   * - ``D1``
     - diamètre intérieur de la conduite amont (m)
     - Entre dans ``β = d / D1``.
   * - ``orifice_type``
     - ``"thin"`` ou ``"thick"`` (exactement)
     - Change la formule (voir ci-dessus) ; toute autre valeur donne le mode
       mince.
   * - ``L``
     - épaisseur de la paroi (m) ; le mode épais n'est pris que si ``L > d``
     - Frottement dans le trou en mode épais.

Variante exécutée : diamètre du trou, mince contre épais
--------------------------------------------------------

.. code-block:: python

    # variante : diamètre du trou, orifice mince contre épais (à la suite)
    print("d (mm)  beta   dP mince (Pa)   dP épais L=3d (Pa)   épais / mince")
    for d_mm in [15, 20, 25, 30, 35]:
        d = d_mm / 1000
        mince = orifice(d, "thin")
        epais = orifice(d, "thick", L=3 * d)
        print(f"{d_mm:5d}   {d / 0.05:4.2f}   {mince.delta_P:12.0f}   {epais.delta_P:17.0f}"
              f"   {epais.delta_P / mince.delta_P:10.2f}")

Sortie réelle :

.. code-block:: text

   d (mm)  beta   dP mince (Pa)   dP épais L=3d (Pa)   épais / mince
      15   0.30          51066              159115         3.12
      20   0.40          13768               43238         3.14
      25   0.50           4496               14306         3.18
      30   0.60           1579                5143         3.26
      35   0.70            541                1849         3.42

.. warning::

   **Le mode mince omet la perte de ré-expansion du jet.** Sa formule ne garde
   que le terme de contraction ``0,5 (1 − β²)²``, alors que le mode épais
   ajoute ``(1 − β²)²`` pour la ré-expansion. Résultat : un orifice épais sort
   **trois fois plus résistant** qu'un orifice mince de même trou, alors qu'un
   orifice à paroi mince, où le jet ne se recolle pas, est normalement le plus
   pénalisant des deux. Le docstring annonce une formule de Hooper que le code
   n'applique pas. Pour un diaphragme de réglage ou de mesure, confrontez le
   résultat à une source (diagrammes des diaphragmes d'Idel'chik, norme de
   l'organe de mesure) avant de dimensionner ; l'écart est consigné dans
   ``BUGS_LIB.md``.

Cas limites : aucun n'est refusé
--------------------------------

.. code-block:: python

    # à la suite : aucune saisie n'est refusée
    for nom, kw in [("type 'epais' (faute de frappe)", dict(d=0.025, orifice_type="epais", L=0.075)),
                    ("épais mais L < d", dict(d=0.025, orifice_type="thick", L=0.010)),
                    ("trou plus grand que la conduite", dict(d=0.060)),
                    ("trou de 0 mm", dict(d=0.0)),
                    ("diamètre négatif", dict(d=-0.020))]:
        o = orifice(**kw)
        print(f"{nom:32s}: dP {o.delta_P:6.0f} Pa")

Sortie réelle :

.. code-block:: text

   type 'epais' (faute de frappe)  : dP   4496 Pa
   épais mais L < d                : dP   4496 Pa
   trou plus grand que la conduite : dP     47 Pa
   trou de 0 mm                    : dP      0 Pa
   diamètre négatif                : dP  13767 Pa

Pièges
------

* **Un trou fermé (d = 0) donne une perte nulle**, au lieu d'un débit
  impossible : le modèle ne vérifie aucune dimension.
* **Une faute de frappe sur le type** (``"epais"``) ou une paroi plus mince que
  le trou font retomber silencieusement sur le mode mince.
* **Un trou plus grand que la conduite** (β > 1) est calculé sans message
  (47 Pa ci-dessus).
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

**Montage.** ``Orifice`` avec ``orifice_type = "crane"`` (option ajoutée le
08/12/2026) ; ``Cd`` est une **donnée** à saisir (lue sur l'abaque A-21, sans
valeur par défaut : un oubli lève ``ValueError``). ``K_pipe`` publie K rapporté à
la conduite. Le défaut ``"thin"`` est calculé au même β pour comparaison.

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
   mince = orifice(0.67, "thin")
   print(f"défaut 'thin' à beta 0,67 : K conduite = {mince.zeta_total / 0.67**4:.3f} "
         f"({(mince.zeta_total / 0.67**4 / 5.84 - 1) * 100:+.0f} %)")

Sortie réelle :

.. code-block:: text

   beta   Cd       K publié   K 'crane'   écart
   0.70  0.6102     4.34       4.336   -0.10 %
   0.65  0.6073     7.14       7.136   -0.06 %
   0.67  0.6094     5.84       5.838   -0.04 %
   perte à beta 0,67 : 27.1 kPa
   défaut 'thin' à beta 0,67 : K conduite = 0.754 (-87 %)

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
   * - ``"thin"`` (défaut), β = 0,67
     - 5,84
     - 0,754
     - **−87 %**

**Ce que les chiffres disent.**

- L'option ``"crane"`` retrouve les trois K de l'exemple à l'arrondi de
  l'ouvrage près (deux décimales).
- Le défaut ``"thin"`` (0,5 (1 − β²)², Hooper) ne compte que la **contraction** ;
  la perte d'un orifice en plaque est surtout due à la **ré-expansion** du jet en
  aval. Il sous-estime donc la perte permanente d'un diaphragme d'un facteur 7 à
  β = 0,67. Écart documenté dans la bibliothèque, défaut conservé pour ne pas
  changer les scènes enregistrées.

**Conclusion.** Validé avec ``orifice_type = "crane"`` et le ``Cd`` de l'abaque
A-21. Pour la perte permanente d'un diaphragme de mesure ou de restriction,
utiliser ce réglage plutôt que le défaut.

Voir :doc:`index` pour la liste de tous les modèles hydrauliques.

.. admonition:: Validation : Crane TP-410, Example 7-12 p. 7-7, relu
   :class: validation

   **Source** : Crane Co., *Flow of Fluids*, TP-410, éd. 2009, Example 7-12, p. 7-7,
   étapes 7 à 10. **Montage** : ``orifice_type = "crane"``, Cd de l'abaque A-21.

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
        - 0,754
        - −87 %

   **Conclusion.** Validé avec l'option ``crane`` (détail :
   :ref:`validation_orifice_crane`).
