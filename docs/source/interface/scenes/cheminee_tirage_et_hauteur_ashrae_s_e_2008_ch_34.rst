.. _scene_cheminee_tirage_et_hauteur_ashrae_s_e_2008_ch_34:

Cheminee - tirage et hauteur (ASHRAE S&E 2008 ch. 34)
=====================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_cheminee_tirage_et_hauteur_ashrae_s_e_2008_ch_34.svg
   :alt: Scène Cheminee - tirage et hauteur (ASHRAE S&E 2008 ch. 34)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** fumées 180 °C, 30 m x 0,6 m ; hauteur en 610 mm

**Nœuds employés** (5 nœuds, 2 liaisons) : Afficheur multi-signaux ×2, Cheminée (tirage), Cheminée (dimensionnement), Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Cheminee - tirage et hauteur (ASHRAE S&E 2008 ch. 34)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** tirage théorique (Pa) : **131,1** (publié : 131,0) ; vitesse (m/s) : 9,013 (publié : 9,010) ; hauteur (m) : 9,432 (publié : 9,464).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Cheminée 0,6 m x 30 m (ex. 1)
     - Cheminée (tirage)
     - Tirage théorique (Pa) = 131.1 ; Pertes de charge (Pa) = 131.17 ; Dépression disponible au raccordement (Pa) = -0.068663
   * - Hauteur en 610 mm (ex. 2)
     - Cheminée (dimensionnement)
     - Diamètre intérieur (m) = 0.61 ; Hauteur (m) = 9.4318 ; Surpression à la température des fumées (Pa) = 0
   * - Référence
     - Libelle
     - Texte = ASHRAE HVAC Systems and Equipment 2008 (SI), ch. 34, ex. 1 p. 34.12 et ex. 2 p. 34.13-34.15. ; Publié : tirage 131 Pa, 9,01 m/s, 2,55 m³/s ; hauteur 9,464 m en diamètre 610 mm.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Débit-volume : 2.55 m³/s ; Vitesse des fumées : 9.01 m/s ; Coefficient de perte total : 4.15 ; Valeurs = 2.55 ; 9.01 ; 4.15 ; Source = Cheminée (tirage)
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Vitesse des fumées : 13.8 m/s ; Hauteur : 9.43 m ; Valeurs = 13.8 ; 9.43 ; Source = Cheminée (dimensionnement)

Validation : ch. 34, ex. 1 p. 34.12 et ex. 2 p. 34.15
-----------------------------------------------------

**Source.** ASHRAE, *ASHRAE Handbook-HVAC Systems and Equipment*, 2008 SI, 2008 — ch. 34, ex. 1 p. 34.12 et ex. 2 p. 34.15 (clé de registre ``ashrae_hvac_systems_equipment_2008``).

**L'exemple publié.** fumées 180 °C, 30 m x 0,6 m ; hauteur en 610 mm

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - tirage théorique (Pa)
     - 131,0
     - **131,1**
     - **+0,08 %**
     - ± 1,000
   * - vitesse (m/s)
     - 9,010
     - **9,013**
     - **+0,03 %**
     - ± 0,0200
   * - hauteur (m)
     - 9,464
     - **9,432**
     - **−0,34 %**
     - ± 0,0600

**Conclusion.** Relevé du 2026-12-25 : les **3 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
