.. _scene_vanne_3_voies_kv_ashrae_hvac_2024_ch_46:

Vanne 3 voies, Kv (ASHRAE HVAC 2024 ch. 46)
===========================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_vanne_3_voies_kv_ashrae_hvac_2024_ch_46.svg
   :alt: Scène Vanne 3 voies, Kv (ASHRAE HVAC 2024 ch. 46)
   :align: center
   :width: 510px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** eau 2,27 m3/h, 6,9 kPa à la vanne grande ouverte

**Nœuds employés** (5 nœuds, 3 liaisons) : Source_P_h ×2, Vanne 3 voies, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Vanne 3 voies, Kv (ASHRAE HVAC 2024 ch. 46)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : « convergence non mesurée » (une passe unique ne prouve rien).

**Ce qu'on observe.** Kvs recommandé (m3/h) : **8,634** (publié : 8,630).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Vanne 6,9 kPa (ASHRAE éq. 2)
     - Vanne 3 voies
     - Ouverture (%) = 100.0 ; Ratio α effectif (-) = 1.000 ; Kvs voie directe eff. (m3/h) = 8.00
   * - Référence
     - Libelle
     - Texte = ASHRAE HVAC Systems and Equipment (SI) 2024, ch. 46, éq. (1)-(2) p. 46.10 ; Kv = Q (SG / 0,01 p)^0,5 ; Q 2,27 m3/h, p 6,9 kPa (0,069 bar). ; Autorité cible 0,5 : DP vanne visé = DP branche variable = 0,069 bar. ; Publié : Kv 8,63 (racine arrondie 0,263).
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Kvs recommandé : 8.63 m³/h ; Kvs voie directe eff. : 8.00 m³/h ; Autorité a : 0.538 ; Perte de charge vanne max : 8037 Pa ; Valeurs = 8.63 ; 8.00 ; 0.538 ; 8037 ; Source = Vanne 3 voies

Validation : ch. 46 Valves, éq. (1)-(2) p. 46.10
------------------------------------------------

**Source.** ASHRAE, *ASHRAE Handbook-Heating, Ventilating, and Air Conditioning*, 2024 SI, 2024 — ch. 46 Valves, éq. (1)-(2) p. 46.10 (clé de registre ``ashrae_hvac_systems_equipment_2024``).

**L'exemple publié.** eau 2,27 m3/h, 6,9 kPa à la vanne grande ouverte

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - Kvs recommandé (m3/h)
     - 8,630
     - **8,634**
     - **+0,05 %**
     - ± 0,2 %

**Écart connu du modèle, déclaré.** +0,1 % : racine arrondie à 0,263 dans l'ouvrage, eau à 20 °C (SG 0,998).

**Conclusion.** Relevé du 2026-12-25 : les **1 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
