.. _scene_froid_six_fluides_r_717_10_kw_meunier_2010_tab_7_1:

Froid - six fluides R-717 10 kW (Meunier 2010 tab. 7.1)
=======================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_froid_six_fluides_r_717_10_kw_meunier_2010_tab_7_1.svg
   :alt: Scène Froid - six fluides R-717 10 kW (Meunier 2010 tab. 7.1)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** R-717, cycle parfait 10 kW, condensation 30 °C, évaporation 3 / 1,6 / 1 bar, surchauffe et sous-refroidissement 5 K

**Nœuds employés** (31 nœuds, 34 liaisons) : Capteur ×12, Bouclage (recyclage) ×3, Compresseur ×3, Condenseur ×3, Détendeur ×3, Evaporateur ×3, Afficheur multi-signaux ×3, Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Froid - six fluides R-717 10 kW (Meunier 2010 tab. 7.1)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** R-717 à 3 bar : Δh0 (kJ/kg) : **1 146** (publié : 1 146) ; R-717 à 3 bar : v1 (dm3/kg) : 415,7 (publié : 415,8) ; R-717 à 3 bar : débit aspiré (m3/h) : 13,05 (publié : 13,05). Sur les 15 grandeurs comparées ci-dessous, le plus grand écart est de 0,3 % (R-717 à 3 bar : T2is (°C)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Compresseur 3 bar
     - Capteur
     - 93.5 °C ; 11.67 bar
   * - Sortie : Condenseur 3 bar
     - Capteur
     - 25.0 °C ; 11.67 bar
   * - Sortie : Détendeur 3 bar
     - Capteur
     - -9.2 °C ; 3.00 bar
   * - Sortie : Évaporateur 3 bar
     - Capteur
     - -4.2 °C ; 3.00 bar
   * - Sortie : Compresseur 1,6 bar
     - Capteur
     - 127.0 °C ; 11.67 bar
   * - Sortie : Condenseur 1,6 bar
     - Capteur
     - 25.0 °C ; 11.67 bar
   * - Sortie : Détendeur 1,6 bar
     - Capteur
     - -23.8 °C ; 1.60 bar
   * - Sortie : Évaporateur 1,6 bar
     - Capteur
     - -18.8 °C ; 1.60 bar
   * - Sortie : Compresseur 1 bar
     - Capteur
     - 154.5 °C ; 11.67 bar
   * - Sortie : Condenseur 1 bar
     - Capteur
     - 25.0 °C ; 11.67 bar
   * - Sortie : Détendeur 1 bar
     - Capteur
     - -33.6 °C ; 1.00 bar
   * - Sortie : Évaporateur 1 bar
     - Capteur
     - -28.6 °C ; 1.00 bar

Validation : ch. 7, tableau 7.1 p. 183-184
------------------------------------------

**Source.** Meunier, Rivet, Terrier, *Froid industriel*, 2e edition, Dunod, 2010, 2010 — ch. 7, tableau 7.1 p. 183-184 (clé de registre ``meunier_2010``).

**L'exemple publié.** R-717, cycle parfait 10 kW, condensation 30 °C, évaporation 3 / 1,6 / 1 bar, surchauffe et sous-refroidissement 5 K

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - R-717 à 3 bar : Δh0 (kJ/kg)
     - 1 146
     - **1 146**
     - **−0,01 %**
     - ± 0,05 %
   * - R-717 à 3 bar : v1 (dm3/kg)
     - 415,8
     - **415,7**
     - **−0,03 %**
     - ± 0,1 %
   * - R-717 à 3 bar : débit aspiré (m3/h)
     - 13,05
     - **13,05**
     - **+0,03 %**
     - ± 0,5 %
   * - R-717 à 3 bar : T2is (°C)
     - 93,80
     - **93,52**
     - **−0,30 %**
     - ± 0,3500
   * - R-717 à 3 bar : taux de compression
     - 3,890
     - **3,888**
     - **−0,04 %**
     - ± 0,0100
   * - R-717 à 1,6 bar : Δh0 (kJ/kg)
     - 1 126
     - **1 126**
     - **+0,01 %**
     - ± 0,05 %
   * - R-717 à 1,6 bar : v1 (dm3/kg)
     - 750,3
     - **750,0**
     - **−0,04 %**
     - ± 0,1 %
   * - R-717 à 1,6 bar : débit aspiré (m3/h)
     - 24,00
     - **23,97**
     - **−0,13 %**
     - ± 0,5 %
   * - R-717 à 1,6 bar : T2is (°C)
     - 127,2
     - **127,0**
     - **−0,15 %**
     - ± 0,3500
   * - R-717 à 1,6 bar : taux de compression
     - 7,290
     - **7,291**
     - **+0,01 %**
     - ± 0,0100
   * - R-717 à 1 bar : Δh0 (kJ/kg)
     - 1 112
     - **1 112**
     - **+0,03 %**
     - ± 0,05 %
   * - R-717 à 1 bar : v1 (dm3/kg)
     - 1 165
     - **1 164**
     - **−0,04 %**
     - ± 0,1 %
   * - R-717 à 1 bar : débit aspiré (m3/h)
     - 37,70
     - **37,70**
     - **+0,01 %**
     - ± 0,5 %
   * - R-717 à 1 bar : T2is (°C)
     - 154,5
     - **154,5**
     - **−0,02 %**
     - ± 0,3500
   * - R-717 à 1 bar : taux de compression
     - 11,67
     - **11,67**
     - **−0,04 %**
     - ± 0,0100

**Écart connu du modèle, déclaré.** CoolProp : T2is 93,5 / 127,0 / 154,5 °C pour 93,8 / 127,2 / 154,5.

**Conclusion.** Relevé du 2026-12-25 : les **15 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
