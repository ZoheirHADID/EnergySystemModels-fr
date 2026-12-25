.. _scene_geothermie_binaire_au_butane_gicquel_2021_fig_16_26:

Geothermie binaire au butane (Gicquel 2021 fig. 16.26)
======================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_geothermie_binaire_au_butane_gicquel_2021_fig_16_26.svg
   :alt: Scène Geothermie binaire au butane (Gicquel 2021 fig. 16.26)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 16.26, p. 457 (modèle Thermoptim) : cycle géothermique binaire, 310 kg/s d'eau à 169 °C et 20 bar, 184 kg/s de butane à 33,7 et 1,8 bar. Publié : 18 890 kW utiles, butane à 146,83 °C, eau réinjectée à 96,83 °C. Un seul échangeur remplace les deux du schéma ; son pincement (150,8 - 144,83 = 5,97 K) et le rendement de la turbine (0,886) sont déduits. Le schéma compte 2,22 kJ/kg à la pompe, sous les 5,5 kJ/kg isentropiques (volume x écart de pression) : d'où 3 % de moins ici sur la puissance.

**Nœuds employés** (17 nœuds, 19 liaisons) : Capteur ×6, Source ×2, Sortie ×2, Bouclage (recyclage), Évapocondenseur, Échangeur DTLM, Pompe, Turbine, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Geothermie binaire au butane (Gicquel 2021 fig. 16.26)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Butane liquide
     - Bouclage (recyclage)
     - Résidu relatif (-) = 1.12e-08 ; Itérations = 1 ; Statut = convergé
   * - Générateur de butane
     - Évapocondenseur
     - Puissance (kW) = 94828.042 ; T° sortie chaud (°C) = 97.36 ; T° sortie froid (°C) = 146.84
   * - Condenseur à butane
     - Échangeur DTLM
     - Puissance (kW) = -76535.234 ; Conductance UA (W/K) = 15878354.88 ; DTLM (K) = 4.82
   * - Eau de refroidissement
     - Source
     - Temp. effective (°C) = 15.000 ; Pression effective (bar) = 1.000
   * - Eau réchauffée
     - Sortie
     - Température (°C) = 24.2 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 7180284.901 kg/h
   * - Pompe à butane
     - Pompe
     - Débit de fonctionnement (m³/h) = 1135.022 ; Puissance à l'arbre (kW) = 1002.786 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Turbine à butane
     - Turbine
     - Q_turb(kW) = 19295.594 ; Temp. isentrop. (°C) = 33.51
   * - Eau du puits
     - Source
     - Temp. effective (°C) = 169.000 ; Pression effective (bar) = 20.000
   * - Réinjection
     - Sortie
     - Température (°C) = 97.4 °C ; Pression (bar) = 20.000 bar ; Débit (kg/h) = 1116000.000 kg/h
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (2021), fig. ; 16.26, p. 457 (modèle Thermoptim) : cycle ; géothermique binaire, 310 kg/s d'eau à 169 ; °C et 20 bar, 184 kg/s de butane à 33,7 et ; 1,8 bar. Publié : 18 890 kW utiles, butane ; à 146,83 °C, eau réinjectée à 96,83 °C. Un ; seul échangeur remplace les deux du schéma ; ; son pincement (150,8 - 144,83 = 5,97 K) ; et le rendement de la turbine (0,886) sont ; déduits. Le schéma compte 2,22 kJ/kg à la ; pompe, sous les 5,5 kJ/kg isentropiques ; (volume x écart de pression) : d'où 3 % de ; moins ici sur la puissance.
   * - Sortie : Générateur de butane
     - Capteur
     - 97.4 °C ; 20.00 bar
   * - Sortie : Générateur de butane
     - Capteur
     - 146.8 °C ; 33.70 bar
   * - Sortie : Condenseur à butane
     - Capteur
     - 15.6 °C ; 1.80 bar
   * - Sortie : Condenseur à butane
     - Capteur
     - 24.2 °C ; 1.00 bar
   * - …
     - 
     - 3 autres nœuds non reproduits

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_gicquel_avances.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Générateur de butane, sortie 2
     - Température (°C)
     - 146,8
     - 146,8
   * - Générateur de butane, sortie 2
     - Enthalpie (kJ/kg)
     - 758,3
     - 757,5
   * - Générateur de butane, sortie 1
     - Température (°C)
     - 96,83
     - 97,36
   * - Générateur de butane, sortie 1
     - Puissance (kW)
     - 95 566
     - 94 828
   * - Turbine à butane
     - Température (°C)
     - 41,17
     - 40,98
   * - Turbine à butane
     - Enthalpie (kJ/kg)
     - 653,4
     - 652,6
   * - Condenseur à butane, sortie 1
     - Puissance (kW)
     - 76 676
     - 76 535
   * - Condenseur à butane, sortie 2
     - Débit (kg/s)
     - 2 000
     - 1 995
   * - Turbine à butane
     - Q_turb(kW)
     - 19 298
     - 19 296
   * - Puissance utile
     - Bilan de la scène
     - 18 890
     - 18 293

**10 grandeurs sur 10** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
