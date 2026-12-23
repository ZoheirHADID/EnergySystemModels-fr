Dimensionner une installation d'eau chaude
==========================================

À quoi ça sert
--------------

Cinq classes donnent les grandeurs à retenir pour une installation de chauffage, d'eau
glacée ou d'eau chaude sanitaire (ECS). Partez de votre question :

.. list-table::
   :header-rows: 1
   :widths: 56 44

   * - Votre question
     - Classe
   * - Quel ballon d'ECS, et quelle puissance pour le réchauffer ?
     - ``Tank.DHWStorageDesign``
   * - Quel volume de vase d'expansion ?
     - ``Tank.ExpansionTankDesign``
   * - Quelles températures de part et d'autre de la bouteille de découplage ?
     - ``HydraulicSeparator.HydraulicSeparator``
   * - Quelle température d'eau et quel débit pour mon plancher ?
     - ``RadiantPanel.RadiantFloorDesign``
   * - Quel débit d'air et quelle batterie pour mon ventilo-convecteur ?
     - ``AHU.FanCoil.FanCoilDesign``

Les quatre premières sont dans le paquet ``ThermodynamicCycles``, la dernière dans
``AHU``. ``HydraulicSeparator`` se raccorde au réseau par ses quatre ports. Les autres
n'ont pas de port : vous donnez le besoin, elles rendent le dimensionnement.

Les températures sont en °C, les puissances en W, les débits d'eau en kg/s. Les
pressions sont **absolues**, en bar.

Exemple
-------

Un immeuble de 60 occupants, chauffé par 800 m² de plancher à 50 W/m². Le tube, la
dalle, les pertes arrière, le volume d'eau et les pressions sont des hypothèses de
l'exemple.

Commencez par le plancher : il fixe la température de départ et le débit. La
bouteille donne ensuite le retour au générateur, puis le vase se calcule sur la
température la plus haute.

.. code-block:: python

   from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI
   from ThermodynamicCycles.HydraulicSeparator import HydraulicSeparator
   from ThermodynamicCycles.RadiantPanel import RadiantFloorDesign
   from ThermodynamicCycles.Tank import ExpansionTankDesign

   # 1. Plancher
   sol = RadiantFloorDesign.Object()
   sol.q_W_m2, sol.surface_m2, sol.ta_degC = 50.0, 800.0, 20.0
   sol.M_m, sol.Do_m, sol.Di_m = 0.15, 0.020, 0.016     # pas et tube PEX 20/16
   sol.xp_m, sol.kp_W_mK = 0.05, 1.2                    # axe des tubes à 5 cm, dalle
   sol.xc_m, sol.kc_W_mK = 0.01, 1.0                    # carrelage de 1 cm
   sol.qb_W_m2 = 5.0                                    # pertes vers le bas
   sol.delta_T_eau_K = 5.0
   sol.calculate()
   print(f"plancher  : surface {sol.tp_degC:.1f} °C, eau {sol.T_depart_degC:.1f} / "
         f"{sol.T_retour_degC:.1f} °C, {sol.F_kg_s:.2f} kg/s, {sol.Q_utile_W / 1000:.0f} kW utiles")

   # 2. Bouteille : la pompe du générateur débite 2,5 kg/s
   b = HydraulicSeparator.Object()
   for port, debit, t in ((b.PrimaryInlet, 2.5, sol.T_depart_degC),
                          (b.SecondaryInlet, sol.F_kg_s, sol.T_retour_degC)):
       port.fluid, port.F, port.P = "Water", debit, 2.0e5          # port : pression en Pa
       port.h = ThermoPropsSI("H", "P", 2.0e5, "T", t + 273.15, "Water")
   b.calculate()
   P_gen = b.PrimaryInlet.F * (b.PrimaryInlet.h - b.PrimaryOutlet.h)
   print(f"bouteille : {b.regime}, {b.F_commun_kg_s:.2f} kg/s de départ vers retour")
   print(f"            départ usages {b.T_depart_secondaire_degC:.1f} °C, "
         f"retour générateur {b.T_retour_primaire_degC:.1f} °C, {P_gen / 1000:.0f} kW")

   # 3. Vase à membrane
   vase = ExpansionTankDesign.Object()
   vase.Vs_m3, vase.t1_degC, vase.t2_degC = 1.2, 10.0, sol.T_depart_degC
   vase.P1_bar, vase.P2_bar = 2.5, 3.7                  # absolues : 1,5 et 2,7 bar au manomètre
   vase.calculate()
   print(f"vase      : {vase.Vt_m3 * 1000:.0f} L pour {vase.V_expansion_m3 * 1000:.1f} L d'expansion")

