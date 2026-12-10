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

``ScreenGrid`` applique par défaut la formule d'Idel'chik (*Handbook of Hydraulic
Resistance*, 4ᵉ éd., 2008, diagramme 8.6, p. 598) :
``ζ = k0 (1 − φ) + (1/φ − 1)²``, avec ``φ`` la porosité et ``k0`` l'état de surface du fil.
Si vous donnez le **diamètre du fil**, il ajoute la correction de la même page pour les fils
fins ou les faibles vitesses.

.. note::
   Avant le 10/12/2026, le défaut était ``zeta_model = "legacy"``, qui sous-estime la perte :
   −54 % à 60 % de surface ouverte, −81 % à 80 %. Refaites vos anciens calculs de grille. Ce mode
   reste disponible pour les retrouver.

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
    GR.d_wire = 0.0001                 # fil de 0,1 mm
    Fluid_connect(GR.Inlet, source().Outlet)
    GR.calculate()
    print(f"V = {GR.V:.2f} m/s, Reynolds du fil = {GR.Re_wire:.0f}, "
          f"zeta = {GR.ksi_loc:.3f}, dP = {GR.delta_P:.0f} Pa")

Sortie réelle :

.. code-block:: text

   V = 1.06 m/s, Reynolds du fil = 176, zeta = 1.064, dP = 598 Pa

