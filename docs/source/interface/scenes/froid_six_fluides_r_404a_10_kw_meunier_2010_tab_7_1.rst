.. _scene_froid_six_fluides_r_404a_10_kw_meunier_2010_tab_7_1:

Froid - six fluides R-404A 10 kW (Meunier 2010 tab. 7.1)
========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_froid_six_fluides_r_404a_10_kw_meunier_2010_tab_7_1.svg
   :alt: Scène Froid - six fluides R-404A 10 kW (Meunier 2010 tab. 7.1)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** R-404A, cycle parfait 10 kW, condensation 30 °C, évaporation 3 / 1,6 / 1 bar, surchauffe et sous-refroidissement 5 K

**Nœuds employés** (31 nœuds, 34 liaisons) : Capteur ×12, Bouclage (recyclage) ×3, Compresseur ×3, Condenseur ×3, Détendeur ×3, Evaporateur ×3, Afficheur multi-signaux ×3, Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Froid - six fluides R-404A 10 kW (Meunier 2010 tab. 7.1)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** R-404A à 3 bar : Δh0 (kJ/kg) : **123,9** (publié : 122,7) ; R-404A à 3 bar : v1 (dm3/kg) : 66,77 (publié : 66,80) ; R-404A à 3 bar : débit aspiré (m3/h) : 19,39 (publié : 19,60). Sur les 15 grandeurs comparées ci-dessous, le plus grand écart est de 1,1 % (R-404A à 1 bar : débit aspiré (m3/h)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Compresseur 3 bar
     - Capteur
     - 40.9 °C ; 14.14 bar
   * - Sortie : Condenseur 3 bar
     - Capteur
     - 24.6 °C ; 14.14 bar
   * - Sortie : Détendeur 3 bar
     - Capteur
     - -20.4 °C ; 3.00 bar
   * - Sortie : Évaporateur 3 bar
     - Capteur
     - -15.0 °C ; 3.00 bar
   * - Sortie : Compresseur 1,6 bar
     - Capteur
     - 44.3 °C ; 14.14 bar
   * - Sortie : Condenseur 1,6 bar
     - Capteur
     - 24.6 °C ; 14.14 bar
   * - Sortie : Détendeur 1,6 bar
     - Capteur
     - -35.9 °C ; 1.60 bar
   * - Sortie : Évaporateur 1,6 bar
     - Capteur
     - -30.5 °C ; 1.60 bar
   * - Sortie : Compresseur 1 bar
     - Capteur
     - 47.4 °C ; 14.14 bar
   * - Sortie : Condenseur 1 bar
     - Capteur
     - 24.6 °C ; 14.14 bar
   * - Sortie : Détendeur 1 bar
     - Capteur
     - -46.1 °C ; 1.00 bar
   * - Sortie : Évaporateur 1 bar
     - Capteur
     - -40.7 °C ; 1.00 bar

Validation : ch. 7, tableau 7.1 p. 183-184
------------------------------------------

**Source.** Meunier, Rivet, Terrier, *Froid industriel*, 2e edition, Dunod, 2010, 2010 — ch. 7, tableau 7.1 p. 183-184 (clé de registre ``meunier_2010``).

**L'exemple publié.** R-404A, cycle parfait 10 kW, condensation 30 °C, évaporation 3 / 1,6 / 1 bar, surchauffe et sous-refroidissement 5 K

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - R-404A à 3 bar : Δh0 (kJ/kg)
     - 122,7
     - **123,9**
     - **+1,01 %**
     - ± 1,2 %
   * - R-404A à 3 bar : v1 (dm3/kg)
     - 66,80
     - **66,77**
     - **−0,05 %**
     - ± 0,1 %
   * - R-404A à 3 bar : débit aspiré (m3/h)
     - 19,60
     - **19,39**
     - **−1,05 %**
     - ± 1,2 %
   * - R-404A à 3 bar : T2is (°C)
     - 40,70
     - **40,89**
     - **+0,47 %**
     - ± 0,3000
   * - R-404A à 3 bar : taux de compression
     - 4,730
     - **4,715**
     - **−0,32 %**
     - ± 0,0600
   * - R-404A à 1,6 bar : Δh0 (kJ/kg)
     - 113,4
     - **114,6**
     - **+1,10 %**
     - ± 1,2 %
   * - R-404A à 1,6 bar : v1 (dm3/kg)
     - 121,6
     - **121,6**
     - **−0,03 %**
     - ± 0,1 %
   * - R-404A à 1,6 bar : débit aspiré (m3/h)
     - 38,60
     - **38,19**
     - **−1,07 %**
     - ± 1,2 %
   * - R-404A à 1,6 bar : T2is (°C)
     - 44,10
     - **44,27**
     - **+0,38 %**
     - ± 0,3000
   * - R-404A à 1,6 bar : taux de compression
     - 8,870
     - **8,841**
     - **−0,33 %**
     - ± 0,0600
   * - R-404A à 1 bar : Δh0 (kJ/kg)
     - 107,1
     - **108,3**
     - **+1,15 %**
     - ± 1,2 %
   * - R-404A à 1 bar : v1 (dm3/kg)
     - 189,5
     - **189,5**
     - **−0,01 %**
     - ± 0,1 %
   * - R-404A à 1 bar : débit aspiré (m3/h)
     - 63,70
     - **62,97**
     - **−1,15 %**
     - ± 1,2 %
   * - R-404A à 1 bar : T2is (°C)
     - 47,30
     - **47,44**
     - **+0,29 %**
     - ± 0,3000
   * - R-404A à 1 bar : taux de compression
     - 14,19
     - **14,14**
     - **−0,32 %**
     - ± 0,0600

**Écart connu du modèle, déclaré.** Δh0 +1,0 %, débit aspiré -1,0 % (mélange CoolProp) ; τ 4,71 / 8,84 / 14,14 pour 4,73 / 8,87 / 14,19.

**Conclusion.** Relevé du 2026-12-25 : les **15 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
