Centrale vapeur : chaudière, dégazeur, condenseur de surface
============================================================

À quoi ça sert
--------------

Trois modules de ``ThermodynamicCycles`` font le bilan des équipements d'une
centrale vapeur, autour de la turbine :

- ``SteamBoiler`` : chaudière à tubes d'eau au gaz ; **combien de gaz** pour un
  débit de vapeur, ou combien de vapeur pour un débit de gaz, et quel rendement ;
- ``Deaerator`` : dégazeur thermique ; **combien de vapeur** pour porter l'eau
  alimentaire à saturation ;
- ``SurfaceCondenser`` : condenseur de turbine, en trois classes :

  - ``Object`` : la pression est imposée ; puissance et **débit d'eau** de
    refroidissement ;
  - ``SurfaceCondenserBehavior`` : le condenseur existe ; **quelle pression** il tient ;
  - ``SurfaceCondenserDesign`` : **quelle surface**, combien de tubes, quelle longueur.

Pour la turbine, voir :doc:`turbine`. Pour le détail des pertes par les fumées,
voir :doc:`ng_boiler_efficiency`.

Exemple
-------

Une centrale de 36 t/h de vapeur à 40 bar absolus et 400 °C. La turbine rejette
8,97 kg/s au condenseur ; le dégazeur reçoit les condensats, l'appoint qui compense
la purge, et de la vapeur soutirée à 3 bar absolus. Le titre 0,90 à l'échappement
est une donnée de l'exemple.

.. code-block:: python

   from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI
   from ThermodynamicCycles.SteamBoiler import SteamBoiler
   from ThermodynamicCycles.Deaerator import Deaerator
   from ThermodynamicCycles.SurfaceCondenser import SurfaceCondenser

   def poser(port, P_bar, h, F=None):
       port.fluid, port.P, port.h, port.F = "Water", P_bar * 1e5, h, F

   def h_eau(P_bar, T_degC):
       return ThermoPropsSI("H", "P", P_bar * 1e5, "T", T_degC + 273.15, "Water")

   # 1. Condenseur : 8,97 kg/s de vapeur au titre 0,90, à 0,08 bar absolu
   cond = SurfaceCondenser.Object()
   poser(cond.Inlet, 0.08, ThermoPropsSI("H", "P", 0.08e5, "Q", 0.90, "Water"), 8.97)
   poser(cond.Water_Inlet, 2.5, h_eau(2.5, 20))
   cond.P_cond_bar = 0.08
   cond.T_water_out_degC = 30.0             # le débit d'eau est calculé
   cond.calculate()
   print(f"condenseur : {cond.Q_cond_W / 1e6:.1f} MW à {cond.T_sat_degC:.1f} °C, "
         f"eau {cond.F_water * 3.6:.0f} t/h, DTLM {cond.DTLM:.1f} K")

   # 2. Dégazeur : condensats et appoint à 15 °C, vapeur saturée à 3 bar absolus
   degaz = Deaerator.Object()
   poser(degaz.Inlet_condensate, 3.0, cond.Outlet.h, cond.Outlet.F)
   poser(degaz.Inlet_makeup, 3.0, h_eau(3.0, 15), 0.20)
   poser(degaz.Inlet_steam, 3.0, ThermoPropsSI("H", "P", 3e5, "Q", 1, "Water"))
   degaz.P_bar = 1.21325                    # 0,2 bar relatif
   degaz.calculate()
   print(f"dégazeur : {degaz.T_sat_degC:.1f} °C, vapeur {degaz.F_steam * 3600:.0f} kg/h, "
         f"eau dégazée {degaz.F_feedwater:.2f} kg/s")

   # 3. Chaudière : ballon à 40 bar absolus, vapeur à 400 °C, purge 2 %
   chaud = SteamBoiler.Object()
   poser(chaud.Inlet, 45.0, h_eau(45.0, degaz.T_sat_degC), degaz.F_feedwater)
   chaud.P_drum_bar, chaud.T_steam_C = 40.0, 400.0
   chaud.blowdown_ratio = 0.02
   chaud.flue_gas_temperature_C, chaud.O2_measured = 150.0, 0.03
   chaud.calculate()
   print(f"chaudière : vapeur {chaud.m_steam_kg_s * 3.6:.1f} t/h, purge {chaud.m_blowdown_kg_s * 3600:.0f} kg/h, "
         f"utile {chaud.Q_useful_kW / 1e3:.1f} MW")
   print(f"gaz {chaud.fuel_flow_Nm3h:.0f} Nm3/h, excès d'air {chaud.excess_air_calc_pct:.1f} %, "
         f"rendement PCI {100 * chaud.efficiency_indirect_LHV:.1f} %, "
         f"PCS {100 * chaud.efficiency_indirect_HHV:.1f} %")

