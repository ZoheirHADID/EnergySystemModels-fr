.. _screen_grid:

Grille et plaque perforée
=========================

.. figure:: ../images/schema_screengrid.svg
   :alt: Schéma de ScreenGrid : forme, ports et connexions
   :align: center
   :width: 100%

   Forme, ports et raccordement de ``ScreenGrid`` ; paramètres sous leur
   nom de code, avec leur valeur par défaut.

.. figure:: ../images/schema_thickgridplate.svg
   :alt: Schéma de ThickGridPlate : forme, ports et connexions
   :align: center
   :width: 100%

   Forme, ports et raccordement de ``ThickGridPlate`` ; paramètres sous leur
   nom de code, avec leur valeur par défaut.

À quoi ça sert
--------------

``ScreenGrid`` donne la perte de charge d'un élément à porosité uniforme sur
toute la section : tamis, grillage, tôle perforée mince, filtre à mailles. La
grandeur qui compte est la **porosité** (fraction de surface ouverte).
``ThickGridPlate`` traite une plaque perforée **épaisse**, où la longueur des
trous ajoute du frottement.

Deux modèles coexistent dans ``ScreenGrid`` :

* ``zeta_model = "idelchik"`` — la forme complète d'Idel'chik (*Handbook of
  Hydraulic Resistance*, 4ᵉ éd., diagramme 8.6, p. 634) :
  ``ζ = k0 (1 − φ) + (1/φ − 1)²``, avec ``k0`` l'état de surface du fil ;
* ``zeta_model = "legacy"`` — **le défaut**, conservé pour ne pas changer les
  résultats anciens, qui n'a que le second terme et sous-estime la perte
  (voir la variante).

Exemple : tamis DN100 sur 30 m³/h d'eau
---------------------------------------

.. code-block:: python

    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Connect import Fluid_connect
    from ThermodynamicCycles.Hydraulic import ScreenGrid

    def source(debit_m3h=30.0):
        s = Source.Object()
        s.fluid, s.Ti_degC, s.Pi_bar = "water", 20, 3.0
        s.F_m3h = debit_m3h
        s.calculate()
        return s

    GR = ScreenGrid.Object()
    GR.d_hyd = 0.10                    # DN100
    GR.porosity = 0.6                  # 60 % de surface ouverte
    GR.zeta_model = "idelchik"         # forme complète d'Idel'chik (diagramme 8.6)
    GR.k0 = 1.3                        # fil métallique de surface courante
    Fluid_connect(GR.Inlet, source().Outlet)
    GR.calculate()
    print(f"V = {GR.V:.2f} m/s, Re = {GR.Re:.0f} ({GR.re_regime}), "
          f"zeta = {GR.ksi_loc:.3f}, dP = {GR.delta_P:.0f} Pa")

Sortie réelle :

.. code-block:: text

   V = 1.06 m/s, Re = 105760 (turbulent), zeta = 0.964, dP = 542 Pa

