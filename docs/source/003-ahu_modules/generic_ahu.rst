.. _generic_ahu:

CTA paramétrable — GenericAHU
=============================

Le sous-paquet ``AHU.GenericAHU`` simule une Centrale de Traitement d'Air (CTA)
sur une série chronologique. Il expose **deux classes** selon le mode :

* ``AirRecyclingAHU`` — CTA avec **recyclage** d'air (mélange air neuf + air repris) ;
* ``AirRecoveryAHU`` — CTA avec **récupération** de chaleur sur l'air extrait
  (échangeur air/air).

Chaque classe s'instancie avec ``Object(config: dict, data: pandas.DataFrame)``,
puis ``calculate()`` remplit le DataFrame de résultats ``ahu.df`` (une ligne par
pas de temps).

.. note::
   Il n'existe **pas** de classe ``GenericAHU`` ni de méthodes ``create_template``
   / ``run_simulation`` : on instancie directement ``AirRecyclingAHU`` ou
   ``AirRecoveryAHU`` avec un ``config`` (dict) et un ``data`` (DataFrame).

Mode recyclage — ``AirRecyclingAHU``
------------------------------------

.. figure:: ../images/scene_cta_recyclage_ashrae_fundamentals_2021_ch_1_ex_4.svg
   :alt: Air neuf et air recyclé entrant dans un caisson de mélange, une sortie d'air mélangé
   :align: center
   :width: 504px

   Dans l'interface, nœud « CTA recyclage air » : deux entrées d'air, une sortie soufflée. Scène livrée
   :doc:`../interface/scenes/cta_recyclage_ashrae_fundamentals_2021_ch_1_ex_4`.

**Configuration** (``dict`` de booléens décrivant la présence des composants) :

.. list-table::
   :header-rows: 1
   :widths: 30 55 15

   * - Clé
     - Description
     - Type
   * - ``recycling``
     - Active le mélange air neuf / air repris
     - bool
   * - ``pre_heating_coil``
     - Batterie de préchauffage
     - bool
   * - ``heating_coil``
     - Batterie chaude
     - bool
   * - ``cooling_coil``
     - Batterie froide
     - bool
   * - ``humidifier``
     - Humidificateur
     - bool
   * - ``humidifier_type``
     - ``"adiabatique"`` ou ``"vapeur"``
     - str
   * - ``post_heating_coil``
     - Batterie de post-chauffage
     - bool

**Données d'entrée** (colonnes du ``DataFrame``) : ``Timestamp``,
``Supply Air flow [m3/h]``, ``Mix Recycled Air [%]``, ``Fresh Air [T°C]``,
``Fresh Air [HR %]``, ``Recycled Air [T°C]``, ``Recycled Air [HR %]``,
``Supply Air Set Point [T°C]``, ``Supply Air Set Point [HR %]``,
``Defrost Coil Set Point [T°C]``.

.. code-block:: python

   import pandas as pd
   from AHU.GenericAHU.AirRecyclingAHU import Object as AirRecyclingAHU

   config = {
       "recycling": True,
       "pre_heating_coil": False,
       "heating_coil": True,
       "cooling_coil": True,
       "humidifier": True,
       "humidifier_type": "adiabatique",
       "post_heating_coil": True,
   }

   data = pd.DataFrame({
       "Timestamp": pd.date_range("2024-01-15 00:00", periods=12, freq="h"),
       "Supply Air flow [m3/h]":       [10000] * 12,
       "Mix Recycled Air [%]":         [70] * 12,
       "Fresh Air [T°C]":              [-5.0, -5.0, -5.0, -5.0, -5.0, -5.0,
                                        -5.0, -4.2, -3.3, -2.5, -1.7, -0.8],
       "Fresh Air [HR %]":             [80] * 12,
       "Recycled Air [T°C]":           [20] * 12,
       "Recycled Air [HR %]":          [45] * 12,
       "Supply Air Set Point [T°C]":   [18] * 12,
       "Supply Air Set Point [HR %]":  [50] * 12,
       "Defrost Coil Set Point [T°C]": [5] * 12,
   })

   ahu = AirRecyclingAHU(config=config, data=data)
   ahu.calculate()
   print(ahu.df.shape)                       # (12, 72)
   print(ahu.df[["Timestamp", "MXA_Outlet_T[°C]", "HC_Q_th[kW]",
                 "CC_Q_th[kW]", "POSTHC_Outlet_T[°C]", "POSTHC_Q_th[kW]"]].head(2).to_string())

