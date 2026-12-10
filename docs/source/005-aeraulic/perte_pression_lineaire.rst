.. _straight_pipe_air:

Gaine d'air droite — StraightPipe
=================================

.. figure:: ../images/schema_straightpipe_air.svg
   :alt: Schéma de la gaine d'air droite : Source, StraightPipe, Sink, paramètres de section
   :align: center
   :width: 100%

   Forme, ports et raccordement ; paramètres sous leur nom de code, avec leur valeur par défaut.

5.1.1. Exemple d'utilisation de "StraightPipe"
----------------------------------------------

.. code-block:: python

    from ThermodynamicCycles.Aeraulic import StraightPipe
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Sink import Sink
    from ThermodynamicCycles.Connect import Fluid_connect

    SOURCE = Source.Object()
    STRAIGHT_PIPE = StraightPipe()   # le paquet Aeraulic exporte la classe elle-même
    SINK = Sink.Object()

    SOURCE.fluid = "air"
    SOURCE.Ti_degC = 15
    SOURCE.Pi_bar = 1
    SOURCE.F_m3h = 120            # débit volumique [m³/h]
    SOURCE.calculate()

    STRAIGHT_PIPE.d_hyd = 0.120   # diamètre hydraulique [m]
    STRAIGHT_PIPE.L = 1           # longueur [m]
    # STRAIGHT_PIPE.a = 0.3; STRAIGHT_PIPE.b = 0.2   # gaine rectangulaire a×b (alternative à d_hyd)
    # STRAIGHT_PIPE.epsilon = 0.0002                 # rugosité absolue [m]

    Fluid_connect(STRAIGHT_PIPE.Inlet, SOURCE.Outlet)
    STRAIGHT_PIPE.calculate()
    Fluid_connect(SINK.Inlet, STRAIGHT_PIPE.Outlet)
    SINK.calculate()

    print(STRAIGHT_PIPE.df)

5.1.2. Résultats
----------------

Sortie réelle (``STRAIGHT_PIPE.df``) :

.. code-block:: text

                                                  StraightPipe
    Timestamp                       2026-09-28 12:36:49.519575
    d_hyd (m)                                             0.12
    d_iso (m)                                             0.12
    d_equiv (m)                                           0.12
    viscosite dynamique (Pa.s)                        0.000018
    masse volumique (kg/m3)                           1.209506
    section (m2)                                       0.01131
    perimetre mouille (m)                             0.376991
    vitesse moyenne (m/s)                             2.947314
    Reynolds                                      23816.443735
    rugosite reduite                                   0.00075
    coefficient de perte de charge                    0.026193
    j lineaire (Pa/m)                                 1.146678
    perte lineaire (Pa)                               1.146678
    perte singuliere (Pa)                                  0.0
    perte totale (Pa)                                 1.146678
    P_in_Pa                                             100000
    P_out_Pa                                      99998.853322
    F_kgs                                             0.040317

Pour ``d_hyd`` = 120 mm, ``L`` = 1 m et 120 m³/h d'air à 15 °C : vitesse ≈ 2,95 m/s,
régime turbulent (Re ≈ 23 816), rugosité par défaut ``epsilon`` = 0,09 mm (rugosité
réduite 0,00075), coefficient de perte de charge λ ≈ 0,0262 et **perte de charge
linéaire ≈ 1,15 Pa/m** (``j lineaire (Pa/m)``).

Ce qu'on personnalise
---------------------

.. list-table::
   :header-rows: 1

   * - Attribut
     - Description
     - Unité
   * - ``d_hyd``
     - Diamètre hydraulique (gaine circulaire)
     - m
   * - ``a`` / ``b``
     - Côtés d'une gaine rectangulaire (alternative à ``d_hyd``)
     - m
   * - ``L``
     - Longueur de gaine
     - m
   * - ``epsilon``
     - Rugosité absolue de la paroi (défaut ``0.00009``, acier galvanisé selon le code)
     - m
   * - ``shape``
     - ``'circular'`` (défaut), ``'rectangular'`` (``a × b``) ou ``'oblong'`` (``a ≥ b``) ;
       ``a`` et ``b`` donnés sans ``shape`` basculent en rectangulaire
     - —
   * - ``friction_model``
     - ``'haaland'`` (défaut, formule directe) ou ``'colebrook'`` (formule de référence, résolue par itérations)
     - —
   * - ``material``
     - Matériau nommé, par exemple ``'galvanized_steel'`` : remplace ``epsilon`` par la valeur de Rennels, *Pipe Flow*
       (2022), Table 8.1 p. 94. Si la table donne une plage, choisir ``material_bound`` = ``'min'`` ou ``'max'``
     - —
   * - ``singular_losses`` / ``xi_singular``
     - Coefficients des singularités du tronçon : une liste, ou leur somme. Les deux s'ajoutent
     - —
   * - ``d_equiv_model``
     - Formule du diamètre rond équivalent affiché : ``'ashrae'`` (défaut) ou ``'mfa'`` (formule de cours, environ 1 % de
       plus). **Sans effet sur la perte de charge**
     - —

