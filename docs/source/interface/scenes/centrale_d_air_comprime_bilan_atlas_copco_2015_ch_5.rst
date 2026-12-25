.. _scene_centrale_d_air_comprime_bilan_atlas_copco_2015_ch_5:

Centrale d'air comprime - bilan (Atlas Copco 2015 ch. 5)
========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_centrale_d_air_comprime_bilan_atlas_copco_2015_ch_5.svg
   :alt: Scène Centrale d'air comprime - bilan (Atlas Copco 2015 ch. 5)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** vis lubrifiée 450 l/s, 162 kW sur l'arbre, 175 kW au total, sécheur frigorifique

**Nœuds employés** (5 nœuds, 2 liaisons) : Centrale d'air comprimé (bilan) ×2, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Centrale d'air comprime - bilan (Atlas Copco 2015 ch. 5)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** air libre équivalent à 200 Nl/s (l/s) : **224,8** (publié : 225,0) ; idem à 2 500 m, 35 °C (l/s) : 308,9 (publié : 309,0) ; chaleur dégagée dans la salle (kW) : 179,4 (publié : 180,0). Sur les 7 grandeurs comparées ci-dessous, le plus grand écart est de 0,4 % (ventilation (kg/s)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Centrale 450 l/s, 162 kW sur l'arbre (§ 5.3-5.7)
     - Centrale d'air comprimé (bilan)
     - Air libre équivalent au débit normal (l/s) = 224.85 ; Eau aspirée f1 (g/s) = 8.121 ; Condensats f3 (g/s) = 7.717
   * - Même besoin à 2 500 m, 35 °C (§ 5.5)
     - Centrale d'air comprimé (bilan)
     - Air libre équivalent au débit normal (l/s) = 308.86 ; Eau aspirée f1 (g/s) = 10.593 ; Condensats f3 (g/s) = 10.189
   * - Référence
     - Libelle
     - Texte = Atlas Copco, Compressed Air Manual, 8e éd. (2015), exemple du chapitre 5 p. 114-122 : ; vis lubrifiée 450 l/s à 7 bar(e), 162 kW sur l'arbre, 175 kW au total, sécheur 14,1 kW rejetés. ; Publié : 200 Nl/s = 225 l/s (309 l/s à 2 500 m, 35 °C, 0,74 bar) ; condensats 7,6 g/s ; ; salle ≈ 180 kW, ventilation 17,9 kg/s ≈ 15 m³/s ; récupération 113 kW, 1,35 l/s d'eau 60 -> 80 °C.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Chaleur dégagée dans la salle : 179.4 kW ; Chaleur récupérable : 113.4 kW ; Air libre équivalent au débit normal : 224.8 l/s ; Ventilation : 17.8 kg/s ; Ventilation : 15.0 m³/s ; Débit d'eau de récupération : 1.35 kg/s ; Valeurs = 179.4 ; 113.4 ; 224.8 ; 17.8 ; 15.0 ; 1.35 ; Source = Centrale d'air comprimé (bilan)
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Chaleur dégagée dans la salle : 179.4 kW ; Air libre équivalent au débit normal : 308.9 l/s ; Ventilation : 17.8 kg/s ; Ventilation : 15.0 m³/s ; Eau aspirée f1 : 10.6 g/s ; Condensats f3 : 10.2 g/s ; Valeurs = 179.4 ; 308.9 ; 17.8 ; 15.0 ; 10.6 ; 10.2 ; Source = Centrale d'air comprimé (bilan)

Validation : ch. 5 p. 114-122 (§ 5.3, 5.4.1, 5.4.2, 5.5, 5.7)
-------------------------------------------------------------

**Source.** Atlas Copco Airpower NV, *Compressed Air Manual*, 8e, 2015 — ch. 5 p. 114-122 (§ 5.3, 5.4.1, 5.4.2, 5.5, 5.7) (clé de registre ``atlas_copco_2015``).

**L'exemple publié.** vis lubrifiée 450 l/s, 162 kW sur l'arbre, 175 kW au total, sécheur frigorifique

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - air libre équivalent à 200 Nl/s (l/s)
     - 225,0
     - **224,8**
     - **−0,07 %**
     - ± 0,5000
   * - idem à 2 500 m, 35 °C (l/s)
     - 309,0
     - **308,9**
     - **−0,05 %**
     - ± 0,5000
   * - chaleur dégagée dans la salle (kW)
     - 180,0
     - **179,4**
     - **−0,34 %**
     - ± 1,000
   * - ventilation (kg/s)
     - 17,90
     - **17,83**
     - **−0,40 %**
     - ± 0,1000
   * - ventilation (m³/s)
     - 15,00
     - **15,00**
     - **−0,02 %**
     - ± 0,1000
   * - chaleur récupérable (kW)
     - 113,0
     - **113,4**
     - **+0,35 %**
     - ± 0,5000
   * - débit d'eau de récupération
     - 1,350
     - **1,353**
     - **+0,24 %**
     - ± 0,0050

**Écart connu du modèle, déclaré.** Salle 179,38 kW (le livre arrondit à 180 puis divise : 17,9 kg/s ; exact 17,83). Condensats 7,72 g/s pour 7,6 publié (+1,5 % sur f1 : table du livre 0,030078 g/l à 30 °C, CoolProp 0,030415), non contrôlés ici, verrouillés dans test/Reference/test_atlas_copco_2015_centrale_air.py.

**Conclusion.** Relevé du 2026-12-25 : les **7 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
