.. _scene_reseau_vapeur_ligne_calorifugee_et_antenne_nue:

Reseau vapeur - ligne calorifugee et antenne nue
================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_reseau_vapeur_ligne_calorifugee_et_antenne_nue.svg
   :alt: Scène Reseau vapeur - ligne calorifugee et antenne nue
   :align: center
   :width: 644px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** scène livrée dont la description reste à rédiger.

**Nœuds employés** (6 nœuds, 5 liaisons) : Sortie ×3, Ligne vapeur ×2, Source.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Reseau vapeur - ligne calorifugee et antenne nue**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** voir les valeurs affichées ci-dessous.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Chaufferie (vapeur 10 bar)
     - Source
     - Temp. effective (°C) = 185.000 ; Pression effective (bar) = 10.000
   * - Ligne principale calorifugee
     - Ligne vapeur
     - Déperdition (kW) = 10.671 ; Déperdition linéique (W/m) = 53.4 ; Condensat (kg/h) = 5.12
   * - Antenne nue
     - Ligne vapeur
     - Déperdition (kW) = 23.995 ; Déperdition linéique (W/m) = 799.8 ; Condensat (kg/h) = 42.41
   * - Utilisateur vapeur
     - Sortie
     - Température (°C) = 177.3 °C ; Pression (bar) = 9.412 bar ; Débit (kg/h) = 1752.467 kg/h
   * - Purgeur ligne principale
     - Sortie
     - Température (°C) = 177.6 °C ; Pression (bar) = 9.491 bar ; Débit (kg/h) = 5.119 kg/h
   * - Purgeur antenne
     - Sortie
     - Température (°C) = 177.3 °C ; Pression (bar) = 9.412 bar ; Débit (kg/h) = 42.414 kg/h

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
