.. _scene_vide_debit_a_aspirer_pompe_a_anneau_et_vidage_bannwarth_2005:

Vide - debit a aspirer, pompe a anneau et vidage (Bannwarth 2005)
=================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_vide_debit_a_aspirer_pompe_a_anneau_et_vidage_bannwarth_2005.svg
   :alt: Scène Vide - debit a aspirer, pompe a anneau et vidage (Bannwarth 2005)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 12 kg/h d'air saturé à 100 mbar ; enceinte de 0,5 m³

**Nœuds employés** (7 nœuds, 3 liaisons) : Afficheur multi-signaux ×3, Débit à aspirer sous vide, Pompe à vide à anneau liquide, Vidage d'une enceinte sous vide, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Vide - debit a aspirer, pompe a anneau et vidage (Bannwarth 2005)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** débit aspiré (m³/h) : **242,6** (publié : 241,8) ; rendement isotherme : 0,3990 (publié : 0,4060) ; durée (s) : 592,0 (publié : 591,6).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air saturé à 35 °C (ex. 1.18)
     - Débit à aspirer sous vide
     - Débit molaire total (kmol/s) = 0.00026297 ; Pression partielle de la vapeur ajoutée (Pa) = 5629 ; Débit de vapeur ajoutée (kg/s) = 0.0026667
   * - Pompe à anneau liquide (fig. 3-38)
     - Pompe à vide à anneau liquide
     - Débit aspiré du catalogue (m3/h) = 342 ; Débit aspiré réel (m3/h) = 342 ; Puissance isotherme (W) = 3527.2
   * - Vidage de 0,5 m³ (ex. 6.1)
     - Vidage d'une enceinte sous vide
     - Temps de vidage (s) = 592.04 ; Temps de chaque tronçon, de la haute à la basse pression (s) = [489.83313437832146, 102.20631829699485] ; Pression que la fuite empêche de franchir (Pa) = 0
   * - Référence
     - Libelle
     - Texte = Bannwarth, Liquid Ring Vacuum Pumps, Compressors and Systems (2005), ex. 1.18 p. 86-96, ; fig. 3-38 p. 193 (lue) et ex. 6.1 p. 333. Publié : 241,84 m³/h ; 3,6 kW isothermes, rendement 0,406 ; ; vidage en 9,86 min.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Débit volumique à aspirer : 242.5 m³/h ; Débit de vapeur ajoutée : 0.0027 kg/s ; Débit molaire total : 0.0003 kmol/s ; Valeurs = 242.5 ; 0.0027 ; 0.0003 ; Source = Débit à aspirer sous vide
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rendement isotherme : 39.9 % ; Puissance à l'arbre : 8840 W ; Puissance isotherme : 3527 W ; Débit aspiré du catalogue : 342.0 m³/h ; Valeurs = 39.9 ; 8840 ; 3527 ; 342.0 ; Source = Pompe à vide à anneau liquide
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Temps de vidage : 592.0 s ; Valeurs = 592.0 ; Source = Vidage d'une enceinte sous vide

Validation : ex. 1.18 p. 86-96, fig. 3-38 p. 193, ex. 6.1 p. 333
----------------------------------------------------------------

**Source.** H. Bannwarth, *Liquid Ring Vacuum Pumps, Compressors and Systems*, Wiley-VCH, ISBN 3-527-31249-8, 2005 — ex. 1.18 p. 86-96, fig. 3-38 p. 193, ex. 6.1 p. 333 (clé de registre ``bannwarth_2005``).

**L'exemple publié.** 12 kg/h d'air saturé à 100 mbar ; enceinte de 0,5 m³

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - débit aspiré (m³/h)
     - 241,8
     - **242,6**
     - **+0,29 %**
     - ± 0,4 %
   * - rendement isotherme
     - 0,4060
     - **0,3990**
     - **−1,72 %**
     - ± 0,0200
   * - durée (s)
     - 591,6
     - **592,0**
     - **+0,07 %**
     - ± 1,000

**Conclusion.** Relevé du 2026-12-25 : les **3 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