Sortie réelle :

.. code-block:: text

   condenseur : 19.4 MW à 41.5 °C, eau 1670 t/h, DTLM 16.0 K
   dégazeur : 105.1 °C, vapeur 3892 kg/h, eau dégazée 10.25 kg/s
   chaudière : vapeur 36.2 t/h, purge 724 kg/h, utile 28.0 MW
   gaz 2902 Nm3/h, excès d'air 15.0 %, rendement PCI 93.8 %, PCS 83.9 %

Le bilan de masse boucle : les 10,05 kg/s de vapeur produite se partagent entre le
condenseur (8,97) et le dégazeur (1,08) ; l'appoint de 0,20 kg/s remplace la purge.

Les pressions sont **absolues** : ajoutez 1,013 bar à la lecture du manomètre.

Paramètres à personnaliser
--------------------------

Chaque port d'entrée reçoit ``fluid``, ``P`` (Pa), ``h`` (J/kg) et ``F`` (kg/s).

``SteamBoiler.Object``
~~~~~~~~~~~~~~~~~~~~~~

Entrée ``Inlet`` (eau alimentaire) ; sorties ``Outlet`` (vapeur),
``Outlet_blowdown`` (purge) et ``FG_Outlet`` (fumées).

.. list-table::
   :header-rows: 1
   :widths: 36 64

   * - Attribut
     - Rôle
   * - ``P_drum_bar``
     - pression absolue du ballon (bar), obligatoire.
   * - ``T_steam_C``
     - température de la vapeur (°C). ``None`` : vapeur saturée.
   * - ``T_eco_out_C``
     - température d'eau en sortie d'économiseur (°C). ``None`` : économiseur non
       distingué, le bilan total ne change pas.
   * - ``steam_flow_kg_s`` ou ``Inlet.F``
     - débit de vapeur, ou d'eau alimentaire (kg/s). S'ils sont donnés tous les deux,
       ``steam_flow_kg_s`` l'emporte.
   * - ``ng_flow_Nm3h``
     - débit de gaz (Nm³/h). Laissez ``None`` pour le calculer.
   * - ``blowdown_ratio``
     - purge continue, en fraction du débit de **vapeur** (0 par défaut).
   * - ``feedwater_tds_ppm``, ``boiler_water_tds_ppm``
     - sels dissous de l'eau alimentaire et de l'eau de chaudière (ppm) : la purge est
       alors calculée. Donnez les deux.
   * - ``gas_composition``
     - fractions molaires du gaz. Par défaut 97 % CH4, 2 % C2H6, 1 % C3H8.
   * - ``flue_gas_temperature_C``
     - température des fumées **à la cheminée** (150 °C par défaut).
   * - ``O2_measured``, ``O2_basis``
     - O2 des fumées en fraction (0,03 par défaut), sur sec ``"dry"`` ou humide
       ``"wet"``.
   * - ``excess_air_pct``
     - excès d'air (%), à la place de l'O2.
   * - ``design_useful_heat_kW``
     - puissance utile nominale (kW), base des pertes par rayonnement. ``None`` : la
       puissance du point calculé est prise comme nominale.
   * - ``unaccounted_loss_pct``
     - pertes non mesurées ou marge, en % de l'énergie du gaz au PCS (0 par défaut).

Les données choisissent le mode, rendu dans ``mode`` : ``"A"`` vapeur connue,
``"B"`` gaz connu, ``"C"`` les deux connus (audit).

``Deaerator.Object``
~~~~~~~~~~~~~~~~~~~~

Entrées ``Inlet_steam``, ``Inlet_makeup`` (appoint), ``Inlet_condensate`` ; sorties
``Outlet`` (eau dégazée) et ``Outlet_vent`` (évent).

.. list-table::
   :header-rows: 1
   :widths: 36 64

   * - Attribut
     - Rôle
   * - ``P_bar``
     - pression absolue du dégazeur (bar). 1,21325 par défaut, soit 0,2 bar relatif et
       105 °C.
   * - ``vent_fraction``
     - fraction d'évent (0 par défaut : évent négligé).
   * - ``vent_basis``
     - base de cette fraction : ``"feedwater"`` (eau dégazée) ou ``"steam"`` (vapeur de
       dégazage).
   * - ``add_condensate()``
     - ajoute un retour de condensats et rend son port.