Sortie réelle :

.. code-block:: text

   plancher  : surface 25.7 °C, eau 31.5 / 26.5 °C, 2.11 kg/s, 40 kW utiles
   bouteille : excedent_primaire, 0.39 kg/s de départ vers retour
               départ usages 31.5 °C, retour générateur 27.3 °C, 44 kW
   vase      : 14 L pour 4.5 L d'expansion

Les 44 kW du générateur couvrent les 40 kW utiles et les 4 kW perdus vers le bas. La
pompe du générateur débite plus que le plancher : l'excédent repart vers le retour et
le réchauffe.

Eau chaude sanitaire du même immeuble :

.. code-block:: python

   from ThermodynamicCycles.Tank import DHWStorageDesign

   ecs = DHWStorageDesign.Object()
   ecs.n_personnes, ecs.profil = 60, "moyen"
   ecs.T_ecs_degC, ecs.T_ef_degC = 50.0, 10.0
   ecs.rendement, ecs.part_utile = 0.9, 0.7
   ecs.duree_pointe_min = 60
   ecs.calculate()
   print(f"retenu : {ecs.V_puise_L:.0f} L puisés, ballon {ecs.V_ballon_L:.0f} L, {ecs.P_W / 1000:.0f} kW")
   for duree, o in ecs.options.iterrows():
       print(f"pointe de {duree:4d} min : ballon {o.V_ballon_L:6.0f} L, {o.P_W / 1000:5.1f} kW")

Sortie réelle :

.. code-block:: text

   retenu : 1092 L puisés, ballon 1560 L, 56 kW
   pointe de    5 min : ballon    223 L,  96.8 kW
   pointe de   15 min : ballon    549 L,  79.4 kW
   pointe de   30 min : ballon    943 L,  68.2 kW
   pointe de   60 min : ballon   1560 L,  56.4 kW
   pointe de  120 min : ballon   2597 L,  47.0 kW
   pointe de  180 min : ballon   3566 L,  43.0 kW
   pointe de 1440 min : ballon  15857 L,  23.9 kW

Chaque ligne est une solution suffisante. Un gros ballon demande moins de puissance :
choisissez selon la place, la puissance disponible et le coût.

Ventilo-convecteur d'un bureau, en froid :

.. code-block:: python

   from AHU.FanCoil import FanCoilDesign

   v = FanCoilDesign.Object()
   v.mode = "froid"
   v.Q_sensible_W, v.Q_latent_W = 3000.0, 400.0         # charges du local, positives
   v.T_local_degC, v.T_soufflage_degC, v.HR_soufflage_pct = 26.0, 14.0, 95.0
   v.air_neuf_m3_h, v.T_ext_degC, v.HR_ext_pct = 60.0, 33.0, 40.0
   v.dp_ventilateur_Pa, v.rendement_ventilateur = 50.0, 0.30
   v.T_eau_liquide_degC = 14.0                          # condensats
   v.delta_T_eau_K = 5.0
   v.calculate()
   print(f"air {v.debit_air_m3_h:.0f} m3/h, batterie {v.Q_batterie_W:.0f} W, eau {v.F_eau_kg_s:.3f} kg/s")
   print(f"local à {v.HR_local_calculee_pct:.0f} % HR, condensats {v.debit_eau_liquide_kg_h:.2f} kg/h, "
         f"ventilateur {v.P_ventilateur_W:.0f} W")
   print(v.etats.round(2))

Sortie réelle :

