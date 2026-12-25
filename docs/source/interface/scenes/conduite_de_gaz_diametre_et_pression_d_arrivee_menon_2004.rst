.. _scene_conduite_de_gaz_diametre_et_pression_d_arrivee_menon_2004:

Conduite de gaz - diametre et pression d'arrivee (Menon 2004)
=============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_conduite_de_gaz_diametre_et_pression_d_arrivee_menon_2004.svg
   :alt: Scène Conduite de gaz - diametre et pression d'arrivee (Menon 2004)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- E. S. Menon, Piping Calculations Manual (2004), Example 7.22, p. 432 et 433 : 36 Mm3/j de gaz (densité 0,64), 150 km, 8000 -> 5000 kPa, 20 °C, E 0,95, Z 0,85. Publié : 878,78 mm (Panhandle A), 951,96 mm (Weymouth). Le débit de 325,8 kg/s est celui de la densité 0,64 ; elle remplace la masse molaire du méthane.

**Nœuds employés** (11 nœuds, 8 liaisons) : Source_P_h ×3, Diamètre d'une conduite de gaz ×2, Afficheur multi-signaux ×2, Conduite de gaz longue distance, Sortie, Libelle, Capteur.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Conduite de gaz - diametre et pression d'arrivee (Menon 2004)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Conduite, Panhandle A
     - Conduite de gaz longue distance
     - Pression d'entrée (Pa) = 8e+06 ; Pression de sortie (Pa) = 4.9997e+06 ; Débit massique (kg/s) = 325.8
   * - Arrivée
     - Sortie
     - Température (°C) = 19.9 °C ; Pression (bar) = 49.997 bar ; Débit (kg/h) = 1172880.000 kg/h
   * - Diamètre, Panhandle A
     - Diamètre d'une conduite de gaz
     - Diamètre intérieur calculé (m) = 0.8788 ; Débit volumique aux conditions de base (m3/s) = 416.68 ; Facteur Z moyen = 0.85
   * - Diamètre, Weymouth
     - Diamètre d'une conduite de gaz
     - Diamètre intérieur calculé (m) = 0.95198 ; Débit volumique aux conditions de base (m3/s) = 416.68 ; Facteur Z moyen = 0.85
   * - Référence
     - Libelle
     - Texte = E. S. Menon, Piping Calculations Manual (2004), Example 7.22, p. 432 et 433 : 36 Mm3/j de gaz (densité 0,64), ; 150 km, 8000 -> 5000 kPa, 20 °C, E 0,95, Z 0,85. Publié : 878,78 mm (Panhandle A), 951,96 mm (Weymouth). ; Le débit de 325,8 kg/s est celui de la densité 0,64 ; elle remplace la masse molaire du méthane.
   * - Sortie : Conduite, Panhandle A
     - Capteur
     - 19.9 °C ; 50.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Conduite, Panhandle A, débit volumique aux conditions de base : 416.7 m³/s ; Conduite, Panhandle A, vitesse à la sortie : 12.0 m/s ; Diamètre, Panhandle A, vitesse à la sortie (diamètre calculé) : 12.0 m/s ; Diamètre, Panhandle A, diamètre intérieur calculé : 0.879 m ; Valeurs = 416.7 ; 12.0 ; 12.0 ; 0.879 ; Source = Conduite de gaz longue distance, Diamètre d'une conduite de gaz
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Débit volumique aux conditions de base : 416.7 m³/s ; Vitesse à la sortie (diamètre calculé) : 10.2 m/s ; Diamètre intérieur calculé : 0.952 m ; Valeurs = 416.7 ; 10.2 ; 0.952 ; Source = Diamètre d'une conduite de gaz

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_utilites.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Conduite, Panhandle A
     - Pression de sortie (Pa)
     - 5 000 000
     - 4 999 658
   * - Diamètre, Panhandle A
     - Diamètre intérieur calculé (m)
     - 0,8788
     - 0,8788
   * - Diamètre, Weymouth
     - Diamètre intérieur calculé (m)
     - 0,9520
     - 0,9520

**3 grandeurs sur 3** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
