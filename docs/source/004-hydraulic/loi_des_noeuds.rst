.. _loi_des_noeuds:

Loi des nœuds hydrauliques
==========================

.. figure:: ../images/schema_loi_des_noeuds.svg
   :alt: Deux courants entrent dans un nœud, un seul en sort
   :align: center
   :width: 100%

   Les trois règles d'un nœud : une pression, la somme des débits, le mélange des enthalpies.

Lorsqu'on connecte des ports (``Fluid_connect``), ils forment un **nœud
hydraulique**. La loi de nœud (``Connect._apply_kirchhoff_law``) impose :

1. **Homogénéité des pressions** — tous les ports d'un nœud partagent le même
   potentiel (comme les nœuds d'un circuit).
2. **Conservation du débit (KCL)** — débit entrant = débit sortant
   (répartiteur / collecteur).
3. **Mélange masse + énergie** — quand plusieurs flux convergent, le nœud calcule
   lui-même le mélange :

   .. math::

      \dot m_{\text{out}} = \sum_i \dot m_i
      \qquad
      h_{\text{mix}} = \dfrac{\sum_i \dot m_i\, h_i}{\sum_i \dot m_i}

   Ainsi un **mélangeur** est une simple loi de nœud (pas besoin d'un modèle
   dédié) : deux flux qui entrent dans un même point sont mélangés
   automatiquement.

C'est l'analogue de la loi des nœuds de Kirchhoff en électricité : le débit
joue le rôle du courant, la pression celui du potentiel (voir
:doc:`propagation_pression`). Un exemple exécuté sur un circuit série est dans
:doc:`resolution_circuit`.

Deux scènes livrées pour éprouver la loi
----------------------------------------

Deux branches, deux coudes différents
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Où la trouver.** **Fichier > Exemples > 3 - Hydraulique > Loi des noeuds >
Coudes 90 - influence du rayon R-D sur le debit**.

Le montage est minimal, et c'est ce qui fait sa valeur : une alimentation de
**20 m³/h**, un **nœud de pression** (op 977) qui se comporte comme une division
idéale, puis **deux branches symétriques** — même DN40, même longueur — qui ne
diffèrent que par **16 coudes 90°** chacune : R/D = **1,5** sur la branche A,
R/D = **1,0** sur la branche B.

La loi des nœuds impose que le débit se partage ; **c'est la perte de charge des
coudes qui décide dans quelles proportions**.

**Paramètres et valeurs de la scène livrée** (relevé du 06/12/2026) :

.. code-block:: text

   État : converged, résidu max 1.1e-16 < tolérance 1e-08 (22 évaluations)

   Alimentation (10)              eau 25 °C, 20 m³/h, 2,0 bar
   Division idéale (977)          DN40, rugosité 0,046 mm
   32 coudes (540)                DN40, R/D = 1,5 (branche A) et 1,0 (branche B)
   Débit branche A (670)          display = 10.4 m³/h
   Débit branche B (670)          display = 9.6 m³/h
   Pression avant sortie A (670)  display = 1.0 bar
   Pression avant sortie B (670)  display = 1.0 bar

**Ce que ça apprend.** Les deux branches sont **identiques au rayon de courbure
près**, et le débit se partage **10,4 / 9,6** soit **52 / 48 %** : un écart de
**8 %** pour 0,5 de différence sur R/D. C'est peu, mais c'est exactement l'ordre de
grandeur de l'écart de coefficient ζ entre R/D = 1,5 et R/D = 1,0. Les deux
pressions de sortie affichent **la même valeur** (1,0 bar) : c'est bien le **même
nœud** qui alimente les deux, et la loi est respectée — Q₁ + Q₂ = 20 m³/h.

**Pourquoi ça compte.** Un réseau où deux antennes ont des rayons de coude
différents n'est **pas** équilibré, même si les longueurs et les diamètres sont
identiques. L'écart est faible ici (8 %), mais il se cumule sur une installation
réelle avec des dizaines de coudes et des diamètres différents.

Une pompe, deux branches, un point de fonctionnement
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Où la trouver.** **Loi des noeuds > Pompe - deux branches en pression**.
Montage plus réaliste : une pompe à courbe alimente un nœud de distribution qui
sépare vers **deux branches DN40 de 150 m**, et les deux se rejoignent.

**Paramètres et valeurs de la scène livrée** :

.. code-block:: text

   État : converged, résidu max 1.2e-15 < tolérance 1e-08 (20 évaluations)

   Source (10)                    estimation 7,234 kg/s, 15 °C, 1,0 bar
   Pompe (260)                    courbe 3 points, pdis 3,4 bar
                                  pref = 3.6019 bar  P arbre = 2.273 kW
                                  hmt = 26.56 m     eta = 0.764
                                  flowop = 24,036 m³/h (point réseau)
   Distribution (590)             DN40, Q = Q₁ + Q₂
   Branche A DN40 150 m (530)     v = 2.7642 m/s  re = 97109   dp = 260454.55 Pa
                                  pout = 1.0000 bar
   Branche B DN40 150 m (530)     v = 2.5490 m/s  re = 89548   dp = 225115.69 Pa
                                  pout = 1.2000 bar
   Capteur source                 display = 6.7 kg/s
   Capteur pompe                  display = 6.7 kg/s
   Capteur branche B              display = 3.2 kg/s

**Ce que ça apprend.** La pompe se place **d'elle-même** sur sa courbe : le
« point réseau » de 24,04 m³/h est le débit où sa hauteur (26,56 m) équilibre la
perte du réseau. **On ne le lui impose pas** — on donne la courbe et le réseau, le
solveur trouve l'intersection. C'est le comportement d'une pompe réelle, et c'est
ce qui distingue le solveur nodal d'un simple calcul de perte de charge.

Les deux branches ne donnent pas le même débit (les capteurs affichent **6,7** et
**3,2 kg/s** au total et sur B, donc A prend ≈ 3,5 kg/s) : leurs longueurs et
diamètres sont identiques, mais elles ne se rejoignent pas dans les mêmes
conditions de pression — **1,0 bar** contre **1,2 bar** en sortie. La loi des nœuds
n'impose pas l'égalité des débits, elle impose **la conservation de la masse** et
**l'égalité de pression au point de division**.

