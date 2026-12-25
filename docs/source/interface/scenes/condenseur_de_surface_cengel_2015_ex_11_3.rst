.. _scene_condenseur_de_surface_cengel_2015_ex_11_3:

Condenseur de surface (Cengel 2015 ex. 11-3)
============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_condenseur_de_surface_cengel_2015_ex_11_3.svg
   :alt: Scène Condenseur de surface (Cengel 2015 ex. 11-3)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** vapeur à 30 °C, eau 14 -> 22 °C, 45 m², U = 2100

**Nœuds employés** (18 nœuds, 15 liaisons) : Source_P_h ×6, Capteur ×6, Afficheur multi-signaux ×2, Condenseur de surface (consigne), Condenseur de surface (existant), Condenseur de surface (dimensionnement), Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Condenseur de surface (Cengel 2015 ex. 11-3)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** puissance (W) : **1 093 400** (publié : 1 087 000) ; eau (kg/s) : 32,66 (publié : 32,50) ; écart logarithmique (K) : 11,54 (publié : 11,50). Sur les 5 grandeurs comparées ci-dessous, le plus grand écart est de 0,59 % (puissance (W)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Condenseur, consigne
     - Condenseur de surface (consigne)
     - Puissance de condensation (W) = 1.0934e+06 ; Température de condensation (°C) = 30 ; Débit d'eau de refroidissement (kg/s) = 32.658
   * - Condenseur existant, UA = 94,5 kW/K
     - Condenseur de surface (existant)
     - Pression de condensation (bar) = 0.042362 ; Température de condensation (°C) = 29.956 ; Puissance de condensation (W) = 1.0872e+06
   * - Condenseur, surface
     - Condenseur de surface (dimensionnement)
     - Surface d'échange requise (m2) = 45.113 ; Coefficient global retenu (W/(m2.K)) = 2100 ; Nombre de tubes par passe = 39.672
   * - Référence
     - Libelle
     - Texte = Çengel et Ghajar, Heat and Mass Transfer, 5e éd. (2015), ex. 11-3 p. 667-668 : ; vapeur à 30 °C, eau 14 -> 22 °C, 45 m², U = 2100 W/(m²·K). ; Publié : 1087 kW ; eau 32,5 kg/s ; écart logarithmique 11,5 °C.
   * - Sortie : Condenseur, consigne
     - Capteur
     - 30.0 °C ; 0.04 bar
   * - Sortie : Condenseur, consigne
     - Capteur
     - 22.0 °C ; 3.00 bar
   * - Sortie : Condenseur existant, UA = 94,5 kW/K
     - Capteur
     - 30.0 °C ; 0.04 bar
   * - Sortie : Condenseur existant, UA = 94,5 kW/K
     - Capteur
     - 22.0 °C ; 3.00 bar
   * - Sortie : Condenseur, surface
     - Capteur
     - 30.0 °C ; 0.04 bar
   * - Sortie : Condenseur, surface
     - Capteur
     - 22.0 °C ; 3.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance de condensation : 1093 kW ; Débit d'eau de refroidissement : 32.7 kg/s ; Écart logarithmique moyen (vapeur à T_sat) : 11.5 K ; Écart terminal (T_sat - sortie d’eau) : 8.00 K ; Valeurs = 1093 ; 32.7 ; 11.5 ; 8.00 ; Source = Condenseur de surface (consigne)
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Condenseur, surface, puissance de condensation : 1093 kW ; Condenseur existant, UA = 94,5 kW…, puissance de condensation : 1087 kW ; Condenseur, surface, débit d'eau de refroidissement : 32.7 kg/s ; Condenseur, surface, surface d'échange requise : 45.1 m² ; Condenseur, surface, longueur droite de tube : 14.3 m ; Valeurs = 1093 ; 1087 ; 32.7 ; 45.1 ; 14.3 ; Source = Condenseur de surface (dimensionnement), Condenseur de surface (existant)

Validation : ex. 11-3 p. 667-668
--------------------------------

**Source.** Y. A. Cengel, A. J. Ghajar, *Heat and Mass Transfer: Fundamentals and Applications*, 5e (SI), 2015 — ex. 11-3 p. 667-668 (clé de registre ``cengel_2015``).

**L'exemple publié.** vapeur à 30 °C, eau 14 -> 22 °C, 45 m², U = 2100

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - puissance (W)
     - 1 087 000
     - **1 093 400**
     - **+0,59 %**
     - ± 0,7 %
   * - eau (kg/s)
     - 32,50
     - **32,66**
     - **+0,49 %**
     - ± 0,6 %
   * - écart logarithmique (K)
     - 11,50
     - **11,54**
     - **+0,37 %**
     - ± 0,0500
   * - T saturation
     - 30,00
     - **29,96**
     - **−0,15 %**
     - ± 0,0600
   * - surface (m²)
     - 45,00
     - **45,11**
     - **+0,25 %**
     - ± 1 %

**Conclusion.** Relevé du 2026-12-25 : les **5 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
