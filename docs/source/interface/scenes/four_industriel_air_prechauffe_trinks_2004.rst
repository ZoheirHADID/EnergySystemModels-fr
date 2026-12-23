.. _scene_four_industriel_air_prechauffe_trinks_2004:

Four industriel - air prechauffe (Trinks 2004)
==============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_four_industriel_air_prechauffe_trinks_2004.svg
   :alt: Scène Four industriel - air prechauffe (Trinks 2004)
   :align: center
   :width: 371px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** scène livrée dont la description reste à rédiger.

**Nœuds employés** (3 nœuds, 0 liaisons) : Four industriel (puissance des brûleurs) ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Four industriel - air prechauffe (Trinks 2004)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** voir les valeurs affichées ci-dessous.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Four de craquage, air à 400 °F
     - Four industriel (puissance des brûleurs)
     - Débit de combustible (kg/s) = 0.45208 ; Puissance des brûleurs (PCS) (W) = 2.509e+07 ; Rendement (PCS) = 0.46723
   * - Four à sole mobile, air ambiant
     - Four industriel (puissance des brûleurs)
     - Débit de combustible (kg/s) = 0.054451 ; Puissance des brûleurs (PCS) (W) = 3.0221e+06 ; Rendement (PCS) = 0.32003
   * - Référence
     - Libelle
     - Texte = Trinks et al., Industrial Furnaces (6e éd., 2004), exemples 5.1 p. 201 et 7.1 p. 316, gaz naturel pris comme du méthane. ; Fumées 2 060 °F, air 400 °F, 5 % d'excès : 86,3 MBtu/h bruts (25,29 MW). ; Fumées 2 200 °F, air ambiant, 10 % d'excès : 10,6 MBtu/h (3,107 MW). ; La charge est saisie par sa chaleur utile (1 kg/s de 0 à 100 °C), la source ne donne que la puissance.

Validation
----------

**Aucun exemple publié n'est rejoué dans cette scène.** Elle montre le
fonctionnement des nœuds qu'elle assemble ; ses valeurs ne sont confrontées à
aucun article ni à aucun exemple résolu. Les modèles qu'elle emploie peuvent
l'être séparément : voir l'encadré *Validation* de leur page. Une scène de
validation par un cas publié reste **à construire** pour cette configuration
(demande du 08/12/2026, suivie dans la feuille de route du guide).

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
