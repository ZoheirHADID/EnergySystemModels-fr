.. _scene_groupe_froid_a_charge_partielle_ashrae_2024_ch_43_fig_13:

Groupe froid a charge partielle (ASHRAE 2024 ch. 43 fig. 13)
============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_groupe_froid_a_charge_partielle_ashrae_2024_ch_43_fig_13.svg
   :alt: Scène Groupe froid a charge partielle (ASHRAE 2024 ch. 43 fig. 13)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** groupe à vis, courbe « 5 K », points de contrôle 52 et 72 %

**Nœuds employés** (5 nœuds, 2 liaisons) : Groupe froid à charge partielle ×2, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Groupe froid a charge partielle (ASHRAE 2024 ch. 43 fig. 13)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** puissance compresseur / nominale (%) à 52 % : **48,72** (publié : 48,90) ; puissance compresseur / nominale (%) à 72 % : 68,15 (publié : 68,10).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Groupe à vis, 52 % de charge
     - Groupe froid à charge partielle
     - Taux de charge PLR (-) = 0.520 ; Facteur d'EER (-) = 1.0674 ; EER réel (-) = 5.337
   * - Groupe à vis, 72 % de charge
     - Groupe froid à charge partielle
     - Taux de charge PLR (-) = 0.720 ; Facteur d'EER (-) = 1.0565 ; EER réel (-) = 5.283
   * - Référence
     - Libelle
     - Texte = ASHRAE Handbook HVAC Systems and Equipment 2024 (SI), ch. 43, Fig. 13 p. 43.15 ; Groupe à vis, courbe « 5 K de moins à l'entrée du condenseur », 9 points relevés (15 à 100 %). ; Contrôle hors construction : 52 % -> 48,9 % ; 72 % -> 68,1 % de puissance lus (EER nominal arbitraire).
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Facteur d'EER : 1.07 ; Puissance compresseur : 9.74 kW ; Puissance compresseur / nominale : 48.7 % ; Valeurs = 1.07 ; 9.74 ; 48.7 ; Source = Groupe froid à charge partielle
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Facteur d'EER : 1.06 ; Puissance compresseur : 13.6 kW ; Puissance compresseur / nominale : 68.2 % ; Valeurs = 1.06 ; 13.6 ; 68.2 ; Source = Groupe froid à charge partielle

Validation : ch. 43, Fig. 13 p. 43.15
-------------------------------------

**Source.** ASHRAE, *ASHRAE Handbook-Heating, Ventilating, and Air Conditioning*, 2024 SI, 2024 — ch. 43, Fig. 13 p. 43.15 (clé de registre ``ashrae_hvac_systems_equipment_2024``).

**L'exemple publié.** groupe à vis, courbe « 5 K », points de contrôle 52 et 72 %

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - puissance compresseur / nominale (%) à 52 %
     - 48,90
     - **48,72**
     - **−0,37 %**
     - ± 0,5000
   * - puissance compresseur / nominale (%) à 72 %
     - 68,10
     - **68,15**
     - **+0,07 %**
     - ± 0,5000

**Écart connu du modèle, déclaré.** Interpolation linéaire du facteur d'EER entre les 9 points relevés : 48,72 % pour 48,9 et 68,15 % pour 68,1 (lecture de la figure à ~0,3 point).

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