.. code-block:: text

   air 757 m3/h, batterie 3679 W, eau 0.176 kg/s
   local à 48 % HR, condensats 0.73 kg/h, ventilateur 35 W
                      h_kJ_kg  w_g_kg
   air_neuf             65.52   12.61
   local                51.92   10.11
   melange              52.97   10.30
   apres_ventilateur    53.11   10.30
   soufflage            38.00    9.46

La batterie fournit plus que les 3 400 W du local : elle traite aussi l'air neuf et la
chaleur du ventilateur. ``etats`` donne l'enthalpie et l'humidité à chaque point.

Paramètres à personnaliser
--------------------------

``DHWStorageDesign``
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Attribut
     - Rôle
   * - ``n_personnes``
     - nombre d'occupants (100 par défaut).
   * - ``profil``
     - consommation ``"faible"``, ``"moyen"`` (par défaut) ou ``"eleve"``.
   * - ``duree_pointe_min``
     - durée de pointe : 5, 15, 30, 60 (par défaut), 120, 180 ou 1440 min.
   * - ``T_ecs_degC``, ``T_ef_degC``
     - eau produite et eau froide (50 et 4 °C par défaut).
   * - ``rendement``
     - rendement du producteur, 0,8 par défaut. ``P_W`` est la puissance **absorbée**.
   * - ``part_utile``
     - part du ballon réellement puisable, 0,7 par défaut. La source donne 0,60 à 0,80.

Résultats : ``V_puise_L``, ``P_W``, ``V_ballon_L`` et le tableau ``options``.

``ExpansionTankDesign``
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Attribut
     - Rôle
   * - ``type_vase``
     - ``"membrane"`` (par défaut), ``"ferme_air_eau"`` ou ``"ouvert"``.
   * - ``Vs_m3``
     - volume d'eau du réseau (m³).
   * - ``t1_degC``, ``t2_degC``
     - températures la plus basse et la plus haute (10 et 80 °C par défaut).
   * - ``P1_bar``, ``P2_bar``
     - pressions absolues au vase, à froid et au maximum (2,0 et 3,5 par défaut).
       Inutiles pour un vase ouvert.
   * - ``Pa_bar``
     - pression atmosphérique (1,01325 par défaut).
   * - ``materiau``
     - tuyauterie ``"acier"`` (par défaut) ou ``"cuivre"`` : sa dilatation est déduite.
   * - ``fluide``
     - ``"Water"`` par défaut, ou un mélange CoolProp comme ``"INCOMP::MEG-30%"``.
   * - ``v1_m3_kg``, ``v2_m3_kg``
     - volumes massiques à froid et à chaud, à donner ensemble. Vides : CoolProp.

Résultats : ``Vt_m3`` (vase), ``V_expansion_m3`` et ``taux_dilatation``.

``HydraulicSeparator``
~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Port
     - Rôle
   * - ``PrimaryInlet``
     - départ du générateur : ``fluid``, ``F`` (kg/s), ``P`` (Pa), ``h`` (J/kg).
   * - ``SecondaryInlet``
     - retour des usages, mêmes grandeurs, même fluide.
   * - ``SecondaryOutlet``
     - départ vers les usages (calculé).
   * - ``PrimaryOutlet``
     - retour au générateur (calculé).

Résultats : ``regime``, ``F_commun_kg_s``, ``T_depart_secondaire_degC`` et
``T_retour_primaire_degC``. ``regime`` vaut ``"excedent_primaire"``, ``"equilibre"`` ou
``"excedent_secondaire"``.

``RadiantFloorDesign``
~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Attribut
     - Rôle
   * - ``q_W_m2``, ``surface_m2``
     - flux utile vers la pièce (négatif en rafraîchissement) et surface active.
   * - ``ta_degC``, ``AUST_degC``
     - température de l'air (20 °C par défaut) et moyenne des autres parois (vide : égale
       à l'air).
   * - ``M_m``, ``Do_m``, ``Di_m``, ``kt_W_mK``
     - pas, diamètres extérieur et intérieur du tube (m), conductivité (0,38 par défaut :
       PEX).
   * - ``xp_m``, ``kp_W_mK``
     - profondeur de l'**axe** des tubes (m) et conductivité de la dalle.
   * - ``xc_m``, ``kc_W_mK``
     - épaisseur (m) et conductivité du revêtement. Aucun par défaut.
   * - ``qb_W_m2``
     - pertes arrière et de rive, du même signe que ``q_W_m2`` (0 par défaut).
   * - ``delta_T_eau_K``
     - écart départ/retour. Vide : 10 K en chauffage, 3 K en rafraîchissement.
   * - ``P_bar``
     - pression absolue de l'eau (2 par défaut).
   * - ``convection``
     - en rafraîchissement : ``"ashrae"`` (par défaut) ou ``"eq10"``.

