.. _interface_noeuds:

Nœuds de l'interface
====================

.. Page GÉNÉRÉE par tools/catalogue_noeuds.py — ne pas éditer à la main.

Chaque élément de la palette de ``PyqtSimulator`` est un **nœud** : une boîte
qu'on glisse dans la scène, qu'on relie par ses ports et qu'on règle par ses
champs. Derrière presque chaque nœud se trouve un modèle Python de la
bibliothèque, celui qu'on appellerait soi-même dans un script. Cette page les
recense **tous**, famille par famille, dans l'ordre de la palette.

Relevé du 2026-12-25 : **322 nœuds** enregistrés dans
``CALC_NODES``, répartis en **15 familles**.
312 enveloppent un modèle de la bibliothèque ; 10 sont des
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
     - 10
   * - Calculs et signaux
     - 16
   * - Chaîne d'air (CTA)
     - 18
   * - Aéraulique
     - 8
   * - Hydraulique
     - 34
   * - Séparation
     - 38
   * - Échange thermique
     - 46
   * - Réacteurs
     - 9
   * - Production d'utilité
     - 35
   * - Machines tournantes
     - 44
   * - Éjecteur
     - 4
   * - Mélange et division
     - 1
   * - Équipements de transfert
     - 15
   * - Utilitaires et outils
     - 32
   * - Autres modèles
     - 12

Courants et mesures
-------------------