Le modèle calcule le nombre de Reynolds puis le coefficient de perte de charge λ
(Haaland par défaut en régime turbulent), et en déduit la perte de charge linéaire
:math:`\Delta P = \dfrac{\lambda}{d_{hyd}} \cdot \dfrac{\rho\, u^2}{2} \cdot L`.

.. note::
   La gaine transmet l'état thermodynamique (transformation isenthalpique) vers
   l'aval : le ``Sink`` connecté restitue donc un DataFrame complet.

Variante : une gaine rectangulaire 300 × 200 mm de 10 m, traversée par 1000 m³/h.

.. code-block:: python

    from ThermodynamicCycles.Aeraulic import StraightPipe
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Sink import Sink
    from ThermodynamicCycles.Connect import Fluid_connect

    SOURCE = Source.Object()
    SOURCE.fluid = "air"
    SOURCE.Ti_degC = 15
    SOURCE.Pi_bar = 1
    SOURCE.F_m3h = 1000           # débit [m³/h]
    SOURCE.calculate()

    GAINE = StraightPipe()
    # variante : gaine rectangulaire 300 × 200 mm, 10 m de long
    GAINE.a, GAINE.b = 0.300, 0.200   # côtés [m] : d_hyd = 4S/p est calculé
    GAINE.L = 10                      # longueur [m]

    Fluid_connect(GAINE.Inlet, SOURCE.Outlet)
    GAINE.calculate()
    SINK = Sink.Object()
    Fluid_connect(SINK.Inlet, GAINE.Outlet)
    SINK.calculate()

    print(GAINE.df.loc[["d_hyd (m)", "vitesse moyenne (m/s)", "j lineaire (Pa/m)", "perte totale (Pa)"]])

Sortie réelle :

.. code-block:: text

                         StraightPipe
   d_hyd (m)                     0.24
   vitesse moyenne (m/s)      4.62963
   j lineaire (Pa/m)          1.10205
   perte totale (Pa)        11.020496

Donner ``a`` et ``b`` suffit : le modèle calcule le diamètre hydraulique
:math:`d_{hyd} = 4S/p` = 0,24 m. À 4,6 m/s, la gaine perd 1,10 Pa/m, soit 11,0 Pa sur
ses 10 m.

Variante : un tronçon avec ses singularités
-------------------------------------------

2 000 m³/h dans 20 m de gaine de 500 × 300 mm, en changeant un réglage à la fois :

.. code-block:: python

    from ThermodynamicCycles.Aeraulic import StraightPipe
    from ThermodynamicCycles.Connect import Fluid_connect
    from ThermodynamicCycles.Source import Source

    def gaine(**reglages):
        air = Source.Object()
        air.fluid, air.Ti_degC, air.Pi_bar, air.F_m3h = "air", 20, 1.01325, 2000
        air.calculate()
        g = StraightPipe()
        g.a, g.b, g.L = 0.50, 0.30, 20            # 500 × 300 mm, 20 m
        for nom, valeur in reglages.items():
            setattr(g, nom, valeur)
        Fluid_connect(g.Inlet, air.Outlet)
        g.calculate()
        return g

    CAS = {
        "réglages par défaut":            {},
        "friction_model = 'colebrook'":   dict(friction_model="colebrook"),
        "material = 'galvanized_steel'":  dict(material="galvanized_steel"),
        "deux coudes 0,21 et une grille 2": dict(singular_losses=[0.21, 0.21, 2.0]),
    }
    for nom, reglages in CAS.items():
        g = gaine(**reglages)
        print(f"{nom:33} {g.j_linear:.3f} Pa/m   linéaire {g.delta_P_linear:5.2f} + singulière {g.delta_P_singular:5.2f}"
              f" = {g.delta_P:5.2f} Pa")
    print(f"gaine ronde équivalente : {1000 * gaine().d_equiv:.0f} mm")

Sortie réelle :