Résultats principaux : ``tp_degC`` (surface), ``tw_degC`` (eau, moyenne),
``T_depart_degC``, ``T_retour_degC``, ``F_kg_s``, ``Q_utile_W``.

``FanCoilDesign``
~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Attribut
     - Rôle
   * - ``mode``
     - ``"froid"`` (par défaut) ou ``"chaud"``.
   * - ``Q_sensible_W``, ``Q_latent_W``
     - charge sensible, positive dans les deux modes, et apport latent (0 par défaut).
   * - ``T_local_degC``, ``HR_local_pct``
     - état du local. L'humidité est une consigne en chaud ; laissez-la vide en froid,
       c'est un résultat.
   * - ``T_soufflage_degC`` ou ``debit_air_sec_kg_s``
     - donnez l'un **ou** l'autre ; le second est calculé.
   * - ``HR_soufflage_pct``
     - humidité au soufflage en froid (100 % par défaut).
   * - ``air_neuf_m3_h``, ``T_ext_degC``, ``HR_ext_pct``
     - air neuf, mesuré à son état extérieur (0 par défaut).
   * - ``dp_ventilateur_Pa``, ``rendement_ventilateur``
     - pression totale (0 par défaut) et rendement du ventilateur.
   * - ``T_eau_liquide_degC``
     - obligatoire : température des condensats en froid, de l'eau d'humidification en
       chaud.
   * - ``delta_T_eau_K``
     - écart d'eau de la batterie. Vide : ``F_eau_kg_s`` n'est pas calculé.

Variante : bouteille mal équilibrée
-----------------------------------

Le débit du générateur change, les usages demandent toujours 2 kg/s.

.. code-block:: python

   from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI
   from ThermodynamicCycles.HydraulicSeparator import HydraulicSeparator

   # variante : générateur à 70 °C, retour des usages à 50 °C, débit primaire variable
   for F_primaire in (3.0, 2.0, 1.4, 0.0):
       b = HydraulicSeparator.Object()
       for port, debit, t in ((b.PrimaryInlet, F_primaire, 70.0), (b.SecondaryInlet, 2.0, 50.0)):
           port.fluid, port.F, port.P = "Water", debit, 2.0e5
           port.h = ThermoPropsSI("H", "P", 2.0e5, "T", t + 273.15, "Water")
       try:
           b.calculate()
           print(f"{F_primaire:.1f} kg/s : {b.regime:19s} départ usages {b.T_depart_secondaire_degC:.1f} °C, "
                 f"retour générateur {b.T_retour_primaire_degC:.1f} °C")
       except ValueError as e:
           print(f"{F_primaire:.1f} kg/s refusé :", e)

Sortie réelle :

.. code-block:: text

   3.0 kg/s : excedent_primaire   départ usages 70.0 °C, retour générateur 56.7 °C
   2.0 kg/s : equilibre           départ usages 70.0 °C, retour générateur 50.0 °C
   1.4 kg/s : excedent_secondaire départ usages 64.0 °C, retour générateur 50.0 °C
   0.0 kg/s refusé : bouteille de découplage : débit strictement positif attendu sur PrimaryInlet (reçu 0.0).

- **Trop de débit au primaire** : le retour au générateur se réchauffe. Une chaudière à
  condensation condense alors moins.
- **Trop peu** : le retour des usages se mélange au départ, qui passe sous la
  température produite. Augmentez le débit primaire avant de relever la consigne.

Variante : flux et revêtement du plancher
-----------------------------------------

