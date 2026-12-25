.. _scene_reseau_enterre_aller_et_retour_caniveau_ashrae_2024_et_2013:

Reseau enterre - aller et retour, caniveau (ASHRAE 2024 et 2013)
================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_reseau_enterre_aller_et_retour_caniveau_ashrae_2024_et_2013.svg
   :alt: Scène Reseau enterre - aller et retour, caniveau (ASHRAE 2024 et 2013)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Trois réseaux enterrés : aller et retour de chaleur à 120 et 65 °C, aller et retour d'eau glacée à 4,4 et 12,8 °C, et deux conduites à 160 et 100 °C dans un caniveau. L'aller et le retour circulent à contre-courant.

**Nœuds employés** (18 nœuds, 15 liaisons) : Source_P_h ×4, Sortie ×4, Capteur ×4, Conduites enterrées : aller et retour ×2, Afficheur multi-signaux ×2, Conduites en caniveau ou en fourreau, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Reseau enterre - aller et retour, caniveau (ASHRAE 2024 et 2013)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** L'aller à 120 °C perd **25,7 W/m** et le retour à 65 °C 11,6 W/m (publié : 25,7 et 11,5). L'eau glacée gagne 6,6 et 4,6 W/m (publié : 6,6 et 4,6). Les deux conduites en caniveau perdent **79,2 W/m** (publié : 79,3), dans un air à 27,4 °C. Voir :doc:`../../001-heat_transfer/conduite_enterree`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Réseau de chaleur 120 / 65 °C
     - Conduites enterrées : aller et retour
     - Perte linéique 1 aux températures d'entrée (W/m) = 25.704 ; Perte linéique 2 aux températures d'entrée (W/m) = 11.575 ; Perte linéique des deux conduites (W/m) = 37.279
   * - Aller, arrivée (chaleur)
     - Sortie
     - Température (°C) = 118.8 °C ; Pression (bar) = 6.000 bar ; Débit (kg/h) = 18000.000 kg/h
   * - Retour, arrivée (chaleur)
     - Sortie
     - Température (°C) = 64.5 °C ; Pression (bar) = 6.000 bar ; Débit (kg/h) = 18000.000 kg/h
   * - Réseau d'eau glacée 40 / 55 °F, 1000 ft
     - Conduites enterrées : aller et retour
     - Perte linéique 1 aux températures d'entrée (W/m) = -6.6093 ; Perte linéique 2 aux températures d'entrée (W/m) = -4.6417 ; Perte linéique des deux conduites (W/m) = -11.251
   * - Aller, arrivée (eau glacée)
     - Sortie
     - Température (°C) = 4.6 °C ; Pression (bar) = 6.000 bar ; Débit (kg/h) = 9071.847 kg/h
   * - Retour, arrivée (eau glacée)
     - Sortie
     - Température (°C) = 12.9 °C ; Pression (bar) = 6.000 bar ; Débit (kg/h) = 9071.847 kg/h
   * - Caniveau 1 x 0,7 m, 160 / 100 °C
     - Conduites en caniveau ou en fourreau
     - Perte linéique 1 aux températures d'entrée (W/m) = 50.544 ; Perte linéique 2 aux températures d'entrée (W/m) = 28.669 ; Perte linéique totale (W/m) = 79.213
   * - Référence
     - Libelle
     - Texte = ASHRAE HVAC Systems and Equipment 2024 (SI), ch. 12 : exemple 9 p. 12.23, 25,7 et 11,5 W/m ; ; exemple 10 p. 12.24 (caniveau, températures saisies), 79,3 W/m. Débit de 5 kg/s et longueur de 1000 m : choisis, ; non publiés, sans effet sur les pertes linéiques aux températures d'entrée. ; ASHRAE District Cooling Guide 2013, exemple 4.7 p. 4.39 à 4.41 : -6,9 et -4,8 Btu/(h.ft), l'aller se ; réchauffe de 0,35 °F sur 1000 ft (0,34 ici : la source garde le flux d'entrée sur toute la longueur).
   * - Sortie : Réseau de chaleur 120 / 65 °C
     - Capteur
     - 118.8 °C ; 6.00 bar
   * - Sortie : Réseau de chaleur 120 / 65 °C
     - Capteur
     - 64.5 °C ; 6.00 bar
   * - Sortie : Réseau d'eau glacée 40 / 55 °F, 1000 ft
     - Capteur
     - 4.6 °C ; 6.00 bar
   * - Sortie : Réseau d'eau glacée 40 / 55 °F, 1000 ft
     - Capteur
     - 12.9 °C ; 6.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Perte 1 sur la longueur : 25.6 kW ; Perte 2 sur la longueur : 11.5 kW ; Perte linéique des deux conduites : 37.3 W/m ; Perte linéique 1 aux températures d'entrée : 25.7 W/m ; Perte linéique 2 aux températures d'entrée : 11.6 W/m ; Valeurs = 25.6 ; 11.5 ; 37.3 ; 25.7 ; 11.6 ; Source = Conduites enterrées : aller et retour
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Réseau d'eau glacée 40 / 55 °F, 1000 ft, perte 1 sur la longueur : -2008 W ; Réseau d'eau glacée 40 / 55 °F, 1000 ft, perte 2 sur la longueur : -1410 W ; Caniveau 1 x 0,7 m, 160 / 100 °C, perte 1 sur la longueur : 50.5 W ; Caniveau 1 x 0,7 m, 160 / 100 °C, perte linéique totale : 79.2 W/m ; Réseau d'eau glacée 40 / 55 °F, 1000 ft, perte linéique 1 aux températures d'entrée : -6.61 W/m ; Réseau d'eau glacée 40 / 55 °F, 1000 ft, perte linéique 2 aux températures d'entrée : -4.64 W/m ; Valeurs = -2008 ; -1410 ; 50.5 ; 79.2 ; -6.61 ; -4.64 ; Source = Conduites enterrées : aller et retour, Conduites en caniveau ou en fourreau

Validation
----------

**Exemples publiés rejoués : ASHRAE 2024, ch. 12, exemples 9 et 10 ; ASHRAE 2013, exemple 4.7.** Les valeurs publiées et celles de la scène sont
données dans *Ce qu'on observe* ; tous les cas et leurs écarts sont dans
:doc:`../../001-heat_transfer/conduite_enterree`. Vérifié à chaque exécution de la suite de la bibliothèque par
``test/PyqtSimulator/test_scenes_conduites_enterrees.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