Sortie réelle :

.. code-block:: text

   (12, 72)
               Timestamp  MXA_Outlet_T[°C]  HC_Q_th[kW]  CC_Q_th[kW]  POSTHC_Outlet_T[°C]  POSTHC_Q_th[kW]
   0 2024-01-15 00:00:00             12.03        20.68         -0.0                 18.0             11.5
   1 2024-01-15 01:00:00             12.03        20.68         -0.0                 18.0             11.5


Pour l'heure 0 (air neuf à −5 °C, 70 % recyclé) : l'air mélangé sort à 12,03 °C
(``MXA``), la batterie chaude fournit 20,68 kW (``HC_Q_th``), et le
post-chauffage 11,5 kW pour atteindre la consigne de soufflage 18 °C
(``POSTHC_Outlet_T``).

Mode récupération — ``AirRecoveryAHU``
--------------------------------------

Même principe, mais l'air neuf est préchauffé par un échangeur sur l'air extrait.
La ``config`` remplace ``recycling`` par ``exchange_type`` et ``heat_exchanger`` ; les données ajoutent ``Fresh Air [m3/h]``,
``Extracted Air [m3/h]``, ``Extracted Air [T°C]``, ``Extracted Air [HR %]`` et
``Heat exchanger efficiency [%]``.

.. figure:: ../images/scene_cta_recuperation_ashrae_hvac_2008_ch_25_ex_9.svg
   :alt: Deux entrées d'air et deux sorties autour d'un récupérateur
   :align: center
   :width: 498px

   Dans l'interface, nœud « CTA récupération air » : deux entrées et deux sorties, les flux ne se
   mélangent pas. Ici, il sert de prérefroidisseur-réchauffeur. Scène livrée
   :doc:`../interface/scenes/cta_recuperation_ashrae_hvac_2008_ch_25_ex_9`.

.. code-block:: python

   from AHU.GenericAHU.AirRecoveryAHU import Object as AirRecoveryAHU

   config = {
       "exchange_type": "none",
       "pre_heating_coil": False, "heating_coil": True,
       "cooling_coil": True, "humidifier": True,
       "humidifier_type": "adiabatique", "post_heating_coil": True,
       "heat_exchanger": False,   # échangeur air/air (désactivé ici)
   }
   # Même `data` que l'exemple précédent, complété des colonnes de l'air extrait
   data["Fresh Air [m3/h]"] = 10000              # débit d'air neuf [m³/h]
   data["Extracted Air [m3/h]"] = 10000          # débit d'air extrait [m³/h]
   data["Extracted Air [T°C]"] = 20.0            # °C
   data["Extracted Air [HR %]"] = 45.0           # %
   data["Heat exchanger efficiency [%]"] = 75    # utile si heat_exchanger=True
   ahu = AirRecoveryAHU(config=config, data=data)
   ahu.calculate()
   print(ahu.df.shape)   # (12, 55) : 54 colonnes + « Erreur »
   print(ahu.df["Erreur"].notna().sum(), "lignes refusées")
   print(ahu.df[["Timestamp", "HC_Q_th[kW]", "HMD_Outlet_RH[%]",
                 "POSTHC_Outlet_T[°C]"]].iloc[[0, 8]].to_string())
   print(ahu.df["Erreur"].iloc[0])

Sortie réelle :

