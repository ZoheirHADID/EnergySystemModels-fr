.. _aerorefrigerant:

Aéroréfrigérant
===============

.. figure:: ../images/schema_aerorefrigerant_geometrie.svg
   :alt: Aéroréfrigérant en tirage forcé : faisceau de tubes ailetés, boîtes de distribution, deux ventilateurs, air et eau de procédé, paramètres sous leur nom de code
   :align: center
   :width: 100%

   Une baie d'aéroréfrigérant, vue de face, de dessus et en coupe ; paramètres
   sous leur nom de code, températures de l'exemple exécuté ci-dessous.

À quoi ça sert
--------------

Un **aéroréfrigérant** (*air cooler*, *dry cooler*) refroidit un fluide de
procédé — eau d'un circuit fermé, hydrocarbure, huile — **par l'air ambiant**,
sans eau d'appoint ni panache : le fluide circule dans un **faisceau de tubes
ailetés**, et des **ventilateurs** soufflent l'air à travers le faisceau. C'est
l'alternative sèche à la tour de refroidissement : pas de consommation d'eau ni de
risque légionelle, mais une température de sortie limitée par la température
**sèche** de l'air (et non par la température humide).

Le modèle ``ThermodynamicCycles.HEX.AirCoolerDesignHEX`` est un **outil de
dimensionnement** : on lui donne le débit et la température du fluide à
refroidir, la température de sortie visée et la température d'air de
dimensionnement ; il rend

- la **puissance** à évacuer et la **température de sortie d'air** ;
- la **DTLM** et le **UA** requis ;
- le **nombre de baies** (modules normalisés de ``largeur_baie`` × ``L_tube``),
  la surface au sol, les surfaces d'échange nue et ailetée ;
- la **ventilation** : nombre et diamètre des ventilateurs, débit d'air,
  puissance électrique.

Il ne calcule **pas** de coefficient d'échange à partir de la géométrie : ``U``
est une valeur typique par famille de fluide (850 W/m².K pour l'eau, rapporté à
la surface de **tube nu**), et la vitesse frontale de l'air est tabulée selon le
nombre de rangs. La méthode entière — baie de référence, barèmes, nombres
:math:`R_1`, :math:`R_2`, :math:`R_3`, ventilation — est celle de R. Feidt,
*Réfrigérants atmosphériques — Aéroréfrigérants directs secs*, Techniques de
l'Ingénieur BE 8 940 (2010), §3.3 : ``U`` vient de son tableau 4 (milieu des
plages : eau 800/900, hydrocarbure léger 460/620, gasoil léger 340/460 W/m².K),
le nombre de rangs de son tableau 5 et la vitesse d'air de son tableau 6.
Source retrouvée le 28/09/2026 ; ces barèmes étaient jusque-là présentés comme
hérités du code sans source.

Ports et connexions
-------------------

.. figure:: ../images/schema_aerorefrigerant_connexions.svg
   :alt: Source d'eau et source d'air reliées par Fluid_connect aux ports Fluid_Inlet et Air_Inlet de AirCoolerDesignHEX, sorties vers deux Sink
   :align: center
   :width: 100%

   Deux lignes de fluide traversent le modèle : le procédé (``Fluid_Inlet`` →
   ``Fluid_Outlet``) et l'air (``Air_Inlet`` → ``Air_Outlet``).

Les quatre ports sont des ``FluidPort`` (voir :doc:`../ports_connexions`) :
l'air est ici un **fluide CoolProp** (``fluid = "air"``), pas un ``AirPort`` de
CTA. ``calculate()`` lit sur ``Fluid_Inlet`` la température, le ``cp``, le débit
et le nom du fluide, et sur ``Air_Inlet`` la température, le ``cp`` et la masse
volumique : ces grandeurs n'existent que si les ports ont été **alimentés par
une source** avec ``Fluid_connect``.

L'aéroréfrigérant n'a **pas de nœud** dans la palette ``PyqtSimulator`` : il se
calcule en Python seulement. Le schéma reprend, pour repère, les icônes des
nœuds « Source », « Sortie », « Échangeur DTLM » et « Effet de système
(ventilateur) ».

Méthode de calcul
-----------------

.. figure:: ../images/schema_aerorefrigerant_methode.svg
   :alt: Les huit étapes de calculate() : chaleur, U, géométrie, R1 R2 R3, DTLM et UA, nombre de baies, ventilation ; profil de températures en contre-courant
   :align: center
   :width: 100%

   Les huit étapes de ``calculate()`` avec les valeurs de l'exemple exécuté, et
   le profil de températures en contre-courant.

Le cœur thermique tient en trois nombres adimensionnels, calculés **pour une
baie** :

