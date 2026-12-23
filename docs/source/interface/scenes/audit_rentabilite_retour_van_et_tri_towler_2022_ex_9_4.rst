.. _scene_audit_rentabilite_retour_van_et_tri_towler_2022_ex_9_4:

Audit - rentabilite, retour, VAN et TRI (Towler 2022 ex. 9.4)
=============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_rentabilite_retour_van_et_tri_towler_2022_ex_9_4.svg
   :alt: Scène Audit - rentabilite, retour, VAN et TRI (Towler 2022 ex. 9.4)
   :align: center
   :width: 377px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** scène livrée dont la description reste à rédiger.

**Nœuds employés** (3 nœuds, 0 liaisons) : Rentabilité (retour, VAN, TRI) ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - rentabilite, retour, VAN et TRI (Towler 2022 ex. 9.4)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** voir les valeurs affichées ci-dessous.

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

Validation
----------

**Aucun exemple publié n'est rejoué dans cette scène.** Elle montre le
fonctionnement des nœuds qu'elle assemble ; ses valeurs ne sont confrontées à
aucun article ni à aucun exemple résolu. Les modèles qu'elle emploie peuvent
l'être séparément : voir l'encadré *Validation* de leur page. Une scène de
validation par un cas publié reste **à construire** pour cette configuration
(demande du 08/12/2026, suivie dans la feuille de route du guide).

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
