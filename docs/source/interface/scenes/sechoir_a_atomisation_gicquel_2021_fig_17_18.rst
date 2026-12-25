.. _scene_sechoir_a_atomisation_gicquel_2021_fig_17_18:

Sechoir a atomisation (Gicquel 2021 fig. 17.18)
===============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_sechoir_a_atomisation_gicquel_2021_fig_17_18.svg
   :alt: Scène Sechoir a atomisation (Gicquel 2021 fig. 17.18)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 17.18 et 17.19, p. PDF 529-530 (modèle Thermoptim) : séchoir à atomisation, 2 471 g/s d'air sec à 160 °C (8 g/kg), 121,8 g/s de lait écrémé à 25 °C, de 39,4 à 94,28 % de matière sèche. Publié : 50,9 g/s de poudre, air à 91,08 °C (schéma) et 91,7 °C, 7,44 % (texte), 189,5 kW, 2 673 kJ/kg d'eau. L'air est supposé pris à 25 °C avant la batterie (déduit). La scène sort l'air à 88,7 °C : le livre apporte 15,9 kW avec l'eau du lait, alors que 70,9 g/s d'eau à 25 °C n'en portent que 7,4 ; les 8,5 kW de différence valent 3 K.

**Nœuds employés** (8 nœuds, 7 liaisons) : Capteur air humide ×2, Air Supply, Heating Coil, Séchage par atomisation, AirOutput, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Sechoir a atomisation (Gicquel 2021 fig. 17.18)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air ambiant
     - Air Supply
     - Teneur en eau (g/kg as) = 7.9520 ; Enthalpie (kJ/kg as) = 45.4080 ; Débit d'air sec (kg/s) = 2.47376
   * - Batterie de chauffe
     - Heating Coil
     - Qth(kW) = 340.899
   * - Séchoir à atomisation
     - Séchage par atomisation
     - Eau évaporée (kg/s) = 0.0709 ; Poudre produite (kg/s) = 0.0509 ; T° air sortie (°C) = 88.7
   * - Air humide rejeté
     - AirOutput
     - Humidité absolue (g/kg-as) = 36.61 g/kg-as ; Débit (kg/h) = 9231.6 kg/h ; Pression (bar) = 1.013 bar
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (2021), fig. ; 17.18 et 17.19, p. PDF 529-530 (modèle ; Thermoptim) : séchoir à atomisation, 2 471 ; g/s d'air sec à 160 °C (8 g/kg), 121,8 g/s ; de lait écrémé à 25 °C, de 39,4 à 94,28 % ; de matière sèche. Publié : 50,9 g/s de ; poudre, air à 91,08 °C (schéma) et 91,7 ; °C, 7,44 % (texte), 189,5 kW, 2 673 kJ/kg ; d'eau. L'air est supposé pris à 25 °C ; avant la batterie (déduit). La scène sort ; l'air à 88,7 °C : le livre apporte 15,9 kW ; avec l'eau du lait, alors que 70,9 g/s ; d'eau à 25 °C n'en portent que 7,4 ; les ; 8,5 kW de différence valent 3 K.
   * - Sortie : Batterie de chauffe
     - Capteur air humide
     - 160.0 °C ; 0 % HR
   * - Sortie : Séchoir à atomisation
     - Capteur air humide
     - 88.7 °C ; 8 % HR
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Batterie de chauffe : 340.9 kW ; Séchoir à atomisation, puissance thermique : 7.43 kW ; Séchoir à atomisation, eau évaporée : 0.071 kg/s ; Séchoir à atomisation, poudre produite : 0.051 kg/s ; Séchoir à atomisation, consommation spécifique : 2666 kJ/kg ; Valeurs = 340.9 ; 7.43 ; 0.071 ; 0.051 ; 2666 ; Source = Heating Coil, Séchage par atomisation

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
   * - Séchoir à atomisation
     - Poudre produite (kg/s)
     - 0,0509
     - 0,0509
   * - Séchoir à atomisation
     - Eau évaporée (kg/s)
     - 0,0709
     - 0,0709
   * - Séchoir à atomisation
     - T° air sortie (°C)
     - 91,08
     - 88,70
   * - Séchoir à atomisation
     - Humidité relative sortie (%)
     - 7,440
     - 8,400
   * - Séchoir à atomisation
     - Consommation spécifique (kJ/kg)
     - 2 673
     - 2 666

**5 grandeurs sur 5** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
