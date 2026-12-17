.. _refrigerant_transcritique:

Régime transcritique du CO2 — pression de refoulement optimale
==============================================================

Au-dessus du point critique du dioxyde de carbone (**31,0 °C**), il n'y a plus de
condensation : la chaleur est rejetée par refroidissement sensible à pression
**supercritique**, et le COP passe par un maximum pour une pression de
refoulement donnée. La fonction ``pression_optimale`` donne cette pression, sans
simuler le cycle.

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

    te   0.0  tc 40.0  K/C - -> p_opt  101.78 bar (eq. 15)
    te   5.0  tc 40.0  K/C - -> p_opt  100.55 bar (eq. 15)
    te   0.0  tc 35.0  K/C - -> p_opt   87.89 bar (eq. 15)
    te   0.0  tc 40.0  K/C 0.1 -> p_opt   98.17 bar (eq. 13)
    te -10.0  tc 40.0  K/C - -> p_opt  104.25 bar (eq. 15)

Lecture : la pression optimale **croît** avec la température de sortie du
refroidisseur de gaz (87,9 bar à 35 °C, 101,8 bar à 40 °C) et **décroît** quand
le compresseur perd du rendement avec la pression (98,2 bar à K/C = 0,1, contre
101,8 bar à K/C nul). Le premier point se vérifie à la main : éq. (15) donne
2,778 × 40 − 9,34 = **101,78 bar**.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 22 48 30

   * - Paramètre
     - Effet
     - Domaine publié
   * - ``tc``
     - premier levier : environ +2,8 bar par kelvin de sortie du refroidisseur
       de gaz
     - 30 à 60 °C
   * - ``te``
     - effet faible : −0,25 bar par kelvin à tc = 40 °C
     - −10 à 20 °C
   * - ``kc``
     - à renseigner si le rendement isentropique du compresseur baisse avec la
       pression ; abaisse la pression optimale
     - 0 à 0,2 (au-delà : ``ValueError``)

Variante exécutée : refroidisseur de gaz plus ou moins chaud
------------------------------------------------------------

.. code-block:: python

    from ThermodynamicCycles.Refrigeration.TranscriticalCO2 import pression_optimale

    # variante : effet de la température de sortie du refroidisseur de gaz, à te = -5 °C,
    # pour un compresseur dont le rendement est indépendant de la pression (K/C nul)
    # ou qui en perd avec elle (K/C = 0,2)
    print("tc (°C)   K/C nul   K/C 0,2")
    for tc in (32, 36, 40, 44, 48):
        p0 = pression_optimale(-5.0, tc)['p_opt_bar']
        p2 = pression_optimale(-5.0, tc, 0.2)['p_opt_bar']
        print(f"  {tc:3d}    {p0:7.2f}   {p2:7.2f}")

Sortie réelle :

.. code-block:: text

    tc (°C)   K/C nul   K/C 0,2
       32      80.16     78.33
       36      91.59     86.14
       40     103.02     93.96
       44     114.44    101.77
       48     125.87    109.59

Lecture : de 32 à 48 °C en sortie de refroidisseur de gaz, la pression optimale
passe de 80 à 126 bar avec un compresseur à rendement constant, et de 78 à
110 bar quand il perd du rendement avec la pression (K/C = 0,2). Au-delà de
120 bar, la fonction ajoute un avertissement : le point sort du domaine simulé
par les auteurs (71 à 120 bar).

.. figure:: ../images/002_transcritical_co2_popt.svg
   :alt: Pression de refoulement optimale du CO2 transcritique selon la température en sortie du refroidisseur de gaz

   La même variante en courbe : te = -5 °C, tc porté de 32 à 48 °C. La courbe
   bleue est le compresseur à rendement constant (kc nul), la rouge celui dont
   le rendement baisse avec la pression (kc = 0,2 K/C). Le trait vertical
   marque le point critique à 31 °C — en dessous, ce n'est plus un cycle
   transcritique, le CO2 condense. Le trait horizontal marque la borne haute
   du domaine publié (120 bar) : au-delà, la fonction ajoute un avertissement.
   À droite, l'écart entre les deux courbes s'élargit — plus le refroidisseur
   de gaz est chaud, plus le rendement du compresseur compte.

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

Validation chiffrée : éq. (13) et (15) de Liao 2000
---------------------------------------------------

**Résultat.** La fonction rend exactement les équations publiées aux cinq
points testés, et retrouve la Fig. 10 (≈ 102 bar à te = 0 °C, tc = 40 °C).

**Source** (relue sur l'image des pages) : S. M. Liao, T. S. Zhao, A. Jakobsen,
*Applied Thermal Engineering* 20 (2000) 831-841, **éq. (13) p. 839** et **éq.
(15) p. 840** ; **Fig. 10 p. 840**. Écart annoncé par les auteurs entre les
corrélations et leurs simulations : moins de 1 %.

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

    te+0_tc40 : article 101.78 bar, bibliothèque 101.78 bar (+0.0 %)
    te-5_tc35 : article  88.73 bar, bibliothèque  88.73 bar (+0.0 %)
    te+10_tc40 : article  99.31 bar, bibliothèque  99.31 bar (+0.0 %)
    te+0_tc40_KC0.1 : article  98.17 bar, bibliothèque  98.17 bar (+0.0 %)
    te+10_tc40_KC0.0 : article  99.65 bar, bibliothèque  99.65 bar (+0.0 %)

**Historique.** Jusqu'au 09/12/2026, les signes des deux équations étaient mal
recopiés dans la bibliothèque (+18 à +44 % sur la pression). Corrigé par la
bibliothèque (04f563fa), sans option pour retrouver l'ancien calcul : c'était
une erreur, pas un choix de modèle.

**Consigne.** Contrôle de cohérence : à K/C = 0, l'éq. (13) retrouve l'éq. (15)
à mieux que 0,4 % (99,65 contre 99,31 bar à te = 10 °C).

.. admonition:: Validation : Liao et al. 2000, éq. (13) p. 839 et (15) p. 840, relu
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
        - 101.78
        - 0
      * - te+10_tc40_KC0.0
        - 99,65 bar
        - 99.65
        - 0

   **Conclusion.** Pression optimale validée sur les deux corrélations (détail :
   :ref:`validation_co2_liao`). Le COP du cycle n'est pas calculé par ce module.
