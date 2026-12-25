.. _scene_vapeur_purge_condensats_purgeurs_et_vannes_nues_bref_2009:

Vapeur - purge, condensats, purgeurs et vannes nues (BREF 2009)
===============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_vapeur_purge_condensats_purgeurs_et_vannes_nues_bref_2009.svg
   :alt: Scène Vapeur - purge, condensats, purgeurs et vannes nues (BREF 2009)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- BREF ENE (2009). Purge, p. 371 : 25 t/h, 25 bar effectifs, 8 -> 6 %. Publié : 2750 t/an d'eau, 2978,7 GJ/an. Condensats, p. 375 : 2268 kg/h de 10 à 2 bar effectifs. Publié : 233,6 kg/h de vapeur de détente. Purgeurs, p. 157 : 1,5 cm, 16 -> 1 atm, 6000 h. Publié : 1110 t/an. Vanne de 150 mm à 208 °C, p. 372. Publié : 1751 W et 69,024 GJ/an.

**Nœuds employés** (14 nœuds, 12 liaisons) : Sortie ×3, Capteur ×3, Afficheur multi-signaux ×2, Purge de chaudière : économie, Source_P_h, Retour de condensats : économie, Relevé de purgeurs, Vannes et brides nues, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Vapeur - purge, condensats, purgeurs et vannes nues (BREF 2009)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Purge 8 -> 6 %
     - Purge de chaudière : économie
     - Purge avant (kg/h) = 2000 ; Purge après (kg/h) = 1500 ; Eau économisée par an (t) = 2750
   * - Purge après
     - Sortie
     - Température (°C) = 226.1 °C ; Pression (bar) = 26.013 bar ; Débit (kg/h) = 1500.000 kg/h
   * - Vapeur de détente
     - Retour de condensats : économie
     - Part revaporisée = 0.10134 ; Vapeur de détente (kg/h) = 229.83 ; Chaleur rendue par an, avant (GJ) = 8453.3
   * - Vapeur basse pression
     - Sortie
     - Température (°C) = 133.7 °C ; Pression (bar) = 3.013 bar ; Débit (kg/h) = 229.834 kg/h
   * - Retour à la chaudière
     - Sortie
     - Température (°C) = 133.7 °C ; Pression (bar) = 3.013 bar ; Débit (kg/h) = 2038.166 kg/h
   * - Relevé de purgeurs
     - Relevé de purgeurs
     - Purgeurs relevés = 1 ; Purgeurs à réparer = 1 ; Purgeurs non testés = 0
   * - Vanne nue
     - Vannes et brides nues
     - Puissance économisée par pièce (W) = 1751 ; Puissance économisée (W) = 1751 ; Chaleur économisée par an (GJ) = 55.22
   * - Référence
     - Libelle
     - Texte = BREF ENE (2009). Purge, p. 371 : 25 t/h, 25 bar effectifs, 8 -> 6 %. Publié : 2750 t/an d'eau, 2978,7 GJ/an. ; Condensats, p. 375 : 2268 kg/h de 10 à 2 bar effectifs. Publié : 233,6 kg/h de vapeur de détente. ; Purgeurs, p. 157 : 1,5 cm, 16 -> 1 atm, 6000 h. Publié : 1110 t/an. ; Vanne de 150 mm à 208 °C, p. 372. Publié : 1751 W et 69,024 GJ/an.
   * - Sortie : Purge 8 -> 6 %
     - Capteur
     - 226.1 °C ; 26.01 bar
   * - Sortie : Vapeur de détente
     - Capteur
     - 133.7 °C ; 3.01 bar
   * - Sortie : Vapeur de détente
     - Capteur
     - 133.7 °C ; 3.01 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Chaleur perdue par an avant : 9766 GJ ; Chaleur perdue par an après, récupération déduite : 7324 GJ ; Combustible économisé par an : 2977 GJ ; Eau économisée par an : 2750 t ; Valeurs = 9766 ; 7324 ; 2977 ; 2750 ; Source = Purge de chaudière : économie
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Vanne nue, puissance économisée par pièce : 1751 W ; Vapeur basse pression, débit : 229.8 kg/h ; Vapeur de détente : 229.8 kg/h ; Relevé de purgeurs, vapeur perdue par an : 1109 t ; Vanne nue, combustible économisé par an : 69.0 GJ ; Valeurs = 1751 ; 229.8 ; 229.8 ; 1109 ; 69.0 ; Source = Vannes et brides nues, Sortie, Retour de condensats : économie, Relevé de purgeurs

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
   * - Purge 8 -> 6 %
     - Eau économisée par an (t)
     - 2 750
     - 2 750
   * - Purge 8 -> 6 %
     - Combustible économisé par an (GJ)
     - 2 979
     - 2 977
   * - Vapeur de détente
     - Vapeur de détente (kg/h)
     - 233,6
     - 229,8
   * - Vapeur basse pression
     - Débit (kg/h)
     - 233,6
     - 229,8
   * - Relevé de purgeurs
     - Vapeur perdue par an (t)
     - 1 110
     - 1 109
   * - Vanne nue
     - Puissance économisée par pièce (W)
     - 1 751
     - 1 751
   * - Vanne nue
     - Combustible économisé par an (GJ)
     - 69,02
     - 69,02

**7 grandeurs sur 7** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