Le débit de ``Inlet_steam`` est un **résultat** : ne le saisissez pas.

``SurfaceCondenser``
~~~~~~~~~~~~~~~~~~~~

Entrées ``Inlet`` (vapeur d'échappement) et ``Water_Inlet`` (eau de
refroidissement) ; sorties ``Outlet`` (condensat) et ``Water_Outlet``.

.. list-table::
   :header-rows: 1
   :widths: 24 30 46

   * - Classe
     - Attribut
     - Rôle
   * - ``Object``, ``Design``
     - ``P_cond_bar``
     - pression absolue de condensation (bar). ``None`` : pression de ``Inlet``.
   * - ``Object``, ``Design``
     - ``T_water_out_degC``
     - sortie d'eau visée (°C) : le débit d'eau est calculé. ``None`` : donnez
       ``Water_Inlet.F``.
   * - les trois
     - ``subcooling``
     - sous-refroidissement du condensat (K), 0 par défaut.
   * - ``Behavior``
     - ``method``
     - ``"UA"`` (donnez ``UA``, W/K), ``"U_A"`` (``U`` et ``A``) ou ``"HEI"`` (``A``,
       ``C_HEI`` et ``V_water``).
   * - ``Design``
     - ``U``
     - coefficient global (W/(m²·K)), à fournir.
   * - ``Design``
     - ``V_water``, ``d_o``, ``d_i``, ``n_passes``
     - vitesse d'eau (2 m/s), diamètres extérieur et intérieur (25,4 et 22,9 mm, à
       saisir en m), nombre de passes (1).

``Behavior`` et ``Design`` abrègent ici ``SurfaceCondenserBehavior`` et
``SurfaceCondenserDesign``.

Variantes
---------

Chaudière : audit, gaz imposé, purge par les sels
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI
   from ThermodynamicCycles.SteamBoiler import SteamBoiler

   def chaudiere():
       c = SteamBoiler.Object()
       c.Inlet.fluid, c.Inlet.P = "Water", 45e5
       c.Inlet.h = ThermoPropsSI("H", "P", 45e5, "T", 105 + 273.15, "Water")
       c.P_drum_bar, c.T_steam_C, c.blowdown_ratio = 40.0, 400.0, 0.02
       return c

   # variante : audit, vapeur et gaz mesurés
   c = chaudiere()
   c.steam_flow_kg_s, c.ng_flow_Nm3h = 10.0, 3050.0
   c.calculate()
   print(f"mode {c.mode} : direct {100 * c.efficiency_direct_LHV:.1f} %, "
         f"indirect {100 * c.efficiency_indirect_LHV:.1f} %, écart {c.efficiency_gap_pts:+.1f} pt")

   # Gaz seul connu : quelle production de vapeur ?
   c = chaudiere()
   c.ng_flow_Nm3h = 2000.0
   c.design_useful_heat_kW = 28200.0        # puissance nominale : fixe le rayonnement
   c.calculate()
   print(f"mode {c.mode} : {c.m_steam_kg_s * 3.6:.1f} t/h de vapeur")

   # Purge calculée par les sels dissous, fumées à 120 °C
   c = chaudiere()
   c.steam_flow_kg_s, c.flue_gas_temperature_C = 10.0, 120.0
   c.feedwater_tds_ppm, c.boiler_water_tds_ppm = 100.0, 3000.0
   c.calculate()
   print(f"purge {100 * c.blowdown_ratio_calc:.2f} % de la vapeur, gaz {c.fuel_flow_Nm3h:.0f} Nm3/h, "
         f"rendement PCI {100 * c.efficiency_indirect_LHV:.1f} %")

   # Cas limite : eau alimentaire sous la pression du ballon
   c = chaudiere()
   c.steam_flow_kg_s, c.Inlet.P = 10.0, 10e5
   try:
       c.calculate()
   except ValueError as e:
       print("refusé :", e)

Sortie réelle :

.. code-block:: text

   mode C : direct 88.8 %, indirect 93.8 %, écart -5.0 pt
   mode B : 24.9 t/h de vapeur
   purge 3.45 % de la vapeur, gaz 2855 Nm3/h, rendement PCI 95.2 %
   refusé : Chaudière vapeur : eau alimentaire à 10.00 bar sous la pression du ballon (40.00 bar) ; placer une pompe alimentaire en amont.

