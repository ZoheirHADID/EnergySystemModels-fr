.. _scene_froid_six_fluides_r_717_10_kw_meunier_2010_tab_7_1:

Froid - six fluides R-717 10 kW (Meunier 2010 tab. 7.1)
=======================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_froid_six_fluides_r_717_10_kw_meunier_2010_tab_7_1.svg
   :alt: Scène Froid - six fluides R-717 10 kW (Meunier 2010 tab. 7.1)
   :align: center
   :width: 528px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** R-717, cycle parfait 10 kW, condensation 30 °C, évaporation 3 / 1,6 / 1 bar, surchauffe et sous-refroidissement 5 K

**Nœuds employés** (16 nœuds, 15 liaisons) : Bouclage (recyclage) ×3, Compresseur ×3, Condenseur ×3, Détendeur ×3, Evaporateur ×3, Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Froid - six fluides R-717 10 kW (Meunier 2010 tab. 7.1)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** R-717 à 3 bar : Δh0 (kJ/kg) : **1 146** (publié : 1 146) ; R-717 à 3 bar : v1 (dm3/kg) : 415,7 (publié : 415,8) ; R-717 à 3 bar : débit aspiré (m3/h) : 13,05 (publié : 13,05). Sur les 15 grandeurs comparées ci-dessous, le plus grand écart est de 0,3 % (R-717 à 3 bar : T2is (°C)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Bouclage 3 bar
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 2 ; Statut = convergé
   * - Compresseur 3 bar
     - Compresseur
     - Q_comp(kW) = 1.728 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 93.52
   * - Condenseur 3 bar
     - Condenseur
     - Q_cond (kW) = 11.728 ; Tcond(°C) = 30.00
   * - Détendeur 3 bar
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -9.22
   * - Évaporateur 3 bar
     - Evaporateur
     - Q_evap (kW) = 10.000 ; Tevap(°C) = -9.22
   * - Bouclage 1,6 bar
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 2 ; Statut = convergé
   * - Compresseur 1,6 bar
     - Compresseur
     - Q_comp(kW) = 2.677 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 127.01
   * - Condenseur 1,6 bar
     - Condenseur
     - Q_cond (kW) = 12.677 ; Tcond(°C) = 30.00
   * - Détendeur 1,6 bar
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -23.81
   * - Évaporateur 1,6 bar
     - Evaporateur
     - Q_evap (kW) = 10.000 ; Tevap(°C) = -23.81
   * - Bouclage 1 bar
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 2 ; Statut = convergé
   * - Compresseur 1 bar
     - Compresseur
     - Q_comp(kW) = 3.455 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 154.47
   * - Condenseur 1 bar
     - Condenseur
     - Q_cond (kW) = 13.455 ; Tcond(°C) = 30.00
   * - Détendeur 1 bar
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -33.58
   * - …
     - 
     - 2 autres nœuds non reproduits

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

**Conclusion.** Relevé du 2026-12-24 : les **15 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
