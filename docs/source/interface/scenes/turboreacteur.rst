.. _scene_turboreacteur:

Turboreacteur
=============

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_turboreacteur.svg
   :alt: Scène Turboreacteur
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Un turboréacteur simple flux en altitude : 27,8 kg/s d'air à −50 °C et 0,265 bar, diffuseur d'entrée (effet dynamique), compresseur à 11,67 bar, combustion à 1318 °C, turbine qui entraîne le compresseur (détente à 2,4 bar), tuyère de poussée détendue jusqu'à la pression ambiante.

**Nœuds employés** (13 nœuds, 14 liaisons) : Capteur ×5, Source, Diffuseur, Compresseur, Heater_Cooler, Turbine, Tuyère, Sortie, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Turboreacteur**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Le diffuseur relève la pression d'arrêt de 0,265 à 0,280 bar ; le compresseur absorbe 14,24 MW, la combustion apporte 28,02 MW et la turbine du générateur de gaz, détendue jusqu'à 2,4 bar, rend 14,24 MW : **elle entraîne le compresseur** (14,24 ≥ 14,24 MW). La tuyère détend le gaz jusqu'à la pression ambiante (0,265 bar) : **jet à 1 036 m/s** pour 27,8 kg/s, soit un débit de quantité de mouvement de 28,8 kN en sortie (la poussée nette en retranche le débit multiplié par la vitesse de vol, que la scène ne donne pas). La section de tuyère saisie s'écarte de -0,0027 % de la section requise par le débit (0,1997 m²).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air altitude
     - Source
     - Temp. effective (°C) = -50.000 ; Pression effective (bar) = 0.265
   * - Diffuseur (ram)
     - Diffuseur
     - Pression sortie (bar) = 0.2798 ; Enthalpie isentr. sortie (kJ/kg) = 352.81
   * - Compresseur
     - Compresseur
     - Q_comp(kW) = 14237.927 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 451.47
   * - Combustion 1318C
     - Heater_Cooler
     - Qth(kW) = 28024.125 ; Temp. sortie (°C) = 1318.34 ; Débit (kg/h) = 100080.000
   * - Turbine (gen. gaz)
     - Turbine
     - Q_turb(kW) = 14238.133 ; Temp. isentrop. (°C) = 813.34
   * - Tuyere (poussee)
     - Tuyère
     - Vitesse sortie (m/s) = 1035.94 ; Titre vapeur (-) = 1.000 ; Section requise par le débit amont (m²) = 0.199726
   * - Jet
     - Sortie
     - Température (°C) = 413.9 °C ; Pression (bar) = 0.265 bar ; Débit (kg/h) = 100080.000 kg/h
   * - Sortie : Diffuseur (ram)
     - Capteur
     - -45.0 °C ; 0.28 bar
   * - Sortie : Compresseur
     - Capteur
     - 451.5 °C ; 11.67 bar
   * - Sortie : Combustion 1318C
     - Capteur
     - 1318.3 °C ; 11.67 bar
   * - Sortie : Turbine (gen. gaz)
     - Capteur
     - 891.1 °C ; 2.40 bar
   * - Sortie : Tuyere (poussee)
     - Capteur
     - 413.9 °C ; 0.27 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Compresseur : 14.2 MW ; Combustion 1318C : 28.0 MW ; Tuyere (poussee), vitesse sortie : 1036 m/s ; Tuyere (poussee), section requise par le débit amont : 0.200 m² ; Tuyere (poussee), écart section saisie / requise : -0.00 % ; Valeurs = 14.2 ; 28.0 ; 1036 ; 0.200 ; -0.00 ; Source = Compresseur, Heater_Cooler, Tuyère

Validation
----------

**Aucun exemple publié n'est rejoué dans cette scène.** Elle montre le
fonctionnement des nœuds qu'elle assemble ; ses valeurs ne sont confrontées à
aucun article ni à aucun exemple résolu. Les modèles qu'elle emploie peuvent
l'être séparément : voir l'encadré *Validation* de leur page. Une scène de
validation par un cas publié reste **à construire** pour cette configuration
(demande du 08/12/2026, suivie dans la feuille de route du guide).

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