En audit, le rendement direct vient des compteurs, l'indirect des pertes par les
fumées et le rayonnement. Ici, le gaz compté dépasse d'environ 5 % ce que les pertes
expliquent : vérifiez les compteurs de gaz et de vapeur, la purge réelle et l'O2 avant de
conclure.

Dégazeur : évent, second retour, condensats trop chauds
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI
   from ThermodynamicCycles.Deaerator import Deaerator

   def h_eau(T_degC):
       return ThermoPropsSI("H", "P", 3e5, "T", T_degC + 273.15, "Water")

   def degazeur(T_condensat):
       d = Deaerator.Object()
       d.Inlet_steam.fluid, d.Inlet_steam.P = "Water", 3e5
       d.Inlet_steam.h = ThermoPropsSI("H", "P", 3e5, "Q", 1, "Water")
       for port, T, F in ((d.Inlet_makeup, 15, 0.20), (d.Inlet_condensate, T_condensat, 8.97)):
           port.fluid, port.P, port.h, port.F = "Water", 3e5, h_eau(T), F
       return d

   # variante : évent de 0,1 % de l'eau dégazée
   d = degazeur(41.5)
   d.vent_fraction, d.vent_basis = 0.001, "feedwater"
   d.calculate()
   print(f"avec évent : vapeur {d.F_steam * 3600:.0f} kg/h, évent {d.F_vent * 3600:.0f} kg/h")

   # Un second retour de condensats, à 80 °C
   d = degazeur(41.5)
   retour = d.add_condensate()
   retour.fluid, retour.P, retour.h, retour.F = "Water", 3e5, h_eau(80), 2.0
   d.calculate()
   print(f"second retour : vapeur {d.F_steam * 3600:.0f} kg/h, eau dégazée {d.F_feedwater:.2f} kg/s")

   # Condensats sous pression à 120 °C : l'eau est déjà au-dessus de la saturation
   d = degazeur(120.0)
   d.calculate()
   print(f"vapeur nécessaire : {d.steam_required}, vapeur de détente {d.F_flash_excess * 3600:.0f} kg/h")

   # Cas limite : « vapeur » de chauffage trop froide
   d = degazeur(41.5)
   d.Inlet_steam.h = h_eau(90)
   try:
       d.calculate()
   except ValueError as e:
       print("refusé :", e)

Sortie réelle :

.. code-block:: text

   avec évent : vapeur 3925 kg/h, évent 37 kg/h
   second retour : vapeur 4221 kg/h, eau dégazée 12.34 kg/s
   vapeur nécessaire : False, vapeur de détente 789 kg/h
   refusé : Deaerator : la vapeur (h = 377.2 kJ/kg) ne peut pas chauffer l'eau a saturation (h_f = 440.7 kJ/kg) en fournissant l'event demande

Quand ``steam_required`` vaut ``False``, l'eau se détend dans le dégazeur : la vapeur de
détente sort par l'évent. Relevez la pression du dégazeur ou récupérez cette vapeur.

Condenseur : surface, puis tenue en été
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Dimensionnez d'abord, puis reprenez la surface trouvée dans
``SurfaceCondenserBehavior``. U = 3 000 W/(m²·K) est une donnée de l'exemple.

.. code-block:: python

   from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI
   from ThermodynamicCycles.SurfaceCondenser import SurfaceCondenser

   def alimenter(c, T_eau, F_eau=None):
       c.Inlet.fluid, c.Inlet.P, c.Inlet.F = "Water", 0.08e5, 8.97
       c.Inlet.h = ThermoPropsSI("H", "P", 0.08e5, "Q", 0.90, "Water")
       w = c.Water_Inlet
       w.fluid, w.P, w.F = "Water", 2.5e5, F_eau
       w.h = ThermoPropsSI("H", "P", 2.5e5, "T", T_eau + 273.15, "Water")
       return c

   # Dimensionnement : eau de 20 à 30 °C, U = 3 000 W/(m2.K)
   d = alimenter(SurfaceCondenser.SurfaceCondenserDesign(), 20.0)
   d.P_cond_bar, d.T_water_out_degC, d.U = 0.08, 30.0, 3000.0
   d.V_water, d.d_o, d.d_i, d.n_passes = 2.0, 0.0254, 0.0229, 2
   d.calculate()
   print(f"surface {d.A_required:.0f} m2, {d.N_tubes_per_pass:.0f} tubes par passe, "
         f"longueur {d.L_tube:.1f} m, eau {d.F_water:.0f} kg/s")

   # variante : le même condenseur en été, puis encrassé
   for T_eau, U in ((20.0, 3000.0), (28.0, 3000.0), (28.0, 2000.0)):
       b = alimenter(SurfaceCondenser.SurfaceCondenserBehavior(), T_eau, d.F_water)
       b.method, b.U, b.A = "U_A", U, d.A_required
       b.calculate()
       print(f"eau {T_eau:.0f} °C, U {U:.0f} : {1000 * b.P_cond_bar:.0f} mbar, "
             f"{b.T_sat_degC:.1f} °C, sortie d'eau {b.T_water_out_C:.1f} °C")

   # Cas limite : eau à 45 °C en sortie pour une vapeur à 41,5 °C
   d.T_water_out_degC = 45.0
   try:
       d.calculate()
   except ValueError as e:
       print("refusé :", e)