Paramètres à personnaliser (ScreenGrid)
---------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 22 30 48

   * - Grandeur
     - Valeur à saisir
     - Effet sur le résultat
   * - ``d_wire``
     - diamètre du fil (m) ; ``None`` par défaut, sans correction
     - À donner pour un tamis fin : la perte peut tripler (variante).
   * - ``porosity``
     - fraction de surface ouverte, strictement entre 0 et 1 (fiche du
       tamis ou de la tôle)
     - Premier facteur : ζ est multiplié par 45 entre 0,9 et 0,3.
   * - ``k0``
     - état de surface du fil (Idel'chik éq. 8.3) : 1,0 grillage neuf,
       1,3 fil métallique courant, 2,1 fil de soie
     - Ce n'est **pas** un facteur d'ajustement. Pour la soie, voir les pièges.
   * - ``shape_factor``
     - facteur global de l'ancien mode ``"legacy"``
     - Ignoré par défaut, avec un avertissement.
   * - ``zeta_model``
     - ``"idelchik"`` (défaut) ou ``"legacy"``
     - ``"legacy"`` ne sert qu'à retrouver un ancien calcul.
   * - ``d_hyd``
     - diamètre de la conduite où est posé le tamis (m)
     - ``ΔP`` varie comme ``1/d⁴`` à débit donné.

Variante exécutée : porosité et finesse du fil
----------------------------------------------

.. code-block:: python

    # variante : diamètre du fil et porosité (à la suite)
    def perte(porosite, fil_mm):
        g = ScreenGrid.Object()
        g.d_hyd, g.porosity = 0.10, porosite
        g.d_wire = fil_mm / 1000 if fil_mm else None
        Fluid_connect(g.Inlet, source().Outlet)
        g.calculate()
        return g.delta_P

    print("porosité   fil non donné   1 mm   0,1 mm   0,02 mm   (Pa)")
    for phi in (0.3, 0.4, 0.6, 0.8):
        print(f"  {phi:.1f}      {perte(phi, None):8.0f}    {perte(phi, 1):7.0f} {perte(phi, 0.1):7.0f}   {perte(phi, 0.02):7.0f}")

Sortie réelle :

.. code-block:: text

   porosité   fil non donné   1 mm   0,1 mm   0,02 mm   (Pa)
     0.3          3571       3571    3640      4849
     0.4          1703       1703    1784      2432
     0.6           542        542     598       893
     0.8           181        181     212       649

La porosité commande : passer de 60 % à 40 % de surface ouverte triple la perte. Le fil compte
quand il est **fin** : à 60 % de surface ouverte, un fil de 0,1 mm ajoute 10 %, un fil de 0,02 mm
65 %. À 80 % de surface ouverte, ce dernier multiplie la perte par 3,6. À partir de 1 mm, il n'ajoute rien à cette vitesse.

Cas limites refusés
-------------------

.. code-block:: python

    # à la suite : saisies refusées
    essais = {"porosité 1,0": dict(porosity=1.0), "modèle 'borda'": dict(zeta_model="borda"),
              "fil négatif": dict(d_wire=-0.001), "soie avec fil": dict(k0=2.1, d_wire=0.0001)}
    for nom, reglage in essais.items():
        g = ScreenGrid.Object()
        for attribut, valeur in reglage.items():
            setattr(g, attribut, valeur)
        Fluid_connect(g.Inlet, source().Outlet)
        try:
            g.calculate()
        except ValueError as erreur:
            print(f"{nom:15s} refusé : {erreur}")

Sortie réelle :

.. code-block:: text

   porosité 1,0    refusé : porosity doit etre dans ]0.0, 1.0[
   modèle 'borda'  refusé : zeta_model inconnu : 'borda' (attendu 'legacy' ou 'idelchik')
   fil négatif     refusé : d_wire doit etre > 0
   soie avec fil   refusé : ScreenGrid : lois a bas Reynolds du fil de soie non codees (Idel'chik 2008, Diagr. 8.6 p. 598) ; laisser d_wire a None.

Pièges
------

.. code-block:: python

    # à la suite : sans le diamètre du fil, le modèle ne voit pas la correction
    for fil in (None, 0.00002):
        g = ScreenGrid.Object()
        g.d_hyd, g.porosity, g.d_wire = 0.10, 0.6, fil
        Fluid_connect(g.Inlet, source().Outlet)
        g.calculate()
        print(f"d_wire = {fil} : régime {g.re_regime}, zeta = {g.ksi_loc:.2f}")

    # fil de soie : deux règles du même ouvrage
    soie = ScreenGrid.Object()
    soie.d_hyd, soie.porosity, soie.k0 = 0.10, 0.3, 2.1
    Fluid_connect(soie.Inlet, source().Outlet)
    soie.calculate()
    metal = ScreenGrid.Object()
    metal.d_hyd, metal.porosity = 0.10, 0.3
    Fluid_connect(metal.Inlet, source().Outlet)
    metal.calculate()
    print(f"Soie, porosité 0,3 : k0 = 2,1 donne {soie.ksi_loc:.1f} ; 1,62 x métal donne {1.62 * metal.ksi_loc:.1f}")

Sortie réelle :

.. code-block:: text

   d_wire = None : régime turbulent, zeta = 0.96
   d_wire = 2e-05 : régime laminaire, zeta = 1.59
   Soie, porosité 0,3 : k0 = 2,1 donne 6.9 ; 1,62 x métal donne 10.3

* **Sans** ``d_wire``, **le régime affiché est celui de la conduite, pas du fil.** Le modèle annonce
  « turbulent » alors que le fil est en régime laminaire. Donnez le diamètre du fil dès qu'il est
  inférieur au millimètre.
* **Un saut à Reynolds 50.** Les deux lois d'Idel'chik ne se raccordent pas toujours : à 30 % de
  surface ouverte, ζ passe de 6,8 à 9,1 autour de ce point. Gardez une marge.
* **Fil de soie : l'ouvrage donne deux règles.** L'équation 8.3 (p. 577) prend ``k0 = 2,1`` ; le
  diagramme 8.6 (p. 598) multiplie le ζ du fil métallique par 1,62, ce qui donne plus. Le modèle suit
  la première. Retenez la seconde si vous cherchez une valeur prudente.
* ``k0`` **négatif est accepté** et peut donner une perte négative.
* **L'encrassement n'est pas calculé** : la formule vaut pour une toile propre.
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
     - Rôle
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
     - ``'idelchik'``
     - ``'legacy'`` : ancien calcul
   * - ``d_wire``
     - ``None``
     - diamètre du fil, m
   * - ``k0``
     - ``1.3``
     - état de surface du fil : 1,0 neuf, 1,3 courant, 2,1 soie
   * - ``apply_handbook_corrections``
     - ``False``
     - ``True`` applique les deux facteurs ci-dessous à ζ
   * - ``handbook_roughness_multiplier``
     - ``None``
     - facteur de rugosité sur ζ, ex. 1.2 ; ``None`` = 1,1 si Re > 40 000, sinon 1
   * - ``handbook_aspect_ratio``
     - ``None``
     - rapport a/b d'une section non circulaire ; hors de 0,6 à 1,7, ζ est majoré de 5 %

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
     - Rôle
   * - ``d_hyd``
     - ``0.1``
     - m
   * - ``free_area_ratio``
     - ``0.6``
     - f = F0/F1
   * - ``l_over_dh``
     - ``0.2``
     - épaisseur de la plaque / diamètre hydraulique d'un trou
   * - ``lambda_fric``
     - ``0.02``
     - coefficient de frottement (Darcy) dans les trous
   * - ``tau_override``
     - ``None``
     - impose le coefficient τ ; ``None`` = τ déduit de ``l_over_dh``
   * - ``tau_model``
     - ``'table'``
     - ``'table'`` (colonne τ imprimée) \| ``'formule'`` \| ``'legacy'`` (avant le 08/12/2026)
   * - ``apply_handbook_corrections``
     - ``False``
     - ``True`` applique les deux facteurs ci-dessous à ζ
   * - ``handbook_roughness_multiplier``
     - ``None``
     - facteur de rugosité sur ζ, ex. 1.2 ; ``None`` = 1,1 si Re > 40 000, sinon 1
   * - ``handbook_aspect_ratio``
     - ``None``
     - rapport a/b d'une section non circulaire ; hors de 0,6 à 1,7, ζ est majoré de 5 %

Lignes du ``df`` de sortie : ``fluid``, ``F_kgs``, ``d_hyd_mm``, ``free_area_ratio``, ``l_over_dh``, ``lambda_fric``, ``tau``, ``V_ms``, ``Re``, ``ksi_loc_base``, ``ksi_loc``, ``dP_Pa``.

.. _validation_grilles_idelchik:

Validation chiffrée : Diagrammes 8.6 et 8.3 d'Idel'chik
-------------------------------------------------------

**Source.** I. E. Idel'chik, *Handbook of Hydraulic Resistance*, 4ᵉ éd. revue et
augmentée, Begell House, 2008, relu le 08/12/2026 et le 10/12/2026 :

- **Diagramme 8.6 « Screens », p. 598** — toile de fil métallique circulaire,
  Re ≥ 10³ : ζwir = 1,3 (1 − f) + (1/f − 1)², avec sa table de f = 0,05 à 1 ; entre 50 et 10³,
  ζ = k′Re ζwir ; en dessous de 50, ζ = 22/Re + ζwir. Re est celui du fil, à la vitesse dans les mailles ;
- **Diagramme 8.3, p. 594** — grille à lattes épaisses ou plaque perforée épaisse,
  Re ≥ 10⁵ : table « Values of ζ1 at λ = 0,02 » en fonction de l/dh et f, avec la
  colonne du coefficient τ.

**Montage.** ``ScreenGrid`` dans ses deux modes (``idelchik``, le défaut, et
``legacy``) aux taux de vide imprimés, puis à quatre Reynolds de fil ; ``ThickGridPlate`` à six points de la table,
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
   print("Toile (ScreenGrid), f : publié / idelchik (défaut) / legacy")
   for f, publie in D8_6.items():
       z = {}
       for mode in ("idelchik", "legacy"):
           g = ScreenGrid.Object()
           g.d_hyd, g.porosity, g.zeta_model, g.k0 = 0.10, f, mode, 1.3
           Fluid_connect(g.Inlet, source().Outlet)
           g.calculate()
           z[mode] = g.ksi_loc
       print(f"  {f:.2f} : {publie:6.2f} / {z['idelchik']:6.2f} / {z['legacy']:6.2f}")

   # Correction à faible Reynolds du fil, même page ; f = 0,5. Le diamètre du fil est choisi
   # pour obtenir le Reynolds voulu. Re 25 : 22/25 + 1,65.
   print("Reynolds du fil, f = 0,50 : attendu / modèle")
   for re_fil, attendu in {25: 22 / 25 + 1.65, 100: 1.24 * 1.65, 200: 1.08 * 1.65, 300: 1.03 * 1.65}.items():
       g = ScreenGrid.Object()
       g.d_hyd, g.porosity, g.d_wire = 0.10, 0.5, 0.001
       Fluid_connect(g.Inlet, source().Outlet)
       g.calculate()
       g.d_wire *= re_fil / g.Re_wire
       g.calculate()
       print(f"  Re {re_fil} : {attendu:.3f} / {g.ksi_loc:.3f}")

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

   Toile (ScreenGrid), f : publié / idelchik (défaut) / legacy
     0.10 :  82.00 /  82.17 /  81.00
     0.20 :  17.00 /  17.04 /  16.00
     0.40 :   3.00 /   3.03 /   2.25
     0.50 :   1.65 /   1.65 /   1.00
     0.60 :   0.97 /   0.96 /   0.44
     0.80 :   0.32 /   0.32 /   0.06
     0.90 :   0.14 /   0.14 /   0.01
   Reynolds du fil, f = 0,50 : attendu / modèle
     Re 25 : 2.530 / 2.530
     Re 100 : 2.046 / 2.046
     Re 200 : 1.782 / 1.782
     Re 300 : 1.700 / 1.700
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
   * - ``ScreenGrid``, ``"idelchik"`` (défaut), avec ou sans ``d_wire``
     - ≤ 1 % (arrondi d'impression : 3,03 contre 3,00 à f = 0,4)
     - **validé**
   * - ``ScreenGrid``, ``"legacy"``
     - −39 % à f = 0,5 ; −81 % à f = 0,8 ; −93 % à f = 0,9
     - **à ne pas utiliser**
   * - ``ThickGridPlate`` (``tau_model = "table"``, défaut)
     - ≤ 0,3 % (31,49 contre 31,4 à l/dh 1, f 0,2)
     - **validé**

**Ce que les chiffres disent.**

- Le défaut de ``ScreenGrid`` retrouve la table à l'arrondi près sur les sept porosités essayées,
  et les corrections à faible Reynolds exactement. À 0,30 et 0,35, non repris ici, la table imprimée (6,20
  et 4,10) est 2,4 et 4,5 % sous la formule de la même page ; le modèle suit la formule.
- L'ancien mode ``legacy`` n'a que le terme (1/f − 1)² : il sous-estime d'autant plus que la grille
  est ouverte.
- ``ThickGridPlate`` lit τ dans la colonne imprimée et retrouve ζ1 à 0,3 % près.
  Hors de la colonne, ``tau_model = "formule"`` applique (2,4 − l̄)·10^(−φ), bornée
  à 0 : c'est la forme qui redonne la colonne (0,243 pour 0,24 à l̄ = 1). L'ouvrage
  imprime (2,4 − l̄)^φ, qui donnerait 1,29.
- **Deux coquilles probables dans la table p. 594** : 976 (l̄ 0,2, f 0,08) et
  2 382 (l̄ 0,6, f 0,04), là où les lignes voisines appellent environ 376 et
  1 383. Ne pas lire ces deux cases.

*Historique* : jusqu'au 08/12/2026, ``ThickGridPlate`` calculait τ = (2,4 − l̄)·φ
(−29 % à +49 % sur ζ1) ; corrigé dans la bibliothèque (commit 21a49399). Le défaut de
``ScreenGrid`` est passé de ``legacy`` à ``idelchik`` le 10/12/2026 (commit b1505e25).

**Conclusion.** ``ScreenGrid`` et ``ThickGridPlate`` sont validés avec leurs réglages par défaut. Le fil
de soie et l'encrassement ne sont pas contrôlés.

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
      * - Fil à Re 100, f = 0,5
        - 2,046
        - 2,046
        - 0
      * - Toile, f = 0,6, ``legacy``
        - 0,97
        - 0,44
        - −55 %
      * - Plaque, l/dh 1, f 0,5
        - 2,64
        - 2,64
        - 0

   **Conclusion.** ``ScreenGrid`` et ``ThickGridPlate`` validés avec leurs défauts
   (détail : :ref:`validation_grilles_idelchik`).
