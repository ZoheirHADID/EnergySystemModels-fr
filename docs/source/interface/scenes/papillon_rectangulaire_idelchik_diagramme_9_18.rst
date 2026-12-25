.. _scene_papillon_rectangulaire_idelchik_diagramme_9_18:

Papillon rectangulaire (Idelchik diagramme 9.18)
================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_papillon_rectangulaire_idelchik_diagramme_9_18.svg
   :alt: Scène Papillon rectangulaire (Idelchik diagramme 9.18)
   :align: center
   :width: 559px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** clapet plan mince, courbe 1, delta 40 deg

**Nœuds employés** (5 nœuds, 3 liaisons) : Source_P_h, Papillon rectangulaire, Libelle, Capteur, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Papillon rectangulaire (Idelchik diagramme 9.18)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : « convergence non mesurée » (une passe unique ne prouve rien).

**Ce qu'on observe.** zeta quadratique (-) : **8,000** (publié : 8,000).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Papillon 40 deg (Idelchik 9.18)
     - Papillon rectangulaire
     - Vitesse (m/s) = 0.255 ; Reynolds (-) = 25397 ; zeta laminaire (-) = 0.0674
   * - Référence
     - Libelle
     - Texte = Idel'chik, Handbook of Hydraulic Resistance 4e éd. (2008), Diagram 9.18 p. 647 ; zeta = 120/Re [1 + 0,5(1 + sin d)]/(1 - sin d)^2 + (1 - 50/Re) zeta_quad ; Clapet plan mince, a0/b0 0,5-1,0 (courbe 1), delta 40 deg. ; Publié : zeta_quad = 8,00.
   * - Sortie : Papillon 40 deg (Idelchik 9.18)
     - Capteur
     - 20.0 °C ; 3.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Reynolds : 25397 ; Zeta retenu : 8.05 ; Zeta quadratique : 8.00 ; Vitesse : 0.255 m/s ; Zeta laminaire : 0.067 ; Perte de charge : 261.5 Pa ; Valeurs = 25397 ; 8.05 ; 8.00 ; 0.255 ; 0.067 ; 261.5 ; Source = Papillon rectangulaire

Validation : Diagram 9.18 p. 647, tableau des zeta_quad
-------------------------------------------------------

**Source.** I. E. Idel'chik, *Handbook of Hydraulic Resistance*, 4e revue et augmentee, Begell House, 2008 — Diagram 9.18 p. 647, tableau des zeta_quad (clé de registre ``idelchik``).

**L'exemple publié.** clapet plan mince, courbe 1, delta 40 deg

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - zeta quadratique (-)
     - 8,000
     - **8,000**
     - **+0,00 %**
     - ± 0,0001 %

**Écart connu du modèle, déclaré.** Valeur du tableau rendue exactement ; le défaut 'legacy' donne 11,34 (+42 %).

**Conclusion.** Relevé du 2026-12-25 : les **1 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
