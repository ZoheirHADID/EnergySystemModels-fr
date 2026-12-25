.. _scene_groupe_froid_raccorde_eau_glacee_et_condenseur_a_eau:

Groupe froid raccorde - eau glacee et condenseur a eau
======================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_groupe_froid_raccorde_eau_glacee_et_condenseur_a_eau.svg
   :alt: Scène Groupe froid raccorde - eau glacee et condenseur a eau
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Un groupe froid au R134a raccordé à ses deux circuits d'eau : 5 kg/s d'eau glacée à refroidir de 12 à 7 °C, et 8 kg/s d'eau de condenseur qui arrive à 30 °C.

**Nœuds employés** (8 nœuds, 7 liaisons) : Source ×2, Sortie ×2, Capteur ×2, Groupe froid raccordé (eau / air), Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Groupe froid raccorde - eau glacee et condenseur a eau**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Le groupe produit **104,9 kW** de froid pour 19,8 kW au compresseur (EER 5,29) et rejette 124,7 kW, la somme des deux. L'eau de condenseur sort à 33,7 °C. Les températures du cycle suivent : évaporation à 4,0 °C (départ moins 3 K), condensation à 37,7 °C (sortie plus 4 K). **À essayer.** Passez le débit d'eau de condenseur de 8 à 5 kg/s : elle sort à 36,1 °C et l'EER tombe à 4,88. **Piège.** La puissance est celle qu'il faut pour tenir 7 °C : la scène ne connaît pas la taille de votre machine.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Retour eau glacee
     - Source
     - Temp. effective (°C) = 12.000 ; Pression effective (bar) = 2.000
   * - Eau de condenseur
     - Source
     - Temp. effective (°C) = 30.000 ; Pression effective (bar) = 2.000
   * - Groupe froid raccorde
     - Groupe froid raccordé (eau / air)
     - Côtés froid / chaud = eau / eau ; Froid produit (kW) = 104.89 ; Puissance compresseur (kW) = 19.81
   * - Depart eau glacee
     - Sortie
     - Température (°C) = 7.0 °C ; Pression (bar) = 2.000 bar ; Débit (kg/h) = 18000.000 kg/h
   * - Retour vers tour
     - Sortie
     - Température (°C) = 33.7 °C ; Pression (bar) = 2.000 bar ; Débit (kg/h) = 28800.000 kg/h
   * - Sortie : Groupe froid raccorde
     - Capteur
     - 7.0 °C ; 2.00 bar
   * - Sortie : Groupe froid raccorde
     - Capteur
     - 33.7 °C ; 2.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - EER : 5.29 ; Chaleur rejetée : 124.7 kW ; Froid produit : 104.9 kW ; Puissance compresseur : 19.8 kW ; Valeurs = 5.29 ; 124.7 ; 104.9 ; 19.8 ; Source = Groupe froid raccordé (eau / air)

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
