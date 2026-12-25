.. _scene_turbine_a_gaz_a_regeneration_gicquel_2021_fig_9_4:

Turbine a gaz a regeneration (Gicquel 2021 fig. 9.4)
====================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_turbine_a_gaz_a_regeneration_gicquel_2021_fig_9_4.svg
   :alt: Scène Turbine a gaz a regeneration (Gicquel 2021 fig. 9.4)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 9.4, p. 220 (modèle Thermoptim) : turbine à gaz à régénération, 1 kg/s d'air à 15 °C, 16 bar, 1 150 °C, rendements polytropiques 0,85 (p. 217), régénérateur d'efficacité 0,85 soit 13,34 K d'écart au bout chaud (déduit). Publié : 315 kW utiles pour 799 kW, rendement 0,3943, air à 518,2 °C. Le nœud Combusteur calcule la composition des fumées mais garde les propriétés de l'air (sa température de sortie n'est pas comparée) : les fumées repartent d'une source qui a cette composition et la température publiée.

**Nœuds employés** (15 nœuds, 16 liaisons) : Capteur ×5, Source ×2, Sortie ×2, Évapocondenseur, Combusteur, Compresseur, Turbine, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Turbine a gaz a regeneration (Gicquel 2021 fig. 9.4)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Régénérateur
     - Évapocondenseur
     - Puissance (kW) = 83.435 ; T° sortie chaud (°C) = 460.60 ; T° sortie froid (°C) = 519.73
   * - Chambre de combustion
     - Combusteur
     - Puissance combustible (kW) = 799.221 ; Température entrée (°C) = 519.73 ; Température sortie (°C) = 1196.87
   * - Air aspiré
     - Source
     - Temp. effective (°C) = 15.000 ; Pression effective (bar) = 1.000
   * - Compresseur
     - Compresseur
     - Q_comp(kW) = 443.253 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 443.23
   * - Turbine
     - Turbine
     - Q_turb(kW) = 758.230 ; Temp. isentrop. (°C) = 450.62
   * - Fumées de la chambre
     - Source
     - Temp. effective (°C) = 1150.000 ; Pression effective (bar) = 16.000
   * - Échappement
     - Sortie
     - Température (°C) = 460.6 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 3659.040 kg/h
   * - Sortie de la chambre
     - Sortie
     - Température (°C) = 1196.9 °C ; Pression (bar) = 16.000 bar ; Débit (kg/h) = 3659.040 kg/h
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (2021), fig. ; 9.4, p. 220 (modèle Thermoptim) : turbine ; à gaz à régénération, 1 kg/s d'air à 15 ; °C, 16 bar, 1 150 °C, rendements ; polytropiques 0,85 (p. 217), régénérateur ; d'efficacité 0,85 soit 13,34 K d'écart au ; bout chaud (déduit). Publié : 315 kW ; utiles pour 799 kW, rendement 0,3943, air ; à 518,2 °C. Le nœud Combusteur calcule la ; composition des fumées mais garde les ; propriétés de l'air (sa température de ; sortie n'est pas comparée) : les fumées ; repartent d'une source qui a cette ; composition et la température publiée.
   * - Sortie : Régénérateur
     - Capteur
     - 460.6 °C ; 1.00 bar
   * - Sortie : Régénérateur
     - Capteur
     - 519.7 °C ; 16.00 bar
   * - Sortie : Chambre de combustion
     - Capteur
     - 1196.9 °C ; 16.00 bar
   * - Sortie : Compresseur
     - Capteur
     - 443.2 °C ; 16.00 bar
   * - Sortie : Turbine
     - Capteur
     - 533.1 °C ; 1.00 bar
   * - …
     - 
     - 1 autres nœuds non reproduits

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_gicquel_moteurs.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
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
     - 442,6
     - 443,2
   * - Turbine
     - Température (°C)
     - 531,5
     - 533,1
   * - Régénérateur, sortie 2
     - Température (°C)
     - 518,2
     - 519,7
   * - Régénérateur, sortie 1
     - Température (°C)
     - 460,1
     - 460,6
   * - Régénérateur, sortie 1
     - Puissance (kW)
     - 82,00
     - 83,44
   * - Puissance utile
     - Bilan de la scène
     - 315,0
     - 315,0
   * - Puissance reçue
     - Bilan de la scène
     - 799,0
     - 799,2
   * - Rendement
     - Bilan de la scène
     - 0,3943
     - 0,3941

**8 grandeurs sur 8** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
