.. _scene_reacteur_de_gibbs_white_johnson_dantzig_1958:

Reacteur de Gibbs (White Johnson Dantzig 1958)
==============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_reacteur_de_gibbs_white_johnson_dantzig_1958.svg
   :alt: Scène Reacteur de Gibbs (White Johnson Dantzig 1958)
   :align: center
   :width: 379px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 1/2 N2H4 + 1/2 O2, 3 500 K, 750 psi, 10 espèces

**Nœuds employés** (3 nœuds, 1 liaisons) : Réacteur d'équilibre (Gibbs), Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Reacteur de Gibbs (White Johnson Dantzig 1958)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** moles de H2O à l'équilibre : **0,7882** (publié : 0,7832) ; moles de N2 à l'équilibre : 0,4881 (publié : 0,4852).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Équilibre 1/2 N2H4 + 1/2 O2, 3 500 K, 750 psi
     - Réacteur d'équilibre (Gibbs)
     - T d'équilibre (K) = 3500.00 ; Puissance échangée (kW) = -5587.853 ; Espèce majoritaire = H2O (0.4811)
   * - Référence
     - Libelle
     - Texte = White, Johnson & Dantzig, J. Chem. Phys. 28 (1958) 751, exemple p. 753-755 : ; 1/2 N2H4 + 1/2 O2 à 3 500 K et 750 psi, 10 espèces (Table III, dernière colonne). ; Publié : H2O 0,783153 mol ; N2 0,485247 mol (total 1,638457 mol).
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance échangée : -5588 kW ; Valeurs = -5588 ; Source = Réacteur d'équilibre (Gibbs)

Validation : exemple p. 753-755, Table III
------------------------------------------

**Source.** W. White, S. Johnson, G. Dantzig, *Chemical Equilibrium in Complex Mixtures*, The Journal of Chemical Physics 28(5), 751-755, 1958 — exemple p. 753-755, Table III (clé de registre ``white_johnson_dantzig_1958``).

**L'exemple publié.** 1/2 N2H4 + 1/2 O2, 3 500 K, 750 psi, 10 espèces

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - moles de H2O à l'équilibre
     - 0,7832
     - **0,7882**
     - **+0,65 %**
     - ± 1 %
   * - moles de N2 à l'équilibre
     - 0,4852
     - **0,4881**
     - **+0,59 %**
     - ± 1 %

**Écart connu du modèle, déclaré.** Le nœud utilise les données NASA de gri30.yaml (Cantera), pas les F0/RT de la Table I (tables NBS 1947) : H2O et N2 à 0,6 %, espèces mineures jusqu'à 8 % (O), N atomique 3e-5 au lieu de 1,4e-3 mol -- écart de DONNÉES. Avec la Table I, la classe retrouve les 10 espèces à 1e-4 mol (test_reacteur_gibbs.py).

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
