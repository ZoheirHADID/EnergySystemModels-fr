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

    te   0.0  tc 40.0  K/C - -> p_opt  120.46 bar (eq. 15)
    te   5.0  tc 40.0  K/C - -> p_opt  119.23 bar (eq. 15)
    te   0.0  tc 35.0  K/C - -> p_opt  106.57 bar (eq. 15)
    te   0.0  tc 40.0  K/C 0.1 -> p_opt   97.81 bar (eq. 13)
    te -10.0  tc 40.0  K/C - -> p_opt  122.93 bar (eq. 15)

Lecture : la pression optimale **croît** avec la température de sortie du
refroidisseur de gaz (106,6 bar à 35 °C, 120,5 bar à 40 °C) et **décroît** quand
le compresseur perd du rendement avec la pression (97,8 bar à K/C = 0,1, contre
120,5 bar à K/C nul). Le premier point se vérifie à la main : éq. (15) donne
2,778 × 40 + 9,34 = **120,46 bar**.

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

.. admonition:: Validation : l'exemple publié
   :class: validation

   **Liao, Zhao & Jakobsen (2000) : éq. (13) et (15) p. 839**, relues dans
   l'article ; écart annoncé par les auteurs entre la corrélation et la
   simulation **inférieur à 1 %**. Le point te = 0 °C, tc = 40 °C →
   **120,46 bar** est retrouvé à la main (2,778 × 40 + 9,34).

   Vérifié par ``test/ThermodynamicCycles/Refrigeration/test_transcritical_co2.py``.

   Source : **S. Liao, T. S. Zhao, A. Jakobsen, *A correlation of optimal heat
   rejection pressures in transcritical carbon dioxide cycles*, Applied Thermal
   Engineering 20 (2000) 831-841**, éq. 13 et 15, p. 839.