.. code-block:: text

   (12, 55)
   8 lignes refusées
               Timestamp  HC_Q_th[kW]  HMD_Outlet_RH[%]  POSTHC_Outlet_T[°C]
   0 2024-01-15 00:00:00        84.65               NaN                  NaN
   8 2024-01-15 08:00:00        77.91             97.79                 18.0
   ValueError: Humidifier (adiabatique) : wo_target = 6.401 g/kg n'est pas atteignable depuis l'air d'entrée (w = 1.979 g/kg, h = 23.12 kJ/kg) : la sortie serait à HR = 103.1 % (T = 6.99 °C), au-delà de la saturation. Réduisez wo_target ou réchauffez l'air en amont.

Sans récupérateur, l'air neuf à −5 °C chauffé à 18 °C ne peut pas être porté à
6,4 g/kg par un humidificateur **adiabatique** : à enthalpie constante, il
saturerait avant (103 % d'HR à 6,99 °C). Ces huit heures sont **refusées** :
la ligne reste dans ``ahu.df``, avec des ``NaN`` à partir de l'humidificateur et
le message dans la colonne ``Erreur`` (dernière ligne de la sortie).

Jusqu'au 28/09/2026, ces lignes publiaient 103 % d'HR sans alerte ; et une
ligne en échec décalait les colonnes des composants aval d'une ligne (les
journaux étaient assemblés par position). Pour tenir la consigne d'hiver,
passez ``humidifier_type`` à ``"vapeur"``, ou activez le récupérateur.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 26 26 48

   * - Paramètre
     - Valeurs essayées
     - Effet mesuré (air neuf à −5 °C, consigne 18 °C / 50 %)
   * - ``humidifier_type``
     - ``"adiabatique"`` / ``"vapeur"``
     - Adiabatique : 8 heures refusées sans récupérateur. Vapeur : aucune ligne refusée.
   * - ``exchange_type``
     - ``"none"``, ``"heat plate exchanger"``, ``"energy wheel exchanger"``
     - Échangeur à plaques : sensible seulement. Roue enthalpique : transfère aussi l'humidité.
   * - ``heat_exchanger``
     - ``False`` / ``True``
     - Active le récupérateur ; sans lui, ``exchange_type`` est ignoré.
   * - ``Heat exchanger efficiency [%]``
     - 75 (colonne de ``data``)
     - Efficacité de l'échangeur, pas de temps par pas de temps.
   * - ``Mix Recycled Air [%]``
     - 70 (colonne de ``data``, mode recyclage)
     - Part d'air repris dans le mélange.

Variante : roue enthalpique
---------------------------

Même ``data``, même humidificateur adiabatique, mais avec une **roue
enthalpique** : elle récupère aussi l'humidité de l'air repris à l'évacuation, et les
huit heures refusées passent.

.. code-block:: python

   # variante : roue enthalpique (energy wheel exchanger), humidificateur adiabatique
   config_roue = dict(config, heat_exchanger=True,
                      exchange_type="energy wheel exchanger")
   roue = AirRecoveryAHU(config=config_roue, data=data)
   roue.calculate()
   print("Erreur" in roue.df.columns)
   print(roue.df[["HC_Q_th[kW]", "HMD_Outlet_RH[%]",
                  "POSTHC_Outlet_T[°C]"]].iloc[[0, 8]].to_string())

Sortie réelle :

.. code-block:: text

   False
      HC_Q_th[kW]  HMD_Outlet_RH[%]  POSTHC_Outlet_T[°C]
   0        22.04             61.50                 18.0
   8        19.51             60.36                 18.0

Aucune ligne refusée, et la batterie chaude ne fournit plus que 22 kW là où le
cas sans récupérateur en demandait 84 kW à l'heure 0.

.. warning::
   La colonne ``Erreur`` **n'existe que si au moins une ligne a échoué** : sur un
   calcul sans refus, ``ahu.df["Erreur"]`` lève un ``KeyError``. Testez d'abord
   ``"Erreur" in ahu.df.columns``.

.. _generic_ahu_reglages:

Régler chaque module
--------------------

Sans réglage, chaque module vise les consignes de soufflage. ``reglages`` donne à un module ses propres valeurs (depuis la
version 202612232030). Les clés sont les préfixes des colonnes de résultats :

