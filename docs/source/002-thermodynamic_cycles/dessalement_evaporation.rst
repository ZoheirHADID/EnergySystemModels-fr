.. _dessalement_evaporation:

Dessalement et évaporation
==========================

Cette page documente les cinq modules de **concentration, dessalement et séchage**
d'EnergySystemModels, tous inspirés du chapitre 17 de R. Gicquel, *Energy Systems*
(*Evaporation, mechanical vapor compression, desalination and drying*). Les
propriétés de l'eau et de l'air humide sont fournies par **CoolProp**.

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Module
     - Principe
   * - ``MultiEffectEvaporator``
     - évapoconcentration multi-effet (séparateur de masse + bilan enthalpique)
   * - ``MVR``
     - recompression mécanique de vapeur (source chaude regénérée)
   * - ``ReverseOsmosis``
     - dessalement par osmose inverse (membrane, van't Hoff)
   * - ``MSF``
     - dessalement par détente flash multi-étage
   * - ``SprayDryer``
     - séchage par atomisation dans un courant d'air chaud

Tous les modèles suivent la convention du dépôt : une classe ``Object`` dont on
règle les attributs d'entrée, puis on appelle ``calculate()`` ; les résultats sont
lus sur les attributs de sortie et rassemblés dans un ``DataFrame`` ``df``. Les
ports (``FluidPort``) portent les débits ``F`` (kg/s) pour le chaînage entre
composants.

MultiEffectEvaporator
---------------------

Concentration d'un produit (soluté non volatil + solvant, généralement de l'eau)
par évaporation, éventuellement en plusieurs effets en série pour réutiliser la
vapeur produite et réduire la consommation de vapeur vive. Le composant est
fondamentalement un **séparateur de masse** doublé d'un **bilan enthalpique**.

Ports : ``Feed_Inlet`` (alimentation), ``Concentrate_Outlet`` (concentrat),
``Vapor_Outlet`` (vapeur de solvant évaporée).

**Bilan de matière (exact, sans modèle de produit)** — Eq 17.3 / 17.4 :

.. math::

   \dot m_{feed} &= \dot m_{conc} + \dot m_{vap}      \quad &(17.3)\\
   x_{in}\,\dot m_{feed} &= x_{out}\,\dot m_{conc}     \quad &(17.4)

soit dans le code :math:`\dot m_{conc} = x_{in}\,\dot m_{feed}/x_{out}` et
:math:`\dot m_{vap} = \dot m_{feed} - \dot m_{conc}`.

**Bilan d'enthalpie d'un effet** — Eq 17.5 : la chaleur :math:`Q` combine la
chaleur **sensible** (portée de l'alimentation à l'ébullition) et la chaleur
**latente** d'évaporation du solvant :

.. math::

   Q = \dot m_{feed}\,c_p\,(T_{boil} - T_{feed}) + \dot m_{vap}\,L_{v,evap}

**Élévation ébullioscopique** — le concentrat bout plus haut que le solvant pur.
Trois voies, par priorité décroissante :

1. forme linéaire empirique (Eq 17.2) si ``K_ebull`` fourni : :math:`\Delta T_{eb}=K\,x` ;
2. **loi de Raoult rigoureuse** si ``M_solute_kg_mol`` fourni — activité du solvant
   :math:`a_w = n_{solv}/(n_{solv}+n_{solute})` avec :math:`n_{solute}=i\,x/M`, puis
   inversion de la courbe de saturation :math:`P_{sat}(T_{boil}) = P/a_w` (valable
   à toute concentration) ;
3. sinon :math:`\Delta T_{eb}=0`.

La forme de van't Hoff diluée (Eq 17.1) :math:`\Delta T_{eb}=i\,x\,K_{eb}/\rho` est
aussi disponible via ``boiling_point_elevation(x, i=, K_eb=, rho=)``.

**Multi-effet et performance** — la vapeur produite dans un effet chauffe l'effet
suivant : l'économie (kg d'eau évaporée par kg de vapeur vive) est multipliée par le
nombre d'effets :math:`N` :

.. math::

   \text{economy}_N = N\cdot\text{economy}_1,\qquad
   OSC = \frac{\dot m_{steam}}{\dot m_{vap}} = \frac{1}{\text{economy}},\qquad
   ESC = OSC\cdot\frac{L_{v,eff}}{3.6}\;[\text{kWh/t}]