Sortie réelle :

.. code-block:: text

   surface 404 m2, 564 tubes par passe, longueur 4.5 m, eau 464 kg/s
   eau 20 °C, U 3000 : 80 mbar, 41.5 °C, sortie d'eau 30.0 °C
   eau 28 °C, U 3000 : 119 mbar, 49.2 °C, sortie d'eau 37.9 °C
   eau 28 °C, U 2000 : 169 mbar, 56.5 °C, sortie d'eau 37.7 °C
   refusé : SurfaceCondenserDesign : croisement de temperatures (T_sat 41.51 degC, sortie d'eau 45.00 degC) -- consigne irrealisable

La première ligne retrouve la consigne de 80 mbar. Avec une eau à 28 °C, la pression
monte de moitié ; avec un coefficient U réduit d'un tiers en plus, elle double.

Pièges
------

- **La chaudière est un bilan, pas un dimensionnement.** La température des fumées est
  une donnée : elle ne varie ni avec la charge, ni avec l'économiseur. À charge
  partielle, saisissez la valeur mesurée.
- **Température de fumées.** La classe refuse des fumées plus froides que l'eau
  alimentaire, sauf si l'air est préchauffé (``air_temperature_C``). Au-dessus, elle ne
  juge pas si la valeur est réaliste pour votre installation.
- **Rendement au PCS** : ``efficiency_direct_HHV`` et ``efficiency_indirect_HHV``
  comptent aussi l'humidité de l'air comburant. Pour comparer à un ouvrage américain,
  calculez ``Q_useful_kW / Q_fuel_HHV_kW``. Sur le cas de Ganapathy à pleine charge :
  82,6 % contre 83,5 %.
- **La purge compte dans la puissance utile.** ``Q_blowdown_kW`` donne la chaleur qu'elle
  emporte.
- **Charge partielle** : renseignez ``design_useful_heat_kW``. Sinon le rayonnement est
  calculé comme si la charge partielle était la charge nominale, donc sous-estimé.
- **Pompe alimentaire non calculée.** L'eau doit arriver au moins à la pression du
  ballon. L'exemple néglige l'échauffement dans la pompe : voir :doc:`pompe`.
- **Dégazeur adiabatique, sans perte de charge.** Les gaz dissous ne sont pas calculés :
  le module ne donne pas l'O2 résiduel. L'évent est compté comme de la vapeur pure.
- **Croisement de températures au condenseur.** ``Object`` ne refuse pas une sortie
  d'eau plus chaude que la vapeur : il rend ``temperature_cross = True`` et ``DTLM = None``.
  Contrôlez-les. ``SurfaceCondenserDesign`` refuse.
- **U ne suit pas le débit d'eau.** Avec ``"UA"`` et ``"U_A"``, corrigez U vous-même si le
  débit change. La turbine n'est pas recalculée non plus : l'enthalpie d'échappement reste
  celle saisie.
- **Méthode HEI** : la constante et les facteurs de la norme ne sont pas fournis. Saisissez
  ``C_HEI`` (unités SI) ; les facteurs ``F_w``, ``F_m`` et ``F_c`` valent 1 par défaut.

Validation
----------

Tests ``test_steam_boiler_ganapathy_2003.py``, ``test_deaerator.py`` et
``test_surface_condenser.py``, dans ``test/ThermodynamicCycles/`` de la bibliothèque.
Pour Ganapathy 2003, les pages sont celles du PDF (page imprimée : environ 11 de moins).

.. list-table::
   :header-rows: 1
   :widths: 46 18 18 18

   * - Grandeur
     - Calculé
     - Publié
     - Écart
   * - Ganapathy 2003, table 3.4 p. 123 : puissance utile, 100 % de charge
     - 118,73
     - 118,71 MMBtu/h
     - +0,02 %
   * - Même table : gaz au PCS, 100 % de charge
     - 142,21
     - 141,89 MMBtu/h
     - +0,2 %
   * - Même table : gaz au PCS, 25 % de charge
     - 34,79
     - 34,68 MMBtu/h
     - +0,3 %
   * - Même table : rendement PCS du gaz, 100 % de charge
     - 83,49 %
     - 83,66 %
     - −0,17 pt
   * - Même table : rendement PCS du gaz, 25 % de charge
     - 83,75 %
     - 84,01 %
     - −0,26 pt
   * - Même table : vapeur pour le gaz publié
     - 99 772
     - 100 000 lb/h
     - −0,2 %
   * - Ganapathy 2003, ex. 2 p. 115-116 : puissance, vapeur saturée
     - 100,87
     - 100,8 MMBtu/h
     - < 0,1 %
   * - Spirax Sarco 2007, ex. 3.21.1 p. 3.21.8-3.21.9 : vapeur de dégazage
     - 335,2 kg/h
     - 334 kg/h
     - +0,4 %
   * - Ganapathy 1991, p. 241 : vapeur, appoint et condensats
     - 8 741,8
     - 8 741 lb/h
     - < 0,1 %
   * - Çengel et Ghajar 2015, ex. 11-3 p. 667-668 : puissance
     - 1 093 kW
     - 1 087 kW
     - +0,6 %
   * - Même exemple, eau de refroidissement
     - 32,66 kg/s
     - 32,5 kg/s
     - +0,5 %
   * - Même exemple, surface
     - 45,11 m²
     - 45 m²
     - +0,3 %
   * - Même exemple inversé, température de condensation
     - 29,95 °C
     - 30 °C
     - −0,05 K
   * - Rao 2011, p. 30-11 : nombre d'unités de transfert
     - 2,502
     - 2,5
     - < 0,1 %

Le calcul de la table 3.4 reprend la marge de 0,5 % de Ganapathy
(``unaccounted_loss_pct = 0.5``). Le reste de l'écart vient surtout du rayonnement, pris
dans l'EN 12952-15, et des enthalpies des fumées.

Deux erreurs viennent des sources :

- **Ganapathy, table 3.4 à 50 % de charge** : 50,09 MMBtu/h imprimés, incompatibles avec
  les autres colonnes, qui donnent 59,09. La bibliothèque calcule 59,09.
- **Spirax Sarco, évent p. 3.21.6** : 22,4 kg/h par 1 000 kg/h d'eau, mille fois plus que
  son propre calcul. Aucune valeur d'évent n'est donc proposée par défaut.

Ne sont pas validés sur un cas publié :

- la méthode HEI : les tests vérifient seulement qu'elle rend le même état que U imposé ;
- le nombre et la longueur des tubes : vérifiés par la géométrie seule ;
- l'évent du dégazeur : bilans de masse et d'énergie seulement ;
- la chaudière avec un air préchauffé par une source extérieure, ou en
  ``boiler_type = "fire_tube"`` : aucun test de ``SteamBoiler`` ne les couvre.

Rao signale aussi (p. 30-10) que la formule HEI peut s'écarter des mesures de terrain
jusqu'à environ 100 %.

Dans PyqtSimulator
------------------

Cinq nœuds reprennent ces classes : **Chaudière vapeur à tubes d'eau**, **Dégazeur
thermique**, **Condenseur de surface (consigne)**, **Condenseur de surface (existant)** et
**Condenseur de surface (dimensionnement)**.

Trois scènes de *File > Exemples > Composants et utilités* rejouent les cas publiés :

- *Chaudiere vapeur a tubes d'eau (Ganapathy 2003 table 3.4)* ;
- *Degazeur thermique (Spirax Sarco 2007 ex. 3.21.1)* ;
- *Condenseur de surface (Cengel 2015 ex. 11-3)*.

Voir aussi
----------

- :doc:`turbine` — la turbine entre la chaudière et le condenseur ;
- :doc:`ng_boiler_efficiency` — le rendement par les pertes, seul ;
- :doc:`melangeur_flash_stockage` — le mélangeur et le ballon de détente repris par le
  dégazeur ;
- :doc:`condenseur_calandre` — condenseur de procédé, avec calcul du coefficient d'échange.
