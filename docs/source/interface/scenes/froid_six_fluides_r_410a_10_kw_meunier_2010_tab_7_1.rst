.. _scene_froid_six_fluides_r_410a_10_kw_meunier_2010_tab_7_1:

Froid - six fluides R-410A 10 kW (Meunier 2010 tab. 7.1)
========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_froid_six_fluides_r_410a_10_kw_meunier_2010_tab_7_1.svg
   :alt: Scène Froid - six fluides R-410A 10 kW (Meunier 2010 tab. 7.1)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** R-410A, cycle parfait 10 kW, condensation 30 °C, évaporation 3 / 1,6 / 1 bar, surchauffe et sous-refroidissement 5 K

**Nœuds employés** (30 nœuds, 34 liaisons) : Capteur ×12, Bouclage (recyclage) ×3, Compresseur ×3, Condenseur ×3, Détendeur ×3, Evaporateur ×3, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Froid - six fluides R-410A 10 kW (Meunier 2010 tab. 7.1)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** R-410A à 3 bar : Δh0 (kJ/kg) : **176,1** (publié : 175,4) ; R-410A à 3 bar : v1 (dm3/kg) : 88,00 (publié : 88,10) ; R-410A à 3 bar : débit aspiré (m3/h) : 17,99 (publié : 18,10). Sur les 15 grandeurs comparées ci-dessous, le plus grand écart est de 0,61 % (R-410A à 1 bar : Δh0 (kJ/kg)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Compresseur 3 bar
     - Capteur
     - 64.2 °C ; 18.83 bar
   * - Sortie : Condenseur 3 bar
     - Capteur
     - 24.9 °C ; 18.83 bar
   * - Sortie : Détendeur 3 bar
     - Capteur
     - -27.4 °C ; 3.00 bar
   * - Sortie : Évaporateur 3 bar
     - Capteur
     - -22.4 °C ; 3.00 bar
   * - Sortie : Compresseur 1,6 bar
     - Capteur
     - 75.8 °C ; 18.83 bar
   * - Sortie : Condenseur 1,6 bar
     - Capteur
     - 24.9 °C ; 18.83 bar
   * - Sortie : Détendeur 1,6 bar
     - Capteur
     - -42.0 °C ; 1.60 bar
   * - Sortie : Évaporateur 1,6 bar
     - Capteur
     - -36.9 °C ; 1.60 bar
   * - Sortie : Compresseur 1 bar
     - Capteur
     - 85.4 °C ; 18.83 bar
   * - Sortie : Condenseur 1 bar
     - Capteur
     - 24.9 °C ; 18.83 bar
   * - Sortie : Détendeur 1 bar
     - Capteur
     - -51.7 °C ; 1.00 bar
   * - Sortie : Évaporateur 1 bar
     - Capteur
     - -46.6 °C ; 1.00 bar

Validation : ch. 7, tableau 7.1 p. 183-184
------------------------------------------

**Source.** Meunier, Rivet, Terrier, *Froid industriel*, 2e edition, Dunod, 2010, 2010 — ch. 7, tableau 7.1 p. 183-184 (clé de registre ``meunier_2010``).

**L'exemple publié.** R-410A, cycle parfait 10 kW, condensation 30 °C, évaporation 3 / 1,6 / 1 bar, surchauffe et sous-refroidissement 5 K

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - R-410A à 3 bar : Δh0 (kJ/kg)
     - 175,4
     - **176,1**
     - **+0,38 %**
     - ± 0,7 %
   * - R-410A à 3 bar : v1 (dm3/kg)
     - 88,10
     - **88,00**
     - **−0,11 %**
     - ± 0,15 %
   * - R-410A à 3 bar : débit aspiré (m3/h)
     - 18,10
     - **17,99**
     - **−0,58 %**
     - ± 0,7 %
   * - R-410A à 3 bar : T2is (°C)
     - 64,10
     - **64,22**
     - **+0,18 %**
     - ± 0,3500
   * - R-410A à 3 bar : taux de compression
     - 6,260
     - **6,278**
     - **+0,29 %**
     - ± 0,0600
   * - R-410A à 1,6 bar : Δh0 (kJ/kg)
     - 168,0
     - **168,8**
     - **+0,49 %**
     - ± 0,7 %
   * - R-410A à 1,6 bar : v1 (dm3/kg)
     - 160,0
     - **160,0**
     - **−0,01 %**
     - ± 0,15 %
   * - R-410A à 1,6 bar : débit aspiré (m3/h)
     - 34,30
     - **34,11**
     - **−0,54 %**
     - ± 0,7 %
   * - R-410A à 1,6 bar : T2is (°C)
     - 75,60
     - **75,84**
     - **+0,32 %**
     - ± 0,3500
   * - R-410A à 1,6 bar : taux de compression
     - 11,74
     - **11,77**
     - **+0,27 %**
     - ± 0,0600
   * - R-410A à 1 bar : Δh0 (kJ/kg)
     - 162,7
     - **163,7**
     - **+0,61 %**
     - ± 0,7 %
   * - R-410A à 1 bar : v1 (dm3/kg)
     - 249,1
     - **249,2**
     - **+0,03 %**
     - ± 0,15 %
   * - R-410A à 1 bar : débit aspiré (m3/h)
     - 55,10
     - **54,80**
     - **−0,54 %**
     - ± 0,7 %
   * - R-410A à 1 bar : T2is (°C)
     - 85,10
     - **85,36**
     - **+0,31 %**
     - ± 0,3500
   * - R-410A à 1 bar : taux de compression
     - 18,78
     - **18,83**
     - **+0,29 %**
     - ± 0,0600

**Écart connu du modèle, déclaré.** Δh0 +0,4 à +0,6 %, débit aspiré -0,6 %, v1 à 3 bar 88,00 pour 88,1 ; τ 6,28 / 11,77 / 18,83 pour 6,26 / 11,74 / 18,78.

**Conclusion.** Relevé du 2026-12-25 : les **15 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
