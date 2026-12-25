.. _scene_audit_synthese_de_huit_actions_donnees_algerie_da:

Audit - synthese de huit actions (donnees Algerie, DA)
======================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_synthese_de_huit_actions_donnees_algerie_da.svg
   :alt: Scène Audit - synthese de huit actions (donnees Algerie, DA)
   :align: center
   :width: 407px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Le tableau de huit actions d'un audit anonyme : retour de chacune, prix implicite de l'énergie et total du plan.

**Nœuds employés** (3 nœuds, 1 liaisons) : Synthèse des actions d'audit, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - synthese de huit actions (donnees Algerie, DA)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Le plan entier est remboursé en **15,5 mois**. Le nœud signale les prix implicites atypiques et compare le total à l'économie annoncée par l'audit. Voir :doc:`../../010-achat-energie/rentabilite_actions`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Huit actions d'un audit (Algérie)
     - Synthèse des actions d'audit
     - Retours par action (mois) = Gaz torchés 13,7 ; Gaz de stripping 8,3 ; Réglage des fours 3,2 ; Isolation 0,9 ; Rénovation des fours 8,8 ; Échangeurs 6,0 ; Turbines à gaz 13,4 ; Rejets thermiques 20,3 ; Énergie économisée, total (énergie/an) = 1.9564e+05 ; Gain total (monnaie/an) = 2.0891e+06
   * - Référence
     - Libelle
     - Texte = Audit algérien anonyme (formation, pas une publication) : tep/an, milliers de dinars (kDA) par an, kDA. ; Retours : 13,7 ; 8,3 ; 3,2 ; 0,9 ; 8,8 ; 6,0 ; 13,4 ; 20,3 mois. Prix implicite 10,70 kDA/tep partout sauf ; l'isolation (9,74) : énergie ou gain mal reporté. L'audit annonce 92 540 tep, le tableau en totalise ; 195 645, soit 68 % de la consommation du site : les deux ne bouclent pas.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Gain total (monnaie/an) : 2089133 ; Écart du total à l'économie annoncée : 111.4 % ; Part de la consommation du site : 67.9 % ; Retour du total : 15.5 mois ; Prix implicite médian : 10.7 ; Valeurs = 2089133 ; 111.4 ; 67.9 ; 15.5 ; 10.7 ; Source = Synthèse des actions d'audit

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