.. list-table::
   :header-rows: 1
   :widths: 14 30 56

   * - Clé
     - Module
     - Réglages
   * - ``EXC``
     - récupérateur
     - ``T_efficiency`` (%), ``T_target`` : température à ne pas dépasser (°C)
   * - ``PREHC``
     - batterie antigivre
     - ``To_target`` (°C), ``P_drop`` (Pa)
   * - ``HC``
     - batterie chaude
     - ``To_target`` (°C), ``P_drop`` (Pa)
   * - ``CC``
     - batterie froide
     - ``T_target`` (°C), ``w_target`` (g/kg), ``T_sat`` : température de surface (°C, 7 par défaut), ``Outlet_RH`` (%, 90 par
       défaut), ``P_drop`` (Pa)
   * - ``HMD``
     - humidificateur
     - ``wo_target`` (g/kg), ``T_vap`` : température de la vapeur (°C, 100 par défaut), ``P_drop`` (Pa)
   * - ``POSTHC``
     - post-chauffage
     - ``To_target`` (°C), ``P_drop`` (Pa)

Exemple : les huit heures refusées plus haut. L'air chauffé à 18 °C est trop froid pour l'humidificateur adiabatique. On
chauffe davantage avant lui, et on coupe la batterie froide, qui ramènerait l'air à 18 °C :

.. code-block:: python

   # à la suite : même CTA sans récupérateur, humidificateur adiabatique
   for t_batterie in (18.0, 25.0, 30.0, 40.0):
       cta = AirRecoveryAHU(config=dict(config, cooling_coil=False), data=data.head(1),
                            reglages={"HC": {"To_target": t_batterie}})
       try:
           cta.calculate()
       except RuntimeError:
           print(f"batterie chaude à {t_batterie:.0f} °C : refusé, l'air saturerait")
           continue
       r = cta.df.iloc[0]
       print(f"batterie chaude à {t_batterie:.0f} °C : {r['HC_Q_th[kW]']:.1f} + {r['POSTHC_Q_th[kW]']:.1f} kW, "
             f"{r['HMD_F_water[kg/h]']:.1f} kg/h d'eau, soufflage {r['POSTHC_Outlet_T[°C]']:.1f} °C "
             f"et {r['POSTHC_Outlet_RH[%]']:.0f} %")

Sortie réelle :

.. code-block:: text

   batterie chaude à 18 °C : refusé, l'air saturerait
   batterie chaude à 25 °C : 110.4 + 15.1 kW, 58.0 kg/h d'eau, soufflage 18.0 °C et 50 %
   batterie chaude à 30 °C : 128.8 + 0.0 kW, 58.0 kg/h d'eau, soufflage 18.9 °C et 47 %
   batterie chaude à 40 °C : 165.6 + 0.0 kW, 58.0 kg/h d'eau, soufflage 28.8 °C et 26 %

À 25 °C, l'humidificateur fonctionne et le post-chauffage finit le travail. Dès 30 °C, la batterie chauffe trop : la CTA
souffle plus chaud que la consigne. Montez la température par petits pas.

**Dans l'interface** (PyqtSimulator et https://www.energysystemmodels.eu), les nœuds « CTA recyclage air » et « CTA récupération
air » montrent ces réglages sous chaque module, dès que vous le mettez sur « Oui ». Un champ vide garde la consigne de soufflage.

* **Un module réglé doit être activé** dans ``config``, sinon le calcul est refusé avec un message.
* **Batterie froide** : la teneur en eau demandée doit rester au-dessus de la saturation à ``T_sat``. Pour sécher plus, abaissez
  ``T_sat``.
* **Eau d'humidification** : jusqu'à la version 202612231830, la colonne ``HMD_F_water[kg/h]`` contenait des kg/s. Multipliez par
  3 600 les valeurs relevées avant.

Piège : un récupérateur mal réglé
---------------------------------

