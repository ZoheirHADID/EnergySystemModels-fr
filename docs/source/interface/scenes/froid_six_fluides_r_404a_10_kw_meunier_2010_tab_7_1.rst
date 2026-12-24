.. _scene_froid_six_fluides_r_404a_10_kw_meunier_2010_tab_7_1:

Froid - six fluides R-404A 10 kW (Meunier 2010 tab. 7.1)
========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_froid_six_fluides_r_404a_10_kw_meunier_2010_tab_7_1.svg
   :alt: Scène Froid - six fluides R-404A 10 kW (Meunier 2010 tab. 7.1)
   :align: center
   :width: 528px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** R-404A, cycle parfait 10 kW, condensation 30 °C, évaporation 3 / 1,6 / 1 bar, surchauffe et sous-refroidissement 5 K

**Nœuds employés** (16 nœuds, 15 liaisons) : Bouclage (recyclage) ×3, Compresseur ×3, Condenseur ×3, Détendeur ×3, Evaporateur ×3, Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Froid - six fluides R-404A 10 kW (Meunier 2010 tab. 7.1)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** R-404A à 3 bar : Δh0 (kJ/kg) : **123,9** (publié : 122,7) ; R-404A à 3 bar : v1 (dm3/kg) : 66,77 (publié : 66,80) ; R-404A à 3 bar : débit aspiré (m3/h) : 19,39 (publié : 19,60). Sur les 15 grandeurs comparées ci-dessous, le plus grand écart est de 1,1 % (R-404A à 1 bar : débit aspiré (m3/h)).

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
     - Q_comp(kW) = 2.579 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 40.89
   * - Condenseur 3 bar
     - Condenseur
     - Q_cond (kW) = 12.579 ; Tcond(°C) = 29.62
   * - Détendeur 3 bar
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -20.41
   * - Évaporateur 3 bar
     - Evaporateur
     - Q_evap (kW) = 10.000 ; Tevap(°C) = -20.63
   * - Bouclage 1,6 bar
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 2 ; Statut = convergé
   * - Compresseur 1,6 bar
     - Compresseur
     - Q_comp(kW) = 3.943 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 44.27
   * - Condenseur 1,6 bar
     - Condenseur
     - Q_cond (kW) = 13.943 ; Tcond(°C) = 29.62
   * - Détendeur 1,6 bar
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -35.91
   * - Évaporateur 1,6 bar
     - Evaporateur
     - Q_evap (kW) = 10.000 ; Tevap(°C) = -36.20
   * - Bouclage 1 bar
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 2 ; Statut = convergé
   * - Compresseur 1 bar
     - Compresseur
     - Q_comp(kW) = 5.093 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 47.44
   * - Condenseur 1 bar
     - Condenseur
     - Q_cond (kW) = 15.093 ; Tcond(°C) = 29.62
   * - Détendeur 1 bar
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -46.13
   * - …
     - 
     - 2 autres nœuds non reproduits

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

**Conclusion.** Relevé du 2026-12-24 : les **15 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
