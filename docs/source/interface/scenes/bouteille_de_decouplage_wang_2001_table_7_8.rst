.. _scene_bouteille_de_decouplage_wang_2001_table_7_8:

Bouteille de decouplage (Wang 2001 table 7.8)
=============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_bouteille_de_decouplage_wang_2001_table_7_8.svg
   :alt: Scène Bouteille de decouplage (Wang 2001 table 7.8)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** primaire 350 gpm à 40 °F, secondaire 170 gpm à 76 °F

**Nœuds employés** (7 nœuds, 5 liaisons) : Source_P_h ×2, Capteur ×2, Bouteille de découplage, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Bouteille de decouplage (Wang 2001 table 7.8)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** débit commun (kg/s) : **11,36** (publié : 11,36) ; retour groupe (°C) : 14,14 (publié : 14,17).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Bouteille de découplage
     - Bouteille de découplage
     - Débit du tube commun (> 0 : départ vers retour) (kg/s) = 11.356 ; Départ secondaire (°C) = 4.4444 ; Retour au générateur (°C) = 14.145
   * - Référence
     - Libelle
     - Texte = Wang, Handbook of Air Conditioning and Refrigeration, 2e éd. (2001), table 7.8 p. 7.42, ; charge 30 %, un groupe. Publié : 180 gpm dans la bouteille, retour groupe 57,5 °F.
   * - Sortie : Bouteille de découplage
     - Capteur
     - 4.4 °C ; 3.00 bar
   * - Sortie : Bouteille de découplage
     - Capteur
     - 14.1 °C ; 3.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Débit du tube commun (> 0 : départ vers retour) : 11.4 kg/s ; Valeurs = 11.4 ; Source = Bouteille de découplage

Validation : table 7.8 p. 7.42
------------------------------

**Source.** S. K. Wang, *Handbook of Air Conditioning and Refrigeration*, 2e éd., McGraw-Hill, 2001 — table 7.8 p. 7.42 (clé de registre ``wang_2001_hvac``).

**L'exemple publié.** primaire 350 gpm à 40 °F, secondaire 170 gpm à 76 °F

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - débit commun (kg/s)
     - 11,36
     - **11,36**
     - **−0,00 %**
     - ± 0,0400
   * - retour groupe (°C)
     - 14,17
     - **14,14**
     - **−0,15 %**
     - ± 0,0600

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
