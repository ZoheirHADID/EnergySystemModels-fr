.. _scene_colonne_a_garnissage_stichlmair_1989_trambouze_1999:

Colonne a garnissage (Stichlmair 1989, Trambouze 1999)
======================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_colonne_a_garnissage_stichlmair_1989_trambouze_1999.svg
   :alt: Scène Colonne a garnissage (Stichlmair 1989, Trambouze 1999)
   :align: center
   :width: 620px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Quatre calculs publiés de colonnes à garnissage : l'état d'une colonne à selles de Berl (Stichlmair 1989), un diamètre et une hauteur par HETP (Trambouze 1999), une hauteur par unités de transfert (Cussler 2009).

**Nœuds employés** (5 nœuds, 0 liaisons) : Hauteur de garnissage (HETP, NUT) ×2, Colonne à garnissage (existante), Colonne à garnissage (diamètre), Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Colonne a garnissage (Stichlmair 1989, Trambouze 1999)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** La colonne donnée est à **62,6 %** de l'engorgement et perd 539,88 Pa/m (publié : 539,81). Le diamètre calculé vaut 2,42 m (publié : 2,42) et les hauteurs 6,24 m (publié : 6,36) et 3,19 m (publié : 3,2). Voir :doc:`../../002-thermodynamic_cycles/colonne_garnissage`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Colonne donnée
     - Colonne à garnissage (existante)
     - Vitesse superficielle du gaz (m/s) = 0.4 ; Vitesse superficielle du liquide (m/s) = 0.005 ; Vitesse du gaz à l'engorgement (m/s) = 0.63943
   * - Diamètre
     - Colonne à garnissage (diamètre)
     - Diamètre (m) = 2.423 ; Section (m2) = 4.6111 ; Vitesse superficielle du gaz (m/s) = 0.060931
   * - Hauteur par HETP
     - Hauteur de garnissage (HETP, NUT)
     - Hauteur de garnissage (m) = 6.2407 ; Hauteur équivalente à un étage théorique (m) = 0.50207
   * - Hauteur par NUT
     - Hauteur de garnissage (HETP, NUT)
     - Hauteur de garnissage (m) = 3.1903 ; Nombre d'unités de transfert = 8.7152 ; Hauteur d'une unité de transfert (m) = 0.36606
   * - Référence
     - Libelle
     - Texte = Stichlmair, Bravo et Fair (1989), annexe A, p. 27 et 28 : selles de Berl 25 mm, 539,81 Pa/m, engorgement à ; 0,64 m/s. P. Trambouze, Le Raffinage du pétrole, tome 4 (1999), p. 79 et 80 : IMTP 25 mm, diamètre 2,42 m, ; HETP 0,51 m, hauteur 6,36 m. E. L. Cussler, Diffusion (2009), exemple 10.3-1, p. 318 : absorption de CO2, ; hauteur 3,2 m.

Validation
----------

**Exemples publiés rejoués : Stichlmair 1989, p. 27-28 ; Trambouze 1999, p. 79-80 ; Cussler 2009, p. 318.** Les valeurs publiées et celles de la scène sont
données dans *Ce qu'on observe* ; tous les cas et leurs écarts sont dans
:doc:`../../002-thermodynamic_cycles/colonne_garnissage`. Vérifié à chaque exécution de la suite de la bibliothèque par
``test/PyqtSimulator/test_scenes_liquefaction_garnissage.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
