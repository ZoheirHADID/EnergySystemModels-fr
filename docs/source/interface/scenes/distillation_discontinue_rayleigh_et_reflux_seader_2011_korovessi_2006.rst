.. _scene_distillation_discontinue_rayleigh_et_reflux_seader_2011_korovessi_2006:

Distillation discontinue - Rayleigh et reflux (Seader 2011, Korovessi 2006)
===========================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_distillation_discontinue_rayleigh_et_reflux_seader_2011_korovessi_2006.svg
   :alt: Scène Distillation discontinue - Rayleigh et reflux (Seader 2011, Korovessi 2006)
   :align: center
   :width: 454px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Trois distillations discontinues publiées : un alambic simple (Seader 2011, exemple 13.1), une colonne à reflux constant et la même colonne à distillat constant (Korovessi et Linninger 2006, exemples 5.2 et 5.3).

**Nœuds employés** (6 nœuds, 3 liaisons) : Distillation discontinue ×3, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Distillation discontinue - Rayleigh et reflux (Seader 2011, Korovessi 2006)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** L'alambic laisse **6,52 kmol** après 9,35 h (publié : 6,52 kmol et 9,35 h). À reflux constant, le distillat moyen est à 0,9004 (publié : 0,9001). À distillat constant, le reflux finit à 2,5944 (publié : 2,5926). Voir :doc:`../../002-thermodynamic_cycles/distillation_discontinue`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Rayleigh
     - Distillation discontinue
     - Résidu (mol) = 6521.2 ; Distillat (mol) = 93479 ; Fraction du léger dans le résidu = 0.05
   * - Reflux constant
     - Distillation discontinue
     - Résidu (mol) = 94.031 ; Distillat (mol) = 38.969 ; Fraction du léger dans le résidu = 0.47551
   * - Distillat constant
     - Distillation discontinue
     - Résidu (mol) = 94.002 ; Distillat (mol) = 38.998 ; Fraction du léger dans le résidu = 0.4755
   * - Référence
     - Libelle
     - Texte = J. D. Seader, Separation Process Principles (2011), exemple 13.1, p. 474 : 100 kmol à 50 %, alpha 2,41 ; ; résidu 6,52 kmol à 5 % après 9,35 h. E. Korovessi et A. Linninger, Batch Processes (2006), exemples 5.2 et 5.3, ; p. 115 et 117 : reflux 1,82, résidu à 0,4755, distillat moyen 0,9001 en 0,999 h ; à distillat constant, le ; reflux finit à 2,5926.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Distillat : 93479 mol ; Durée : 33652 s ; Part du léger récupérée : 0.993 ; Fraction du distillat au début : 0.707 ; Fraction moyenne du distillat : 0.531 ; Fraction du distillat à la fin : 0.113 ; Valeurs = 93479 ; 33652 ; 0.993 ; 0.707 ; 0.531 ; 0.113 ; Source = Distillation discontinue
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Reflux constant, durée : 3596 s ; Distillat constant, durée : 3582 s ; Distillat constant : 39.0 mol ; Reflux constant, distillat : 39.0 mol ; Distillat constant, reflux à la fin : 2.59 ; Reflux constant, fraction moyenne du distillat : 0.900 ; Valeurs = 3596 ; 3582 ; 39.0 ; 39.0 ; 2.59 ; 0.900 ; Source = Distillation discontinue, Distillation discontinue

Validation
----------

**Exemples publiés rejoués : Seader 2011, ex. 13.1 ; Korovessi et Linninger 2006, ex. 5.2 et 5.3.** Les valeurs publiées et celles de la scène sont
données dans *Ce qu'on observe* ; tous les cas et leurs écarts sont dans
:doc:`../../002-thermodynamic_cycles/distillation_discontinue`. Vérifié à chaque exécution de la suite de la bibliothèque par
``test/PyqtSimulator/test_scenes_liquefaction_garnissage.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