.. code-block:: python

   from ThermodynamicCycles.RadiantPanel import RadiantFloorDesign

   # variante : flux plus élevé, puis parquet, puis pas de 30 cm
   def plancher(**modifs):
       p = RadiantFloorDesign.Object()
       p.q_W_m2, p.surface_m2 = 50.0, 800.0
       p.M_m, p.Do_m, p.Di_m, p.xp_m, p.kp_W_mK = 0.15, 0.020, 0.016, 0.05, 1.2
       p.xc_m, p.kc_W_mK, p.qb_W_m2, p.delta_T_eau_K = 0.01, 1.0, 5.0, 5.0
       for nom, valeur in modifs.items():
           setattr(p, nom, valeur)
       p.calculate()
       return p

   for nom, modifs in (("base, 50 W/m2", {}),
                       ("100 W/m2", dict(q_W_m2=100.0)),
                       ("parquet 15 mm", dict(xc_m=0.015, kc_W_mK=0.15)),
                       ("pas de 30 cm", dict(M_m=0.30))):
       p = plancher(**modifs)
       print(f"{nom:14s}: surface {p.tp_degC:.1f} °C, départ {p.T_depart_degC:.1f} °C, {p.F_kg_s:.2f} kg/s")

   froid = plancher(q_W_m2=-30.0, qb_W_m2=-3.0, ta_degC=26.0, delta_T_eau_K=3.0)
   print(f"froid 30 W/m2 : surface {froid.tp_degC:.1f} °C, départ {froid.T_depart_degC:.1f} °C")

   try:
       plancher(q_W_m2=-400.0, qb_W_m2=0.0)
   except ValueError as e:
       print("refusé :", e)

Sortie réelle :

.. code-block:: text

   base, 50 W/m2 : surface 25.7 °C, départ 31.5 °C, 2.11 kg/s
   100 W/m2      : surface 30.3 °C, départ 39.4 °C, 4.02 kg/s
   parquet 15 mm : surface 25.7 °C, départ 35.9 °C, 2.11 kg/s
   pas de 30 cm  : surface 25.7 °C, départ 33.7 °C, 2.11 kg/s
   froid 30 W/m2 : surface 21.4 °C, départ 17.9 °C
   refusé : plancher : départ d'eau à -74.7 °C, l'eau gèle ; réduire le flux, le pas ou la résistance.

La température de surface ne dépend que du flux et de l'ambiance. Le revêtement et le
pas ne changent que la température d'eau. Le modèle rend la température **moyenne** de
surface : comparez-la à la limite de confort de votre projet.

Variante : pressions du vase
----------------------------

.. code-block:: python

   from ThermodynamicCycles.Tank import ExpansionTankDesign

   # variante : réseau de 1,2 m3 à 80 °C ; pressions, type de vase et fluide
   def vase(**modifs):
       v = ExpansionTankDesign.Object()
       v.Vs_m3, v.t1_degC, v.t2_degC, v.P1_bar, v.P2_bar = 1.2, 10.0, 80.0, 2.5, 3.7
       for nom, valeur in modifs.items():
           setattr(v, nom, valeur)
       v.calculate()
       return v.Vt_m3 * 1000

   print(f"membrane, pressions absolues     : {vase():.0f} L")
   print(f"pressions du manomètre (erreur)  : {vase(P1_bar=1.5, P2_bar=2.7):.0f} L")
   print(f"interface air/eau                : {vase(type_vase='ferme_air_eau'):.0f} L")
   print(f"vase ouvert                      : {vase(type_vase='ouvert'):.0f} L")
   print(f"eau glycolée à 30 %              : {vase(fluide='INCOMP::MEG-30%'):.0f} L")
   try:
       vase(t2_degC=130.0)
   except ValueError as e:
       print("refusé :", e)

Sortie réelle :

.. code-block:: text

   membrane, pressions absolues     : 97 L
   pressions du manomètre (erreur)  : 71 L
   interface air/eau                : 239 L
   vase ouvert                      : 63 L
   eau glycolée à 30 %              : 129 L
   refusé : pression au vase 2.50 bar inférieure ou égale à la saturation à 130.0 °C (2.70 bar) : l'eau se vaporise.

Saisir les pressions lues au manomètre sous-dimensionne le vase de plus d'un quart,
sans message d'erreur. Ajoutez toujours la pression atmosphérique.

