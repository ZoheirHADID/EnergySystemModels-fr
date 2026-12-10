.. _entrance_shaft:

Entrée de conduite
==================

.. figure:: ../images/schema_entranceshaft.svg
   :alt: Schéma de EntranceShaft : forme, ports et connexions
   :align: center
   :width: 100%

   Forme, ports et raccordement de ``EntranceShaft`` ; paramètres sous leur
   nom de code, avec leur valeur par défaut.

À quoi ça sert
--------------

``EntranceShaft`` donne la perte de charge à l'**entrée d'un puits ou d'une
gaine circulaire droite** (prise d'air, cheminée d'aspiration), d'après le
diagramme 3.18 d'Idel'chik (*Handbook of Hydraulic Resistance*, 4ᵉ éd.). Le
coefficient ζ est lu dans une table selon le **numéro de schéma** (1 à 6, les
profils d'entrée dessinés sur le diagramme) et le rapport ``h/D0``, puis
``ΔP = ζ ρ V² / 2`` avec ``V`` la vitesse dans la gaine.

.. note::

   La bibliothèque ne décrit pas les six profils : le numéro ``scheme`` et la
   cote ``h`` sont ceux du diagramme 3.18, à consulter pour choisir le schéma
   qui correspond à votre entrée. Cette page n'en invente pas la description.

Exemple : prise d'air de 400 mm, 3 000 m³/h
--------------------------------------------

.. code-block:: python

    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Connect import Fluid_connect
    from ThermodynamicCycles.Hydraulic import EntranceShaft

    def source():
        s = Source.Object()
        s.fluid, s.Ti_degC, s.Pi_bar = "air", 20, 1.01325
        s.F_m3h = 3000                     # 3 000 m3/h d'air
        s.calculate()
        return s

    ENT = EntranceShaft.Object()
    ENT.d_hyd = 0.40                       # gaine de 400 mm
    ENT.scheme = 4                         # numéro du schéma du diagramme 3.18
    ENT.h_over_D = 0.5                     # cote h rapportée au diamètre
    Fluid_connect(ENT.Inlet, source().Outlet)
    ENT.calculate()
    print(f"V = {ENT.V:.2f} m/s, zeta = {ENT.ksi_loc:.2f}, dP = {ENT.delta_P:.1f} Pa")

Sortie réelle :

.. code-block:: text

   V = 6.63 m/s, zeta = 0.75, dP = 19.9 Pa

Fiche du modèle
---------------

* **Ports** : ``Inlet``, ``Outlet`` (voir :doc:`../ports_connexions`).
* **Nœud de l'IHM** : « Prise d'entrée en puits ».
* **Exceptions levées par le code** : ``ValueError``.

.. list-table::
   :header-rows: 1
   :widths: 26 26 48

   * - Entrée
     - Défaut
     - Rôle
   * - ``d_hyd``
     - ``0.2``
     - m, D0
   * - ``scheme``
     - ``4``
     - 1..6 selon diagramme
   * - ``h_over_D``
     - ``0.5``
     - cote h du diagramme / diamètre de la gaine, de 0,1 à 1
   * - ``apply_handbook_corrections``
     - ``False``
     - ``True`` applique les deux facteurs ci-dessous à ζ
   * - ``handbook_roughness_multiplier``
     - ``None``
     - facteur de rugosité sur ζ, ex. 1.2 ; ``None`` = 1,1 si Re > 40 000, sinon 1
   * - ``handbook_aspect_ratio``
     - ``None``
     - rapport a/b d'une section non circulaire ; hors de 0,6 à 1,7, ζ est majoré de 5 %

Lignes du ``df`` de sortie : ``fluid``, ``F_kgs``, ``d_hyd_mm``, ``scheme``, ``h_over_D``, ``V_ms``, ``Re``, ``ksi_loc_base``, ``ksi_loc``, ``dP_Pa``, ``dP_mbar``.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 22 30 48

   * - Grandeur
     - Valeur à saisir
     - Effet sur le résultat
   * - ``scheme``
     - entier de 1 à 6, numéro du schéma du diagramme 3.18
     - Change toute la table de ζ (facteur 4 entre schémas à h/D = 1).
   * - ``h_over_D``
     - cote ``h`` du diagramme rapportée à ``D0``, **entre 0,1 et 1**
       (au-delà de 1, ζ ne varie plus)
     - Aux faibles ``h/D``, ζ explose : jusqu'à 48 pour le schéma 2.
   * - ``d_hyd``
     - diamètre de la gaine ``D0`` (m)
     - ``ΔP`` varie comme ``1/D0⁴`` à débit donné.
   * - Débit et fluide (``Source``)
     - débit d'air (ou de liquide) en service
     - Perte proportionnelle au carré du débit.

Variante exécutée : cote h/D et schéma
--------------------------------------

Même gaine, même débit ; on parcourt la table.

.. code-block:: python

    # variante : cote h/D et schéma (à la suite de l'exemple ; dP en Pa)
    print("h/D   " + "".join(f"  sch.{s}" for s in range(1, 7)))
    for hd in [0.1, 0.2, 0.3, 0.5, 0.7, 1.0]:
        ligne = ""
        for s in range(1, 7):
            ENT.scheme, ENT.h_over_D = s, hd
            try:
                ENT.calculate()
                ligne += f"{ENT.delta_P:7.1f}"
            except ValueError:              # schémas 1 et 2 : pas de valeur sous h/D 0,2
                ligne += "  refus"
        print(f"{hd:3.1f}  " + ligne)

Sortie réelle :

.. code-block:: text

   h/D     sch.1  sch.2  sch.3  sch.4  sch.5  sch.6
   0.1    refus  refus   69.7   56.4   76.8   35.0
   0.2    116.5 1271.3   48.5   34.4   50.3   20.4
   0.3     56.9  169.5   40.5   25.2   42.1   15.9
   0.5     41.8   45.8   34.7   19.9   35.2   10.9
   0.7     32.6   33.4   30.5   17.2   30.5    7.7
   1.0     28.1   28.1   28.1   15.9   28.1    6.6

Lecture : à ``h/D`` ≥ 0,7, le choix du schéma fait passer la perte de 6,6 à
33 Pa ; à ``h/D`` = 0,2, une même gaine perd de 20 Pa à 1,27 kPa selon le
profil. Les schémas 1 et 2 (têtes sans chapeau) n'ont pas de valeur publiée sous
``h/D`` = 0,2 : le modèle refuse. Une petite cote ``h`` peut coûter plus cher que tout le reste du
réseau d'aspiration : vérifiez-la sur le diagramme avant de figer l'entrée.

Cas limites refusés
-------------------

.. code-block:: python

    # à la suite : saisies refusées
    for nom, reglage in [("schéma 7", dict(scheme=7, h_over_D=0.5)),
                         ("schéma '4' (texte)", dict(scheme="4", h_over_D=0.5)),
                         ("h/D nul", dict(scheme=4, h_over_D=0.0))]:
        for attribut, valeur in reglage.items():
            setattr(ENT, attribut, valeur)
        try:
            ENT.calculate()
        except ValueError as erreur:
            print(f"{nom:19s} refusé : {erreur}")

Sortie réelle :

.. code-block:: text

   schéma 7            refusé : scheme doit etre dans 1..6
   schéma '4' (texte)  refusé : scheme doit etre dans 1..6
   h/D nul             refusé : h_over_D doit etre > 0

Pièges
------

.. code-block:: python

    # à la suite : h/D hors du tableau (0,1 à 1) ramené à la borne
    ENT.scheme = 4
    for hd in [0.02, 0.05, 0.1]:
        ENT.h_over_D = hd
        ENT.calculate()
        print(f"schéma 4, h/D {hd:4.2f} : zeta = {ENT.ksi_loc:5.2f}")

Sortie réelle :

.. code-block:: text

   schéma 4, h/D 0.02 : zeta =  2.13
   schéma 4, h/D 0.05 : zeta =  2.13
   schéma 4, h/D 0.10 : zeta =  2.13

* **Schémas 3 à 6 : sous h/D = 0,1, ζ est figé à la valeur de 0,1 sans message** :
  la perte réelle d'une entrée encore plus obstruée est sous-estimée. Les
  schémas 1 et 2, eux, refusent tout h/D < 0,2.
* **scheme doit être un entier** : ``"4"`` (texte, par exemple lu dans un
  fichier) est refusé avec le même message qu'un schéma inexistant.
* **Le message ne liste pas les profils** : il faut le diagramme 3.18 pour
  savoir à quoi correspond chaque numéro.

Voir aussi : :doc:`sortie_libre` (perte à la sortie d'une conduite) et
:doc:`coudes_tes_singularites`.

.. _validation_entree_puits:

Validation chiffrée : le Diagramme 3.18 d'Idel'chik
---------------------------------------------------

**Source.** I. E. Idel'chik, *Handbook of Hydraulic Resistance*, 4ᵉ éd. revue et
augmentée, Begell House, 2008, **Diagramme 3.18 « Straight intake circular shafts »,
p. 211**, Re > 10⁴ (relu le 08/12/2026). Table « Values of ζ » : six schémas de
tête, ζ en fonction de h/D0 ; les schémas 1 et 2 n'ont **pas de valeur imprimée à
h/D0 = 0,1** (« – »).

**Montage.** ζ du modèle aux h/D0 imprimés pour quatre schémas : les deux têtes
sans chapeau (1, 2) et deux têtes à chapeau (4, celui de l'exemple, et 6).

.. code-block:: python

   from ThermodynamicCycles.Source import Source
   from ThermodynamicCycles.Connect import Fluid_connect
   from ThermodynamicCycles.Hydraulic import EntranceShaft

   # Idel'chik 2008, Diagramme 3.18 p. 211 : « Values of zeta », Re > 1e4
   H_D = (0.2, 0.3, 0.5, 0.7, 1.0)
   PUBLIE = {  # schéma : zeta imprimé aux h/D0 ci-dessus
       1: (4.40, 2.15, 1.58, 1.23, 1.06),   # tête plane
       2: (48.0, 6.40, 1.73, 1.26, 1.06),   # tête conique
       4: (1.30, 0.95, 0.75, 0.65, 0.60),   # chapeau, bord d'entrée épaissi
       6: (0.77, 0.60, 0.41, 0.29, 0.25),   # entrée convergente et chapeau
   }

   def zeta(schema, h_sur_d):
       s = Source.Object()
       s.fluid, s.Ti_degC, s.Pi_bar, s.F_m3h = "air", 20, 1.01325, 3000
       s.calculate()
       e = EntranceShaft.Object()
       e.d_hyd, e.scheme, e.h_over_D = 0.40, schema, h_sur_d
       Fluid_connect(e.Inlet, s.Outlet)
       e.calculate()
       return e.ksi_loc

   print("h/D0 :        " + "  ".join(f"{x:5.1f}" for x in H_D))
   for schema, ligne in PUBLIE.items():
       print(f"schéma {schema} publié : " + "  ".join(f"{z:5.2f}" for z in ligne))
       print(f"schéma {schema} modèle : " + "  ".join(f"{zeta(schema, x):5.2f}" for x in H_D))

Sortie réelle :

.. code-block:: text

   h/D0 :          0.2    0.3    0.5    0.7    1.0
   schéma 1 publié :  4.40   2.15   1.58   1.23   1.06
   schéma 1 modèle :  4.40   2.15   1.58   1.23   1.06
   schéma 2 publié : 48.00   6.40   1.73   1.26   1.06
   schéma 2 modèle : 48.00   6.40   1.73   1.26   1.06
   schéma 4 publié :  1.30   0.95   0.75   0.65   0.60
   schéma 4 modèle :  1.30   0.95   0.75   0.65   0.60
   schéma 6 publié :  0.77   0.60   0.41   0.29   0.25
   schéma 6 modèle :  0.77   0.60   0.41   0.29   0.25

**Résultat.** Les quatre schémas reproduisent la table exactement, aux cinq h/D0
imprimés. Sous h/D0 = 0,2, les schémas 1 et 2 sont refusés (« – » dans la table).

*Historique* : jusqu'au 08/12/2026, les schémas 1 et 2 portaient leur ligne décalée
d'une colonne (2,15 au lieu de 4,40, 6,40 au lieu de 48,0 à h/D0 = 0,2) ; corrigé
dans la bibliothèque (commit 10d006ec).

Voir :doc:`index` pour la liste de tous les modèles hydrauliques.

.. admonition:: Validation : Idel'chik, Diagramme 3.18 p. 211, relu
   :class: validation

   **Source** : I. E. Idel'chik, *Handbook of Hydraulic Resistance*, 4ᵉ éd., Begell
   House, 2008, Diagramme 3.18 p. 211. **Montage** : ζ du modèle aux h/D0 imprimés.

   .. list-table::
      :header-rows: 1

      * - Schéma, h/D0
        - Publié
        - Modèle
        - Écart
      * - 4, 0,5 (exemple)
        - 0,75
        - 0,75
        - 0
      * - 1, 0,2
        - 4,40
        - 4,40
        - 0
      * - 2, 0,2
        - 48,0
        - 48,0
        - 0

   **Conclusion.** Validé pour les schémas 1, 2, 4 et 6 (détail : :ref:`validation_entree_puits`).
