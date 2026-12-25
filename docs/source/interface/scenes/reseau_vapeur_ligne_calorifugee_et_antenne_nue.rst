.. _scene_reseau_vapeur_ligne_calorifugee_et_antenne_nue:

Reseau vapeur - ligne calorifugee et antenne nue
================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_reseau_vapeur_ligne_calorifugee_et_antenne_nue.svg
   :alt: Scène Reseau vapeur - ligne calorifugee et antenne nue
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 1 800 kg/h de vapeur à 10 bar absolus et 185 °C parcourent 200 m de ligne DN 80 calorifugée (50 mm), puis 30 m d'antenne DN 80 sans isolant, dans une ambiance à 10 °C. Chaque ligne a son purgeur.

**Nœuds employés** (7 nœuds, 7 liaisons) : Sortie ×3, Ligne vapeur ×2, Source, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Reseau vapeur - ligne calorifugee et antenne nue**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Les 30 m nus perdent **25,7 kW**, les 200 m calorifugés 10,7 kW : par mètre, 856 W contre 53, soit 16 fois plus. Les purgeurs évacuent 5,1 et 45,4 kg/h de condensat. La surface nue est à 177 °C : il y a risque de brûlure. **À essayer.** Donnez 50 mm d'isolant à l'antenne : sa perte tombe à 1,6 kW.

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
     - Déperdition (kW) = 10.673 ; Déperdition linéique (W/m) = 53.4 ; Condensat (kg/h) = 5.12
   * - Antenne nue
     - Ligne vapeur
     - Déperdition (kW) = 25.678 ; Déperdition linéique (W/m) = 855.9 ; Condensat (kg/h) = 45.41
   * - Utilisateur vapeur
     - Sortie
     - Température (°C) = 177.3 °C ; Pression (bar) = 9.412 bar ; Débit (kg/h) = 1749.470 kg/h
   * - Purgeur ligne principale
     - Sortie
     - Température (°C) = 177.6 °C ; Pression (bar) = 9.491 bar ; Débit (kg/h) = 5.123 kg/h
   * - Purgeur antenne
     - Sortie
     - Température (°C) = 177.3 °C ; Pression (bar) = 9.412 bar ; Débit (kg/h) = 45.408 kg/h
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Antenne nue, déperdition : 25.7 kW ; Ligne principale calorifugee, déperdition : 10.7 kW ; Antenne nue, condensat : 45.4 kg/h ; Ligne principale calorifugee, condensat : 5.12 kg/h ; Antenne nue, déperdition linéique : 855.9 W/m ; Valeurs = 25.7 ; 10.7 ; 45.4 ; 5.12 ; 855.9 ; Source = Ligne vapeur, Ligne vapeur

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
