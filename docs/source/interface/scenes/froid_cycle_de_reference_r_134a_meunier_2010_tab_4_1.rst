.. _scene_froid_cycle_de_reference_r_134a_meunier_2010_tab_4_1:

Froid - cycle de reference R-134a (Meunier 2010 tab. 4.1)
=========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_froid_cycle_de_reference_r_134a_meunier_2010_tab_4_1.svg
   :alt: Scène Froid - cycle de reference R-134a (Meunier 2010 tab. 4.1)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** R-134a, évaporation -25 °C, condensation +40 °C, cycle de référence (compression isentropique)

**Nœuds employés** (11 nœuds, 12 liaisons) : Capteur ×4, Bouclage (recyclage), Compresseur, Condenseur, Détendeur, Evaporateur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Froid - cycle de reference R-134a (Meunier 2010 tab. 4.1)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** COP : **2,696** (publié : 2,700) ; température de refoulement T2 (K) : 323,2 (publié : 323,0).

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
     - Q_comp(kW) = 47.124 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 50.03
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 174.164 ; Tcond(°C) = 40.00
   * - Détendeur
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -25.00
   * - Évaporateur
     - Evaporateur
     - Q_evap (kW) = 127.040 ; Tevap(°C) = -25.00
   * - Référence
     - Libelle
     - Texte = Meunier, Rivet et al., Froid industriel, 2e éd. (Dunod 2010), tableau 4.1 p. 125-126 ; R-134a : évaporation -25 °C, condensation +40 °C, sans surchauffe ni sous-refroidissement, ; compression isentropique. Publié : COP = 2.70 ; T2 = 323 K.
   * - Sortie : Compresseur
     - Capteur
     - 50.0 °C ; 10.17 bar
   * - Sortie : Condenseur
     - Capteur
     - 40.0 °C ; 10.17 bar
   * - Sortie : Détendeur
     - Capteur
     - -25.0 °C ; 1.06 bar
   * - Sortie : Évaporateur
     - Capteur
     - -25.0 °C ; 1.06 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - COP froid : 2.70 ; Compresseur : 47.1 kW ; Évaporateur : 127.0 kW ; Condenseur : 174.2 kW ; Valeurs = 2.70 ; 47.1 ; 127.0 ; 174.2 ; Source = Compresseur, Evaporateur, Condenseur

Validation : ch. 4, tableau 4.1 p. 125-126
------------------------------------------

**Source.** Meunier, Rivet, Terrier, *Froid industriel*, 2e edition, Dunod, 2010, 2010 — ch. 4, tableau 4.1 p. 125-126 (clé de registre ``meunier_2010``).

**L'exemple publié.** R-134a, évaporation -25 °C, condensation +40 °C, cycle de référence (compression isentropique)

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - COP
     - 2,700
     - **2,696**
     - **−0,15 %**
     - ± 0,0150
   * - température de refoulement T2 (K)
     - 323,0
     - **323,2**
     - **+0,06 %**
     - ± 1,000

**Écart connu du modèle, déclaré.** Propriétés du livre (ASHRAE/Refprop) contre CoolProp ; COP publié à 2 décimales (CoolProp : 2,696 / 2,301 / 2,899).

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
