.. _scene_lit_de_grains_ergun_towler_2022_ex_15_4:

Lit de grains Ergun (Towler 2022 ex. 15.4)
==========================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_lit_de_grains_ergun_towler_2022_ex_15_4.svg
   :alt: Scène Lit de grains Ergun (Towler 2022 ex. 15.4)
   :align: center
   :width: 580px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** lit R150 : billes 1,588 mm, eps 0,4, L 1,262 m, D 1,829 m

**Nœuds employés** (5 nœuds, 3 liaisons) : Source_P_h, Lit de grains (Ergun), Libelle, Capteur, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Lit de grains Ergun (Towler 2022 ex. 15.4)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : « convergence non mesurée » (une passe unique ne prouve rien).

**Ce qu'on observe.** perte de charge (Pa) : **73 101** (publié : 73 027) ; vitesse en fût vide (m/s) : 1,073 (publié : 1,073).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Lit R150 (Ergun 150 / 1,75)
     - Lit de grains (Ergun)
     - Vitesse en fût vide (m/s) = 1.0732 ; Reynolds de grain (-) = 451.4 ; lambda du lit (-) = 36.5511
   * - Référence
     - Libelle
     - Texte = Towler & Sinnott (2022), Example 15.4, lit R150, p. 552 (éq. 15.28, Ergun 1952) ; Billes 1,588 mm, eps 0,4, lit 1,262 m, diamètre 1,829 m, 10 151 m3/h. ; rho 4,37 kg/m3, mu 1,65e-5 Pa.s (Table 15.8) : hydrogène de substitution ; à 723,9 K et 135,3 bar (mêmes rho et mu). A = 300, B' = 3,5 : forme d'Ergun. ; Publié : u = 1,073 m/s, dP = 73 027 Pa.
   * - Sortie : Lit R150 (Ergun 150 / 1,75)
     - Capteur
     - 450.8 °C ; 134.56 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Reynolds de grain : 451.4 ; Lambda du lit : 36.6 ; Vitesse en fût vide : 1.07 m/s ; Perte de charge : 73101 Pa ; Valeurs = 451.4 ; 36.6 ; 1.07 ; 73101 ; Source = Lit de grains (Ergun)

Validation : Example 15.4 p. 552, éq. 15.28
-------------------------------------------

**Source.** G. Towler, R. Sinnott, *Chemical Engineering Design: Principles, Practice and Economics of Plant and Process Design*, 3rd ed., Butterworth-Heinemann (ISBN 978-0-12-821179-3), 2022 — Example 15.4 p. 552, éq. 15.28 (clé de registre ``towler_sinnott_2022``).

**L'exemple publié.** lit R150 : billes 1,588 mm, eps 0,4, L 1,262 m, D 1,829 m

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - perte de charge (Pa)
     - 73 027
     - **73 101**
     - **+0,10 %**
     - ± 0,2 %
   * - vitesse en fût vide (m/s)
     - 1,073
     - **1,073**
     - **+0,02 %**
     - ± 0,1 %

**Écart connu du modèle, déclaré.** dP +0,10 % : vitesse arrondie à 1,073 m/s dans l'ouvrage.

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
