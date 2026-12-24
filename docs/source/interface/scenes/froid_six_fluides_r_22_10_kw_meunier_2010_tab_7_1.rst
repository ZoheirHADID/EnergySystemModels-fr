.. _scene_froid_six_fluides_r_22_10_kw_meunier_2010_tab_7_1:

Froid - six fluides R-22 10 kW (Meunier 2010 tab. 7.1)
======================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_froid_six_fluides_r_22_10_kw_meunier_2010_tab_7_1.svg
   :alt: Scène Froid - six fluides R-22 10 kW (Meunier 2010 tab. 7.1)
   :align: center
   :width: 528px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** R-22, cycle parfait 10 kW, condensation 30 °C, évaporation 3 / 1,6 / 1 bar, surchauffe et sous-refroidissement 5 K

**Nœuds employés** (16 nœuds, 15 liaisons) : Bouclage (recyclage) ×3, Compresseur ×3, Condenseur ×3, Détendeur ×3, Evaporateur ×3, Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Froid - six fluides R-22 10 kW (Meunier 2010 tab. 7.1)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** R-22 à 3 bar : Δh0 (kJ/kg) : **172,4** (publié : 172,4) ; R-22 à 3 bar : v1 (dm3/kg) : 78,52 (publié : 78,52) ; R-22 à 3 bar : débit aspiré (m3/h) : 16,39 (publié : 16,40). Sur les 15 grandeurs comparées ci-dessous, le plus grand écart est de 0,082 % (R-22 à 1,6 bar : débit aspiré (m3/h)).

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
     - Q_comp(kW) = 2.053 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 57.89
   * - Condenseur 3 bar
     - Condenseur
     - Q_cond (kW) = 12.053 ; Tcond(°C) = 30.00
   * - Détendeur 3 bar
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -14.65
   * - Évaporateur 3 bar
     - Evaporateur
     - Q_evap (kW) = 10.000 ; Tevap(°C) = -14.65
   * - Bouclage 1,6 bar
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 2 ; Statut = convergé
   * - Compresseur 1,6 bar
     - Compresseur
     - Q_comp(kW) = 3.166 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 69.93
   * - Condenseur 1,6 bar
     - Condenseur
     - Q_cond (kW) = 13.166 ; Tcond(°C) = 30.00
   * - Détendeur 1,6 bar
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -30.57
   * - Évaporateur 1,6 bar
     - Evaporateur
     - Q_evap (kW) = 10.000 ; Tevap(°C) = -30.57
   * - Bouclage 1 bar
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 2 ; Statut = convergé
   * - Compresseur 1 bar
     - Compresseur
     - Q_comp(kW) = 4.071 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 79.82
   * - Condenseur 1 bar
     - Condenseur
     - Q_cond (kW) = 14.071 ; Tcond(°C) = 30.00
   * - Détendeur 1 bar
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -41.09
   * - …
     - 
     - 2 autres nœuds non reproduits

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

**Conclusion.** Relevé du 2026-12-24 : les **15 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