.. code-block:: python

   # à la suite : première heure, humidificateur à vapeur, échangeur à plaques demandé de cinq façons
   import warnings

   def batterie_chaude(efficacite=75, **reglage):
       config = {"pre_heating_coil": False, "heating_coil": True, "cooling_coil": True,
                 "humidifier": True, "humidifier_type": "vapeur", "post_heating_coil": True, **reglage}
       heure = data.head(1).copy()
       heure["Heat exchanger efficiency [%]"] = efficacite
       try:
           with warnings.catch_warnings(record=True) as messages:
               warnings.simplefilter("always")
               cta = AirRecoveryAHU(config=config, data=heure)
       except ValueError as err:
           return f"refusé : {err}"
       cta.calculate()
       avis = " (avertissement : sans récupérateur)" if messages else ""
       return f"{cta.df['HC_Q_th[kW]'].iloc[0]:.1f} kW{avis}"

   plaques = "heat plate exchanger"
   print("nom exact, 75 %            :", batterie_chaude(exchange_type=plaques, heat_exchanger=True))
   print("majuscule en trop          :", batterie_chaude(exchange_type="Heat plate exchanger", heat_exchanger=True))
   print("heat_exchanger oublié      :", batterie_chaude(exchange_type=plaques))
   print("50 % écrits dans config    :", batterie_chaude(exchange_type=plaques, heat_exchanger=True,
                                                         heat_exchanger_efficiency=50))
   print("50 % écrits dans data      :", batterie_chaude(50, exchange_type=plaques, heat_exchanger=True))

Sortie réelle :

.. code-block:: text

   nom exact, 75 %            : 22.0 kW
   majuscule en trop          : refusé : AirRecoveryAHU : exchange_type = 'Heat plate exchanger' inconnu ; admis : 'none', 'heat plate exchanger', 'energy wheel exchanger'
   heat_exchanger oublié      : 84.7 kW (avertissement : sans récupérateur)
   50 % écrits dans config    : refusé : AirRecoveryAHU : clé(s) de config inconnue(s) 'heat_exchanger_efficiency' ; admises : cooling_coil, exchange_type, heat_exchanger, heating_coil, humidifier, humidifier_type, post_heating_coil, pre_heating_coil, recycling
   50 % écrits dans data      : 42.9 kW

* **Deux réglages vont ensemble** : ``exchange_type`` et ``heat_exchanger=True``. Sans le second, un avertissement
  s'affiche, la CTA est calculée sans récupérateur et la batterie chaude est presque quatre fois trop grande.
* **L'efficacité se donne dans** ``data``, colonne ``Heat exchanger efficiency [%]``, pas dans ``config``.
* **Un nom ou une clé inconnus sont refusés.** Jusqu'à la version 202612230530, ils étaient ignorés sans message :
  relisez les configurations écrites avant.

Colonnes de résultats
---------------------

``ahu.df`` regroupe, pour chaque pas de temps, l'état psychrométrique à la
sortie de chaque composant, préfixé par un code de station :

* ``FA_`` air neuf (*Fresh Air*), ``RA_`` air repris (*Recycled Air*) ;
* ``AMX_`` / ``MXA_`` mélange, ``HC_`` batterie chaude, ``CC_`` batterie froide,
  ``HMD_`` humidificateur, ``POSTHC_`` post-chauffage (= air soufflé final).

Pour chaque station : ``T[°C]``, ``RH[%]``, ``h[kJ/kgas]``, ``w[gH2O/kgda]``,
débits, ``P[Pa]``. Les puissances thermiques sont ``HC_Q_th[kW]``,
``CC_Q_th[kW]``, ``HMD_Q_th[kW]``, ``POSTHC_Q_th[kW]`` et la consommation d'eau
``HMD_F_water[kg/h]``.

.. note::
   Les tests de référence sont ``test/AHU/test_GenericAHU_recycling.py`` et
   ``test/AHU/test_GenericAHU_recovery.py``.

.. _validation_generic_ahu_ashrae_ex4:

Validation chiffrée : ASHRAE 2021, ch. 1, exemple 4 (recyclage)
---------------------------------------------------------------

**Résultat.** Le caisson de mélange de ``AirRecyclingAHU`` rend 19,63 °C pour
19,5 publiés et 14,56 °C humide pour 14,6 : le même résultat que le composant
de mélange seul (:ref:`validation_airmix_ashrae_ex4`).

