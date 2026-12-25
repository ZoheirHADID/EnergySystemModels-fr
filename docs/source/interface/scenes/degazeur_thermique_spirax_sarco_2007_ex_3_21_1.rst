.. _scene_degazeur_thermique_spirax_sarco_2007_ex_3_21_1:

Degazeur thermique (Spirax Sarco 2007 ex. 3.21.1)
=================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_degazeur_thermique_spirax_sarco_2007_ex_3_21_1.svg
   :alt: Scène Degazeur thermique (Spirax Sarco 2007 ex. 3.21.1)
   :align: center
   :width: 665px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 9311 kg/h à 85 °C, vapeur saturée 10 bar eff.

**Nœuds employés** (7 nœuds, 5 liaisons) : Source_P_h ×2, Capteur ×2, Dégazeur thermique, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Degazeur thermique (Spirax Sarco 2007 ex. 3.21.1)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** vapeur (kg/s) : **0,0929** (publié : 0,0928) ; température (°C) : 105,0 (publié : 105,0).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Dégazeur à 105 °C
     - Dégazeur thermique
     - Débit de vapeur de dégazage (kg/s) = 0.092901 ; Débit d'eau dégazée (kg/s) = 2.6793 ; Débit d'évent (kg/s) = 0
   * - Référence
     - Libelle
     - Texte = Spirax Sarco, The Steam and Condensate Loop (2007), ex. 3.21.1 p. 3.21.8-3.21.9. ; Publié : 334 kg/h de vapeur. Le débit de la source de vapeur est ignoré : le dégazeur ; calcule celui dont il a besoin.
   * - Sortie : Dégazeur à 105 °C
     - Capteur
     - 105.0 °C ; 1.21 bar
   * - Sortie : Dégazeur à 105 °C
     - Capteur
     - 105.0 °C ; 1.21 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Chaleur apportée par la vapeur : 217.4 kW ; Débit d'eau dégazée : 2.68 kg/s ; Débit de vapeur de dégazage : 0.093 kg/s ; Valeurs = 217.4 ; 2.68 ; 0.093 ; Source = Dégazeur thermique

Validation : ex. 3.21.1 p. 3.21.8
---------------------------------

**Source.** Spirax Sarco, *The Steam and Condensate Loop*, 2005 — ex. 3.21.1 p. 3.21.8 (clé de registre ``spirax_sarco_2005``).

**L'exemple publié.** 9311 kg/h à 85 °C, vapeur saturée 10 bar eff.

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - vapeur (kg/s)
     - 0,0928
     - **0,0929**
     - **+0,13 %**
     - ± 0,5 %
   * - température (°C)
     - 105,0
     - **105,0**
     - **+0,00 %**
     - ± 0,0500

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
