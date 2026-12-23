.. _scene_facture_sonelgaz_tarif_41_formation_auditeur_dz:

Facture Sonelgaz - tarif 41 (formation Auditeur DZ)
===================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_facture_sonelgaz_tarif_41_formation_auditeur_dz.svg
   :alt: Scène Facture Sonelgaz - tarif 41 (formation Auditeur DZ)
   :align: center
   :width: 225px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** La facture d'électricité HTA d'un site algérien en janvier 2025, au tarif 41 : trois postes horaires, énergie réactive, taxes et soutien de l'État.

**Nœuds employés** (2 nœuds, 0 liaisons) : Facture d'énergie, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Facture Sonelgaz - tarif 41 (formation Auditeur DZ)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** La facture vaut **166 108,83 DA** (corrigé : 166 108,83). Le total hors TVA est de 175 230,56 DA et la TVA de 33 293,81 DA ; le soutien de l'État retire ensuite 43 807,64 DA, ce qui explique un total plus bas que le hors-taxes. Voir :doc:`../../010-achat-energie/etudes_tarifaires_sonelgaz`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Facture de janvier, tarif 41
     - Facture d'énergie
     - Période facturée = mois (31 j) ; Total hors TVA = 175230.56 DA ; TVA = 33293.81 DA
   * - Référence
     - Libelle
     - Texte = Formation « Auditeur énergétique DZ », facture HTA d'un site anonyme, janvier 2025, tarif 41. ; Facture : 166 108,83 DA. Énergies facturées, majorations du comptage côté BT comprises : ; nuit 14 116,12, pointe 7 280,06, pleines 18 340,89 kWh ; 11 507,52 kvarh. Prix : CREG, 01/01/2016.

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
