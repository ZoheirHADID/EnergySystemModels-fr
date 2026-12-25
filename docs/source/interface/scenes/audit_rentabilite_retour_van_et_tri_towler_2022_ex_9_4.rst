.. _scene_audit_rentabilite_retour_van_et_tri_towler_2022_ex_9_4:

Audit - rentabilite, retour, VAN et TRI (Towler 2022 ex. 9.4)
=============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_rentabilite_retour_van_et_tri_towler_2022_ex_9_4.svg
   :alt: Scène Audit - rentabilite, retour, VAN et TRI (Towler 2022 ex. 9.4)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Deux calculs publiés : un projet à flux variables (Towler et Sinnott 2022, exemple 9.4) et une action à gain constant (BREF efficacité énergétique 2009, tableau 3.26).

**Nœuds employés** (5 nœuds, 2 liaisons) : Rentabilité (retour, VAN, TRI) ×2, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - rentabilite, retour, VAN et TRI (Towler 2022 ex. 9.4)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Le projet a une VAN de **146,40 M$** (publié : 146,40) et un TRI de 44,35 % (publié : 44,35). L'action du BREF est remboursée en 7,0 ans (publié : 7,0). Voir :doc:`../../010-achat-energie/rentabilite_actions`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Projet à flux variables (Towler 9.4)
     - Rentabilité (retour, VAN, TRI)
     - Temps de retour simple (ans) = 2.3447 ; VAN (monnaie) = 146.4 ; TRI (%) = 44.348
   * - Action à gain constant (BREF)
     - Rentabilité (retour, VAN, TRI)
     - Temps de retour simple (ans) = 6.9735 ; VAN (monnaie) = 536.48 ; TRI (%) = 7.1551
   * - Référence
     - Libelle
     - Texte = Towler et Sinnott, Chemical Engineering Design (2022), exemple 9.4, p. 320 : VAN à 12 % 146,40 M$, TRI 44,35 %. ; BREF efficacité énergétique (2009), tableau 3.26, p. 225 : 5 000 EUR investis, 717 EUR par an, 10 ans, 5 % : ; VAN 536 et retour 7,0 ans publiés, retrouvés. Le TRI publié (6,7 %) est faux : à 6,7 % la VAN vaut encore ; 106. Le nœud donne 7,16 %.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - VAN (monnaie) : 146.4 ; TRI : 44.3 % ; Valeurs = 146.4 ; 44.3 ; Source = Rentabilité (retour, VAN, TRI)
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - VAN (monnaie) : 536.5 ; TRI : 7.16 % ; Valeurs = 536.5 ; 7.16 ; Source = Rentabilité (retour, VAN, TRI)

Validation
----------

**Exemples publiés rejoués : Towler et Sinnott 2022, exemple 9.4 ; BREF 2009, tableau 3.26.** Les valeurs publiées et celles de la scène sont
données dans *Ce qu'on observe* ; tous les cas et leurs écarts sont dans
:doc:`../../010-achat-energie/rentabilite_actions`. Vérifié à chaque exécution de la suite de la bibliothèque par
``test/PyqtSimulator/test_scenes_audit_energetique.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