Variante : ECS par appareils sanitaires
---------------------------------------

Hors logement, ou si vous connaissez les appareils plutôt que les occupants, utilisez
la fonction ``demande_appareils`` :

.. code-block:: python

   from ThermodynamicCycles.Tank import DHWStorageDesign as ECS

   # variante : hôtel de 40 chambres, eau à 60 °C
   r = ECS.demande_appareils("hotel", {"lavabo_prive": 40, "baignoire": 10, "douche": 30, "evier_cuisine": 2})
   print({nom: round(valeur, 2) for nom, valeur in r.items()})

   # puissance absorbée pour produire ce débit en continu, de 10 à 60 °C
   P, _ = ECS.option_chauffage_stockage(r["demande_probable_L_h"], 60.0, 60.0, 10.0, 0.9, 0.7)
   print(f"puissance {P / 1000:.0f} kW")

   try:
       ECS.demande_appareils("bureaux", {"baignoire": 1})
   except ValueError as e:
       print("refusé :", e)

Sortie réelle :

.. code-block:: text

   {'demande_possible_L_h': 9812.0, 'demande_probable_L_h': 2453.0, 'debit_producteur_L_s': 0.68, 'stockage_L': 1962.4}
   puissance 158 kW
   refusé : la table 10 ne donne pas de valeur pour baignoire en bureaux.

- Bâtiments admis : ``"immeuble"``, ``"club"``, ``"gymnase"``, ``"hopital"``,
  ``"hotel"``, ``"usine"``, ``"bureaux"``, ``"residence"``, ``"ecole"``, ``"ymca"``.
- Appareils admis : ``"lavabo_prive"``, ``"lavabo_public"``, ``"baignoire"``,
  ``"pediluve"``, ``"evier_cuisine"``, ``"bac_a_laver"``, ``"evier_office"``,
  ``"douche"``, ``"evier_service"``.
- ``stockage_L`` applique le coefficient de stockage de la table, sans diviser par une
  part utile.

Variante : le même ventilo-convecteur en hiver
----------------------------------------------

Imposez le débit d'air trouvé en été : la température de soufflage devient le résultat.

.. code-block:: python

   from AHU.FanCoil import FanCoilDesign

   # variante : mode chaud, débit d'air imposé à la valeur de l'été
   v = FanCoilDesign.Object()
   v.mode, v.Q_sensible_W = "chaud", 2500.0
   v.T_local_degC, v.HR_local_pct = 20.0, 30.0          # l'humidité est ici une consigne
   v.debit_air_sec_kg_s = 0.244
   v.air_neuf_m3_h, v.T_ext_degC, v.HR_ext_pct = 60.0, -5.0, 90.0
   v.dp_ventilateur_Pa, v.rendement_ventilateur = 50.0, 0.30
   v.T_eau_liquide_degC, v.delta_T_eau_K = 14.0, 10.0
   v.calculate()
   print(f"soufflage {v.Ts_degC:.1f} °C, batterie {v.Q_batterie_W:.0f} W, eau {v.F_eau_kg_s:.3f} kg/s, "
         f"humidification {v.debit_eau_liquide_kg_h:.2f} kg/h")

   v.T_soufflage_degC = 35.0                            # débit ET température : refusé
   try:
       v.calculate()
   except ValueError as e:
       print("refusé :", e)

Sortie réelle :

.. code-block:: text

   soufflage 30.1 °C, batterie 3132 W, eau 0.075 kg/s, humidification 0.17 kg/h
   refusé : ventilo-convecteur : donner T_soufflage_degC OU debit_air_sec_kg_s, pas les deux.

Pièges
------

- **Pertes d'ECS non comptées.** Ajoutez à ``P_W`` les pertes du ballon et du bouclage.
- **Litres à 49 °C.** Les litres par personne sont donnés à 49 °C au point de puisage.
  Relever ``T_ecs_degC`` augmente la puissance mais ne réduit pas le volume : le
  résultat devient majorant.
- **Légionelles.** Ni la température de stockage ni celle du bouclage ne sont
  contrôlées.