Si l'alimentation est un **port solution** (backend ``solution``, composition
alimentaire Choi-Okos), ``x_in``, ``mdot_feed`` et ``feed_cp_kJ_kgK`` en sont
dérivés, et le concentrat ressort lui-même comme solution (matière sèche concentrée
d'un facteur :math:`x_{out}/x_{in}`, eau à :math:`1-x_{out}`) pour chaînage vers un
sécheur ou cristalliseur.

.. list-table:: Paramètres (``__init__``)
   :header-rows: 1
   :widths: 26 16 58

   * - Paramètre
     - Défaut
     - Description
   * - ``mdot_feed``
     - ``None``
     - débit d'alimentation (kg/s)
   * - ``x_in``
     - ``None``
     - fraction massique de soluté à l'entrée (0–1)
   * - ``x_out``
     - ``None``
     - fraction massique visée dans le concentrat
   * - ``n_effects``
     - ``1``
     - nombre d'effets en série
   * - ``P_steam_bar``
     - ``1.08``
     - pression de la vapeur vive de chauffe
   * - ``P_evap_bar``
     - ``1.0``
     - pression côté évaporation (vapeur solvant)
   * - ``feed_cp_kJ_kgK``
     - ``3.8``
     - chaleur massique du produit (jus ~3,8)
   * - ``T_feed_in_degC``
     - ``23.2``
     - température d'alimentation
   * - ``Lv_eff_kJ_kg``
     - ``1990.0``
     - chaleur latente effective de la vapeur vive (pour l'ESC)
   * - ``K_ebull``
     - ``None``
     - coeff linéaire Eq 17.2 (°/unité de x) ; ``None`` → ignoré
   * - ``M_solute_kg_mol``
     - ``None``
     - masse molaire du soluté (kg/mol) → active Raoult
   * - ``i_vant_hoff``
     - ``1.0``
     - coefficient de dissociation (NaCl=2, sucre=1)

Sorties principales : ``mdot_concentrate``, ``mdot_vapor``, ``mdot_steam``,
``economy``, ``economy_single``, ``OSC``, ``ESC_kWh_per_t``, ``Q_single_kW``,
``dT_eb``, ``T_boil_degC``.

.. code-block:: python

    from ThermodynamicCycles.MultiEffectEvaporator import MultiEffectEvaporator

    evap = MultiEffectEvaporator.Object()
    evap.mdot_feed = 1.0          # kg/s d'alimentation
    evap.x_in = 0.12              # 12 % de matière sèche
    evap.x_out = 0.60             # concentrat à 60 %
    evap.n_effects = 3            # triple effet
    evap.calculate()

    print("Eau évaporée :", round(evap.mdot_vapor, 3), "kg/s")
    print("Vapeur vive  :", round(evap.mdot_steam, 3), "kg/s")
    print("Économie     :", round(evap.economy, 2))
    print("ESC          :", round(evap.ESC_kWh_per_t, 0), "kWh/t")

Sortie réelle :

.. code-block:: text

   Eau évaporée : 0.8 kg/s
   Vapeur vive  : 0.31 kg/s
   Économie     : 2.58
   ESC          : 214.0 kWh/t

.. figure:: ../images/002_evaporateur_multi_effets.svg
   :alt: Vapeur vive et ESC de l'exemple pour 1 à 6 effets
   :width: 100%
   :align: center

   Même cas (1 kg/s, 12 → 60 %) calculé par ``MultiEffectEvaporator`` pour 1 à 6 effets :
   0,93 kg/s de vapeur vive et 643 kWh/t en simple effet, 0,31 kg/s et 214 kWh/t en triple effet
   (``docs/generate_model_plots.py``).

Lecture : le modèle divise la vapeur vive **exactement** par le nombre d'effets
(économie = N × économie d'un effet). C'est une idéalisation : dans un vrai
multi-effet, chaque effet bout plus bas, l'élévation ébullioscopique et les pertes
réduisent le gain, et le coût de la surface d'échange croît avec N. Au-delà du
triple effet, le chiffre du modèle est un plafond, pas une prévision (voir la
limite de la validation ci-dessous).

.. _validation_evaporateur_simple_effet:

Validation chiffrée : évaporateur simple effet, Gicquel ch. 17
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Résultat.** En simple effet, ``MultiEffectEvaporator`` retrouve les deux
exemples du livre : jus d'orange à 0,2 % près sur la vapeur, eau de mer à 0,3 %
près sur la puissance et à 0,06 K sur l'ébullition.

**Source** (relue) : R. Gicquel, *Energy Systems*, 2ᵉ éd., CRC Press, 2021,
ch. 17, **p. 471-472** (jus d'orange) et **p. 478 avec la Fig. 17.2** (eau de
mer, états lus sur le synoptique).

.. code-block:: python

    from ThermodynamicCycles.MultiEffectEvaporator import MultiEffectEvaporator

    # Gicquel (2021), Energy Systems, ch. 17 p. 471-472 : jus d'orange concentré en simple effet,
    # 1,22 kg/s à 11,7 % de matière sèche porté à 16 %, vapeur saturée de chauffe à 1,08 bar.
    # Publié : 0,487 kg/s de vapeur vive, 0,328 kg/s d'eau évaporée, OSC 1,48, ESC 825 kWh/t.
    evap = MultiEffectEvaporator.Object()
    evap.mdot_feed = 1.22
    evap.x_in, evap.x_out = 0.117, 0.16
    evap.n_effects = 1
    evap.calculate()

    print(f"Eau évaporée : {evap.mdot_vapor:.3f} kg/s (publié 0,328)")
    print(f"Vapeur vive  : {evap.mdot_steam:.3f} kg/s (publié 0,487)")
    print(f"OSC          : {evap.OSC:.3f} (publié 1,48)")
    print(f"ESC          : {evap.ESC_kWh_per_t:.0f} kWh/t (publié 825)")

    # p. 478 et Fig. 17.2 : eau de mer à 35 g/l, 2 kg/s préchauffée à 70 °C, 1 kg/s d'eau douce,
    # vapeur de chauffe à 12 bar (2 782,75 -> 798 kJ/kg). Publié : 2 513 kW, ébullition à 101,1 °C,
    # OSC 1,27, ESC 705 kWh/t. Le cp de l'eau de mer (4,0) est une hypothèse : le livre ne le donne pas.
    mer = MultiEffectEvaporator.Object()
    mer.mdot_feed, mer.x_in, mer.x_out = 2.0, 0.035, 0.07
    mer.T_feed_in_degC, mer.feed_cp_kJ_kgK = 70, 4.0
    mer.P_steam_bar, mer.P_evap_bar = 12, 1.01
    mer.Lv_eff_kJ_kg = 2782.75 - 798            # condensation de la vapeur de chauffe
    mer.M_solute_kg_mol, mer.i_vant_hoff = 0.05844, 2   # NaCl, loi de Raoult
    mer.calculate()

    print(f"Ébullition   : {mer.T_boil_degC:.2f} °C (publié 101,1)")
    print(f"Puissance    : {mer.Q_single_kW:.0f} kW (publié 2 513)")
    print(f"OSC          : {mer.OSC:.3f} (publié 1,27)")
    print(f"ESC          : {mer.ESC_kWh_per_t:.0f} kWh/t (publié 705)")

Sortie réelle :

.. code-block:: text

    Eau évaporée : 0.328 kg/s (publié 0,328)
    Vapeur vive  : 0.486 kg/s (publié 0,487)
    OSC          : 1.482 (publié 1,48)
    ESC          : 819 kWh/t (publié 825)
    Ébullition   : 101.16 °C (publié 101,1)
    Puissance    : 2506 kW (publié 2 513)
    OSC          : 1.262 (publié 1,27)
    ESC          : 696 kWh/t (publié 705)

**Pourquoi les écarts.** Pour le jus, les défauts du code (alimentation à
23,2 °C, cp 3,8 kJ/(kg·K), chaleur latente 1 990 kJ/kg) ne figurent pas dans le
texte relu : ils viennent du modèle Thermoptim de l'auteur et l'ESC en hérite
(819 pour 825). Pour l'eau de mer, le cp de 4,0 est une hypothèse ; l'OSC et
l'ESC restent 0,6 et 1,3 % sous les valeurs publiées.

**Limite.** Avec le calcul par défaut, le multi-effet n'est pas validé : sur le
triple effet de la fig. 17.4, l'OSC sort 21 % sous la valeur publiée. Prenez
l':ref:`option effet par effet <mee_effect_by_effect>`.

.. _mee_effect_by_effect:

Option ``balance_model = 'effect_by_effect'`` : bilan effet par effet
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Prenez ``balance_model = "effect_by_effect"`` dès qu'il y a plus d'un effet et que vous connaissez la pression de
chacun. Le calcul par défaut pose économie = N × économie d'un effet : il ne voit ni la pression de chaque effet, ni la
détente du liquide d'un effet au suivant. L'option écrit les équations 17.3 à 17.5 pour chaque effet, alimentation à
co-courant :

.. math::

   L_{i-1} = V_i + L_i, \qquad x_i L_i = x_{in}\, \dot m_{feed}, \qquad
   L_{i-1} h_{L,i-1} + Q_i = V_i h_{V,i} + L_i h_{L,i}

.. math::

   Q_1 = \dot m_{steam} (h_{steam} - h_{cond}) (1 - p), \qquad
   Q_i = V_{i-1} (h_{V,i-1} - h_{cond,i-1}) (1 - p)

- ``L`` : liquide, ``V`` : vapeur produite, ``p`` : ``heat_loss_fraction`` ;
- ``effect_pressures_bar`` : pression de chaque effet, décroissante ; obligatoire au-delà d'un effet ;
- ``heat_loss_fraction`` : part de la chaleur de chauffe perdue par chaque effet (défaut 0) ;
- ``T_steam_degC`` : température de la vapeur vive, si elle est surchauffée ; ``condensate_subcooling_K`` :
  sous-refroidissement des condensats ;
- l'inconnue est le débit de vapeur vive, réglé pour que la sortie vaille ``x_out``.

Résultats ajoutés : ``effects`` (une ligne par effet), ``df_effects``, ``residual``, ``converged``.

.. code-block:: python

    from ThermodynamicCycles.MultiEffectEvaporator import MultiEffectEvaporator


    def triple_effet(**reglages):
        # Gicquel (2021), fig. 17.4 p. 473 : 1,22 kg/s de jus d'orange à 31,8 °C, 11,7 % -> 60 %,
        # vapeur vive à 1,08 bar et 102,1 °C
        ev = MultiEffectEvaporator.Object()
        ev.mdot_feed, ev.x_in, ev.x_out, ev.n_effects = 1.22, 0.117, 0.60, 3
        ev.P_steam_bar, ev.P_evap_bar = 1.08, 0.71
        ev.feed_cp_kJ_kgK, ev.T_feed_in_degC = 3.8, 31.8
        for nom, valeur in reglages.items():
            setattr(ev, nom, valeur)
        ev.calculate()
        return ev


    PAR_EFFET = dict(balance_model="effect_by_effect", effect_pressures_bar=[0.71, 0.471, 0.246],
                     T_steam_degC=102.1)
    cas_fig_17_4 = [("défaut (N x simple effet)", triple_effet()),
                    ("effet par effet, sans pertes", triple_effet(**PAR_EFFET)),
                    ("effet par effet, 3 % de pertes", triple_effet(heat_loss_fraction=0.03, **PAR_EFFET))]
    for nom, ev in cas_fig_17_4:
        print(f"{nom:31s}: vapeur vive {ev.mdot_steam:.4f} kg/s, OSC {ev.OSC:.3f}, ESC {ev.ESC_kWh_per_t:.1f} kWh/t")

    for i, effet in enumerate(ev.effects, 1):
        print(f"effet {i} : {effet['T_boil_degC']:.1f} °C, évaporé {effet['V_kg_s']:.4f} kg/s, "
              f"sortie à {100 * effet['x_out']:.1f} %, chauffe {effet['Q_heating_kW']:.0f} kW")
    print(f"Convergé : {ev.converged}, résidu inférieur à 1e-12 : {ev.residual < 1e-12}")

Sortie réelle :

.. code-block:: text

   défaut (N x simple effet)      : vapeur vive 0.3719 kg/s, OSC 0.379, ESC 209.3 kWh/t
   effet par effet, sans pertes   : vapeur vive 0.4421 kg/s, OSC 0.450, ESC 248.9 kWh/t
   effet par effet, 3 % de pertes : vapeur vive 0.4662 kg/s, OSC 0.475, ESC 262.4 kWh/t
   effet 1 : 90.3 °C, évaporé 0.3273 kg/s, sortie à 16.0 %, chauffe 1019 kW
   effet 2 : 79.8 °C, évaporé 0.3287 kg/s, sortie à 25.3 %, chauffe 724 kW
   effet 3 : 64.6 °C, évaporé 0.3260 kg/s, sortie à 60.0 %, chauffe 736 kW
   Convergé : True, résidu inférieur à 1e-12 : True

Le livre publie 0,467 kg/s de vapeur vive et un OSC de 0,48. Pourquoi le défaut est trop bas : il divise la vapeur vive
par le nombre d'effets, alors que la vapeur produite par un effet est moins abondante que celle qui le chauffe.

.. list-table:: Validation : Gicquel (2021), fig. 17.4 p. 473 et texte p. 472, triple effet à 0,71 / 0,471 / 0,246 bar
   :header-rows: 1
   :widths: 28 14 18 20 20

   * - Grandeur
     - Publié
     - Défaut (N × simple effet)
     - Effet par effet, sans pertes
     - Effet par effet, 3 % de pertes
   * - Vapeur vive
     - 0,467 kg/s
     - 0,3719
     - 0,4421 (−5,3 %)
     - 0,4662 (−0,2 %)
   * - OSC
     - 0,48 kg/kg
     - 0,379 (−21 %)
     - 0,450 (−6,2 %)
     - 0,475 (−1,1 %)
   * - ESC
     - 264 kWh/t
     - 209,3
     - 248,9 (−5,7 %)
     - 262,4 (−0,6 %)
   * - Évaporé, effet 1
     - 0,328 kg/s
     - —
     - 0,3173 (−3,3 %)
     - 0,3273 (−0,2 %)
   * - Évaporé, effet 2
     - 0,332 kg/s
     - —
     - 0,3287 (−1,0 %)
     - 0,3287 (−1,0 %)
   * - Évaporé, effet 3
     - 0,322 kg/s
     - —
     - 0,3360 (+4,3 %)
     - 0,3260 (+1,2 %)

**Écart connu, non corrigé.** Sans pertes, l'OSC reste 6,2 % sous la valeur publiée (5,3 % sur la vapeur vive). Les 3 %
de pertes par effet ne sont **pas** publiés : ils sont déduits du bilan des états lus sur la fig. 17.4 (30, 23 et 20 kW
retirés à la vapeur de chauffe de chaque effet). Avec eux, il reste la répartition entre effets (effet 3 : +1,2 %). Le
livre ne publie ni la chaleur massique du jus ni son modèle de produit : 3,8 kJ/(kg·K) ici, élévation ébullioscopique
non comptée.

En simple effet (11,7 → 16 %, 0,487 kg/s publiés), les deux modèles se rejoignent : 0,4860 et 0,4863 kg/s.

**Limites.** Pas de préchauffage de l'alimentation par les condensats ou la vapeur, pas d'alimentation à contre-courant
ou parallèle, pas de récupération de la détente des condensats, pas de perte de charge entre effets, pas de surface
d'échange : les pressions des effets sont des données. Chaleur de dilution négligée. Refus : pressions absentes, en
nombre différent de ``n_effects`` ou non décroissantes, ``balance_model`` inconnu, vapeur vive sous la saturation.

- **R. Gicquel**, *Energy Systems: A New Approach to Engineering Thermodynamics*, 2e éd., CRC Press, 2021, ch. 17,
  éq. 17.3 à 17.5, p. 471 ; texte p. 472 ; fig. 17.4, p. 473.
- Tests : ``test/ThermodynamicCycles/Evapoconcentration/test_evaporateur_multi_effets_bilan_par_effet.py``.

**Dans PyqtSimulator.** Nœud « Évaporateur multi-effet » (790). Choix « Bilan thermique » : « Économie × nombre
d'effets (historique) » (défaut) ou « Effet par effet (éq. 17.3 à 17.5) ». Trois champs ne servent qu'à ce second
choix : « Pressions des effets (bar), ex. 0.71, 0.471, 0.246 », « Pertes par effet (%), effet par effet » et
« Sous-refroid. condensats (K), effet par effet ». Les pertes se saisissent en pour cent dans le nœud, en fraction
dans la classe.

Le défaut reste le calcul historique : ``balance_model = "economy_times_n"``, inchangé au bit près ; ``residual``,
``converged`` et ``effects`` valent alors ``None``.

MVR (recompression mécanique de vapeur)
---------------------------------------

Alternative efficace à la pompe à chaleur quand la source froide est une vapeur : on
**recomprime** la vapeur de solvant produite par un évaporateur pour élever sa
température de saturation de quelques degrés (``dT_lift``), de sorte qu'elle serve
directement de source chaude à ce même évaporateur. On évite la vapeur vive et le
condenseur.

Ports : ``Inlet`` (vapeur saturée à l'aspiration) et ``Outlet`` (vapeur recomprimée) ;
les deux portent ``fluid``, ``P``, ``h`` et ``F`` après ``calculate()``.

**Modèle : un composite, comme ``Chiller``.** Le MVR n'écrit aucune équation de
thermodynamique : il **assemble deux composants existants**,

.. code-block:: text

    Compressor.Inlet  <-  vapeur saturée à P_evap
    Compressor.HP     =   H de la vapeur saturée à  Tsat(P_evap) + dT_lift
    Condenser.Inlet   <-  Compressor.Outlet      (Fluid_connect)
    Condenser.subcooling = 0                     (liquide saturé, cas usuel)

puis publie les grandeurs de procédé. La compression isentropique corrigée du
rendement, le rendement polytropique (``eta_poly``), la détection de compression
humide et le refus d'une consigne sous la rosée viennent donc du ``Compressor``,
sans être réécrits.

.. math::

   \dot W_{comp} = Q_{comp},\qquad h_{45} = h_3 - h_5,\qquad
   \text{ratio} = \frac{h_3 - h_2}{h_{45}}

où :math:`h_2` est l'enthalpie de la vapeur saturée à l'aspiration, :math:`h_3`
celle du refoulement et :math:`h_5` celle qui sort du condenseur. Pour une vapeur
d'aspiration saturée, :math:`h_{45} = h''(P_{dis}) - h'(P_{dis})` : la latente du
condenseur **est** la latente à la pression de refoulement. Le ratio vaut
**1,5 à 3 %** pour l'eau à quelques kelvins de relèvement (3 à 9 % selon Gicquel
quand le relèvement grandit).

Deux limites à connaître :

* **Les compresseurs de ce dépôt imposent une pression de refoulement**, pas un
  débit. Un MVR qui doit pulser un débit donné se résout donc par la boucle de
  vapeur complète (évaporateur → compresseur → condenseur → détente) ; imposer
  ``F`` à l'aspiration avec du liquide ne vaporise pas.
* ``dT_lift_degC`` est borné à **30 K** : au-delà, ce n'est plus une
  recompression (Gicquel, ch. 17) — utiliser ``Compressor`` seul.

.. list-table:: Paramètres (``__init__``)
   :header-rows: 1
   :widths: 26 16 58

   * - Paramètre
     - Défaut
     - Description
   * - ``mdot_vapor``
     - ``None``
     - débit de vapeur à recomprimer (kg/s) — facultatif si l'amont remplit ``Inlet``
   * - ``P_evap_bar``
     - ``1.0``
     - pression à l'aspiration (évaporateur)
   * - ``dT_lift_degC``
     - ``5.5``
     - élévation de température de saturation visée (≤ 30 K)
   * - ``eta_is``
     - ``0.75``
     - rendement isentropique du compresseur
   * - ``subcooling``
     - ``0.0``
     - sous-refroidissement du condenseur (K)
   * - ``eta_poly``
     - ``None``
     - rendement polytropique ; s'il est donné, il remplace ``eta_is``
   * - ``fluid``
     - ``'water'``
     - fluide recomprimé

Sorties principales : ``P_discharge_bar``, ``T_suction_degC``, ``dh_comp_kJ_kg``
(h23), ``Lv_discharge_kJ_kg`` (h45), ``W_comp_kW``, ``ratio_h23_h45``,
``W_specific_kWh_per_t``, et — apportées par le composite — ``Q_cond_kW``,
``T_condensation_degC``, ``Overheat_discharge_K``. Les sous-modèles restent
accessibles (``mvr.COMP``, ``mvr.COND``) pour lire leurs propres tableaux.

.. code-block:: python

    from ThermodynamicCycles.MVR import MVR

    mvr = MVR.Object()
    mvr.mdot_vapor = 0.5          # kg/s de vapeur d'eau à recomprimer
    mvr.P_evap_bar = 1.0
    mvr.dT_lift_degC = 5.5        # remonter la saturation de ~5,5 °C
    mvr.eta_is = 0.75
    mvr.calculate()

    print("Refoulement  :", round(mvr.P_discharge_bar, 3), "bar")
    print("Compression  :", round(mvr.W_comp_kW, 2), "kW")
    print("h23/h45      :", round(mvr.ratio_h23_h45 * 100, 1), "%")
    print("Latente h45  :", round(mvr.Lv_discharge_kJ_kg, 1), "kJ/kg")
    print("Chaleur cond.:", round(mvr.Q_cond_kW, 1), "kW")
    print("Port sortie  :", round(mvr.Outlet.P / 1e5, 3), "bar,",
          round(mvr.Outlet.T - 273.15, 2), "degC")

Sortie réelle :

.. code-block:: text

   Refoulement  : 1.213 bar
   Compression  : 22.36 kW
   h23/h45      : 2.0 %
   Latente h45  : 2279.0 kJ/kg
   Chaleur cond.: 1139.5 kW
   Port sortie  : 1.213 bar, 122.58 degC

.. figure:: ../images/002_mvr_releve.svg
   :alt: Électricité spécifique et surchauffe au refoulement du MVR selon le relèvement
   :width: 100%
   :align: center

   Même MVR (eau, 1 bar, ``eta_is`` 0,75) pour un relèvement de 2 à 30 K : 12,4 kWh/t à 5,5 K,
   45,9 kWh/t à 20 K, 69,5 kWh/t à 30 K ; surchauffe au refoulement 17,5 K à 5,5 K, 98,7 K à 30 K
   (``docs/generate_model_plots.py``).

Lecture : l'électricité croît à peu près linéairement avec le relèvement, d'où
l'intérêt de grandes surfaces d'échange (petit ``dT_lift``). À 5,5 K, 12,4 kWh
d'électricité remplacent les 643 kWh de vapeur d'un simple effet (figure de
l'évaporateur ci-dessus) : comparer en énergie primaire ou en euros, pas en kWh
bruts. La surchauffe au refoulement grimpe vite ; au-delà de quelques dizaines de
kelvins, une désurchauffe par injection d'eau est d'usage — elle n'est pas
modélisée ici.

Paramètres à personnaliser (MVR)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 22 26 52

   * - Grandeur
     - Valeur à saisir
     - Effet sur le résultat
   * - ``mdot_vapor``
     - débit de vapeur évaporée (kg/s) ; obligatoire
     - ``W_comp_kW`` lui est proportionnel ; ``W_specific_kWh_per_t`` n'en
       dépend pas.
   * - ``dT_lift_degC``
     - écart de saturation à franchir (> 0) : il doit couvrir l'écart de
       température de l'échangeur **et** l'élévation du point d'ébullition du
       produit concentré
     - Le premier facteur de coût : la consommation est presque
       proportionnelle au lift.
   * - ``P_evap_bar``
     - pression de l'évaporateur (vide pour un produit sensible à la chaleur)
     - Sous vide, le même lift coûte un peu plus cher par tonne.
   * - ``eta_is``
     - rendement isentropique du compresseur ou du ventilateur (0 à 1)
     - ``W_comp`` varie comme ``1 / eta_is``.
   * - ``fluid``
     - ``'water'`` par défaut
     - Nom CoolProp de la vapeur recomprimée.

Variante exécutée : ce que coûte chaque kelvin de lift
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Le « COP équivalent » ci-dessous est la chaleur de condensation rendue à
l'évaporateur divisée par le travail de compression, par kg de vapeur.

.. code-block:: python

    # variante : élévation de saturation et pression d'évaporation
    from ThermodynamicCycles.MVR import MVR

    def mvr(dT_lift_degC, P_evap_bar=1.0, eta_is=0.75):
        m = MVR.Object()
        m.mdot_vapor = 1.0                 # 1 kg/s = 3,6 t/h de vapeur
        m.P_evap_bar = P_evap_bar
        m.dT_lift_degC = dT_lift_degC
        m.eta_is = eta_is
        m.calculate()
        cop = m.Lv_discharge_kJ_kg / m.dh_comp_kJ_kg   # chaleur rendue / travail
        return m, cop

    for dT in [3, 5.5, 8, 12]:
        m, cop = mvr(dT)
        print(f"lift {dT:4.1f} K à 1 bar   : refoulement {m.P_discharge_bar:5.3f} bar, "
              f"{m.W_specific_kWh_per_t:5.1f} kWhe/t, COP équivalent {cop:5.1f}")
    for P in [0.3, 2.0]:
        m, cop = mvr(5.5, P_evap_bar=P)
        print(f"lift  5.5 K à {P:3.1f} bar : refoulement {m.P_discharge_bar:5.3f} bar, "
              f"{m.W_specific_kWh_per_t:5.1f} kWhe/t, COP équivalent {cop:5.1f}")

Sortie réelle :

.. code-block:: text

   lift  3.0 K à 1 bar   : refoulement 1.112 bar,   6.8 kWhe/t, COP équivalent  93.3
   lift  5.5 K à 1 bar   : refoulement 1.213 bar,  12.4 kWhe/t, COP équivalent  50.9
   lift  8.0 K à 1 bar   : refoulement 1.322 bar,  18.1 kWhe/t, COP équivalent  35.1
   lift 12.0 K à 1 bar   : refoulement 1.513 bar,  27.3 kWhe/t, COP équivalent  23.4
   lift  5.5 K à 0.3 bar : refoulement 0.379 bar,  14.0 kWhe/t, COP équivalent  46.7
   lift  5.5 K à 2.0 bar : refoulement 2.374 bar,  11.5 kWhe/t, COP équivalent  53.8

Lecture : quadrupler le lift (3 → 12 K) multiplie la consommation par quatre.
Ces COP sont ceux du **seul compresseur** : ils ignorent les pertes de
l'échangeur, les incondensables, la vapeur d'appoint et les pompes. Comparez
les kWhe/t à la vapeur vive qu'ils remplacent (environ 2 250 kJ/kg de chaleur
latente à 1 bar, soit 625 kWh par tonne évaporée en simple effet).

Cas limites refusés (MVR)
~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    from ThermodynamicCycles.MVR import MVR

    for reglage in [dict(dT_lift_degC=0), dict(eta_is=1.2), dict(mdot_vapor=None),
                    dict(mdot_vapor=-1.0), dict(dT_lift_degC=40.0),
                    dict(P_evap_bar=400.0)]:
        m = MVR.Object()
        m.mdot_vapor = 1.0
        for nom, valeur in reglage.items():
            setattr(m, nom, valeur)
        try:
            m.calculate()
        except ValueError as erreur:
            print(f"{str(reglage):24s} refusé : {erreur}")

Sortie réelle :

.. code-block:: text

   {'dT_lift_degC': 0}      refusé : MVR : dT_lift_degC doit etre > 0 (recu 0).
   {'eta_is': 1.2}          refusé : MVR : 0 < eta_is <= 1 (recu 1.2).
   {'mdot_vapor': None}     refusé : MVR : donner `mdot_vapor` (kg/s) ou un etat complet sur `Inlet` (fluid, P, h) ; aucun des deux n'est fourni.
   {'mdot_vapor': -1.0}     refusé : MVR : `mdot_vapor` doit etre > 0 (recu -1.0).
   {'dT_lift_degC': 40.0}   refusé : MVR : dT_lift_degC = 40.0 K depasse 30 K ; au-dela ce n'est plus une recompression (Gicquel ch.17 : quelques kelvins) -- utiliser `Compressor` seul.
   {'P_evap_bar': 400.0}    refusé : MVR : `P_evap_bar` = 400.0 n'a pas de vapeur saturee pour water (au-dela du point critique ?)

Pièges (MVR)
~~~~~~~~~~~~

* **Débit négatif** : refusé (`mdot_vapor` doit être > 0). La version
  précédente publiait une puissance de −44,73 kW sans rien dire.
* **Un débit imposé ne « vaporise » pas.** Les compresseurs du dépôt imposent une
  pression de refoulement ; donner un liquide à l'aspiration avec `F` ne rend que
  quelques watts. Le débit d'un MVR se règle par la boucle de vapeur complète
  (évaporateur → compresseur → condenseur → détente).
* **Pression hors domaine** : `P_evap_bar` au-delà du point critique n'a pas de
  vapeur saturée, le modèle refuse au lieu de laisser CoolProp échouer.
* **Lift trop grand** : au-delà de 30 K, ce n'est plus une recompression
  (Gicquel, ch. 17) — utiliser `Compressor` seul.
* **La latente dépend de la pression de refoulement** : 2 279 kJ/kg à 1 bar, et
  non 2 243 ; l'écart de 1,6 % vient de la surchauffe réelle du refoulement, que
  le condenseur évacue aussi.

* **Le sous-refroidissement d'un condenseur raccordé compte en plus** : les ports
  portent l'état complet (``F``, ``P``, ``h``), un condenseur se branche donc sur
  ``Outlet``. Mettez son ``subcooling`` à 0 pour retrouver ``Q_cond_kW`` (voir
  ci-dessous).
* **Le rapport h23/h45 annoncé par le docstring (3 à 9 % pour l'eau)** ne
  s'obtient qu'avec des lifts plus grands : 2,0 % à 5,5 K dans l'exemple,
  4,4 % (1 / 22,6) à 12 K. Ce n'est pas une erreur du calcul.

Raccorder un condenseur au refoulement :

.. code-block:: python

    from ThermodynamicCycles.MVR import MVR
    from ThermodynamicCycles.Condenser import Condenser
    from ThermodynamicCycles.Connect import Fluid_connect

    mvr = MVR.Object()
    mvr.mdot_vapor = 0.5                     # kg/s de vapeur aspirée
    mvr.calculate()

    condenseur = Condenser.Object()
    condenseur.subcooling = 0                # K : condensats à saturation
    Fluid_connect(condenseur.Inlet, mvr.Outlet)
    condenseur.calculate()
    print(f"refoulement {mvr.Outlet.P / 1e5:.3f} bar, {mvr.Outlet.h / 1e3:.1f} kJ/kg")
    print(f"chaleur rendue : MVR {mvr.Q_cond_kW:.1f} kW, condenseur {condenseur.Q_cond / 1e3:.1f} kW")

Sortie réelle :

.. code-block:: text

   refoulement 1.213 bar, 2719.7 kJ/kg
   chaleur rendue : MVR 1139.5 kW, condenseur 1139.5 kW

ReverseOsmosis (osmose inverse)
-------------------------------

Deux milieux du même couple solvant-soluté à concentrations différentes, séparés par
une membrane semi-perméable. En appliquant au milieu concentré une pression
supérieure à la **pression osmotique** :math:`\pi`, le solvant migre du concentré
vers le dilué : on recueille un **perméat** de très faible salinité. L'énergie
consommée est uniquement le **travail de compression** de la solution.

Ports : ``Feed_Inlet`` (eau salée), ``Permeate_Outlet`` (perméat),
``Brine_Outlet`` (saumure).

**Équations** — 17.6 à 17.9 :

.. math::

   \pi &= i\,X\,R\,T                 &\quad &(17.6)\ \text{loi de van't Hoff}\\
   J_e &= A\,(\Delta P - \Delta\pi)   &\quad &(17.7)\ \text{flux de solvant}\\
   A &= A_0\,\exp\!\Big[-\tfrac{E}{R}\big(\tfrac1T-\tfrac1{298}\big)\Big] &\quad &(17.8)\ \text{Arrhenius}\\
   J_s &= B\,\Delta X                 &\quad &(17.9)\ \text{flux de soluté}

où :math:`X` est la concentration molaire (mol/m³) déduite de la salinité (g/L) via
:math:`M_{NaCl}=58{,}44` g/mol, et :math:`i` le nombre d'ions par molécule dissociée
(2 pour NaCl). La pression osmotique est calculée par la fonction
``osmotic_pressure(salinity_g_L, T_degC, i, M_solute)``.

**Bilans et performance** :

.. math::

   \dot m_{perm} &= \dot m_{feed}\cdot recovery,\qquad
   \dot m_{brine} = \dot m_{feed} - \dot m_{perm}\\
   \text{rétention} &= \frac{X_{feed}-X_{perm}}{X_{feed}},\qquad
   \dot W_{comp} = \frac{\Delta P\cdot \dot V_{feed}}{\eta_{pump}},\quad
   \dot V_{feed}=\frac{\dot m_{feed}}{\rho}

La consommation spécifique ``W_specific_kWh_per_m3`` rapporte :math:`\dot W_{comp}`
au débit volumique de perméat. Le code **vérifie** que :math:`\Delta P > \pi_{feed}`
(sinon l'osmose n'est pas inversée), puis que l'écart de pression osmotique avec la
saumure reste sous :math:`\Delta P` (:ref:`osmose_conversion`). Les flux membranaires :math:`J_e` / :math:`J_s`
ne sont calculés que si les perméabilités ``A_perm`` / ``B_perm`` sont fournies.

.. list-table:: Paramètres (``__init__``)
   :header-rows: 1
   :widths: 28 16 56

   * - Paramètre
     - Défaut
     - Description
   * - ``mdot_permeate``
     - ``1.0``
     - eau douce produite (kg/s)
   * - ``mdot_feed``
     - ``None``
     - débit d'alimentation ; prioritaire avec ``recovery`` si défini
   * - ``recovery``
     - ``0.10``
     - taux de conversion (perméat / alimentation)
   * - ``salinity_feed_g_L``
     - ``35.0``
     - salinité de l'alimentation
   * - ``salinity_permeate_g_L``
     - ``0.5``
     - salinité du perméat
   * - ``T_degC``
     - ``25.0``
     - température
   * - ``i_vant_hoff``
     - ``2``
     - ions par molécule (NaCl → 2)
   * - ``osmotic_method``
     - ``'van_t_hoff'``
     - loi de la pression osmotique ; ``'applegate'`` et ``'tds_lineaire'`` sont plus proches des mesures sur
       l'eau de mer
   * - ``dP_bar``
     - ``65.0``
     - pression appliquée (doit dépasser :math:`\pi`)
   * - ``eta_pump``
     - ``1.0``
     - rendement de la pompe HP
   * - ``rho``
     - ``1025.0``
     - masse volumique de l'eau de mer (kg/m³)
   * - ``A_perm`` / ``B_perm``
     - ``None``
     - perméabilités eau / sel (flux optionnels)
   * - ``A0`` / ``E_arr``
     - ``None``
     - pré-exponentiel et énergie d'activation (Arrhenius)
   * - ``P_permeate_Pa``
     - ``None``
     - pression de l'eau douce en sortie (Pa) ; ``None`` = celle de l'alimentation

Sorties principales : ``pi_feed_bar``, ``pi_permeate_bar``, ``dpi_bar``,
``mdot_brine``, ``W_comp_kW``, ``W_specific_kWh_per_m3``, ``retention``,
``salinity_brine_g_L``, ``pi_brine_bar`` (saumure), ``Je_flux`` (m/s), ``Js_flux`` (kg/(m²·s)).

.. code-block:: python

    from ThermodynamicCycles.ReverseOsmosis import ReverseOsmosis

    ro = ReverseOsmosis.Object()
    ro.mdot_permeate = 1.0        # 1 kg/s d'eau douce
    ro.recovery = 0.40            # 40 % de conversion
    ro.salinity_feed_g_L = 35.0   # eau de mer
    ro.dP_bar = 65.0
    ro.calculate()

    print("Pi alimentation :", round(ro.pi_feed_bar, 1), "bar")
    print("Compression     :", round(ro.W_comp_kW, 1), "kW")
    print("Conso spécifique:", round(ro.W_specific_kWh_per_m3, 2), "kWh/m3")

Sortie réelle :

.. code-block:: text

   Pi alimentation : 29.7 bar
   Compression     : 15.9 kW
   Conso spécifique: 4.4 kWh/m3

.. _osmose_conversion:

Choisir le taux de conversion
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Plus on tire d'eau douce de la même eau de mer, moins on pompe par m³ produit. Mais la
saumure se concentre, et sa pression osmotique monte. Le modèle calcule la
saumure et refuse une conversion que la pompe ne peut pas tenir.

.. code-block:: python

    from ThermodynamicCycles.ReverseOsmosis import ReverseOsmosis

    def osmose(conversion, dP_bar=65.0, **options):
        """Eau de mer à 35 g/L, pour 1 kg/s d'eau douce (3,6 m3/h)."""
        ro = ReverseOsmosis.Object()
        ro.mdot_permeate, ro.recovery, ro.dP_bar, ro.eta_pump = 1.0, conversion, dP_bar, 0.85
        for nom, valeur in options.items():
            setattr(ro, nom, valeur)
        ro.calculate()
        return ro

    for conversion in (0.1, 0.3, 0.4, 0.5, 0.6):
        try:
            ro = osmose(conversion)
        except ValueError as refus:
            print(f"{100 * conversion:.0f} % refusé : {refus}")
            continue
        turbine_kW = 0.80 * ro.dP_bar * 1e5 * ro.mdot_brine / ro.rho / 1000      # détente du concentrat, rendement 80 %
        net = (ro.W_comp_kW - turbine_kW) / 3.6
        print(f"{100 * conversion:.0f} % : {ro.W_specific_kWh_per_m3:5.2f} kWh/m3, {net:4.2f} avec turbine ; "
              f"saumure {ro.salinity_brine_g_L:2.0f} g/L, {ro.pi_brine_bar:2.0f} bar")

Sortie réelle :

.. code-block:: text

    10 % : 20.72 kWh/m3, 8.04 avec turbine ; saumure 39 g/L, 33 bar
    30 % :  6.91 kWh/m3, 3.62 avec turbine ; saumure 50 g/L, 42 bar
    40 % :  5.18 kWh/m3, 3.07 avec turbine ; saumure 58 g/L, 49 bar
    50 % :  4.14 kWh/m3, 2.74 avec turbine ; saumure 70 g/L, 59 bar
    60 % refusé : ReverseOsmosis: dP (65.0 bar) ne depasse pas l'ecart de pression osmotique en sortie (73.17 bar) : a la conversion 0.6, la saumure atteint 86.8 g/L. Baisser recovery ou augmenter dP_bar.

* **À 60 %, l'installation ne peut pas fonctionner** : la saumure demande 73 bar d'écart, la pompe en
  donne 65. Avant la version 202612230630, le modèle rendait 3,45 kWh/m³ sans message.
* De 40 à 50 %, on gagne 1,0 kWh/m³ sans turbine, 0,3 avec. La turbine pèse plus que le
  taux de conversion.
* Le modèle ne calcule pas la turbine : le bloc l'ajoute, avec un rendement supposé de 80 %.

.. figure:: ../images/002_osmose_conversion.svg
   :alt: Consommation spécifique et pression osmotique de la saumure selon le taux de conversion
   :width: 100%
   :align: center

   Même montage, conversion de 10 à 60 % par pas de 5 % : à gauche l'électricité par m³ d'eau douce,
   sans et avec turbine ; à droite la pression osmotique de la saumure face aux 65 bar de la pompe
   (``docs/generate_model_plots.py``).

Lecture : la saumure atteint 64,0 bar à 54 % et 65,5 bar à 55 % de conversion ; à
65 bar, la limite physique est donc vers **54 %**, et il faut en garder une marge
(la pression doit dépasser celle de la saumure pour que la membrane produise encore
en bout de module). Au-delà de 40 %, la courbe avec turbine est presque plate : on
gagne peu à pousser la conversion.

Variante : surface de membrane et pressions de sortie
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

À la suite du bloc précédent :

.. code-block:: python

    # variante : surface de membrane, perméabilité de l'exemple de Seader
    PERMEABILITE = 1.1e-5 * 0.01 / 101325                                        # g/(cm2.s.atm) -> m/s/Pa
    for dP in (65.0, 80.0):
        ro = osmose(0.4, dP_bar=dP, A_perm=PERMEABILITE)
        pi_moyen = (ro.pi_feed_bar + ro.pi_brine_bar) / 2 - ro.pi_permeate_bar
        flux_moyen = PERMEABILITE * (dP - pi_moyen) * 1e5                        # m/s
        print(f"{dP:.0f} bar : {ro.W_specific_kWh_per_m3:.2f} kWh/m3 ; {0.001 / ro.Je_flux:.0f} m2 au flux d'entrée, "
              f"{0.001 / flux_moyen:.0f} m2 au flux moyen")

    ro = ReverseOsmosis.Object()
    ro.recovery, ro.Feed_Inlet.P, ro.P_permeate_Pa = 0.4, 2e5, 1.5e5             # Pa
    ro.calculate()
    for nom in ("Feed_Inlet", "Permeate_Outlet", "Brine_Outlet"):
        port = getattr(ro, nom)
        print(f"{nom:15s} {port.F:.2f} kg/s à {port.P / 1e5:.1f} bar")

Sortie réelle :

.. code-block:: text

    65 bar : 5.18 kWh/m3 ; 258 m2 au flux d'entrée, 355 m2 au flux moyen
    80 bar : 6.38 kWh/m3 ; 182 m2 au flux d'entrée, 225 m2 au flux moyen
    Feed_Inlet      2.50 kg/s à 2.0 bar
    Permeate_Outlet 1.00 kg/s à 1.5 bar
    Brine_Outlet    1.50 kg/s à 67.0 bar

* **Surface.** ``Je_flux`` est le flux à l'**entrée** de la membrane, là où il est le plus
  fort. S'en servir pour toute la surface donne 258 m² au lieu de 355. La moyenne entre
  entrée et saumure reste une approximation.
* **Pression.** Passer de 65 à 80 bar économise un tiers de la membrane et coûte
  1,2 kWh/m³.
* **Ports.** ``Permeate_Outlet`` et ``Brine_Outlet`` ne reçoivent une pression que si
  ``Feed_Inlet.P`` est saisie. ``P_permeate_Pa`` (Pa) fixe celle de l'eau douce ; sans elle,
  l'eau douce sort à la pression d'alimentation. Elle ne change ni le flux ni la puissance :
  ``dP_bar`` reste l'écart à travers la membrane.

Cas refusés :

.. code-block:: python

    for saisie in (dict(conversion=0.4, dP_bar=25.0), dict(conversion=1.0)):
        try:
            osmose(**saisie)
        except ValueError as e:
            print("refusé :", e)

Sortie réelle :

.. code-block:: text

    refusé : ReverseOsmosis: dP (25.0 bar) doit depasser pi (29.7 bar) pour inverser l'osmose
    refusé : ReverseOsmosis: 0 < recovery < 1

.. _validation_osmose_inverse:

Contrôle : l'exemple 14.11 de Seader
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    # Seader, Henley & Roper 2011, exemple 14.11 p. 533 : NaCl 1,8 % contre 0,05 %, 25 °C, 1 000 contre 50 psia
    ro = ReverseOsmosis.Object()
    ro.salinity_feed_g_L, ro.salinity_permeate_g_L = 0.313 * 58.44, 0.00855 * 58.44      # mol/L -> g/L
    ro.dP_bar = 64.6 * 1.01325                                                   # atm -> bar
    ro.A_perm, ro.B_perm = PERMEABILITE, 16e-6 * 0.01                            # m/s/Pa, m/s
    ro.calculate()
    sel = ro.Js_flux / 0.05844 / 1e4                                             # kg/(m2.s) -> mol/(cm2.s)
    print(f"pression osmotique : {ro.pi_feed_bar / 1.01325:.1f} atm (livre 14.2)")
    print(f"flux d'eau         : {ro.Je_flux * 100:.6f} cm/s (livre 0.000559)")
    print(f"flux de sel        : {1e9 * sel:.2f}e-9 mol/(cm2.s) (livre 4.86e-9)")
    print(f"eau à 35 g/L       : {ReverseOsmosis.osmotic_pressure(35.0) / 1e5:.1f} bar (Stoughton et Lietzke, cité p. 532 : {368 * 0.0689476:.1f})")

    # avec la loi du livre (éq. 14-92)
    ro.osmotic_method = "applegate"
    ro.calculate()
    print(f"loi applegate      : {ro.pi_feed_bar / 1.01325:.1f} atm, {ro.Je_flux * 100:.6f} cm/s")
    for loi in ReverseOsmosis.OSMOTIC_METHODS:
        print(f"35 g/L, {loi:12s} : {ReverseOsmosis.osmotic_pressure(35.0, method=loi) / 1e5:.1f} bar")

Sortie réelle :

.. code-block:: text

    pression osmotique : 15.3 atm (livre 14.2)
    flux d'eau         : 0.000547 cm/s (livre 0.000559)
    flux de sel        : 4.87e-9 mol/(cm2.s) (livre 4.86e-9)
    eau à 35 g/L       : 29.7 bar (Stoughton et Lietzke, cité p. 532 : 25.4)
    loi applegate      : 14.2 atm, 0.000558 cm/s
    35 g/L, van_t_hoff   : 29.7 bar
    35 g/L, applegate    : 27.6 bar
    35 g/L, tds_lineaire : 26.5 bar

.. admonition:: Validation : flux à travers une membrane, Seader 2011
   :class: validation

   **Source.** Seader, Henley et Roper, *Separation Process Principles*, 3ᵉ éd., 2011,
   exemple 14.11 p. 533 et texte p. 532.

   **Montage.** Eau salée à 1,8 % de NaCl contre 0,05 %, 25 °C, 64,6 atm d'écart.
   Perméabilités à l'eau et au sel données par le livre.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Attendu
        - Modèle, par défaut
        - Écart
      * - Pression osmotique, côté salé
        - 14,2 atm
        - 15,3 atm
        - +8 %
      * - Flux d'eau
        - 5,59·10⁻⁴ cm/s
        - 5,47·10⁻⁴ cm/s
        - −2,2 %
      * - Flux de sel
        - 4,86·10⁻⁹ mol/(cm²·s)
        - 4,87·10⁻⁹
        - +0,2 %
      * - Pression osmotique à 35 g/L
        - 25,4 bar
        - 29,7 bar
        - +17 %

   **Ce que disent les chiffres.** La loi de van't Hoff du modèle surestime la pression
   osmotique. Le livre emploie un coefficient plus faible de 7 % (1,12 au lieu de 1,21). Sur
   l'eau de mer, l'écart à la valeur de Stoughton et Lietzke atteint 4,3 bar.

   **Conclusion.** Les flux conviennent pour un avant-projet, du côté prudent. Avec
   ``osmotic_method = "applegate"``, l'exemple est retrouvé : 14,2 atm et 5,58·10⁻⁴ cm/s. Sur l'eau de mer,
   ``"tds_lineaire"`` (El-Dessouky et Ettouney 2002, p. 415) est la plus proche : 26,5 bar pour 25,4. La puissance, le concentrat et
   la concentration du sel contre la membrane ne sont pas contrôlés ici.

**Unités.** ``Js_flux`` est en kg/(m²·s). Avant la version 202612230630, sa valeur était mille fois trop
petite : retirez le facteur 1 000 de vos scripts. ``Je_flux`` est en m/s, soit des m³ d'eau par m² et par seconde.

MSF (dessalement flash multi-étage)
-----------------------------------

L'eau de mer est préchauffée par échange avec la vapeur distillée (contre-courant,
plusieurs chambres en série). Un apport de chaleur haute température porte la saumure
à la température de tête :math:`T_t` ; elle est ensuite **détendue par flash** dans
chaque étage à pression décroissante : elle se vaporise partiellement, la vapeur est
condensée et recueillie comme distillat en préchauffant l'alimentation, la saumure se
refroidit jusqu'à :math:`T_c`.

Ports : ``Seawater_Inlet``, ``Distillate_Outlet``, ``Brine_Outlet``.

**Flash adiabatique** — le distillat produit en refroidissant la saumure de
:math:`T_t` à :math:`T_c` (sensible → latent) fixe la saumure recirculée :

.. math::

   \dot m_{brine} = \frac{\dot m_{dist}\,L_v}{c_p\,(T_t - T_c)}

**Performance** — la vapeur distillée préchauffe l'alimentation, si bien que la
vapeur vive ne fournit que le réchauffage terminal non récupéré. Le **gain output
ratio** croît avec le nombre d'étages :

.. math::

   GOR = n_{stages}\cdot \varepsilon_{stage},\qquad
   \dot m_{steam} = \frac{\dot m_{dist}}{GOR},\qquad
   OSC = \frac{1}{GOR},\qquad ESC = OSC\cdot\frac{L_{v,eff}}{3.6}

.. list-table:: Paramètres (``__init__``)
   :header-rows: 1
   :widths: 28 16 56

   * - Paramètre
     - Défaut
     - Description
   * - ``mdot_distillate``
     - ``1.0``
     - eau douce visée (kg/s)
   * - ``n_stages``
     - ``3``
     - nombre d'étages flash
   * - ``T_top_degC``
     - ``90.0``
     - température de tête de saumure :math:`T_t`
   * - ``T_bottom_degC``
     - ``40.0``
     - température basse :math:`T_c`
   * - ``cp_brine_kJ_kgK``
     - ``4.0``
     - chaleur massique de la saumure
   * - ``stage_effectiveness``
     - ``0.617``
     - efficacité de récupération par étage (:math:`GOR=n\cdot\varepsilon`)
   * - ``P_flash_bar``
     - ``0.7``
     - pression de référence côté flash (pour :math:`L_v`)
   * - ``Lv_eff_kJ_kg``
     - ``2000.0``
     - chaleur latente effective de la vapeur vive

Sorties principales : ``mdot_brine_recycle``, ``mdot_steam``, ``GOR``, ``OSC``,
``ESC_kWh_per_t``, ``flash_per_stage``.

.. code-block:: python

    from ThermodynamicCycles.MSF import MSF

    msf = MSF.Object()
    msf.mdot_distillate = 1.0     # 1 kg/s d'eau douce
    msf.n_stages = 3
    msf.T_top_degC = 90.0
    msf.T_bottom_degC = 40.0
    msf.calculate()

    print("GOR             :", round(msf.GOR, 2))
    print("Vapeur vive     :", round(msf.mdot_steam, 3), "kg/s")
    print("Saumure recirc. :", round(msf.mdot_brine_recycle, 2), "kg/s")
    print("ESC             :", round(msf.ESC_kWh_per_t, 0), "kWh/t")

Sortie réelle :

.. code-block:: text

   GOR             : 1.85
   Vapeur vive     : 0.54 kg/s
   Saumure recirc. : 11.41 kg/s
   ESC             : 300.0 kWh/t

.. figure:: ../images/002_msf_etages_tete.svg
   :alt: Vapeur vive selon le nombre d'étages et saumure recirculée selon la température de tête
   :width: 100%
   :align: center

   Même MSF (1 kg/s d'eau douce, 90 → 40 °C) : à gauche la vapeur vive pour 1 à 24 étages
   (1,621 kg/s à 1 étage, 0,540 à 3, 0,068 à 24) ; à droite la saumure recirculée pour une tête de
   70 à 110 °C (19,02 kg/s à 70 °C, 11,41 à 90 °C, 8,15 à 110 °C) (``docs/generate_model_plots.py``).

Lecture : la saumure recirculée varie comme 1/(T_top − T_bottom) — monter la
température de tête réduit le pompage, mais elle est plafonnée par l'entartrage de la saumure (limite à prendre chez le
constructeur, le modèle ne la contrôle pas). À gauche, le modèle fait croître le GOR
**linéairement** avec le nombre d'étages (GOR = n × 0,617, soit 14,8 à 24 étages).
C'est une idéalisation : à plage de flash fixée (90 → 40 °C), chaque étage
dispose d'un écart de température de plus en plus petit et le gain réel
plafonne. Au-delà de quelques étages, lire le résultat comme un majorant.

SprayDryer (séchage par atomisation)
------------------------------------

Le produit liquide est atomisé en fines gouttelettes dans un courant d'air chaud ; les
gouttelettes sèchent, l'humidité absolue de l'air augmente et sa température chute. Le
produit sec (poudre) tombe au fond. Contrairement à l'évapoconcentration, le produit
final est **solide** (humidité < ~3 %). Propriétés d'air humide via ``HAPropsSI``.

Ports : ``Air_Inlet``, ``Product_Inlet``, ``Air_Outlet``, ``Powder_Outlet``.

Pour partir de courants existants, ``alimenter(air=..., produit=...)`` lit un ``AirPort`` (air chaud) et un ``FluidPort``
(produit ; la matière sèche vient de sa composition). ``air_sortant()`` rend l'air humide à relier en aval. Dans
PyqtSimulator, le nœud « Séchage par atomisation » a les mêmes raccords depuis la version 202612241800.

**Bilan de matière** — conservation du soluté :

.. math::

   \dot m_{powder} = \frac{x_{in}\,\dot m_{prod}}{x_{out}},\qquad
   \dot m_{evap} = \dot m_{prod} - \dot m_{powder},\qquad
   w_{out} = w_{in} + \frac{\dot m_{evap}}{\dot m_{air,sec}}

**Bilan d'énergie (humidification quasi adiabatique)** — l'enthalpie de l'air en
sortie par kg d'air sec, l'eau ajoutée entrant à l'état liquide à
:math:`T_{prod}` (moins d'éventuelles pertes ``loss_fraction``) :

.. math::

   h_{out} = \frac{\dot m_{air}\,h_{in} + \dot m_{evap}\,h_{w,liq} - Q_{loss}}{\dot m_{air}}

d'où :math:`T_{air,out}` et l'humidité relative par inversion de ``HAPropsSI``.
L'humidification se décompose en deux processus fictifs (chap. 12) :

.. math::

   \Delta H_t &= \dot m_{air}\,(h_{in}-h_{cool}) \quad(\text{refroidissement à }w\ \text{constant})\\
   \Delta H_w &= \dot m_{air}\,(h_{humid}-h_{cool}) \quad(\text{humidification isotherme})\\
   \Delta Q' &= \dot m_{air}\,(h_{out}-h_{in}),\qquad SHR = \frac{\Delta H_t}{\Delta Q'}

La consommation spécifique vaut :math:`\Delta H_w/\dot m_{evap}` (~2500–2700 kJ/kg) ;
en chauffage par combustion l'apport est estimé à :math:`2\,\Delta H_w`.

.. list-table:: Paramètres (``__init__``)
   :header-rows: 1
   :widths: 28 16 56

   * - Paramètre
     - Défaut
     - Description
   * - ``mdot_product_in``
     - ``None``
     - produit liquide en entrée (kg/s)
   * - ``x_in``
     - ``None``
     - fraction massique de matière sèche à l'entrée
   * - ``x_out``
     - ``None``
     - fraction massique de matière sèche en sortie (poudre)
   * - ``T_product_in_degC``
     - ``25.0``
     - température du produit en entrée
   * - ``mdot_dry_air``
     - ``None``
     - débit d'air **sec** (kg/s)
   * - ``w_in``
     - ``0.008``
     - humidité absolue de l'air d'entrée (kg eau / kg air sec)
   * - ``T_air_in_degC``
     - ``160.0``
     - température de l'air chaud
   * - ``P_bar``
     - ``1.01325``
     - pression
   * - ``loss_fraction``
     - ``0.0``
     - pertes thermiques (fraction de la chaleur d'évaporation)

Sorties principales : ``mdot_evaporated``, ``mdot_powder``, ``w_out``,
``T_air_out_degC``, ``RH_out_pct``, ``dHt_kW``, ``dHw_kW``, ``dQ_kW``, ``SHR``,
``specific_consumption_kJ_kg``, ``combustion_heat_kW``.

.. code-block:: python

    from ThermodynamicCycles.SprayDryer import SprayDryer

    dryer = SprayDryer.Object()
    dryer.mdot_product_in = 0.1211   # lait 121,1 g/s
    dryer.x_in = 0.3942              # 39,42 % de matière sèche
    dryer.x_out = 0.942              # poudre à 94,2 %
    dryer.T_product_in_degC = 25.0
    dryer.mdot_dry_air = 2.471       # air sec
    dryer.w_in = 0.008
    dryer.T_air_in_degC = 160.0
    dryer.calculate()

    print("Eau évaporée    :", round(dryer.mdot_evaporated * 1000, 1), "g/s")
    print("Air sortie      :", round(dryer.T_air_out_degC, 1), "°C, HR",
          round(dryer.RH_out_pct, 1), "%")
    print("Conso spécifique:", round(dryer.specific_consumption_kJ_kg, 0), "kJ/kg")

Sortie réelle :

.. code-block:: text

   Eau évaporée    : 70.4 g/s
   Air sortie      : 89.1 °C, HR 8.3 %
   Conso spécifique: 2667.0 kJ/kg

.. figure:: ../images/002_sechoir_debit_air.svg
   :alt: Température, humidité relative et consommation du sécheur selon le débit d'air sec
   :width: 100%
   :align: center

   Même sécheur (lait, 121,1 g/s, air à 160 °C), débit d'air sec de 1,45 à 4 kg/s : moins d'air
   donne un air de sortie plus froid et plus humide, et une consommation spécifique plus basse ;
   sous 1,443 kg/s, l'air sortirait sursaturé (``docs/generate_model_plots.py``).

Piège : le refus sous la saturation n'est pas un message du modèle, mais une
erreur de CoolProp, illisible pour l'exploitant.

.. code-block:: python

    # à la suite : moins d'air, l'air de sortie se rapproche de la saturation
    for air in (4.0, 2.471, 1.5, 1.2):
        sec = SprayDryer.Object()
        sec.mdot_product_in, sec.x_in, sec.x_out, sec.T_product_in_degC = 0.1211, 0.3942, 0.942, 25.0
        sec.mdot_dry_air, sec.w_in, sec.T_air_in_degC = air, 0.008, 160.0
        try:
            sec.calculate()
            print(f"{air:5.3f} kg/s : sortie {sec.T_air_out_degC:5.1f} °C, HR {sec.RH_out_pct:5.1f} %, {sec.specific_consumption_kJ_kg:.0f} kJ/kg")
        except ValueError as erreur:
            print(f"{air:5.3f} kg/s : refusé, {str(erreur)[:70]}")

Sortie réelle :

.. code-block:: text

   4.000 kg/s : sortie 115.4 °C, HR   2.3 %, 2717 kJ/kg
   2.471 kg/s : sortie  89.1 °C, HR   8.3 %, 2667 kJ/kg
   1.500 kg/s : sortie  46.6 °C, HR  78.4 %, 2585 kJ/kg
   1.200 kg/s : refusé, The output for key (7) with value (3.91576) is outside the range of va

Lecture : « key (7) … 3.91576 » veut dire que l'humidité relative calculée
vaudrait 392 % : il n'y a pas assez d'air pour emporter 70,4 g/s d'eau. Réduire
le débit d'air économise de l'énergie (2 585 kJ/kg à 1,5 kg/s contre 2 717 à
4 kg/s) mais rapproche l'air de la saturation : la poudre risque de reprendre
l'humidité. En dessous du seuil, augmenter le débit d'air ou sa température.
Défaut signalé (``BUGS_LIB.md``) : le modèle devrait refuser par un message nommé.

.. admonition:: Validation : Gicquel 2021, ch. 17 p. 471-472 et 478, relu
   :class: validation

   **Source** : Gicquel, *Energy Systems*, 2021. **Montage** : évaporateur simple
   effet, jus d'orange (1,22 kg/s, 11,7 → 16 %) et eau de mer (2 kg/s, 35 → 70 g/kg).

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - Vapeur vive
        - 0,487 kg/s
        - 0.486
        - −0,2 %
      * - Puissance
        - 2 513 kW
        - 2506
        - −0,3 %
      * - Ébullition
        - 101,1 °C
        - 101.16
        - +0,06 K

   **Conclusion.** Simple effet validé (détail :
   :ref:`validation_evaporateur_simple_effet`) ; flux d'osmose inverse contrôlés à part
   (:ref:`validation_osmose_inverse`) ; multi-effet, MVR et MSF non confrontés sur
   cette page.