Libellé de la palette : « Courants et Mesures » — 10 nœud(s).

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

       *Réglages* : débit, Température (°C), Pression (bar), Concentration mélange (%), Composition (espece:fraction, ...), Base de la composition, Type de fluide, Unité de débit, … (10 au total)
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
     - ``ThermodynamicCycles.AbsorptionChiller.WorkingPairs``, ``ThermodynamicCycles.Sensor.Sensor``
     - :doc:`../002-thermodynamic_cycles/absorption_froid_negatif`, :doc:`../002-thermodynamic_cycles/froid_absorption`
   * - |ic_746| **Débitmètre à organe déprimogène**

       ``process_utilities.py``
     - Organe déprimogène (diaphragme, tuyère, Venturi) : comportement, matériel donné.

       *Réglages* : Diamètre intérieur de conduite (m), Diamètre du col ou de l'orifice (m), Pression différentielle mesurée (mode debit) (Pa), Coefficient de décharge étalonné, Perte permanente imposée (Pa), Organe, Calcul
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Metering.DifferentialPressureMeter``
     - :doc:`../002-thermodynamic_cycles/comptage_mesure`
   * - |ic_747| **Diaphragme (dimensionnement)**

       ``process_utilities.py``
     - Dimensionnement d'un organe déprimogène : débit maximal et DP pleine échelle -> diamètre d.

       *Réglages* : Diamètre intérieur de conduite (m), DP au débit maximal (Pa), Coefficient de décharge étalonné, Organe
     - 1 entrée(s) / 0 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Metering.DifferentialPressureMeterDesign``
     - :doc:`../002-thermodynamic_cycles/comptage_mesure`
   * - |ic_748| **Compteur d'énergie thermique**

       ``process_utilities.py``
     - Compteur d'énergie thermique, eau ou vapeur : débit, P, T -> puissance et énergie.

       *Réglages* : Durée de comptage (h), Masse volumique de réglage (compteur non compensé) (kg/m3), Incertitude-type relative du signal de débit, Incertitude-type d'une sonde de température (K), Incertitude-type de la pression aller (Pa), Corrélation des deux sondes, Facteur d'élargissement, Principe du débitmètre
     - 2 entrée(s) / 0 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Metering.ThermalEnergyMeter``
     - :doc:`../002-thermodynamic_cycles/comptage_mesure`
   * - |ic_787| **Débitmètre à dP, bas Reynolds**

       ``strainers_and_beds.py``
     - Venturi, diaphragme ou débitmètre à coin sur liquide visqueux : C variable avec le Reynolds (COMPORTEMENT).

       *Réglages* : Diamètre intérieur de conduite (m), Diamètre du col ou de l'orifice (coin : hauteur libre) (m), Pression différentielle mesurée (mode debit) (Pa), Viscosité dynamique mesurée (vide = CoolProp) (Pa.s), Masse volumique mesurée (vide = CoolProp) (kg/m3), Perte permanente imposée (Pa), Organe, Calcul
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Metering.LowReynoldsFlowMeter``
     - :doc:`../002-thermodynamic_cycles/comptage_mesure`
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
     - ``ThermodynamicCycles.Mixer.Mixer``
     - :doc:`../002-thermodynamic_cycles/melangeur_flash_stockage`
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

       *Réglages* : Lignes (attribut\|libellé\|unité\|décimales\|facteur ; …)
     - aucun port matière ; prise de signal
     - outil de l'IHM
     - :doc:`../013-simulation-temporelle/signaux_operations`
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

       *Réglages* : Fichier (xlsx, csv…), Feuille (Excel), Colonne de temps (vide = auto), Pas d'agrégation (vide = brut), Séries et méthodes (JSON), Trous (valeurs manquantes), Bornes des pas, Horodatages en double
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Signals.TimeSeries``
     - :doc:`../013-simulation-temporelle/series_chronologiques`, :doc:`../journal_erreurs`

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
     - :doc:`../002-thermodynamic_cycles/secheurs`, :doc:`../002-thermodynamic_cycles/sechage_lit_epais`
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

       *Réglages* : Perte de pression (bar), Temp Eau glacée ou évap (°C), poid d'eau (g/kgas), T° de sortie si air déjà sec (°C)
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
     - :doc:`../003-ahu_modules/composant_recuperateur_roue`, :doc:`../002-thermodynamic_cycles/roue_thermique_ntu`
   * - |ic_500| **Batterie chaude à eau**

       ``heating_coil_nut.py``
     - Nœud Batterie chaude à eau (HeatingCoilNUT) - échangeur air/eau (ε-NUT).

       *Réglages* : T° consigne air sortie (°C), Surface d'échange (m²), Coeff global U (W/m²K), Perte de charge air (bar), Arrangement (efficacité), cp de l'eau, Borner la sortie à la consigne
     - 2 entrée(s) / 2 sortie(s), air + fluide ; prise de signal
     - ``AHU.Coil.HeatingCoilNUT``
     - :doc:`../003-ahu_modules/batteries`
   * - |ic_680| **CTA recyclage air**

       ``air_recycling_ahu.py``
     - CTA composite avec mélange d'air neuf et d'air repris.

       *Réglages* : Consigne soufflage (°C), Consigne soufflage HR (%), Consigne antigivre (°C), Antigivre : perte de charge (Pa), Batterie chaude : température de sortie (°C), Batterie chaude : perte de charge (Pa), Batterie froide : température de sortie (°C), Batterie froide : teneur en eau de sortie (g/kg), … (22 au total)
     - 2 entrée(s) / 1 sortie(s), air humide ; prise de signal
     - ``AHU.GenericAHU.AirRecyclingAHU``, ``AHU.air_humide.air_humide``
     - :doc:`../003-ahu_modules/generic_ahu`, :doc:`../002-thermodynamic_cycles/secheurs`
   * - |ic_690| **CTA récupération air**

       ``air_recovery_ahu.py``
     - CTA composite avec récupération de chaleur sur l'air extrait.

       *Réglages* : Consigne soufflage (°C), Consigne soufflage HR (%), Consigne antigivre (°C), Efficacité récupération (%), Récupérateur : température maximale de sortie (°C), Antigivre : perte de charge (Pa), Batterie chaude : température de sortie (°C), Batterie chaude : perte de charge (Pa), … (25 au total)
     - 2 entrée(s) / 2 sortie(s), air humide ; prise de signal
     - ``AHU.GenericAHU.AirRecoveryAHU``, ``AHU.air_humide.air_humide``
     - :doc:`../003-ahu_modules/generic_ahu`, :doc:`../002-thermodynamic_cycles/secheurs`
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
     - :doc:`../002-thermodynamic_cycles/secheurs`, :doc:`../002-thermodynamic_cycles/sechage_lit_epais`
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

       *Réglages* : Section au ventilateur Ao (m²), Vitesse au ventilateur Vo (m/s), Masse volumique (kg/m³), Longueur réelle du raccordement L (m), l/Do (-, 0 = sans longueur droite), r/Do (-, 0 = sans objet), ab/Ao (-, 0 = sans objet), Rapport de sections A1/Ao (SR7-2) (-, 0 = sans objet), … (11 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Aeraulic.FanSystemEffect``
     - :doc:`../005-aeraulic/effet_systeme`

Hydraulique
-----------

Libellé de la palette : « Hydraulique (reseau eau) » — 34 nœud(s).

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
   * - |ic_531| **Diamètre économique de conduite**

       ``economic_pipe_diameter.py``
     - Nœud Diamètre économique de conduite : diamètre intérieur qui minimise le coût annuel total (annuité d'investissement + énergie de pompage).

       *Réglages* : Débit massique (kg/h), Température (°C), Pression pour les propriétés (bar), Longueur (m), Rugosité absolue (mm), Diamètre mini cherché (mm), Diamètre maxi cherché (mm), X, prix du tube ($/m^(1+x)), … (20 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.EconomicPipeDiameter``
     - :doc:`../004-hydraulic/diametre_economique`
   * - |ic_540| **Coude courbe**

       ``curved_bend.py``
     - Nœud Coude courbe hydraulique.

       *Réglages* : Diamètre hydraulique (mm), Rayon courbure R0 (mm), Déviation (°), Rugosité (mm), Corrections handbook (0 = non, 1 = oui), Multiplicateur de rugosité (0 = auto), Rapport de section a/b (0 = sans objet), Section rectangulaire a0/b0 (0 = circulaire), … (11 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.CurvedBend``
     - :doc:`../004-hydraulic/coudes_tes_singularites`, :doc:`../004-hydraulic/propagation_pression`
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
     - :doc:`../004-hydraulic/equilibrage_reseau`

Séparation
----------

Libellé de la palette : « Operations de separation » — 38 nœud(s).

.. list-table::
   :header-rows: 1
   :widths: 22 34 16 16 12

   * - Nœud
     - Rôle et réglages
     - Ports
     - Modèle enveloppé
     - Documenté dans
   * - |ic_380| **Ballon de flash / séparateur**

       ``flash_tank.py``
     - Nœud Ballon de flash et séparateur liquide-vapeur (FlashTank) : vapeur + liquide.

       *Réglages* : Pression de flash (bar), Pression du ballon, Entrée monophasique (rien à séparer)
     - 1 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.FlashTank.FlashTank``
     - :doc:`../002-thermodynamic_cycles/melangeur_flash_stockage`
   * - |ic_624| **Séparateur huile / eau (existant)**

       ``drying_separation.py``
     - Séparateur huile / eau gravitaire (décanteur liquide-liquide) de dimensions connues (COMPORTEMENT).

       *Réglages* : Débit de la phase légère (huile) (kg/s), Débit de la phase lourde (eau) (kg/s), Masse volumique de la phase légère (kg/m3), Masse volumique de la phase lourde (kg/m3), Viscosité de la phase légère (Pa.s), Viscosité de la phase lourde (Pa.s), Diamètre de la cuve (m), Longueur utile (horizontal) (m), … (17 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Separation.OilWaterSeparator``
     - :doc:`../002-thermodynamic_cycles/separateurs_cyclones_filtres`
   * - |ic_625| **Séparateur huile / eau (dimensionnement)**

       ``drying_separation.py``
     - Dimensionnement d'un séparateur huile / eau gravitaire : surface, diamètre, niveaux (DESIGN).

       *Réglages* : Débit de la phase légère (huile) (kg/s), Débit de la phase lourde (eau) (kg/s), Masse volumique de la phase légère (kg/m3), Masse volumique de la phase lourde (kg/m3), Viscosité de la phase légère (Pa.s), Viscosité de la phase lourde (Pa.s), Goutte à séparer (m), Plafond de la vitesse de décantation (m/s), … (20 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Separation.OilWaterSeparatorDesign``
     - :doc:`../002-thermodynamic_cycles/separateurs_cyclones_filtres`
   * - |ic_626| **Cyclone (existant)**

       ``drying_separation.py``
     - Cyclone gaz-solide donné : rendement de captage et perte de charge (COMPORTEMENT).

       *Réglages* : Débit total de gaz (m3/s), Masse volumique du gaz (kg/m3), Viscosité du gaz (Pa.s), Masse volumique du solide (kg/m3), Tailles des tranches (µm), Fractions massiques des tranches, Diamètre d'un cyclone (m), Cyclones en parallèle, … (11 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Separation.CycloneSeparator``
     - :doc:`../002-thermodynamic_cycles/separateurs_cyclones_filtres`
   * - |ic_627| **Cyclones (dimensionnement)**

       ``drying_separation.py``
     - Dimensionnement d'une batterie de cyclones : nombre et diamètre pour un débit donné (DESIGN).

       *Réglages* : Débit total de gaz (m3/s), Masse volumique du gaz (kg/m3), Viscosité du gaz (Pa.s), Masse volumique du solide (kg/m3), Tailles des tranches (µm), Fractions massiques des tranches, Vitesse d'entrée visée (m/s), Nombre de cyclones imposé (vide = calculé), … (14 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Separation.CycloneDesign``
     - :doc:`../002-thermodynamic_cycles/separateurs_cyclones_filtres`
   * - |ic_628| **Filtre à gâteau (existant)**

       ``drying_separation.py``
     - Filtre à gâteau de surface donnée : filtrat, gâteau et perte de charge (COMPORTEMENT).

       *Réglages* : Surface filtrante (m2), Durée de filtration (s), Pression de filtration (pression constante) (Pa), Débit de filtrat (débit constant) (m3/s), Fraction massique de solide, Masse volumique du filtrat (kg/m3), Viscosité du filtrat (Pa.s), Résistance spécifique du gâteau (vide = Kozeny) (m/kg), … (15 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Separation.CakeFiltration``
     - :doc:`../002-thermodynamic_cycles/separateurs_cyclones_filtres`
   * - |ic_629| **Filtre à gâteau (dimensionnement)**

       ``drying_separation.py``
     - Surface d'un filtre à gâteau à pression constante pour un volume de filtrat par cycle (DESIGN).

       *Réglages* : Volume de filtrat par cycle (m3), Pression de filtration (Pa), Durée de filtration (cycle duree) (s), Temps mort par cycle (s), Fraction massique de solide, Masse volumique du filtrat (kg/m3), Viscosité du filtrat (Pa.s), Résistance spécifique du gâteau (vide = Kozeny) (m/kg), … (16 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Separation.CakeFiltrationDesign``
     - :doc:`../002-thermodynamic_cycles/separateurs_cyclones_filtres`
   * - |ic_738| **Durée de séchage (cinétique)**

       ``drying_separation.py``
     - Durée de séchage d'un produit en couche (séchoir à plateaux) : vitesse constante puis décroissante.

       *Réglages* : Teneur en eau initiale (base sèche) (kg/kg), Teneur en eau finale (base sèche) (kg/kg), Teneur en eau critique (base sèche) (kg/kg), Teneur en eau d'équilibre (base sèche) (kg/kg), Masse de solide sec (kg), Surface de séchage (m2), Vitesse de séchage constante (mode vitesse) (kg/m2/s), Température de l'air (mode transfert) (°C), … (18 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.ProcessDryer.DryingKinetics``
     - :doc:`../002-thermodynamic_cycles/sechoirs_dimensionnement`
   * - |ic_739| **Séchoir à bande (dimensionnement)**

       ``drying_separation.py``
     - Dimensionnement d'un séchoir à bande : surface, longueur et vitesse de la bande (DESIGN).

       *Réglages* : Débit de solide sec (kg/s), Teneur en eau à l'entrée (base sèche) (kg/kg), Teneur en eau à la sortie (base sèche) (kg/kg), Teneur en eau d'équilibre (base sèche) (kg/kg), Teneur critique (vide = vitesse décroissante dès le départ) (kg/kg), Constante de temps du produit (mode cinetique) (s), Durée de séchage (mode duree) (s), Épaisseur de la couche (m), … (15 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.ProcessDryer.ConveyorDryerDesign``
     - :doc:`../002-thermodynamic_cycles/sechoirs_dimensionnement`
   * - |ic_741| **Sécheur d'air à adsorption**

       ``process_utilities.py``
     - Sécheur d'air comprimé par adsorption (modèle de CONSIGNE : point de rosée sous pression imposé).

       *Réglages* : Point de rosée sous pression visé (classe 2 ISO 8573-1 : -40 °C) (°C), Purge (fraction de la capacité ; vide : selon le mode), Capacité nominale (vide : débit d’entrée) (kg/s), Énergie spécifique de l’air comprimé (kWh/m3), Perte de charge du sécheur (bar), Régénération
     - 1 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.AirDryer.AdsorptionDryer``
     - :doc:`../002-thermodynamic_cycles/secheurs`
   * - |ic_742| **Sécheur d'air frigorifique**

       ``process_utilities.py``
     - Sécheur d'air comprimé frigorifique (modèle de CONSIGNE : point de rosée sous pression imposé).

       *Réglages* : Point de rosée sous pression visé (classe 4 ISO 8573-1 : +3 °C) (°C), Température de sortie d’air sec (réchauffage par le récupérateur) (°C), Efficacité du récupérateur air/air (vide : sortie à T_out_C), COP du groupe froid (vide : 5,1 kW pour 450 l/s, Atlas Copco), Perte de charge du sécheur (bar)
     - 1 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.AirDryer.RefrigeratedDryer``
     - :doc:`../002-thermodynamic_cycles/secheurs`
   * - |ic_749| **Séchoir convectif**

       ``process_utilities.py``
     - ConvectiveDryer -- sécheur convectif de procédé, avec recyclage d'air (BILAN).

       *Réglages* : Débit de produit humide en entrée (kg/s), Teneur en eau du produit en entrée (base humide), Teneur en eau du produit en sortie (base humide), Chaleur massique du solide sec (J/kg/K), Température du produit en entrée (°C), Température du produit en sortie (°C), Température de l'air à l'entrée du séchoir (°C), Température de l'air en sortie (mode débit) (°C), … (13 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.ProcessDryer.ConvectiveDryer``
     - :doc:`../002-thermodynamic_cycles/secheurs`
   * - |ic_778| **Séchoir à tambour (existant)**

       ``drying_separation.py``
     - Séchoir rotatif à tambour (« rotary dryer ») existant : temps de séjour, charge et chaleur échangeable.

       *Réglages* : Diamètre intérieur du tambour (m), Longueur du tambour (m), Pente du tambour (m/m), Vitesse de rotation (tr/min), Débit de produit séché (kg/s), Débit de gaz (kg/s), Diamètre des particules (m), Masse volumique du produit en vrac (kg/m3), … (16 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.ProcessDryer.DrumDryer``
     - :doc:`../002-thermodynamic_cycles/sechoirs_dimensionnement`
   * - |ic_779| **Séchoir à tambour (dimensionnement)**

       ``drying_separation.py``
     - Dimensionnement d'un séchoir rotatif à tambour : débit d'air, diamètre, longueur, vitesse (DESIGN).

       *Réglages* : Débit de produit humide en entrée (kg/s), Teneur en eau du produit en entrée (base humide), Teneur en eau du produit en sortie (base humide), Chaleur massique du solide sec (J/kg/K), Température du produit en entrée (°C), Température du produit en sortie (°C), Température de l'air avant réchauffeur (°C), Température de l'air à l'entrée du tambour (°C), … (24 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.ProcessDryer.DrumDryerDesign``
     - :doc:`../002-thermodynamic_cycles/sechoirs_dimensionnement`
   * - |ic_790| **Évaporateur multi-effet**

       ``multi_effect_evaporator.py``
     - Nœud Évaporateur multi-effet (MultiEffectEvaporator).

       *Réglages* : Débit alimentation (kg/s), Fraction soluté entrée (0-1), Fraction soluté concentrat (0-1), Nombre d'effets, Pression vapeur vive (bar), Pression évaporation (bar), Chaleur massique produit (kJ/kg·K), T° alimentation (°C), … (17 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.MultiEffectEvaporator.MultiEffectEvaporator``
     - :doc:`../002-thermodynamic_cycles/dessalement_evaporation`
   * - |ic_800| **Osmose inverse**

       ``reverse_osmosis.py``
     - Nœud Osmose inverse (ReverseOsmosis) — dessalement.

       *Réglages* : Débit perméat (kg/s), Taux de conversion (0-1), Salinité alimentation (g/L), Salinité perméat (g/L), Température (°C), Coeff. van't Hoff (-), Pression appliquée (bar), Rendement pompe HP (-), … (12 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.ReverseOsmosis.ReverseOsmosis``
     - :doc:`../002-thermodynamic_cycles/dessalement_evaporation`
   * - |ic_810| **Dessalement MSF**

       ``msf.py``
     - Nœud MSF — dessalement flash multi-étagé (Multi-Stage Flash).

       *Réglages* : Distillat visé (kg/s), Nombre d'étages, T° tête de saumure (°C), T° basse (°C), Chaleur massique saumure (kJ/kg·K), Efficacité par étage (-), Pression flash réf. (bar), Latente vapeur vive eff. (kJ/kg), … (11 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.MSF.MSF``
     - :doc:`../002-thermodynamic_cycles/dessalement_evaporation`
   * - |ic_812| **Liquéfacteur de gaz (Linde, Claude)**

       ``liquefaction_and_packing.py``
     - Liquéfacteur de gaz, cycles de Linde-Hampson et de Claude (BILAN à consignes).

       *Réglages* : Haute pression (Pa), Température après compression (vide = gaz entrant) (K), Écart au bout chaud (K), Efficacité de l'échangeur (au lieu de l'écart), Fraction envoyée à la turbine (claude), Température à la turbine (claude) (K), Rendement isentropique de la turbine (claude), Rendement isotherme (isotherme), … (14 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Liquefaction.GasLiquefier``
     - :doc:`../002-thermodynamic_cycles/liquefaction_gaz`
   * - |ic_813| **Colonne à garnissage (existante)**

       ``liquefaction_and_packing.py``
     - Colonne à garnissage donnée : engorgement, perte de charge et rétention (COMPORTEMENT).

       *Réglages* : Diamètre de la colonne (m), Hauteur de garnissage (m), Débit de gaz (si entrée non reliée) (kg/s), Masse volumique du gaz (kg/m3), Viscosité du gaz (Pa.s), Débit de liquide (si entrée non reliée) (kg/s), Masse volumique du liquide (kg/m3), Viscosité du liquide (contrôle du domaine) (Pa.s), … (14 au total)
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``Separation.PackedColumn``
     - :doc:`../002-thermodynamic_cycles/colonne_garnissage`
   * - |ic_814| **Colonne à garnissage (diamètre)**

       ``liquefaction_and_packing.py``
     - Diamètre d'une colonne à garnissage (DIMENSIONNEMENT).

       *Réglages* : Part de l'engorgement visée, Perte de charge maximale (stichlmair) (Pa/m), Débit de gaz (si entrée non reliée) (kg/s), Masse volumique du gaz (kg/m3), Viscosité du gaz (stichlmair) (Pa.s), Débit de liquide (si entrée non reliée) (kg/s), Masse volumique du liquide (kg/m3), Viscosité du liquide (Pa.s), … (18 au total)
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``Separation.PackedColumnDesign``
     - :doc:`../002-thermodynamic_cycles/colonne_garnissage`
   * - |ic_815| **Hauteur de garnissage (HETP, NUT)**

       ``liquefaction_and_packing.py``
     - Hauteur de garnissage, par HETP ou par unités de transfert (DIMENSIONNEMENT).

       *Réglages* : Nombre d'étages théoriques (HETP), HETP donnée (HETP) (m), Tension superficielle (HETP intalox) (N/m), Viscosité du liquide (HETP intalox) (Pa.s), Débit molaire de gaz (mol/s), Débit molaire de liquide (mol/s), Pente d'équilibre m (y = m x), Fraction molaire du gaz entrant (bas), … (19 au total)
     - aucun port matière ; prise de signal
     - ``Separation.PackedBedHeight``
     - :doc:`../002-thermodynamic_cycles/colonne_garnissage`
   * - |ic_816| **Distillation discontinue**

       ``liquefaction_and_packing.py``
     - Distillation discontinue d'un mélange binaire : Rayleigh, reflux constant, distillat constant.

       *Réglages* : Charge (mol), Fraction molaire du léger dans la charge, Valeur du critère d'arrêt, Étages théoriques, bouilleur compris, Reflux (reflux_constant), Fraction du distillat (distillat_constant), Débit de vapeur (mol/s), Volatilité relative (volatilite), … (14 au total)
     - aucun port matière ; prise de signal
     - ``Distillation.BatchDistillation``
     - :doc:`../002-thermodynamic_cycles/distillation_discontinue`
   * - |ic_822| **Flash triphasique (NRTL)**

       ``three_phase_flash.py``
     - Nœud Flash triphasique (NRTL) : décanteur liquide-liquide-vapeur à T et P imposées, équivalent du bloc « Flash3 » d'Aspen Plus.

       *Réglages* : Constituants (noms thermo), Alimentations cumulées, constituant:kg/h, NRTL i/j: AIJ AJI BIJ BJI CIJ ; …, Température du flash (°C), Pression du flash (bar), Constituant clé de la 2e phase liquide (vide = la plus dense)
     - 1 entrée(s) / 3 sortie(s), fluide ; prise de signal
     - ``Separation.ThreePhaseFlash``
     - :doc:`../002-thermodynamic_cycles/decanteur_nrtl`
   * - |ic_824| **Absorbeur / stripper de Kremser**

       ``kremser_cascade.py``
     - Nœud Absorbeur / stripper de Kremser : cascade à contre-courant à UNE section, N étages d'équilibre, méthode de groupe (équivalent de l'« Absorber » simplifié des simulateurs de procédés).

       *Réglages* : Étages d'équilibre N, Vapeur entrante en pied, espèce:débit molaire, Liquide entrant en tête, espèce:débit molaire, K-values espèce:K (mode Saisies), T moyenne des entrées, flash PR (°C), P moyenne, flash PR (kPa), K-values
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``Separation.KremserCascade``
     - :doc:`../002-thermodynamic_cycles/separation`
   * - |ic_826| **Colonne rigoureuse NRTL (RadFrac)**

       ``activity_column.py``
     - Nœud Colonne rigoureuse NRTL : colonne à étages d'équilibre γ-φ (vapeur idéale), condenseur total, spécifications D et reflux — l'équivalent du bloc RadFrac d'Aspen Plus avec la méthode de propriétés NRTL.

       *Réglages* : Étages N (condenseur = 1, rebouilleur = N), Constituants (thermo, séparés par « ; »), Paramètres NRTL (JSON [[i, j, aij, aji, bij, bji, alpha], ...]), Antoine PLXANT (JSON {espèce: [C1..C7]}, T en K), Pression du condenseur (Pa), Pression du rebouilleur (Pa), Alimentations liquides étage:débit:z1/.../zn[:T °C] ; ..., Distillat D (unité des débits), … (11 au total)
     - aucun port matière ; prise de signal
     - ``Distillation.ActivityColumn``
     - :doc:`../002-thermodynamic_cycles/colonne_nrtl`
   * - |ic_827| **Séparateur de constituants (split fractions)**

       ``component_separator.py``
     - Nœud Séparateur de constituants : séparation SPÉCIFIÉE par espèce (« split fractions »), équivalent du « Sep » / « Component Splitter » des simulateurs de procédés (Aspen Plus Sep, HYSYS Component Splitter).

       *Réglages* : Alimentation, espèce:débit (unité libre), Split fractions vers le produit 1, espèce:SF (0-1)
     - aucun port matière ; prise de signal
     - ``Separation.ComponentSeparator``
     - :doc:`../002-thermodynamic_cycles/separation`
   * - |ic_828| **Cristalliseur évaporatif**

       ``evaporative_crystallizer.py``
     - Nœud Cristalliseur évaporatif : bilan matière d'un cristalliseur à un sel, éventuellement hydraté (équivalent du bloc « Crystallizer » d'Aspen Plus en spécification de solubilité).

       *Réglages* : Solution entrante (masse, unité libre), Titre en sel anhydre (fraction massique), Fraction de l'eau entrante évaporée (0-1), Solubilité à T de marche (g sel anhydre / kg d'eau), Molécules d'eau de l'hydrate (0 = anhydre), Masse molaire du sel anhydre (g/mol), Masse molaire de l'eau (g/mol)
     - 1 entrée(s) / 3 sortie(s), fluide ; prise de signal
     - ``Separation.EvaporativeCrystallizer``
     - :doc:`../002-thermodynamic_cycles/separation`
   * - |ic_834| **Séchage en lit épais (grains)**

       ``cold_drying_adsorption.py``
     - Séchage en lit épais fixe (grains, granulés) traversé par l'air chaud (COMPORTEMENT, modèle logarithmique).

       *Réglages* : Section du lit (m2), Profondeur du lit (m), Masse de solide sec par volume de lit (kg/m3), Teneur en eau initiale (kg/kg sec), Teneur en eau d'équilibre (kg/kg sec), Constante de séchage en couche mince (1/s), Chaleur de vaporisation de l'eau du grain (J/kg), Température d'équilibre de l'air dans le grain humide (°C), … (15 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.ProcessDryer.DeepBedDryer``
     - :doc:`../002-thermodynamic_cycles/sechage_lit_epais`
   * - |ic_835| **Séchage par diffusion interne**

       ``cold_drying_adsorption.py``
     - Séchage limité par la diffusion interne de l'eau (COMPORTEMENT) : durée, ou teneur en eau après une durée.

       *Réglages* : Épaisseur ou diamètre (m), Deuxième dimension, ou hauteur du cylindre fini (m), Troisième dimension (m), Diffusivité dans la direction 1 (m2/s), Diffusivité dans la direction 2 (vide = direction 1) (m2/s), Diffusivité dans la direction 3 (vide = direction 1) (m2/s), Coefficient de transfert de masse (vide = surface à l'équilibre) (m/s), Teneur en eau initiale (kg/kg sec), … (15 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.ProcessDryer.DiffusionDrying``
     - :doc:`../002-thermodynamic_cycles/sechage_diffusion_interne`
   * - |ic_836| **Lit d'adsorption (existant)**

       ``cold_drying_adsorption.py``
     - Lit fixe d'adsorption EXISTANT : courbe de percée, durée avant percée et part du lit utilisée (COMPORTEMENT).

       *Réglages* : Diamètre du lit (m), Longueur du lit (m), Porosité du lit, Masse d'adsorbant par volume de lit (kg/m3), Débit de gaz (sans effet si relié) (m3/s), Teneur du gaz à l'entrée (kg/m3), Teneur admise en sortie sur entrée, Charge d'équilibre à la teneur d'entrée (kg/kg), … (13 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Separation.AdsorptionBed``
     - :doc:`../002-thermodynamic_cycles/adsorption_lit_percee`
   * - |ic_837| **Lit d'adsorption (dimensionnement)**

       ``cold_drying_adsorption.py``
     - Lit d'adsorption : longueur et masse d'adsorbant pour une durée de service donnée (DIMENSIONNEMENT).

       *Réglages* : Durée de service avant percée (s), Diamètre du lit (vide = par la vitesse) (m), Vitesse superficielle (m/s), Porosité du lit, Masse d'adsorbant par volume de lit (kg/m3), Débit de gaz (sans effet si relié) (m3/s), Teneur du gaz à l'entrée (kg/m3), Teneur admise en sortie sur entrée, … (14 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Separation.AdsorptionBedDesign``
     - :doc:`../002-thermodynamic_cycles/adsorption_lit_percee`
   * - |ic_880| **Générateur (désorbeur)**

       ``desorber.py``
     - Noeud Desorber (generateur) d'une machine a absorption -- tout couple.

       *Réglages* : T° générateur (°C), Pression condenseur (kPa), Couple, Vapeur produite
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

       *Réglages* : Coefficients K (espece:K, ...), T du flash (C), modes CoolProp, V/F impose (0 = T saisie ; T alors cherchee), modes CoolProp, Debit molaire d'alimentation (0 = deduit), Masses molaires kg/mol (espece:M, ...), Source des K, Test de stabilite (Michelsen, modes CoolProp)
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

       *Réglages* : Alimentation, fractions molaires (noms CoolProp), Clé légère, Clé lourde, Récupération clé légère au distillat (-), Récupération clé lourde au résidu (-), Débit d'alimentation (kg/s), Pression de colonne (bar), État thermique de l'alimentation q (-), … (11 au total)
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

Libellé de la palette : « Echange thermique » — 46 nœud(s).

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

       *Réglages* : Perte de pression (bar), Temp. cible (°C), Puissance imposée (kW), Taux de charge u (0-1), charge partielle, Puissance nominale (kW), charge partielle, Surchauffe ou sous-refroidissement (K), sortie saturée, Consigne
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
   * - |ic_481| **Conduite de gaz longue distance**

       ``gas_and_refrigerant_lines.py``
     - Longue conduite de gaz, régime permanent isotherme (COMPORTEMENT : D, L donnés).

       *Réglages* : Diamètre intérieur (m), Longueur (m), Pression de sortie imposée (debit, P_entree) (Pa), Efficacité de la conduite E, Densité par rapport à l'air (vide : fluide de l'entrée), Température moyenne (vide : celle de l'entrée) (°C), Facteur Z donné, Température de base (°C), … (15 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.GasPipeline``
     - :doc:`../004-hydraulic/conduite_gaz`
   * - |ic_482| **Diamètre d'une conduite de gaz**

       ``gas_and_refrigerant_lines.py``
     - Diamètre d'une longue conduite de gaz (DIMENSIONNEMENT : débit, P1 et P2 donnés).

       *Réglages* : Longueur (m), Pression de sortie (Pa), Efficacité de la conduite E, Densité par rapport à l'air (vide : fluide de l'entrée), Température moyenne (vide : celle de l'entrée) (°C), Facteur Z donné, Température de base (°C), Pression de base (Pa), … (14 au total)
     - 1 entrée(s) / 0 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.GasPipelineDesign``
     - :doc:`../004-hydraulic/conduite_gaz`
   * - |ic_483| **Conduite adiabatique avec frottement (Fanno)**

       ``gas_and_refrigerant_lines.py``
     - Conduite adiabatique avec frottement alimentée par un réservoir : écoulement de Fanno (COMPORTEMENT).

       *Réglages* : Diamètre intérieur (m), Longueur (m), Contre-pression (debit ; vide : écoulement bloqué) (Pa), Coefficient de frottement de Darcy donné, Rugosité (m), Rapport des chaleurs massiques donné, Masse molaire donnée (kg/mol), Grandeur calculée
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.FannoPipe``
     - :doc:`../004-hydraulic/conduite_fanno`
   * - |ic_484| **Conduite gaz-liquide**

       ``gas_and_refrigerant_lines.py``
     - Conduite gaz-liquide SANS changement de phase : air et eau, gaz et huile (COMPORTEMENT).

       *Réglages* : Diamètre intérieur (m), Longueur (m), Pente (90 : vertical montant) (°), Rugosité (m), Constante C de Chisholm donnée, Débit de gaz (sans raccord) (kg/s), Masse volumique du gaz (sans raccord) (kg/m3), Viscosité du gaz (sans raccord) (Pa.s), … (14 au total)
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.TwoPhasePipe``
     - :doc:`../004-hydraulic/conduite_gaz_liquide`
   * - |ic_485| **Tuyauterie frigorifique**

       ``gas_and_refrigerant_lines.py``
     - Tuyauterie frigorifique : aspiration, refoulement ou liquide, chute de température de saturation (COMPORTEMENT).

       *Réglages* : Diamètre intérieur (m), Longueur droite (m), Longueur équivalente des raccords (m), Dénivelé montant (m), Rugosité (cuivre 1,5e-6) (m), Gradient minimal de retour d'huile (Pa/m)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.RefrigerantLine``
     - :doc:`../004-hydraulic/tuyauterie_frigorifique`
   * - |ic_486| **Diamètre d'une tuyauterie frigorifique**

       ``gas_and_refrigerant_lines.py``
     - Diamètre d'une tuyauterie frigorifique en cuivre (DIMENSIONNEMENT).

       *Réglages* : Longueur droite (m), Longueur équivalente des raccords (m), Dénivelé montant (m), Chute de température de saturation maximale (K), Vitesse maximale (m/s), Vitesse minimale (m/s), Gradient minimal de retour d'huile (Pa/m), Rugosité (cuivre 1,5e-6) (m)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.RefrigerantLineDesign``
     - :doc:`../004-hydraulic/tuyauterie_frigorifique`
   * - |ic_489| **Purge de chaudière : économie**

       ``utility_savings.py``
     - Purge de déconcentration d'une chaudière : économie avant/après (BILAN).

       *Réglages* : Vapeur produite (sans raccord) (kg/s), Pression absolue de chaudière (sans raccord) (Pa), Taux de purge avant, Taux de purge après, Salinité de l'eau alimentaire (remplace les taux) (mg/l), Salinité en chaudière avant (mg/l), Salinité en chaudière après (mg/l), Température de l'eau d'appoint (°C), … (13 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.FlashTank.BlowdownSavings``
     - :doc:`../002-thermodynamic_cycles/purge_condensats_economies`
   * - |ic_491| **Retour de condensats : économie**

       ``utility_savings.py``
     - Retour de condensats et vapeur de détente : économie avant/après (BILAN).

       *Réglages* : Débit de condensats (sans raccord) (kg/s), Pression absolue du procédé (sans raccord) (Pa), Pression absolue de la bâche (Pa), Part de condensats rendue, avant, Part de condensats rendue, après, Part de vapeur de détente utilisée, avant, Part de vapeur de détente utilisée, après, Température de retour (vide : saturation de la bâche) (°C), … (11 au total)
     - 1 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.FlashTank.CondensateReturnSavings``
     - :doc:`../002-thermodynamic_cycles/purge_condensats_economies`
   * - |ic_492| **Relevé de purgeurs**

       ``utility_savings.py``
     - Relevé de purgeurs, un par un : vapeur perdue et économie après réparation (BILAN).

       *Réglages* : Purgeurs (repère, D mm, P amont, P aval bar abs, état, service, h/an), Coefficient de débit (isentropique), Température de l'eau d'appoint (°C), Rendement de la chaudière, Débit de vapeur perdue
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.SteamTrapSurvey``
     - :doc:`../004-hydraulic/releve_purgeurs`
   * - |ic_493| **Vannes et brides nues**

       ``utility_savings.py``
     - Vannes et brides nues : chaleur économisée par une housse isolante (BILAN).

       *Réglages* : Température du fluide (sans raccord) (°C), Diamètre nominal (mm), Nombre de vannes ou de brides, Longueur de tube nu équivalente à une pièce (m), Épaisseur d'isolant (longueur_equivalente) (m), Émissivité de la surface nue (longueur_equivalente), Température ambiante (longueur_equivalente) (°C), Rendement de la chaudière, … (10 au total)
     - 1 entrée(s) / 0 sortie(s), fluide ; prise de signal
     - ``HeatTransfer.BareFittingLoss``
     - :doc:`../001-heat_transfer/vannes_brides_nues`
   * - |ic_495| **Echangeur discretise**

       ``discretized_hex.py``
     - Noud Echangeur discretise (contre-courant) : UA et N imposes -> sorties.

       *Réglages* : Coeff global U (W/m2K), Surface A (m2), Nombre de noeuds N (-), Iterations max (-), Tolerance (K), Doublements de N si le tir echoue (-)
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.HEX.TwoStreamDiscretizedCounterflowHEX``
     - :doc:`../002-thermodynamic_cycles/echangeurs`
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
     - :doc:`../002-thermodynamic_cycles/ejecteur_tour_refroidissement`, :doc:`../002-thermodynamic_cycles/free_cooling_eau`
   * - |ic_735| **Plancher chauffant (dimensionnement)**

       ``thermal_equipment_design.py``
     - RadiantFloorDesign -- plancher chauffant ou rafraîchissant à eau (DESIGN).

       *Réglages* : Flux utile vers la pièce (négatif = rafraîchissement) (W/m2), Température d'air (°C), Température moyenne des autres parois (vide = air) (°C), Surface active (m2), Pas des tubes (m), Diamètre extérieur du tube (m), Diamètre intérieur du tube (m), Conductivité du tube (0,38 : PEX, Table 2) (W/(m.K)), … (16 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.RadiantPanel.RadiantFloorDesign``
     - :doc:`../002-thermodynamic_cycles/chauffage_eau_chaude`
   * - |ic_745| **Économiseur à condensation**

       ``process_utilities.py``
     - Économiseur à condensation (CONSIGNE) : température de sortie des fumées imposée -> bilan.

       *Réglages* : Débit de fumées humides (kg/s), Composition molaire humide {CO2, H2O, N2, O2...}, Fumées à l'entrée (°C), Fumées à la sortie (consigne) (°C), Pression des fumées (Pa)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.CondensingEconomizer.CondensingEconomizer``
     - :doc:`../002-thermodynamic_cycles/cheminee_four_economiseur`
   * - |ic_753| **Condenseur de surface (consigne)**

       ``process_utilities.py``
     - Condenseur de surface -- CONSIGNE (pression de condensation imposee).

       *Réglages* : Pression de condensation (None = pression d'entrée) (bar), Sous-refroidissement du condensat (K), Température de sortie d'eau (None = débit d'eau donné) (°C), Perte de charge côté eau (Pa)
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.SurfaceCondenser.SurfaceCondenser``
     - :doc:`../002-thermodynamic_cycles/centrale_vapeur`
   * - |ic_754| **Condenseur de surface (existant)**

       ``process_utilities.py``
     - Condenseur de surface -- COMPORTEMENT (materiel donne -> pression).

       *Réglages* : Conductance globale (méthode UA) (W/K), Coefficient d'échange global (méthode U_A) (W/(m2.K)), Surface d'échange (méthodes U_A et HEI) (m2), Constante HEI du diamètre de tube (SI) (W/(m2.K)/(m/s)^0.5), Vitesse de l'eau dans les tubes (HEI) (m/s), Facteur HEI de température d'entrée d'eau, Facteur HEI de matériau et épaisseur de tube, Facteur de propreté, … (11 au total)
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.SurfaceCondenser.SurfaceCondenser``
     - :doc:`../002-thermodynamic_cycles/centrale_vapeur`
   * - |ic_755| **Condenseur de surface (dimensionnement)**

       ``process_utilities.py``
     - Condenseur de surface -- DESIGN (consigne + U -> surface et faisceau).

       *Réglages* : Pression de condensation visée (bar), Température de sortie d'eau visée (None = débit d'eau donné) (°C), Sous-refroidissement du condensat (K), Coefficient d'échange global (W/(m2.K)), Constante HEI (remplace U si donnée) (W/(m2.K)/(m/s)^0.5), Facteur HEI de température d'entrée d'eau, Facteur HEI de matériau et épaisseur de tube, Facteur de propreté, … (12 au total)
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.SurfaceCondenser.SurfaceCondenser``
     - :doc:`../002-thermodynamic_cycles/centrale_vapeur`
   * - |ic_757| **Cuve discontinue (chauffe ou refroidissement)**

       ``process_utilities.py``
     - BatchVessel -- mise en température d'une charge en cuve (COMPORTEMENT).

       *Réglages* : Masse de la charge (kg), Chaleur massique de la charge (J/kg/K), Température initiale (°C), Température à atteindre (mode durée) (°C), Durée imposée (mode température) (s), Coefficient global d'échange (W/m2/K), Surface d'échange (m2), Débit de recirculation (échangeur externe) (kg/s), … (13 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Tank.BatchVessel``
     - :doc:`../002-thermodynamic_cycles/cuve_discontinue_agitation`
   * - |ic_770| **Capteur solaire thermique**

       ``solar_collector.py``
     - Nœud Capteur solaire thermique (SolarThermalCollector) : rendement selon la norme EN ISO 9806 (η0, a1, a2).

       *Réglages* : Surface capteur (m²), Rendement optique η0 (-), Coeff. a1 (W/m².K), Coeff. a2 (W/m².K²), Éclairement G (W/m²), T° ambiante (°C), Modificateur d'angle Kθ (-), Température de référence
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.SolarThermalCollector.SolarThermalCollector``
     - :doc:`../002-thermodynamic_cycles/geothermie_solaire`
   * - |ic_771| **Ventilo-convecteur (dimensionnement)**

       ``electrical_design.py``
     - FanCoilDesign -- ventilo-convecteur : débit d'air et puissance de batterie (DESIGN).

       *Réglages* : Charge sensible du local (valeur positive) (W), Apport latent du local (W), Température du local (°C), Humidité relative du local (consigne, en chaud) (%), Température de soufflage (vide si débit imposé) (°C), Humidité relative au soufflage (en froid) (%), Débit d'air sec imposé (vide = calculé) (kg/s), Air neuf, à son état extérieur (m3/h), … (15 au total)
     - aucun port matière ; prise de signal
     - ``AHU.FanCoil.FanCoilDesign``
     - :doc:`../002-thermodynamic_cycles/chauffage_eau_chaude`
   * - |ic_772| **Épaisseur économique de calorifuge**

       ``electrical_design.py``
     - EconomicInsulationThickness -- épaisseur économique de calorifuge d'une tuyauterie (DESIGN).

       *Réglages* : Diamètre extérieur du tube (mm), Conductivité de l'isolant à sa température moyenne (W/(m.K)), Température de la face chaude (°C), Température ambiante (°C), Coefficient d'échange extérieur (tabulation) (W/(m2.K)), Durée d'évaluation (heures de fonctionnement) (h), Prix de la chaleur utile (€/MWh), Épaisseurs du devis (tabulation) (mm), … (11 au total)
     - aucun port matière ; prise de signal
     - ``HeatTransfer.EconomicInsulationThickness``
     - :doc:`../001-heat_transfer/epaisseur_economique`
   * - |ic_796| **Conduite enterrée**

       ``buried_pipes.py``
     - Conduite enterrée seule, nue ou calorifugée.

       *Réglages* : Température du fluide (vide : celle du port d'entrée) (°C), Diamètre de la surface à la température du fluide (m), Couches vers le sol : épaisseur_mm\|k ; ..., Profondeur de l'axe (m), Conductivité du sol (W/(m.K)), Température du sol non perturbé (°C), Coefficient d'échange en surface du sol (vide : négligé) (W/(m2.K)), Longueur (m), … (9 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``HeatTransfer.BuriedPipe``
     - :doc:`../001-heat_transfer/conduite_enterree`
   * - |ic_797| **Conduites enterrées : aller et retour**

       ``buried_pipes.py``
     - Deux conduites enterrées voisines (aller et retour).

       *Réglages* : Température du fluide 1 (vide : port d'entrée) (°C), Température du fluide 2 (vide : port d'entrée) (°C), Diamètre 1 à la température du fluide (m), Diamètre 2 à la température du fluide (m), Couches 1 : épaisseur_mm\|k ; ..., Couches 2 : épaisseur_mm\|k ; ..., Profondeur de l'axe 1 (m), Profondeur de l'axe 2 (m), … (16 au total)
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``HeatTransfer.BuriedPipe``
     - :doc:`../001-heat_transfer/conduite_enterree`
   * - |ic_798| **Conduites en caniveau ou en fourreau**

       ``buried_pipes.py``
     - Une ou deux conduites dans un caniveau rectangulaire ou un fourreau circulaire enterré, plein d'air.

       *Réglages* : Température du fluide 1 (vide : port d'entrée) (°C), Température du fluide 2 (vide : port d'entrée) (°C), Diamètre 1 à la température du fluide (m), Diamètre 2 (vide : une seule conduite) (m), Couches 1 : épaisseur_mm\|k ; ..., Couches 2 : épaisseur_mm\|k ; ..., Profondeur du centre du caniveau ou du fourreau (m), Largeur intérieure (caniveau) (m), … (21 au total)
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``HeatTransfer.BuriedPipe``
     - :doc:`../001-heat_transfer/conduite_enterree`
   * - |ic_799| **Température du sol**

       ``buried_pipes.py``
     - Température du sol non perturbé à la profondeur z.

       *Réglages* : Profondeur (m), Température moyenne annuelle en surface (°C), Amplitude annuelle en surface (moyenne à crête) (K), Diffusivité du sol (vide : calculée) (m2/s), Conductivité du sol (W/(m.K)), Masse volumique du sol sec (kg/m3), Teneur en eau (base sèche) (%), Jour de l'année (saison « jour ») (jour), … (10 au total)
     - aucun port matière ; prise de signal
     - ``HeatTransfer.BuriedPipe``
     - :doc:`../001-heat_transfer/conduite_enterree`
   * - |ic_801| **Isolant d'une conduite enterrée (dimensionnement)**

       ``buried_pipes.py``
     - Épaisseur d'isolant d'une conduite enterrée pour une perte ou une température visée (DESIGN).

       *Réglages* : Température du fluide (°C), Diamètre de la surface à la température du fluide (m), Couches vers le sol : épaisseur_mm\|k ; ..., Numéro de la couche à dimensionner, Numéro de la couche à protéger (cible « couche_protegee »), Profondeur de l'axe (m), Conductivité du sol (W/(m.K)), Température du sol non perturbé (°C), … (14 au total)
     - aucun port matière ; prise de signal
     - ``HeatTransfer.BuriedPipeDesign``
     - :doc:`../001-heat_transfer/conduite_enterree`
   * - |ic_839| **Roue thermique (efficacité-NTU)**

       ``cold_drying_adsorption.py``
     - Roue thermique (régénérateur rotatif à contre-courant) : efficacité par sa géométrie et sa vitesse (COMPORTEMENT).

       *Réglages* : Diamètre de la roue (m), Diamètre du moyeu (m), Épaisseur de matrice (dans le sens des gaz) (m), Roues en parallèle, Vitesse de rotation (tr/min), Compacité (surface d'échange par volume) (m2/m3), Porosité de la matrice, Masse volumique du matériau (kg/m3), … (17 au total)
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.HEX.RotaryRegenerator``
     - :doc:`../002-thermodynamic_cycles/roue_thermique_ntu`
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

       *Réglages* : Couches (épaisseur mm \| λ ou matériau ; …), de l'extérieur vers l'intérieur, Température côté intérieur Ti (°C), Température de l'air extérieur Te (°C), Surface A (m²), Convection côté Ti, hi (W/m².K), Convection côté Te, he (W/m².K), Heures de fonctionnement (h/an ; 0 = sans énergie annuelle)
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

Libellé de la palette : « Reacteurs » — 9 nœud(s).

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

       *Réglages* : Débit combustible (kg/s ; ignoré si combustible relié), PCI combustible (MJ/kg), Rendement combustion (-), Refroidissement (kW), Composition du combustible (facultatif, ex. CH4:0.95, N2:0.05), Air stœchiométrique saisi (kg/kg, 0 = calculé ou sans garde), Sortie fumées : température de référence du PCI (°C), Sortie fumées : T du combustible non relié (°C, vide = référence), … (9 au total)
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

       *Réglages* : Alimentation, fractions molaires (noms Cantera), Produits possibles (vide = tout le mécanisme), Débit d'alimentation (kg/s), Pression (bar), T de sortie, mode T imposée (K), T d'alimentation (K) : adiabatique ou alimentation saisie, Mode, Alimentation (mode T imposée)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.GibbsReactor.GibbsReactor``
     - :doc:`../002-thermodynamic_cycles/combustion_moteurs`, :doc:`../002-thermodynamic_cycles/hydrogene_piles`
   * - |ic_823| **Réacteur piston (gaz)**

       ``plug_flow_reactor.py``
     - Nœud Réacteur piston (gaz) : équivalent du bloc RPlug pour UNE réaction en loi de puissance (k = exp(ln A - (E/R)/T)), gaz parfait, pression constante, adiabatique ou refroidi à température imposée.

       *Réglages* : Constituants (noms chemicals), Stœchiométrie espèce:coef, Ordres espèce:ordre, ln A (A en mol, m3, s), E/R (K), Alimentation, fractions molaires, Débit (kg/h), Température d'entrée (K), … (20 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.PlugFlowReactor.PlugFlowReactor``
     - :doc:`../002-thermodynamic_cycles/reacteurs_cinetiques`
   * - |ic_825| **Réacteur agité continu (liquide)**

       ``stirred_tank_reactor.py``
     - Nœud Réacteur agité continu (liquide) : équivalent du bloc RCSTR (T et P imposées, phase « liquide seule », volume de réaction imposé), réactions en loi de puissance.

       *Réglages* : Constituants (noms chemicals), Alimentations espèce:kmol/s:T(K), …, Volume de liquide (m3), Température (K), Pression (bar), Stœchiométrie espèce:coef (1 réaction), Ordres espèce:ordre, A (r en mol/m3.s, C en mol/m3), … (12 au total)
     - 2 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.StirredTankReactor.StirredTankReactor``
     - :doc:`../002-thermodynamic_cycles/reacteurs_cinetiques`
   * - |ic_940| **Gazéifieur biomasse**

       ``gasifier.py``
     - Nœud Gazéifieur — gazéification de biomasse en lit fixe (downdraft).

       *Réglages* : Atomes C (par motif), Atomes H (par motif), Atomes O (par motif), Atomes N (par motif), Flux de carbone (mol/s, 0 = déduit de la biomasse), Pression (atm), Biomasse sèche (kg/s), Humidité massique (-), … (12 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Gasifier.Gasifier``
     - :doc:`../002-thermodynamic_cycles/hydrogene_piles`
   * - |ic_941| **Oxy-combustion**

       ``oxy_combustion.py``
     - Nœud Oxy-combustion — combustion sous oxygène pur avec recyclage de fumées.

       *Réglages* : Débit combustible (kg/s), Débit molaire combustible (mol/s, 0 = débit massique), Formule C,H,O (vide = table du combustible), PCI molaire (kJ/mol, 0 = table du combustible), Excès d'O2 (-), CO2 recyclé (kg/s), H2O recyclée (kg/s), T° oxydant/diluant (°C), … (10 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.OxyCombustion.OxyCombustion``
     - :doc:`../002-thermodynamic_cycles/combustion_moteurs`

Production d'utilité
--------------------

Libellé de la palette : « Production d'utilite » — 35 nœud(s).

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

       *Réglages* : T° sortie eau (°C), T° fumées (°C), O2 mesuré sec (%), CO fumées (ppm), Débit GN (Nm3/h, 0=auto), T° ambiante (°C), Humidité relative (%), Pression atm (mbar), … (22 au total)
     - 1 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Combustion.FlueGasAnalysis``, ``ThermodynamicCycles.Combustion.NG_Boiler_Efficiency_EN1295X``
     - :doc:`../002-thermodynamic_cycles/analyse_fumees`, :doc:`../002-thermodynamic_cycles/ng_boiler_efficiency`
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

       *Réglages* : Puissance nominale S_n (kVA), Pertes à vide P0 (kW), Pertes en charge Pcc (kW), Tension de court-circuit Ucc (%), Courant à vide I0 (%), Charge totale S_ch (kVA), Transformateurs en parallèle (-), Heures en charge par an (h), … (13 au total)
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
     - :doc:`../002-thermodynamic_cycles/ng_heating_value`, :doc:`../002-thermodynamic_cycles/combustion_moteurs`
   * - |ic_716| **Givrage d'une plaque froide**

       ``frost_plate.py``
     - Nœud « Givrage d'une plaque froide » (op 716, autonome, sans port).

       *Réglages* : T° air (°C), Humidité absolue air (g/kg as), Vitesse d'air (m/s), Longueur de plaque (m), Largeur de plaque (m), T° paroi froide (°C), Durée (min), Pas de temps (s), … (10 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Frost.CroissanceDuGivre``, ``ThermodynamicCycles.Frost.Air``
     - :doc:`../002-thermodynamic_cycles/givrage`
   * - |ic_731| **Cheminée (tirage)**

       ``thermal_equipment_design.py``
     - Cheminée à tirage naturel (COMPORTEMENT) : hauteur, diamètre et débit donnés -> dépression disponible.

       *Réglages* : Débit de fumées (kg/s), Température moyenne des fumées (°C), Multiplicateur de l'écart de température (Fig. 3), Température extérieure (°C), Pression atmosphérique locale (Pa), Hauteur au-dessus du raccordement (m), Diamètre intérieur (m), Longueur du conduit de raccordement (m), … (14 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Chimney.Chimney``
     - :doc:`../002-thermodynamic_cycles/cheminee_four_economiseur`
   * - |ic_732| **Cheminée (dimensionnement)**

       ``thermal_equipment_design.py``
     - Dimensionnement d'une cheminée (DESIGN) : diamètre, hauteur ou surpression de ventilateur.

       *Réglages* : Débit de fumées (kg/s), Température moyenne des fumées (°C), Température extérieure (°C), Pression atmosphérique locale (Pa), Dépression exigée par l'appareil (Pa), Hauteur (si donnée) (m), Diamètre intérieur (si donné) (m), Longueur du conduit de raccordement (m), … (11 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Chimney.ChimneyDesign``
     - :doc:`../002-thermodynamic_cycles/cheminee_four_economiseur`
   * - |ic_733| **Four industriel (bilan)**

       ``thermal_equipment_design.py``
     - Four industriel à combustible (COMPORTEMENT) : rendements direct et indirect d'après des mesures.

       *Réglages* : Débit de combustible mesuré (kg/s), Débit de charge (kg/s), Chaleur massique moyenne de la charge (J/(kg.K)), Charge à l'entrée (°C), Charge à la sortie (°C), Pouvoir calorifique supérieur (J/kg), Air théorique par kg de combustible (kg/kg), Hydrogène du combustible (kg/kg), … (22 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.IndustrialFurnace.IndustrialFurnace``
     - :doc:`../002-thermodynamic_cycles/cheminee_four_economiseur`
   * - |ic_734| **Four industriel (puissance des brûleurs)**

       ``thermal_equipment_design.py``
     - Four industriel (DESIGN) : production visée -> débit de combustible et puissance des brûleurs.

       *Réglages* : Débit de charge (kg/s), Chaleur massique moyenne de la charge (J/(kg.K)), Charge à l'entrée (°C), Charge à la sortie (°C), Pouvoir calorifique supérieur (J/kg), Air théorique par kg de combustible (kg/kg), Hydrogène du combustible (kg/kg), Eau du combustible (kg/kg), … (21 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.IndustrialFurnace.IndustrialFurnaceDesign``
     - :doc:`../002-thermodynamic_cycles/cheminee_four_economiseur`
   * - |ic_736| **Ballon ECS (dimensionnement)**

       ``thermal_equipment_design.py``
     - DHWStorageDesign -- puissance et volume de stockage d'eau chaude sanitaire (DESIGN).

       *Réglages* : Nombre d'occupants, Température de production (°C), Température d'eau froide (°C), Rendement du producteur, Part utile du ballon, Niveau de consommation, Durée de pointe retenue (min)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Tank.DHWStorageDesign``
     - :doc:`../002-thermodynamic_cycles/chauffage_eau_chaude`
   * - |ic_743| **Dégazeur thermique**

       ``process_utilities.py``
     - Deaerator -- degazeur thermique de l'eau alimentaire de chaudiere (consigne de pression).

       *Réglages* : Pression absolue du dégazeur (bar), Fraction d'évent (0 = évent négligé), Base de la fraction d'évent
     - 3 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Deaerator.Deaerator``
     - :doc:`../002-thermodynamic_cycles/centrale_vapeur`
   * - |ic_752| **Chaudière vapeur à tubes d'eau**

       ``process_utilities.py``
     - Chaudière vapeur à tubes d'eau, à combustible gazeux -- modèle de BILAN (22/12/2026).

       *Réglages* : Pression du ballon (absolue) (bar), Perte de charge du surchauffeur (bar), Température de la vapeur (vide = saturée) (°C), Température d'eau en sortie d'économiseur (vide = sans économiseur) (°C), Débit de vapeur imposé (sinon débit d’eau alimentaire) (kg/s), Purge continue (fraction du débit de vapeur), TDS de l'eau alimentaire (purge calculée) (ppm), TDS admis dans l'eau de chaudière (ppm), … (22 au total)
     - 1 entrée(s) / 3 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.SteamBoiler.SteamBoiler``
     - :doc:`../002-thermodynamic_cycles/centrale_vapeur`
   * - |ic_761| **Câble (pertes et chute de tension)**

       ``electrical_design.py``
     - Câble ou jeu de barres en service : pertes Joule et chute de tension (COMPORTEMENT).

       *Réglages* : Tension (entre phases en triphasé) (V), Puissance active transitée (vide si courant donné) (kW), Courant (vide si puissance donnée) (A), Facteur de puissance, Longueur de la liaison (aller seul) (m), Section de l'âme (mm2), Température de l'âme (°C), Réactance linéique (0 pour la négliger) (ohm/km), … (16 au total)
     - aucun port matière ; prise de signal
     - ``Electrical.Cable``
     - :doc:`../012-electrical/cables_batterie_eclairage`
   * - |ic_762| **Section de câble**

       ``electrical_design.py``
     - Section de câble (DESIGN) : chute de tension admise et intensité admissible.

       *Réglages* : Tension (entre phases en triphasé) (V), Puissance active (vide si courant donné) (kW), Courant d'emploi (vide si puissance donnée) (A), Facteur de puissance, Majoration du courant, Longueur de la liaison (aller seul) (m), Chute de tension admise (%), Température de l'âme (°C), … (13 au total)
     - aucun port matière ; prise de signal
     - ``Electrical.CableDesign``
     - :doc:`../012-electrical/cables_batterie_eclairage`
   * - |ic_763| **Batterie de condensateurs (répartition)**

       ``electrical_design.py``
     - Batterie de condensateurs d'une installation (DESIGN) : puissance et emplacement.

       *Réglages* : Départs : liste de {P_kW, Q_kvar, R_ohm}, Tension entre phases (V), Tangente phi visée au poste principal, Puissance du transformateur (résonance) (kVA), Tension de court-circuit du transformateur (%), Emplacement, Gamme de condensateurs
     - aucun port matière ; prise de signal
     - ``Electrical.CapacitorBankDesign``
     - :doc:`../012-electrical/cables_batterie_eclairage`
   * - |ic_764| **Batterie stationnaire (dimensionnement)**

       ``electrical_design.py``
     - Batterie stationnaire (DESIGN) : capacité et association des éléments.

       *Réglages* : Puissance de la charge (vide si énergie donnée) (W), Énergie à fournir pendant l'autonomie (Wh), Autonomie (h), Tension de la batterie (V), Profondeur de décharge admise, Rendement onduleur et câbles, Rendement de la batterie, Tension d'un bloc (V), … (9 au total)
     - aucun port matière ; prise de signal
     - ``Electrical.StationaryBatteryDesign``
     - :doc:`../012-electrical/cables_batterie_eclairage`
   * - |ic_765| **Éclairage (installation existante)**

       ``electrical_design.py``
     - Éclairage intérieur d'un local rectangulaire (COMPORTEMENT, méthode du flux).

       *Réglages* : Longueur du local (m), Largeur du local (m), Hauteur du luminaire au-dessus du plan utile (m), Nombre de luminaires, Flux des lampes d'un luminaire (lm), Facteur d'utilisation (vide si table), Table du fabricant {K: UF}, Facteur de maintenance, … (17 au total)
     - aucun port matière ; prise de signal
     - ``Electrical.Lighting``
     - :doc:`../012-electrical/cables_batterie_eclairage`
   * - |ic_766| **Éclairage (nombre de luminaires)**

       ``electrical_design.py``
     - Projet d'éclairage intérieur (DESIGN) : nombre de luminaires, méthode du flux.

       *Réglages* : Longueur du local (m), Largeur du local (m), Hauteur du luminaire au-dessus du plan utile (m), Éclairement moyen à maintenir (lx), Flux des lampes d'un luminaire (lm), Facteur d'utilisation (vide si table), Table du fabricant {K: UF}, Facteur de maintenance, … (12 au total)
     - aucun port matière ; prise de signal
     - ``Electrical.LightingDesign``
     - :doc:`../012-electrical/cables_batterie_eclairage`
   * - |ic_791| **Chaudière de récupération (existante)**

       ``waste_heat_and_drives.py``
     - Chaudière de récupération existante : production de vapeur, conductances UA données (COMPORTEMENT).

       *Réglages* : Pression du ballon (absolue) (Pa), Conductance du surchauffeur (vide = sans surchauffeur) (W/K), Conductance du vaporiseur (W/K), Conductance de l’économiseur (vide = sans économiseur) (W/K), Purge continue / débit de vapeur, Pertes / chaleur cédée par le gaz, Perte de charge du surchauffeur (Pa), Perte de charge côté gaz (Pa), … (13 au total)
     - 2 entrée(s) / 3 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.WasteHeatBoiler.WasteHeatBoiler``
     - :doc:`../002-thermodynamic_cycles/chaudiere_recuperation`
   * - |ic_792| **Chaudière de récupération (dimensionnement)**

       ``waste_heat_and_drives.py``
     - Chaudière de récupération : profil de températures et conductances à partir du pincement et de l'approche (DESIGN).

       *Réglages* : Pression du ballon (absolue) (Pa), Pincement (K), Approche (vide = sans économiseur) (K), Température de vapeur (vide = saturée, sans surchauffeur) (K), Purge continue / débit de vapeur, Pertes / chaleur cédée par le gaz, Perte de charge du surchauffeur (Pa), Perte de charge côté gaz (Pa)
     - 2 entrée(s) / 3 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.WasteHeatBoiler.WasteHeatBoilerDesign``
     - :doc:`../002-thermodynamic_cycles/chaudiere_recuperation`
   * - |ic_807| **Rayonnement des fumées (CO2, H2O)**

       ``radiant_furnace.py``
     - Rayonnement des fumées : émissivité, absorptivité et flux net vers une paroi (COMPORTEMENT).

       *Réglages* : CO2 des fumées humides (mol/mol), H2O des fumées humides (mol/mol), Pression absolue (Pa), Température des fumées (°C), Température de la paroi (°C), Émissivité de la paroi, Dimension de la forme choisie (m), Volume de gaz (forme quelconque) (m3), … (11 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.FlueGasRadiation.FlueGasRadiation``
     - :doc:`../001-heat_transfer/rayonnement_fumees`
   * - |ic_808| **Foyer de four ou de chaudière (existant)**

       ``radiant_furnace.py``
     - Foyer existant (four ou chaudière) : température des gaz en sortie et flux aux parois (COMPORTEMENT).

       *Réglages* : Chaleur libérée par le combustible (PCI) (W), Chaleur sensible de l'air et du combustible (W), Débit de fumées (kg/s), Chaleur massique moyenne des fumées (J/(kg.K)), Ambiance et référence (°C), Surface refroidie (charge, tubes) (m2), Surface réfractaire (m2), Température de la surface refroidie (°C), … (20 au total)
     - 0 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.RadiantFurnace.RadiantFurnace``
     - :doc:`../002-thermodynamic_cycles/foyer_rayonnant`
   * - |ic_809| **Foyer de four ou de chaudière (dimensionnement)**

       ``radiant_furnace.py``
     - Foyer (DESIGN) : température de sortie visée -> surface, dimensions et flux d'une chambre à section rectangulaire.

       *Réglages* : Température visée des fumées en sortie (°C), Chaleur libérée par le combustible (PCI) (W), Chaleur sensible de l'air et du combustible (W), Débit de fumées (kg/s), Chaleur massique moyenne des fumées (J/(kg.K)), Ambiance et référence (°C), Profondeur / largeur, Hauteur / largeur, … (21 au total)
     - 0 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.RadiantFurnace.RadiantFurnaceDesign``
     - :doc:`../002-thermodynamic_cycles/foyer_rayonnant`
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

       *Réglages* : Module Sandia (vide = saisie directe), Modules par chaîne, Chaînes en parallèle, Tension à vide module (V, si saisie), Résistance série module (Ω, si saisie), Puissance disponible (kVA, 0 = crête de la fiche, ou non limitée), Puissance appelée si l'entrée est libre (kVA)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``PV.Electrique``
     - :doc:`../009-pv-solaire/index`
   * - |ic_990| **Onduleur**

       ``pv_onduleur.py``
     - Nœud « Onduleur » (op 990) : conversion continu → alternatif.

       *Réglages* : Rendement continu → alternatif (-), Puissance alternative max (kW, 0 = non limitée)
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

Libellé de la palette : « Machines tournantes » — 44 nœud(s).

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
     - ``ThermodynamicCycles.Compressor.Compressor_m``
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
     - ``ThermodynamicCycles.Pump.Pump``, ``ThermodynamicCycles.Pump.pump_hydraulics``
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
     - :doc:`../002-thermodynamic_cycles/chiller`, :doc:`../002-thermodynamic_cycles/compressor`
   * - |ic_487| **Fuite d'air comprimé**

       ``utility_savings.py``
     - Fuite d'air comprimé par orifice, puissance et énergie perdues au compresseur (BILAN).

       *Réglages* : Pression absolue du réseau (sans raccord) (Pa), Température du réseau (sans raccord) (°C), Diamètre d'un orifice (m), Nombre d'orifices, Coefficient de débit, Débit de fuite mesuré, air libre (remplace l'orifice) (m3/h), Pression atmosphérique (Pa), Température d'aspiration du compresseur (°C), … (13 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Compressor.CompressedAirLeak``
     - :doc:`../002-thermodynamic_cycles/fuites_air_comprime`
   * - |ic_488| **Essai de fuites d'air comprimé**

       ``utility_savings.py``
     - Essai de fuites d'un réseau d'air comprimé, sans consommateur en service (BILAN d'une mesure).

       *Réglages* : Durée totale en marche (marche_arret) (s), Durée totale à l'arrêt (marche_arret) (s), Débit du compresseur, air libre (m3/h), Volume du réseau et des réservoirs (chute_pression) (m3), Pression absolue initiale (chute_pression) (Pa), Pression absolue finale (chute_pression) (Pa), Durée de la chute (chute_pression) (s), Facteur de retour à la pression de service, … (12 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Compressor.CompressedAirLeakTest``
     - :doc:`../002-thermodynamic_cycles/fuites_air_comprime`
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
     - :doc:`../005-aeraulic/ventilateur`, :doc:`../012-electrical/debit_variable`
   * - |ic_718| **Centrale d'air comprimé (bilan)**

       ``compressed_air_plant.py``
     - Nœud « Centrale d'air comprimé (bilan) » (op 718, autonome, sans port).

       *Réglages* : Débit normal à convertir (Nl/s, 0 = aucun), Température d'aspiration (°C), Pression d'aspiration (bar a), Débit aspiré pour les condensats (l/s), Humidité relative à l'aspiration (%), Rapport de pression p service / p aspiration (-), Point de rosée sous pression (°C), Puissance sur l'arbre (kW), … (15 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Compressor.compressed_air_plant``
     - :doc:`../002-thermodynamic_cycles/centrale_air_comprime`
   * - |ic_719| **Broyeur (énergie de fragmentation)**

       ``solids_handling.py``
     - Énergie de broyage : lois de Bond, de Kick et de Rittinger (COMPORTEMENT).

       *Réglages* : Débit de solide (kg/s), Maille à 80 % passant, alimentation (µm), Maille à 80 % passant, produit (µm), Indice de travail de Bond (kWh/tonne courte), Énergie de l'essai (Kick, Rittinger) (kWh/t), Alimentation de l'essai (µm), Produit de l'essai (µm), Loi
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.SolidsHandling.SizeReduction``
     - :doc:`../002-thermodynamic_cycles/solides_manutention`
   * - |ic_721| **Extrudeuse (bilan d'énergie)**

       ``solids_handling.py``
     - Extrudeuse monovis : énergie spécifique et échauffement de la matière (COMPORTEMENT, bilan global).

       *Réglages* : Débit de matière (kg/s), Énergie mécanique spécifique (J/kg), Température d'entrée (°C), Température du fourreau (°C), Capacité thermique du solide (J/(kg.K)), Capacité thermique du fondu (J/(kg.K)), Enthalpie de fusion (J/kg), Chaleur reçue du fourreau (négatif = refroidi) (W), … (11 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.SolidsHandling.ExtruderEnergy``
     - :doc:`../002-thermodynamic_cycles/solides_manutention`
   * - |ic_722| **Transport pneumatique (ligne existante)**

       ``solids_handling.py``
     - Transport pneumatique en phase diluée : ligne donnée -> perte de charge et puissance (COMPORTEMENT).

       *Réglages* : Débit de solide (kg/s), Diamètre intérieur (m), Longueur de ligne (m), Hauteur de levée (m), Nombre de coudes longs à 90°, Nombre d'étages de cyclone, Nombre de filtres, Vitesse de l'air ramené à la pression d'aspiration (m/s), … (16 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.SolidsHandling.PneumaticConveying``
     - :doc:`../002-thermodynamic_cycles/solides_manutention`
   * - |ic_723| **Transport pneumatique (choix du diamètre)**

       ``solids_handling.py``
     - Choix du diamètre d'une ligne pneumatique : le plus petit diamètre admissible (DESIGN).

       *Réglages* : Débit de solide (kg/s), Diamètres intérieurs proposés (m), Perte de charge admise (vide = surpression disponible) (Pa), Longueur de ligne (m), Hauteur de levée (m), Nombre de coudes longs à 90°, Nombre d'étages de cyclone, Nombre de filtres, … (17 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.SolidsHandling.PneumaticConveyingDesign``
     - :doc:`../002-thermodynamic_cycles/solides_manutention`
   * - |ic_724| **Convoyeur à vis (existant)**

       ``solids_handling.py``
     - Vis d'Archimède : capacité, puissance et couple d'une vis donnée (COMPORTEMENT).

       *Réglages* : Débit de solide (kg/s), Masse volumique en vrac (kg/m3), Diamètre de la spire (m), Vitesse de rotation (tr/min), Longueur de la vis (m), Hauteur de levée (m), Facteur F de la matière (couper), Pas de la spire (saudemont ; vide = diamètre) (m), … (16 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.SolidsHandling.ScrewConveyor``
     - :doc:`../002-thermodynamic_cycles/solides_manutention`
   * - |ic_725| **Convoyeur à vis (dimensionnement)**

       ``solids_handling.py``
     - Choix d'une vis : diamètre, vitesse et accouplement pour un débit donné (DESIGN).

       *Réglages* : Débit de solide (kg/s), Masse volumique en vrac (kg/m3), Longueur de la vis (m), Hauteur de levée (m), Facteur F de la matière, Vitesse imposée (vide = calculée) (tr/min), Classe de matière, Palier intermédiaire
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.SolidsHandling.ScrewConveyorDesign``
     - :doc:`../002-thermodynamic_cycles/solides_manutention`
   * - |ic_726| **Convoyeur à bande (existant)**

       ``solids_handling.py``
     - Convoyeur à bande en auge (45°) : remplissage et puissance d'une bande donnée (COMPORTEMENT).

       *Réglages* : Débit de solide (kg/s), Masse volumique en vrac (kg/m3), Largeur de bande (m), Vitesse de bande (m/s), Distance horizontale (m), Hauteur de levée (m), Angle de talus en marche (°), Pente maximale de la matière (vide = non contrôlée) (°), … (9 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.SolidsHandling.BeltConveyor``
     - :doc:`../002-thermodynamic_cycles/solides_manutention`
   * - |ic_727| **Convoyeur à bande (dimensionnement)**

       ``solids_handling.py``
     - Choix d'une bande : plus petite largeur dont la vitesse nécessaire reste admise (DESIGN).

       *Réglages* : Débit de solide (kg/s), Masse volumique en vrac (kg/m3), Distance horizontale (m), Hauteur de levée (m), Angle de talus en marche (°), Matière
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.SolidsHandling.BeltConveyorDesign``
     - :doc:`../002-thermodynamic_cycles/solides_manutention`
   * - |ic_728| **Élévateur à godets (existant)**

       ``solids_handling.py``
     - Élévateur à godets sur courroie : débit et puissance absorbée (COMPORTEMENT).

       *Réglages* : Charge par godet plein (kg), Nombre de godets au mètre (1/m), Vitesse de la courroie (m/s), Entraxe des tambours (m), Remplissage des godets, Chargement, Matière
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.SolidsHandling.BucketElevator``
     - :doc:`../002-thermodynamic_cycles/solides_manutention`
   * - |ic_729| **Élévateur à godets (tension de bande)**

       ``solids_handling.py``
     - Courroie d'un élévateur à godets : tensions et effort de service (DESIGN).

       *Réglages* : Charge par godet plein (kg), Nombre de godets au mètre (1/m), Vitesse de la courroie (m/s), Entraxe des tambours (m), Remplissage des godets, Puissance installée (W), Masse d'un godet vide (kg), Masse linéique de la courroie (kg/m), … (16 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.SolidsHandling.BucketElevatorDesign``
     - :doc:`../002-thermodynamic_cycles/solides_manutention`
   * - |ic_751| **Pompe volumétrique**

       ``process_utilities.py``
     - Pompe volumétrique (engrenages, palettes, lobes, piston ou plongeur) -- VB103, 22/12/2026.

       *Réglages* : Cylindrée par tour (m3), Vitesse de rotation (tr/min), Pression de refoulement (bar), Glissement (constructeur) (m3/h), Glissement en part du débit théorique (sinon : m3/h), Écart de pression de lecture du glissement (proportionnel si renseigné) (bar), Puissance visqueuse et mécanique (constructeur) (W), Rendement mécanique (sinon : puissance visqueuse)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Pump.VolumetricPump``
     - :doc:`../002-thermodynamic_cycles/pompes_selection_vide`
   * - |ic_756| **Agitateur de cuve**

       ``process_utilities.py``
     - Agitator -- puissance absorbée et pompage d'un agitateur en cuve (COMPORTEMENT).

       *Réglages* : Diamètre du mobile (m), Diamètre de la cuve (m), Hauteur de liquide (m), Vitesse de rotation (tr/min), Masse volumique (vide = fluide d'entrée) (kg/m3), Viscosité dynamique (vide = fluide d'entrée) (Pa.s), Nombre de puissance (mobile personnalisé), Nombre de pompage (mobile personnalisé), … (13 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Tank.Agitator``
     - :doc:`../002-thermodynamic_cycles/cuve_discontinue_agitation`
   * - |ic_760| **Moteur alternatif**

       ``recip_engine.py``
     - Nœud Moteur alternatif (ReciprocatingEngine) : cycle Otto ou Diesel idéalisé.

       *Réglages* : Taux de compression r (-), T° max fin combustion (°C), T° admission (°C), Pression admission (bar), Cycle
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.ReciprocatingEngine.ReciprocatingEngine``
     - :doc:`../002-thermodynamic_cycles/combustion_moteurs`
   * - |ic_767| **Moteur à charge partielle**

       ``electrical_design.py``
     - Pertes, rendement et courant d'un moteur asynchrone à charge partielle.

       *Réglages* : Puissance nominale à l'arbre (kW), Rendement nominal, Puissance absorbée à vide (kW), Puissance à l'arbre (kW), Facteur de puissance nominal, Puissance réactive à vide (kvar), Tension entre phases (V), Charge maximale admise
     - aucun port matière ; prise de signal
     - ``Electrical.InductionMotor``
     - :doc:`../012-electrical/moteur_variateur`, :doc:`../012-electrical/charge_moteur_mesuree`
   * - |ic_768| **Moteur (circuit équivalent)**

       ``electrical_design.py``
     - Moteur asynchrone par son circuit équivalent exact (par phase).

       *Réglages* : Tension entre phases (V), Fréquence (Hz), Paires de pôles, Résistance du stator (ohm), Réactance de fuite du stator (ohm), Résistance du rotor ramenée (ohm), Réactance de fuite du rotor ramenée (ohm), Réactance magnétisante (ohm), … (13 au total)
     - aucun port matière ; prise de signal
     - ``Electrical.InductionMotor``
     - :doc:`../012-electrical/moteur_variateur`, :doc:`../012-electrical/charge_moteur_mesuree`
   * - |ic_769| **Moteur avec variateur**

       ``electrical_design.py``
     - Variateur de fréquence et ensemble moteur + variateur.

       *Réglages* : Puissance nominale à l'arbre (kW), Rendement nominal du moteur, Puissance à vide, vitesse nominale (kW), Puissance à l'arbre (kW), Vitesse / vitesse nominale, Puissance à vide à cette vitesse (kW), Rendement du variateur, Couple réduit maximal admis
     - aucun port matière ; prise de signal
     - ``Electrical.VariableSpeedDrive``
     - :doc:`../012-electrical/moteur_variateur`
   * - |ic_773| **Adaptation de pompe (vitesse ou rognage)**

       ``pump_vacuum.py``
     - Adapter une pompe centrifuge à un point demandé : vitesse ou rognage de la roue (DESIGN).

       *Réglages* : Débits de la courbe (m3/h), HMT de la courbe (m), Rendements de la courbe (vide : pas de puissance), Vitesse de la courbe (tr/min), Diamètre de roue de la courbe (rognage) (m), Débit demandé (m3/h), HMT demandée (m), Part de la HMT indépendante du débit (m), … (16 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Pump.PumpSelectionDesign``
     - :doc:`../002-thermodynamic_cycles/pompes_selection_vide`
   * - |ic_774| **Circulateur à pression régulée**

       ``pump_vacuum.py``
     - Circulateur à vitesse variable réglé en pression constante ou proportionnelle (COMPORTEMENT).

       *Réglages* : Débits de la courbe à vitesse maximale (m3/h), HMT de la courbe (m), Rendements de la courbe, Vitesse maximale (celle de la courbe) (tr/min), Vitesse minimale (vide = sans limite) (tr/min), Débit nominal de la consigne (m3/h), HMT de consigne au débit nominal (m), HMT de consigne à débit nul (sauf pression constante) (m), … (11 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Pump.ControlledCirculator``
     - :doc:`../002-thermodynamic_cycles/pompes_selection_vide`
   * - |ic_775| **Débit à aspirer sous vide**

       ``pump_vacuum.py``
     - Débit volumique à aspirer par une pompe à vide (BILAN).

       *Réglages* : Débits massiques des constituants (kg/s), Masses molaires des constituants (kg/kmol), Pression absolue d'aspiration (Pa), Température d'aspiration (°C), Vapeur à saturation (nom CoolProp), État du gaz
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Pump.VacuumSuctionLoad``
     - :doc:`../002-thermodynamic_cycles/pompes_selection_vide`
   * - |ic_776| **Pompe à vide à anneau liquide**

       ``pump_vacuum.py``
     - Pompe à vide à anneau liquide : débit aspiré et puissance (COMPORTEMENT).

       *Réglages* : Pressions d'aspiration de la courbe (Pa), Débits aspirés de la courbe (m3/h), Puissances à l'arbre de la courbe (W), Rendement isotherme (sinon : courbe de puissance), Pression absolue d'aspiration (Pa), Pression absolue de refoulement (Pa), Facteur de température du liquide (figure 1-34), Facteur de condensation (figure 1-35), … (9 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Pump.LiquidRingVacuumPump``
     - :doc:`../002-thermodynamic_cycles/pompes_selection_vide`
   * - |ic_777| **Vidage d'une enceinte sous vide**

       ``pump_vacuum.py``
     - Temps de vidage d'une enceinte par une pompe à vide (COMPORTEMENT, transitoire).

       *Réglages* : Volume de l'enceinte (m3), Pression absolue initiale (Pa), Pression absolue visée (Pa), Pressions de la courbe (Pa), Débits aspirés (m3/h), Pression limite de la pompe (Pa), Fuite (Pa.m3/s), Lecture de la courbe
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Pump.VacuumVesselPumpDown``
     - :doc:`../002-thermodynamic_cycles/pompes_selection_vide`
   * - |ic_780| **MVR (recompression vapeur)**

       ``mvr.py``
     - Nœud MVR — recompression mécanique de vapeur (Mechanical Vapor Recompression).

       *Réglages* : Débit vapeur (kg/s, si aucun amont), Pression aspiration (bar, si aucun amont), Élévation T° sat. visée (°C), Rendement isentropique (-), Rendement polytropique (-), Étages polytropiques (-), Sous-refroidissement condenseur (K), Rendement
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.MVR.MVR``
     - :doc:`../002-thermodynamic_cycles/dessalement_evaporation`
   * - |ic_793| **Alternateur : rendement et réfrigérants**

       ``waste_heat_and_drives.py``
     - Alternateur (machine synchrone) : pertes et rendement selon la charge et le cos phi, chaleur aux réfrigérants.

       *Réglages* : Puissance électrique fournie (kW), Facteur de puissance, Puissance apparente nominale (kVA), Facteur de puissance nominal, Pertes des paliers (kW), Autres pertes constantes (ventilation, fer, diverses) (kW), Pertes Joule du stator et supplémentaires, au nominal (kW), Pertes Joule du rotor, au nominal (kW), … (14 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``Electrical.SynchronousGenerator``
     - :doc:`../012-electrical/alternateur`
   * - |ic_794| **Réducteur ou multiplicateur**

       ``waste_heat_and_drives.py``
     - Réducteur ou multiplicateur : pertes mécaniques et puissance à évacuer par l'huile.

       *Réglages* : Puissance connue (kW), Vitesse d'entrée (tr/min), Rapport vitesse d'entrée / vitesse de sortie, Rendement d'un engrènement (parallèles), Nombre de trains (parallèles), Diamètre primitif de la vis (m), Inclinaison du filet de la vis (deg), Angle de pression normal (vis) (deg), … (16 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.MechanicalDrive.SpeedGear``
     - :doc:`../002-thermodynamic_cycles/reducteur_paliers`
   * - |ic_795| **Palier lisse hydrodynamique**

       ``waste_heat_and_drives.py``
     - Palier lisse hydrodynamique : puissance perdue, débit et échauffement de l'huile (COMPORTEMENT, géométrie donnée).

       *Réglages* : Charge radiale (N), Vitesse de rotation (tr/min), Diamètre de l'arbre (m), Longueur du palier (m), Jeu radial (m), Longueur de la rainure (ou diamètre du trou) (m), Largeur de la rainure (m), Pression à la sortie de l'huile (Pa), … (11 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.MechanicalDrive.JournalBearing``
     - :doc:`../002-thermodynamic_cycles/reducteur_paliers`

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

       *Réglages* : Rendement de mélange, Vitesse primaire (m/s), Vitesse du flux entraîné (m/s), section constante, Modèle de mélange
     - 2 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Ejector.Mixing_Chamber``
     - :doc:`../002-thermodynamic_cycles/ejecteur_tour_refroidissement`
   * - |ic_350| **Éjecteur**

       ``ejector.py``
     - Nœud Éjecteur (Ejector) : tuyère + mélange + diffuseur.

       *Réglages* : Rendement tuyère, Rendement mélange, Rendement diffuseur, Section tuyère (m²), P entrée mélange / P aspiration (section constante), Modèle de mélange
     - 2 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Ejector.Ejector``
     - :doc:`../002-thermodynamic_cycles/ejecteur_tour_refroidissement`

Mélange et division
-------------------

Libellé de la palette : « Melange et division » — 1 nœud(s).

.. list-table::
   :header-rows: 1
   :widths: 22 34 16 16 12

   * - Nœud
     - Rôle et réglages
     - Ports
     - Modèle enveloppé
     - Documenté dans
   * - |ic_330| **Mélangeur fluides**

       ``mixer.py``
     - Réunit deux courants : débits additionnés, enthalpie moyenne pondérée par les débits, sans perte de chaleur.

       *Réglages* : P sortie imposée (bar, vide = la plus faible ; bilan par constituant), Modèle, Nombre d'entrées
     - 2 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Fittings.Mixer``, ``ThermodynamicCycles.Mixer.Mixer``
     - :doc:`../002-thermodynamic_cycles/raccords_fittings`, :doc:`../002-thermodynamic_cycles/melangeur_flash_stockage`

Équipements de transfert
------------------------

Libellé de la palette : « Equipements de transfert » — 15 nœud(s).

.. list-table::
   :header-rows: 1
   :widths: 22 34 16 16 12

   * - Nœud
     - Rôle et réglages
     - Ports
     - Modèle enveloppé
     - Documenté dans
   * - |ic_737| **Vase d'expansion (dimensionnement)**

       ``thermal_equipment_design.py``
     - ExpansionTankDesign -- volume d'un vase d'expansion de réseau hydraulique (DESIGN).

       *Réglages* : Volume d'eau du réseau (m3), Température basse (remplissage ou départ eau glacée) (°C), Température haute (°C), Pression absolue au vase, à froid (bar), Pression absolue maximale au vase (bar), Pression atmosphérique (bar), Volume massique à froid (vide = CoolProp) (m3/kg), Volume massique à chaud (vide = CoolProp) (m3/kg), … (10 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Tank.ExpansionTankDesign``
     - :doc:`../002-thermodynamic_cycles/chauffage_eau_chaude`
   * - |ic_744| **Bouteille de découplage**

       ``process_utilities.py``
     - HydraulicSeparator -- bouteille de découplage hydraulique (COMPORTEMENT, régime permanent).
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.HydraulicSeparator.HydraulicSeparator``
     - :doc:`../002-thermodynamic_cycles/chauffage_eau_chaude`
   * - |ic_781| **Soupape de sûreté (existante)**

       ``safety_valves.py``
     - Soupape de sûreté existante : débit de décharge d'une section donnée (COMPORTEMENT).

       *Réglages* : Section effective de décharge (mm2), Pression de tarage (manométrique) (Pa), Contre-pression permanente constante (manométrique) (Pa), Contre-pression créée par la décharge (manométrique) (Pa), Pression atmosphérique (Pa), Coefficient de décharge (gaz, vapeur), Coefficient de décharge (liquide ; vide = formule Crosby), Facteur du disque de rupture en amont (1 = sans disque), … (17 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.SafetyReliefValve``
     - :doc:`../004-hydraulic/soupape_surete`
   * - |ic_782| **Soupape de sûreté (dimensionnement)**

       ``safety_valves.py``
     - Choix d'une soupape de sûreté : section requise pour un débit à évacuer, puis orifice normalisé (DESIGN).

       *Réglages* : Pression de tarage (manométrique) (Pa), Surpression admise (part du tarage ; vide = règle ASME), Nombre de soupapes, Température de décharge (vide = température d'entrée) (K), Contre-pression permanente constante (manométrique) (Pa), Contre-pression créée par la décharge (manométrique) (Pa), Pression atmosphérique (Pa), Coefficient de décharge (gaz, vapeur), … (19 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.SafetyReliefValveDesign``
     - :doc:`../004-hydraulic/soupape_surete`
   * - |ic_783| **Détendeur autonome (existant)**

       ``safety_valves.py``
     - Détendeur autonome existant : pression aval tenue à la consigne, dans la limite de son Kvs (COMPORTEMENT, gaz et vapeur).

       *Réglages* : Consigne de pression aval (absolue) (Pa), Kv à pleine ouverture (m3/h), Rapport de pression critique xT (constructeur), Facteur de géométrie de tuyauterie Fp, Rapport des chaleurs massiques (vide = CoolProp)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.PressureReducingValve``
     - :doc:`../004-hydraulic/detendeur_autonome`
   * - |ic_784| **Détendeur autonome (dimensionnement)**

       ``safety_valves.py``
     - Choix d'un détendeur autonome : Kv nécessaire pour un débit et une pression aval (DESIGN, gaz et vapeur).

       *Réglages* : Pression aval voulue (absolue) (Pa), Rapport de pression critique xT (constructeur), Facteur de géométrie de tuyauterie Fp, Rapport des chaleurs massiques (vide = CoolProp), Kvs du catalogue (liste, facultatif) (m3/h)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.PressureReducingValveDesign``
     - :doc:`../004-hydraulic/detendeur_autonome`
   * - |ic_785| **Filtre sur liquide (existant)**

       ``strainers_and_beds.py``
     - Filtre ou crépine sur liquide (Y, panier, cartouche, tamis) : pertes de charge propre et encrassée (COMPORTEMENT).

       *Réglages* : Kv du constructeur, filtre propre (m3/h), Coefficient K, filtre propre, Diamètre intérieur de conduite (m), Surface totale de toile (m2), Fraction ouverte de la toile propre, Part des ouvertures bouchées, Perte de charge admissible (vide = non étudiée) (Pa), Diamètre du fil (vide = pas de correction à bas Reynolds) (m), … (12 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.LiquidStrainer``
     - :doc:`../004-hydraulic/filtre_liquide`
   * - |ic_786| **Filtre sur liquide (dimensionnement)**

       ``strainers_and_beds.py``
     - Choix d'un filtre ou d'une crépine sur liquide : Kv et surface de toile nécessaires (DESIGN).

       *Réglages* : Perte admise, filtre propre (Pa), Perte admise avant nettoyage (Pa), Part des ouvertures bouchées avant nettoyage, Fraction ouverte de la toile propre, Diamètre intérieur de conduite (facultatif) (m), Diamètre du fil (vide = pas de correction à bas Reynolds) (m), État de surface du fil (1 neuf ; 1,3 courant), Tôle : épaisseur / diamètre des trous, … (9 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.LiquidStrainerDesign``
     - :doc:`../004-hydraulic/filtre_liquide`
   * - |ic_788| **Lit d'oxyde de zinc (existant)**

       ``strainers_and_beds.py``
     - Lit fixe d'oxyde de zinc existant : soufre retenu, durée avant saturation, perte de charge (COMPORTEMENT).

       *Réglages* : Masse d'oxyde de zinc (kg), Teneur en soufre à l'entrée (ppmv), Teneur en soufre à la sortie (ppmv), Capacité en soufre (vide = 0,20 de 350 à 400 °C) (kg/kg), Part de la capacité utilisée avant percée, Masse molaire du gaz (vide = CoolProp) (g/mol), Heures déjà faites (h), Heures de marche par an (h/an), … (12 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Separation.ZincOxideBed``
     - :doc:`../002-thermodynamic_cycles/lit_oxyde_zinc`
   * - |ic_789| **Lit d'oxyde de zinc (dimensionnement)**

       ``strainers_and_beds.py``
     - Lit fixe d'oxyde de zinc : masse et volume pour une durée donnée entre deux remplacements (DESIGN).

       *Réglages* : Durée entre deux remplacements (h), Teneur en soufre à l'entrée (ppmv), Teneur en soufre à la sortie (ppmv), Capacité en soufre (vide = 0,20 de 350 à 400 °C) (kg/kg), Part de la capacité utilisée avant percée, Masse molaire du gaz (vide = CoolProp) (g/mol), Masse volumique apparente du lit (kg/m3), Diamètre du lit (m), … (10 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Separation.ZincOxideBedDesign``
     - :doc:`../002-thermodynamic_cycles/lit_oxyde_zinc`
   * - |ic_933| **Vanne générique (Kv)**

       ``general_valve.py``
     - Nœud Vanne générique avec coefficient Kv.

       *Réglages* : Coefficient Kv max (m³/h), Diamètre nominal (mm), Ouverture (%), F_L recuperation de pression (IEC), F_LP avec raccords (IEC, 0 = sans raccords), F_P geometrie de tuyauterie (IEC), Courbe d'ouverture, Modèle du ζ exporté, … (10 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Hydraulic.GeneralValve``
     - :doc:`../004-hydraulic/vanne_generique`, :doc:`../004-hydraulic/propagation_pression`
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

Libellé de la palette : « Utilitaires et outils » — 32 nœud(s).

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

       *Réglages* : Volume thermique (m3), Masse volumique (kg/m3), Capacite thermique (J/kgK), Apport thermique (W), Puissance frigorifique ON (W), Temperature demarrage (degC), Temperature arret (degC), Temperature initiale (degC), … (11 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Refrigeration.ColdStorageTank``, ``ThermodynamicCycles.Refrigeration.RefrigerationBangBang``
     - :doc:`../002-thermodynamic_cycles/refrigeration`, :doc:`../013-simulation-temporelle/chambre_froide`
   * - |ic_717| **Prix spot France (prévision)**

       ``spot_price_fr.py``
     - Nœud « Prix spot France (prévision) » (op 717) : un SIGNAL de prix, deux horizons.

       *Réglages* : Heure publiée en spot_EUR_MWh (0 = première heure), Année : année à prévoir, Année : année météo rejouée (2021 à 2025), Année : prix moyens (€/MWh ; 12 mois séparés par « ; », ou 1), Année : facteur sur la consommation (-), Année : facteur sur le parc éolien (-), Année : facteur sur le parc solaire (-), Année : facteur sur le nucléaire disponible (-), … (11 au total)
     - aucun port matière ; prise de signal
     - ``Facture.SpotPriceFR``
     - :doc:`../010-achat-energie/prix_spot_prevision`, :doc:`../010-achat-energie/index`
   * - |ic_802| **Étude tarifaire Sonelgaz (Algérie)**

       ``sonelgaz_studies.py``
     - Étude tarifaire Sonelgaz d'un site HTA sur 12 mois : option de tarif, PMD, réactif, heures de pointe.

       *Réglages* : Année des factures, Énergie de nuit, 12 mois (kWh), Énergie de pointe, 12 mois (kWh), Énergie en heures pleines, 12 mois (kWh), Énergie réactive, 12 mois (kvarh), Puissance maximale absorbée, 12 mois (kW), Puissance mise à disposition actuelle (kW), Cos phi visé (vide = sans compensation), … (11 au total)
     - aucun port matière ; prise de signal
     - ``Facture.SonalgazTariffStudy``
     - :doc:`../010-achat-energie/etudes_tarifaires_sonelgaz`, :doc:`../010-achat-energie/index`
   * - |ic_803| **Gaz Sonelgaz (Algérie) : T21 / T22**

       ``sonelgaz_studies.py``
     - Étude tarifaire du gaz Sonelgaz en moyenne pression : T21 contre T22 et seuil d'indifférence.

       *Réglages* : Année des factures, Gaz consommé, 12 mois (th), Débit mis à disposition (th/h), Tarif actuel
     - aucun port matière ; prise de signal
     - ``Facture.SonalgazGasTariffStudy``
     - :doc:`../010-achat-energie/etudes_tarifaires_sonelgaz`, :doc:`../010-achat-energie/index`
   * - |ic_804| **Droite énergie-production**

       ``energy_audit.py``
     - Droite énergie-production : consommation d'un site expliquée par une ou plusieurs variables.

       *Réglages* : Consommations [liste, une par période] (énergie), Variables {'nom': [liste], …} ou [liste], Périodes de référence, en tête de série (vide = toutes), Production totale [liste] (vide = variable unique), Constante imposée (vide = estimée) (énergie), Unité d'énergie (libellé), Niveau de confiance de l'économie
     - aucun port matière ; prise de signal
     - ``IPMVP.EnergyProductionLine``
     - :doc:`../007-ipmvp/droite_energie_production`
   * - |ic_805| **Rentabilité (retour, VAN, TRI)**

       ``energy_audit.py``
     - Rentabilité d'une action : temps de retour simple, VAN et TRI.

       *Réglages* : Investissement (monnaie), Gain annuel net (monnaie/an), Durée (ans), Taux d'actualisation (0,05 = 5 %), Ou flux nets [année 0, 1, …] (monnaie), Monnaie (libellé)
     - aucun port matière ; prise de signal
     - ``Facture.ProjectProfitability``
     - :doc:`../010-achat-energie/rentabilite_actions`, :doc:`../010-achat-energie/index`
   * - |ic_806| **Synthèse des actions d'audit**

       ``energy_audit.py``
     - Synthèse des actions d'un audit : retour de chaque action, prix implicite de l'énergie, total.

       *Réglages* : Actions [('nom', énergie/an, gain/an, investissement), …], Consommation du site (facultatif) (énergie/an), Économie annoncée par l'audit (facultatif) (énergie/an), Écart signalé, prix et bouclage (0,05 = 5 %), Unité d'énergie (libellé), Monnaie (libellé)
     - aucun port matière ; prise de signal
     - ``Facture.ActionPlanSummary``
     - :doc:`../010-achat-energie/rentabilite_actions`, :doc:`../010-achat-energie/index`
   * - |ic_829| **Remplacement d'équipement (économie)**

       ``energy_audit.py``
     - Remplacement ou réglage d'un équipement : économie due au meilleur rendement, gain et temps de retour.

       *Réglages* : Puissance utile (arbre, froid, chaleur) (kW), Puissance utile après travaux (vide = inchangée) (kW), Heures de marche par an (h), Taux de charge moyen (0 à 1), Ou consommation annuelle constatée (unité/an), Rendement ou COP avant, Rendement ou COP après, Prix de l'énergie (vide = non chiffré) (monnaie/unité), … (11 au total)
     - aucun port matière ; prise de signal
     - ``Facture.EquipmentReplacement``
     - :doc:`../010-achat-energie/remplacement_equipement`, :doc:`../012-electrical/rendement_moteur_ue`
   * - |ic_831| **Refroidissement d'un aliment (durée)**

       ``cold_drying_adsorption.py``
     - Durée de refroidissement d'un aliment sans congélation, et froid à fournir (COMPORTEMENT).

       *Réglages* : Épaisseur ou diamètre (m), Deuxième dimension, ou hauteur du cylindre fini (m), Plus grande dimension (m), Température initiale (°C), Température finale (°C), Température du milieu (sans effet si un courant est relié) (°C), Coefficient d'échange en surface (W/m2/K), Épaisseur de l'emballage (m), … (16 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Refrigeration.FoodCoolingTime``
     - :doc:`../002-thermodynamic_cycles/refroidissement_aliments`
   * - |ic_832| **Congélation d'un aliment (durée)**

       ``cold_drying_adsorption.py``
     - Durée de congélation d'un aliment et froid à fournir (COMPORTEMENT).

       *Réglages* : Épaisseur ou diamètre (m), Deuxième dimension, ou hauteur du cylindre fini (m), Plus grande dimension (m), Température initiale (sans effet pour plank) (°C), Température de début de congélation (°C), Température finale au centre (sans effet pour plank) (°C), Température du milieu (sans effet si un courant est relié) (°C), Coefficient d'échange en surface (W/m2/K), … (21 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Refrigeration.FoodFreezingTime``
     - :doc:`../002-thermodynamic_cycles/congelation_aliments`
   * - |ic_833| **Chambre froide (bilan frigorifique)**

       ``cold_drying_adsorption.py``
     - Bilan frigorifique d'une chambre froide (BILAN) : parois, produits, air neuf ou portes, apports internes, dégivrage.

       *Réglages* : Longueur intérieure (m), Largeur intérieure (m), Hauteur intérieure (m), Surface d'enveloppe (vide = six faces) (m2), Température de la chambre (°C), Humidité relative de la chambre (%), Température extérieure (°C), Humidité relative extérieure (%), … (48 au total)
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Refrigeration.ColdRoomLoad``
     - :doc:`../002-thermodynamic_cycles/chambre_froide`
   * - |ic_838| **Stockage par nodules (dimensionnement)**

       ``cold_drying_adsorption.py``
     - Stockage de froid (ou de chaud) par changement de phase en nodules : groupe et volume de cuve (DIMENSIONNEMENT).

       *Réglages* : Puissances appelées, 24 valeurs horaires (kW), Début de charge (h), Fin de charge (h), Départ du groupe en production directe (°C), Retour des utilisations (°C), Départ du groupe en charge (°C), Baisse de puissance par degré d'évaporation (1/K), Température de changement de phase (autre) (°C), … (14 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Tank.NoduleStorageDesign``
     - :doc:`../002-thermodynamic_cycles/stockage_nodules`
   * - |ic_841| **Charge d'un moteur (audit)**

       ``audit_measurements.py``
     - Taux de charge d'un moteur asynchrone en service, estimé par le glissement ou par le courant (audit).

       *Réglages* : Puissance nominale à l'arbre (kW), Puissance absorbée mesurée (vide = sans rendement) (kW), Vitesse mesurée (tr/min), Vitesse nominale (plaque) (tr/min), Vitesse de synchronisme (tr/min), Tension mesurée (vide = nominale) (V), Tension nominale (V), Courant mesuré en charge (A), … (11 au total)
     - aucun port matière ; prise de signal
     - ``Electrical.MotorLoadEstimate``
     - :doc:`../012-electrical/charge_moteur_mesuree`
   * - |ic_842| **Eau d'une tour de refroidissement**

       ``audit_measurements.py``
     - Eau d'une tour de refroidissement : évaporation, entraînement, purge, appoint, coût, effet des cycles.

       *Réglages* : Puissance rejetée (kW), Part rejetée par évaporation (0 à 1), Température de l'eau (°C), Ou évaporation mesurée (m³/h), Cycles de concentration, Ou sels de l'eau d'appoint (mg/L), et sels admis dans l'eau en circulation (mg/L), Cycles après l'action (vide = aucune), … (16 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.CoolingTower.CoolingTowerWaterBalance``
     - :doc:`../002-thermodynamic_cycles/eau_tour_refroidissement`
   * - |ic_843| **Infiltration par tirage thermique**

       ``audit_measurements.py``
     - Air qui traverse un bâtiment par tirage thermique, et chaleur perdue : deux ouvertures, ou une grande porte.

       *Réglages* : Température intérieure (°C), Température extérieure (°C), Section de l'ouverture (ou de la porte) (m²), Hauteur entre ouvertures (ou de la porte) (m), Section de la seconde ouverture (vide = bien plus grande) (m²), Coefficient de débit (vide = calculé), Porte : part efficace de la section, Porte : part efficace de la hauteur, … (14 au total)
     - aucun port matière ; prise de signal
     - ``Building.StackInfiltration``
     - :doc:`../003-batiment/infiltration_tirage_thermique`
   * - |ic_844| **Pertes d'un bain chaud ouvert**

       ``audit_measurements.py``
     - Pertes de la surface d'un bain d'eau chaude ouvert (évaporation, convection, rayonnement) et gain d'une couverture.

       *Réglages* : Température du bain (°C), Longueur de la surface (m), Largeur de la surface (m), Température de l'air (°C), Humidité relative de l'air (0 à 1), Température des parois (vide = celle de l'air) (°C), Vitesse d'air sur le bain (modèle vitesse d'air) (m/s), Émissivité de l'eau, … (17 au total)
     - aucun port matière ; prise de signal
     - ``HeatTransfer.OpenTankLoss``
     - :doc:`../001-heat_transfer/bain_chaud_ouvert`
   * - |ic_845| **Chauffage par degrés-jours**

       ``audit_balances.py``
     - Consommation annuelle de chauffage par les degrés-jours, et économie avant / après.

       *Réglages* : Coefficient de pertes K (parois et air) (W/K), Ou puissance de dimensionnement (kW), Température extérieure de base (°C), Température intérieure (°C), Degrés-jours (une seule base) (K.j/an), Base de ces degrés-jours (°C), Ou table {base °C: degrés-jours}, Apports gratuits moyens (avec la table) (kW), … (20 au total)
     - aucun port matière ; prise de signal
     - ``Building.DegreeDayHeating``
     - :doc:`../003-batiment/chauffage_degres_jours`, :doc:`../003-batiment/degres_jours_mensuels`
   * - |ic_846| **Cogénération ou production séparée**

       ``audit_balances.py``
     - Cogénération comparée à la production séparée (chaudière et réseau) : énergie, énergie primaire, gain, retour.

       *Réglages* : Puissance électrique (kW), Puissance de chaleur récupérée (kW), Rendement du moteur (ou électrique), Rendement de l'alternateur (1 = déjà compris), Part récupérée de la chaleur perdue, Ou rendement global, Heures de marche (h/an), Besoin d'électricité (vide = tout consommé) (kWh/an), … (17 au total)
     - aucun port matière ; prise de signal
     - ``Facture.CogenerationBalance``
     - :doc:`../010-achat-energie/bilan_cogeneration`, :doc:`../010-achat-energie/index`
   * - |ic_847| **Facture d'électricité générique**

       ``audit_tariffs.py``
     - Facture d'électricité générique : énergie, prime de puissance, facteur de puissance, taxe ; facteur de charge, économie.

       *Réglages* : Énergie (nombre, ou liste par poste) (kWh), Prix de l'énergie (nombre ou liste) (monnaie/kWh), Largeur des tranches d'énergie (liste) (kWh), Ajustement par kWh (monnaie/kWh), Puissance de pointe mesurée (kW), Prime de puissance (nombre ou liste) (monnaie/kW), Largeur des tranches de puissance (liste) (kW), Pointe antérieure, déjà corrigée (kW), … (25 au total)
     - aucun port matière ; prise de signal
     - ``Facture.GenericTariff``
     - :doc:`../010-achat-energie/facture_generique`, :doc:`../010-achat-energie/index`
   * - |ic_848| **Stockage de glace**

       ``audit_tariffs.py``
     - Stockage de glace : taille du groupe froid et du stock, énergie, coût et gain, à partir de 24 charges horaires.

       *Réglages* : Charge froide horaire (liste de 24) (kW), Début des heures creuses (h), Fin des heures creuses (h), COP en froid direct, COP en production de glace, Part de la puissance nominale en glace, Rendement du stock (1 = sans perte), Volume du bac (m³/kWh), … (16 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.Refrigeration.IceStorageStrategy``
     - :doc:`../002-thermodynamic_cycles/stockage_glace`
   * - |ic_851| **Débit variable (ventilateur, pompe)**

       ``audit_flows.py``
     - Ventilateur ou pompe à débit variable : énergie annuelle selon le profil de charge et le mode de réglage, gain, retour.

       *Réglages* : Puissance au débit nominal, sans réglage (kW), Rendement du moteur (1 = puissance électrique), Débit de chaque palier (liste) (% du nominal), Heures de chaque palier (liste) (h/an), Similitude : part de pression fixe (0 à 1), Similitude : rendement du variateur, Avant : courbe {débit %: puissance %}, Après : courbe {débit %: puissance %}, … (15 au total)
     - aucun port matière ; prise de signal
     - ``Electrical.VariableFlowProfile``
     - :doc:`../012-electrical/debit_variable`
   * - |ic_852| **Free-cooling à eau**

       ``audit_cooling.py``
     - Free-cooling à eau : la tour refroidit l'eau glacée à travers un échangeur, groupe froid arrêté ou soulagé.

       *Réglages* : Climat : table {T humide °C: heures}, Ou série de T humides (°C), Ou série de T sèches (°C), et série des humidités relatives (%), Pas d'une série (vide = 1 h) (h), Charge de froid (nombre, ou liste par ligne) (kW), Départ d'eau glacée (°C), Retour d'eau glacée (prérefroidissement) (°C), … (22 au total)
     - aucun port matière ; prise de signal
     - ``ThermodynamicCycles.CoolingTower.WatersideEconomizer``
     - :doc:`../002-thermodynamic_cycles/free_cooling_eau`
   * - |ic_853| **Rendement minimal d'un moteur (UE)**

       ``audit_electricity.py``
     - UNION EUROPÉENNE : rendement minimal des moteurs IE2 et IE3 exigé par le règlement (CE) n° 640/2009, à 50 Hz.

       *Réglages* : Puissance nominale à l'arbre (kW), Nombre de pôles, Classe de rendement
     - aucun port matière ; prise de signal
     - ``Electrical.MotorEfficiencyRequirementEU``
     - :doc:`../012-electrical/rendement_moteur_ue`
   * - |ic_854| **Test d'étanchéité à l'air**

       ``audit_envelope.py``
     - Test d'étanchéité à l'air (infiltrométrie, « blower door ») : perméabilité, surface de fuite, chaleur perdue, avant et après.

       *Réglages* : Écarts de pression mesurés (liste) (Pa), Débits mesurés (liste) (m³/h), Exposant n, si un seul point, Volume chauffé (m³), Masse volumique de l'air (kg/m³), Écart moyen intérieur-extérieur (K), Vent moyen à la station météo (m/s), Durée de chauffage (vide = non chiffré) (h/an), … (15 au total)
     - aucun port matière ; prise de signal
     - ``Building.AirLeakageTest``
     - :doc:`../003-batiment/etancheite_air`
   * - |ic_855| **Degrés-jours mensuels**

       ``audit_envelope.py``
     - Degrés-jours de chauffage et de froid à N'IMPORTE QUELLE base, depuis la moyenne et l'écart-type de chaque mois.

       *Réglages* : Température moyenne de chaque mois (liste) (°C), Écart-type des moyennes journalières (liste ou valeur) (K), Jours de chaque mois (vide = calendrier, 12 mois) (j), Base de chauffage (°C), Base de froid (vide = la même) (°C), Bases de la table (liste, vide = aucune) (°C)
     - aucun port matière ; prise de signal
     - ``Building.MonthlyDegreeDays``
     - :doc:`../003-batiment/degres_jours_mensuels`
   * - |ic_856| **Économies d'eau chaude**

       ``audit_envelope.py``
     - Eau chaude d'un point de puisage (douche, robinet) ou d'un bâtiment : eau, énergie et coût par an, avant et après.

       *Réglages* : Débit au point de puisage (L/min), Durée d'un puisage (min), Puisages par jour (1/j), Ou volume puisé par jour (L/j), Jours d'usage par an (j/an), Température de l'eau puisée (°C), Température de l'eau froide (°C), Refroidissement en ligne (K), … (19 au total)
     - aucun port matière ; prise de signal
     - ``Building.HotWaterSavings``
     - :doc:`../003-batiment/economies_eau_chaude`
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

       *Réglages* : Début de période (AAAA-MM-JJ), Fin de période (AAAA-MM-JJ), PMD - puissance mise à disposition (kW), PMA - puissance max. absorbée (kW), Énergie heures de pointe (kWh), Énergie heures pleines (kWh), Énergie poste jour (kWh), Énergie hors pointe (kWh), … (68 au total)
     - aucun port matière ; prise de signal
     - ``Facture.EnergyBill``, ``Facture``
     - :doc:`../010-achat-energie/guide_audit_facture`, :doc:`../010-achat-energie/appoint_electrique_spot`
   * - |ic_986| **Appoint électrique : dispatch (France)**

       ``hybrid_heat_dispatch.py``
     - Nœud « Appoint électrique : dispatch (France) » (op 986, autonome).

       *Réglages* : Série : charge thermique utile (kW), Série : prix spot (€/MWh), Série : capacité aFRR RTE hausse (€/MW/h ; vide = sans), Série : capacité aFRR RTE baisse (€/MW/h ; vide = sans), Temps de réponse exigé par la réserve RTE (s), Gaz marginal (€/MWh PCS : molécule + ATRD var. + accise), Rendement PCS chaudière gaz (-, si pas de nœud 510), Prix du CO2 payé (€/t ; 0 = hors EU ETS), … (26 au total)
     - aucun port matière ; prise de signal
     - ``Facture.HybridHeatDispatch``
     - :doc:`../010-achat-energie/appoint_electrique_spot`, :doc:`../010-achat-energie/index`

Autres modèles
--------------

Libellé de la palette : « Autres modeles » — 12 nœud(s).

.. list-table::
   :header-rows: 1
   :widths: 22 34 16 16 12

   * - Nœud
     - Rôle et réglages
     - Ports
     - Modèle enveloppé
     - Documenté dans
   * - |ic_505| **Échangeur à calandre (Kern)**

       ``shell_tube_hex.py``
     - Nœud Échangeur à calandre (Kern) : la GÉOMÉTRIE donne UA, Q et les deux ΔP.

       *Réglages* : Calandre D ext (mm), Epaisseur calandre (mm), Nombre de chicanes (-), Coupe de chicane (-), Pas des chicanes (mm, 0 = deduit), Nombre de tubes (-), Tube D ext (mm), Epaisseur tube (mm), … (15 au total)
     - 2 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.HEX``
     - :doc:`../002-thermodynamic_cycles/echangeurs`, :doc:`../002-thermodynamic_cycles/echangeur_calandre`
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
   * - |ic_942| **Séchage par atomisation**

       ``spray_dryer.py``
     - Nœud Séchage par atomisation — tour de séchage air chaud / produit pulvérisé.

       *Réglages* : Produit liquide entrant (kg/s), Matière sèche entrée (-), Matière sèche poudre (-), T° produit entrée (°C), Air sec (kg/s), Humidité absolue entrée (kg/kg), T° air entrée (°C), Pression (bar), … (9 au total)
     - 2 entrée(s) / 1 sortie(s), air humide ; prise de signal
     - ``ThermodynamicCycles.SprayDryer.SprayDryer``
     - :doc:`../002-thermodynamic_cycles/dessalement_evaporation`
   * - |ic_995| **Volume de bâtiment**

       ``building_volume.py``
     - Nœud « Volume de bâtiment » : bilan thermique dynamique, besoin de chauffage.

       *Réglages* : Volume intérieur V (m³), Température extérieure (°C), Fenêtres : surface vitrée A_fenetre (m² ; 0 = voir UA), Fenêtres : coefficient U (W/m²·K), UA des fenêtres si A_fenetre = 0 (W/K ; 0 = sans fenêtres), Renouvellement d'air extérieur hors port (m³/h ; 0 par défaut), Consigne de chauffage (°C), Apports internes (W), … (63 au total)
     - 1 entrée(s) / 1 sortie(s), air humide ; prise de signal
     - ``AHU.air_humide.air_humide``, ``Building.BuildingRC``, ``Building.avant_projet``
     - :doc:`../003-batiment/buildingrc`, :doc:`../002-thermodynamic_cycles/secheurs`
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
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``Building.emetteur``
     - :doc:`../003-batiment/buildingrc`, :doc:`../003-batiment/index`
   * - |ic_120| **Désurchauffeur**

       ``desuperheater.py``
     - Nœud Désurchauffeur : refroidit la vapeur surchauffée jusqu'à saturation.
     - 1 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Desuperheater.Desuperheater``
     - :doc:`../002-thermodynamic_cycles/chiller`, :doc:`../002-thermodynamic_cycles/echangeurs`
   * - |ic_40| **Mélangeur**

       ``operations.py``
     - Mélange adiabatique de deux courants de même fluide : débits additionnés, pression minimale, enthalpie moyenne pondérée par le débit.
     - 2 entrée(s) / 1 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Mixer.Mixer``
     - :doc:`../002-thermodynamic_cycles/melangeur_flash_stockage`
   * - |ic_370| **Séparateur liq/vap**

       ``separator.py``
     - Nœud Séparateur liquide/vapeur (Separator_Simple).
     - 1 entrée(s) / 2 sortie(s), fluide ; prise de signal
     - ``ThermodynamicCycles.Fittings.Separator_Simple``
     - :doc:`../002-thermodynamic_cycles/raccords_fittings`, :doc:`../002-thermodynamic_cycles/melangeur_flash_stockage`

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
.. |ic_746| image:: ../images/icones_ihm/diaphragme.svg
   :width: 28px
.. |ic_747| image:: ../images/icones_ihm/diaphragme.svg
   :width: 28px
.. |ic_748| image:: ../images/icones_ihm/cpt-thermique.svg
   :width: 28px
.. |ic_787| image:: ../images/icones_ihm/venturi.svg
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
.. |ic_531| image:: ../images/icones_ihm/economic_pipe_diameter.svg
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
.. |ic_380| image:: ../images/icones_ihm/flash_tank.svg
   :width: 28px
.. |ic_624| image:: ../images/icones_ihm/sep-huile.svg
   :width: 28px
.. |ic_625| image:: ../images/icones_ihm/sep-huile.svg
   :width: 28px
.. |ic_626| image:: ../images/icones_ihm/cyclone.svg
   :width: 28px
.. |ic_627| image:: ../images/icones_ihm/cyclone.svg
   :width: 28px
.. |ic_628| image:: ../images/icones_ihm/filtre-presse.svg
   :width: 28px
.. |ic_629| image:: ../images/icones_ihm/filtre-presse.svg
   :width: 28px
.. |ic_738| image:: ../images/icones_ihm/secheur-plateaux.svg
   :width: 28px
.. |ic_739| image:: ../images/icones_ihm/secheur-bande.svg
   :width: 28px
.. |ic_741| image:: ../images/icones_ihm/iso_secheur_adsorption.svg
   :width: 28px
.. |ic_742| image:: ../images/icones_ihm/iso_secheur_frigo.svg
   :width: 28px
.. |ic_749| image:: ../images/icones_ihm/secheur.svg
   :width: 28px
.. |ic_778| image:: ../images/icones_ihm/secheur-tambour.svg
   :width: 28px
.. |ic_779| image:: ../images/icones_ihm/secheur-tambour.svg
   :width: 28px
.. |ic_790| image:: ../images/icones_ihm/multi_effect_evaporator.svg
   :width: 28px
.. |ic_800| image:: ../images/icones_ihm/reverse_osmosis.svg
   :width: 28px
.. |ic_810| image:: ../images/icones_ihm/msf.svg
   :width: 28px
.. |ic_812| image:: ../images/icones_ihm/iso_liquefacteur_gaz.svg
   :width: 28px
.. |ic_813| image:: ../images/icones_ihm/colonne-garnie.svg
   :width: 28px
.. |ic_814| image:: ../images/icones_ihm/colonne-garnie.svg
   :width: 28px
.. |ic_815| image:: ../images/icones_ihm/iso_hauteur_garnissage.svg
   :width: 28px
.. |ic_816| image:: ../images/icones_ihm/iso_distillation_discontinue.svg
   :width: 28px
.. |ic_822| image:: ../images/icones_ihm/three_phase_flash.svg
   :width: 28px
.. |ic_824| image:: ../images/icones_ihm/kremser_cascade.svg
   :width: 28px
.. |ic_826| image:: ../images/icones_ihm/activity_column.svg
   :width: 28px
.. |ic_827| image:: ../images/icones_ihm/component_separator.svg
   :width: 28px
.. |ic_828| image:: ../images/icones_ihm/evaporative_crystallizer.svg
   :width: 28px
.. |ic_834| image:: ../images/icones_ihm/secheur.svg
   :width: 28px
.. |ic_835| image:: ../images/icones_ihm/iso_sechage_diffusion.svg
   :width: 28px
.. |ic_836| image:: ../images/icones_ihm/lit-fixe.svg
   :width: 28px
.. |ic_837| image:: ../images/icones_ihm/lit-fixe.svg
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
.. |ic_481| image:: ../images/icones_ihm/iso_conduite_gaz.svg
   :width: 28px
.. |ic_482| image:: ../images/icones_ihm/iso_conduite_gaz_dim.svg
   :width: 28px
.. |ic_483| image:: ../images/icones_ihm/iso_conduite_fanno.svg
   :width: 28px
.. |ic_484| image:: ../images/icones_ihm/iso_conduite_gaz_liquide.svg
   :width: 28px
.. |ic_485| image:: ../images/icones_ihm/iso_tuyauterie_frigorifique.svg
   :width: 28px
.. |ic_486| image:: ../images/icones_ihm/iso_tuyauterie_frigorifique_dim.svg
   :width: 28px
.. |ic_489| image:: ../images/icones_ihm/iso_purge_chaudiere_economie.svg
   :width: 28px
.. |ic_491| image:: ../images/icones_ihm/iso_retour_condensats_economie.svg
   :width: 28px
.. |ic_492| image:: ../images/icones_ihm/iso_releve_purgeurs.svg
   :width: 28px
.. |ic_493| image:: ../images/icones_ihm/iso_vannes_nues.svg
   :width: 28px
.. |ic_495| image:: ../images/icones_ihm/discretized_hex.svg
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
.. |ic_735| image:: ../images/icones_ihm/plancher.svg
   :width: 28px
.. |ic_745| image:: ../images/icones_ihm/economiseur.svg
   :width: 28px
.. |ic_753| image:: ../images/icones_ihm/condenseur.svg
   :width: 28px
.. |ic_754| image:: ../images/icones_ihm/condenseur.svg
   :width: 28px
.. |ic_755| image:: ../images/icones_ihm/condenseur.svg
   :width: 28px
.. |ic_757| image:: ../images/icones_ihm/double-enveloppe.svg
   :width: 28px
.. |ic_770| image:: ../images/icones_ihm/solar_collector.svg
   :width: 28px
.. |ic_771| image:: ../images/icones_ihm/ventilo.svg
   :width: 28px
.. |ic_772| image:: ../images/icones_ihm/calorifuge.svg
   :width: 28px
.. |ic_796| image:: ../images/icones_ihm/iso_conduite_enterree.svg
   :width: 28px
.. |ic_797| image:: ../images/icones_ihm/iso_conduite_enterree_double.svg
   :width: 28px
.. |ic_798| image:: ../images/icones_ihm/iso_conduite_enterree_caniveau.svg
   :width: 28px
.. |ic_799| image:: ../images/icones_ihm/iso_conduite_enterree_temperature_sol.svg
   :width: 28px
.. |ic_801| image:: ../images/icones_ihm/iso_conduite_enterree_dim.svg
   :width: 28px
.. |ic_839| image:: ../images/icones_ihm/roue.svg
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
.. |ic_823| image:: ../images/icones_ihm/plug_flow_reactor.svg
   :width: 28px
.. |ic_825| image:: ../images/icones_ihm/stirred_tank_reactor.svg
   :width: 28px
.. |ic_940| image:: ../images/icones_ihm/gasifier.svg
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
.. |ic_731| image:: ../images/icones_ihm/cheminee.svg
   :width: 28px
.. |ic_732| image:: ../images/icones_ihm/cheminee.svg
   :width: 28px
.. |ic_733| image:: ../images/icones_ihm/four.svg
   :width: 28px
.. |ic_734| image:: ../images/icones_ihm/four.svg
   :width: 28px
.. |ic_736| image:: ../images/icones_ihm/ballon-ecs.svg
   :width: 28px
.. |ic_743| image:: ../images/icones_ihm/iso_ballon_botte.svg
   :width: 28px
.. |ic_752| image:: ../images/icones_ihm/iso_chaudiere_te.svg
   :width: 28px
.. |ic_761| image:: ../images/icones_ihm/iso_jeu_barres.svg
   :width: 28px
.. |ic_762| image:: ../images/icones_ihm/iso_jeu_barres_dim.svg
   :width: 28px
.. |ic_763| image:: ../images/icones_ihm/condensateur.svg
   :width: 28px
.. |ic_764| image:: ../images/icones_ihm/batterie-elec.svg
   :width: 28px
.. |ic_765| image:: ../images/icones_ihm/lampe.svg
   :width: 28px
.. |ic_766| image:: ../images/icones_ihm/lampe.svg
   :width: 28px
.. |ic_791| image:: ../images/icones_ihm/iso_chaudiere_recuperation.svg
   :width: 28px
.. |ic_792| image:: ../images/icones_ihm/iso_chaudiere_recuperation_dim.svg
   :width: 28px
.. |ic_807| image:: ../images/icones_ihm/iso_rayonnement_fumees.svg
   :width: 28px
.. |ic_808| image:: ../images/icones_ihm/four.svg
   :width: 28px
.. |ic_809| image:: ../images/icones_ihm/four.svg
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
.. |ic_487| image:: ../images/icones_ihm/iso_fuite_air_comprime.svg
   :width: 28px
.. |ic_488| image:: ../images/icones_ihm/iso_essai_fuites_air.svg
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
.. |ic_718| image:: ../images/icones_ihm/compressed_air_plant.svg
   :width: 28px
.. |ic_719| image:: ../images/icones_ihm/broyeur.svg
   :width: 28px
.. |ic_721| image:: ../images/icones_ihm/extrudeuse.svg
   :width: 28px
.. |ic_722| image:: ../images/icones_ihm/transport-pneu.svg
   :width: 28px
.. |ic_723| image:: ../images/icones_ihm/transport-pneu.svg
   :width: 28px
.. |ic_724| image:: ../images/icones_ihm/convoyeur-vis.svg
   :width: 28px
.. |ic_725| image:: ../images/icones_ihm/convoyeur-vis.svg
   :width: 28px
.. |ic_726| image:: ../images/icones_ihm/convoyeur-bande.svg
   :width: 28px
.. |ic_727| image:: ../images/icones_ihm/convoyeur-bande.svg
   :width: 28px
.. |ic_728| image:: ../images/icones_ihm/elevateur-godets.svg
   :width: 28px
.. |ic_729| image:: ../images/icones_ihm/elevateur-godets.svg
   :width: 28px
.. |ic_751| image:: ../images/icones_ihm/pompe-vol.svg
   :width: 28px
.. |ic_756| image:: ../images/icones_ihm/iso_agitateur.svg
   :width: 28px
.. |ic_760| image:: ../images/icones_ihm/recip_engine.svg
   :width: 28px
.. |ic_767| image:: ../images/icones_ihm/moteur.svg
   :width: 28px
.. |ic_768| image:: ../images/icones_ihm/moteur.svg
   :width: 28px
.. |ic_769| image:: ../images/icones_ihm/variateur.svg
   :width: 28px
.. |ic_773| image:: ../images/icones_ihm/pompe.svg
   :width: 28px
.. |ic_774| image:: ../images/icones_ihm/circulateur.svg
   :width: 28px
.. |ic_775| image:: ../images/icones_ihm/pompe-vide.svg
   :width: 28px
.. |ic_776| image:: ../images/icones_ihm/pompe-anneau.svg
   :width: 28px
.. |ic_777| image:: ../images/icones_ihm/pompe-vide.svg
   :width: 28px
.. |ic_780| image:: ../images/icones_ihm/mvr.svg
   :width: 28px
.. |ic_793| image:: ../images/icones_ihm/generateur.svg
   :width: 28px
.. |ic_794| image:: ../images/icones_ihm/equip-generique.svg
   :width: 28px
.. |ic_795| image:: ../images/icones_ihm/equip-generique.svg
   :width: 28px
.. |ic_310| image:: ../images/icones_ihm/nozzle.svg
   :width: 28px
.. |ic_320| image:: ../images/icones_ihm/diffuser.svg
   :width: 28px
.. |ic_340| image:: ../images/icones_ihm/mixing_chamber.svg
   :width: 28px
.. |ic_350| image:: ../images/icones_ihm/ejector.svg
   :width: 28px
.. |ic_330| image:: ../images/icones_ihm/mixer.svg
   :width: 28px
.. |ic_737| image:: ../images/icones_ihm/vase-expansion.svg
   :width: 28px
.. |ic_744| image:: ../images/icones_ihm/bouteille-decouplage.svg
   :width: 28px
.. |ic_781| image:: ../images/icones_ihm/soupape.svg
   :width: 28px
.. |ic_782| image:: ../images/icones_ihm/soupape.svg
   :width: 28px
.. |ic_783| image:: ../images/icones_ihm/detendeur.svg
   :width: 28px
.. |ic_784| image:: ../images/icones_ihm/detendeur.svg
   :width: 28px
.. |ic_785| image:: ../images/icones_ihm/filtre-y.svg
   :width: 28px
.. |ic_786| image:: ../images/icones_ihm/filtre-y.svg
   :width: 28px
.. |ic_788| image:: ../images/icones_ihm/lit-fixe.svg
   :width: 28px
.. |ic_789| image:: ../images/icones_ihm/lit-fixe.svg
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
.. |ic_717| image:: ../images/icones_ihm/spot_price_fr.svg
   :width: 28px
.. |ic_802| image:: ../images/icones_ihm/etude_tarif_sonelgaz.svg
   :width: 28px
.. |ic_803| image:: ../images/icones_ihm/etude_tarif_gaz_sonelgaz.svg
   :width: 28px
.. |ic_804| image:: ../images/icones_ihm/droite_energie_production.svg
   :width: 28px
.. |ic_805| image:: ../images/icones_ihm/rentabilite_action.svg
   :width: 28px
.. |ic_806| image:: ../images/icones_ihm/synthese_actions.svg
   :width: 28px
.. |ic_829| image:: ../images/icones_ihm/remplacement_equipement.svg
   :width: 28px
.. |ic_831| image:: ../images/icones_ihm/iso_refroidissement_aliment.svg
   :width: 28px
.. |ic_832| image:: ../images/icones_ihm/iso_congelation_aliment.svg
   :width: 28px
.. |ic_833| image:: ../images/icones_ihm/iso_chambre_froide.svg
   :width: 28px
.. |ic_838| image:: ../images/icones_ihm/iso_stockage_nodules.svg
   :width: 28px
.. |ic_841| image:: ../images/icones_ihm/charge_moteur.svg
   :width: 28px
.. |ic_842| image:: ../images/icones_ihm/eau_tour_refroidissement.svg
   :width: 28px
.. |ic_843| image:: ../images/icones_ihm/tirage_thermique.svg
   :width: 28px
.. |ic_844| image:: ../images/icones_ihm/bain_ouvert.svg
   :width: 28px
.. |ic_845| image:: ../images/icones_ihm/degres_jours.svg
   :width: 28px
.. |ic_846| image:: ../images/icones_ihm/cogeneration.svg
   :width: 28px
.. |ic_847| image:: ../images/icones_ihm/facture_generique.svg
   :width: 28px
.. |ic_848| image:: ../images/icones_ihm/stockage_glace.svg
   :width: 28px
.. |ic_851| image:: ../images/icones_ihm/debit_variable.svg
   :width: 28px
.. |ic_852| image:: ../images/icones_ihm/free_cooling_eau.svg
   :width: 28px
.. |ic_853| image:: ../images/icones_ihm/rendement_moteur_ue.svg
   :width: 28px
.. |ic_854| image:: ../images/icones_ihm/etancheite_air.svg
   :width: 28px
.. |ic_855| image:: ../images/icones_ihm/degres_jours_mensuels.svg
   :width: 28px
.. |ic_856| image:: ../images/icones_ihm/economie_eau_chaude.svg
   :width: 28px
.. |ic_960| image:: ../images/icones_ihm/pinch_study.svg
   :width: 28px
.. |ic_976| image:: ../images/icones_ihm/exergy_study.svg
   :width: 28px
.. |ic_982| image:: ../images/icones_ihm/energy_bill.svg
   :width: 28px
.. |ic_986| image:: ../images/icones_ihm/hybrid_heat_dispatch.svg
   :width: 28px
.. |ic_505| image:: ../images/icones_ihm/shell_tube_hex.svg
   :width: 28px
.. |ic_930| image:: ../images/icones_ihm/hooper_method_2k.svg
   :width: 28px
.. |ic_931| image:: ../images/icones_ihm/darby_method_3k.svg
   :width: 28px
.. |ic_932| image:: ../images/icones_ihm/orifice.svg
   :width: 28px
.. |ic_934| image:: ../images/icones_ihm/check_valve.svg
   :width: 28px
.. |ic_942| image:: ../images/icones_ihm/spray_dryer.svg
   :width: 28px
.. |ic_995| image:: ../images/icones_ihm/building_volume.svg
   :width: 28px
.. |ic_996| image:: ../images/icones_ihm/outdoor_temperature.svg
   :width: 28px
.. |ic_997| image:: ../images/icones_ihm/heating_terminal.svg
   :width: 28px
.. |ic_120| image:: ../images/icones_ihm/desuperheater.svg
   :width: 28px
.. |ic_40| image:: ../images/icones_ihm/operations.png
   :width: 28px
.. |ic_370| image:: ../images/icones_ihm/separator.svg
   :width: 28px