Paramètres à personnaliser (ScreenGrid)
---------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 22 30 48

   * - Grandeur
     - Valeur à saisir
     - Effet sur le résultat
   * - ``zeta_model``
     - ``"idelchik"`` (recommandé) ou ``"legacy"`` (défaut historique)
     - Voir la variante : écart de −14 à −91 % selon la porosité.
   * - ``porosity``
     - fraction de surface ouverte, strictement entre 0 et 1 (fiche du
       tamis ou de la tôle)
     - Premier facteur : ζ est multiplié par 45 entre 0,9 et 0,3.
   * - ``k0``
     - état de surface du fil (Idel'chik éq. 8.3) : 1,0 grillage neuf,
       1,3 fil métallique courant, 2,1 fil de soie
     - Ne compte qu'en mode ``"idelchik"`` ; ce n'est **pas** un facteur
       d'ajustement.
   * - ``shape_factor``
     - facteur global du mode ``"legacy"``
     - Sans effet en mode ``"idelchik"``.
   * - ``d_hyd``
     - diamètre de la conduite où est posé le tamis (m)
     - ``ΔP`` varie comme ``1/d⁴`` à débit donné.

Variante exécutée : porosité, et ce que coûte le modèle par défaut
------------------------------------------------------------------

.. code-block:: python

    # variante : porosité, et écart du modèle par défaut 'legacy' (à la suite)
    print("porosité   zeta idelchik   zeta legacy   écart legacy")
    for phi in [0.3, 0.5, 0.6, 0.8, 0.9]:
        z = {}
        for modele in ["idelchik", "legacy"]:
            GR.porosity, GR.zeta_model = phi, modele
            GR.calculate()
            z[modele] = GR.ksi_loc
        print(f"  {phi:4.2f}      {z['idelchik']:9.3f}     {z['legacy']:9.3f}     "
              f"{z['legacy'] / z['idelchik'] - 1:+6.0%}")

Sortie réelle :

.. code-block:: text

   porosité   zeta idelchik   zeta legacy   écart legacy
     0.30          6.354         5.444       -14%
     0.50          1.650         1.000       -39%
     0.60          0.964         0.444       -54%
     0.80          0.322         0.062       -81%
     0.90          0.142         0.012       -91%

Lecture : le mode ``"legacy"`` oublie le terme ``k0 (1 − φ)``, qui domine
justement aux fortes porosités des grilles réelles : à 80 % de surface
ouverte, il donne une perte cinq fois trop faible. Les écarts mesurés
retombent exactement sur ceux que la bibliothèque déclare dans son code.
**Écrivez toujours** ``zeta_model = "idelchik"`` ; le défaut n'est conservé que
pour ne pas changer d'anciens résultats.

Cas limites refusés
-------------------

.. code-block:: python

    # à la suite : saisies refusées
    for nom, reglage in [("porosité 1,0", dict(porosity=1.0, zeta_model="idelchik")),
                         ("modèle 'borda'", dict(porosity=0.6, zeta_model="borda"))]:
        for attribut, valeur in reglage.items():
            setattr(GR, attribut, valeur)
        try:
            GR.calculate()
        except ValueError as erreur:
            print(f"{nom:15s} refusé : {erreur}")

Sortie réelle :

.. code-block:: text

   porosité 1,0    refusé : porosity doit etre dans ]0.0, 1.0[
   modèle 'borda'  refusé : zeta_model inconnu : 'borda' (attendu 'legacy' ou 'idelchik')

Pièges
------

.. code-block:: python

    # à la suite : faible Reynolds signalé, pas corrigé
    lent = ScreenGrid.Object()
    lent.d_hyd, lent.porosity = 0.10, 0.6
    for modele in ["idelchik", "legacy"]:
        lent.zeta_model = modele
        Fluid_connect(lent.Inlet, source(debit_m3h=0.02).Outlet)
        lent.calculate()
        print(f"{modele:8s}: Re = {lent.Re:.0f}, régime {lent.re_regime}, "
              f"hors domaine {lent.out_of_domain}, zeta = {lent.ksi_loc:.3f}")

Sortie réelle :

.. code-block:: text

   idelchik: Re = 71, régime transition, hors domaine True, zeta = 0.964
   legacy  : Re = 71, régime transition, hors domaine True, zeta = 1.616

* **Le modèle par défaut sous-estime la perte** (variante ci-dessus).
* **À faible Reynolds (< 1 000), la correction n'est pas appliquée, elle est
  signalée** : ``re_regime`` et ``out_of_domain`` le disent, mais ζ reste
  celui de l'écoulement turbulent en mode ``"idelchik"``, car la correction
  d'Idel'chik n'est publiée que sous forme d'abaque. Le mode ``"legacy"``
  applique, lui, un renforcement **sans source** identifiée. Testez
  ``out_of_domain`` avant d'exploiter le résultat.
* **ThickGridPlate** (plaque épaisse) n'a pas de variante sur cette page :
  ses entrées sont dans la fiche ci-dessous.

Fiches des modèles
------------------

``ScreenGrid`` — grille/ecran/perfore uniforme.

.. code-block:: python

   from ThermodynamicCycles.Hydraulic import ScreenGrid
   modele = ScreenGrid.Object()

* **Ports** : ``Inlet``, ``Outlet`` (voir :doc:`../ports_connexions`).
* **Nœud de l'IHM** : « Grille / tamis ».
* **Exceptions levées par le code** : ``ValueError``.

.. list-table::
   :header-rows: 1
   :widths: 26 26 48

   * - Entrée
     - Défaut
     - Commentaire du code
   * - ``d_hyd``
     - ``0.1``
     - m
   * - ``porosity``
     - ``0.6``
     - fraction ouverte 0<phi<1
   * - ``shape_factor``
     - ``1.0``
     - facteur geometrique global
   * - ``zeta_model``
     - ``'legacy'``
     - —
   * - ``k0``
     - ``1.3``
     - —
   * - ``apply_handbook_corrections``
     - ``False``
     - —
   * - ``handbook_roughness_multiplier``
     - ``None``
     - —
   * - ``handbook_aspect_ratio``
     - ``None``
     - —

Lignes du ``df`` de sortie : ``fluid``, ``F_kgs``, ``d_hyd_mm``, ``porosity``, ``shape_factor``, ``V_ms``, ``Re``, ``ksi_loc_base``, ``ksi_loc``, ``dP_Pa``, ``dP_mbar``.

``ThickGridPlate`` — grille epaisse/plaque perforee.

.. code-block:: python

   from ThermodynamicCycles.Hydraulic import ThickGridPlate
   modele = ThickGridPlate.Object()

* **Ports** : ``Inlet``, ``Outlet`` (voir :doc:`../ports_connexions`).
* **Nœud de l'IHM** : « Plaque perforée épaisse ».
* **Exceptions levées par le code** : ``ValueError``.

.. list-table::
   :header-rows: 1
   :widths: 26 26 48

   * - Entrée
     - Défaut
     - Commentaire du code
   * - ``d_hyd``
     - ``0.1``
     - m
   * - ``free_area_ratio``
     - ``0.6``
     - f = F0/F1
   * - ``l_over_dh``
     - ``0.2``
     - —
   * - ``lambda_fric``
     - ``0.02``
     - —
   * - ``tau_override``
     - ``None``
     - —
   * - ``tau_model``
     - ``'table'``
     - ``'table'`` (colonne τ imprimée) \| ``'formule'`` \| ``'legacy'`` (avant le 08/12/2026)
   * - ``apply_handbook_corrections``
     - ``False``
     - —
   * - ``handbook_roughness_multiplier``
     - ``None``
     - —
   * - ``handbook_aspect_ratio``
     - ``None``
     - —

Lignes du ``df`` de sortie : ``fluid``, ``F_kgs``, ``d_hyd_mm``, ``free_area_ratio``, ``l_over_dh``, ``lambda_fric``, ``tau``, ``V_ms``, ``Re``, ``ksi_loc_base``, ``ksi_loc``, ``dP_Pa``.

.. _validation_grilles_idelchik:

Validation chiffrée : Diagrammes 8.6 et 8.3 d'Idel'chik
-------------------------------------------------------

**Source.** I. E. Idel'chik, *Handbook of Hydraulic Resistance*, 4ᵉ éd. revue et
augmentée, Begell House, 2008, relu le 08/12/2026 (la bibliothèque cite p. 634 et
p. 617, qui sont les numéros du fichier PDF) :

- **Diagramme 8.6 « Screens », p. 598** — toile de fil métallique circulaire,
  Re ≥ 10³ : ζwir = 1,3 (1 − f) + (1/f − 1)², avec sa table de f = 0,05 à 1 ;
- **Diagramme 8.3, p. 594** — grille à lattes épaisses ou plaque perforée épaisse,
  Re ≥ 10⁵ : table « Values of ζ1 at λ = 0,02 » en fonction de l/dh et f, avec la
  colonne du coefficient τ.

**Montage.** ``ScreenGrid`` dans ses deux modes (``idelchik``, et ``legacy``, le
défaut) aux taux de vide imprimés ; ``ThickGridPlate`` à six points de la table,
λ = 0,02, en affichant aussi son τ.

.. code-block:: python

   from ThermodynamicCycles.Source import Source
   from ThermodynamicCycles.Connect import Fluid_connect
   from ThermodynamicCycles.Hydraulic import ScreenGrid, ThickGridPlate

   def source():
       s = Source.Object()
       s.fluid, s.Ti_degC, s.Pi_bar, s.F_m3h = "water", 20, 3.0, 30
       s.calculate()
       return s

   # 1) Idel'chik 2008, Diagramme 8.6 p. 598 : toile de fil métallique circulaire,
   #    Re >= 1e3, zeta_wir = 1,3 (1 - f) + (1/f - 1)^2 ; table imprimée
   D8_6 = {0.10: 82.0, 0.20: 17.0, 0.40: 3.00, 0.50: 1.65, 0.60: 0.97, 0.80: 0.32, 0.90: 0.14}
   print("Toile (ScreenGrid), f : publié / idelchik / legacy (défaut)")
   for f, publie in D8_6.items():
       z = {}
       for mode in ("idelchik", "legacy"):
           g = ScreenGrid.Object()
           g.d_hyd, g.porosity, g.zeta_model, g.k0 = 0.10, f, mode, 1.3
           Fluid_connect(g.Inlet, source().Outlet)
           g.calculate()
           z[mode] = g.ksi_loc
       print(f"  {f:.2f} : {publie:6.2f} / {z['idelchik']:6.2f} / {z['legacy']:6.2f}")

   # 2) Diagramme 8.3 p. 594 : grille épaisse / plaque perforée, Re >= 1e5,
   #    table « Values of zeta1 at lambda = 0,02 » et sa colonne tau
   D8_3 = [  # (l/dh, tau imprimé, f, zeta1 imprimé)
       (0.2, 1.22, 0.50, 4.08), (0.4, 1.10, 0.50, 3.92), (1.0, 0.24, 0.50, 2.64),
       (2.0, 0.02, 0.50, 2.38), (3.0, 0.00, 0.50, 2.43), (1.0, 0.24, 0.20, 31.4),
   ]
   print("Plaque épaisse (ThickGridPlate), l/dh, f : tau publié / modèle ; zeta1 publié / modèle")
   for l, tau, f, publie in D8_3:
       p = ThickGridPlate.Object()
       p.d_hyd, p.free_area_ratio, p.l_over_dh, p.lambda_fric = 0.10, f, l, 0.02
       Fluid_connect(p.Inlet, source().Outlet)
       p.calculate()
       print(f"  {l:3.1f}, {f:.2f} : {tau:4.2f} / {p.tau:+5.2f} ; {publie:6.2f} / {p.ksi_loc:6.2f}"
             f" ({(p.ksi_loc / publie - 1) * 100:+.0f} %)")

Sortie réelle :

.. code-block:: text

   Toile (ScreenGrid), f : publié / idelchik / legacy (défaut)
     0.10 :  82.00 /  82.17 /  81.00
     0.20 :  17.00 /  17.04 /  16.00
     0.40 :   3.00 /   3.03 /   2.25
     0.50 :   1.65 /   1.65 /   1.00
     0.60 :   0.97 /   0.96 /   0.44
     0.80 :   0.32 /   0.32 /   0.06
     0.90 :   0.14 /   0.14 /   0.01
   Plaque épaisse (ThickGridPlate), l/dh, f : tau publié / modèle ; zeta1 publié / modèle
     0.2, 0.50 : 1.22 / +1.22 ;   4.08 /   4.09 (+0 %)
     0.4, 0.50 : 1.10 / +1.10 ;   3.92 /   3.92 (-0 %)
     1.0, 0.50 : 0.24 / +0.24 ;   2.64 /   2.64 (-0 %)
     2.0, 0.50 : 0.02 / +0.02 ;   2.38 /   2.38 (+0 %)
     3.0, 0.50 : 0.00 / +0.00 ;   2.43 /   2.43 (-0 %)
     1.0, 0.20 : 0.24 / +0.24 ;  31.40 /  31.49 (+0 %)

.. list-table:: Synthèse
   :header-rows: 1
   :widths: 40 30 30

   * - Modèle
     - Écart à la table imprimée
     - Verdict
   * - ``ScreenGrid``, ``zeta_model = "idelchik"``
     - ≤ 1 % (arrondi d'impression : 3,03 contre 3,00 à f = 0,4)
     - **validé**
   * - ``ScreenGrid``, ``"legacy"`` (défaut)
     - −39 % à f = 0,5 ; −81 % à f = 0,8 ; −93 % à f = 0,9
     - **à ne pas utiliser**
   * - ``ThickGridPlate`` (``tau_model = "table"``, défaut)
     - ≤ 0,3 % (31,49 contre 31,4 à l/dh 1, f 0,2)
     - **validé**

**Ce que les chiffres disent.**

- La forme complète d'Idel'chik (``zeta_model = "idelchik"``) retrouve la table à
  l'arrondi près : c'est le réglage de l'exemple de cette page. Le défaut
  ``legacy`` n'a que le terme (1/f − 1)² : il sous-estime d'autant plus que la
  grille est ouverte (défaut déjà consigné dans ``BUGS_LIB.md``).
- ``ThickGridPlate`` lit τ dans la colonne imprimée et retrouve ζ1 à 0,3 % près.
  Hors de la colonne, ``tau_model = "formule"`` applique (2,4 − l̄)·10^(−φ), bornée
  à 0 : c'est la forme qui redonne la colonne (0,243 pour 0,24 à l̄ = 1). L'ouvrage
  imprime (2,4 − l̄)^φ, qui donnerait 1,29.
- **Deux coquilles probables dans la table p. 594** : 976 (l̄ 0,2, f 0,08) et
  2 382 (l̄ 0,6, f 0,04), là où les lignes voisines appellent environ 376 et
  1 383. Ne pas lire ces deux cases.

*Historique* : jusqu'au 08/12/2026, ``ThickGridPlate`` calculait τ = (2,4 − l̄)·φ
(−29 % à +49 % sur ζ1) ; corrigé dans la bibliothèque (commit 21a49399).

**Conclusion.** ``ScreenGrid`` validé en mode ``idelchik`` seulement — régler
``zeta_model = "idelchik"``. ``ThickGridPlate`` validé avec son défaut.

Voir :doc:`index` pour la liste de tous les modèles hydrauliques.

.. admonition:: Validation : Idel'chik, Diagrammes 8.6 p. 598 et 8.3 p. 594, relus
   :class: validation

   **Source** : I. E. Idel'chik, *Handbook of Hydraulic Resistance*, 4ᵉ éd., Begell
   House, 2008. **Montage** : ζ des modèles aux points des tables imprimées.

   .. list-table::
      :header-rows: 1

      * - Cas
        - Publié
        - Modèle
        - Écart
      * - Toile, f = 0,6, ``idelchik``
        - 0,97
        - 0,96
        - −1 %
      * - Toile, f = 0,6, ``legacy``
        - 0,97
        - 0,44
        - −55 %
      * - Plaque, l/dh 1, f 0,5
        - 2,64
        - 2,64
        - 0

   **Conclusion.** ``ScreenGrid`` validé en mode ``idelchik`` ; ``ThickGridPlate``
   validé (détail : :ref:`validation_grilles_idelchik`).
