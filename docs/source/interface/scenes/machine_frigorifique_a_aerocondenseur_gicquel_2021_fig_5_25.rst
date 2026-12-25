.. _scene_machine_frigorifique_a_aerocondenseur_gicquel_2021_fig_5_25:

Machine frigorifique a aerocondenseur (Gicquel 2021 fig. 5.25)
==============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_machine_frigorifique_a_aerocondenseur_gicquel_2021_fig_5_25.svg
   :alt: Scène Machine frigorifique a aerocondenseur (Gicquel 2021 fig. 5.25)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 5.25, p. PDF 184 (modèle Thermoptim) : machine frigorifique au R134a à aérocondenseur, 1,6 kg/s, 1,5 et 13,3 bar, air à 25 °C. Publié : 200 kW de froid, 93 kW, COP 2,153, 30 kg/s d'air à 34,74 °C. Un seul échangeur remplace le désurchauffeur et le condenseur (43 + 250 kW) ; il calcule le débit d'air. Surchauffe (5 K) et sous-refroidissement (3 K) lus sur le schéma, rendement 0,8.

**Nœuds employés** (14 nœuds, 15 liaisons) : Capteur ×5, Bouclage (recyclage), Échangeur DTLM, Détendeur, Evaporateur, Compresseur, Source, Sortie, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Machine frigorifique a aerocondenseur (Gicquel 2021 fig. 5.25)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Réfrigérant liquide
     - Bouclage (recyclage)
     - Résidu relatif (-) = 1.55e-08 ; Itérations = 1 ; Statut = convergé
   * - Condenseur
     - Échangeur DTLM
     - Puissance (kW) = -293.600 ; Conductance UA (W/K) = 9769.69 ; DTLM (K) = 30.05
   * - Détendeur
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -17.13
   * - Évaporateur
     - Evaporateur
     - Q_evap (kW) = 199.871 ; Tevap(°C) = -17.13
   * - Compresseur
     - Compresseur
     - Q_comp(kW) = 93.728 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 74.06
   * - Air extérieur
     - Source
     - Temp. effective (°C) = 25.000 ; Pression effective (bar) = 1.010
   * - Air réchauffé
     - Sortie
     - Température (°C) = 34.7 °C ; Pression (bar) = 1.010 bar ; Débit (kg/h) = 107818.073 kg/h
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (2021), fig. ; 5.25, p. PDF 184 (modèle Thermoptim) : ; machine frigorifique au R134a à ; aérocondenseur, 1,6 kg/s, 1,5 et 13,3 bar, ; air à 25 °C. Publié : 200 kW de froid, 93 ; kW, COP 2,153, 30 kg/s d'air à 34,74 °C. ; Un seul échangeur remplace le ; désurchauffeur et le condenseur (43 + 250 ; kW) ; il calcule le débit d'air. ; Surchauffe (5 K) et sous-refroidissement ; (3 K) lus sur le schéma, rendement 0,8.
   * - Sortie : Condenseur
     - Capteur
     - 47.4 °C ; 13.30 bar
   * - Sortie : Condenseur
     - Capteur
     - 34.7 °C ; 1.01 bar
   * - Sortie : Détendeur
     - Capteur
     - -17.1 °C ; 1.50 bar
   * - Sortie : Évaporateur
     - Capteur
     - -12.1 °C ; 1.50 bar
   * - Sortie : Compresseur
     - Capteur
     - 74.1 °C ; 13.30 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - COP : 2.13 ; Compresseur : 93.7 kW ; Évaporateur : 199.9 kW ; Condenseur, puissance : -293.6 kW ; Condenseur, conductance UA : 9770 W/K ; Condenseur, DTLM : 30.1 K ; Valeurs = 2.13 ; 93.7 ; 199.9 ; -293.6 ; 9770 ; 30.1 ; Source = Compresseur, Evaporateur, Échangeur DTLM

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_gicquel_procedes.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Évaporateur
     - Enthalpie (kJ/kg)
     - 392,6
     - 392,4
   * - Compresseur
     - Température (°C)
     - 73,36
     - 74,06
   * - Compresseur
     - Enthalpie (kJ/kg)
     - 450,7
     - 451,0
   * - Condenseur, sortie 1
     - Enthalpie (kJ/kg)
     - 267,5
     - 267,5
   * - Détendeur
     - Titre
     - 0,4275
     - 0,4274
   * - Condenseur, sortie 2
     - Débit (kg/s)
     - 30,00
     - 29,95
   * - Puissance utile
     - Bilan de la scène
     - 200,0
     - 199,9
   * - Puissance reçue
     - Bilan de la scène
     - 93,00
     - 93,73
   * - Rendement
     - Bilan de la scène
     - 2,153
     - 2,132

**9 grandeurs sur 9** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
