.. _interface_noeuds:

Nœuds de l'interface
====================

.. Page GÉNÉRÉE par tools/catalogue_noeuds.py — ne pas éditer à la main.

Chaque élément de la palette de ``PyqtSimulator`` est un **nœud** : une boîte
qu'on glisse dans la scène, qu'on relie par ses ports et qu'on règle par ses
champs. Derrière presque chaque nœud se trouve un modèle Python de la
bibliothèque, celui qu'on appellerait soi-même dans un script. Cette page les
recense **tous**, famille par famille, dans l'ordre de la palette.

Relevé du 2026-12-10 : **185 nœuds** enregistrés dans
``CALC_NODES``, répartis en **15 familles**.
174 enveloppent un modèle de la bibliothèque ; 11 sont des
outils propres à l'IHM (sources, sorties, capteurs, signaux, annotations).

Comment lire les tableaux
-------------------------

- **Nœud** : icône et titre tels qu'affichés dans la palette, puis le fichier
  ``PyqtSimulator/nodes/<fichier>.py`` qui le définit.
- **Rôle** : première phrase de la docstring du fichier ; en dessous, les
  **réglages** saisis sur le nœud (libellés exacts de l'IHM).
- **Ports** : comptés sur le nœud instancié. *fluide* = liste
  ``[fluide, F (kg/s), P (bar), h (kJ/kg)]`` ; *air humide* = liste
  ``[w (g/kg as), F (kg/s), P (bar), h (kJ/kg as)]`` (voir :doc:`../gui_tools`).
  La **prise de signal** (gris) transporte une grandeur d'un nœud à l'autre,
  sans matière.
- **Modèle enveloppé** : module importé par le fichier de nœud — c'est la
  classe à utiliser pour refaire le calcul en Python.
- **Documenté dans** : page du guide qui explique ce modèle, avec exemple.
  Un tiret signale un modèle encore sans page.

.. note::
   Les familles et leur ordre sont ceux de la palette (``calc_drag_listbox.py``),
   lus en instanciant la palette. Un même modèle peut apparaître sous deux
   nœuds (par exemple une variante de réglage).

Familles de la palette :

.. list-table::
   :header-rows: 1
   :widths: 50 15

   * - Famille
     - Nœuds
   * - Courants et mesures
     - 6
   * - Calculs et signaux
     - 16
   * - Chaîne d'air (CTA)
     - 18
   * - Aéraulique
     - 8
   * - Hydraulique
     - 33
   * - Séparation
     - 12
   * - Échange thermique
     - 24
   * - Réacteurs
     - 6
   * - Production d'utilité
     - 17
   * - Machines tournantes
     - 18
   * - Éjecteur
     - 4
   * - Mélange et division
     - 2
   * - Équipements de transfert
     - 5
   * - Utilitaires et outils
     - 7
   * - Autres modèles
     - 9

Courants et mesures
-------------------

Libellé de la palette : « Courants et Mesures » — 6 nœud(s).

.. list-table::
   :header-rows: 1
   :widths: 22 34 16 16 12

   * - Nœud
     - Rôle et réglages
     - Ports
     - Modèle enveloppé
     - Documenté dans
   * - |ic_10| **Source**

       ``input.py``
     - Nœud Source : source de fluide thermodynamique (fluide, débit, T, P imposés ; l'enthalpie est calculée par CoolProp).

       *Réglages* : débit, Température (°C), Pression (bar), Concentration mélange (%), Composition (espece:fraction, ...), Base de la composition, Type de fluide, Unité de débit, … (9 au total)
     - 0 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Source.Source``
     - :doc:`../002-thermodynamic_cycles/fluid_source`, :doc:`../002-thermodynamic_cycles/condenseur_evaporateur`
   * - |ic_20| **Source_P_h**

       ``source_P_h.py``
     - Nœud Source_P_h : source de fluide thermodynamique paramétrée en (P, h) (fluide, débit, enthalpie, pression imposés directement).

       *Réglages* : débit (kg/s), enthalpie (kJ/kg), Pression (bar), Type de fluide
     - 0 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - outil de l'IHM
     - :doc:`../gui_tools`
   * - |ic_30| **Sortie**

       ``output.py``
     - Nœud Output : puits terminal thermodynamique (affiche l'état du fluide : titre vapeur, débits massique/volumique, T, P, h).

       *Réglages* : Pression imposée (bar, 0 = libre)
     - 1 entrée(s) / 0 sortie(s), fluide ; prise de signal
     - outil de l'IHM
     - :doc:`../gui_tools`
   * - |ic_670| **Capteur**

       ``sensor.py``
     - Nœud capteur terminal configurable, à brancher sur une sortie d'équipement.

       *Réglages* : Température normale (°C), Pression normale (bar abs), Décimales affichées, Constante de temps (s, 0 = instantané), Grandeur mesurée, Unité affichée
     - 1 entrée(s) / 0 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Sensor.Sensor``
     - :doc:`../002-thermodynamic_cycles/capteur_signaux`
   * - |ic_965| **Bouclage (recyclage)**

       ``recycle_tear.py``
     - Nœud Bouclage (recyclage) : flux de coupure d'une boucle FERMÉE.

       *Réglages* : débit (kg/s) -- fixe le débit de la boucle, enthalpie estimée (kJ/kg), pression estimée (bar), tolérance relative (-), itérations max (-), Type de fluide
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - outil de l'IHM
     - :doc:`../gui_tools`
   * - |ic_975| **Bouclage solution**

       ``absorption_solution.py``
     - Bouclage d'une boucle de SOLUTION : même mécanique que « Bouclage » ('CalculatorSubWindow._solveRecycles'), sur un courant étendu.

       *Réglages* : débit (kg/s) -- fixe le débit de la boucle, fraction de réfrigérant estimée (-), température estimée (°C), pression estimée (kPa), tolérance relative (-), itérations max (-), Couple
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.AbsorptionChiller.WorkingPairs``, ``ThermodynamicCycles.AbsorptionChiller.LiBrH2O``
     - :doc:`../002-thermodynamic_cycles/absorption_froid_negatif`, :doc:`../002-thermodynamic_cycles/froid_absorption`

Calculs et signaux
------------------

Libellé de la palette : « Calculs et signaux » — 16 nœud(s).

.. list-table::
   :header-rows: 1
   :widths: 22 34 16 16 12

   * - Nœud
     - Rôle et réglages
     - Ports
     - Modèle enveloppé
     - Documenté dans
   * - |ic_50| **Add**

       ``operations.py``
     - Additionne deux scalaires, ou mélange deux courants du même fluide (bilan du Mélangeur : débits sommés, pression minimale, enthalpie pondérée) ; toute autre combinaison lève ValueError.
     - 2 entrée(s) / 1 sortie(s), scalaire ou liste fluide ; prise de signal
     - outil de l'IHM
     - :doc:`../gui_tools`
   * - |ic_60| **Substract**

       ``operations.py``
     - Soustrait deux valeurs ; sur deux courants fluide, rend [fluide, écart de débit, pression moyenne, écart d'enthalpie].
     - 2 entrée(s) / 1 sortie(s), scalaire ou liste fluide ; prise de signal
     - outil de l'IHM
     - :doc:`../gui_tools`
   * - |ic_70| **Multiply**

       ``operations.py``
     - Multiplie deux scalaires, ou un courant par un nombre : seul le débit change, pression et enthalpie sont conservées ; courant × courant lève ValueError.
     - 2 entrée(s) / 1 sortie(s), scalaire ou liste fluide ; prise de signal
     - outil de l'IHM
     - :doc:`../gui_tools`
   * - |ic_80| **Divide**

       ``operations.py``
     - Divise deux scalaires, ou un courant par un nombre : seul le débit change ; nombre / courant ou courant / courant lève ValueError.
     - 2 entrée(s) / 1 sortie(s), scalaire ou liste fluide ; prise de signal
     - outil de l'IHM
     - :doc:`../gui_tools`
   * - |ic_712| **Régulateur tout-ou-rien**

       ``signal_onoff.py``
     - Nœud « Régulateur tout-ou-rien » : ''Signals.OnOffController'' (relais à hystérésis générique).

       *Réglages* : Seuil de marche, Seuil d'arrêt, Commande en marche, Commande à l'arrêt, Mesure défaut, Temporisation à vide avant arrêt (s, 0 = arrêt direct), Puissance à vide / pleine charge (Atlas Copco p. 56 : 0,15-0,30 à vis), Puissance à pleine charge (kW, énergie ; vide = non chiffrée), … (9 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Signals.OnOffController``
     - :doc:`../002-thermodynamic_cycles/capteur_signaux`
   * - |ic_830| **Constante**

       ``signal_generators.py``
     - Source scalaire constante.

       *Réglages* : Valeur (scalaire)
     - signal scalaire
     - ``ThermodynamicCycles.Signals.PIDController``, ``ThermodynamicCycles.Signals.generators``
     - :doc:`../013-simulation-temporelle/regulation_pid`, :doc:`../002-thermodynamic_cycles/capteur_signaux`
   * - |ic_840| **Sinus**

       ``signal_generators.py``
     - Source scalaire sinusoïdale A·sin(2πft + φ) + décalage, évaluée à l'instant t.

       *Réglages* : Amplitude, Fréquence (Hz), Phase (°), Décalage (offset), Temps t (s)
     - signal scalaire
     - ``ThermodynamicCycles.Signals.PIDController``, ``ThermodynamicCycles.Signals.generators``
     - :doc:`../013-simulation-temporelle/regulation_pid`, :doc:`../002-thermodynamic_cycles/capteur_signaux`
   * - |ic_850| **Rampe**

       ``signal_generators.py``
     - Source scalaire en rampe : valeur initiale + pente × t.

       *Réglages* : Pente (par s), Valeur initiale, Temps t (s)
     - signal scalaire
     - ``ThermodynamicCycles.Signals.PIDController``, ``ThermodynamicCycles.Signals.generators``
     - :doc:`../013-simulation-temporelle/regulation_pid`, :doc:`../002-thermodynamic_cycles/capteur_signaux`
   * - |ic_860| **Échelon**

       ``signal_generators.py``
     - Source scalaire en échelon : une valeur avant l'instant de bascule, une autre après.

       *Réglages* : Valeur avant, Valeur après, Instant de bascule (s), Temps t (s)
     - signal scalaire
     - ``ThermodynamicCycles.Signals.PIDController``, ``ThermodynamicCycles.Signals.generators``
     - :doc:`../013-simulation-temporelle/regulation_pid`, :doc:`../002-thermodynamic_cycles/capteur_signaux`
   * - |ic_870| **Créneau**

       ``signal_generators.py``
     - Source scalaire en créneau : niveaux haut et bas, période, rapport cyclique.

       *Réglages* : Niveau haut, Niveau bas, Période (s), Rapport cyclique (0-1), Temps t (s)
     - signal scalaire
     - ``ThermodynamicCycles.Signals.PIDController``, ``ThermodynamicCycles.Signals.generators``
     - :doc:`../013-simulation-temporelle/regulation_pid`, :doc:`../002-thermodynamic_cycles/capteur_signaux`
   * - |ic_910| **PID**

       ``signal_generators.py``
     - Régulateur PID : lit une mesure (et une consigne) par liaison de signal et rend une commande bornée, par exemple l'ouverture d'une vanne.

       *Réglages* : Consigne défaut, Mesure défaut, Kp, Ki, Kd, Pas PID (s), Sortie min, Sortie max, … (13 au total)
     - signal scalaire
     - ``ThermodynamicCycles.Signals.PIDController``, ``ThermodynamicCycles.Signals.generators``
     - :doc:`../013-simulation-temporelle/regulation_pid`, :doc:`../002-thermodynamic_cycles/capteur_signaux`
   * - |ic_911| **PID adaptatif**

       ``signal_adaptive_pid.py``
     - Nœud « PID adaptatif » — frontend de 'Signals.AdaptivePIDController'.

       *Réglages* : Consigne défaut, Mesure défaut, Kp, Ki, Kd, Pas PID (s), Sortie min, Sortie max, … (23 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Signals.AdaptivePIDController``
     - :doc:`../013-simulation-temporelle/regulation_pid`
   * - |ic_920| **Afficheur**

       ``signal_display.py``
     - Nœud Afficheur (signal uniquement).

       *Réglages* : Unite affichee, Facteur, Nombre de decimales, Operation
     - signal scalaire
     - outil de l'IHM
     - :doc:`../gui_tools`
   * - |ic_921| **Afficheur multi-signaux**

       ``signal_display_multi.py``
     - Nœud Afficheur multi-signaux.

       *Réglages* : Lignes (attribut/libellé/unité/décimales/facteur ; …)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Signals.Signals``
     - :doc:`../013-simulation-temporelle/signaux_operations`, :doc:`../002-thermodynamic_cycles/capteur_signaux`
   * - |ic_939| **Libelle**

       ``text_note.py``
     - Annotation : affiche un texte dans la scène, sans calcul ni port.

       *Réglages* : Texte du libelle (utiliser \n pour retour ligne), Taille police (px)
     - aucun port matière
     - outil de l'IHM
     - :doc:`../gui_tools`
   * - |ic_980| **Séries chronologiques**

       ``time_series.py``
     - Nœud « Séries chronologiques » : un fichier de mesures qui pilote la scène dans le temps.

       *Réglages* : Fichier (xlsx, csv…), Feuille (Excel), Colonne de temps (vide = auto), Pas d'agrégation (vide = brut), Séries et méthodes (JSON), Trous (valeurs manquantes), Bornes des pas
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Signals.TimeSeries``
     - :doc:`../013-simulation-temporelle/series_chronologiques`

Chaîne d'air (CTA)
------------------

Libellé de la palette : « Modeles CTA (chaine d'air) » — 18 nœud(s).

.. list-table::
   :header-rows: 1
   :widths: 22 34 16 16 12

   * - Nœud
     - Rôle et réglages
     - Ports
     - Modèle enveloppé
     - Documenté dans
   * - |ic_170| **Air Supply**

       ``air_input.py``
     - Nœud Air Supply : source d'air humide (débit volumique, T, RH, P imposés).

       *Réglages* : Air humide (m3/h), Température (°C), RH (%), Pression (bar)
     - 0 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``AHU.FreshAir``, ``AHU.air_humide.air_humide``
     - :doc:`../003-ahu_modules/batteries`, :doc:`../003-ahu_modules/cta_air_neuf`
   * - |ic_180| **Météo**

       ``random_meteo.py``
     - —

       *Réglages* : Latitude (°), Longitude (°), Débit d'air humide (m³/h), Pas de requête API (s), Source de la température
     - 0 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``AHU.FreshAir``, ``OpenWeatherMap.OpenWeatherMap_call_location``, ``AHU.air_humide.air_humide``
     - :doc:`../003-ahu_modules/batteries`, :doc:`../003-ahu_modules/cta_air_neuf`
   * - |ic_190| **AirOutput**

       ``air_output.py``
     - Nœud AirOutput : puits terminal d'air humide (affiche l'état du flux).
     - 1 entrée(s) / 0 sortie(s), fluide ; prise de signal
     - ``AHU.air_humide.air_humide``
     - —
   * - |ic_200| **Heating Coil**

       ``heating_coil.py``
     - Nœud Batterie chaude (Heating Coil) : réchauffage sensible d'air humide jusqu'à une température cible.

       *Réglages* : Perte de pression (bar), Temp. cible (°C)
     - 1 entrée(s) / 1 sortie(s), air humide ; prise de signal
     - ``AHU``
     - :doc:`../003-ahu_modules/cta_air_neuf`
   * - |ic_210| **Cooling Coil**

       ``cooling_coil.py``
     - Nœud Batterie froide (Cooling Coil) : refroidissement + déshumidification d'air humide jusqu'à un poids d'eau cible.

       *Réglages* : Perte de pression (bar), Temp Eau glacée ou évap (°C), poid d'eau (g/kgas)
     - 1 entrée(s) / 1 sortie(s), air humide ; prise de signal
     - ``AHU.Coil.CoolingCoil``
     - :doc:`../003-ahu_modules/batteries`
   * - |ic_220| **Humidifier**

       ``humidificateur.py``
     - Nœud Humidificateur (Humidifier) : humidification adiabatique ou vapeur jusqu'à un poids d'eau cible.

       *Réglages* : Perte de pression (bar), w cible (g/kgas), Type d'humidification
     - 1 entrée(s) / 1 sortie(s), air humide ; prise de signal
     - ``AHU.Humidification.Humidifier``
     - :doc:`../003-ahu_modules/composant_humidificateur`, :doc:`../003-ahu_modules/composant_anciennes_versions`
   * - |ic_230| **Mélangeur d'air**

       ``air_mixer.py``
     - Nœud Mélangeur d'air : mélange adiabatique de deux flux d'air humide (bilan sur l'air sec).
     - 2 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - outil de l'IHM
     - :doc:`../gui_tools`
   * - |ic_240| **Cooling Coil Sensible**

       ``cooling_coil_sensible.py``
     - Nœud Batterie froide sensible (Cooling Coil Sensible) : refroidissement sec (sans condensation) jusqu'à une température cible.

       *Réglages* : Perte de pression (bar), Temp. cible (°C)
     - 1 entrée(s) / 1 sortie(s), air humide ; prise de signal
     - ``AHU``
     - :doc:`../003-ahu_modules/cta_air_neuf`
   * - |ic_250| **Cooling Coil Expert**

       ``cooling_coil_expert.py``
     - Nœud Batterie froide Expert (Cooling Coil Expert) : refroidissement + déshumidification (modèle expert) jusqu'à un poids d'eau cible.

       *Réglages* : Perte de pression (bar), Temp Eau glacée ou évap (°C), poid d'eau (g/kgas), HR de sortie visée (%)
     - 1 entrée(s) / 1 sortie(s), air humide ; prise de signal
     - ``AHU.Coil.CoolingCoil_Expert``
     - :doc:`../003-ahu_modules/batteries`
   * - |ic_360| **Diviseur**

       ``splitter.py``
     - Nœud Diviseur (Splitter) : un flux -> deux flux (fraction réglable).

       *Réglages* : Fraction vers sortie 1 (0-1)
     - 1 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Fittings.Splitter``
     - :doc:`../002-thermodynamic_cycles/raccords_fittings`
   * - |ic_460| **Batterie froide (Tc)**

       ``cooling_coil_tc.py``
     - Nœud Batterie froide (CoolingCoil_Tc) - air humide.

       *Réglages* : Température cible (°C), Humidité cible (g/kg), T° rosée batterie (°C), Facteur de bypass, Efficacité
     - 1 entrée(s) / 1 sortie(s), air humide ; prise de signal
     - ``AHU.Coil.CoolingCoil_Tc``
     - :doc:`../003-ahu_modules/batteries`
   * - |ic_470| **Récupérateur à plaques**

       ``heat_plate_exchanger.py``
     - Nœud Récupérateur à plaques (Heat_plate_exchanger) - air humide, sensible.

       *Réglages* : Efficacité température (%), T° cible air soufflé (°C)
     - 2 entrée(s) / 2 sortie(s), air humide ; prise de signal
     - ``AHU.HeatRecovery.Heat_plate_exchanger``
     - :doc:`../003-ahu_modules/composant_recuperateur_plaques`
   * - |ic_480| **Roue enthalpique**

       ``thermal_wheel_exchanger.py``
     - Nœud Roue enthalpique (Thermal_wheel_exchanger) - air humide (chaleur + humidité).

       *Réglages* : Efficacité température (%), T° cible (°C)
     - 2 entrée(s) / 2 sortie(s), air humide ; prise de signal
     - ``AHU.HeatRecovery.Thermal_wheel_exchanger``
     - :doc:`../003-ahu_modules/composant_recuperateur_roue`
   * - |ic_500| **Batterie chaude à eau**

       ``heating_coil_nut.py``
     - Nœud Batterie chaude à eau (HeatingCoilNUT) - échangeur air/eau (ε-NUT).

       *Réglages* : T° consigne air sortie (°C), Surface d'échange (m²), Coeff global U (W/m²K), Perte de charge air (bar), Arrangement (efficacité), cp de l'eau
     - 2 entrée(s) / 2 sortie(s), air + fluide ; prise de signal
     - ``AHU.Coil.HeatingCoilNUT``
     - :doc:`../003-ahu_modules/batteries`
   * - |ic_680| **CTA recyclage air**

       ``air_recycling_ahu.py``
     - CTA composite avec mélange d'air neuf et d'air repris.

       *Réglages* : Consigne soufflage (°C), Consigne soufflage HR (%), Consigne antigivre (°C), Batterie antigivre, Batterie chaude, Batterie froide, Humidificateur, Type humidification, … (9 au total)
     - 2 entrée(s) / 1 sortie(s), air humide ; prise de signal
     - ``AHU.GenericAHU.AirRecyclingAHU``, ``AHU.air_humide.air_humide``
     - :doc:`../003-ahu_modules/generic_ahu`
   * - |ic_690| **CTA récupération air**

       ``air_recovery_ahu.py``
     - CTA composite avec récupération de chaleur sur l'air extrait.

       *Réglages* : Consigne soufflage (°C), Consigne soufflage HR (%), Consigne antigivre (°C), Efficacité récupération (%), Récupérateur, Batterie antigivre, Batterie chaude, Batterie froide, … (11 au total)
     - 2 entrée(s) / 2 sortie(s), air humide ; prise de signal
     - ``AHU.GenericAHU.AirRecoveryAHU``, ``AHU.air_humide.air_humide``
     - :doc:`../003-ahu_modules/generic_ahu`
   * - |ic_700| **Capteur air humide**

       ``air_sensor.py``
     - Capteur terminal dédié aux ports d'air humide.

       *Réglages* : Température normale (°C), Humidité normale (%), Pression normale (bar abs), Décimales affichées, Grandeur mesurée
     - 1 entrée(s) / 0 sortie(s), air humide ; prise de signal
     - ``AHU.Sensor.AirSensor``
     - :doc:`../003-ahu_modules/composant_capteur_air`
   * - |ic_972| **Refroidisseur évaporatif**

       ``evaporative_cooler.py``
     - Nœud Refroidisseur évaporatif (EvaporativeCooler) : direct ou indirect, par son efficacité -- ASHRAE HVAC Systems & Equipment 2008, ch.40.

       *Réglages* : Efficacité (%), T humide air secondaire (°C), Perte de charge (Pa), Type
     - 1 entrée(s) / 1 sortie(s), air humide ; prise de signal
     - ``ThermodynamicCycles.EvaporativeCooler.EvaporativeCooler``
     - :doc:`../003-ahu_modules/refroidisseur_evaporatif`

Aéraulique
----------

Libellé de la palette : « Aeraulique (reseau air) » — 8 nœud(s).

.. list-table::
   :header-rows: 1
   :widths: 22 34 16 16 12

   * - Nœud
     - Rôle et réglages
     - Ports
     - Modèle enveloppé
     - Documenté dans
   * - |ic_600| **Conduit aeraulique**

       ``aeraulic_straight_pipe.py``
     - Nœud Conduit aéraulique droit.

       *Réglages* : Diamètre hydraulique (mm), Longueur (m), Rugosité absolue (mm), Loi de frottement
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``AHU.air_humide.air_humide``, ``ThermodynamicCycles.Aeraulic.StraightPipe``
     - :doc:`../005-aeraulic/perte_pression_lineaire`
   * - |ic_946| **Coude aéraulique**

       ``aeraulic_bend.py``
     - Nœud Coude aéraulique (Idel'chik ou catalogue ASHRAE ch.34).

       *Réglages* : Diamètre hydraulique (mm), Angle (deg, modèle Idel'chik), r/D ou r/W (modèle ASHRAE, 0 = sans objet), H/W (coude rectangulaire ASHRAE, 0 = sans objet), Modèle, Code ASHRAE ch.34
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Aeraulic.EdgedBend``, ``ThermodynamicCycles.Aeraulic.ashrae_fittings``
     - :doc:`../005-aeraulic/coude_aeraulique`, :doc:`../005-aeraulic/registre_lames`
   * - |ic_947| **Té aéraulique (une voie)**

       ``aeraulic_tee.py``
     - Nœud Té aéraulique : UNE voie (dérivation ou passage direct).

       *Réglages* : Diamètre hydraulique de la voie (mm), Qb/Qc (modèle ASHRAE), Ab/Ac (modèle ASHRAE), As/Ac (tables à 3 entrées, 0 = sans objet), Modèle, Voie portée par ce nœud, Code ASHRAE ch.34
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Aeraulic.TeeJunction``, ``ThermodynamicCycles.Aeraulic.ashrae_fittings``
     - :doc:`../005-aeraulic/te_aeraulique`, :doc:`../005-aeraulic/registre_lames`
   * - |ic_948| **Registre à lames**

       ``aeraulic_damper.py``
     - Nœud Registre aéraulique à lames (catalogue ASHRAE ch.34).

       *Réglages* : Diamètre hydraulique (mm), Angle de fermeture (deg, 0 = grand ouvert), D/Do (CD9-1) ou H/W (CR9-1) ou L/R (CR9-3/4), Code ASHRAE ch.34
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Aeraulic.BladeDamper``, ``ThermodynamicCycles.Aeraulic.ashrae_fittings``
     - :doc:`../005-aeraulic/registre_lames`
   * - |ic_949| **Filtre (CTA)**

       ``aeraulic_filter.py``
     - Nœud Filtre CTA : loi propre (ΔP nominal ou Kv), colmatage, type ASHRAE.

       *Réglages* : Diamètre hydraulique (mm), Perte nominale (Pa), Débit nominal (m³/h), Kv (m³/h sous 1 Pa), Exposant n (-), Courbe de colmatage z_d:ΔP (kg/m²:Pa ; …), Débit de la courbe (m³/h, 0 = débit nominal), Poussière retenue z_d (kg/m²), … (13 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Aeraulic.Filter``
     - :doc:`../005-aeraulic/filtre`
   * - |ic_957| **Registre iris**

       ``aeraulic_iris_damper.py``
     - Nœud Registre iris (loi constructeur Kt).

       *Réglages* : Diamètre hydraulique (mm), Kt constructeur (l/s par sqrt(Pa)), Coefficient ζ (mode ζ seulement), Loi
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Aeraulic.IrisDamper``
     - :doc:`../005-aeraulic/registre_iris`
   * - |ic_958| **Obstruction en gaine**

       ``aeraulic_obstruction.py``
     - Nœud Obstruction en gaine (catalogue ASHRAE ch.34).

       *Réglages* : Diamètre hydraulique (mm), Taux de vide n (-), Rapport A1/Ao (-), Code ASHRAE ch.34
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Aeraulic.Obstruction``, ``ThermodynamicCycles.Aeraulic.ashrae_fittings``
     - :doc:`../005-aeraulic/obstruction`, :doc:`../005-aeraulic/registre_lames`
   * - |ic_959| **Effet de système (ventilateur)**

       ``fan_system_effect.py``
     - Nœud Effet de système ventilateur (ASHRAE 2001 SI, ch.34, familles 7).

       *Réglages* : Section au ventilateur Ao (m²), Vitesse au ventilateur Vo (m/s), Masse volumique (kg/m³), Longueur réelle du raccordement L (m), l/Do (-, 0 = sans objet), r/Do (-, 0 = sans objet), ab/Ao (-, 0 = sans objet), Rapport de sections A1/Ao (SR7-2) (-, 0 = sans objet), … (11 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Aeraulic.FanSystemEffect``
     - :doc:`../005-aeraulic/effet_systeme`

Hydraulique
-----------

Libellé de la palette : « Hydraulique (reseau eau) » — 33 nœud(s).

.. list-table::
   :header-rows: 1
   :widths: 22 34 16 16 12

   * - Nœud
     - Rôle et réglages
     - Ports
     - Modèle enveloppé
     - Documenté dans
   * - |ic_420| **Distributeur 3/2**

       ``dcv_3_2.py``
     - Nœud Distributeur 3/2 (DCV_3_2) : sélectionne une source (P ou T) vers A.

       *Réglages* : Débit nominal catalogue (cm³/s, 0 = sans), Δp nominal catalogue (bar), Pression de retour (bar), Force antagoniste du vérin (daN), Section utile du vérin (cm², 0 = sans), Source active
     - 2 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.DirectionalControl.DCV_3_2``
     - :doc:`../002-thermodynamic_cycles/detente_distributeurs`
   * - |ic_430| **Vanne 3 voies**

       ``valve3way.py``
     - Nœud Vanne 3 voies (Valve3Way) — montage configurable.

       *Réglages* : Ouverture (%), Rangeability R (equal-percentage), Débit max (kg/s), Débit min (kg/s), ΔP branche variable (bar), Débit design autorité (kg/s, 0=Fmax), Montage, Caractéristique vanne (loi exacte), … (10 au total)
     - 2 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Valve3Way.Valve3Way``
     - :doc:`../004-hydraulic/valve_3_voies`, :doc:`../004-hydraulic/index`
   * - |ic_520| **Vanne TA**

       ``ta_valve.py``
     - Nœud Vanne TA (équilibrage hydraulique) : perte de charge en fonction Kv.

       *Réglages* : Ouverture (tours), Débit visé pour TAValveOptim (m³/h ; 0 = vitesse par défaut), ΔT visé sur l'usage du circuit, pour TAValveOptim (K ; 0 = aucun), Type / DN, Rôle dans TAValveOptim, Densité relative ρ/ρ0 dans ΔP (ISA eq. 1)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.TA_Valve``
     - :doc:`../004-hydraulic/TA_valve`
   * - |ic_530| **Tuyau droit**

       ``straight_pipe.py``
     - Nœud Tuyau droit hydraulique : perte de charge linéaire Darcy-Weisbach.

       *Réglages* : Diamètre hydraulique (mm), Longueur (m), Rugosité (mm), Inclinaison (deg), Epaisseur isolant (m), T° ambiante (°C), Humidité ambiante (%), Emissivité (-), … (19 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.StraightPipe``, ``ThermodynamicCycles.Hydraulic.crane_data``, ``ThermodynamicCycles.Hydraulic.fluid_regime`` …
     - :doc:`../004-hydraulic/perte_pression_lineaire`, :doc:`../004-hydraulic/resolution_circuit`
   * - |ic_540| **Coude courbe**

       ``curved_bend.py``
     - Nœud Coude courbe hydraulique.

       *Réglages* : Diamètre hydraulique (mm), Rayon courbure R0 (mm), Déviation (°), Rugosité (mm), Corrections handbook (0 = non, 1 = oui), Multiplicateur de rugosité (0 = auto), Rapport de section a/b (0 = sans objet), Section rectangulaire a0/b0 (0 = circulaire), … (11 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.CurvedBend``
     - :doc:`../004-hydraulic/coudes_tes_singularites`
   * - |ic_550| **Coude vif**

       ``edged_bend.py``
     - Nœud Coude vif hydraulique.

       *Réglages* : Diamètre hydraulique (mm), Déviation (°), Corrections handbook (0 = non, 1 = oui), Multiplicateur de rugosité (0 = auto), Rapport de section a/b (0 = sans objet), Facteur A du diagr. 6.7 (1 = oui, défaut ; 0 = historique), Section a0/b0 pour C1 (0 = ronde ou carrée)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.EdgedBend``
     - :doc:`../004-hydraulic/coudes_tes_singularites`
   * - |ic_560| **Retrecissement**

       ``sudden_contraction.py``
     - Nœud Retrecissement brusque hydraulique.

       *Réglages* : Diamètre aval (mm), Diamètre amont (mm), Rugosité (mm), Corrections handbook (0 = non, 1 = oui), Multiplicateur de rugosité (0 = auto), Rapport de section a/b (0 = sans objet), Corrélation
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.SuddenContraction``
     - :doc:`../004-hydraulic/reduction_section`
   * - |ic_570| **Elargissement**

       ``sudden_expansion.py``
     - Nœud Elargissement brusque hydraulique.

       *Réglages* : Diamètre amont (mm), Diamètre aval (mm), Rugosité (mm), Corrections handbook (0 = non, 1 = oui), Multiplicateur de rugosité (0 = auto), Rapport de section a/b (0 = sans objet), Corrélation
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.SuddenExpansion``
     - :doc:`../004-hydraulic/elargissement_section`
   * - |ic_580| **Té convergent**

       ``converging_tee.py``
     - Nœud Té convergent hydraulique (2 entrées, 1 sortie).

       *Réglages* : Diamètre hydraulique (mm), Angle branche (deg), Diamètre branche side (mm, 0 = collecteur), Corrélation
     - 2 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.ConvergingTee``
     - :doc:`../004-hydraulic/te_jonction`
   * - |ic_590| **Té divergent**

       ``diverging_tee.py``
     - Nœud Té divergent hydraulique (1 entrée, 2 sorties).

       *Réglages* : Diamètre hydraulique (mm), Angle branche (deg), Débit branche side F_S (kg/s), Diamètre branche side (mm, 0 = collecteur), Corrélation
     - 1 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.DivergingTee``
     - :doc:`../004-hydraulic/te_jonction`
   * - |ic_640| **Distributeur 4/2**

       ``dcv_4_2.py``
     - —

       *Réglages* : Débit nominal catalogue (cm³/s, 0 = sans), Δp nominal catalogue (bar), Pression de retour (bar), Force antagoniste du vérin (daN), Section utile du vérin (cm², 0 = sans), Position
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.DirectionalControl.DCV_4_2``
     - :doc:`../002-thermodynamic_cycles/detente_distributeurs`
   * - |ic_650| **Distributeur 4/3 B**

       ``dcv_4_3_b.py``
     - —

       *Réglages* : Débit nominal catalogue (cm³/s, 0 = sans), Δp nominal catalogue (bar), Pression de retour (bar), Force antagoniste du vérin (daN), Section utile du vérin (cm², 0 = sans), Position
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.DirectionalControl.DCV_4_3_B``
     - :doc:`../002-thermodynamic_cycles/detente_distributeurs`
   * - |ic_943| **Diffuseur conique**

       ``gradual_expansion.py``
     - Nœud Diffuseur conique (élargissement progressif) hydraulique.

       *Réglages* : Diamètre amont (mm), Diamètre aval (mm), Angle total du cône (deg), Rugosité (mm), Corrélation
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.GradualExpansion``
     - :doc:`../004-hydraulic/elargissement_section`
   * - |ic_944| **Confuseur conique**

       ``gradual_contraction.py``
     - Nœud Confuseur conique (rétrécissement progressif) hydraulique.

       *Réglages* : Diamètre aval (mm), Diamètre amont (mm), Angle total du cône (deg), Rugosité (mm), Corrélation
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.GradualContraction``
     - :doc:`../004-hydraulic/reduction_section`
   * - |ic_945| **Régulateur de Δp**

       ``dp_regulator.py``
     - Nœud Régulateur de pression différentielle (STAP / STAM IMI TA).

       *Réglages* : Consigne Δp (kPa), Kv max saisi (m³/h), type « Kv max saisi », P de référence capillaire (bar, 0 = inconnue), Fin du circuit régulé (titre du nœud, nodal), Type (Kv max catalogue)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.DpRegulator``
     - :doc:`../004-hydraulic/regulateur_dp`
   * - |ic_950| **Prise d'entrée en puits**

       ``entrance_shaft.py``
     - Nœud Prise d'entrée en puits.

       *Réglages* : Diamètre D0 (mm), Schéma (1 à 6), Enfoncement h/D (-), Corrections handbook (0 = non, 1 = oui), Multiplicateur de rugosité (0 = auto), Rapport de section a/b (0 = sans objet)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.EntranceShaft``
     - :doc:`../004-hydraulic/entree_conduite`
   * - |ic_951| **Lit de grains (Ergun)**

       ``ergun_packed_bed.py``
     - Nœud Lit de grains (Ergun).

       *Réglages* : Diamètre de colonne (mm), Porosité (0 à 1), Taille de grain (mm), B prime (1,8 lisse / 4,0 rugueux), Hauteur de lit (m), Facteur de forme des grains phi1 (-), Constante visqueuse A (360 Idel'chik / 300 Ergun)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.ErgunPackedBed``
     - :doc:`../004-hydraulic/lit_grains`
   * - |ic_952| **Décharge libre**

       ``free_discharge.py``
     - Nœud Décharge libre.

       *Réglages* : Diamètre (mm), Exposant m du profil (-), Profil de vitesse
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.FreeDischarge``
     - :doc:`../004-hydraulic/sortie_libre`
   * - |ic_953| **Clapet à volet mobile**

       ``movable_flap.py``
     - Nœud Clapet à volet mobile.

       *Réglages* : Diamètre (mm), Angle d'ouverture (deg, > 0), Rapport l/b (-), Corrections handbook (0 = non, 1 = oui), Multiplicateur de rugosité (0 = auto), Rapport de section a/b (0 = sans objet), Construction
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.MovableFlap``
     - :doc:`../004-hydraulic/clapet_volet`
   * - |ic_954| **Papillon rectangulaire**

       ``rect_butterfly_valve.py``
     - Nœud Papillon rectangulaire.

       *Réglages* : Diamètre hydraulique (mm), Angle de fermeture (deg, 0 = ouverte), Corrélation, Courbe 9.18 (1-3 plan mince, 4 biseauté)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.RectangularButterflyValve``
     - :doc:`../004-hydraulic/vanne_papillon`
   * - |ic_955| **Grille / tamis**

       ``screen_grid.py``
     - Nœud Grille / tamis.

       *Réglages* : Diamètre (mm), Fraction ouverte (0 à 1), Facteur de forme (-, « legacy » seul), Corrections handbook (0 = non, 1 = oui), Multiplicateur de rugosité (0 = auto), Rapport de section a/b (0 = sans objet), Diamètre du fil (mm ; 0 = inconnu, sans correction à bas Re), k0 état de surface (1,0 neuf / 1,3 courant / 2,1 soie), … (9 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.ScreenGrid``
     - :doc:`../004-hydraulic/grille_plaque`
   * - |ic_956| **Plaque perforée épaisse**

       ``thick_grid_plate.py``
     - Nœud Plaque perforée épaisse.

       *Réglages* : Diamètre (mm), Taux de vide f = F0/F1 (-), Épaisseur relative l/dh (-), lambda de frottement des perçages (-), Corrections handbook (0 = non, 1 = oui), Multiplicateur de rugosité (0 = auto), Rapport de section a/b (0 = sans objet), tau imposé (0 = calculé par le modèle)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.ThickGridPlate``
     - :doc:`../004-hydraulic/grille_plaque`
   * - |ic_962| **Serpentin**

       ``coil.py``
     - Nœud Serpentin (tube lisse enroulé, R0/D0 ≥ 3).

       *Réglages* : Diamètre hydraulique (mm), Rayon d'enroulement R0 (mm), Spires (0 = angle libre), Angle total si 0 spire (deg), Rugosité (mm), Rapport b0/a0 (section rectangulaire), Source lambda_el, Section
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.Coil``
     - :doc:`../004-hydraulic/serpentin`
   * - |ic_963| **Bâche (niveau variable)**

       ``tank.py``
     - Nœud Bâche / réservoir à niveau variable (2026-09-24).

       *Réglages* : Section de la bâche (m²), Niveau initial (m), Niveau bas d'alarme (m), Niveau haut d'alarme (m), Pression du ciel (bar abs), Courbe de volume (niveau m : volume m³, …) — vide = section, Débit soutiré imposé (kg/s), Débordement (simulation temporelle), … (9 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.network``, ``energysystemmodels.adapters.nodal_network``
     - :doc:`../013-simulation-temporelle/bache_niveau`, :doc:`../004-hydraulic/resolution_circuit`
   * - |ic_966| **Réducteur de pression aval (PRV)**

       ``prv.py``
     - Nœud Réducteur de pression aval (PRV).

       *Réglages* : Consigne : pression aval (bar abs), Kv grand ouvert (m³/h)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.network``
     - :doc:`../004-hydraulic/vannes_regulation_reseau`, :doc:`../004-hydraulic/resolution_circuit`
   * - |ic_967| **Maintien de pression amont (PSV)**

       ``psv.py``
     - Nœud Maintien de pression amont (PSV).

       *Réglages* : Consigne : pression amont (bar abs), Kv grand ouvert (m³/h)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.network``
     - :doc:`../004-hydraulic/vannes_regulation_reseau`, :doc:`../004-hydraulic/resolution_circuit`
   * - |ic_968| **Limiteur de débit (FCV)**

       ``fcv.py``
     - Nœud Limiteur de débit (FCV).

       *Réglages* : Consigne : débit maximal (m³/h), Kv grand ouvert (m³/h)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.network``
     - :doc:`../004-hydraulic/vannes_regulation_reseau`, :doc:`../004-hydraulic/resolution_circuit`
   * - |ic_969| **Brise-charge (PBV)**

       ``pbv.py``
     - Nœud Brise-charge (PBV) : perte de charge imposée.

       *Réglages* : Perte de charge imposée (kPa), Kv grand ouvert (m³/h)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.network``
     - :doc:`../004-hydraulic/vannes_regulation_reseau`, :doc:`../004-hydraulic/resolution_circuit`
   * - |ic_970| **Vanne à courbe de perte (GPV)**

       ``gpv.py``
     - Nœud Vanne à courbe de perte (GPV).

       *Réglages* : Débits de la courbe (m³/h), Pertes de charge de la courbe (m)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.network``
     - :doc:`../004-hydraulic/vannes_regulation_reseau`, :doc:`../004-hydraulic/resolution_circuit`
   * - |ic_971| **Émetteur (buse, sprinkler, fuite)**

       ``emitter.py``
     - Nœud Émetteur : buse, sprinkler ou fuite (Q = K·p^γ).

       *Réglages* : Facteur K (L/min/bar^γ, catalogue), Exposant γ (0,5 = orifice), Aire de l'orifice (mm²), Coefficient de débit Cd (-), Pression de rejet (bar abs), Loi de débit
     - 1 entrée(s) / 0 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.network``
     - :doc:`../004-hydraulic/vannes_regulation_reseau`, :doc:`../004-hydraulic/resolution_circuit`
   * - |ic_977| **Distributeur / Collecteur**

       ``manifold.py``
     - Nœud « Distributeur / Collecteur » à N piquages (10/11/2026).

       *Réglages* : Diamètre intérieur du collecteur (mm), Abscisses des piquages (m), Diamètre des piquages (mm, un ou un par piquage), Abscisse du raccord principal (m), Rugosité du collecteur (mm), Perte d'entrée par piquage ζ (-), Type, Modèle
     - 1 entrée(s) / 3 sortie(s), fluide
     - ``ThermodynamicCycles.Hydraulic.Manifold``
     - :doc:`../002-thermodynamic_cycles/collecteur_distributeur`
   * - |ic_978| **Charge thermique (atelier, émetteur)**

       ``thermal_load.py``
     - Nœud « Charge thermique » : un circuit vu du réseau (12/11/2026).

       *Réglages* : Kv du circuit (m³/h ; Q nominal / √Δp nominal en bar), Puissance prélevée (kW ; négative = apport), Chute de température (K ; négative = échauffement), Température de sortie (°C), UA de l'émetteur (kW/K), Température ambiante (°C), Scène de branche pour calage (.json, vide = aucune), Consigne thermique
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.network``, ``energysystemmodels.adapters.nodal_network``, ``energysystemmodels.adapters.branch_equivalent``
     - :doc:`../004-hydraulic/resolution_circuit`, :doc:`../004-hydraulic/pompe_reseau`
   * - |ic_979| **TAValveOptim (réglage des vannes TA)**

       ``ta_valve_optim.py``
     - Nœud « TAValveOptim » : réglage CONSEILLÉ des vannes d'équilibrage TA (12/11/2026).

       *Réglages* : Tolérance sur le débit visé (%), Vitesse visée d'une vanne sans débit visé (m/s ; 0 = vanne ignorée), ΔT visé d'une vanne sans ΔT visé, en cible thermique (K ; 0 = vanne ignorée), Pas de réglage du volant (tours ; 0 = sans arrondi), Perte minimale d'une vanne de circuit (kPa), Calcul, Cible des vannes, Si un circuit manque de pression
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.TAValveOptim``, ``energysystemmodels.adapters.legacy_pyqt``, ``energysystemmodels.adapters.nodal_network``
     - —

Séparation
----------

Libellé de la palette : « Operations de separation » — 12 nœud(s).

.. list-table::
   :header-rows: 1
   :widths: 22 34 16 16 12

   * - Nœud
     - Rôle et réglages
     - Ports
     - Modèle enveloppé
     - Documenté dans
   * - |ic_370| **Séparateur liq/vap**

       ``separator.py``
     - Nœud Séparateur liquide/vapeur (Separator_Simple).
     - 1 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Fittings.Separator_Simple``
     - :doc:`../002-thermodynamic_cycles/raccords_fittings`
   * - |ic_380| **Ballon de flash**

       ``flash_tank.py``
     - Nœud Ballon de flash (FlashTank) : détente vers P_flash -> vapeur + liquide.

       *Réglages* : Pression de flash (bar)
     - 1 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.FlashTank.FlashTank``
     - :doc:`../002-thermodynamic_cycles/melangeur_flash_stockage`
   * - |ic_790| **Évaporateur multi-effet**

       ``multi_effect_evaporator.py``
     - Nœud Évaporateur multi-effet (MultiEffectEvaporator).

       *Réglages* : Débit alimentation (kg/s), Fraction soluté entrée (0-1), Fraction soluté concentrat (0-1), Nombre d'effets, Pression vapeur vive (bar), Pression évaporation (bar), Chaleur massique produit (kJ/kg·K), T° alimentation (°C), … (13 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.MultiEffectEvaporator.MultiEffectEvaporator``
     - :doc:`../002-thermodynamic_cycles/dessalement_evaporation`
   * - |ic_800| **Osmose inverse**

       ``reverse_osmosis.py``
     - Nœud Osmose inverse (ReverseOsmosis) — dessalement.

       *Réglages* : Débit perméat (kg/s), Taux de conversion (0-1), Salinité alimentation (g/L), Salinité perméat (g/L), Température (°C), Coeff. van't Hoff (-), Pression appliquée (bar), Rendement pompe HP (-), … (11 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.ReverseOsmosis.ReverseOsmosis``
     - :doc:`../002-thermodynamic_cycles/dessalement_evaporation`
   * - |ic_810| **Dessalement MSF**

       ``msf.py``
     - Nœud MSF — dessalement flash multi-étagé (Multi-Stage Flash).

       *Réglages* : Distillat visé (kg/s), Nombre d'étages, T° tête de saumure (°C), T° basse (°C), Chaleur massique saumure (kJ/kg·K), Efficacité par étage (-), Pression flash réf. (bar), Latente vapeur vive eff. (kJ/kg)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.MSF.MSF``
     - :doc:`../002-thermodynamic_cycles/dessalement_evaporation`
   * - |ic_880| **Générateur (désorbeur)**

       ``desorber.py``
     - Noeud Desorber (generateur) d'une machine a absorption -- tout couple.

       *Réglages* : T° générateur (°C), Pression condenseur (kPa), Couple
     - 1 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.AbsorptionChiller.WorkingPairs``, ``ThermodynamicCycles.Desorber.Desorber``
     - :doc:`../002-thermodynamic_cycles/absorption_froid_negatif`, :doc:`../002-thermodynamic_cycles/froid_absorption`
   * - |ic_890| **Absorbeur**

       ``absorber.py``
     - Noeud Absorber d'une machine a absorption -- tout couple.

       *Réglages* : T° absorbeur (°C), Pression évaporateur (kPa), Couple
     - 2 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.AbsorptionChiller.WorkingPairs``, ``ThermodynamicCycles.Absorber.Absorber``
     - :doc:`../002-thermodynamic_cycles/absorption_froid_negatif`, :doc:`../002-thermodynamic_cycles/froid_absorption`
   * - |ic_961| **Flash multi-constituants**

       ``multicomponent_flash.py``
     - Nœud Ballon de flash MULTI-CONSTITUANTS (équilibre liquide-vapeur à T et P).

       *Réglages* : Coefficients K (espece:K, ...), T du flash (C), modes CoolProp, Debit molaire d'alimentation (0 = deduit), Masses molaires kg/mol (espece:M, ...), Source des K, Test de stabilite (Michelsen, modes CoolProp)
     - 1 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.FlashTank.MulticomponentFlash``, ``ThermodynamicCycles.FlashTank.rachford_rice``, ``ThermodynamicCycles.FlashTank.coolprop_eos``
     - :doc:`../002-thermodynamic_cycles/melangeur_flash_stockage`
   * - |ic_973| **Pompe de solution**

       ``absorption_solution.py``
     - Pompe, détendeur et bouclage de SOLUTION d'une machine à absorption.

       *Réglages* : Pression de refoulement (kPa), Rendement (-) -- 1 = pompe réversible
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.AbsorptionChiller.WorkingPairs``, ``ThermodynamicCycles.AbsorptionChiller.LiBrH2O``
     - :doc:`../002-thermodynamic_cycles/absorption_froid_negatif`, :doc:`../002-thermodynamic_cycles/froid_absorption`
   * - |ic_974| **Détendeur de solution**

       ``absorption_solution.py``
     - Pompe, détendeur et bouclage de SOLUTION d'une machine à absorption.

       *Réglages* : Pression aval (kPa)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.AbsorptionChiller.WorkingPairs``, ``ThermodynamicCycles.AbsorptionChiller.LiBrH2O``
     - :doc:`../002-thermodynamic_cycles/absorption_froid_negatif`, :doc:`../002-thermodynamic_cycles/froid_absorption`
   * - |ic_984| **Colonne de distillation (méthode courte)**

       ``shortcut_column.py``
     - Nœud Colonne de distillation (méthode courte Fenske-Underwood-Gilliland).

       *Réglages* : Alimentation, fractions molaires (noms CoolProp), Clé légère, Clé lourde, Récupération clé légère au distillat (-), Récupération clé lourde au résidu (-), Débit d'alimentation (kg/s), Pression de colonne (bar), État thermique de l'alimentation q (-), … (10 au total)
     - aucun port matière ; prise de signal
     - ``Distillation.ShortcutColumn``
     - :doc:`../002-thermodynamic_cycles/separation`
   * - |ic_985| **Aération biologique STEP**

       ``wastewater_aeration.py``
     - Nœud « Aération biologique STEP » (autonome, sans port fluide).

       *Réglages* : Équivalents-habitants (EH), DBO5 (g/EH/j), NTK (g/EH/j), Charge massique Cm (kgDBO5/kgMVS/j), a' (kgO2/kgDBO5), b' (kgO2/kgMVS/j), Taux de nitrification du NTK (-), SOTE par mètre d'immersion (-/m), … (17 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.WastewaterAeration.WastewaterAeration``
     - :doc:`../002-thermodynamic_cycles/separation`

Échange thermique
-----------------

Libellé de la palette : « Echange thermique » — 24 nœud(s).

.. list-table::
   :header-rows: 1
   :widths: 22 34 16 16 12

   * - Nœud
     - Rôle et réglages
     - Ports
     - Modèle enveloppé
     - Documenté dans
   * - |ic_110| **Evaporateur**

       ``evaporator.py``
     - Nœud Évaporateur : évaporation avec surchauffe imposée.

       *Réglages* : surchauffe, T d'évaporation (°C), Pression d'évaporation (bar), Pression d'évaporation
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Evaporator.Evaporator``
     - :doc:`../002-thermodynamic_cycles/condenseur_evaporateur`, :doc:`../002-thermodynamic_cycles/chiller`
   * - |ic_120| **Désurchauffeur**

       ``desuperheater.py``
     - Nœud Désurchauffeur : refroidit la vapeur surchauffée jusqu'à saturation.
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Desuperheater.Desuperheater``
     - :doc:`../002-thermodynamic_cycles/chiller`, :doc:`../002-thermodynamic_cycles/echangeurs`
   * - |ic_130| **Condenseur**

       ``condenser.py``
     - Nœud Condenseur : condensation avec sous-refroidissement imposé.

       *Réglages* : subcooling
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Condenser.Condenser``
     - :doc:`../002-thermodynamic_cycles/condenseur_evaporateur`, :doc:`../002-thermodynamic_cycles/chiller`
   * - |ic_160| **Heater_Cooler**

       ``Simple_HEX.py``
     - Nœud Heater_Cooler (Simple_HEX) : échangeur mono-flux qui amène le fluide à une température cible avec une perte de charge imposée.

       *Réglages* : Perte de pression (bar), Temp. cible (°C), Puissance imposée (kW), Taux de charge u (0-1), charge partielle, Puissance nominale (kW), charge partielle, Consigne
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.HEX.SingleStreamBalanceSetpointHEX``, ``ThermodynamicCycles.Combustion.NG_Boiler_Efficiency_EN1295X``
     - :doc:`../002-thermodynamic_cycles/echangeurs`, :doc:`../002-thermodynamic_cycles/ng_boiler_efficiency`
   * - |ic_300| **Échangeur mono-canal**

       ``onecanal_hex.py``
     - Nœud Échangeur mono-canal (OneCanal_HEX) contre une paroi à T° imposée.

       *Réglages* : Coeff global U (W/m²K), Surface A (m²), T° paroi (°C), Itérations maximales, Tolérance température (K)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.HEX.SingleStreamSurfaceDesignHEX``
     - :doc:`../002-thermodynamic_cycles/echangeurs`
   * - |ic_390| **Échangeur ε-NUT**

       ``nut_hex.py``
     - Nœud Échangeur ε-NUT (NUT_HEX) : UA imposé -> températures de sortie.

       *Réglages* : Conductance UA (W/K), Perte de charge côté 1 (bar), Perte de charge côté 2 (bar), Encrassement chaud R_f (K/W), Encrassement froid R_f (K/W), Double tube : Ø intérieur du tube (mm), Double tube : Ø extérieur du tube (mm), Double tube : Ø intérieur de la calandre (mm), … (23 au total)
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.HEX``, ``HeatTransfer.DoublePipe``, ``HeatTransfer.PlateVDI``
     - :doc:`../002-thermodynamic_cycles/echangeurs`, :doc:`../002-thermodynamic_cycles/echangeur_calandre`
   * - |ic_400| **Échangeur DTLM**

       ``dtlm_hex.py``
     - Nœud Échangeur DTLM (DTLM_HEX) : températures de sortie imposées -> UA.

       *Réglages* : T° sortie chaud (°C), T° sortie froid (°C), Perte de charge côté 1 (bar), Perte de charge côté 2 (bar)
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.HEX``
     - :doc:`../002-thermodynamic_cycles/echangeurs`, :doc:`../002-thermodynamic_cycles/echangeur_calandre`
   * - |ic_410| **Échangeur au pincement**

       ``pinch_hex.py``
     - Nœud Échangeur au pincement (Pinch_Monophasic_HEX) : pincement imposé -> surface.

       *Réglages* : Coeff global U (W/m²K), Pincement ΔTmin (K), Localisation pincement
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.HEX``
     - :doc:`../002-thermodynamic_cycles/echangeur_pincement`, :doc:`../002-thermodynamic_cycles/echangeurs`
   * - |ic_495| **Echangeur discretise**

       ``discretized_hex.py``
     - Noud Echangeur discretise (contre-courant) : UA et N imposes -> sorties.

       *Réglages* : Coeff global U (W/m2K), Surface A (m2), Nombre de noeuds N (-), Iterations max (-), Tolerance (K), Doublements de N si le tir echoue (-)
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.HEX.TwoStreamDiscretizedCounterflowHEX``
     - :doc:`../002-thermodynamic_cycles/echangeurs`
   * - |ic_505| **Échangeur à calandre (Kern)**

       ``shell_tube_hex.py``
     - Nœud Échangeur à calandre (Kern) : la GÉOMÉTRIE donne UA, Q et les deux ΔP.

       *Réglages* : Calandre D ext (mm), Epaisseur calandre (mm), Nombre de chicanes (-), Coupe de chicane (-), Pas des chicanes (mm, 0 = deduit), Nombre de tubes (-), Tube D ext (mm), Epaisseur tube (mm), … (15 au total)
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.HEX``
     - :doc:`../002-thermodynamic_cycles/echangeurs`, :doc:`../002-thermodynamic_cycles/echangeur_calandre`
   * - |ic_704| **Évaporateur segmenté (tubes)**

       ``segmented_evaporator.py``
     - Nœud Évaporateur segmenté : évaporateur à tubes dimensionné par segments.

       *Réglages* : Diamètre intérieur d_i (mm), Diamètre extérieur d_o (mm), Longueur d'un tube L (m), Nombre de tubes en parallèle (-), Conductivité de la paroi (W/m.K), h côté secondaire (W/m2K), F_fl Kandlikar (0 = Table 4), Nombre de segments N (-), … (11 au total)
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.HEX.SegmentedTubeEvaporator``
     - :doc:`../002-thermodynamic_cycles/chiller`, :doc:`../002-thermodynamic_cycles/echangeur_tubes_segmentes`
   * - |ic_705| **Condenseur segmenté (tubes)**

       ``segmented_condenser.py``
     - Nœud Condenseur segmenté : condenseur à tubes dimensionné par segments.

       *Réglages* : Diamètre intérieur d_i (mm), Diamètre extérieur d_o (mm), Longueur d'un tube L (m), Nombre de tubes en parallèle (-), Conductivité de la paroi (W/m.K), h côté secondaire (W/m2K), Nombre de segments N (-), Itérations max du tir (-), … (12 au total)
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.HEX.SegmentedTubeCondenser``
     - :doc:`../002-thermodynamic_cycles/echangeur_tubes_segmentes`
   * - |ic_706| **Aéroréfrigérant (dimensionnement)**

       ``air_cooler_design.py``
     - Nœud Aéroréfrigérant (dimensionnement) : nombre de baies, surface ailetée, ventilation et puissance électrique d'un aéroréfrigérant sec.

       *Réglages* : T sortie fluide visée (°C), U (W/m².K, 0 = tableau 4), Nombre de rangs (0 = tableau 5), Largeur de baie (m), Longueur de tube (m), Longueur de tube max (m), Faisceaux par baie (-), Diamètre extérieur des tubes (mm), … (19 au total)
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.HEX.AirCoolerDesignHEX``
     - :doc:`../002-thermodynamic_cycles/aerorefrigerant`, :doc:`../002-thermodynamic_cycles/echangeurs`
   * - |ic_707| **Ligne vapeur**

       ``steam_line.py``
     - Nœud Ligne vapeur : conduite de vapeur calorifugée avec purgeurs.

       *Réglages* : Diamètre intérieur (mm), Diamètre extérieur du tube (mm), Longueur (m), Conductivité du tube (W/m.K), Épaisseur d'isolant (mm, 0 = nue), Conductivité de l'isolant (W/m.K), Température ambiante (°C), h intérieur (W/m²K, 0 = négligé), … (16 au total)
     - 1 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.SteamLine``
     - :doc:`../004-hydraulic/perte_pression_lineaire`
   * - |ic_709| **Purgeur de vapeur**

       ``steam_trap.py``
     - Nœud Purgeur de vapeur (en ligne) : entrée 0 = vapeur humide ; sortie 0 = vapeur sèche qui continue ; sortie 1 = purge (condensat + fuite de vapeur vive si le purgeur est défaillant), à la pression du retour condensat.

       *Réglages* : Pression du retour condensat (bar abs), Diamètre de l'orifice (mm), Part de l'orifice ouverte (fuite partielle), Prix de la vapeur (€/t, 0 = non chiffré), État du purgeur, Estimation de fuite (Taplin)
     - 1 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.SteamTrap``
     - :doc:`../002-thermodynamic_cycles/raccords_fittings`
   * - |ic_711| **Ballon tampon (dynamique)**

       ``buffer_tank_dyn.py``
     - Nœud Ballon tampon (dynamique) : ''FlashTank.FlashTankDynamique''.

       *Réglages* : Volume (m³), Pression initiale (bar abs), Température initiale (°C), Humidité relative initiale (%) / titre (fluide pur), Soutirage haut = appel du réseau (kg/s), Purge basse (kg/s, limitée au condensat présent), UA paroi (W/K, 0 = adiabatique), Température ambiante (°C), … (10 au total)
     - 1 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.FlashTank.FlashTankDynamique``
     - :doc:`../002-thermodynamic_cycles/melangeur_flash_stockage`
   * - |ic_720| **Sonde géothermique**

       ``borehole_hex.py``
     - Nœud Sonde géothermique (BoreholeHeatExchanger) : échange avec le sol par source linéaire infinie (ILS).

       *Réglages* : Longueur sonde (m), Diffusivité sol α (mm²/s), Rayon de forage (mm), Limite de T fluide moyenne (°C), dimensionnement, Puissance (kW, <0 extraction), dimensionnement, T° sol non perturbé (°C), Conductivité sol λ (W/m.K), Résistance de forage Rb (m.K/W), … (11 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.BoreholeHeatExchanger.BoreholeHeatExchanger``
     - :doc:`../002-thermodynamic_cycles/geothermie_solaire`
   * - |ic_730| **Tour de refroidissement**

       ``cooling_tower.py``
     - Nœud Tour de refroidissement (CoolingTower) : rejet de chaleur de l'eau vers l'air par évaporation (méthode de Merkel).

       *Réglages* : T° eau froide visée (°C), T° bulbe humide air (°C), Rapport L/G (-), Caractéristique C (rating) (-), Exposant n (rating, ASHRAE -0,55..-0,65), Mode
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.CoolingTower.CoolingTower``
     - :doc:`../002-thermodynamic_cycles/ejecteur_tour_refroidissement`
   * - |ic_770| **Capteur solaire thermique**

       ``solar_collector.py``
     - Nœud Capteur solaire thermique (SolarThermalCollector) : rendement selon la norme EN ISO 9806 (η0, a1, a2).

       *Réglages* : Surface capteur (m²), Rendement optique η0 (-), Coeff. a1 (W/m².K), Coeff. a2 (W/m².K²), Éclairement G (W/m²), T° ambiante (°C), Modificateur d'angle Kθ (-), Température de référence
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.SolarThermalCollector.SolarThermalCollector``
     - :doc:`../002-thermodynamic_cycles/geothermie_solaire`
   * - |ic_900| **Échangeur de solution (SHE)**

       ``solution_hex.py``
     - Noeud SolutionHEX (echangeur de solution SHE) d'une machine a absorption -- tout couple.

       *Réglages* : Efficacité (-), Couple, Méthode
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.AbsorptionChiller.WorkingPairs``, ``ThermodynamicCycles.SolutionHEX.SolutionHEX``
     - :doc:`../002-thermodynamic_cycles/absorption_froid_negatif`, :doc:`../002-thermodynamic_cycles/froid_absorption`
   * - |ic_964| **Évapocondenseur**

       ``evapocondenser.py``
     - Nœud Évapocondenseur : échangeur frigorifique à bilan enthalpique sous pincement.

       *Réglages* : Pincement ΔTmin (K), Perte de charge côté 1 (bar), Points de contrôle du profil (-), Coeff global U, pour la surface (W/m²K)
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.HEX``
     - :doc:`../002-thermodynamic_cycles/echangeurs`, :doc:`../002-thermodynamic_cycles/echangeur_calandre`
   * - |ic_981| **Paroi composite**

       ``composite_wall.py``
     - Nœud « Paroi composite » (autonome, sans port fluide).

       *Réglages* : Couches (épaisseur mm / λ ou matériau ; …), de l'extérieur vers l'intérieur, Température côté intérieur Ti (°C), Température de l'air extérieur Te (°C), Surface A (m²), Convection côté Ti, hi (W/m².K), Convection côté Te, he (W/m².K), Heures de fonctionnement (h/an ; 0 = sans énergie annuelle)
     - aucun port matière ; prise de signal
     - ``HeatTransfer.CompositeWall``
     - :doc:`../001-heat_transfer/composite_wall_heat_transfer`, :doc:`../001-heat_transfer/convection_vent`
   * - |ic_987| **Élément thermique**

       ``thermal_network.py``
     - Nœuds du réseau thermique : « Élément thermique » (op 987) et « Limite thermique » (op 988), reliés par des sockets de CHALEUR (type 7).

       *Réglages* : Épaisseur (mm), Conductivité λ (W/m.K ; ignorée si matériau), Matériau (CompositeWall, facultatif), Aire (m²), Diamètre intérieur (mm), Diamètre extérieur (mm), Longueur (m), Coefficient h (W/m².K), … (18 au total)
     - 0 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``HeatTransfer.ThermalNetwork``
     - :doc:`../001-heat_transfer/reseau_thermique`, :doc:`../001-heat_transfer/convection_vent`
   * - |ic_988| **Limite thermique**

       ``thermal_network.py``
     - Nœuds du réseau thermique : « Élément thermique » (op 987) et « Limite thermique » (op 988), reliés par des sockets de CHALEUR (type 7).

       *Réglages* : Température (°C), Flux entrant dans le réseau (W), Condition
     - 0 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``HeatTransfer.ThermalNetwork``
     - :doc:`../001-heat_transfer/reseau_thermique`, :doc:`../001-heat_transfer/convection_vent`

Réacteurs
---------

Libellé de la palette : « Reacteurs » — 6 nœud(s).

.. list-table::
   :header-rows: 1
   :widths: 22 34 16 16 12

   * - Nœud
     - Rôle et réglages
     - Ports
     - Modèle enveloppé
     - Documenté dans
   * - |ic_610| **Combusteur**

       ``combustor.py``
     - Nœud Chambre de combustion (Gas Turbine Combustor).

       *Réglages* : Débit combustible (kg/s ; ignoré si combustible relié), PCI combustible (MJ/kg), Rendement combustion (-), Refroidissement (kW), Composition du combustible (facultatif, ex. CH4:0.95, N2:0.05), Air stœchiométrique saisi (kg/kg, 0 = calculé ou sans garde)
     - 2 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.GasTurbine.Combustor``
     - :doc:`../002-thermodynamic_cycles/combustion_moteurs`
   * - |ic_740| **Électrolyseur**

       ``electrolyzer.py``
     - Nœud Électrolyseur (Electrolyzer) : production d'hydrogène à partir d'électricité.

       *Réglages* : Puissance électrique (kW), Rendement HHV (-), Tension de cellule (V), Nombre de cellules (-), Rendement faradique (-), T° sortie H2 (°C), Pression sortie H2 (bar), Point de fonctionnement
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Electrolyzer.Electrolyzer``
     - :doc:`../002-thermodynamic_cycles/hydrogene_piles`
   * - |ic_750| **Pile à combustible**

       ``fuel_cell.py``
     - Nœud Pile à combustible (FuelCell) : production d'électricité à partir d'hydrogène.

       *Réglages* : Débit H2 (kg/h), Puissance électrique visée (kW), Rendement HHV (-), Tension de cellule (V), T° sortie eau (°C), Pression sortie (bar), Donnée, Point de fonctionnement
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.FuelCell.FuelCell``
     - :doc:`../002-thermodynamic_cycles/hydrogene_piles`
   * - |ic_820| **Reformage vapeur (H2)**

       ``reformer.py``
     - Nœud Reformer — reformage vapeur du méthane (SMR), production d'hydrogène.

       *Réglages* : Débit méthane (kg/s), Débit molaire CH4 (mol/s, 0 = débit massique), Rapport vapeur/carbone (-), Taux conversion CH4 (0-1), Fraction CO déplacée WGS (0-1), T° réacteur (°C), Équilibre WGS à T, Calcul de l'équilibre WGS, … (9 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Reformer.Reformer``
     - :doc:`../002-thermodynamic_cycles/hydrogene_piles`
   * - |ic_821| **Réacteur d'équilibre (Gibbs)**

       ``gibbs_reactor.py``
     - Nœud Réacteur de Gibbs : équilibre chimique par minimisation de l'énergie de Gibbs (équivalent RGibbs), calcul délégué à Cantera.

       *Réglages* : Alimentation, fractions molaires (noms Cantera), Produits possibles (vide = tout le mécanisme), Débit d'alimentation (kg/s), Pression (bar), T de sortie, mode T imposée (K), T d'alimentation, mode adiabatique (K), Mode
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.GibbsReactor.GibbsReactor``
     - :doc:`../002-thermodynamic_cycles/combustion_moteurs`
   * - |ic_941| **Oxy-combustion**

       ``oxy_combustion.py``
     - Nœud Oxy-combustion — combustion sous oxygène pur avec recyclage de fumées.

       *Réglages* : Débit combustible (kg/s), Débit molaire combustible (mol/s, 0 = débit massique), Formule C,H,O (vide = table du combustible), PCI molaire (kJ/mol, 0 = table du combustible), Excès d'O2 (-), CO2 recyclé (kg/s), H2O recyclée (kg/s), T° oxydant/diluant (°C), … (10 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.OxyCombustion.OxyCombustion``
     - :doc:`../002-thermodynamic_cycles/combustion_moteurs`

Production d'utilité
--------------------

Libellé de la palette : « Production d'utilite » — 17 nœud(s).

.. list-table::
   :header-rows: 1
   :widths: 22 34 16 16 12

   * - Nœud
     - Rôle et réglages
     - Ports
     - Modèle enveloppé
     - Documenté dans
   * - |ic_510| **Chaudière GN**

       ``ng_boiler.py``
     - Nœud Chaudière gaz naturel (EN12952/EN12953).

       *Réglages* : T° sortie eau (°C), T° fumées (°C), O2 mesuré sec (%), CO fumées (ppm), Débit GN (Nm3/h, 0=auto), T° ambiante (°C), Humidité relative (%), Pression atm (mbar), … (14 au total)
     - 1 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Combustion.NG_Boiler_Efficiency_EN1295X``
     - :doc:`../002-thermodynamic_cycles/ng_boiler_efficiency`, :doc:`../002-thermodynamic_cycles/pertes_cycle`
   * - |ic_511| **Chaudière électrique**

       ``electric_boiler.py``
     - Nœud « Chaudière électrique » (op 511) : 1 entrée / 1 sortie d'eau.

       *Réglages* : Temp. cible (°C), Puissance utile imposée (kW), Puissance électrique max (kW, constructeur), Rendement (-, constructeur), Puissance électrique min (kW ; 0 = modulation complète), Temps de réponse 0 → P_max (s, constructeur), Perte de pression (bar), Consigne, … (9 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.ElectricBoiler.ElectricBoiler``
     - :doc:`../002-thermodynamic_cycles/chaudiere_electrique`
   * - |ic_701| **Compensation d'un moteur**

       ``motor_pf_compensation.py``
     - Nœud « Compensation d'un moteur » (op 701, autonome, sans port).

       *Réglages* : Courant nominal (A), cos φ nominal (-), Tension (V), cos φ visé (0 = limite tan φ ≤ 0,5), Qc imposé (kVAr, 0 = valeur normalisée), Gamme de condensateurs, Réseau
     - aucun port matière ; prise de signal
     - ``Electrical.MotorPFCompensation``
     - :doc:`../012-electrical/index`
   * - |ic_702| **Pertes de transformateur**

       ``transformer_balance.py``
     - Nœud « Pertes de transformateur » (op 702, autonome, sans port).

       *Réglages* : Puissance nominale S_n (kVA), Pertes à vide P0 (kW), Pertes en charge Pcc (kW), Tension de court-circuit Ucc (%), Courant à vide I0 (%), Charge totale S_ch (kVA), Transformateurs en parallèle (-), Heures en charge par an (h), … (12 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``Electrical.TransformerEnergyBalance``
     - :doc:`../012-electrical/index`
   * - |ic_710| **Machine à absorption**

       ``absorption_chiller.py``
     - Nœud Machine à absorption (AbsorptionChiller) : froid produit à partir de chaleur motrice (LiBr/H2O).

       *Réglages* : T° évaporateur / froid (°C), T° condenseur (°C), T° absorbeur (°C), T° générateur / moteur (°C), Rendement 2nd principe (-), COP imposé (-, 0 = déduit de η_II), Puissance frigorifique (kW)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.AbsorptionChiller.AbsorptionChiller``
     - :doc:`../002-thermodynamic_cycles/froid_absorption`
   * - |ic_714| **Groupe froid à charge partielle**

       ``chiller_part_load.py``
     - Nœud « Groupe froid à charge partielle » (op 714, autonome, sans port).

       *Réglages* : Courbe : charges (%), Courbe : puissances (%), Seuil de modulation (PLR, arrêt en dessous), EER nominal (donnée machine), Capacité nominale (kW), Demande de froid (kW), Auxiliaires fixes (kW), Auxiliaires proportionnels (kW à 100 %)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.ChillerPerf.part_load``
     - :doc:`../002-thermodynamic_cycles/groupe_froid_charge_partielle`
   * - |ic_715| **Pouvoir calorifique du gaz naturel**

       ``ng_heating_value.py``
     - Nœud « Pouvoir calorifique du gaz naturel » (op 715, autonome, sans port).

       *Réglages* : Composition molaire (formule=fraction), Constantes
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Combustion.NG_Heating_Value``
     - :doc:`../002-thermodynamic_cycles/ng_heating_value`
   * - |ic_716| **Givrage d'une plaque froide**

       ``frost_plate.py``
     - Nœud « Givrage d'une plaque froide » (op 716, autonome, sans port).

       *Réglages* : T° air (°C), Humidité absolue air (g/kg as), Vitesse d'air (m/s), Longueur de plaque (m), Largeur de plaque (m), T° paroi froide (°C), Durée (min), Pas de temps (s), … (10 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Frost.CroissanceDuGivre``, ``ThermodynamicCycles.Frost.Air``
     - :doc:`../002-thermodynamic_cycles/givrage`
   * - |ic_983| **Production PV**

       ``pv_production.py``
     - Nœud « Production PV » (op 983, autonome, sans port fluide).

       *Réglages* : Site, Latitude (°), Longitude (°), Altitude (m), Fuseau horaire (ex. Etc/GMT-1), Azimut (°, 180 = plein sud), Inclinaison (°), Module (base Sandia de pvlib), … (21 au total)
     - aucun port matière ; prise de signal
     - ``PV.ProductionElectriquePV``
     - :doc:`../009-pv-solaire/index`
   * - |ic_989| **Générateur PV**

       ``pv_generateur.py``
     - Nœud « Générateur PV » (op 989) : modules en série × chaînes en parallèle.

       *Réglages* : Module Sandia (vide = saisie directe), Modules par chaîne, Chaînes en parallèle, Tension à vide module (V, si saisie), Résistance série module (Ω, si saisie), Puissance disponible (kVA, 0 = non limitée), Puissance appelée si l'entrée est libre (kVA)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``PV.Electrique``
     - :doc:`../009-pv-solaire/index`
   * - |ic_990| **Onduleur**

       ``pv_onduleur.py``
     - Nœud « Onduleur » (op 990) : conversion continu → alternatif.

       *Réglages* : Rendement continu → alternatif (-)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``PV.Electrique``
     - :doc:`../009-pv-solaire/index`
   * - |ic_991| **Stockage électrique**

       ``pv_stockage.py``
     - Nœud « Stockage électrique » (op 991) : batterie vue d'un nœud.

       *Réglages* : Capacité (kWh), État de charge initial (-), État de charge mini (-), État de charge maxi (-), Puissance de charge max (kW), Puissance de décharge max (kW, 0 = idem charge), Rendement aller-retour (-), Pas de temps (h), … (9 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``PV.Electrique``
     - :doc:`../009-pv-solaire/index`
   * - |ic_992| **Nœud électrique**

       ``pv_noeud.py``
     - Nœud « Nœud électrique » (op 992) : jonction à somme de courants.
     - 2 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``PV.Electrique``
     - :doc:`../009-pv-solaire/index`
   * - |ic_993| **Charges du site**

       ``pv_utilisation.py``
     - Nœud « Charges du site » (op 993) : utilisation de l'électricité produite.

       *Réglages* : Puissance active appelée (kW), Facteur de puissance (-)
     - 1 entrée(s) / 0 sortie(s), fluide ; prise de signal
     - ``PV.Electrique``
     - :doc:`../009-pv-solaire/index`
   * - |ic_994| **Réseau**

       ``pv_reseau.py``
     - Nœud « Réseau » (op 994) : injection ou soutirage au réseau public.

       *Réglages* : Échange si l'entrée est libre (kVA, + injecté)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``PV.Electrique``
     - :doc:`../009-pv-solaire/index`
   * - |ic_998| **Groupe froid (Gordon & Ng)**

       ``chiller_gordon_ng.py``
     - Nœud Groupe froid (Gordon & Ng) : COP et puissance électrique d'un groupe à pistons selon sa charge et les températures d'eau, à trois paramètres.

       *Réglages* : Puissance frigorifique (kW), T sortie eau glacée (°C), T entrée eau condenseur (°C), A0, mode saisi (kW), A1, mode saisi (kW/K), A2, mode saisi (kW), Groupe (Table II de l'article), Refuser hors domaine de l'article
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.ChillerPerf.gordon_ng``
     - :doc:`../002-thermodynamic_cycles/chiller`
   * - |ic_999| **Groupe froid raccordé (eau / air)**

       ``secondary_chiller.py``
     - Nœud Groupe froid raccordé (eau / air) : le cycle frigorifique ''Chiller'' relié à ses fluides secondaires par quatre ports.

       *Réglages* : Consigne de sortie du fluide froid (°C), Approche évaporateur (K), Approche condenseur (K), Surchauffe (K), Sous-refroidissement (K), Rendement isentropique (-), Itérations max sur T condensation (-), Tolérance sur T condensation (K), … (9 au total)
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.ChillerPerf.secondary_chiller``
     - :doc:`../002-thermodynamic_cycles/chiller`

Machines tournantes
-------------------

Libellé de la palette : « Machines tournantes » — 18 nœud(s).

.. list-table::
   :header-rows: 1
   :widths: 22 34 16 16 12

   * - Nœud
     - Rôle et réglages
     - Ports
     - Modèle enveloppé
     - Documenté dans
   * - |ic_90| **Compresseur**

       ``compressor.py``
     - Nœud Compresseur : compression jusqu'à une pression de refoulement cible.

       *Réglages* : pression de ref (bar), T de condensation (°C), mode « T de condensation », refoidissement cible (°C), Rendement isentropique, Rendement polytropique (si choisi), Étages d'intégration polytropique, Compresseur refroidi, Rendement, … (10 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Compressor.Compressor``
     - :doc:`../002-thermodynamic_cycles/compressor`, :doc:`../002-thermodynamic_cycles/chiller`
   * - |ic_100| **Compresseur volumetrique**

       ``compressor_m.py``
     - Nœud Compresseur (modèle « m ») : rendements isentropique/volumétrique asymptotiques (K1, K2, K3 ou eta_lim/eta_max/t_max) et cylindrée imposée.

       *Réglages* : pression de ref (bar), refoidissement cible (°C), K1, K2, K3, eta_lim, eta_max, t_max, … (17 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.saisie``, ``ThermodynamicCycles.Compressor.Compressor_m``
     - :doc:`../002-thermodynamic_cycles/compressor`
   * - |ic_140| **Détendeur**

       ``expansion_valve.py``
     - Nœud Détendeur : détente isenthalpique vers une basse pression imposée.

       *Réglages* : basse pression (bar)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Expansion_Valve.Expansion_Valve``
     - :doc:`../002-thermodynamic_cycles/detente_distributeurs`, :doc:`../002-thermodynamic_cycles/chiller`
   * - |ic_150| **Turbine**

       ``turbine.py``
     - Nœud Turbine : détente jusqu'à une basse pression avec rendement isentropique.

       *Réglages* : pression de ref (bar), Rendement isentropique, Rendement polytropique (si choisi), Étages d'intégration polytropique, Rendement
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Turbine.Turbine``
     - :doc:`../002-thermodynamic_cycles/turbine`
   * - |ic_260| **Pompe**

       ``pump.py``
     - Nœud Pompe — modèle UNIQUE (ThermodynamicCycles.Pump.Pump).

       *Réglages* : Pression refoulement (bar), Puissance hydraulique (kW), Débits courbe (m³/h), HMT courbe (m), Rendements courbe (-), Fréquence de fonctionnement (Hz), Fréquence nominale, celle de la courbe (Hz), Fréquence minimale admise (Hz, 0 = non renseignée), … (24 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.saisie``, ``ThermodynamicCycles.Pump.Pump``, ``ThermodynamicCycles.Pump.pump_hydraulics``
     - :doc:`../002-thermodynamic_cycles/pompe`, :doc:`../004-hydraulic/index`
   * - |ic_290| **Compresseur volumétrique**

       ``volumetric_compressor.py``
     - Nœud Compresseur volumétrique (VolumetricCompressor).

       *Réglages* : Pression refoulement (bar), Rendement volumétrique, Rendement isentropique, Cylindrée (m³), Fréquence rotor (Hz), Rapport volumétrique interne (0 = clapets)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Compressor.VolumetricCompressor``
     - :doc:`../002-thermodynamic_cycles/compressor`
   * - |ic_291| **Compresseur à pistons (Winandy)**

       ``recip_compressor_winandy.py``
     - Nœud Compresseur à pistons semi-empirique (Winandy) : débit, puissance et température de refoulement à toute charge et toute vitesse, à ports fluides.

       *Réglages* : Pression de refoulement (bar), Vitesse de rotation (tr/s), Température ambiante (°C), Cylindrée Vs (cm³), Facteur d'espace mort Cf (-), Diamètre réduit d'aspiration δsu (-), AU aspiration (W/K), AU refoulement (W/K), … (15 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Compressor.ReciprocatingCompressorWinandy``
     - :doc:`../002-thermodynamic_cycles/compressor`
   * - |ic_440| **Turbine à gaz**

       ``gas_turbine.py``
     - Nœud Turbine à gaz (GasTurbine) : cycle de Brayton (compresseur+combustion+turbine).

       *Réglages* : Pression échappement (bar), Pression combustion (bar), Débit combustible (kg/s), PCI combustible (MJ/kg), Rdt isentr. compresseur, Rdt isentr. turbine, Fréquence rotor (Hz), Cylindrée compresseur V_s (m³/tour), … (10 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.GasTurbine.GasTurbine``
     - :doc:`../002-thermodynamic_cycles/combustion_moteurs`
   * - |ic_450| **Groupe froid (cycle)**

       ``chiller.py``
     - Nœud Groupe froid (Chiller) : cycle frigorifique complet autonome.

       *Réglages* : T° évaporation (°C), Surchauffe (K), Débit frigorigène (kg/s), T° condensation (°C), Rendement isentropique, Sous-refroidissement (K), T° refoulement si refroidi (°C), Fluide frigorigène, … (10 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Chiller``
     - :doc:`../002-thermodynamic_cycles/chiller`
   * - |ic_620| **Turbine à aubes**

       ``turbine_blade.py``
     - Nœud Turbine à aubes (TurbineBlade) : détente reliée au débit par Stodola.

       *Réglages* : Rendement isentropique (-), Détente ΔP (bar) [design], Débit nominal (kg/s) [design, 0 = débit amont], Pression aval (bar) [simulation], Coefficient Stodola K [simulation], Mode
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Turbine.TurbineBlade``
     - :doc:`../002-thermodynamic_cycles/turbine`
   * - |ic_621| **Turbine vapeur (Willans)**

       ``steam_turbine_willans.py``
     - Nœud Turbine vapeur (Willans) : turbine à charge partielle des réseaux d'utilités (Varbanov, Doyle & Smith 2004), à ports fluides.

       *Réglages* : Pression de sortie (bar), Débit maximal (t/h), Coefficient B (-), Rapport d'ordonnée L (-), Coefficient A (MW), Rendement machine (-)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Turbine.SteamTurbineWillans``
     - :doc:`../002-thermodynamic_cycles/turbine`
   * - |ic_622| **Station de détente vapeur**

       ``steam_letdown_station.py``
     - Nœud Station de détente vapeur (avec ou sans désurchauffe par injection).

       *Réglages* : Pression de sortie (bar), Température visée (°C), Désurchauffe par injection
     - 2 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Desuperheater.SteamLetdownStation``
     - :doc:`../002-thermodynamic_cycles/turbine`
   * - |ic_623| **Détendeur spiro ORC (Lemort)**

       ``scroll_expander_lemort.py``
     - Nœud Détendeur spiro ORC semi-empirique (Lemort) : débit, puissance à l'arbre et température d'échappement, à ports fluides.

       *Réglages* : Pression d'échappement (bar), Vitesse de rotation (tr/min), Température ambiante (°C), Volume balayé en détente (cm³), Rapport volumique interne r_v (-), Section d'admission A_su (mm²), Section de fuite A_leak (mm²), AU admission nominal (W/K), … (12 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Turbine.ScrollExpanderLemort``
     - :doc:`../002-thermodynamic_cycles/turbine`
   * - |ic_703| **Ventilateur (courbe)**

       ``fan_curve.py``
     - Nœud « Ventilateur (courbe) » (op 703) : surpression, rendement et puissance au point de fonctionnement, à toute vitesse par similitude.

       *Réglages* : Courbe : débits (m³/s), Courbe : surpressions totales (Pa), Courbe : rendements (-), Vitesse de la courbe (tr/min), Masse volumique de la courbe (kg/m³), Vitesse de fonctionnement (tr/min), Pertes de transmission (-)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Aeraulic.Fan``
     - :doc:`../005-aeraulic/ventilateur`
   * - |ic_708| **Compresseur (cartes AHRI 540)**

       ``ahri540_compressor.py``
     - Nœud Compresseur à cartes AHRI 540 : débit et puissance par le polynôme à dix coefficients du constructeur (AHRI 540-2015, éq.

       *Réglages* : Pression de refoulement (bar), Carte débit C1..C10 (kg/s, °C) — À REMPLACER, Carte puissance C1..C10 (W, °C) — À REMPLACER, Surchauffe des cartes (K), Facteur Fv (annexe D, 1 = approximation), Part de W perdue vers l'ambiance (-), Enveloppe AHRI 540 (Tableau 2)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Compressor.ahri540``
     - :doc:`../002-thermodynamic_cycles/compressor`
   * - |ic_713| **Ventilateur (puissance, SFP)**

       ``fan_power.py``
     - Nœud « Ventilateur (puissance, SFP) » (op 713, autonome, sans port).

       *Réglages* : Débit volumique (m³/s), Pression TOTALE du réseau (Pa), Rendement du ventilateur (-), Rendement de transmission (-), Rendement du moteur (-), Heures de fonctionnement (h/an), Débit moyen / nominal, variateur (1 = constant)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Aeraulic.FanPower``
     - :doc:`../005-aeraulic/ventilateur`
   * - |ic_760| **Moteur alternatif**

       ``recip_engine.py``
     - Nœud Moteur alternatif (ReciprocatingEngine) : cycle Otto ou Diesel idéalisé.

       *Réglages* : Taux de compression r (-), T° max fin combustion (°C), T° admission (°C), Pression admission (bar), Cycle
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.ReciprocatingEngine.ReciprocatingEngine``
     - :doc:`../002-thermodynamic_cycles/combustion_moteurs`
   * - |ic_780| **MVR (recompression vapeur)**

       ``mvr.py``
     - Nœud MVR — recompression mécanique de vapeur (Mechanical Vapor Recompression).

       *Réglages* : Débit vapeur (kg/s, si aucun amont), Pression aspiration (bar, si aucun amont), Élévation T° sat. visée (°C), Rendement isentropique (-), Rendement polytropique (-), Étages polytropiques (-), Sous-refroidissement condenseur (K), Rendement
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.MVR.MVR``
     - :doc:`../002-thermodynamic_cycles/dessalement_evaporation`

Éjecteur
--------

Libellé de la palette : « Ejecteur (tuyere, chambre, diffuseur) » — 4 nœud(s).

.. list-table::
   :header-rows: 1
   :widths: 22 34 16 16 12

   * - Nœud
     - Rôle et réglages
     - Ports
     - Modèle enveloppé
     - Documenté dans
   * - |ic_310| **Tuyère**

       ``nozzle.py``
     - Nœud Tuyère (Nozzle) : détente accélérée d'un fluide (composant d'éjecteur).

       *Réglages* : Rendement isentropique, Section sortie (m²), Pression sortie cible (bar), Débit
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Ejector.Nozzle``
     - :doc:`../002-thermodynamic_cycles/ejecteur_tour_refroidissement`
   * - |ic_320| **Diffuseur**

       ``diffuser.py``
     - Nœud Diffuseur (Diffuser) : recompression par ralentissement (composant d'éjecteur).

       *Réglages* : Rendement diffuseur, Vitesse entrée (m/s)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Ejector.Diffuser``
     - :doc:`../002-thermodynamic_cycles/ejecteur_tour_refroidissement`
   * - |ic_340| **Chambre de mélange**

       ``mixing_chamber.py``
     - Nœud Chambre de mélange (Mixing_Chamber) : composant d'éjecteur.

       *Réglages* : Rendement de mélange, Vitesse primaire (m/s)
     - 2 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Ejector.Mixing_Chamber``
     - :doc:`../002-thermodynamic_cycles/ejecteur_tour_refroidissement`
   * - |ic_350| **Éjecteur**

       ``ejector.py``
     - Nœud Éjecteur (Ejector) : tuyère + mélange + diffuseur.

       *Réglages* : Rendement tuyère, Rendement mélange, Rendement diffuseur, Section tuyère (m²)
     - 2 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Ejector.Ejector``
     - :doc:`../002-thermodynamic_cycles/ejecteur_tour_refroidissement`

Mélange et division
-------------------

Libellé de la palette : « Melange et division » — 2 nœud(s).

.. list-table::
   :header-rows: 1
   :widths: 22 34 16 16 12

   * - Nœud
     - Rôle et réglages
     - Ports
     - Modèle enveloppé
     - Documenté dans
   * - |ic_40| **Mélangeur**

       ``operations.py``
     - Mélange adiabatique de deux courants de même fluide : débits additionnés, pression minimale, enthalpie moyenne pondérée par le débit.
     - 2 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - outil de l'IHM
     - :doc:`../gui_tools`
   * - |ic_330| **Mélangeur fluides**

       ``mixer.py``
     - Nœud Mélangeur (Mixer) : deux flux fluides -> un flux mélangé.

       *Réglages* : P sortie imposée (bar, vide = la plus faible ; bilan par constituant), Modèle
     - 2 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Fittings.Mixer``, ``ThermodynamicCycles.Mixer.Mixer``
     - :doc:`../002-thermodynamic_cycles/raccords_fittings`, :doc:`../002-thermodynamic_cycles/melangeur_flash_stockage`

Équipements de transfert
------------------------

Libellé de la palette : « Equipements de transfert » — 5 nœud(s).

.. list-table::
   :header-rows: 1
   :widths: 22 34 16 16 12

   * - Nœud
     - Rôle et réglages
     - Ports
     - Modèle enveloppé
     - Documenté dans
   * - |ic_933| **Vanne générique (Kv)**

       ``general_valve.py``
     - Nœud Vanne générique avec coefficient Kv.

       *Réglages* : Coefficient Kv max (m³/h), Diamètre nominal (mm), Ouverture (%), F_L recuperation de pression (IEC), F_LP avec raccords (IEC, 0 = sans raccords), F_P geometrie de tuyauterie (IEC), Courbe d'ouverture, Modèle du ζ exporté, … (10 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.GeneralValve``
     - :doc:`../004-hydraulic/vanne_generique`
   * - |ic_935| **Vanne Globe (arrêt/régulation)**

       ``globe_valve.py``
     - Nœud Vanne d'arrêt/régulation (Globe Valve) — Droite ou coudée.

       *Réglages* : Diamètre hydraulique (mm), Diamètre nominal (pouces), Ouverture (%), Configuration
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.GlobeValve``
     - :doc:`../004-hydraulic/vanne_soupape`
   * - |ic_936| **Vanne d'isolement (Gate)**

       ``gate_valve.py``
     - Nœud Vanne d'isolement (Gate Valve) — Standard ou passage intégral.

       *Réglages* : Diamètre hydraulique (mm), Diamètre nominal (pouces), Ouverture (%), Type de passage
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.GateValve``
     - :doc:`../004-hydraulic/vanne_isolement`
   * - |ic_937| **Vanne à boule (Ball)**

       ``ball_valve.py``
     - Nœud Vanne à boule (Ball Valve) — Standard ou passage intégral.

       *Réglages* : Diamètre hydraulique (mm), Diamètre nominal (pouces), Ouverture (%), Type de passage
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.BallValve``
     - :doc:`../004-hydraulic/vanne_boule`
   * - |ic_938| **Vanne papillon (Butterfly)**

       ``butterfly_valve.py``
     - Nœud Vanne papillon (Butterfly Valve) — Centée ou excentrée.

       *Réglages* : Diamètre hydraulique (mm), Diamètre nominal (pouces), Ouverture (%), Design de disque
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.ButterflyValve``
     - :doc:`../004-hydraulic/vanne_papillon`

Utilitaires et outils
---------------------

Libellé de la palette : « Utilitaires et outils » — 7 nœud(s).

.. list-table::
   :header-rows: 1
   :widths: 22 34 16 16 12

   * - Nœud
     - Rôle et réglages
     - Ports
     - Modèle enveloppé
     - Documenté dans
   * - |ic_490| **Ballon de stockage**

       ``mixed_storage.py``
     - Nœud Ballon de stockage mélangé (MixedStorage).

       *Réglages* : Volume (m³), Masse volumique (kg/m³), T° initiale (°C), T° ambiante (°C), Coeff U pertes (W/m²K), Surface pertes (m²), Pas de temps (s), Puissance nette apportée (W), … (9 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Tank.MixedStorage``, ``HeatTransfer.ThermalNetwork``
     - :doc:`../002-thermodynamic_cycles/melangeur_flash_stockage`, :doc:`../001-heat_transfer/reseau_thermique`
   * - |ic_630| **Ballon stratifie**

       ``stratified_storage.py``
     - —

       *Réglages* : Hauteur ballon (m), Diametre ballon (m), Nombre de couches, Pertes U (W/m2K), Temperature ambiante (degC), Temperature initiale (degC), Pas initial du modele (s), Sous-pas integration, … (10 au total)
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Tank.StratifiedStorageTank``
     - :doc:`../002-thermodynamic_cycles/ballon_stratifie`, :doc:`../013-simulation-temporelle/ballon_stratifie_temps`
   * - |ic_660| **Chambre froide bang-bang**

       ``cold_storage_bang_bang.py``
     - Noeud composite chambre froide et regulation frigorifique bang-bang.

       *Réglages* : Volume thermique (m3), Masse volumique (kg/m3), Capacite thermique (J/kgK), Apport thermique (W), Puissance frigorifique ON (W), Temperature demarrage (degC), Temperature arret (degC), Temperature initiale (degC), … (10 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Refrigeration.ColdStorageTank``, ``ThermodynamicCycles.Refrigeration.RefrigerationBangBang``
     - :doc:`../002-thermodynamic_cycles/refrigeration`, :doc:`../013-simulation-temporelle/chambre_froide`
   * - |ic_960| **Étude de pincement**

       ``pinch_study.py``
     - Nœud Étude de pincement : les flux sont RELEVÉS sur la scène, pas saisis.

       *Réglages* : Delta T min (K), U global pour le reseau d'echangeurs (W/m2K), Temperature d'ambiance (degC), mCp du refroidissement vers l'ambiance (kW/K, 0 = aucun), Depart du refroidissement ambiance (degC, 0 = auto), Flux exclus (noms separes par ;)
     - aucun port matière ; prise de signal
     - ``PinchAnalysis.PinchAnalysis``, ``PinchAnalysis.stream_inventory``
     - :doc:`../006-pinch_analysis/index`, :doc:`../006-pinch_analysis/limites`
   * - |ic_976| **Analyse exergétique**

       ``exergy_study.py``
     - Nœud Analyse exergétique : le bilan est RELEVÉ sur la scène calculée (10/11/2026).

       *Réglages* : Temperature ambiante T0 (degC), Enceinte refroidie (degC, vide = non renseignee), Source chaude (degC, vide = non renseignee)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Exergy``
     - :doc:`../002-thermodynamic_cycles/exergie`
   * - |ic_982| **Facture d'énergie**

       ``energy_bill.py``
     - Nœud « Facture d'énergie » (op 982, autonome, sans port fluide).

       *Réglages* : Début de période (AAAA-MM-JJ), Fin de période (AAAA-MM-JJ), PMD - puissance mise à disposition (kW), PMA - puissance max. absorbée (kW), Énergie heures de pointe (kWh), Énergie heures pleines (kWh), Énergie poste jour (kWh), Énergie hors pointe (kWh), … (65 au total)
     - aucun port matière ; prise de signal
     - ``Facture.EnergyBill``, ``Facture``
     - :doc:`../010-achat-energie/guide_audit_facture`, :doc:`../010-achat-energie/contrat_electricite`
   * - |ic_986| **Appoint électrique : dispatch (France)**

       ``hybrid_heat_dispatch.py``
     - Nœud « Appoint électrique : dispatch (France) » (op 986, autonome).

       *Réglages* : Série : charge thermique utile (kW), Série : prix spot (€/MWh), Série : capacité aFRR RTE hausse (€/MW/h ; vide = sans), Série : capacité aFRR RTE baisse (€/MW/h ; vide = sans), Temps de réponse exigé par la réserve RTE (s), Gaz marginal (€/MWh PCS : molécule + ATRD var. + accise), Rendement PCS chaudière gaz (-, si pas de nœud 510), Prix du CO2 payé (€/t ; 0 = hors EU ETS), … (25 au total)
     - aucun port matière ; prise de signal
     - ``Facture.HybridHeatDispatch``
     - :doc:`../010-achat-energie/appoint_electrique_spot`, :doc:`../010-achat-energie/index`

Autres modèles
--------------

Libellé de la palette : « Autres modeles » — 9 nœud(s).

.. list-table::
   :header-rows: 1
   :widths: 22 34 16 16 12

   * - Nœud
     - Rôle et réglages
     - Ports
     - Modèle enveloppé
     - Documenté dans
   * - |ic_930| **Singularité Hooper 2K**

       ``hooper_method_2k.py``
     - Nœud Singularité Hooper 2K — Perte de charge avec formule 2K (Hooper 1981).

       *Réglages* : Diamètre hydraulique (mm), Diamètre nominal (pouces), Coefficient K1 (laminaire), Coefficient K∞ (turbulent)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.HooperMethod2K``
     - :doc:`../004-hydraulic/methodes_2k_3k`
   * - |ic_931| **Singularité Darby 3K**

       ``darby_method_3k.py``
     - Nœud Singularité Darby 3K — Perte de charge avec formule 3K (Darby 1999).

       *Réglages* : Diamètre hydraulique (mm), Diamètre nominal (pouces), Coefficient K1 (laminaire), Coefficient K∞ (turbulent), Facteur géométrique Kd (-)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.DarbyMethod3K``
     - :doc:`../004-hydraulic/methodes_2k_3k`
   * - |ic_932| **Orifice**

       ``orifice.py``
     - Nœud Orifice — Orifice mince ou épais (mince<1mm ou épais>1mm).

       *Réglages* : Diamètre amont (mm), Diamètre orifice (mm), Épaisseur/longueur (mm), Cd (option Crane seulement), Type d'orifice
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.Orifice``
     - :doc:`../004-hydraulic/orifice`
   * - |ic_934| **Clapet anti-retour**

       ``check_valve.py``
     - Nœud Clapet anti-retour — Trois types (tilting, swing, lift).

       *Réglages* : Diamètre hydraulique (mm), Perte ouverture (Pa), Type de clapet
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.CheckValve``
     - :doc:`../004-hydraulic/clapet_anti_retour`
   * - |ic_940| **Gazéifieur biomasse**

       ``gasifier.py``
     - Nœud Gazéifieur — gazéification de biomasse en lit fixe (downdraft).

       *Réglages* : Atomes C (par motif), Atomes H (par motif), Atomes O (par motif), Atomes N (par motif), Flux de carbone (mol/s, 0 = déduit de la biomasse), Pression (atm), Biomasse sèche (kg/s), Humidité massique (-), … (12 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Gasifier.Gasifier``
     - :doc:`../002-thermodynamic_cycles/hydrogene_piles`
   * - |ic_942| **Séchage par atomisation**

       ``spray_dryer.py``
     - Nœud Séchage par atomisation — tour de séchage air chaud / produit pulvérisé.

       *Réglages* : Produit liquide entrant (kg/s), Matière sèche entrée (-), Matière sèche poudre (-), T° produit entrée (°C), Air sec (kg/s), Humidité absolue entrée (kg/kg), T° air entrée (°C), Pression (bar), … (9 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.SprayDryer.SprayDryer``
     - :doc:`../002-thermodynamic_cycles/dessalement_evaporation`
   * - |ic_995| **Volume de bâtiment**

       ``building_volume.py``
     - Nœud « Volume de bâtiment » : bilan thermique dynamique, besoin de chauffage.

       *Réglages* : Volume intérieur V (m³), Température extérieure (°C), Fenêtres : surface vitrée A_fenetre (m² ; 0 = voir UA), Fenêtres : coefficient U (W/m²·K), UA des fenêtres si A_fenetre = 0 (W/K ; 0 = sans fenêtres), Renouvellement d'air extérieur hors port (m³/h ; 0 par défaut), Consigne de chauffage (°C), Apports internes (W), … (63 au total)
     - 1 entrée(s) / 1 sortie(s), air humide ; prise de signal
     - ``AHU.air_humide.air_humide``, ``Building.BuildingRC``, ``Building.avant_projet``
     - :doc:`../003-batiment/buildingrc`, :doc:`../003-batiment/index`
   * - |ic_996| **Température extérieure**

       ``outdoor_temperature.py``
     - Nœud « Température extérieure » : un SIGNAL de température, trois sources.

       *Réglages* : Heure publiée en t_ext_C (0 = 1er janvier 0 h), Fictif : Tmin d'hiver (°C), Fictif : Tmax d'hiver (°C), Fictif : Tmin d'été (°C), Fictif : Tmax d'été (°C), Fictif : DJU de chauffage base 18 (0 = non calé), Fictif : graine de variabilité, Meteociel : code station, … (12 au total)
     - aucun port matière ; prise de signal
     - ``Building.meteo``
     - :doc:`../003-batiment/buildingrc`, :doc:`../003-batiment/avant_projet`
   * - |ic_997| **Émetteur de chauffage (terminal)**

       ``heating_terminal.py``
     - Nœud « Émetteur de chauffage » : terminal qui chauffe le nœud d'air.

       *Réglages* : Puissance nominale (W), Suivre la demande reçue (1 = oui, 0 = pleine capacité), Radiateur : départ nominal (°C, fiche), Radiateur : retour nominal (°C, fiche), Radiateur : ambiance nominale (°C, fiche), Radiateur : exposant n (fiche constructeur, à saisir), Radiateur : température de départ (°C), Radiateur : température de retour (°C ; 0 = calculée), … (11 au total)
     - aucun port matière ; prise de signal
     - ``Building.emetteur``
     - :doc:`../003-batiment/buildingrc`, :doc:`../003-batiment/index`

Voir aussi
----------

- :doc:`../gui_tools` — lancer l'interface, relier des nœuds, écrire un nœud ;
- :doc:`scenes` — les scènes livrées, qui emploient ces nœuds ;
- :doc:`../013-simulation-temporelle/index` — régulation PID et simulation
  temporelle (nœuds de signal, bâche).

.. |ic_10| image:: ../images/icones_ihm/input.svg
   :width: 28px
.. |ic_20| image:: ../images/icones_ihm/source_P_h.svg
   :width: 28px
.. |ic_30| image:: ../images/icones_ihm/output.svg
   :width: 28px
.. |ic_670| image:: ../images/icones_ihm/sensor.svg
   :width: 28px
.. |ic_965| image:: ../images/icones_ihm/recycle_tear.svg
   :width: 28px
.. |ic_975| image:: ../images/icones_ihm/absorption_solution.svg
   :width: 28px
.. |ic_50| image:: ../images/icones_ihm/operations.png
   :width: 28px
.. |ic_60| image:: ../images/icones_ihm/operations.png
   :width: 28px
.. |ic_70| image:: ../images/icones_ihm/operations.png
   :width: 28px
.. |ic_80| image:: ../images/icones_ihm/operations.png
   :width: 28px
.. |ic_712| image:: ../images/icones_ihm/signal_onoff.svg
   :width: 28px
.. |ic_830| image:: ../images/icones_ihm/signal_generators.svg
   :width: 28px
.. |ic_840| image:: ../images/icones_ihm/signal_generators.svg
   :width: 28px
.. |ic_850| image:: ../images/icones_ihm/signal_generators.svg
   :width: 28px
.. |ic_860| image:: ../images/icones_ihm/signal_generators.svg
   :width: 28px
.. |ic_870| image:: ../images/icones_ihm/signal_generators.svg
   :width: 28px
.. |ic_910| image:: ../images/icones_ihm/signal_generators.svg
   :width: 28px
.. |ic_911| image:: ../images/icones_ihm/signal_adaptive_pid.svg
   :width: 28px
.. |ic_920| image:: ../images/icones_ihm/signal_display.svg
   :width: 28px
.. |ic_921| image:: ../images/icones_ihm/signal_display_multi.svg
   :width: 28px
.. |ic_939| image:: ../images/icones_ihm/text_note.svg
   :width: 28px
.. |ic_980| image:: ../images/icones_ihm/time_series.svg
   :width: 28px
.. |ic_170| image:: ../images/icones_ihm/air_input.svg
   :width: 28px
.. |ic_180| image:: ../images/icones_ihm/random_meteo.svg
   :width: 28px
.. |ic_190| image:: ../images/icones_ihm/air_output.svg
   :width: 28px
.. |ic_200| image:: ../images/icones_ihm/heating_coil.svg
   :width: 28px
.. |ic_210| image:: ../images/icones_ihm/cooling_coil.svg
   :width: 28px
.. |ic_220| image:: ../images/icones_ihm/humidificateur.svg
   :width: 28px
.. |ic_230| image:: ../images/icones_ihm/air_mixer.svg
   :width: 28px
.. |ic_240| image:: ../images/icones_ihm/cooling_coil_sensible.svg
   :width: 28px
.. |ic_250| image:: ../images/icones_ihm/cooling_coil_expert.svg
   :width: 28px
.. |ic_360| image:: ../images/icones_ihm/splitter.svg
   :width: 28px
.. |ic_460| image:: ../images/icones_ihm/cooling_coil_tc.svg
   :width: 28px
.. |ic_470| image:: ../images/icones_ihm/heat_plate_exchanger.svg
   :width: 28px
.. |ic_480| image:: ../images/icones_ihm/thermal_wheel_exchanger.svg
   :width: 28px
.. |ic_500| image:: ../images/icones_ihm/heating_coil_nut.svg
   :width: 28px
.. |ic_680| image:: ../images/icones_ihm/air_recycling_ahu.svg
   :width: 28px
.. |ic_690| image:: ../images/icones_ihm/air_recovery_ahu.svg
   :width: 28px
.. |ic_700| image:: ../images/icones_ihm/air_sensor.svg
   :width: 28px
.. |ic_972| image:: ../images/icones_ihm/evaporative_cooler.svg
   :width: 28px
.. |ic_600| image:: ../images/icones_ihm/aeraulic_straight_pipe.svg
   :width: 28px
.. |ic_946| image:: ../images/icones_ihm/aeraulic_bend.svg
   :width: 28px
.. |ic_947| image:: ../images/icones_ihm/aeraulic_tee.svg
   :width: 28px
.. |ic_948| image:: ../images/icones_ihm/aeraulic_damper.svg
   :width: 28px
.. |ic_949| image:: ../images/icones_ihm/aeraulic_filter.svg
   :width: 28px
.. |ic_957| image:: ../images/icones_ihm/aeraulic_iris_damper.svg
   :width: 28px
.. |ic_958| image:: ../images/icones_ihm/aeraulic_obstruction.svg
   :width: 28px
.. |ic_959| image:: ../images/icones_ihm/fan_system_effect.svg
   :width: 28px
.. |ic_420| image:: ../images/icones_ihm/dcv_3_2.svg
   :width: 28px
.. |ic_430| image:: ../images/icones_ihm/valve3way.svg
   :width: 28px
.. |ic_520| image:: ../images/icones_ihm/ta_valve.svg
   :width: 28px
.. |ic_530| image:: ../images/icones_ihm/straight_pipe.svg
   :width: 28px
.. |ic_540| image:: ../images/icones_ihm/curved_bend.svg
   :width: 28px
.. |ic_550| image:: ../images/icones_ihm/edged_bend.svg
   :width: 28px
.. |ic_560| image:: ../images/icones_ihm/sudden_contraction.svg
   :width: 28px
.. |ic_570| image:: ../images/icones_ihm/sudden_expansion.svg
   :width: 28px
.. |ic_580| image:: ../images/icones_ihm/converging_tee.svg
   :width: 28px
.. |ic_590| image:: ../images/icones_ihm/diverging_tee.svg
   :width: 28px
.. |ic_640| image:: ../images/icones_ihm/dcv_4_2.svg
   :width: 28px
.. |ic_650| image:: ../images/icones_ihm/dcv_4_3_b.svg
   :width: 28px
.. |ic_943| image:: ../images/icones_ihm/gradual_expansion.svg
   :width: 28px
.. |ic_944| image:: ../images/icones_ihm/gradual_contraction.svg
   :width: 28px
.. |ic_945| image:: ../images/icones_ihm/dp_regulator.svg
   :width: 28px
.. |ic_950| image:: ../images/icones_ihm/entrance_shaft.svg
   :width: 28px
.. |ic_951| image:: ../images/icones_ihm/ergun_packed_bed.svg
   :width: 28px
.. |ic_952| image:: ../images/icones_ihm/free_discharge.svg
   :width: 28px
.. |ic_953| image:: ../images/icones_ihm/movable_flap.svg
   :width: 28px
.. |ic_954| image:: ../images/icones_ihm/rect_butterfly_valve.svg
   :width: 28px
.. |ic_955| image:: ../images/icones_ihm/screen_grid.svg
   :width: 28px
.. |ic_956| image:: ../images/icones_ihm/thick_grid_plate.svg
   :width: 28px
.. |ic_962| image:: ../images/icones_ihm/coil.svg
   :width: 28px
.. |ic_963| image:: ../images/icones_ihm/tank.svg
   :width: 28px
.. |ic_966| image:: ../images/icones_ihm/prv.svg
   :width: 28px
.. |ic_967| image:: ../images/icones_ihm/psv.svg
   :width: 28px
.. |ic_968| image:: ../images/icones_ihm/fcv.svg
   :width: 28px
.. |ic_969| image:: ../images/icones_ihm/pbv.svg
   :width: 28px
.. |ic_970| image:: ../images/icones_ihm/gpv.svg
   :width: 28px
.. |ic_971| image:: ../images/icones_ihm/emitter.svg
   :width: 28px
.. |ic_977| image:: ../images/icones_ihm/manifold.svg
   :width: 28px
.. |ic_978| image:: ../images/icones_ihm/thermal_load.svg
   :width: 28px
.. |ic_979| image:: ../images/icones_ihm/ta_valve_optim.svg
   :width: 28px
.. |ic_370| image:: ../images/icones_ihm/separator.svg
   :width: 28px
.. |ic_380| image:: ../images/icones_ihm/flash_tank.svg
   :width: 28px
.. |ic_790| image:: ../images/icones_ihm/multi_effect_evaporator.svg
   :width: 28px
.. |ic_800| image:: ../images/icones_ihm/reverse_osmosis.svg
   :width: 28px
.. |ic_810| image:: ../images/icones_ihm/msf.svg
   :width: 28px
.. |ic_880| image:: ../images/icones_ihm/desorber.svg
   :width: 28px
.. |ic_890| image:: ../images/icones_ihm/absorber.svg
   :width: 28px
.. |ic_961| image:: ../images/icones_ihm/multicomponent_flash.svg
   :width: 28px
.. |ic_973| image:: ../images/icones_ihm/absorption_solution.svg
   :width: 28px
.. |ic_974| image:: ../images/icones_ihm/absorption_solution.svg
   :width: 28px
.. |ic_984| image:: ../images/icones_ihm/shortcut_column.svg
   :width: 28px
.. |ic_985| image:: ../images/icones_ihm/wastewater_aeration.svg
   :width: 28px
.. |ic_110| image:: ../images/icones_ihm/evaporator.svg
   :width: 28px
.. |ic_120| image:: ../images/icones_ihm/desuperheater.svg
   :width: 28px
.. |ic_130| image:: ../images/icones_ihm/condenser.svg
   :width: 28px
.. |ic_160| image:: ../images/icones_ihm/Simple_HEX.svg
   :width: 28px
.. |ic_300| image:: ../images/icones_ihm/onecanal_hex.svg
   :width: 28px
.. |ic_390| image:: ../images/icones_ihm/nut_hex.svg
   :width: 28px
.. |ic_400| image:: ../images/icones_ihm/dtlm_hex.svg
   :width: 28px
.. |ic_410| image:: ../images/icones_ihm/pinch_hex.svg
   :width: 28px
.. |ic_495| image:: ../images/icones_ihm/discretized_hex.svg
   :width: 28px
.. |ic_505| image:: ../images/icones_ihm/shell_tube_hex.svg
   :width: 28px
.. |ic_704| image:: ../images/icones_ihm/segmented_evaporator.svg
   :width: 28px
.. |ic_705| image:: ../images/icones_ihm/segmented_condenser.svg
   :width: 28px
.. |ic_706| image:: ../images/icones_ihm/air_cooler_design.svg
   :width: 28px
.. |ic_707| image:: ../images/icones_ihm/steam_line.svg
   :width: 28px
.. |ic_709| image:: ../images/icones_ihm/steam_trap.svg
   :width: 28px
.. |ic_711| image:: ../images/icones_ihm/buffer_tank_dyn.svg
   :width: 28px
.. |ic_720| image:: ../images/icones_ihm/borehole_hex.svg
   :width: 28px
.. |ic_730| image:: ../images/icones_ihm/cooling_tower.svg
   :width: 28px
.. |ic_770| image:: ../images/icones_ihm/solar_collector.svg
   :width: 28px
.. |ic_900| image:: ../images/icones_ihm/solution_hex.svg
   :width: 28px
.. |ic_964| image:: ../images/icones_ihm/evapocondenser.svg
   :width: 28px
.. |ic_981| image:: ../images/icones_ihm/composite_wall.svg
   :width: 28px
.. |ic_987| image:: ../images/icones_ihm/thermal_network.svg
   :width: 28px
.. |ic_988| image:: ../images/icones_ihm/thermal_network.svg
   :width: 28px
.. |ic_610| image:: ../images/icones_ihm/combustor.svg
   :width: 28px
.. |ic_740| image:: ../images/icones_ihm/electrolyzer.svg
   :width: 28px
.. |ic_750| image:: ../images/icones_ihm/fuel_cell.svg
   :width: 28px
.. |ic_820| image:: ../images/icones_ihm/reformer.svg
   :width: 28px
.. |ic_821| image:: ../images/icones_ihm/gibbs_reactor.svg
   :width: 28px
.. |ic_941| image:: ../images/icones_ihm/oxy_combustion.svg
   :width: 28px
.. |ic_510| image:: ../images/icones_ihm/ng_boiler.svg
   :width: 28px
.. |ic_511| image:: ../images/icones_ihm/electric_boiler.svg
   :width: 28px
.. |ic_701| image:: ../images/icones_ihm/motor_pf_compensation.svg
   :width: 28px
.. |ic_702| image:: ../images/icones_ihm/transformer_balance.svg
   :width: 28px
.. |ic_710| image:: ../images/icones_ihm/absorption_chiller.svg
   :width: 28px
.. |ic_714| image:: ../images/icones_ihm/chiller_part_load.svg
   :width: 28px
.. |ic_715| image:: ../images/icones_ihm/ng_heating_value.svg
   :width: 28px
.. |ic_716| image:: ../images/icones_ihm/frost_plate.svg
   :width: 28px
.. |ic_983| image:: ../images/icones_ihm/pv_production.svg
   :width: 28px
.. |ic_989| image:: ../images/icones_ihm/pv_generateur.svg
   :width: 28px
.. |ic_990| image:: ../images/icones_ihm/pv_onduleur.svg
   :width: 28px
.. |ic_991| image:: ../images/icones_ihm/pv_stockage.svg
   :width: 28px
.. |ic_992| image:: ../images/icones_ihm/pv_noeud.svg
   :width: 28px
.. |ic_993| image:: ../images/icones_ihm/pv_utilisation.svg
   :width: 28px
.. |ic_994| image:: ../images/icones_ihm/pv_reseau.svg
   :width: 28px
.. |ic_998| image:: ../images/icones_ihm/chiller_gordon_ng.svg
   :width: 28px
.. |ic_999| image:: ../images/icones_ihm/secondary_chiller.svg
   :width: 28px
.. |ic_90| image:: ../images/icones_ihm/compressor.svg
   :width: 28px
.. |ic_100| image:: ../images/icones_ihm/compressor_m.svg
   :width: 28px
.. |ic_140| image:: ../images/icones_ihm/expansion_valve.svg
   :width: 28px
.. |ic_150| image:: ../images/icones_ihm/turbine.svg
   :width: 28px
.. |ic_260| image:: ../images/icones_ihm/pump.svg
   :width: 28px
.. |ic_290| image:: ../images/icones_ihm/volumetric_compressor.svg
   :width: 28px
.. |ic_291| image:: ../images/icones_ihm/recip_compressor_winandy.svg
   :width: 28px
.. |ic_440| image:: ../images/icones_ihm/gas_turbine.svg
   :width: 28px
.. |ic_450| image:: ../images/icones_ihm/chiller.svg
   :width: 28px
.. |ic_620| image:: ../images/icones_ihm/turbine_blade.svg
   :width: 28px
.. |ic_621| image:: ../images/icones_ihm/steam_turbine_willans.svg
   :width: 28px
.. |ic_622| image:: ../images/icones_ihm/steam_letdown_station.svg
   :width: 28px
.. |ic_623| image:: ../images/icones_ihm/scroll_expander_lemort.svg
   :width: 28px
.. |ic_703| image:: ../images/icones_ihm/fan_curve.svg
   :width: 28px
.. |ic_708| image:: ../images/icones_ihm/ahri540_compressor.svg
   :width: 28px
.. |ic_713| image:: ../images/icones_ihm/fan_power.svg
   :width: 28px
.. |ic_760| image:: ../images/icones_ihm/recip_engine.svg
   :width: 28px
.. |ic_780| image:: ../images/icones_ihm/mvr.svg
   :width: 28px
.. |ic_310| image:: ../images/icones_ihm/nozzle.svg
   :width: 28px
.. |ic_320| image:: ../images/icones_ihm/diffuser.svg
   :width: 28px
.. |ic_340| image:: ../images/icones_ihm/mixing_chamber.svg
   :width: 28px
.. |ic_350| image:: ../images/icones_ihm/ejector.svg
   :width: 28px
.. |ic_40| image:: ../images/icones_ihm/operations.png
   :width: 28px
.. |ic_330| image:: ../images/icones_ihm/mixer.svg
   :width: 28px
.. |ic_933| image:: ../images/icones_ihm/general_valve.svg
   :width: 28px
.. |ic_935| image:: ../images/icones_ihm/globe_valve.svg
   :width: 28px
.. |ic_936| image:: ../images/icones_ihm/gate_valve.svg
   :width: 28px
.. |ic_937| image:: ../images/icones_ihm/ball_valve.svg
   :width: 28px
.. |ic_938| image:: ../images/icones_ihm/butterfly_valve.svg
   :width: 28px
.. |ic_490| image:: ../images/icones_ihm/mixed_storage.svg
   :width: 28px
.. |ic_630| image:: ../images/icones_ihm/stratified_storage.svg
   :width: 28px
.. |ic_660| image:: ../images/icones_ihm/cold_storage_bang_bang.svg
   :width: 28px
.. |ic_960| image:: ../images/icones_ihm/pinch_study.svg
   :width: 28px
.. |ic_976| image:: ../images/icones_ihm/exergy_study.svg
   :width: 28px
.. |ic_982| image:: ../images/icones_ihm/energy_bill.svg
   :width: 28px
.. |ic_986| image:: ../images/icones_ihm/hybrid_heat_dispatch.svg
   :width: 28px
.. |ic_930| image:: ../images/icones_ihm/hooper_method_2k.svg
   :width: 28px
.. |ic_931| image:: ../images/icones_ihm/darby_method_3k.svg
   :width: 28px
.. |ic_932| image:: ../images/icones_ihm/orifice.svg
   :width: 28px
.. |ic_934| image:: ../images/icones_ihm/check_valve.svg
   :width: 28px
.. |ic_940| image:: ../images/icones_ihm/gasifier.svg
   :width: 28px
.. |ic_942| image:: ../images/icones_ihm/spray_dryer.svg
   :width: 28px
.. |ic_995| image:: ../images/icones_ihm/building_volume.svg
   :width: 28px
.. |ic_996| image:: ../images/icones_ihm/outdoor_temperature.svg
   :width: 28px
.. |ic_997| image:: ../images/icones_ihm/heating_terminal.svg
   :width: 28px