- **Tables américaines.** La source ne dit rien de leur validité pour un usage
  français. Préférez un comptage quand vous en avez un.
- **Vase sans réserve d'eau.** La formule n'ajoute aucune marge et suppose un vase
  prégonflé à ``P1_bar``. Vérifiez à part le point haut du réseau et le NPSH des pompes.
- **Ébullition.** Le contrôle se fait au vase et pour l'eau pure seulement, pas pour un
  mélange glycolé.
- **Bouteille non dimensionnée.** Ni son diamètre ni sa hauteur ne sont calculés. Le
  mélange est supposé parfait et la perte de charge nulle.
- **Écart de 10 K par défaut au plancher.** À faible flux, le retour peut passer sous la
  température moyenne de surface. Imposez alors ``delta_T_eau_K`` à 5 K.
- **Condensation au plancher froid.** Rien ne la contrôle : comparez ``tp_degC`` et
  ``T_depart_degC`` au point de rosée.
- **Plancher et parois froides.** Si les autres parois sont bien plus froides que l'air,
  un faible flux est refusé : la surface serait plus froide que l'air.
- **Humidité du local en froid.** Lisez ``HR_local_calculee_pct``. Un apport latent trop
  fort, qui saturerait l'air du local, est refusé. Traitez alors l'humidité à part, par
  exemple avec un air neuf déshumidifié.
- **Humidification en chaud.** La classe suppose un humidificateur qui tient
  ``HR_local_pct``, et compte son eau dans la batterie. Sans humidificateur, baissez la
  consigne jusqu'à annuler ``debit_eau_liquide_kg_h``.
- **Batterie non dimensionnée.** ``FanCoilDesign`` donne la puissance, pas la surface
  d'échange.
- **Après un refus**, tous les résultats valent ``None`` : corrigez l'entrée et relancez
  ``calculate()``.

Validation
----------

Les tests sont dans ``test/Reference`` de la bibliothèque :
``test_ashrae_vase_expansion_ecs.py``, ``test_wang_2001_decouplage.py``,
``test_ashrae_2008_plancher_chauffant.py`` et
``test_vedavarz_2007_ventilo_convecteur.py``.

.. list-table::
   :header-rows: 1
   :widths: 56 22 22

   * - Grandeur
     - Calculé
     - Publié
   * - ASHRAE HVAC Applications 2007, ch. 49, ex. 1 p. 49.15 : 198 personnes, pointe de
       60 min, volume puisé
     - 3 604
     - 3 604 L
   * - Même cas : ballon et puissance
     - 5 148 ; 241
     - 5 149 L ; 240 kW
   * - Même exemple, pointe de 5 min : ballon et puissance
     - 735 ; 413
     - 736 L ; 409 kW
   * - Même chapitre, ex. 6 p. 49.17 et 49.19 : demande probable et stockage
     - 2 873 ; 3 591
     - 2 870 L/h ; 3 590 L
   * - ASHRAE HVAC Systems and Equipment 2008, ch. 12, ex. 1 p. 12.6 : vase air/eau et
       vase à membrane, volumes massiques de la source
     - 1,976 ; 1,174
     - 1,98 ; 1,17 m³
   * - Même exemple, volumes massiques de CoolProp
     - 1,957 ; 1,162
     - 1,98 ; 1,17 m³
   * - Wang 2001, ex. 7.1 et table 7.8 p. 7.42 : charge 30 %, un groupe, débit commun et
       retour
     - 180 ; 57,5
     - 180 gpm ; 57,5 °F
   * - Même table : charge 65 %, trois groupes
     - 670 ; 52,4
     - 670 gpm ; 52,4 °F
   * - Même table : charge 90 %, trois groupes
     - 250 ; 57,1
     - 250 gpm ; 57,1 °F
   * - ASHRAE 2008, ch. 6, ex. 1 p. 6.9-6.10 : surface du plancher, 130 W/m²
     - 32,5
     - 32 °C
   * - Même exemple, rafraîchissement à 50 W/m², ``convection = "eq10"``
     - 19,1
     - 19,5 °C
   * - Même cas, réglage par défaut
     - 17,2
     - 19,5 °C
   * - Vedavarz 2007, ex. 9 D p. 3-10 à 3-14, local A en froid : débit d'air
     - 2 799
     - 2 727 cfm
   * - Même cas : humidité du local et ventilateur
     - 50,6 ; 0,82
     - 50 % ; 0,80 kW
   * - Même cas : batterie froide
     - 87 562
     - 83 468 Btu/h
   * - Même local en chaud : soufflage et humidification
     - 91,4 ; 18,6
     - 91 °F ; 19,17 lb/h
   * - Même cas : batterie chaude (**non reproduite**)
     - 106
     - 124 MBH