.. math::

   R_3 = \frac{T_{i,f} - T_{o,f}}{T_{i,f} - T_{i,air}}, \qquad
   R_1 = \frac{U\,S_{tn}}{V_{air}\,S_f\,\rho_{air}\,c_{p,air}}, \qquad
   R_2 = \frac{T_{o,air} - T_{i,air}}{T_{i,f} - T_{i,air}}

- :math:`R_3` est l'**efficacité côté fluide** : quelle part de l'écart
  disponible le fluide perd ; elle est fixée par le cahier des charges ;
- :math:`R_1` est le **NUT côté air** d'une baie : conductance du faisceau
  rapportée au débit capacitif de l'air qui le traverse ;
- :math:`R_2` est l'**échauffement réduit de l'air**, l'inconnue.

Pour un contre-courant, le bilan :math:`\dot C_{air}(T_{o,air} - T_{i,air}) =
U S_{tn}\,\mathrm{DTLM}` s'écrit

.. math::

   R_1 = \frac{\ln\!\big((1-R_2)/(1-R_3)\big)}{R_3/R_2 - 1}

que le modèle résout en :math:`R_2` par une recherche bornée dans
:math:`]0\,;1[` (``brentq`` — le second membre y croît de 0 à l'infini, la
racine est unique ; une absence de racine lève ``ValueError``), d'où :math:`T_{o,air} = T_{i,air} +
R_2\,(T_{i,f} - T_{i,air})`, puis la DTLM et :math:`UA = Q / \mathrm{DTLM}`. La
chaleur qu'**une** baie évacue, :math:`Q_{air} = V_{air} S_f \rho_{air}
c_{p,air} (T_{o,air} - T_{i,air})`, donne le nombre de baies
:math:`Q_{fluide} / Q_{air}`.

Deux conséquences utiles pour le dimensionnement :

- :math:`R_1` ne dépend **ni de** ``L_tube`` **ni de** ``largeur_baie`` (la
  surface de tube nu et la surface frontale leur sont toutes deux
  proportionnelles) : allonger les tubes ne change pas la température de sortie
  d'air, seulement la chaleur évacuée par baie, donc le nombre de baies ;
- :math:`R_1` dépend du **nombre de rangs** (plus de rangs = plus de surface
  pour la même face, et une vitesse d'air plus faible).

Exemple : refroidir 20 kg/s d'eau de 85 à 45 °C
------------------------------------------------

Circuit d'eau de refroidissement d'un procédé : 20 kg/s à 85 °C, à ramener à
45 °C, par un air de dimensionnement à 30 °C. Tubes de 6 m, géométrie de baie
par défaut (6 m de large, deux faisceaux, deux ventilateurs).

.. code-block:: python

   from ThermodynamicCycles.Source import Source
   from ThermodynamicCycles.Sink import Sink
   from ThermodynamicCycles.HEX.AirCoolerDesignHEX import AirCoolerDesignHEX
   from ThermodynamicCycles.Connect import Fluid_connect

   # 1. Fluide de procédé : eau, 20 kg/s, 85 °C, 3 bar
   eau = Source.Object()
   eau.fluid, eau.Ti_degC, eau.Pi_bar, eau.F = "water", 85, 3.0, 20.0
   eau.calculate()

   # 2. Air ambiant de dimensionnement : 30 °C (son débit F n'est pas lu)
   air = Source.Object()
   air.fluid, air.Ti_degC, air.Pi_bar, air.F = "air", 30, 1.01325, 100.0
   air.calculate()

   # 3. L'aéroréfrigérant
   aero = AirCoolerDesignHEX()
   Fluid_connect(aero.Fluid_Inlet, eau.Outlet)
   Fluid_connect(aero.Air_Inlet, air.Outlet)
   aero.To_fluid = 45            # °C, température de sortie visée (obligatoire)
   aero.L_tube = 6               # m, longueur des tubes
   aero.calculate()

   # 4. Puits en aval des deux lignes
   puits_eau, puits_air = Sink.Object(), Sink.Object()
   Fluid_connect(puits_eau.Inlet, aero.Fluid_Outlet)
   Fluid_connect(puits_air.Inlet, aero.Air_Outlet)
   puits_eau.calculate()
   puits_air.calculate()

   print(f"Chaleur à évacuer      : {aero.Qth_fluid / 1e3:.1f} kW")
   print(f"U (tube nu)            : {aero.U} W/m².K")
   print(f"Rangs / vitesse d'air  : {aero.nb_rangs} rangs, {aero.V_air} m/s")
   print(f"Tubes par rang / fx    : {aero.Ntr} / {aero.Ntf}")
   print(f"Une baie : Sf = {aero.Sf:.0f} m², Stn = {aero.Stn:.1f} m², ailetée = {aero.surface_ailetee:.0f} m²")
   print(f"R3 = {aero.R3:.3f}   R1 = {aero.R1:.3f}   R2 = {aero.R2:.3f}")
   print(f"Sortie d'air           : {puits_air.To_degC:.1f} °C")
   print(f"Sortie d'eau           : {puits_eau.To_degC:.1f} °C")
   print(f"DTLM                   : {aero.DTLM:.2f} K")
   print(f"UA requis              : {aero.UA / 1e3:.1f} kW/K")
   print(f"Chaleur par baie       : {aero.Qth_air / 1e3:.1f} kW")
   print(f"Baies                  : {aero.nb_baie:.3f} calculées -> {aero.nb_baie_design} retenue(s)")
   print(f"Surface au sol         : {aero.S_sol_design:.0f} m²")
   print(f"Ventilateurs           : {aero.nb_vent} x {aero.d_vent:.2f} m, {aero.F_vent_m3h:.0f} m³/h chacun")
   print(f"Débit d'air (sortie)   : {aero.Air_Outlet.F:.1f} kg/s")
   print(f"Puissance électrique   : {aero.P_elec / 1e3:.0f} kW")

Sortie réelle :

.. code-block:: text

   Chaleur à évacuer      : 3360.2 kW
   U (tube nu)            : 850 W/m².K
   Rangs / vitesse d'air  : 6 rangs, 2.75 m/s
   Tubes par rang / fx    : 47 / 282
   Une baie : Sf = 36 m², Stn = 270.0 m², ailetée = 5536 m²
   R3 = 0.727   R1 = 1.978   R2 = 0.630
   Sortie d'air           : 64.7 °C
   Sortie d'eau           : 45.0 °C
   DTLM                   : 17.52 K
   UA requis              : 191.8 kW/K
   Chaleur par baie       : 4027.2 kW
   Baies                  : 0.834 calculées -> 1 retenue(s)
   Surface au sol         : 36 m²
   Ventilateurs           : 2 x 3.03 m, 184320 m³/h chacun
   Débit d'air (sortie)   : 115.3 kg/s
   Puissance électrique   : 30 kW

Lecture :

- **3,36 MW** à évacuer : :math:`\dot m\,c_p\,\Delta T` avec le :math:`c_p` de
  l'eau lu sur le port.
- L'écart d'entrée :math:`T_{i,f} - T_{i,air}` vaut 55 K : le modèle retient
  **6 rangs**, donc une vitesse frontale de 2,75 m/s.
- :math:`R_1 = 1{,}98` : le faisceau réchauffe l'air de 30 à **64,7 °C**, à
  20 K de l'eau entrante ; les deux écarts d'extrémité (20,3 et 15,0 K) donnent
  une DTLM de **17,5 K**.
- Une baie évacue un peu plus de 4 MW : il en faut **0,83**, majoré à **une**
  baie de 6 m × 6 m, soit 20 % de marge sur la surface. Deux ventilateurs de
  3,03 m, **40 kW électriques** au total (puissance arrondie aux 5 kW
  supérieurs par ventilateur, débit ramené à ``TminAmb``).
- ``Air_Outlet`` porte le débit d'air **dimensionné** (masse volumique × vitesse
  × surface frontale × nombre de baies), pas celui de la source d'air.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 26 14 40 20

   * - Attribut
     - Défaut
     - Effet
     - Plage usuelle
   * - ``Fluid_Inlet`` (source)
     - —
     - fluide, débit, température d'entrée et :math:`c_p` du procédé
     - eau, glycol, huile
   * - ``Air_Inlet`` (source)
     - —
     - température d'air de **dimensionnement** (lue) ; le débit n'est pas lu
     - 25 à 40 °C (été)
   * - ``To_fluid``
     - ``None`` (**requis**)
     - température de sortie visée, en °C ; absente → ``ValueError`` ; doit
       rester entre ``Ti_air`` et ``Ti_fluid``
     - :math:`T_{i,air}` + 8 à 15 K
   * - ``U``
     - ``None`` → 850 / 540 / 400
     - coefficient global sur tube nu ; **à saisir** pour tout fluide autre que
       ``"water"``, ``"hydrocarbure leger"``, ``"Gasoil leger"``
     - 300 à 900 W/m².K
   * - ``L_tube`` / ``L_tube_max``
     - ``3`` / ``18``
     - longueur des tubes (m), plafonnée à ``L_tube_max`` : fixe la chaleur par
       baie, donc le nombre de baies
     - 6 à 12 m
   * - ``largeur_baie``
     - ``6``
     - largeur d'une baie (m) : nombre de tubes par rang
     - 3 à 6 m
   * - ``nb_rangs``
     - ``None`` → déduit
     - rangs de tubes. Laissé à ``None``, déduit de l'écart
       :math:`T_{i,f} - T_{i,air}` : ≤ 10 K → 3 ; ≤ 50 K → 4 ; ≤ 90 K → 6 ;
       ≤ 140 K → 7 ; au-delà, ``ValueError`` (Feidt, tableau 5 : « consulter
       le fabricant »). Il fixe la vitesse d'air : 4 → 3,55 ; 5 → 3,1 ;
       6 → 2,75 ; 7 → 2,5 m/s (tableau 6). Seuls 4 à 7 sont calculables
       (3 → ``ValueError``) ; une valeur posée est respectée
     - 4 à 7
   * - ``pas_triangulaire`` / ``diametre_ext_tube``
     - ``63.5`` / ``25.4``
     - pas des tubes et diamètre du tube nu (mm)
     - normalisés
   * - ``rapport_ailetage``
     - ``20.5``
     - surface ailetée / surface nue ; n'entre **que** dans la surface ailetée
       affichée, pas dans le calcul thermique
     - 15 à 25
   * - ``nb_faisceaux``
     - ``2``
     - faisceaux par baie : multiplie la surface de tube nu
     - 1 à 3
   * - ``nb_vent_baie``
     - ``2``
     - ventilateurs par baie
     - 2 à 3
   * - ``d_vent``
     - ``None`` → ``dmin_vent``
     - diamètre de ventilateur souhaité (m) ; relevé à ``dmin_vent`` s'il est
       absent ou plus petit (40 % de la surface frontale balayée)
     - 2 à 5 m
   * - ``Pression_statique_ventilateur``
     - ``150``
     - pression statique (Pa) ; aussi retranchée à la pression de ``Air_Outlet``
     - 100 à 250 Pa
   * - ``rendement_statique_ventilateur`` / ``rendement_transmission_ventilateur``
     - ``0.6`` / ``0.95``
     - rendements du ventilateur et de la transmission
     - 0,5 à 0,75 / 0,9 à 0,98
   * - ``TminAmb``
     - ``5``
     - température d'air minimale (°C) : dimensionne la puissance des moteurs
       de ventilateur (air plus dense l'hiver)
     - −10 à 10 °C
   * - ``airflow_reference_degC``
     - ``20``
     - température de référence du débit par ventilateur ; ``None`` : ancien
       calcul, à ``TminAmb``, voir :ref:`aerorefrigerant_ventilateurs`
     - 20 °C

Variante : un été à 33 °C
-------------------------

Même installation, dimensionnée pour un air à 33 °C au lieu de 30 °C.

.. code-block:: python

   # variante : air de dimensionnement à 33 °C, tout le reste identique
   air_ete = Source.Object()
   air_ete.fluid, air_ete.Ti_degC, air_ete.Pi_bar, air_ete.F = "air", 33, 1.01325, 100.0
   air_ete.calculate()

   aero_ete = AirCoolerDesignHEX()
   Fluid_connect(aero_ete.Fluid_Inlet, eau.Outlet)
   Fluid_connect(aero_ete.Air_Inlet, air_ete.Outlet)
   aero_ete.To_fluid, aero_ete.L_tube = 45, 6
   aero_ete.calculate()

   for nom, a in (("air 30 °C", aero), ("air 33 °C", aero_ete)):
       print(f"{nom} : {a.nb_rangs} rangs, R3 = {a.R3:.3f}, sortie d'air {a.To_air:.1f} °C, "
             f"DTLM {a.DTLM:.2f} K, UA {a.UA / 1e3:.1f} kW/K, "
             f"baies {a.nb_baie:.3f} -> {a.nb_baie_design}")

Sortie réelle :

.. code-block:: text

   air 30 °C : 6 rangs, R3 = 0.727, sortie d'air 64.7 °C, DTLM 17.52 K, UA 191.8 kW/K, baies 0.834 -> 1
   air 33 °C : 6 rangs, R3 = 0.769, sortie d'air 64.6 °C, DTLM 15.83 K, UA 212.3 kW/K, baies 0.925 -> 1

Trois degrés d'air en plus réduisent la DTLM de 10 % et augmentent d'autant le
UA requis : la baie unique passe de 20 % à **8 % de marge**. C'est la
température d'air de dimensionnement qui fait le prix d'un aéroréfrigérant :
elle se choisit sur les données météo du site (voir :doc:`../008-meteo/index`),
pas sur une moyenne.

.. _aerorefrigerant_ventilateurs:

Variante : choisir les ventilateurs
-----------------------------------

La vitesse d'air du barème est donnée à 20 °C (Feidt, éq. 23) : c'est le défaut de
``airflow_reference_degC``. Avant la version 202612230630, le modèle la ramenait à ``TminAmb`` et
comptait l'hiver deux fois, dans le débit puis dans la puissance. ``None`` rend cet ancien calcul.
À la suite de l'exemple :

.. code-block:: python

   def ventilation(T_hiver, reference, P_air_bar=1.01325, **options):
       """Aéroréfrigérant de l'exemple ; reference = 20 (défaut, Feidt) ou None (ancien calcul)."""
       ext = Source.Object()
       ext.fluid, ext.Ti_degC, ext.Pi_bar, ext.F = "air", 30, P_air_bar, 100.0
       ext.calculate()
       a = AirCoolerDesignHEX()
       Fluid_connect(a.Fluid_Inlet, eau.Outlet)
       Fluid_connect(a.Air_Inlet, ext.Outlet)
       a.To_fluid, a.L_tube, a.TminAmb, a.airflow_reference_degC = 45, 6, T_hiver, reference
       for nom, valeur in options.items():
           setattr(a, nom, valeur)
       a.calculate()
       a.P_ete_kW = a.P_elec_design_W / 1000      # tous les ventilateurs, avant l'arrondi aux 5 kW supérieurs
       return a

   for T_hiver in (5, -15):
       for reference in (None, 20):
           a = ventilation(T_hiver, reference)
           print(f"hiver {T_hiver:3d} °C, référence {str(reference):4s} : {a.F_vent_m3s:.1f} m³/s par ventilateur, "
                 f"moteurs {a.nb_vent} x {a.P_vent / 1000:.0f} kW, absorbé à 30 °C {a.P_ete_kW:.1f} kW")

Sortie réelle :

.. code-block:: text

   hiver   5 °C, référence None : 53.9 m³/s par ventilateur, moteurs 2 x 20 kW, absorbé à 30 °C 28.4 kW
   hiver   5 °C, référence 20   : 51.2 m³/s par ventilateur, moteurs 2 x 15 kW, absorbé à 30 °C 26.9 kW
   hiver -15 °C, référence None : 58.1 m³/s par ventilateur, moteurs 2 x 20 kW, absorbé à 30 °C 30.6 kW
   hiver -15 °C, référence 20   : 51.2 m³/s par ventilateur, moteurs 2 x 20 kW, absorbé à 30 °C 26.9 kW

* Avec la référence à 20 °C, le débit ne dépend plus de l'hiver. Seul le moteur en dépend.
* Pour un hiver à 5 °C, l'ancien calcul faisait passer les moteurs de 15 à 20 kW.
* ``P_elec`` est la puissance des **moteurs à installer** : calculée par temps froid, puis
  arrondie aux 5 kW supérieurs. Ce n'est pas une consommation. Pour un bilan annuel, partez
  de ``P_elec_design_W`` (26,9 kW ici), à diviser encore par le rendement du moteur.

**En altitude**, l'air est moins dense. Saisissez la pression réelle dans la source d'air :

.. code-block:: python

   for nom, P_bar in (("niveau de la mer", 1.013), ("1 500 m d'altitude", 0.845)):
       a = ventilation(5, 20, P_bar)
       print(f"{nom} : air à {a.rho_air:.3f} kg/m³, sortie d'air {a.To_air:.1f} °C, baies {a.nb_baie:.3f} -> {a.nb_baie_design}")

Sortie réelle :

.. code-block:: text

   niveau de la mer : air à 1.164 kg/m³, sortie d'air 64.7 °C, baies 0.835 -> 1
   1 500 m d'altitude : air à 0.971 kg/m³, sortie d'air 68.0 °C, baies 0.914 -> 1

La marge de la baie passe de 20 à 9 %. N'imposez pas ``rho_air_override`` dans ce cas : la
pression saisie n'aurait plus d'effet sur la masse volumique.

Pièges
------

**1. Le nombre de baies est majoré, et il en faut au moins une.**
``nb_baie_design = max(1, ceil(nb_baie))`` : une baie commencée est une baie
entière. Avec des tubes de 12 m, une seule baie suffit largement ; avec des tubes
de 3 m, il en faut deux :

.. code-block:: python

   for L in (12, 3):
       essai = AirCoolerDesignHEX()
       Fluid_connect(essai.Fluid_Inlet, eau.Outlet)
       Fluid_connect(essai.Air_Inlet, air.Outlet)
       essai.To_fluid, essai.L_tube = 45, L
       essai.calculate()
       print(f"L_tube = {L:2d} m : baies {essai.nb_baie:.3f} -> {essai.nb_baie_design}, "
             f"{essai.nb_vent} ventilateurs de {essai.d_vent:.2f} m, {essai.P_elec / 1e3:.0f} kW")

Sortie réelle :

.. code-block:: text

   L_tube = 12 m : baies 0.417 -> 1, 2 ventilateurs de 4.28 m, 60 kW
   L_tube =  3 m : baies 1.669 -> 2, 4 ventilateurs de 2.14 m, 40 kW

La marge de surface qui résulte de la majoration (ici 140 % à 12 m, 20 % à 3 m)
n'est pas redistribuée : le modèle ne recalcule pas la température de sortie
d'eau obtenue avec la surface installée.

**2. Le nombre de rangs change par paliers, et les paliers sont nets.** La règle
(≤ 10 / 50 / 90 / 140 K) est appliquée à l'écart **lu sur les ports**, dont la
température est recalculée par CoolProp : l'écart porte un bruit de
l'ordre de 10⁻¹¹ K. Le modèle l'arrondit au micro-kelvin avant d'appliquer la
règle. Eau à 80 °C et air à 30 °C (50 K « pile ») :

.. code-block:: python

   eau_80 = Source.Object()
   eau_80.fluid, eau_80.Ti_degC, eau_80.Pi_bar, eau_80.F = "water", 80, 3.0, 20.0
   eau_80.calculate()
   borne = AirCoolerDesignHEX()
   Fluid_connect(borne.Fluid_Inlet, eau_80.Outlet)
   Fluid_connect(borne.Air_Inlet, air.Outlet)
   borne.To_fluid, borne.L_tube = 45, 6
   borne.calculate()
   print(f"écart lu = {borne.Ti_fluid - borne.Ti_air!r} K -> {borne.nb_rangs} rangs")

Sortie réelle :

.. code-block:: text

   écart lu = 50.00000000002251 K -> 4 rangs

À 50 K, la règle donne 4 rangs, bruit d'aller-retour compris (jusqu'au
28/09/2026, ce bruit faisait basculer le cas sur 6 rangs). Le palier reste une
marche : à 50,001 K, c'est 6 rangs. Aux bornes exactes, la source imprime
« < 50 K » sans trancher l'égalité ; le modèle retient la classe inférieure.
Près d'une borne, **imposez** ``nb_rangs`` (4 à 7) si vous voulez comparer les
deux choix. Les barèmes sont des valeurs **conseillées** pour une présélection :
remplacez ``U`` par la donnée du constructeur dès que vous l'avez.

**3. Au-dessus de 100 °C, la pression de la source compte.** Le port lit
température et :math:`c_p` à la pression de la source : une eau à 165 °C
déclarée à 1 atm serait de la **vapeur**, avec un :math:`c_p` 2,2 fois trop
faible. Donnez à la source une pression qui maintient l'eau liquide (7 bar
au moins à 165 °C).

**4. Autres limites.** ``To_air`` est arrondi au dixième avant la DTLM ;
``Pression_statique_ventilateur`` est **retranchée** à la pression de
``Air_Outlet`` ; ``df`` contient un horodatage et des libellés techniques
(``self.To_air``…), à lire plutôt par attribut ; le modèle suppose un
contre-courant pur, alors qu'un aéroréfrigérant réel est à courants croisés
multi-passes (DTLM à corriger d'un facteur :math:`F \le 1`).

**Dans l'interface** : nœud « Aéroréfrigérant (dimensionnement) », avec la même référence du
débit d'air en liste de choix. Scène prête :
:ref:`Aerorefrigerant (Feidt 2010 BE 8940) <scene_aerorefrigerant_feidt_2010_be_8940>`.

Renvois
-------

- :doc:`echangeurs` — les autres échangeurs du paquet ``HEX`` (NUT-ε, DTLM
  inverse, pincement) ; l'échangeur DTLM de la palette pour un calcul à deux
  fluides quelconques.
- :doc:`ejecteur_tour_refroidissement` — la tour de refroidissement, alternative
  humide : sortie limitée par la température humide, consommation d'eau.
- :doc:`../ports_connexions` — ``FluidPort``, ``Fluid_connect`` et la pression
  des ports.
- :doc:`../005-aeraulic/index` — pertes de charge côté air.

.. _aerorefrigerant_validation:

Validation : l'exemple d'application numérique de Feidt
-------------------------------------------------------

**L'article qui a servi à écrire ce module.** R. Feidt, *Réfrigérants
atmosphériques — Aéroréfrigérants directs secs*, **Techniques de l'Ingénieur,
BE 8 940 v1 (2010)**, § 3.3 « Principe de dimensionnement thermique d'un
aéroréfrigérant à contre-courant global », pp. BE 8 940-14 à -17 (PDF p. 15 à 18,
clé de registre ``feidt_2010_be8940``). **Toute la méthode du module en vient** :
géométrie de la baie de référence (tableau 3), U par famille de fluide
(tableau 4), nombre de rangs (tableau 5), vitesse d'air (tableau 6), et les
équations 8 à 26.

**L'exemple à rejouer** est son § 3.3.10 « Exemple d'application numérique »
(pp. BE 8 940-16/-17), un réfrigérant d'**hydrocarbure léger**. C'est le seul cas
chiffré de bout en bout de l'article — et il n'était **pas rejoué** jusqu'ici.

Conditions publiées (tableau 7)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Tableau 7 de l'article
   :header-rows: 1
   :widths: 34 22 22 22

   * - Caractéristique
     - Fluide de procédé
     - Air
     - Origine
   * - Débit
     - **180 kg/s**
     - calculé
     - —
   * - Température d'entrée
     - **T₁ = 165 °C**
     - **t₁ = 25 °C**
     - —
   * - Température de sortie
     - **T₂ = 95 °C**
     - t₂ = **?**
     - à calculer
   * - Capacité massique
     - **2 302 J/(kg·K)**
     - **1 000 J/(kg·K)**
     - à 20 °C
   * - Masse volumique
     - —
     - **1,201 kg/m³**
     - à 20 °C, 1 atm

Et les choix de conception (§ 3.3.10) : **U = 540 W/(m²·K)** (tableau 4,
hydrocarbure léger), **5 rangs** (le tableau 5 en autoriserait 7), tubes de
**10 m** — longueur maximale imposée par le projet —, diamètre extérieur
**25,4 mm**, pas triangulaire **63,50 mm**, **baie en tirage forcé à deux
faisceaux**.

Le calcul, et les valeurs publiées
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from ThermodynamicCycles.HEX.AirCoolerDesignHEX import Object as AC
   from ThermodynamicCycles.Source import Source
   from ThermodynamicCycles.Connect import Fluid_connect

   # fluide de procede : 180 kg/s, 165 -> 95 degC
   proc = Source.Object()
   proc.fluid, proc.Ti_degC, proc.Pi_bar, proc.F = "water", 165.0, 7.0, 180.0
   proc.calculate()

   air = Source.Object()
   air.fluid, air.Ti_degC, air.Pi_bar, air.F = "air", 25.0, 1.01325, 113.6
   air.calculate()

   ac = AC()
   Fluid_connect(ac.Fluid_Inlet, proc.Outlet)
   Fluid_connect(ac.Air_Inlet, air.Outlet)
   ac.To_fluid, ac.L_tube = 95.0, 10.0
   ac.U = 540.0                  # tableau 4, hydrocarbure leger
   ac.nb_rangs = 5               # § 3.3.10
   ac.rho_air_override = 1.201   # tableau 7
   ac.Cp_air_override = 1000.0   # tableau 7
   ac.Cp_fluid_override = 2302.0 # tableau 7
   ac.calculate()

   print(f"t2 = {ac.To_air:.1f} C, R2 = {ac.R2:.4f}, q = {ac.Qth_air:.0f} W")
   print(f"{ac.nb_baie_design} baies, {ac.S_sol_design:.0f} m2, "
         f"{ac.nb_vent} ventilateurs de {ac.d_vent:.2f} m, {ac.P_elec/1000:.0f} kW")

Sortie réelle :

.. code-block:: text

   t2 = 90.5 C, R2 = 0.4678, q = 14631783 W
   2 baies, 120 m2, 4 ventilateurs de 3.91 m, 120 kW

Débit d'air et puissance d'un ventilateur, avant arrondi :

.. code-block:: python

   # données de Feidt : 180 kg/s d'hydrocarbure, 165 -> 95 °C, air à 25 °C, hiver à 5 °C
   print(f"débit par ventilateur : {ac.F_vent_m3s:.1f} m³/s, moteurs de {ac.P_vent / 1000:.0f} kW")
   print(f"puissance à 25 °C : {ac.P_vent_design_W:.0f} W (publié 24 895), à 5 °C : {ac.P_vent_winter_W:.0f} W (publié 26 685)")

Sortie réelle :

.. code-block:: text

   débit par ventilateur : 94.6 m³/s, moteurs de 30 kW
   puissance à 25 °C : 24895 W (publié 24 895), à 5 °C : 26685 W (publié 26 685)

.. list-table:: Tableau 8 de l'article, contre le calcul
   :header-rows: 1
   :widths: 30 22 22 26

   * - Grandeur
     - Publié (tableau 8)
     - Calculé
     - Écart
   * - Température d'air t₂
     - **90,5 °C**
     - **90,5 °C**
     - **0**
   * - R2 (grandeur adimensionnée)
     - 0,468
     - 0,4678
     - −0,04 %
   * - Chaleur par baie q
     - **14 631 783 W**
     - **14 631 783 W**
     - **0**
   * - Nombre de baies
     - **2** (de 2 faisceaux)
     - **2**
     - **0**
   * - Surface au sol
     - **120 m²**
     - **120 m²**
     - **0**
   * - Nombre de moteurs
     - **4**
     - **4**
     - **0**
   * - Puissance électrique
     - **120 kW** (4 × 30)
     - **120 kW**
     - **0**
   * - Débit par ventilateur, référence 20 °C
     - **94,6 m³/s**
     - **94,6 m³/s** (99,7 avec l'ancien calcul)
     - **0**
   * - Diamètre de ventilateur
     - 3,962 m (13 ft normalisé)
     - 3,91 m (minimum calculé)
     - −1,31 %
   * - Tubes
     - 940 au total
     - 235/faisceau × 2 × 2 = **940**
     - **0**

**Huit grandeurs sur dix sont retrouvées**, dont les trois qui comptent le plus : la
température de sortie d'air (**90,5 °C**), la chaleur par baie (**14 631 783 W**,
au watt près) et le nombre de baies (**2**).

**Les deux écarts sont ceux de la source, et ils sont déclarés.**

1. **Le diamètre de ventilateur** : l'article calcule un minimum puis **choisit un
   appareil normalisé** — « un ventilateur de 13 ft (3,962 m) ». La classe rend le
   **minimum** (3,91 m) ; l'écart de 1,31 % est le pas de normalisation, pas une
   erreur de calcul.
2. **Les tubes** : l'article annonce **940 tubes** au total pour 2 baies de
   2 faisceaux, soit **235 par faisceau**. La classe publie ``Ntf = 235`` — nombre
   **par faisceau**, pas par baie. Le facteur 2 n'est pas une erreur, c'est une
   **convention de nommage** qu'il faut connaître.

**Ce que la reproduction exige, et qui n'est pas évident.** Trois grandeurs doivent
être **figées aux valeurs du tableau 7** : ρ_air = 1,201, Cp_air = 1 000 et
Cp_fluide = 2 302. Sans elles, la classe lit CoolProp et le résultat dérive. Cas
mesuré : avec de l'eau au lieu d'un hydrocarbure, ``Cp_fluid`` vaut celui de l'eau
à 165 °C et la chaleur à évacuer passe de **29,005** à **31,981 MW**, ce qui donne
**3 baies au lieu de 2**. Ce n'est pas un défaut de la classe — elle accepte
``Cp_fluid_override`` — mais **l'oubli** en est un : modéliser un hydrocarbure avec
``fluid = "water"`` sans figer Cp donne un dimensionnement surévalué de **10 %**
sur la surface et d'**une baie** sur deux.

Le diamètre des ventilateurs : la règle des 40 %
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Les ventilateurs d'une baie doivent couvrir au moins 40 % de sa surface faciale (Feidt,
§ 3.3.9, éq. 22) :

.. math::

   N_{vb} \cdot \frac{\pi \, \varnothing_v^2}{4} \ge 0{,}40 \; S_f

Le modèle rend dans ``dmin_vent`` le diamètre qui atteint juste cette limite. Sur l'exemple :

.. code-block:: text

   Sf = 6 m x 10 m = 60 m2, dont 40 % = 24 m2
   2 ventilateurs : d = racine(4 x 24 / pi / 2) = 3,91 m

* Avec 4 ventilateurs par baie au lieu de 2, le minimum descend à 2,76 m.
* Prenez ensuite la taille du commerce au-dessus, et saisissez-la dans ``d_vent`` : Feidt
  retient 3,962 m (13 pieds).

La pression statique (150 Pa), le rendement du ventilateur (60 %) et celui de la transmission
(95 %) viennent du même paragraphe, équations 25 et 26. La correction d'hiver du moteur est
l'équation 27.

.. admonition:: Ce que cette section valide, et ce qu'elle ne valide pas
   :class: validation

   **Validé** : la chaîne complète du module sur un cas publié — nombre de rangs,
   vitesse d'air, DTLM, R1/R2/R3, température de sortie d'air, chaleur par baie,
   nombre de baies, surface au sol, ventilation et puissance électrique. Les écarts
   sont nuls ou expliqués.

   **Non validé** : le module ne calcule **pas** U à partir de la géométrie (c'est
   une donnée du tableau 4) ni les coefficients d'échange locaux. Il suppose un
   **contre-courant pur**, alors qu'un aéroréfrigérant réel est à courants croisés
   multi-passes (DTLM à corriger d'un facteur :math:`F \le 1`). Ces limites sont
   écrites plus haut dans la page ; l'exemple de Feidt ne les lève pas.

   **Source** : R. Feidt, *Réfrigérants atmosphériques — Aéroréfrigérants directs
   secs*, Techniques de l'Ingénieur **BE 8 940 v1 (2010)**, § 3.3 et § 3.3.10,
   tableaux 4 à 8, pp. BE 8 940-14 à -17.

   **Vérifié par** ``test/ThermodynamicCycles/HEX/test_aerorefrigerant_feidt.py``
   (2 tests), qui asservit **les quinze grandeurs** du tableau 8 : Q = 29 005 200 W,
   Ntr/Ntf/Sf = 47/235/60, Stn = 375 m², R1 = 0,906, R3 = 0,5, R2 = 0,468,
   To_air = 90,5 °C, q = 14 631 783 W, 1,98 → 2 baies, S au sol 120 m²,
   Stn_design 750 m², surface ailetée 15 375 m², ventilateur 3,9 m, débit d'air
   94,6 m³/s, 4 moteurs de 30 kW et **940 tubes**. L'exemple ci-dessus est la même
   vérification, écrite pour être lue et rejouée à la main.

