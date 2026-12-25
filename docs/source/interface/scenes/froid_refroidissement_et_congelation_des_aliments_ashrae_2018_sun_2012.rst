.. _scene_froid_refroidissement_et_congelation_des_aliments_ashrae_2018_sun_2012:

Froid - refroidissement et congelation des aliments (ASHRAE 2018, Sun 2012)
===========================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_froid_refroidissement_et_congelation_des_aliments_ashrae_2018_sun_2012.svg
   :alt: Scène Froid - refroidissement et congelation des aliments (ASHRAE 2018, Sun 2012)
   :align: center
   :width: 694px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- ASHRAE Handbook, Refrigeration (2018), ch. 20 : exemple 1, p. 20.5, jambon refroidi en 12 228 s ; exemple 3, p. 20.13, bœuf congelé en 5 250 s ; exemple 4, p. 20.14, fût de jus en 61 600 s. D.-W. Sun, Handbook of Frozen Food (2012), exemple 6.5, p. 140 : tranche de 8 mm en 464 s (Pham). P. G. Smith, Food Process Engineering (2011), exemple 11.4, p. 289 : steaks de 20 mm en 959 s, 23,7 kW à évacuer ; l'air du tunnel se réchauffe.

**Nœuds employés** (11 nœuds, 8 liaisons) : Congélation d'un aliment (durée) ×4, Afficheur multi-signaux ×2, Refroidissement d'un aliment (durée), Source, Sortie, Libelle, Capteur.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Froid - refroidissement et congelation des aliments (ASHRAE 2018, Sun 2012)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Jambon, 70 à 10 °C
     - Refroidissement d'un aliment (durée)
     - Durée de refroidissement (s) = 12189 ; Nombre de Biot = 6.4591 ; Écart restant visé = 0.15493
   * - Bœuf en brique
     - Congélation d'un aliment (durée)
     - Durée de congélation (s) = 5239 ; Nombre de Biot h D/k = 0.96386 ; Nombre de Stefan = 0.28965
   * - Fût de jus d'orange
     - Congélation d'un aliment (durée)
     - Durée de congélation (s) = 61794 ; Durée de la plaque de même épaisseur (s) = 1.355e+05 ; Dimension équivalente E = 2.1927
   * - Viande en tranches de 8 mm
     - Congélation d'un aliment (durée)
     - Durée de congélation (s) = 464.19 ; Durée de la plaque de même épaisseur (s) = 464.19 ; Dimension équivalente E = 1
   * - Air du tunnel, -32 °C
     - Source
     - Temp. effective (°C) = -32.000 ; Pression effective (bar) = 1.013
   * - Steaks hachés, 5 t en 16 h
     - Congélation d'un aliment (durée)
     - Durée de congélation (s) = 958.99 ; Nombre de Biot h D/k = 3.6364 ; Facteur P = 0.5
   * - Air rendu à l'évaporateur
     - Sortie
     - Température (°C) = -27.3 °C ; Pression (bar) = 1.013 bar ; Débit (kg/h) = 18000.000 kg/h
   * - Référence
     - Libelle
     - Texte = ASHRAE Handbook, Refrigeration (2018), ch. 20 : exemple 1, p. 20.5, jambon refroidi en 12 228 s ; exemple 3, ; p. 20.13, bœuf congelé en 5 250 s ; exemple 4, p. 20.14, fût de jus en 61 600 s. D.-W. Sun, Handbook of Frozen ; Food (2012), exemple 6.5, p. 140 : tranche de 8 mm en 464 s (Pham). P. G. Smith, Food Process Engineering ; (2011), exemple 11.4, p. 289 : steaks de 20 mm en 959 s, 23,7 kW à évacuer ; l'air du tunnel se réchauffe.
   * - Sortie : Steaks hachés, 5 t en 16 h
     - Capteur
     - -27.3 °C ; 1.01 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Durée d'une division par dix de l'écart : 18290 s ; Durée de refroidissement : 12189 s ; Dimension équivalente E : 1.45 ; Facteur de retard j : 0.719 ; Écart restant visé : 0.155 ; Valeurs = 18290 ; 12189 ; 1.45 ; 0.719 ; 0.155 ; Source = Refroidissement d'un aliment (durée)
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Steaks hachés, 5 t en 16 h, puissance à évacuer : 23.7 kW ; Fût de jus d'orange, durée de congélation : 61794 s ; Bœuf en brique, durée de congélation : 5239 s ; Steaks hachés, 5 t en 16 h, durée de congélation : 959.0 s ; Viande en tranches de 8 mm, durée de congélation : 464.2 s ; Valeurs = 23.7 ; 61794 ; 5239 ; 959.0 ; 464.2 ; Source = Congélation d'un aliment (durée), Congélation d'un aliment (durée), Congélation d'un aliment (durée), Congélation d'un aliment (durée)

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_froid_sechage_adsorption.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Jambon, 70 à 10 °C
     - Durée de refroidissement (s)
     - 12 228
     - 12 189
   * - Bœuf en brique
     - Durée de congélation (s)
     - 5 250
     - 5 239
   * - Fût de jus d'orange
     - Durée de congélation (s)
     - 61 600
     - 61 794
   * - Viande en tranches de 8 mm
     - Durée de congélation (s)
     - 464,0
     - 464,2
   * - Steaks hachés, 5 t en 16 h
     - Durée de congélation (s)
     - 959,0
     - 959,0
   * - Steaks hachés, 5 t en 16 h
     - Puissance à évacuer (W)
     - 23 700
     - 23 741

**6 grandeurs sur 6** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
