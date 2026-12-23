.. _scene_audit_droite_de_chauffage_et_cusum_beggs_2002_ex_4_4:

Audit - droite de chauffage et CUSUM (Beggs 2002 ex. 4.4)
=========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_droite_de_chauffage_et_cusum_beggs_2002_ex_4_4.svg
   :alt: Scène Audit - droite de chauffage et CUSUM (Beggs 2002 ex. 4.4)
   :align: center
   :width: 211px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** scène livrée dont la description reste à rédiger.

**Nœuds employés** (2 nœuds, 0 liaisons) : Droite énergie-production, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - droite de chauffage et CUSUM (Beggs 2002 ex. 4.4)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** voir les valeurs affichées ci-dessous.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Gaz d'un immeuble de bureaux, 17 mois de référence, 27 de suivi
     - Droite énergie-production
     - Conformité du modèle = conforme ; Droite = E (kWh) = 7744,71 + 427,157 × DJ ; Pente (première variable) (énergie/unité) = 427.16
   * - Référence
     - Libelle
     - Texte = C. Beggs, Energy: Management, Supply and Conservation (2002), exemple 4.4 et tableau 4.9, p. 68-70. ; Publié : 7 744,7 + 427,16 × DJ ; CUSUM nul en décembre 1990, +78 783 kWh en août 1991 (période 25), ; −68 910 kWh en mars 1993. La montée de février à mai 1991 vient d'une horloge de chauffage mal réglée ; ; la descente à partir de février 1992, du double vitrage. Courbes : onglet Configuration du nœud.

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
