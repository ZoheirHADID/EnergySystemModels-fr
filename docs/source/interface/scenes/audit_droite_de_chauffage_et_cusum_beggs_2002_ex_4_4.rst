.. _scene_audit_droite_de_chauffage_et_cusum_beggs_2002_ex_4_4:

Audit - droite de chauffage et CUSUM (Beggs 2002 ex. 4.4)
=========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_droite_de_chauffage_et_cusum_beggs_2002_ex_4_4.svg
   :alt: Scène Audit - droite de chauffage et CUSUM (Beggs 2002 ex. 4.4)
   :align: center
   :width: 428px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Le gaz d'un immeuble de bureaux sur 44 mois, expliqué par les degrés-jours (Beggs 2002, exemple 4.4) : 17 mois de référence, puis 27 mois de suivi.

**Nœuds employés** (3 nœuds, 1 liaisons) : Droite énergie-production, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - droite de chauffage et CUSUM (Beggs 2002 ex. 4.4)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** La pente vaut **427,16 kWh par degré-jour** (publié : 427,16) et le CUSUM finit à -68 910 kWh (publié : −68 910) : l'immeuble consomme moins qu'avant. Voir :doc:`../../007-ipmvp/droite_energie_production`.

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
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Économie de la période de suivi (énergie) : 68910 ; Précision de l'économie (±) (énergie) : 23315 ; CUSUM maximal (énergie) : 78783 ; CUSUM final (réel − modèle) (énergie) : -68910 ; Constante de la droite (énergie) : 7745 ; Pente : 427.2 ; Valeurs = 68910 ; 23315 ; 78783 ; -68910 ; 7745 ; 427.2 ; Source = Droite énergie-production

Validation
----------

**Exemples publiés rejoués : Beggs 2002, exemple 4.4 et tableau 4.9, p. 68-70.** Les valeurs publiées et celles de la scène sont
données dans *Ce qu'on observe* ; tous les cas et leurs écarts sont dans
:doc:`../../007-ipmvp/droite_energie_production`. Vérifié à chaque exécution de la suite de la bibliothèque par
``test/PyqtSimulator/test_scenes_audit_energetique.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
