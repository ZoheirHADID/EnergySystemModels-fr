.. _scene_froid_six_fluides_r_407c_10_kw_meunier_2010_tab_7_1:

Froid - six fluides R-407C 10 kW (Meunier 2010 tab. 7.1)
========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_froid_six_fluides_r_407c_10_kw_meunier_2010_tab_7_1.svg
   :alt: Scène Froid - six fluides R-407C 10 kW (Meunier 2010 tab. 7.1)
   :align: center
   :width: 528px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** R-407C, cycle parfait 10 kW, condensation 30 °C, évaporation 3 / 1,6 / 1 bar, surchauffe et sous-refroidissement 5 K

**Nœuds employés** (16 nœuds, 15 liaisons) : Bouclage (recyclage) ×3, Compresseur ×3, Condenseur ×3, Détendeur ×3, Evaporateur ×3, Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Froid - six fluides R-407C 10 kW (Meunier 2010 tab. 7.1)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** R-407C à 3 bar : v1 (dm3/kg) : **79,03** (publié : 79,04) ; R-407C à 3 bar : T2is (°C) : 48,35 (publié : 48,30) ; R-407C à 3 bar : taux de compression : 3,919 (publié : 3,920). Sur les 8 grandeurs comparées ci-dessous, le plus grand écart est de 0,19 % (R-407C à 1,6 bar : T2is (°C)).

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
     - Q_comp(kW) = 1.907 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 48.35
   * - Condenseur 3 bar
     - Condenseur
     - Q_cond (kW) = 11.907 ; Tcond(°C) = 24.55
   * - Détendeur 3 bar
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -16.66
   * - Évaporateur 3 bar
     - Evaporateur
     - Q_evap (kW) = 10.000 ; Tevap(°C) = -18.19
   * - Bouclage 1,6 bar
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 2 ; Statut = convergé
   * - Compresseur 1,6 bar
     - Compresseur
     - Q_comp(kW) = 2.954 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 55.61
   * - Condenseur 1,6 bar
     - Condenseur
     - Q_cond (kW) = 12.954 ; Tcond(°C) = 24.55
   * - Détendeur 1,6 bar
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -31.55
   * - Évaporateur 1,6 bar
     - Evaporateur
     - Q_evap (kW) = 10.000 ; Tevap(°C) = -33.65
   * - Bouclage 1 bar
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 2 ; Statut = convergé
   * - Compresseur 1 bar
     - Compresseur
     - Q_comp(kW) = 3.807 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 61.71
   * - Condenseur 1 bar
     - Condenseur
     - Q_cond (kW) = 13.807 ; Tcond(°C) = 24.55
   * - Détendeur 1 bar
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -41.42
   * - …
     - 
     - 2 autres nœuds non reproduits

Validation : ch. 7, tableau 7.1 p. 183-184
------------------------------------------

**Source.** Meunier, Rivet, Terrier, *Froid industriel*, 2e edition, Dunod, 2010, 2010 — ch. 7, tableau 7.1 p. 183-184 (clé de registre ``meunier_2010``).

**L'exemple publié.** R-407C, cycle parfait 10 kW, condensation 30 °C, évaporation 3 / 1,6 / 1 bar, surchauffe et sous-refroidissement 5 K

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - R-407C à 3 bar : v1 (dm3/kg)
     - 79,04
     - **79,03**
     - **−0,01 %**
     - ± 0,1 %
   * - R-407C à 3 bar : T2is (°C)
     - 48,30
     - **48,35**
     - **+0,10 %**
     - ± 0,1500
   * - R-407C à 3 bar : taux de compression
     - 3,920
     - **3,919**
     - **−0,02 %**
     - ± 0,0200
   * - R-407C à 1,6 bar : T2is (°C)
     - 55,50
     - **55,61**
     - **+0,19 %**
     - ± 0,1500
   * - R-407C à 1,6 bar : taux de compression
     - 7,340
     - **7,349**
     - **+0,12 %**
     - ± 0,0200
   * - R-407C à 1 bar : v1 (dm3/kg)
     - 224,1
     - **224,1**
     - **−0,01 %**
     - ± 0,1 %
   * - R-407C à 1 bar : T2is (°C)
     - 61,60
     - **61,71**
     - **+0,18 %**
     - ± 0,1500
   * - R-407C à 1 bar : taux de compression
     - 11,75
     - **11,76**
     - **+0,07 %**
     - ± 0,0200

**Écart connu du modèle, déclaré.** Le R-407C de CoolProp (mélange prédéfini) donne Δh0 +5,2 à +5,6 % au-dessus du livre et donc un débit aspiré -4 à -5 % : Δh0 et débit non contrôlés ; v1 à 1,6 bar 143,8 pour 148,8 publié (+3,4 %, alors que 3 et 1 bar collent), non contrôlé. T2is, τ et v1 à 3 et 1 bar contrôlés.

**Conclusion.** Relevé du 2026-12-23 : les **8 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