.. code-block:: text

    réglages par défaut               0.423 Pa/m   linéaire  8.45 + singulière  0.00 =  8.45 Pa
    friction_model = 'colebrook'      0.429 Pa/m   linéaire  8.57 + singulière  0.00 =  8.57 Pa
    material = 'galvanized_steel'     0.438 Pa/m   linéaire  8.76 + singulière  0.00 =  8.76 Pa
    deux coudes 0,21 et une grille 2  0.423 Pa/m   linéaire  8.45 + singulière 19.99 = 28.45 Pa
    gaine ronde équivalente : 420 mm

* **Les singularités dominent** : deux coudes et une grille perdent plus du double des 20 m de gaine.
* **La formule de frottement compte peu** : 1,4 % entre Haaland et Colebrook.
* **Nommer le matériau change la rugosité** : 0,15 mm dans Rennels, 0,09 mm par défaut. L'écart est de 4 % ici.
* **Ne comptez pas un coude deux fois** : soit dans ``singular_losses``, soit comme composant :doc:`coude_aeraulique`.

Éprouver le modèle
------------------

Une gaine oblongue se décrit avec son grand côté ``a`` et son petit côté ``b`` :
des côtés inversés sont refusés.

.. code-block:: python

    from ThermodynamicCycles.Aeraulic import StraightPipe
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Connect import Fluid_connect

    SOURCE = Source.Object()
    SOURCE.fluid = "air"; SOURCE.Ti_degC = 15; SOURCE.Pi_bar = 1; SOURCE.F_m3h = 1000
    SOURCE.calculate()

    GAINE = StraightPipe()
    GAINE.shape = "oblong"
    GAINE.a, GAINE.b = 0.200, 0.300   # oblong : il faut a >= b
    Fluid_connect(GAINE.Inlet, SOURCE.Outlet)
    try:
        GAINE.calculate()
    except ValueError as e:
        print("refusé :", e)

Sortie réelle :

.. code-block:: text

   refusé : Pour shape=oblong, il faut a >= b

.. _validation_gaine_ashrae_ex6:

Validation chiffrée : ASHRAE 2021, ch. 21, exemple 6
----------------------------------------------------

**Résultat.** La gaine spiralée de l'exemple rend 7,61 Pa pour 7,7 Pa publiés
(−1,2 %) et 9,575 m/s pour 9,6 m/s.

**Source** (relue) : *ASHRAE Handbook — Fundamentals*, 2021 SI, ch. 21
« Duct Design », **Example 6 p. 21.6** (énoncé : 250 mm, 1,8 m, 470 L/s,
1,204 kg/m³, rugosité 0,12 mm) et **Table 2 p. 21.7** (ligne « Galvanized
steel, spiral », CD11-1 : 9,6 m/s, 7,7 Pa).

.. code-block:: python

    from ThermodynamicCycles.Aeraulic import StraightPipe

    # ASHRAE Fundamentals 2021 SI, ch. 21, Example 6 p. 21.6 et Table 2 p. 21.7 :
    # gaine spiralée galvanisée (CD11-1), D = 250 mm, L = 1,8 m, 470 L/s,
    # rho = 1,204 kg/m3, rugosité 0,12 mm. Publié : 9,6 m/s et 7,7 Pa.
    def gaine(epsilon):
        g = StraightPipe()
        g.shape = "circular"
        g.d_hyd = 0.250
        g.L = 1.8
        g.rho_override = 1.204          # énoncé de l'exemple
        g.mu_override = 1.81e-5         # non donnée par l'exemple : air à 20 °C
        g.Inlet.P = 101325.0
        g.Inlet.F = 1.204 * 0.470       # kg/s
        g.epsilon = epsilon
        g.friction_model = "colebrook"
        g.calculate()
        return g

    g = gaine(0.12e-3)
    print(f"V_m/s {g.u:.3f}   (publié 9.6)")
    print(f"dP_Pa {g.delta_P_linear:.2f}   (publié 7.7)")
    print(f"dP_Pa_eps0.09 {gaine(0.09e-3).delta_P_linear:.2f}   (rugosité du diagramme de frottement)")

Sortie réelle :

.. code-block:: text

    V_m/s 9.575   (publié 9.6)
    dP_Pa 7.61   (publié 7.7)
    dP_Pa_eps0.09 7.37   (rugosité du diagramme de frottement)

**Pourquoi −1,2 %.** L'exemple arrondit la vitesse à 9,6 m/s et ne donne pas la
viscosité de l'air ; la table vient de la base de données de raccords d'ASHRAE
(DFDB), pas d'un calcul imprimé.

