.. _scene_froid_cinq_fluides_r_134a_meunier_2010_tab_3_19:

Froid - cinq fluides R-134a (Meunier 2010 tab. 3.19)
====================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_froid_cinq_fluides_r_134a_meunier_2010_tab_3_19.svg
   :alt: Scène Froid - cinq fluides R-134a (Meunier 2010 tab. 3.19)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** R-134a, évaporation 2 °C, condensation 40 °C, sous-refroidissement 5 K, surchauffe 10 K, compression isentropique

**Nœuds employés** (11 nœuds, 12 liaisons) : Capteur ×4, Bouclage (recyclage), Compresseur, Condenseur, Détendeur, Evaporateur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Froid - cinq fluides R-134a (Meunier 2010 tab. 3.19)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** COP : **6,212** (publié : 6,210) ; taux de compression τ : 3,231 (publié : 3,230) ; température de refoulement (°C) : 53,66 (publié : 53,00). Sur les 5 grandeurs comparées ci-dessous, le plus grand écart est de 1,2 % (température de refoulement (°C)).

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
     - Q_comp(kW) = 25.719 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 53.66
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 185.486 ; Tcond(°C) = 40.00
   * - Détendeur
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = 2.00
   * - Évaporateur
     - Evaporateur
     - Q_evap (kW) = 159.767 ; Tevap(°C) = 2.00
   * - Référence
     - Libelle
     - Texte = Meunier, Rivet et al., Froid industriel, 2e éd. (Dunod 2010), tableau 3.19 p. 114-115 ; R-134a : évaporation 2 °C, condensation 40 °C, sous-refroidissement 5 K, surchauffe 10 K, ; compression isentropique. Publié : COP 6.21 ; τ 3.23 ; refoulement 53 °C ; ; q0 159 kJ/kg ; 2348 kJ/m³.
   * - Sortie : Compresseur
     - Capteur
     - 53.7 °C ; 10.17 bar
   * - Sortie : Condenseur
     - Capteur
     - 35.0 °C ; 10.17 bar
   * - Sortie : Détendeur
     - Capteur
     - 2.0 °C ; 3.15 bar
   * - Sortie : Évaporateur
     - Capteur
     - 12.0 °C ; 3.15 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - COP froid : 6.21 ; Compresseur : 25.7 kW ; Évaporateur : 159.8 kW ; Condenseur : 185.5 kW ; Valeurs = 6.21 ; 25.7 ; 159.8 ; 185.5 ; Source = Compresseur, Evaporateur, Condenseur

Validation : ch. 3, tableau 3.19 p. 114-115
-------------------------------------------

**Source.** Meunier, Rivet, Terrier, *Froid industriel*, 2e edition, Dunod, 2010, 2010 — ch. 3, tableau 3.19 p. 114-115 (clé de registre ``meunier_2010``).

**L'exemple publié.** R-134a, évaporation 2 °C, condensation 40 °C, sous-refroidissement 5 K, surchauffe 10 K, compression isentropique

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - COP
     - 6,210
     - **6,212**
     - **+0,03 %**
     - ± 0,0300
   * - taux de compression τ
     - 3,230
     - **3,231**
     - **+0,04 %**
     - ± 1 %
   * - température de refoulement (°C)
     - 53,00
     - **53,66**
     - **+1,24 %**
     - ± 1,000
   * - production frigorifique massique (kJ/kg)
     - 159,0
     - **159,8**
     - **+0,48 %**
     - ± 1 %
   * - production frigorifique volumique (kJ/m³)
     - 2 348
     - **2 350**
     - **+0,09 %**
     - ± 1,5 %

**Écart connu du modèle, déclaré.** Propriétés du livre contre CoolProp, valeurs publiées arrondies ; écart maximal sur q0 volumique du R-600a (1 262 kJ/m³ pour 1 280, -1,4 %) et q0 massique du R-600a (289,8 pour 292, -0,8 %).

**Conclusion.** Relevé du 2026-12-25 : les **5 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
