.. _scene_froid_six_fluides_r_22_10_kw_meunier_2010_tab_7_1:

Froid - six fluides R-22 10 kW (Meunier 2010 tab. 7.1)
======================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_froid_six_fluides_r_22_10_kw_meunier_2010_tab_7_1.svg
   :alt: Scène Froid - six fluides R-22 10 kW (Meunier 2010 tab. 7.1)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** R-22, cycle parfait 10 kW, condensation 30 °C, évaporation 3 / 1,6 / 1 bar, surchauffe et sous-refroidissement 5 K

**Nœuds employés** (30 nœuds, 34 liaisons) : Capteur ×12, Bouclage (recyclage) ×3, Compresseur ×3, Condenseur ×3, Détendeur ×3, Evaporateur ×3, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Froid - six fluides R-22 10 kW (Meunier 2010 tab. 7.1)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** R-22 à 3 bar : Δh0 (kJ/kg) : **172,4** (publié : 172,4) ; R-22 à 3 bar : v1 (dm3/kg) : 78,52 (publié : 78,52) ; R-22 à 3 bar : débit aspiré (m3/h) : 16,39 (publié : 16,40). Sur les 15 grandeurs comparées ci-dessous, le plus grand écart est de 0,082 % (R-22 à 1,6 bar : débit aspiré (m3/h)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Compresseur 3 bar
     - Capteur
     - 57.9 °C ; 11.92 bar
   * - Sortie : Condenseur 3 bar
     - Capteur
     - 25.0 °C ; 11.92 bar
   * - Sortie : Détendeur 3 bar
     - Capteur
     - -14.7 °C ; 3.00 bar
   * - Sortie : Évaporateur 3 bar
     - Capteur
     - -9.7 °C ; 3.00 bar
   * - Sortie : Compresseur 1,6 bar
     - Capteur
     - 69.9 °C ; 11.92 bar
   * - Sortie : Condenseur 1,6 bar
     - Capteur
     - 25.0 °C ; 11.92 bar
   * - Sortie : Détendeur 1,6 bar
     - Capteur
     - -30.6 °C ; 1.60 bar
   * - Sortie : Évaporateur 1,6 bar
     - Capteur
     - -25.6 °C ; 1.60 bar
   * - Sortie : Compresseur 1 bar
     - Capteur
     - 79.8 °C ; 11.92 bar
   * - Sortie : Condenseur 1 bar
     - Capteur
     - 25.0 °C ; 11.92 bar
   * - Sortie : Détendeur 1 bar
     - Capteur
     - -41.1 °C ; 1.00 bar
   * - Sortie : Évaporateur 1 bar
     - Capteur
     - -36.1 °C ; 1.00 bar

Validation : ch. 7, tableau 7.1 p. 183-184
------------------------------------------

**Source.** Meunier, Rivet, Terrier, *Froid industriel*, 2e edition, Dunod, 2010, 2010 — ch. 7, tableau 7.1 p. 183-184 (clé de registre ``meunier_2010``).

**L'exemple publié.** R-22, cycle parfait 10 kW, condensation 30 °C, évaporation 3 / 1,6 / 1 bar, surchauffe et sous-refroidissement 5 K

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - R-22 à 3 bar : Δh0 (kJ/kg)
     - 172,4
     - **172,4**
     - **+0,02 %**
     - ± 0,05 %
   * - R-22 à 3 bar : v1 (dm3/kg)
     - 78,52
     - **78,52**
     - **−0,00 %**
     - ± 0,1 %
   * - R-22 à 3 bar : débit aspiré (m3/h)
     - 16,40
     - **16,39**
     - **−0,04 %**
     - ± 0,5 %
   * - R-22 à 3 bar : T2is (°C)
     - 57,90
     - **57,89**
     - **−0,01 %**
     - ± 0,1000
   * - R-22 à 3 bar : taux de compression
     - 3,970
     - **3,973**
     - **+0,07 %**
     - ± 0,0100
   * - R-22 à 1,6 bar : Δh0 (kJ/kg)
     - 165,3
     - **165,3**
     - **+0,01 %**
     - ± 0,05 %
   * - R-22 à 1,6 bar : v1 (dm3/kg)
     - 142,0
     - **142,0**
     - **−0,00 %**
     - ± 0,1 %
   * - R-22 à 1,6 bar : débit aspiré (m3/h)
     - 30,90
     - **30,93**
     - **+0,08 %**
     - ± 0,5 %
   * - R-22 à 1,6 bar : T2is (°C)
     - 69,90
     - **69,93**
     - **+0,04 %**
     - ± 0,1000
   * - R-22 à 1,6 bar : taux de compression
     - 7,450
     - **7,449**
     - **−0,01 %**
     - ± 0,0100
   * - R-22 à 1 bar : Δh0 (kJ/kg)
     - 160,4
     - **160,4**
     - **−0,02 %**
     - ± 0,05 %
   * - R-22 à 1 bar : v1 (dm3/kg)
     - 220,5
     - **220,5**
     - **−0,01 %**
     - ± 0,1 %
   * - R-22 à 1 bar : débit aspiré (m3/h)
     - 49,50
     - **49,49**
     - **−0,01 %**
     - ± 0,5 %
   * - R-22 à 1 bar : T2is (°C)
     - 79,80
     - **79,82**
     - **+0,02 %**
     - ± 0,1000
   * - R-22 à 1 bar : taux de compression
     - 11,92
     - **11,92**
     - **−0,01 %**
     - ± 0,0100

**Écart connu du modèle, déclaré.** Aucun écart au-delà de 0,1 %.

**Conclusion.** Relevé du 2026-12-25 : les **15 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