**Source** (relue) : *ASHRAE Handbook — Fundamentals*, 2021 SI, ch. 1,
**Example 4 p. 1.14** : 2 m³/s d'air extérieur à 4 °C sec / 2 °C humide
mélangés à 6,25 m³/s d'air repris à 25 °C / 50 % ; point de mélange lu sur le
diagramme : t3 = 19,5 °C, température humide 14,6 °C.

.. code-block:: python

   import pandas as pd
   from AHU.air_humide import air_humide as ah
   from AHU.GenericAHU.AirRecyclingAHU import Object as AirRecyclingAHU

   # ASHRAE Fundamentals 2021 SI, ch. 1, Example 4 p. 1.14 : 2 m³/s d'air extérieur
   # à 4 °C sec / 2 °C humide mélangés à 6,25 m³/s d'air repris à 25 °C / 50 %.
   # Publié (diagramme) : t3 = 19,5 °C, température humide 14,6 °C.
   config = {"recycling": True, "pre_heating_coil": False, "heating_coil": False,
             "cooling_coil": False, "humidifier": False,
             "humidifier_type": "adiabatique", "post_heating_coil": False}
   data = pd.DataFrame({
       "Timestamp": [pd.Timestamp("2024-01-15 00:00")],
       "Supply Air flow [m3/h]": [(2 + 6.25) * 3600],
       "Mix Recycled Air [%]": [100 * 6.25 / 8.25],
       "Fresh Air [T°C]": [4.0],
       "Fresh Air [HR %]": [ah.Air_RH(T_db=4, T_wb=2)],
       "Recycled Air [T°C]": [25.0],
       "Recycled Air [HR %]": [50.0],
       "Supply Air Set Point [T°C]": [18.0],
       "Supply Air Set Point [HR %]": [50.0],
       "Defrost Coil Set Point [T°C]": [5.0],
   })
   ahu = AirRecyclingAHU(config=config, data=data)
   ahu.calculate()
   ligne = ahu.df.iloc[0]
   t3 = ligne["MXA_Outlet_T[°C]"]
   print(f"t3_C     {t3:.2f}   (publié 19.5)")
   print(f"t3_wb_C  {ah.Air_T_wb(T_db=t3, RH=ligne['MXA_Outlet_RH[%]']):.2f}   (publié 14.6)")

Sortie réelle :

.. code-block:: text

   t3_C     19.63   (publié 19.5)
   t3_wb_C  14.56   (publié 14.6)

**Pourquoi +0,13 K.** Le livre place le point de mélange à la règle sur le
diagramme ; le modèle fait le bilan d'enthalpie exact sur les débits d'air sec.

**Piège.** ``Mix Recycled Air [%]`` partage le débit **volumique** de
soufflage (ici 6,25 / 8,25 = 75,76 %) ; chaque part est ensuite convertie en
air sec à sa propre masse volumique. Le mélange obtenu pèse donc 74,2 % d'air
repris en masse d'air sec, pas 75,76 %.

.. admonition:: Validation : ASHRAE Fundamentals 2021 SI, ch. 1, Ex. 4 p. 1.14, relu
   :class: validation

   **Montage** : ``AirRecyclingAHU`` réduit au recyclage (toutes les batteries
   et l'humidificateur désactivés), 29 700 m³/h dont 75,76 % repris.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - t3_C
        - 19,5
        - 19.63
        - +0,13 K
      * - t3_wb_C
        - 14,6
        - 14.56
        - −0,04 K

   **Conclusion.** Caisson de mélange de la CTA validé à la précision de
   lecture du diagramme (détail : :ref:`validation_generic_ahu_ashrae_ex4`).
   Les autres maillons sont validés sur leur page : air neuf (Ex. 2 p. 1.12),
   humidificateur vapeur (Ex. 5 p. 1.15), récupérateur à plaques (ASHRAE
   HVAC S&E 2024, ch. 26, Ex. 5).