**Plancher froid.** Le texte d'ASHRAE (p. 6.4) prescrit l'équation 9b, mais son exemple
lit la courbe de l'équation 10. Le réglage par défaut suit le texte. Il donne une
surface plus froide de 2,3 K que l'exemple, donc plus prudente face à la condensation.

Erreurs relevées dans les sources
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **ASHRAE 2007, ex. 6** : la ligne des lavabos imprime 46 L/h au lieu de 456
  (60 × 7,6). Le total publié de 9 576 L/h est juste.
- **Wang 2001, table 7.8, pleine charge** : 0 gpm et 60 °F publiés. Le bilan de
  l'exemple (3 × 350 − 1 000) donne 50 gpm et 59,05 °F. À 65 % et trois groupes, le
  texte p. 7.52 dit 51,4 °F, la table 52,4 °F ; le calcul donne 52,4 °F.
- **Vedavarz 2007, batterie froide** : facteur d'air arrondi, enthalpie de soufflage
  différente de sa propre table, puissance du ventilateur en kW convertie avec le
  facteur des chevaux. Le bilan des charges publiées donne 87,9 × 10³ Btu/h, proche du
  calcul.
- **Vedavarz 2007, batterie chaude** : l'enthalpie du local vaut 26,42 Btu/lb en hiver
  et 28,15 en été, au même état. L'eau d'humidification est ajoutée au lieu d'être
  retranchée. En rejouant ces deux erreurs, on retrouve la valeur publiée à 1 % près.

Ce qui n'est pas validé
~~~~~~~~~~~~~~~~~~~~~~~

- **Température d'eau du plancher.** L'exemple publie 50 °C sans donner ni la dalle ni
  le tube. Avec un tube PEX 20/16, le modèle rend 52,8 à 45,9 °C pour une dalle de 0,7 à
  1,8 W/(m·K) : l'ordre de grandeur est bon, ce n'est pas une validation. Le débit et les
  températures de départ et de retour en dépendent.
- **Vase ouvert** : aucun exemple publié pour cette formule.
- **Bouteille avec excédent secondaire** : seule la conservation de l'énergie est
  vérifiée.
- **Eau glycolée** dans le vase : aucun cas publié comparé.

Dans PyqtSimulator
------------------

Cinq nœuds reprennent ces classes :

- « Ballon ECS (dimensionnement) » ;
- « Vase d'expansion (dimensionnement) » ;
- « Bouteille de découplage » ;
- « Plancher chauffant (dimensionnement) » ;
- « Ventilo-convecteur (dimensionnement) ».

Deux exemples sont prêts à calculer dans *File > Exemples > Composants et utilités* :
*ECS et vase d'expansion (ASHRAE 2007 et 2008)* et *Bouteille de decouplage (Wang 2001
table 7.8)*. Le plancher et le ventilo-convecteur n'ont pas de scène : posez le nœud, il
est prérempli avec le cas publié. Pour le plancher, le tube et la dalle sont des
hypothèses.

Voir aussi
----------

- :doc:`ballon_stratifie` — comportement d'un ballon au cours du temps ;
- :doc:`melangeur_flash_stockage` — mélangeur et ballon mélangé ;
- :doc:`collecteur_distributeur` — départs et retours multiples ;
- :doc:`pompe` — pompes ;
- :doc:`../004-hydraulic/equilibrage_reseau` — équilibrage du réseau ;
- :doc:`../003-ahu_modules/batteries` — surface et échange des batteries ;
- :doc:`../003-batiment/buildingrc` — besoins de chauffage du bâtiment.
