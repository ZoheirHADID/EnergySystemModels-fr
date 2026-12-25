.. _scene_geothermie_combinee_vapeur_et_butane_gicquel_2021_fig_16_28:

Geothermie combinee vapeur et butane (Gicquel 2021 fig. 16.28)
==============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_geothermie_combinee_vapeur_et_butane_gicquel_2021_fig_16_28.svg
   :alt: Scène Geothermie combinee vapeur et butane (Gicquel 2021 fig. 16.28)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 16.28, p. 459 (modèle Thermoptim) : double flash dont la vapeur, détendue à 0,9 bar, vaporise 939 kg/s de butane (12 et 1,8 bar). Publié : 95 181 kW utiles. Le schéma fait entrer la vapeur à 1 bar dans la turbine BP alors que les deux vapeurs mélangées sont à 0,931 bar : 1,8 MW de trop. Sa pompe à butane (0,73 kJ/kg) est sous les 1,75 kJ/kg isentropiques. D'où 2,7 % de moins ici. L'eau froide du schéma (2 000 kg/s, 99 MW) n'évacue pas les 383 MW du condenseur : elle n'est pas reprise. Rendements des turbines (0,85) déduits.

**Nœuds employés** (29 nœuds, 35 liaisons) : Capteur ×13, Turbine ×3, Ballon de flash / séparateur ×2, Pompe ×2, Sortie ×2, Mélangeur fluides, Source_P_h, Échangeur DTLM, Bouclage (recyclage), Condenseur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Geothermie combinee vapeur et butane (Gicquel 2021 fig. 16.28)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Pompe de réinjection
     - Pompe
     - Débit de fonctionnement (m³/h) = 2133.978 ; Puissance à l'arbre (kW) = 1603.629 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Pompe à butane
     - Pompe
     - Débit de fonctionnement (m³/h) = 5837.445 ; Puissance à l'arbre (kW) = 1652.355 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Sortie : Flash à 6 bar
     - Capteur
     - 158.8 °C ; 6.00 bar
   * - Sortie : Flash à 6 bar
     - Capteur
     - 158.8 °C ; 6.00 bar
   * - Sortie : Flash à 0,931 bar
     - Capteur
     - 97.6 °C ; 0.93 bar
   * - Sortie : Flash à 0,931 bar
     - Capteur
     - 97.6 °C ; 0.93 bar
   * - Sortie : Mélangeur
     - Capteur
     - 97.6 °C ; 0.93 bar
   * - Sortie : Turbine HP
     - Capteur
     - 97.6 °C ; 0.93 bar
   * - Sortie : Pompe de réinjection
     - Capteur
     - 97.8 °C ; 28.00 bar
   * - Sortie : Générateur de butane
     - Capteur
     - 50.0 °C ; 0.90 bar
   * - Sortie : Générateur de butane
     - Capteur
     - 90.0 °C ; 12.00 bar
   * - Sortie : Turbine BP
     - Capteur
     - 96.7 °C ; 0.90 bar
   * - Sortie : Pompe à butane
     - Capteur
     - 16.1 °C ; 12.00 bar
   * - Sortie : Turbine à butane
     - Capteur
     - 36.5 °C ; 1.80 bar
   * - …
     - 
     - 1 autres nœuds non reproduits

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
   * - Flash à 0,931 bar, sortie 1
     - Débit (kg/s)
     - 74,27
     - 74,28
   * - Turbine HP
     - Enthalpie (kJ/kg)
     - 2 487
     - 2 488
   * - Mélangeur de vapeurs
     - Enthalpie (kJ/kg)
     - 2 559
     - 2 559
   * - Pompe de réinjection
     - Enthalpie (kJ/kg)
     - 412,0
     - 411,9
   * - Générateur de butane, sortie 1
     - Puissance (kW)
     - 445 987
     - 447 776
   * - Générateur de butane, sortie 2
     - Débit (kg/s)
     - 939,1
     - 946,2
   * - Générateur de butane, sortie 2
     - Enthalpie (kJ/kg)
     - 712,1
     - 711,8
   * - Turbine à butane
     - Température (°C)
     - 36,24
     - 36,46
   * - Turbine à butane
     - Enthalpie (kJ/kg)
     - 644,5
     - 644,4
   * - Turbine à butane
     - Q_turb(kW)
     - 63 520
     - 63 751
   * - Puissance utile
     - Bilan de la scène
     - 95 181
     - 92 657

**11 grandeurs sur 11** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
