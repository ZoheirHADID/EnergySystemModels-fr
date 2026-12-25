.. _scene_tuyauterie_frigorifique_aspiration_et_liquide_mcquay_ag_31_011:

Tuyauterie frigorifique - aspiration et liquide (McQuay AG 31-011)
==================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_tuyauterie_frigorifique_aspiration_et_liquide_mcquay_ag_31_011.svg
   :alt: Scène Tuyauterie frigorifique - aspiration et liquide (McQuay AG 31-011)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- McQuay, Application Guide AG 31-011. Aspiration R-134a, 50 tons, 40 °F, p. 25 à 28 : 3-1/8 in sur 64 ft. Publié : 1,2 °F (0,67 K) et 1,16 psi (8,0 kPa). Liquide R-410A, 60 tons, 1-3/8 in, 113,6 ft et 20 ft de montée, p. 20 et 21. Publié : 11,83 psi (81,6 kPa) et 2,2 °F (1,2 K) de sous-refroidissement nécessaire ; le liquide arrive ici sous-refroidi de 5 °F : pas de revaporisation.

**Nœuds employés** (15 nœuds, 12 liaisons) : Source_P_h ×3, Sortie ×3, Capteur ×3, Tuyauterie frigorifique ×2, Afficheur multi-signaux ×2, Diamètre d'une tuyauterie frigorifique, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Tuyauterie frigorifique - aspiration et liquide (McQuay AG 31-011)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Aspiration 3-1/8 in
     - Tuyauterie frigorifique
     - Chute de température de saturation (frottement) (K) = 0.64166 ; Chute de température de saturation (totale) (K) = 0.64166 ; Perte par frottement (Pa) = 7619.9
   * - Compresseur (1)
     - Sortie
     - Température (°C) = 9.8 °C ; Pression (bar) = 3.353 bar ; Débit (kg/h) = 4642.920 kg/h
   * - Choix du tube
     - Diamètre d'une tuyauterie frigorifique
     - Tube retenu, diamètre extérieur (in) = 3-1/8 ; Diamètre intérieur (m) = 0.074803 ; Chute de température de saturation (frottement) (K) = 0.64166
   * - Compresseur (2)
     - Sortie
     - Température (°C) = 9.8 °C ; Pression (bar) = 3.353 bar ; Débit (kg/h) = 4642.920 kg/h
   * - Ligne liquide 1-3/8 in
     - Tuyauterie frigorifique
     - Chute de température de saturation (frottement) (K) = 0.38594 ; Chute de température de saturation (totale) (K) = 1.2102 ; Perte par frottement (Pa) = 26593
   * - Détendeur
     - Sortie
     - Température (°C) = 46.0 °C ; Pression (bar) = 29.107 bar ; Débit (kg/h) = 5462.460 kg/h
   * - Référence
     - Libelle
     - Texte = McQuay, Application Guide AG 31-011. Aspiration R-134a, 50 tons, 40 °F, p. 25 à 28 : 3-1/8 in sur 64 ft. ; Publié : 1,2 °F (0,67 K) et 1,16 psi (8,0 kPa). Liquide R-410A, 60 tons, 1-3/8 in, 113,6 ft et 20 ft de montée, ; p. 20 et 21. Publié : 11,83 psi (81,6 kPa) et 2,2 °F (1,2 K) de sous-refroidissement nécessaire ; ; le liquide arrive ici sous-refroidi de 5 °F : pas de revaporisation.
   * - Sortie : Aspiration 3-1/8 in
     - Capteur
     - 9.8 °C ; 3.35 bar
   * - Sortie : Choix du tube
     - Capteur
     - 9.8 °C ; 3.35 bar
   * - Sortie : Ligne liquide 1-3/8 in
     - Capteur
     - 46.0 °C ; 29.11 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Gradient de frottement : 390.6 Pa/m ; Vitesse à l'entrée : 18.0 m/s ; Perte de charge totale : 7620 Pa ; Valeurs = 390.6 ; 18.0 ; 7620 ; Source = Tuyauterie frigorifique
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Ligne liquide 1-3/8 in, gradient de frottement : 768.0 Pa/m ; Choix du tube, gradient de frottement : 390.6 Pa/m ; Choix du tube, vitesse : 18.0 m/s ; Choix du tube, diamètre intérieur : 0.075 m ; Ligne liquide 1-3/8 in, perte de charge totale : 82775 Pa ; Ligne liquide 1-3/8 in, sous-refroidissement nécessaire (liquide) : 1.21 K ; Valeurs = 768.0 ; 390.6 ; 18.0 ; 0.075 ; 82775 ; 1.21 ; Source = Tuyauterie frigorifique, Diamètre d'une tuyauterie frigorifique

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
   * - Aspiration 3-1/8 in
     - Chute de température de saturation (frottement) (K)
     - 0,6667
     - 0,6417
   * - Aspiration 3-1/8 in
     - Perte par frottement (Pa)
     - 7 998
     - 7 620
   * - Choix du tube
     - Diamètre intérieur (m)
     - 0,0748
     - 0,0748
   * - Ligne liquide 1-3/8 in
     - Perte de charge totale (Pa)
     - 81 565
     - 82 775
   * - Ligne liquide 1-3/8 in
     - Sous-refroidissement nécessaire (liquide) (K)
     - 1,222
     - 1,210

**5 grandeurs sur 5** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
