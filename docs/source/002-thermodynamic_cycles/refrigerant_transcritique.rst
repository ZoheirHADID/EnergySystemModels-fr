.. _refrigerant_transcritique:

Régime transcritique du CO2 — pression de refoulement optimale
==============================================================

Au-dessus du point critique du dioxyde de carbone (**31,0 °C**), il n'y a plus de
condensation : la chaleur est rejetée par refroidissement sensible à pression
**supercritique**, et le COP passe par un maximum pour une pression de
refoulement donnée. La fonction ``pression_optimale`` donne cette pression, sans
simuler le cycle.

.. warning::

   **Ne pas utiliser** ``pression_optimale`` **en l'état** (relevé le 2026-12-09).
   Les signes des éq. (13) et (15) de Liao *et al.* sont mal recopiés : la
   fonction surestime la pression optimale de **18 à 21 %** sans ``K/C`` et
   jusqu'à **44 %** avec. Calculer la pression avec les équations de l'article
   (voir :ref:`validation_co2_liao`) jusqu'à la correction de la bibliothèque.

Ce qu'elle prend et ce qu'elle rend
-----------------------------------

.. list-table::
   :header-rows: 1
   :widths: 22 48 30

   * - Entrée
     - Sens
     - Unité
   * - ``te``
     - température d'évaporation
     - °C
   * - ``tc``
     - température en sortie du refroidisseur de gaz
     - °C
   * - ``kc``
     - sensibilité du rendement isentropique à la pression de refoulement
       (``K/C``) ; à ``None``, le rendement est supposé **indépendant** de la
       pression (éq. 15)
     - 0 à 0,2

Elle rend ``p_opt_bar``, le numéro d'**équation** employée (13 ou 15), et les
``avertissements`` qui signalent un domaine dépassé.

.. code-block:: python

    from ThermodynamicCycles.Refrigeration.TranscriticalCO2 import pression_optimale

    for te, tc, kc in [(0.0, 40.0, None), (5.0, 40.0, None), (0.0, 35.0, None),
                       (0.0, 40.0, 0.1), (-10.0, 40.0, None)]:
        r = pression_optimale(te, tc, kc)
        print(f"te {te:5.1f}  tc {tc:4.1f}  K/C {('-', kc)[kc is not None]}"
              f" -> p_opt {r['p_opt_bar']:7.2f} bar (eq. {r['equation']})")

Sortie réelle :

.. code-block:: text

    te   0.0  tc 40.0  K/C - -> p_opt  120.46 bar (eq. 15)
    te   5.0  tc 40.0  K/C - -> p_opt  119.23 bar (eq. 15)
    te   0.0  tc 35.0  K/C - -> p_opt  106.57 bar (eq. 15)
    te   0.0  tc 40.0  K/C 0.1 -> p_opt   97.81 bar (eq. 13)
    te -10.0  tc 40.0  K/C - -> p_opt  122.93 bar (eq. 15)

Lecture : la pression optimale **croît** avec la température de sortie du
refroidisseur de gaz (106,6 bar à 35 °C, 120,5 bar à 40 °C) et **décroît** quand
le compresseur perd du rendement avec la pression (97,8 bar à K/C = 0,1, contre
120,5 bar à K/C nul). **Ces valeurs sont fausses** : l'éq. (15) de l'article
donne 2,778 × 40 − 9,34 = **101,78 bar** au premier point, pas 120,46.

Pièges
------

- **Sous 31 °C, ce n'est plus un cycle transcritique** : le CO2 condense. La
  fonction rend quand même une valeur, mais l'avertissement « SOUS-critique »
  dit que le modèle ne s'applique pas.
- **Le module ne calcule pas le COP** : il donne la pression optimale, le cycle
  se calcule ensuite avec les modèles habituels (compresseur, refroidisseur de
  gaz, détente).
- **Le paramètre** ``K/C`` **hors de 0 à 0,2 lève** ``ValueError`` : la
  corrélation (éq. 13) n'a été ajustée que sur ce domaine.
- **Température d'évaporation au-delà de 20 °C** : signalée, comme hors du
  domaine simulé par les auteurs.