**Piège.** La rugosité compte : à 0,09 mm, celle du diagramme de frottement du
même chapitre, l'écart passe à −4,3 %. Saisir la rugosité de la gaine réelle
(0,12 mm pour le spiralé galvanisé, Table 1 p. 21.7).

.. admonition:: Validation : ASHRAE Fundamentals 2021 SI, ch. 21, Ex. 6 p. 21.6 et Table 2 p. 21.7, relu
   :class: validation

   **Montage** : gaine spiralée galvanisée, 250 mm × 1,8 m, 470 L/s,
   ρ = 1,204 kg/m³, ε = 0,12 mm, Colebrook.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - dP_Pa
        - 7,7
        - 7.61
        - −1,2 %
      * - V_m/s
        - 9,6
        - 9.575
        - −0,3 %

   **Conclusion.** Perte de charge linéaire validée (détail :
   :ref:`validation_gaine_ashrae_ex6`). L'exemple 8 (réseau complet, deux
   méthodes de dimensionnement) est vérifié par
   ``test/Reference/test_ashrae2021_duct_examples.py``.

La scène livrée : la gaine spiralée de l'exemple 6
---------------------------------------------------

**Où la trouver.** Menu **Fichier > Exemples > 4 - Composants et utilités >
Gaine spiralee (ASHRAE 2021 ch. 21 ex. 6)**. Trois nœuds : la source d'air, la
**gaine** (op 600) et une note.

**Paramètres**, relevés dans le fichier livré :

.. list-table:: Paramètres de la scène
   :header-rows: 1
   :widths: 26 26 48

   * - Paramètre
     - Valeur
     - Sens
   * - Source (10)
     - ``f``
     - **0,56588 kg/s** — soit **470 L/s** d'air à 20 °C
   * - Source (10)
     - ``t`` / ``p``
     - **20 °C** / **1,013 bar** — état standard
   * - Gaine (600)
     - ``dmm``
     - **250 mm** — diamètre circulaire
   * - Gaine (600)
     - ``length``
     - **1,8 m** — la longueur du tronçon
   * - Gaine (600)
     - ``eps``
     - **0,12 mm** — rugosité de l'acier galvanisé spiralé
   * - Gaine (600)
     - ``choice_friction``
     - *colebrook* — et non la table de l'exemple

**Paramètres et valeurs de la scène livrée** (relevé du 07/12/2026) :

.. code-block:: text

   Source (10)   air 20,000 °C à 1,013 bar
   Gaine  (600)  u     = 9.5702 m/s
                 re    = 158302
                 lam   = 0.01915
                 dp    = 7.61 Pa
                 pout  = 1.01317 bar
                 t     = -        (pas de bilan thermique demandé)
                 rh    = -

**Ce que la scène montre, et qui n'est pas dans l'exemple.** L'exemple 6 d'ASHRAE
donne la perte de charge, et rien d'autre. La scène publie **les trois grandeurs
intermédiaires** :

* **la vitesse, 9,57 m/s** — au-dessus de la limite usuelle de 7,5 m/s en gaine
  principale pour le bruit. C'est la première chose à regarder sur un réseau, et
  l'exemple du livre ne la donne pas parce qu'elle se calcule de tête ;
* **Reynolds, 158 302** — franchement turbulent, donc Colebrook est légitime et
  la rugosité compte ;
* **λ, 0,01915** — le coefficient de Colebrook pour ε/D = 0,12/250 = 4,8 × 10⁻⁴.

**Le piège du choix de méthode.** La scène est réglée sur **colebrook**, pas sur
la table de l'exemple 6. C'est le bon choix pédagogique — c'est le calcul que
fait la classe `Aeraulic` — mais il ne faut pas s'attendre au chiffre exact du
livre au centième : la table d'ASHRAE est une lecture graphique arrondie. La
confrontation à la table est faite plus haut (:ref:`validation_gaine_ashrae_ex6`)
et dans le test `test_ashrae2021_duct_examples.py`.

**L'ordre de grandeur à retenir** : **4,23 Pa/m** (7,61 Pa sur 1,8 m). C'est la
valeur qui décide de la longueur admissible d'un réseau : à 4,23 Pa/m, un
ventilateur de 500 Pa ne pousse l'air que sur **118 m** de gaine droite, sans
compter les coudes ni les terminaux.

.. admonition:: Ce que cette section ne prétend pas
   :class: note

   La scène n'est pas une validation nouvelle : elle **rejoue** l'exemple déjà
   validé par le test. Son intérêt est de publier la vitesse, le Reynolds et le
   coefficient de frottement que le tableau de l'exemple ne donne pas.


