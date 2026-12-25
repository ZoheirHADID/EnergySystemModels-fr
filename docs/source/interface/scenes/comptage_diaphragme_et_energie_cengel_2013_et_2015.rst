.. _scene_comptage_diaphragme_et_energie_cengel_2013_et_2015:

Comptage - diaphragme et energie (Cengel 2013 et 2015)
======================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_comptage_diaphragme_et_energie_cengel_2013_et_2015.svg
   :alt: Scène Comptage - diaphragme et energie (Cengel 2013 et 2015)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** eau, 0,4 m³/s ; 1,2 kg/s de 20 à 80 °C

**Nœuds employés** (11 nœuds, 8 liaisons) : Source_P_h ×4, Afficheur multi-signaux ×2, Débitmètre à organe déprimogène, Diaphragme (dimensionnement), Compteur d'énergie thermique, Libelle, Capteur.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Comptage - diaphragme et energie (Cengel 2013 et 2015)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** pression différentielle (Pa) : **40 244** (publié : 40 250) ; orifice (m) : 0,3000 (publié : 0,3000) ; puissance (W) : 301 220 (publié : 301 000).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Diaphragme 600/300 mm
     - Débitmètre à organe déprimogène
     - Débit-masse (kg/s) = 399.2 ; Débit-volume amont (m3/s) = 0.39984 ; Pression différentielle (Pa) = 40244
   * - Orifice pour 40 250 Pa
     - Diaphragme (dimensionnement)
     - Diamètre du col ou de l'orifice (m) = 0.29999 ; Rapport des diamètres = 0.49998
   * - Compteur d'énergie
     - Compteur d'énergie thermique
     - Puissance vraie (W) = 3.0122e+05 ; Puissance affichée (W) = 3.0122e+05 ; Énergie affichée (kWh) = 301.22
   * - Référence
     - Libelle
     - Texte = Çengel et Cimbala, Fluid Mechanics, corrigé 2013, 8-113 p. 8-86 : 0,4 m³/s, C = 0,61. ; Publié : 40 250 Pa pour un orifice de 30 cm. ; Çengel et Ghajar 2015, ex. 11-4 p. 668 : 1,2 kg/s d'eau entre 20 et 80 °C. Publié : 301 kW.
   * - Sortie : Diaphragme 600/300 mm
     - Capteur
     - 20.0 °C ; 4.71 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Diaphragme 600/300 mm, débit-volume amont : 0.400 m³/s ; Diaphragme 600/300 mm, reynolds de conduite : 845882 ; Diaphragme 600/300 mm, rapport des diamètres : 0.500 ; Orifice pour 40 250 Pa, rapport des diamètres : 0.500 ; Orifice pour 40 250 Pa, diamètre du col ou de l'orifice : 0.300 m ; Diaphragme 600/300 mm, perte de charge permanente : 29407 Pa ; Valeurs = 0.400 ; 845882 ; 0.500 ; 0.500 ; 0.300 ; 29407 ; Source = Débitmètre à organe déprimogène, Diaphragme (dimensionnement)
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance vraie : 301.2 kW ; Incertitude élargie sur la puissance affichée : 6184 W ; Énergie affichée : 301.2 kWh ; Incertitude élargie relative : 0.021 ; Valeurs = 301.2 ; 6184 ; 301.2 ; 0.021 ; Source = Compteur d'énergie thermique

Validation : 8-113 p. 8-86 ; Çengel et Ghajar 2015 ex. 11-4 p. 668
------------------------------------------------------------------

**Source.** Y. A. Cengel, J. M. Cimbala, *Fluid Mechanics: Fundamentals and Applications, Solutions Manual*, 3e, 2013 — 8-113 p. 8-86 ; Çengel et Ghajar 2015 ex. 11-4 p. 668 (clé de registre ``cengel_cimbala_2013_solutions``).

**L'exemple publié.** eau, 0,4 m³/s ; 1,2 kg/s de 20 à 80 °C

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - pression différentielle (Pa)
     - 40 250
     - **40 244**
     - **−0,01 %**
     - ± 0,2 %
   * - orifice (m)
     - 0,3000
     - **0,3000**
     - **−0,00 %**
     - ± 0,1 %
   * - puissance (W)
     - 301 000
     - **301 220**
     - **+0,07 %**
     - ± 0,2 %

**Conclusion.** Relevé du 2026-12-25 : les **3 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