.. _validation_co2_liao:

Validation chiffrée : éq. (13) et (15) de Liao 2000 — échec
-----------------------------------------------------------

**Résultat.** **Échec.** La fonction s'écarte de l'article de +18 à +44 %. La
cause est une recopie de signes, pas une imprécision du modèle.

**Source** (relue sur l'image des pages) : S. M. Liao, T. S. Zhao, A. Jakobsen,
*Applied Thermal Engineering* 20 (2000) 831-841, **éq. (13) p. 839** et **éq.
(15) p. 840** ; **Fig. 10 p. 840** (≈ 102 bar lus à te = 0 °C, tc = 40 °C).

.. code-block:: python

    from ThermodynamicCycles.Refrigeration.TranscriticalCO2 import pression_optimale

    # Liao, Zhao & Jakobsen (2000), Applied Thermal Engineering 20, 831-841 :
    # éq. (13) p. 839 et éq. (15) p. 840, recopiées ici telles qu'imprimées.
    def eq15(te, tc):
        return (2.778 - 0.0157 * te) * tc + (0.381 * te - 9.34)

    def eq13(te, tc, kc):
        return ((2.7572 + 0.1304 * te - 3.072 * kc) / (1 + 0.0538 * te + 0.1606 * kc) * tc
                - (8.7946 + 0.02605 * te - 105.48 * kc) / (1 + 0.05163 * te + 0.2212 * kc))

    for te, tc, kc in [(0.0, 40.0, None), (-5.0, 35.0, None), (10.0, 40.0, None),
                       (0.0, 40.0, 0.1), (10.0, 40.0, 0.0)]:
        lib = pression_optimale(te, tc, kc)['p_opt_bar']
        pub = eq15(te, tc) if kc is None else eq13(te, tc, kc)
        nom = f"te{te:+.0f}_tc{tc:.0f}" + ("" if kc is None else f"_KC{kc}")
        print(f"{nom} : article {pub:6.2f} bar, bibliothèque {lib:6.2f} bar ({(lib / pub - 1) * 100:+.1f} %)")

Sortie réelle :

.. code-block:: text

    te+0_tc40 : article 101.78 bar, bibliothèque 120.46 bar (+18.4 %)
    te-5_tc35 : article  88.73 bar, bibliothèque 107.41 bar (+21.1 %)
    te+10_tc40 : article  99.31 bar, bibliothèque 117.99 bar (+18.8 %)
    te+0_tc40_KC0.1 : article  98.17 bar, bibliothèque  97.81 bar (-0.4 %)
    te+10_tc40_KC0.0 : article  99.65 bar, bibliothèque 143.46 bar (+44.0 %)

**Pourquoi.** L'article imprime « + (0,381 te − 9,34) » ; la bibliothèque code
« + 0,381 te + 9,34 ». Dans l'éq. (13), les termes en te et K/C sont soustraits
au lieu d'être ajoutés, et le second quotient est ajouté au lieu d'être
soustrait. Le cas K/C = 0,1 à te = 0 tombe juste (−0,4 %) par compensation.

**Consigne.** En attendant la correction, utiliser les fonctions ``eq15`` et
``eq13`` ci-dessus. Contrôle de cohérence : à K/C = 0, l'éq. (13) doit retrouver
l'éq. (15) à 1 % près (99,65 contre 99,31 bar à te = 10 °C).

.. admonition:: Validation : Liao et al. 2000, éq. (13) p. 839 et (15) p. 840, relu — échec
   :class: validation

   **Montage** : ``pression_optimale`` contre les équations recopiées de
   l'article, cinq points.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié (éq.)
        - Modèle
        - Écart
      * - te+0_tc40
        - 101,78 bar
        - 120.46
        - +18,4 %
      * - te+10_tc40_KC0.0
        - 99,65 bar
        - 143.46
        - +44,0 %

   **Conclusion.** Fonction non validée : erreur de recopie des signes,
   signalée à la bibliothèque (BUGS_LIB, 2026-12-09). Détail :
   :ref:`validation_co2_liao`.
