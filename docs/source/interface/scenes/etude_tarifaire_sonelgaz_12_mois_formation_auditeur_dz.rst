.. _scene_etude_tarifaire_sonelgaz_12_mois_formation_auditeur_dz:

Etude tarifaire Sonelgaz 12 mois (formation Auditeur DZ)
========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_etude_tarifaire_sonelgaz_12_mois_formation_auditeur_dz.svg
   :alt: Scène Etude tarifaire Sonelgaz 12 mois (formation Auditeur DZ)
   :align: center
   :width: 239px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Un site algérien anonyme au tarif 41, sur 12 mois : comparaison des quatre tarifs, puissance souscrite, énergie réactive et heures de pointe.

**Nœuds employés** (2 nœuds, 0 liaisons) : Étude tarifaire Sonelgaz (Algérie), Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Etude tarifaire Sonelgaz 12 mois (formation Auditeur DZ)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Le T41 coûte **46 277 803,63 DA** par an (corrigé : 46 277 803,62) et reste le moins cher. Toutes les actions réunies font gagner 6,9 %. Voir :doc:`../../010-achat-energie/etudes_tarifaires_sonelgaz`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Site de 12 mois, T41, PMD 5 000 kW
     - Étude tarifaire Sonelgaz (Algérie)
     - Coût annuel en T41, TTC (DA) = 46277803.63 ; Coût annuel en T42, TTC (DA) = 51101188.81 ; Coût annuel en T43, TTC (DA) = 55129227.80
   * - Référence
     - Libelle
     - Texte = Formation « Auditeur énergétique DZ », site anonyme de 12 mois. Corrigé, DA/an TTC : T41 46 277 803,62 ; ; T42 51 101 188,82 ; T43 55 129 227,80 ; T44 60 738 624,06 (avec 375,60 cDA/kWh ; la CREG écrit 375,62). ; PMD de 5 000 à 4 000 kW : 310 200 DA HT, soit 369 138 TTC. Malus réactif : 879 336,37 DA HT. ; Compensation, pointe déplacée de 10 % et gain cumulé : calcul seul, sans corrigé.

Validation
----------

**Exemples publiés rejoués : corrigé de la formation « Auditeur énergétique DZ ».** Les valeurs publiées et celles de la scène sont
données dans *Ce qu'on observe* ; tous les cas et leurs écarts sont dans
:doc:`../../010-achat-energie/etudes_tarifaires_sonelgaz`. Vérifié à chaque exécution de la suite de la bibliothèque par
``test/PyqtSimulator/test_scenes_sonelgaz.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
