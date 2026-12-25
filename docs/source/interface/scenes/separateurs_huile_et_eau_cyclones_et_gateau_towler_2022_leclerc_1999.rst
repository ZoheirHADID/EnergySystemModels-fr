.. _scene_separateurs_huile_et_eau_cyclones_et_gateau_towler_2022_leclerc_1999:

Separateurs - huile et eau, cyclones et gateau (Towler 2022, Leclerc 1999)
==========================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_separateurs_huile_et_eau_cyclones_et_gateau_towler_2022_leclerc_1999.svg
   :alt: Scène Separateurs - huile et eau, cyclones et gateau (Towler 2022, Leclerc 1999)
   :align: center
   :width: 553px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 1 t/h d'huile dans 5 t/h d'eau ; 4000 m³/h de gaz

**Nœuds employés** (7 nœuds, 4 liaisons) : Afficheur multi-signaux ×2, Séparateur huile / eau (dimensionnement), Cyclones (dimensionnement), Cyclone (existant), Filtre à gâteau (existant), Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Separateurs - huile et eau, cyclones et gateau (Towler 2022, Leclerc 1999)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** diamètre (m) : **1,201** (publié : 1,200) ; hauteur (m) : 2,402 (publié : 2,400) ; diamètre (m) : 0,4303 (publié : 0,4200). Sur les 5 grandeurs comparées ci-dessous, le plus grand écart est de 2,5 % (diamètre (m)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Décanteur huile / eau (ex. 16.4)
     - Séparateur huile / eau (dimensionnement)
     - Diamètre retenu (m) = 1.2011 ; Aire de l'interface (m2) = 1.133 ; Hauteur (vertical) (m) = 2.4022
   * - Batterie de cyclones (ex. 18.2)
     - Cyclones (dimensionnement)
     - Nombre de cyclones = 4 ; Diamètre d'un cyclone (m) = 0.43033 ; Hauteur de l'entrée (m) = 0.21517
   * - Quatre cyclones de 0,42 m (ex. 18.2)
     - Cyclone (existant)
     - Rendement de captage = 0.90284 ; Perte de charge (Pa) = 497.32 ; Vitesse d'entrée (m/s) = 15.747
   * - Filtre à gâteau, 1 h (Leclerc § 4.2)
     - Filtre à gâteau (existant)
     - Volume de filtrat (m3) = 19.298 ; Débit de filtrat final (m3/s) = 0.002746 ; Perte de charge finale (Pa) = 70000
   * - Référence
     - Libelle
     - Texte = Towler et Sinnott, Chemical Engineering Design (2022), ex. 16.4 p. 607 : 1,2 m sur 2,4 m ; ; ex. 18.2 p. 771 : quatre cyclones de 0,42 m, 88,7 %. ; Leclerc, Filtration (1999), § 4.2 p. 14 : 7,68 m², 19,2 m³ en une heure.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Quatre cyclones de 0,42 m (ex. 18.2), rendement de captage : 90.3 % ; Batterie de cyclones (ex. 18.2), rendement de captage : 90.0 % ; Décanteur huile / eau (ex. 16.4), hauteur (vertical) : 2.40 m ; Décanteur huile / eau (ex. 16.4), diamètre retenu : 1.20 m ; Batterie de cyclones (ex. 18.2), diamètre d'un cyclone : 0.430 m ; Valeurs = 90.3 ; 90.0 ; 2.40 ; 1.20 ; 0.430 ; Source = Cyclone (existant), Cyclones (dimensionnement), Séparateur huile / eau (dimensionnement)
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Débit de filtrat final : 0.0027 m³/s ; Masse de gâteau sec : 154.4 kg ; Volume de filtrat : 19.3 m³ ; Épaisseur du gâteau : 0.014 m ; Valeurs = 0.0027 ; 154.4 ; 19.3 ; 0.014 ; Source = Filtre à gâteau (existant)

Validation : ex. 16.4 p. 607 et ex. 18.2 p. 771 ; Leclerc 1999 § 4.2 p. 14
--------------------------------------------------------------------------

**Source.** G. Towler, R. Sinnott, *Chemical Engineering Design: Principles, Practice and Economics of Plant and Process Design*, 3rd ed., Butterworth-Heinemann (ISBN 978-0-12-821179-3), 2022 — ex. 16.4 p. 607 et ex. 18.2 p. 771 ; Leclerc 1999 § 4.2 p. 14 (clé de registre ``towler_sinnott_2022``).

**L'exemple publié.** 1 t/h d'huile dans 5 t/h d'eau ; 4000 m³/h de gaz

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - diamètre (m)
     - 1,200
     - **1,201**
     - **+0,09 %**
     - ± 0,0050
   * - hauteur (m)
     - 2,400
     - **2,402**
     - **+0,09 %**
     - ± 0,0100
   * - diamètre (m)
     - 0,4200
     - **0,4303**
     - **+2,46 %**
     - ± 3 %
   * - rendement
     - 0,8870
     - **0,9028**
     - **+1,79 %**
     - ± 0,0165
   * - filtrat (m³)
     - 19,20
     - **19,30**
     - **+0,51 %**
     - ± 1,5 %

**Écart connu du modèle, déclaré.** Cyclones : rendement 90,3 % contre 88,7 publié ; perte de charge 497 Pa contre 640 (rayon tangent).

**Conclusion.** Relevé du 2026-12-25 : les **5 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
