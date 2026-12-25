.. _scene_chambre_de_combustion_colannino_2006_ex_2_3:

Chambre de combustion (Colannino 2006 ex. 2.3)
==============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_chambre_de_combustion_colannino_2006_ex_2_3.svg
   :alt: Scène Chambre de combustion (Colannino 2006 ex. 2.3)
   :align: center
   :width: 573px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** CH2,5 à 15 % d'excès d'air

**Nœuds employés** (6 nœuds, 4 liaisons) : Source_P_h ×2, Combusteur, Libelle, Capteur, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Chambre de combustion (Colannino 2006 ex. 2.3)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** O2 des fumées sur sec (%) : **2,940** (publié : 2,950) ; facteur d'air λ : 1,150 (publié : 1,150).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Chambre CH2,5 (ex. 2.3)
     - Combusteur
     - Puissance combustible (kW) = 430.000 ; Température entrée (°C) = 26.85 ; Température sortie (°C) = 1994.83
   * - Référence
     - Libelle
     - Texte = Colannino, Modeling of Combustion Systems (2006), Example 2.3 p. 136, Table 2.2 ; Combustible CH2,5 (= 1/3 n-C6H14 + 2/3 C3H8), 15 % d'excès d'air. ; Publié : O2 2,95 % sur sec (2,56 % humide), H2O 13,1 %. ; La température de sortie n'est pas validée (propriétés de l'air).
   * - Sortie : Chambre CH2,5 (ex. 2.3)
     - Capteur
     - 1994.8 °C ; 1.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance combustible : 430.0 kW ; Débit sortie : 0.188 kg/s ; Air stœchiométrique : 15.5 kg/kg ; O2 fumées, sur sec : 2.94 % ; Facteur d'air λ : 1.15 ; Valeurs = 430.0 ; 0.188 ; 15.5 ; 2.94 ; 1.15 ; Source = Combusteur

Validation : ch. 2, Example 2.3 p. 136
--------------------------------------

**Source.** J. Colannino, *Modeling of Combustion Systems: A Practical Approach*, CRC Press / Taylor & Francis, 2006 — ch. 2, Example 2.3 p. 136 (clé de registre ``colannino_2006``).

**L'exemple publié.** CH2,5 à 15 % d'excès d'air

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - O2 des fumées sur sec (%)
     - 2,950
     - **2,940**
     - **−0,34 %**
     - ± 0,0200
   * - facteur d'air λ
     - 1,150
     - **1,150**
     - **+0,00 %**
     - ± 0,0010

**Écart connu du modèle, déclaré.** O2 sec -0,4 % : air de la bibliothèque (Ar, CO2) contre 79/21.

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
