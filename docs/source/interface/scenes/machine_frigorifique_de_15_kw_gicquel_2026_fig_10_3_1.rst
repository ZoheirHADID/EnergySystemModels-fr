.. _scene_machine_frigorifique_de_15_kw_gicquel_2026_fig_10_3_1:

Machine frigorifique de 15 kW (Gicquel 2026 fig. 10.3.1)
========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_machine_frigorifique_de_15_kw_gicquel_2026_fig_10_3_1.svg
   :alt: Scène Machine frigorifique de 15 kW (Gicquel 2026 fig. 10.3.1)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Advanced Modeling of Thermodynamic Energy Components and Systems (2026), fig. 10.3.1, p. PDF 360 : machine frigorifique au R134a de 15 kW, 1,19 et 8,55 bar, eau à 30 % de propylène glycol de -10 à -12,72 °C, 4 kg/s d'air à 20 °C. Publié : 15 kW de froid, 6 kW, COP 2,673, 0,102 kg/s de R134a. Le ventilateur (0,56 kW, d'après les 0,14 K pris par l'air) est compté dans les 6 kW. Les échangeurs calculent le débit de R134a et celui d'air. Rendement du compresseur (0,8225) déduit. Le calcul hors charge nominale (surfaces d'échange imposées, fig. 6.3.1) n'est donné qu'en graphes.

**Nœuds employés** (19 nœuds, 21 liaisons) : Capteur ×7, Échangeur DTLM ×2, Compresseur ×2, Source ×2, Sortie ×2, Bouclage (recyclage), Détendeur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Machine frigorifique de 15 kW (Gicquel 2026 fig. 10.3.1)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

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
     - Résidu relatif (-) = 1.06e-07 ; Itérations = 3 ; Statut = convergé
   * - Condenseur
     - Échangeur DTLM
     - Puissance (kW) = -20.585 ; Conductance UA (W/K) = 1276.70 ; DTLM (K) = 16.12
   * - Évaporateur
     - Échangeur DTLM
     - Puissance (kW) = -15.386 ; Conductance UA (W/K) = 1781.15 ; DTLM (K) = 8.64
   * - Détendeur
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -22.50
   * - Compresseur
     - Compresseur
     - Q_comp(kW) = 5.199 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 56.13
   * - Ventilateur
     - Compresseur
     - Q_comp(kW) = 0.559 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 20.14
   * - Eau glycolée, retour
     - Source
     - Temp. effective (°C) = -10.000 ; Pression effective (bar) = 2.000
   * - Eau glycolée, départ
     - Sortie
     - Température (°C) = -12.7 °C ; Pression (bar) = 2.000 bar ; Débit (kg/h) = 5400.000 kg/h
   * - Air extérieur
     - Source
     - Temp. effective (°C) = 20.000 ; Pression effective (bar) = 1.000
   * - Air réchauffé
     - Sortie
     - Température (°C) = 25.3 °C ; Pression (bar) = 1.001 bar ; Débit (kg/h) = 14326.439 kg/h
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Advanced Modeling of ; Thermodynamic Energy Components and ; Systems (2026), fig. 10.3.1, p. PDF 360 : ; machine frigorifique au R134a de 15 kW, ; 1,19 et 8,55 bar, eau à 30 % de propylène ; glycol de -10 à -12,72 °C, 4 kg/s d'air à ; 20 °C. Publié : 15 kW de froid, 6 kW, COP ; 2,673, 0,102 kg/s de R134a. Le ventilateur ; (0,56 kW, d'après les 0,14 K pris par ; l'air) est compté dans les 6 kW. Les ; échangeurs calculent le débit de R134a et ; celui d'air. Rendement du compresseur ; (0,8225) déduit. Le calcul hors charge ; nominale (surfaces d'échange imposées, ; fig. 6.3.1) n'est donné qu'en graphes.
   * - Sortie : Condenseur
     - Capteur
     - 27.2 °C ; 8.55 bar
   * - Sortie : Condenseur
     - Capteur
     - 25.3 °C ; 1.00 bar
   * - Sortie : Évaporateur
     - Capteur
     - -12.7 °C ; 2.00 bar
   * - …
     - 
     - 5 autres nœuds non reproduits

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
   * - Compresseur
     - Température (°C)
     - 55,75
     - 56,13
   * - Détendeur
     - Titre
     - 0,3126
     - 0,3135
   * - Évaporateur, sortie 2
     - Débit (kg/s)
     - 0,1020
     - 0,1017
   * - Condenseur, sortie 2
     - Débit (kg/s)
     - 4,000
     - 3,980
   * - Ventilateur
     - Température (°C)
     - 20,14
     - 20,14
   * - Évaporateur, sortie 1
     - Puissance (kW)
     - 15,00
     - 15,39
   * - Puissance utile
     - Bilan de la scène
     - 15,43
     - 15,39
   * - Puissance reçue
     - Bilan de la scène
     - 5,770
     - 5,758
   * - Rendement
     - Bilan de la scène
     - 2,673
     - 2,672

**9 grandeurs sur 9** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
