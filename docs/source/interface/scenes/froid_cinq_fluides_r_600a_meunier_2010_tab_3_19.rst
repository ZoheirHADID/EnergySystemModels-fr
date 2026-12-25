.. _scene_froid_cinq_fluides_r_600a_meunier_2010_tab_3_19:

Froid - cinq fluides R-600a (Meunier 2010 tab. 3.19)
====================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_froid_cinq_fluides_r_600a_meunier_2010_tab_3_19.svg
   :alt: Scène Froid - cinq fluides R-600a (Meunier 2010 tab. 3.19)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** R-600a, évaporation 2 °C, condensation 40 °C, sous-refroidissement 5 K, surchauffe 10 K, compression isentropique

**Nœuds employés** (11 nœuds, 12 liaisons) : Capteur ×4, Bouclage (recyclage), Compresseur, Condenseur, Détendeur, Evaporateur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Froid - cinq fluides R-600a (Meunier 2010 tab. 3.19)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** COP : **6,375** (publié : 6,390) ; taux de compression τ : 3,155 (publié : 3,170) ; température de refoulement (°C) : 45,80 (publié : 45,50). Sur les 5 grandeurs comparées ci-dessous, le plus grand écart est de 1,4 % (production frigorifique volumique (kJ/m³)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Bouclage
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 2 ; Statut = convergé
   * - Compresseur
     - Compresseur
     - Q_comp(kW) = 45.460 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 45.80
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 335.271 ; Tcond(°C) = 40.00
   * - Détendeur
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = 2.00
   * - Évaporateur
     - Evaporateur
     - Q_evap (kW) = 289.812 ; Tevap(°C) = 2.00
   * - Référence
     - Libelle
     - Texte = Meunier, Rivet et al., Froid industriel, 2e éd. (Dunod 2010), tableau 3.19 p. 114-115 ; R-600a : évaporation 2 °C, condensation 40 °C, sous-refroidissement 5 K, surchauffe 10 K, ; compression isentropique. Publié : COP 6.39 ; τ 3.17 ; refoulement 45.5 °C ; ; q0 292 kJ/kg ; 1280 kJ/m³.
   * - Sortie : Compresseur
     - Capteur
     - 45.8 °C ; 5.31 bar
   * - Sortie : Condenseur
     - Capteur
     - 35.0 °C ; 5.31 bar
   * - Sortie : Détendeur
     - Capteur
     - 2.0 °C ; 1.68 bar
   * - Sortie : Évaporateur
     - Capteur
     - 12.0 °C ; 1.68 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - COP froid : 6.38 ; Compresseur : 45.5 kW ; Évaporateur : 289.8 kW ; Condenseur : 335.3 kW ; Valeurs = 6.38 ; 45.5 ; 289.8 ; 335.3 ; Source = Compresseur, Evaporateur, Condenseur

Validation : ch. 3, tableau 3.19 p. 114-115
-------------------------------------------

**Source.** Meunier, Rivet, Terrier, *Froid industriel*, 2e edition, Dunod, 2010, 2010 — ch. 3, tableau 3.19 p. 114-115 (clé de registre ``meunier_2010``).

**L'exemple publié.** R-600a, évaporation 2 °C, condensation 40 °C, sous-refroidissement 5 K, surchauffe 10 K, compression isentropique

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - COP
     - 6,390
     - **6,375**
     - **−0,23 %**
     - ± 0,0300
   * - taux de compression τ
     - 3,170
     - **3,155**
     - **−0,48 %**
     - ± 1 %
   * - température de refoulement (°C)
     - 45,50
     - **45,80**
     - **+0,67 %**
     - ± 1,000
   * - production frigorifique massique (kJ/kg)
     - 292,0
     - **289,8**
     - **−0,75 %**
     - ± 1 %
   * - production frigorifique volumique (kJ/m³)
     - 1 280
     - **1 262**
     - **−1,38 %**
     - ± 1,5 %

**Écart connu du modèle, déclaré.** Propriétés du livre contre CoolProp, valeurs publiées arrondies ; écart maximal sur q0 volumique du R-600a (1 262 kJ/m³ pour 1 280, -1,4 %) et q0 massique du R-600a (289,8 pour 292, -0,8 %).

**Conclusion.** Relevé du 2026-12-25 : les **5 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
