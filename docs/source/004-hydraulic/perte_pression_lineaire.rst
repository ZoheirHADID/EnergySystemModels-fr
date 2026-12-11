.. _straight_pipe:

Perte de charge linéaire dans une conduite
==========================================

Utilisation
-----------

.. image:: ../images/schema_conduite_droite.svg
   :alt: Assemblage Source, StraightPipe, Sink relié par Fluid_connect
   :width: 100%
   :align: center

.. code-block:: python

    from ThermodynamicCycles.Hydraulic import StraightPipe
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Sink import Sink
    from ThermodynamicCycles.Connect import Fluid_connect

    # Source
    SOURCE = Source.Object()
    SOURCE.fluid = "water"
    SOURCE.Ti_degC = 25
    SOURCE.Pi_bar = 2
    SOURCE.F_m3h = 8
    SOURCE.calculate()

    # Tuyau droit
    STRAIGHT_PIPE = StraightPipe.Object()
    STRAIGHT_PIPE.d_hyd = 0.050
    STRAIGHT_PIPE.L = 500
    STRAIGHT_PIPE.K = 0.00002
    Fluid_connect(STRAIGHT_PIPE.Inlet, SOURCE.Outlet)
    STRAIGHT_PIPE.calculate()

    # Puits
    SINK = Sink.Object()
    Fluid_connect(SINK.Inlet, STRAIGHT_PIPE.Outlet)
    SINK.calculate()

    # Affichage
    print(SOURCE.df)
    print(STRAIGHT_PIPE.df)
    print(SINK.df)

    # Tracer la courbe de réseau avec le point de fonctionnement
    STRAIGHT_PIPE.Plot()

Sortie réelle :

.. code-block:: text

                                      Source
   Timestamp      2026-09-28 13:28:15.545515
   fluid                               water
   Ti_degC                              25.0
   Pi_bar                                  2
   F_Sm3h                                8.0
   F_Nm3h                               None
   F_m3h                                 8.0
   F_kgh                            7976.737
   F_kgs                               2.216
   F_m3s                               0.002
   F_Sm3s                              0.002
   self.Outlet.h               105011.491495
                                  StraightPipe
   Timestamp        2026-09-28 13:28:15.559597
   fluid                                 water
   Ti_degC                                25.0
   Inlet.F (kg/s)                        2.216
   Inlet.h (j/kg)                     105011.0
   Outlet.h (j/kg)                    105011.0
   A (m2)                                0.002
   V (m/s)                               1.132
   Re                                  63397.0
   delta_P(Pa)                        136626.9
   Inlet.P(Pa)                          200000
   Outlet.P(Pa)                        63373.0
                                        Sink
   Timestamp      2026-09-28 13:28:15.606531
   fluid                               water
   F_kgs                               2.216
   Inlet.P(Pa)                       63373.1
   Inlet.P(bar)                          0.6
   Inlet.h(J/kg)                    105011.0
   H(W)                             232680.0
   fluid_quality                      liquid
   Q                               -0.113929
   D (kg/m3)                           997.0
   F_Sm3h                                8.0
   F_m3h                                 8.0
   F_kgh                              7977.0

**Source** :

- Fluide : water
- T_entrée : 25°C
- P_entrée : 2 bar (200000 Pa)
- Débit : 8 m³/h = 2.216 kg/s

**StraightPipe** :

- Diamètre hydraulique : 0.050 m
- Longueur : 500 m
- Rugosité : 0.00002 m
- Section : 0.002 m²
- Vitesse : 1.132 m/s
- Reynolds : 63397 (turbulent)
- **Perte de pression : 136627 Pa** (1.37 bar)

**Sink** :

- P_sortie : 63373 Pa (0.63 bar)
- Densité : 997.0 kg/m³
- Qualité fluide : liquide

**Courbe de réseau :**

.. image:: ../images/004_straightpipe_courbe_reseau.svg
   :alt: Courbe de réseau du tuyau droit
   :width: 100%
   :align: center

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 30 46

   * - Grandeur
     - Valeur à saisir
     - Effet sur le résultat
   * - ``d_hyd``
     - diamètre **intérieur** réel en m (un DN100 Sch40 mesure 102,3 mm)
     - La perte de charge varie à peu près comme ``d⁻⁵`` à débit donné : le
       paramètre le plus influent.
   * - ``L``
     - longueur droite du tronçon (m)
     - Proportionnelle ; les coudes et vannes sont à ajouter à part.
   * - ``material`` ou ``K``
     - un nom de la table normalisée (``"commercial_steel"``,
       ``"cast_iron_uncoated"``…) ou une rugosité absolue en m
     - ``material`` remplace ``K`` ; un nom inconnu est refusé et la liste
       des noms valides est affichée.
   * - ``alpha`` et ``include_static_head``
     - inclinaison en rad (défaut π/2 : **vertical**) ; hauteur statique
       désactivée par défaut
     - Sans effet tant que ``include_static_head`` vaut ``False`` ; sinon
       ajoute ``ρ g L sin(alpha)``. Voir :ref:`conduite_en_pente`.
   * - Débit et fluide (``Source``)
     - débit nominal, température du fluide
     - La perte croît comme ``Q^1,9`` environ (voir la variante).

Variante exécutée : perte de charge d'un tronçon et effet de la variation de vitesse
------------------------------------------------------------------------------------

Un tronçon de 250 m d'eau glacée à 7 °C, 90 m³/h au nominal. Quel diamètre, et
que rapporte un variateur de vitesse sur la pompe ?

.. code-block:: python

    # variante : perte de charge d'un tronçon et effet de la variation de vitesse
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Connect import Fluid_connect
    from ThermodynamicCycles.Hydraulic.StraightPipe import Object as StraightPipe

    def troncon(debit_m3h, dn_mm, longueur=250.0):
        """Un tronçon droit d'eau glacée à 7 °C ; renvoie l'objet calculé."""
        src = Source.Object()
        src.fluid, src.Ti_degC, src.Pi_bar = "water", 7.0, 4.0
        src.F_m3h = debit_m3h
        src.calculate()

        pipe = StraightPipe()
        Fluid_connect(pipe.Inlet, src.Outlet)
        pipe.d_hyd = dn_mm / 1000.0
        pipe.L = longueur
        pipe.material = "commercial_steel"   # K = 0,046 mm, table normalisée
        pipe.alpha = 0.0                     # tronçon horizontal
        pipe.calculate()
        return pipe

    # 1. Choix du diamètre au débit nominal
    for dn in (100, 125, 150):
        p = troncon(90.0, dn)
        print(f"DN{dn:<4d} V={p.V:4.2f} m/s  dP={p.delta_P:6.0f} Pa  dP/L={p.delta_P / p.L:4.0f} Pa/m")

    # 2. Variation de vitesse sur le DN retenu
    ref = troncon(90.0, 125)
    p_ref = ref.delta_P * ref.Inlet.F / ref.rho
    for frac in (1.0, 0.8, 0.6, 0.5):
        p = troncon(90.0 * frac, 125)
        puis = p.delta_P * p.Inlet.F / p.rho
        print(f"Q={frac * 100:3.0f}%  dP={p.delta_P:6.0f} Pa ({p.delta_P / ref.delta_P:.3f})  "
              f"Phyd={puis:5.0f} W ({puis / p_ref:.3f})")

Sortie réelle :

.. code-block:: text

   DN100  V=3.18 m/s  dP=234748 Pa  dP/L= 939 Pa/m
   DN125  V=2.04 m/s  dP= 76468 Pa  dP/L= 306 Pa/m
   DN150  V=1.41 m/s  dP= 30823 Pa  dP/L= 123 Pa/m
   Q=100%  dP= 76468 Pa (1.000)  Phyd= 1912 W (1.000)
   Q= 80%  dP= 50228 Pa (0.657)  Phyd= 1005 W (0.525)
   Q= 60%  dP= 29333 Pa (0.384)  Phyd=  440 W (0.230)
   Q= 50%  dP= 20910 Pa (0.273)  Phyd=  261 W (0.137)

Lecture :

* **Le diamètre se joue avant le variateur** : un seul DN d'écart change la
  perte de charge d'un facteur 3 (939 Pa/m en DN100, 306 Pa/m en DN125). Aucun
  variateur ne rattrape un diamètre trop faible : il modulerait une perte qui
  n'aurait pas dû exister.
* **L'exposant réel n'est pas 3** : sur ces quatre points (50 à 100 % du
  débit), ΔP varie comme ``Q^1,87`` et la puissance hydraulique comme
  ``Q^2,87``, parce que le coefficient de frottement augmente quand le
  Reynolds baisse. À 80 % de débit, la puissance tombe à 52,5 % et non à
  51,2 % ; à 50 %, à 13,7 % et non à 12,5 %. La loi cubique surestime
  légèrement l'économie.
* **C'est le cas le plus favorable** : réseau à pertes purement linéaires,
  sans hauteur géométrique ni consigne de pression différentielle. Dès qu'une
  pression minimale est maintenue au point défavorable, l'exposant apparent
  chute nettement sous 3 ; il faut aussi compter les rendements de la pompe,
  du moteur et du variateur à charge partielle, absents de cette puissance
  hydraulique.

Cas limites refusés
-------------------

.. code-block:: python

    # À la suite du bloc précédent : deux saisies refusées
    for nom, reglage in [("matériau 'acier'", dict(material="acier")),
                         ("DN50 à 90 m3/h", dict(d_hyd=0.050))]:
        src = Source.Object()
        src.fluid, src.Ti_degC, src.Pi_bar = "water", 7.0, 4.0
        src.F_m3h = 90.0
        src.calculate()
        pipe = StraightPipe()
        Fluid_connect(pipe.Inlet, src.Outlet)
        pipe.d_hyd, pipe.L, pipe.material, pipe.alpha = 0.125, 250.0, "commercial_steel", 0.0
        for attribut, valeur in reglage.items():
            setattr(pipe, attribut, valeur)
        try:
            pipe.calculate()
        except ValueError as erreur:
            print(f"{nom} refusé : {str(erreur)[:95]}")

Sortie réelle :

.. code-block:: text

   matériau 'acier' refusé : unknown material 'acier'. Known materials: asbestos_cement, cast_iron_asphalted, cast_iron_bitu
   DN50 à 90 m3/h refusé : StraightPipe : pression de sortie non physique (-7736720 Pa) -- la perte de charge (8136720 Pa

Pièges
------

.. code-block:: python

    # À la suite : hauteur statique et inclinaison par défaut
    src = Source.Object()
    src.fluid, src.Ti_degC, src.Pi_bar = "water", 7.0, 4.0
    src.F_m3h = 90.0
    src.calculate()
    pipe = StraightPipe()
    Fluid_connect(pipe.Inlet, src.Outlet)
    pipe.d_hyd, pipe.L, pipe.material = 0.125, 250.0, "commercial_steel"
    pipe.include_static_head = True       # alpha laissé à sa valeur par défaut
    try:
        pipe.calculate()
    except ValueError:
        print("alpha par défaut :", round(pipe.alpha, 4), "rad -> tube vertical,",
              round(pipe.delta_P_static / 1e5, 1), "bar de colonne d'eau ajoutés")

Sortie réelle :

.. code-block:: text

   alpha par défaut : 1.5708 rad -> tube vertical, 24.5 bar de colonne d'eau ajoutés

* **L'inclinaison par défaut est verticale** (``alpha = π/2``). Tant que
  ``include_static_head`` vaut ``False``, elle ne compte pas ; dès qu'on
  l'active, un tronçon horizontal de 250 m devient une colonne d'eau de 250 m
  (24,5 bar). Fixez ``alpha = 0`` pour un tronçon horizontal.
* **Les noms de matériau sont en anglais** (``commercial_steel``) ; la liste
  de la section « Paramètres possibles » ci-dessous donne des rugosités ``K``
  à saisir directement, pas des noms de ``material``.
* **Le DN n'est pas le diamètre intérieur** : saisir 0,100 m pour un DN100
  sous-estime légèrement la section réelle.
* **Recalculer le même tuyau est permis** depuis la version 202612100015 : changez ``L``, ``d_hyd``
  ou le débit, puis relancez ``calculate()``. Avant, la pression de sortie restait celle du premier
  calcul et celle d'entrée montait, sans message.
* **Une pression saisie dans** ``Outlet.P`` **reste imposée** : le tuyau calcule alors la pression
  d'entrée. Pour revenir au calcul normal, créez un objet neuf.

.. _conduite_en_pente:

Quel régime le calcul retient : ``detect_regime``
-------------------------------------------------

Avant de calculer, le tube lit l'état d'entrée (P, h) et en déduit un régime
(``FluidRegime`` : ``regime``, ``quality`` = titre, ``reason``). Le régime choisit
la méthode :

* ``liquid`` : calcul incompressible, inchangé ;
* ``gas`` : Crane / Rennels, masse volumique moyenne au-delà de 10 % de perte ;
* ``two_phase`` : Lockhart-Martinelli (Perry), précision annoncée d'environ 50 % ;
* ``undetermined`` : calcul incompressible, et le port le signale.

.. code-block:: python

   from CoolProp.CoolProp import PropsSI
   from ThermodynamicCycles.Hydraulic.fluid_regime import detect_regime

   cas = {
       "eau à 3 bar, 60 °C": ("Water", 3e5, PropsSI("H", "P", 3e5, "T", 333.15, "Water")),
       "vapeur à 42 bar, 454 °C": ("Water", 42e5, PropsSI("H", "P", 42e5, "T", 727.6, "Water")),
       "vapeur humide à 10 bar, titre 0,9": ("Water", 10e5, PropsSI("H", "P", 10e5, "Q", 0.9, "Water")),
       "eau glycolée INCOMP::MEG-30%": ("INCOMP::MEG-30%", 3e5, 0.0),
       "état incomplet (h absent)": ("Water", 3e5, None),
   }
   for nom, (fluide, P, h) in cas.items():
       r = detect_regime(fluide, P, h)
       print(f"{nom:36s} {r.regime:12s} titre={r.quality}  {r.reason}")

Sortie réelle :

.. code-block:: text

   eau à 3 bar, 60 °C                   liquid       titre=None
   vapeur à 42 bar, 454 °C              gas          titre=None
   vapeur humide à 10 bar, titre 0,9    two_phase    titre=0.9
   eau glycolée INCOMP::MEG-30%         liquid       titre=None  fluide incompressible CoolProp
   état incomplet (h absent)            undetermined titre=None  etat incomplet

La vapeur saturée sèche (titre 1) compte comme gaz, le liquide saturé (titre 0)
comme liquide. Un état incomplet n'est pas refusé : il rend ``undetermined``.

.. figure:: ../images/004_regime_eau_detect_regime.svg
   :alt: Titre et régime rendus par detect_regime pour l'eau, à 10 bar selon l'enthalpie, et carte du régime dans le plan enthalpie-pression de 1 à 50 bar
   :align: center
   :width: 652px

   Eau pure, ``detect_regime`` appelé point par point. À gauche, à 10 bar : ``liquid``
   jusqu'à h' = 762,5 kJ/kg, ``two_phase`` avec le titre rendu jusqu'à h'' = 2 777,1 kJ/kg,
   ``gas`` au-delà (``quality`` vaut ``None`` hors du dôme ; tracé à 0 et 1). Le point
   cerclé (h = 2 575,6 kJ/kg) redonne ``two_phase titre=0.9`` de l'exemple. À droite,
   le régime dans le plan (h, P) avec les trois états d'eau de l'exemple : le dôme
   se resserre quand la pression monte, une même enthalpie peut donc changer de régime
   avec la pression.

Conduite qui monte ou qui descend
---------------------------------

.. figure:: ../images/param_straightpipe.svg
   :alt: Conduite en pente cotée : longueur L, diamètre d_hyd, angle alpha depuis l'horizontale, dénivelé L sin(alpha)
   :width: 100%

   ``alpha`` est positif quand le fluide monte, négatif quand il descend.

Vous connaissez en général le dénivelé, pas l'angle. Calculez ``alpha`` avec ``math.asin(dénivelé / longueur)``.

.. code-block:: python

    # variante : conduite qui monte ou qui descend
    import math
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Connect import Fluid_connect
    from ThermodynamicCycles.Hydraulic import StraightPipe

    def conduite(longueur, denivele, debit_m3h=90.0, diametre=0.125, T_degC=7.0, P_bar=4.0):
        """denivele en m : positif si le fluide monte, négatif s'il descend."""
        src = Source.Object()
        src.fluid, src.Ti_degC, src.Pi_bar, src.F_m3h = "water", T_degC, P_bar, debit_m3h
        src.calculate()
        tube = StraightPipe.Object()
        tube.d_hyd, tube.L, tube.material = diametre, longueur, "commercial_steel"
        tube.alpha = math.asin(denivele / longueur)      # radians, depuis l'horizontale
        tube.include_static_head = True
        Fluid_connect(tube.Inlet, src.Outlet)
        tube.calculate()
        return tube

    for nom, denivele in (("horizontale", 0.0), ("monte de 12 m", 12.0), ("descend de 12 m", -12.0)):
        t = conduite(100.0, denivele)
        print(f"{nom:16s} alpha {math.degrees(t.alpha):5.1f}°   frottement {t.delta_P / 1000:5.1f} kPa   "
              f"hauteur {t.delta_P_static / 1000:6.1f} kPa   sortie {t.Outlet.P / 1e5:.2f} bar")

Sortie réelle :

.. code-block:: text

   horizontale      alpha   0.0°   frottement  30.6 kPa   hauteur    0.0 kPa   sortie 3.69 bar
   monte de 12 m    alpha   6.9°   frottement  30.6 kPa   hauteur  117.7 kPa   sortie 2.52 bar
   descend de 12 m  alpha  -6.9°   frottement  30.6 kPa   hauteur -117.7 kPa   sortie 4.87 bar

* **Le frottement ne dépend pas de la pente** : ``delta_P`` reste à 30,6 kPa. La hauteur est dans ``delta_P_static``, la
  somme des deux dans ``diff_P``.
* **Circuit ouvert** (forage, remplissage, refoulement vers un réservoir) : la pompe doit fournir la hauteur. Activez-la.
* **Circuit fermé** (chauffage, eau glacée) : ce qui monte redescend, la hauteur s'annule sur la boucle. Pour choisir la
  pompe, laissez-la désactivée. Pour connaître la pression en un point haut, activez-la sur **tous** les tronçons, aller
  et retour.

**Dans l'interface** : nœud de la conduite droite, champ « Inclinaison (deg) » et liste « Terme hydrostatique (rho g dz) »
à « Yes ».

Deux erreurs de saisie passent sans message :

.. code-block:: python

    # À la suite : trois saisies du même tronçon de 100 m qui monte de 12 m, sous 10 bar
    for nom, reglage in (("alpha = math.asin(12 / 100)", dict(alpha=math.asin(12 / 100))),
                         ("alpha = 6.9 (degrés)", dict(alpha=6.9)),
                         ("delta_Z = 12", dict(alpha=0.0, delta_Z=12.0))):
        src = Source.Object()
        src.fluid, src.Ti_degC, src.Pi_bar, src.F_m3h = "water", 7.0, 10.0, 90.0
        src.calculate()
        tube = StraightPipe.Object()
        tube.d_hyd, tube.L, tube.material, tube.include_static_head = 0.125, 100.0, "commercial_steel", True
        for attribut, valeur in reglage.items():
            setattr(tube, attribut, valeur)
        Fluid_connect(tube.Inlet, src.Outlet)
        tube.calculate()
        print(f"{nom:28s} dénivelé calculé {tube.delta_Z:5.1f} m   hauteur {tube.delta_P_static / 1000:6.1f} kPa")

Sortie réelle :

.. code-block:: text

   alpha = math.asin(12 / 100)  dénivelé calculé  12.0 m   hauteur  117.7 kPa
   alpha = 6.9 (degrés)         dénivelé calculé  57.8 m   hauteur  567.4 kPa
   delta_Z = 12                 dénivelé calculé   0.0 m   hauteur    0.0 kPa

* **Un angle en degrés est lu comme des radians** : 12 m deviennent 57,8 m. Relisez toujours ``delta_Z`` après le calcul.
* **Saisir** ``delta_Z`` **ne sert à rien** : c'est un résultat, recalculé depuis ``L`` et ``alpha``.

Contrôle : une colonne montante publiée
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Crane calcule une conduite d'eau en trois tronçons, dont une colonne de 75 pieds (22,9 m).

.. code-block:: python

    # À la suite : Crane TP-410, exemple 7-14
    PIED, POUCE, PSI = 0.3048, 0.0254, 6894.757
    debit = 400 * 0.2271247                              # 400 gallons US par minute, en m³/h
    troncons = {"4 pouces, horizontal": conduite(110 * PIED, 0.0, debit, 4.026 * POUCE, 15.56, 6.0),
                "5 pouces, vertical": conduite(75 * PIED, 75 * PIED, debit, 5.047 * POUCE, 15.56, 6.0),
                "5 pouces, horizontal": conduite(150 * PIED, 0.0, debit, 5.047 * POUCE, 15.56, 6.0)}
    for nom, t in troncons.items():
        print(f"{nom:21s} V {t.V:.2f} m/s   Re {t.Re:.3g}   frottement {t.delta_P / 1000:5.1f} kPa   "
              f"hauteur {t.delta_P_static / 1000:5.1f} kPa")

    frottement = sum(t.delta_P for t in troncons.values())
    hauteur = sum(t.delta_P_static for t in troncons.values())
    v4, v5, rho = troncons["4 pouces, horizontal"].V, troncons["5 pouces, vertical"].V, t.rho
    coudes = (0.21 + 0.53) * rho * v5 ** 2 / 2           # coefficients de Crane, repris tels quels
    vitesse = rho * (v5 ** 2 - v4 ** 2) / 2
    print(f"frottement {frottement / PSI:.2f} psi, hauteur {hauteur / PSI:.2f} psi, "
          f"P1 - P2 = {(frottement + hauteur + coudes + vitesse) / PSI:.1f} psi")

Sortie réelle :

.. code-block:: text

   4 pouces, horizontal  V 3.07 m/s   Re 2.8e+05   frottement  28.0 kPa   hauteur   0.0 kPa
   5 pouces, vertical    V 1.96 m/s   Re 2.23e+05   frottement   6.1 kPa   hauteur 224.0 kPa
   5 pouces, horizontal  V 1.96 m/s   Re 2.23e+05   frottement  12.2 kPa   hauteur   0.0 kPa
   frottement 6.73 psi, hauteur 32.49 psi, P1 - P2 = 39.0 psi

.. admonition:: Validation : Crane TP-410, exemple 7-14
   :class: validation

   **Source** : Crane, *Flow of Fluids Through Valves, Fittings and Pipe*, Technical Paper 410, éd. 2009, exemple 7-14,
   p. 7-8.
   **Montage** : eau à 60 °F, 400 gallons US par minute ; 110 pieds en 4 pouces, puis 75 pieds verticaux et 150 pieds
   horizontaux en 5 pouces. Chaque tronçon est calculé seul, code ci-dessus.

   .. list-table::
      :header-rows: 1
      :widths: 40 20 20 20

      * - Grandeur (psi)
        - Crane
        - Modèle
        - Écart
      * - Hauteur de 75 pieds
        - 32,48
        - 32,49
        - 0,0 %
      * - Frottement des trois tronçons
        - 6,65
        - 6,73
        - +1,3 %
      * - P1 − P2
        - 38,9
        - 39,0
        - +0,3 %

   **Ce que disent les chiffres.** Crane n'imprime que le total. Les deux premières lignes sont recalculées avec ses
   nombres : 75 × 62,364 / 144 pour la hauteur, K = 9,6 + 14,4 pour le frottement. L'écart de frottement vient du
   coefficient, que Crane lit sur un abaque et arrondit à 0,018.

   **Conclusion.** Le terme de hauteur et son signe sont contrôlés en montée. La perte des coudes et la variation de
   vitesse sont ajoutées à la main avec les valeurs de Crane : elles ne contrôlent pas le modèle. La descente n'est pas
   dans cet exemple.

Paramètres possibles
--------------------

**Source.Object()** :

- ``fluid`` : Nom du fluide (ex: "water", "air", voir CoolProp)
- ``Ti_degC`` : Température d'entrée [°C]
- ``Pi_bar`` : Pression d'entrée [bar]
- Débits possibles :
  
  - ``F_m3h`` : Débit volumique [m³/h]
  - ``F_m3s`` : Débit volumique [m³/s]
  - ``F_Sm3h`` : Débit volumique standard [Sm³/h]
  - ``F_Sm3s`` : Débit volumique standard [Sm³/s]
  - ``F_kgh`` : Débit massique [kg/h]
  - ``F`` : Débit massique [kg/s]

**StraightPipe.Object()** :

- ``d_hyd`` : Diamètre hydraulique [m]
- ``L`` : Longueur du tuyau [m]
- ``K`` : Rugosité absolue [m]
  
  - Acier commercial : 0.000045 m
  - Acier galvanisé : 0.00015 m
  - Fonte : 0.00026 m
  - PVC/Plastique : 0.0000015 m
  - Cuivre : 0.0000015 m

- ``alpha`` : Angle d'inclinaison du tube par rapport à l'horizontale [rad]
  (optionnel, défaut : π/2, soit un tube vertical)
- ``Inlet`` : Connecté via ``Fluid_connect()``

**Options de régime et de calcul (``StraightPipe``)**

Le calcul historique (liquide, gaz, vapeur) est **inchangé au bit près** tant
que ces options restent à leur valeur par défaut. Elles ne s'activent que si
on les renseigne explicitement :

- ``compressible_process`` : ``'adiabatic'`` (défaut, tube court calorifugé) ou
  ``'isothermal'`` (longue conduite non calorifugée, gazoduc) — Crane TP-410 p. 1-8.
  Un gaz n'est recalculé qu'au-delà de 10 % de perte.
- ``two_phase_policy`` : méthode de perte de charge d'une **vapeur humide**

  - ``'lockhart_martinelli'`` (défaut) — Perry 2008 éq. 6-134 ;
  - ``'muller_steinhagen_heck'`` — Müller-Steinhagen & Heck, *Chem. Eng.
    Process.* 20 (1986) 297-308, éq. 2 à 7 et 10. Tube lisse ; refuse
    :math:`Re_{lo} \le 100` (éq. 10). Utile là où Lockhart-Martinelli refuse
    un écoulement liquide laminaire (peu chargé) ;
  - ``'homogeneous'`` — hypothèse déclarée, égale au calcul historique.

- ``heat_loss`` : ``False`` par défaut. À ``True``, la conduite devient une
  **ligne à déperditions** : marche par segments couplant les pertes
  thermiques et la perte de charge. Une vapeur qui condense en chemin sort
  **humide** (condensat entraîné) — la purge est un composant distinct placé
  en ligne (:ref:`purgeur de vapeur <purgeur_vapeur>`). Paramètres alors
  requis : ``d_o`` (diamètre extérieur), ``k_pipe``, ``insulation_thickness``,
  ``k_insulation``, plus ``h_in``/``h_out``/``emissivity``. Validation :
  Çengel & Ghajar 2015, exemple 3-8 p. 166-167 (121 W/m publiés, 120,80 W/m
  calculés). Eau chaude et eau glacée : :ref:`conduite_eau_isolee`.

**Sink.Object()** :

- ``Inlet`` : Connecté via ``Fluid_connect()``
- Calcule automatiquement les propriétés de sortie

Explication du modèle
----------------------

Ce modèle calcule la perte de charge (perte de pression) due aux frottements dans un tuyau droit cylindrique.

**Équations utilisées** :

1. **Nombre de Reynolds** :
   
   .. math::
      Re = \frac{\rho \cdot V \cdot d_{hyd}}{\mu}

2. **Facteur de friction** (Colebrook-White pour écoulement turbulent) :
   
   .. math::
      \frac{1}{\sqrt{f}} = -2 \log_{10}\left(\frac{K/d_{hyd}}{3.7} + \frac{2.51}{Re\sqrt{f}}\right)

3. **Perte de pression** (Darcy-Weisbach) :
   
   .. math::
      \Delta P = f \cdot \frac{L}{d_{hyd}} \cdot \frac{\rho \cdot V^2}{2}

**Types d'écoulement** :

- **Laminaire** (Re < 2300) : f = 64/Re
- **Turbulent** (Re > 4000) : Équation de Colebrook-White
- **Transition** (2300 < Re < 4000) : Zone instable

Le modèle prend en compte :

- Les propriétés thermodynamiques du fluide via CoolProp
- La rugosité de la paroi interne du tuyau
- La géométrie (diamètre, longueur)
- L'effet de l'inclinaison (optionnel)

.. _perte_lineaire_scene:

Le même cas, dans PyqtSimulator : la scène et ses paramètres
------------------------------------------------------------

Le calcul validé ci-dessous existe aussi **dans l'interface**. C'est ce que
montre cette section : la scène livrée, les paramètres exacts à y saisir, et les
**résultats que la scène affiche** — pas seulement la référence du livre.

**Où la trouver.** Menu **Fichier > Exemples >
4 - Composants et utilités > Conduite vapeur surchauffee (Crane 2009 ex. 7-10)**.
La scène contient **trois nœuds**, reliés par une seule liaison :

====================  ==========  ==========================================
Nœud (opcode)         Rôle        Ce qu'il porte
====================  ==========  ==========================================
Source (10)           amont       vapeur, 600 psig, 850 °F, 90 000 lb/h
Conduite (530)        tronçon     400 ft de 6" Sch 80 (d = 5,761 in)
Référence (939)       note        l'énoncé et l'écart déclaré de la source
====================  ==========  ==========================================

Les paramètres à saisir — ce sont **les grandeurs de l'exemple, converties une
fois** (le nœud travaille en unités SI, la source est en unités US) :

.. list-table:: Paramètres de la scène
   :header-rows: 1
   :widths: 12 24 22 42

   * - Nœud
     - Paramètre
     - Valeur à saisir
     - D'où elle vient
   * - Source
     - ``choice_fluid``
     - ``water``
     - vapeur surchauffée
   * - Source
     - ``t``
     - **454,444 °C**
     - 850 °F
   * - Source
     - ``p``
     - **42,3818 bar**
     - 600 psig + 14,696 psi
   * - Source
     - ``f``
     - **11,3398 kg/s**
     - 90 000 lb/h
   * - Source
     - ``choice_flow_unit``
     - ``kg/s``
     - débit imposé
   * - Conduite
     - ``dmm``
     - **146,3294 mm**
     - 6" Sch 80, d = 5,761 in
   * - Conduite
     - ``length``
     - **121,92 m**
     - 400 ft
   * - Conduite
     - ``rough``
     - **0,046 mm**
     - acier du commerce (K = 0,046 mm)
   * - Conduite
     - ``choice_roughness``
     - ``Considered``
     - la rugosité entre dans Colebrook
   * - Conduite
     - ``alpha``
     - **0,0**
     - conduite à l'horizontale (Crane : tuyauterie horizontale)
   * - Conduite
     - ``choice_cprocess``
     - ``adiabatique (tube court calorifugé)``
     - tube court, pas de refroidissement
   * - Conduite
     - ``choice_thermal``
     - ``Disabled``
     - pas de calcul de déperdition

.. note::

   ``alpha = 0,0`` n'est pas un détail : par défaut le modèle prend un tube
   **vertical** (π/2). L'exemple de Crane est horizontal, et sur une vapeur la
   hauteur piézométrique n'est pas négligeable.

**Résultats affichés par la scène**, au bouton *Calculer* — relevés le 06/12/2026
en exécutant la scène hors interface (``fileLoad`` puis ``simulate()``), nœud par
nœud :

.. code-block:: text

   Source  (op 10)
      t_eff = 454.444        °C
      p_eff = 42.382         bar

   Conduite (op 530)
      v       = 51.1751      m/s
      re      = 3688326      (Crane publie 3,65e6)
      dp      = 220616.90    Pa      soit 32.0 psi
      dpstat  = 0.00         Pa      (alpha = 0)
      pout    = 40.1756      bar
      regime  = gaz / vapeur
      methode = incompressible, DeltaP/P1 <= 10 % (Crane p.1-8)

**Comment lire ces chiffres contre l'exemple.** Le **Reynolds est retrouvé** :
**3 688 326** contre **3,65 × 10⁶** annoncés (+1,0 %), ce qui valide la vitesse,
la masse volumique et la viscosité à la fois. La **perte de charge**, elle, vaut
**32,0 psi** là où Crane annonce **47,1 psi** — et l'écart n'est pas une erreur
du modèle. Les 47,1 psi comptent **la conduite et ses accessoires** (ΣK = 16,
dont 12,5 pour la conduite) alors que la scène ne contient que la conduite, et
ils sont calculés avec un volume massique de 1,430 ft³/lb, alors que la table
A-18 de **la même édition** donne **1,217** ft³/lb au même point. Avec 1,217, la
conduite seule vaut **31,3 psi** selon Crane ; la scène rend 32,0 psi (+2,2 %)
parce qu'elle calcule le facteur de frottement par Colebrook (**f ≈ 0,0154**) au
lieu du **f = 0,015** forfaitaire de l'exemple.

C'est exactement l'écart que ``test/Reference/test_crane_7_10_vapeur.py``
documente et borne : le test vérifie que la classe retombe sur la formule de
Crane **à 0,5 % près** quand on lui donne le même *f*, ce qui sépare l'erreur de
modèle de l'incohérence de la source.

.. admonition:: Ce que cette section ne prétend pas
   :class: note

   La scène **n'est pas** une validation : c'est la **reproduction du cas** dans
   l'interface, pour que vous puissiez rejouer les paramètres et voir les mêmes
.. _ligne_vapeur_calorifugee_scene:

La scène livrée : 1 m de ligne vapeur calorifugée
-------------------------------------------------

**Où la trouver.** Menu **Fichier > Exemples > 4 - Composants et utilités >
Ligne vapeur calorifugee (Cengel 2015 ex. 3-8)**. Trois nœuds : une source de
vapeur, la **ligne** (op 707) et une note.

**Paramètres**, relevés dans le fichier livré :

.. list-table:: Paramètres de la scène
   :header-rows: 1
   :widths: 24 26 50

   * - Paramètre
     - Valeur
     - Sens
   * - Source (10)
     - ``f`` / ``t`` / ``p``
     - **0,5 kg/s** / **320 °C** / **10 bar** — vapeur surchauffée
   * - Ligne (707)
     - ``di`` / ``do``
     - **50 mm** / **55 mm** — fonte, 5 mm d'épaisseur
   * - Ligne (707)
     - ``kpipe``
     - **80 W/(m·K)** — fonte
   * - Ligne (707)
     - ``eiso`` / ``kiso``
     - **30 mm** / **0,05 W/(m·K)** — laine de verre
   * - Ligne (707)
     - ``tamb`` / ``hin``
     - **5 °C** / 60 W/(m²·K) — ambiance et convection intérieure
   * - Ligne (707)
     - ``hout`` / ``eps``
     - **18 W/(m²·K)** / 0,9 — convection extérieure et émissivité
   * - Ligne (707)
     - ``nseg`` / ``l``
     - 1 segment / 1 m — le cas de l'exemple
   * - Ligne (707)
     - ``choice_ext`` / ``choice_dpmode``
     - *Coefficient combiné imposé* / *Aucune (déperditions seules)*

**Paramètres et valeurs de la scène livrée** (relevé du 06/12/2026) :

.. code-block:: text

   État : converged, point fixe constaté (la passe reproduit les mêmes valeurs)

   Source (10)   vapeur 320,000 °C à 10,000 bar
   Ligne  (707)  q     = 0.121 kW      (soit 120,8 W/m)
                 ql    = 120.8 W/m
                 cond  = 0.00         (aucune condensation)
                 dp    = 0.0000 Pa    (pertes de charge désactivées)
                 tsurf = 23.6 °C      (peau de l'isolant)
                 tout  = 319.89 °C    (vapeur en sortie)

**Ce que ça apprend — et pourquoi c'est un des rares cas exacts.** Le flux
**120,8 W/m** est **exactement** le chiffre de l'exemple 3-8 de Çengel & Ghajar
(publié 121 W/m, écart **−0,17 %**, celui du test de référence).

Trois grandeurs que l'exemple du livre ne donne pas sont publiées ici :

* **la température de peau, 23,6 °C** — contre 5 °C d'ambiance. C'est elle qui
  décide du risque de brûlure et de la déperdition par rayonnement : à 23,6 °C,
  une main peut toucher l'isolant sans danger (la limite usuelle est 60 °C) ;
* **aucune condensation** (``cond = 0.00``) sur 1 m : la vapeur n'entre à 320 °C
  et n'en sort qu'à **319,89 °C**, une chute de **0,11 K**. Sur 1 m, la ligne n'a
  pas le temps de condenser ;
* **la perte de charge est nulle** parce qu'elle est **désactivée** dans la scène
  (``choice_dpmode = Aucune``). Ce n'est pas un résultat physique : c'est un choix
  de la scène, pour isoler le calcul thermique. Sur une ligne réelle, il faut la
  réactiver.

**Le chiffre à retenir pour un projet** : 120,8 W/m sur une conduite de 50 mm
représente, pour 100 m, **12,1 kW** de déperdition — et donc, à une chaleur latente
de vaporisation d'environ 2 015 kJ/kg à 10 bar, **21,6 kg/h de condensat** à évacuer
par des purgeurs. C'est ce dimensionnement que fait la scène suivante du livre
(réseau vapeur).

.. _ligne_vapeur_steamline:

Une ligne vapeur d'usine en Python : ``SteamLine``
--------------------------------------------------

**À quoi ça sert.** La scène ci-dessus rejoue 1 m de l'exemple du livre. Sur une
vraie ligne — 100 m de DN80 entre la chaufferie et un atelier — la question
devient : combien de **kilowatts** perdus, combien de **kilos de condensat par
heure** à purger, quelle **pression** arrive à l'atelier, et que rapporte un
isolant plus épais. ``ThermodynamicCycles.Hydraulic.SteamLine`` répond aux quatre
d'un coup : c'est un ``StraightPipe`` préréglé (``heat_loss=True``, rugosité de
l'acier du commerce 0,046 mm), avec un troisième port, ``Condensate_Outlet``, qui
reçoit le condensat soutiré par les purgeurs le long de la ligne.

**Ce qu'il calcule.** La ligne est découpée en segments (20 par défaut). Dans
chacun, la déperdition est calculée à la température locale de la vapeur par la
chaîne film intérieur → tube → isolant → surface extérieure ; elle est retranchée
à l'enthalpie. Dès que la vapeur passe sous la saturation, l'excédent condense et
part aux purgeurs (``drain=True``) : la vapeur repart saturée.

.. code-block:: python

   from CoolProp.CoolProp import PropsSI
   from ThermodynamicCycles.Hydraulic import SteamLine as SL

   def ligne(L=100.0, isolant=0.05, P=10e5, F=0.5, drain=True):
       t = SL.Object()
       t.Inlet.fluid, t.Inlet.P, t.Inlet.F = 'Water', P, F          # Pa, kg/s
       t.Inlet.h = PropsSI('H', 'P', P, 'Q', 1, 'Water')            # vapeur sèche saturée
       t.d_i, t.d_o, t.L, t.k_pipe = 0.0779, 0.0889, L, 50.0        # DN80 acier, m
       t.insulation_thickness, t.k_insulation = isolant, 0.04       # m, W/(m.K)
       t.T_amb_C = 10.0                                             # local non chauffé
       t.drain = drain                                              # purgeurs le long de la ligne
       return t.calculate()

   t = ligne()
   print(f"déperdition    : {t.q_loss_W_m:.1f} W/m   ({t.Q_loss_W/1e3:.2f} kW)")
   print(f"condensat      : {t.condensate_flow*3600:.2f} kg/h")
   print(f"perte de charge: {t.delta_P/1e3:.2f} kPa")
   print(f"vapeur sortie  : {t.Outlet.F*3600:.1f} kg/h à {t.Outlet.P/1e5:.3f} bar")
   for x, P, h, T, titre, Q in t.profile[::5]:
       print(f"  x = {x:5.1f} m  P = {P/1e5:6.3f} bar  T = {T:6.2f} C  Q cumulé = {Q:6.0f} W")

Sortie réelle :

.. code-block:: text

   déperdition    : 52.9 W/m   (5.29 kW)
   condensat      : 8.59 kg/h
   perte de charge: 25.06 kPa
   vapeur sortie  : 1791.4 kg/h à 9.749 bar
     x =   0.0 m  P = 10.000 bar  T = 179.88 C  Q cumulé =      0 W
     x =  25.0 m  P =  9.937 bar  T = 179.61 C  Q cumulé =   1327 W
     x =  50.0 m  P =  9.875 bar  T = 179.33 C  Q cumulé =   2651 W
     x =  75.0 m  P =  9.812 bar  T = 179.06 C  Q cumulé =   3973 W
     x = 100.0 m  P =  9.749 bar  T = 178.78 C  Q cumulé =   5293 W

**Lecture.** 100 m de DN80 calorifugé par 50 mm de laine (λ 0,04) perdent
**5,29 kW** et produisent **8,59 kg/h** de condensat, que les purgeurs doivent
évacuer. La vapeur arrive à **9,749 bar** (25 kPa de perte de charge pour
1 800 kg/h) et, saturée, à **178,78 °C** : la température suit la pression, pas
la déperdition. Le condensat est un peu **inférieur** à Q/h_fg (9,5 kg/h) : la
vapeur qui se détend se surchauffe légèrement, et une part des 5,29 kW est prise
sur cette surchauffe plutôt que sur la chaleur latente.

**Ce qu'on peut changer.**

.. list-table:: Les réglages de ``SteamLine.Object``
   :header-rows: 1
   :widths: 26 24 50

   * - Attribut
     - Unité / défaut
     - Effet
   * - ``d_i``, ``d_o``, ``L``
     - m (obligatoires)
     - diamètres intérieur et extérieur du tube, longueur
   * - ``k_pipe``
     - W/(m·K) (obligatoire)
     - conductivité du tube (acier ≈ 50, fonte ≈ 80) : effet faible
   * - ``insulation_thickness``, ``k_insulation``
     - m, W/(m·K)
     - **le levier** : voir la variante
   * - ``T_amb_C``
     - °C (obligatoire)
     - ambiance autour de la ligne
   * - ``h_in``
     - W/(m²·K), ``None``
     - film intérieur ; ``None`` = négligé (vapeur qui condense, h ~ 10⁴)
   * - ``h_out``, ``emissivity``
     - W/(m²·K), ``None`` ; 0,9
     - coefficient extérieur combiné imposé ; ``None`` = convection naturelle
       + rayonnement calculés
   * - ``n_segments``
     - 20
     - finesse de la marche le long de la ligne
   * - ``with_pressure_drop``, ``pressure_drop_mode``
     - ``True``, ``'global'``
     - perte de charge calculée ; ``'segmented'`` = à l'état local de chaque
       segment (+0,7 % de ΔP sur ce cas)
   * - ``drain``
     - ``True``
     - condensat soutiré aux purgeurs ; ``False`` = entraîné (vapeur humide)

Variante exécutée : ce que rapporte l'isolant
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

À la suite du bloc précédent, la même ligne pour quatre épaisseurs, avec
l'énergie perdue sur une année de **8 760 h** de service (hypothèse : la ligne
reste en vapeur toute l'année).

.. code-block:: python

   for e in (0.0, 0.025, 0.05, 0.10):
       v = ligne(isolant=e)
       print(f"{e*1000:4.0f} mm : {v.q_loss_W_m:6.1f} W/m  condensat {v.condensate_flow*3600:6.2f} kg/h"
             f"  {v.Q_loss_W*8760/1e6:6.1f} MWh/an")

Sortie réelle :

.. code-block:: text

       0 mm :  812.6 W/m  condensat 144.24 kg/h   711.9 MWh/an
      25 mm :   84.0 W/m  condensat  14.13 kg/h    73.6 MWh/an
      50 mm :   52.9 W/m  condensat   8.59 kg/h    46.4 MWh/an
     100 mm :   35.0 W/m  condensat   5.39 kg/h    30.7 MWh/an

**Lecture.** Les 25 premiers millimètres font l'essentiel : de **712 à
74 MWh/an**, près de dix fois moins. Passer de 50 à 100 mm ne gagne plus que
**16 MWh/an** : c'est la décroissance logarithmique de la résistance d'un
isolant cylindrique. Le coût de l'isolant et le prix de la vapeur décident de
l'épaisseur ; le modèle donne les MWh, pas la décision.

.. figure:: ../images/004_ligne_vapeur_isolant.svg
   :alt: Énergie perdue sur l'année et condensat d'une ligne vapeur DN80 selon l'épaisseur de laine
   :align: center
   :width: 652px

   Même ligne, épaisseur de 0 à 100 mm (échelles logarithmiques). Tirets : 50 mm, l'exemple.
   Les 10 premiers millimètres divisent déjà la perte par cinq (712 → 139 MWh/an, 144 → 27 kg/h
   de condensat) ; de 60 à 100 mm, il ne reste que 11 MWh/an à gagner.

Cas limites refusés
~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   try:
       SL.Object().calculate()
   except SL.SteamLineError as e:
       print("SteamLineError :", e)
   try:
       nue = SL.Object()
       nue.Inlet.fluid, nue.Inlet.P, nue.Inlet.F = 'Water', 10e5, 0.5
       nue.Inlet.h = PropsSI('H', 'P', 10e5, 'Q', 1, 'Water')
       nue.d_i, nue.d_o, nue.L, nue.k_pipe = 0.0779, 0.0889, 100.0, 50.0
       nue.insulation_thickness, nue.k_insulation, nue.T_amb_C = 0.0, 0.04, 10.0
       nue.drain, nue.pressure_drop_mode = False, 'segmented'       # condensat entraîné
       nue.calculate()
   except SL.SteamLineError as e:
       print("SteamLineError :", e)

Sortie réelle :

.. code-block:: text

   SteamLineError : Ligne a deperditions : a specifier : d_hyd, d_o, L, k_pipe, T_amb_C, Inlet (fluid, P, h, F)
   SteamLineError : segment 2 : Lockhart-Martinelli : phase liquide laminaire ou transitoire (Re_L = 219, Re_G = 543379) ; seule la correlation turbulent-turbulent (Perry eq. 6-134) est publiee sous forme d'equation. -- two_phase_policy='homogeneous' pour l'hypothese homogene declaree

Le premier refus liste **tout** ce qui manque. Le second est plus instructif :
une ligne **nue** sans purgeurs charge la vapeur d'un condensat entraîné, et ce
liquide coule en régime **laminaire** (Re_L = 219). La seule corrélation
diphasique publiée sous forme d'équation (Lockhart-Martinelli, Perry éq. 6-134)
suppose les deux phases turbulentes : le modèle refuse plutôt que d'extrapoler,
et nomme l'option qui permet de passer (``two_phase_policy='homogeneous'``, une
hypothèse qu'il faut alors assumer).

**Pièges.**

* **Ligne nue : la déperdition est une borne basse.** La convection naturelle
  extérieure prend les propriétés de l'air à l'ambiance : sur une surface à
  ~180 °C, le coefficient est sous-estimé, jusqu'à 15 % vers 200 °C (écart documenté dans la
  bibliothèque). Les 812 W/m de la ligne nue sont donc un minimum ; imposer
  ``h_out`` si l'on connaît un coefficient mesuré. Calorifugée (peau < 60 °C),
  l'effet est négligeable.
* ``d_i`` est le diamètre **intérieur** : 77,9 mm pour un DN80 (88,9 × 5,5), pas
  80 mm. Une erreur de 3 % sur ``d_i`` en fait ~15 % sur la perte de charge.
* La perte de charge est calculée **sans** la déperdition (couplage faible : le
  condensat est de l'ordre du % du débit) et la ligne est **horizontale** ; une
  remontée se compte à part.
* ``drain=True`` soutire le condensat **le long** de la ligne vers un troisième
  port : c'est le comportement du nœud 707. Pour placer un purgeur précis, la
  bibliothèque recommande un ``StraightPipe`` (``heat_loss=True``, condensat
  entraîné) suivi d'un :ref:`purgeur de vapeur <purgeur_vapeur>`.

**Renvois.** Choisir le diamètre de la ligne (vitesses admissibles de Crane) :
module ``Hydraulic.steam_line_sizing``. Purgeurs : :ref:`purgeur_vapeur`.
Isolation d'une paroi plane : :doc:`../001-heat_transfer/composite_wall_heat_transfer`.


.. admonition:: Validation : Crane TP-410 Ex. 7-10 et Çengel & Ghajar Ex. 3-8, relus
   :class: validation

   **Sources** : Crane Co., *Technical Paper No. 410*, éd. 2009, exemple 7-10
   p. 7-6 et table A-18 ; Çengel & Ghajar, *Heat and Mass Transfer*, 5ᵉ éd. SI,
   2015, exemple 3-8 p. 166-167. **Montage** : vapeur 600 psig / 850 °F dans
   400 ft de 6" Sch 80 ; ligne vapeur calorifugée à 320 °C.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - Reynolds (Crane)
        - 3,65·10⁶
        - 3 688 326
        - +1,0 %
      * - ΔP conduite, même f (Crane)
        - 32,03 psi
        - 32,00 psi
        - −0,09 %
      * - Déperdition (Çengel)
        - 121 W/m
        - 120,79 W/m
        - −0,18 %

   **Conclusion.** Perte de charge et déperdition validées ; les 47,1 psi de
   Crane incluent les accessoires et un volume massique contredit par sa propre
   table (détail : :ref:`validation_conduite_crane_cengel`). Tests :
   ``test/Reference/test_crane_7_10_vapeur.py``, ``test/Hydraulic/test_ligne_vapeur.py``.

.. _conduite_eau_isolee:

Eau chaude, eau glacée : pertes et condensation sur l'isolant
-------------------------------------------------------------

**À quoi ça sert.** Trouver la température d'arrivée d'un réseau d'eau, les
kilowatts perdus, et l'épaisseur d'isolant qui évite les gouttes sur une conduite
d'eau glacée. C'est le même ``StraightPipe``, avec ``heat_loss = True``.

.. code-block:: python

   from CoolProp.CoolProp import PropsSI
   from ThermodynamicCycles.Hydraulic import StraightPipe

   def conduite(T_eau, debit, L, isolant, T_air, d_ext=0.1143, epaisseur=0.0036, k=0.040, fluide="water", **options):
       """Conduite acier (DN100 par défaut) isolée. Longueurs en m, débit en kg/s, k en W/(m.K)."""
       t = StraightPipe.Object()
       t.Inlet.callback = t.Outlet.callback = None                  # aucun calcul pendant la saisie
       t.Inlet.fluid, t.Inlet.P, t.Inlet.F = fluide, 5e5, debit     # Pa, kg/s
       t.Inlet.h = PropsSI("H", "P", 5e5, "T", T_eau + 273.15, fluide)
       t.heat_loss = True
       t.d_hyd, t.d_o, t.L, t.k_pipe = d_ext - 2 * epaisseur, d_ext, L, 50.0
       t.insulation_thickness, t.k_insulation, t.T_amb_C = isolant, k, T_air
       for nom, valeur in options.items():
           setattr(t, nom, valeur)
       t.calculate()
       t.T_sortie = PropsSI("T", "P", t.Outlet.P, "H", t.Outlet.h, fluide) - 273.15
       return t

   # réseau d'eau chaude : 500 m, départ à 80 °C, air à 10 °C
   for isolant in (0.04, 0.0):
       for debit in (8.0, 1.0):
           t = conduite(80, debit, 500, isolant, 10)
           print(f"isolant {1000 * isolant:2.0f} mm, {debit:.0f} kg/s : {t.Q_loss_W / 1000:5.1f} kW perdus, arrivée à {t.T_sortie:.1f} °C")

Sortie réelle :

.. code-block:: text

   isolant 40 mm, 8 kg/s :  15.0 kW perdus, arrivée à 79.6 °C
   isolant 40 mm, 1 kg/s :  14.7 kW perdus, arrivée à 76.5 °C
   isolant  0 mm, 8 kg/s : 152.1 kW perdus, arrivée à 75.5 °C
   isolant  0 mm, 1 kg/s : 117.8 kW perdus, arrivée à 51.9 °C

**Lecture.** La perte dépend peu du débit tant que l'eau reste chaude. La chute
de température, elle, en dépend directement : à 1 kg/s, l'eau isolée perd 3,5 K ;
à 8 kg/s, 0,4 K. Un réseau isolé peut donc arriver tiède à débit réduit.

**Personnaliser.**

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Réglage
     - Effet
   * - ``insulation_thickness``, ``k_insulation``
     - épaisseur (m ; 0 = conduite nue) et conductivité (W/(m·K)) de l'isolant
   * - ``emissivity``
     - 0,9 par défaut (surface mate) ; environ 0,1 pour une tôle d'aluminium.
       Compte beaucoup en froid, voir la variante
   * - ``h_out``
     - coefficient extérieur imposé, W/(m²·K). À saisir en extérieur : le calcul
       par défaut suppose un air **calme**
   * - ``n_segments``
     - 20 par défaut ; à augmenter si l'eau se refroidit beaucoup
   * - ``RH_amb``
     - humidité de l'air, en %. Ne sert qu'aux propriétés de l'air

**Résultats.** ``Q_loss_W`` (W, **négatif** quand l'eau se réchauffe),
``q_loss_W_m`` (W/m), ``T_surface_C`` (surface extérieure du **dernier** segment),
``profile`` (position, pression, enthalpie, température, titre, perte cumulée).

Variante : éviter la condensation sur l'eau glacée
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

L'isolant suffit si sa surface reste au-dessus du point de rosée de l'air. À la
suite du bloc précédent :

.. code-block:: python

   # variante
   from CoolProp.HumidAirProp import HAPropsSI
   from scipy.optimize import brentq

   def epaisseur_anti_condensation(T_eau, T_air, humidite, **options):
       """Isolant (m) pour que la surface reste au point de rosée de l'air."""
       rosee = HAPropsSI("Tdp", "T", T_air + 273.15, "P", 101325, "R", humidite) - 273.15
       ecart = lambda e: conduite(T_eau, 10.0, 1.0, e, T_air, n_segments=1, **options).T_surface_C - rosee
       return brentq(ecart, 0.0005, 0.5)

   print("eau glacée à 6 °C en DN100, local à 26 °C")
   for humidite in (0.6, 0.7, 0.8, 0.9):
       mat, alu = (epaisseur_anti_condensation(6, 26, humidite, emissivity=e) for e in (0.9, 0.1))
       print(f"humidité {100 * humidite:.0f} % : {1000 * mat:3.0f} mm d'isolant mat, {1000 * alu:3.0f} mm sous tôle d'aluminium")

Sortie réelle :

.. code-block:: text

   eau glacée à 6 °C en DN100, local à 26 °C
   humidité 60 % :   6 mm d'isolant mat,  13 mm sous tôle d'aluminium
   humidité 70 % :  10 mm d'isolant mat,  22 mm sous tôle d'aluminium
   humidité 80 % :  19 mm d'isolant mat,  42 mm sous tôle d'aluminium
   humidité 90 % :  42 mm d'isolant mat, 101 mm sous tôle d'aluminium

**Lecture.** Passer de 80 à 90 % d'humidité double l'épaisseur. Une tôle
d'aluminium la double aussi, et plus : elle capte peu le rayonnement du local, sa
surface reste donc plus froide. Retenir l'humidité la plus forte attendue, puis
l'épaisseur du commerce au-dessus.

Contrôle : la table d'épaisseurs d'ASHRAE
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La table donne l'épaisseur qui évite la condensation **et** limite l'apport à
25 W/m². Le bloc calcule les deux, garde la plus grande et prend la taille du
commerce au-dessus. La valeur publiée est entre parenthèses.

.. code-block:: python

   import math

   # ASHRAE Refrigeration 2018, table 5 p. 10.6 : mousse élastomère, air à 32 °C et 80 %, émissivité 0,9
   TEMPERATURES = (4, -7, -18, -29)                                 # °C, fluide
   CONDUCTIVITE = (0.0396, 0.0394, 0.0391, 0.0389)                  # table 2 p. 10.4, à la température moyenne de l'isolant
   TABLE = {0.0213: (25, 40, 40, 50), 0.0603: (40, 40, 50, 65), 0.1143: (40, 50, 65, 65),
            0.2191: (40, 50, 65, 75), 0.4064: (40, 50, 65, 75)}     # diamètre extérieur (m) : épaisseurs (mm)
   COMMERCE = {25: 25.4, 40: 38.1, 50: 50.8, 65: 63.5, 75: 76.2, 90: 88.9}

   accord = 0
   for d_ext, publie in TABLE.items():
       ligne = []
       for T, k, e_publie in zip(TEMPERATURES, CONDUCTIVITE, publie):
           tube = dict(d_ext=d_ext, k=k, fluide="INCOMP::AS55")
           def flux(e):                                             # W/m² de surface extérieure, limité à 25
               t = conduite(T, 10.0, 1.0, e, 32, n_segments=1, with_pressure_drop=False, **tube)
               return -t.Q_loss_W / (math.pi * (d_ext + 2 * e))
           e = 1000 * max(epaisseur_anti_condensation(T, 32, 0.8, with_pressure_drop=False, **tube),
                          brentq(lambda e: flux(e) - 25, 0.003, 0.3))
           choix = next(nom for nom, reel in COMMERCE.items() if reel >= e)
           accord += choix == e_publie
           ligne.append(f"{e:4.1f} -> {choix} ({e_publie})")
       print(f"{1000 * d_ext:5.1f} mm : " + "   ".join(ligne))
   print(f"{accord} cases identiques sur 20")

Sortie réelle (mm, aux quatre températures de fluide) :

.. code-block:: text

    21.3 mm : 23.5 -> 25 (25)   31.0 -> 40 (40)   37.9 -> 40 (40)   44.3 -> 50 (50)
    60.3 mm : 28.8 -> 40 (40)   38.6 -> 50 (40)   47.5 -> 50 (50)   55.9 -> 65 (65)
   114.3 mm : 31.9 -> 40 (40)   43.3 -> 50 (50)   53.7 -> 65 (65)   63.5 -> 65 (65)
   219.1 mm : 34.5 -> 40 (40)   47.5 -> 50 (50)   59.5 -> 65 (65)   70.9 -> 75 (75)
   406.4 mm : 36.3 -> 40 (40)   50.6 -> 50 (50)   64.1 -> 75 (65)   77.0 -> 90 (75)
   17 cases identiques sur 20

.. admonition:: Validation : isolation d'une conduite froide, ASHRAE 2018
   :class: validation

   **Source.** *ASHRAE Handbook — Refrigeration* (SI), 2018, chapitre 10, table 5
   p. 10.6 (épaisseurs) et table 2 p. 10.4 (conductivités).

   **Montage.** Mousse élastomère, air calme à 32 °C et 80 % d'humidité,
   émissivité 0,9. Cinq diamètres de 15 à 400 mm, fluide de +4 à −29 °C.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Attendu
        - Modèle
        - Écart
      * - DN100, +4 °C
        - 40 mm
        - 31,9 mm, soit 40
        - même taille
      * - DN200, −29 °C
        - 75 mm
        - 70,9 mm, soit 75
        - même taille
      * - DN400, −29 °C
        - 75 mm
        - 77,0 mm, soit 90
        - une taille de plus
      * - Les 20 cases
        - —
        - 17 identiques
        - 3 à une taille de plus

   **Ce que disent les chiffres.** Les trois écarts tombent près d'un changement de
   taille : le calcul dépasse de 0,5 à 0,8 mm l'épaisseur réelle de la taille publiée.
   Sur 76 cases (19 diamètres de 15 à 700 mm), 65 sont identiques, 10 à une taille de
   plus et une à une taille de moins (DN20 à +4 °C).

   **Conclusion.** L'apport de chaleur d'une conduite froide en air calme convient pour
   choisir un isolant. C'est toujours la limite de 25 W/m² qui fixe l'épaisseur ici : le
   seuil de condensation de la variante n'est donc pas contrôlé directement. La table
   est elle-même un calcul (ASTM C680), pas une mesure. Les tailles réelles sont
   supposées en pouces (25,4 mm pour 25). Le vent et l'humidité qui pénètre l'isolant
   ne sont pas contrôlés.

Cas refusé et pièges
~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from ThermodynamicCycles.Hydraulic.StraightPipe import HeatLossLineError

   try:
       conduite(6, 10.0, 50, 0.019, 26, k=None)
   except HeatLossLineError as e:
       print("refusé :", e)

   colonne = dict(include_static_head=True, alpha=math.pi / 2)      # conduite montante de 20 m
   for avec in (False, True):
       t = conduite(80, 8.0, 20, 0.04, 10, heat_loss=avec, h_out=10.0, **colonne)
       print(f"heat_loss = {avec} : pression de sortie {t.Outlet.P / 1e5:.2f} bar, "
             f"frottement {t.delta_P / 1e5:.2f}, hauteur {t.delta_P_static / 1e5:.2f}")
   try:
       conduite(80, 8.0, 20, 0.04, 10, transport_delay=True)
   except HeatLossLineError as e:
       print("refusé :", e)

Sortie réelle :

.. code-block:: text

   refusé : Ligne a deperditions : a specifier : k_insulation
   heat_loss = False : pression de sortie 3.08 bar, frottement 0.01, hauteur 1.91
   heat_loss = True : pression de sortie 3.08 bar, frottement 0.01, hauteur 1.91
   refusé : transport_delay=True n'est pas calcule avec heat_loss=True (retard et refroidissement non couples) ; transport_delay_s reste publie

* **Hauteur** : elle compte avec ou sans pertes thermiques, depuis la version 202612100015. Avant,
  ``heat_loss = True`` l'ignorait sans message.
* **Conduite verticale : saisissez** ``h_out``. Sans lui, l'échange extérieur est celui d'un tube
  horizontal, et un avertissement le rappelle. Les 10 W/(m²·K) de l'exemple sont une hypothèse.
* **Pertes et retard de transport ne se combinent pas.** Pour un départ qui varie, voir
  :doc:`../013-simulation-temporelle/retards_mesure`.
* **Aucune alerte de condensation.** ``RH_amb`` ne déclenche rien : de 10 à 90 %, la
  surface bouge de moins de 0,01 K. Comparer soi-même ``T_surface_C`` au point de rosée.

.. _validation_conduite_crane_cengel:

Validation chiffrée : Crane 7-10 et Çengel 3-8
----------------------------------------------

**Crane 7-10 — le montage.** Vapeur à **600 psig et 850 °F** (42,38 bar,
454,4 °C), **90 000 lb/h**, dans **400 ft de 6" Sch 80** horizontal
(d = 5,761 in). Le modèle reçoit ces données et l'acier du commerce
(ε = 0,046 mm) ; il calcule tout le reste.

.. list-table:: Crane TP-410, exemple 7-10, contre le modèle
   :header-rows: 1
   :widths: 30 22 20 28

   * - Grandeur
     - Publié
     - Modèle
     - Écart
   * - Volume massique v̄ (ft³/lb)
     - 1,430 (exemple) ; **1,2169** (table A-18, même édition)
     - **1,2157** (CoolProp)
     - **−0,10 %** sur la table ; l'exemple est à +17,5 % de sa propre table
   * - Reynolds
     - 3,65 × 10⁶
     - **3 688 326**
     - **+1,0 %**
   * - Facteur de frottement f
     - 0,015 (forfait, table A-26)
     - **0,0154** (Colebrook)
     - +2,3 %
   * - ΔP de la conduite, f = 0,015, v̄ de la table
     - 31,31 psi (méthode de Crane)
     - **32,00 psi**
     - **+2,2 %**
   * - ΔP de la conduite, même f que le modèle
     - 32,03 psi (méthode de Crane)
     - **32,00 psi**
     - **−0,09 %**
   * - ΔP total, conduite + accessoires (ΣK = 16)
     - 47,1 psi publiés (v̄ = 1,430) ; 40,1 psi avec la table
     - hors du périmètre de la classe
     - —

**Ce que les chiffres disent.**

* Le **Reynolds** est retrouvé à **1,0 %** : la vitesse, la masse volumique et la
  viscosité de la vapeur sont justes ensemble.
* À **même facteur de frottement**, la perte de charge de la conduite tombe à
  **0,09 %** de la méthode de Crane : la classe applique correctement la formule.
  Les **2,2 %** qui restent avec le f forfaitaire viennent du seul f (Colebrook
  calcule 0,0154 là où l'exemple lit 0,015 sur une table).
* Les **47,1 psi publiés ne sont pas atteignables**, et c'est la source qui le
  dit : ils comptent les accessoires (ΣK = 16 dont 12,5 pour la conduite) et un
  volume massique de 1,430 ft³/lb que la table A-18 de la même édition contredit
  (1,217). L'écart est **documenté dans le test**, pas corrigé dans le modèle.

**Çengel & Ghajar 3-8 — le montage.** Vapeur à **320 °C**, tube en fonte
Ø 5 / 5,5 cm (k = 80 W/m·K), **3 cm de laine de verre** (k = 0,05), films
h₁ = 60 et h₂ = 18 W/m²·K (combiné), ambiance **5 °C**, 1 m de ligne.

.. list-table:: Çengel & Ghajar, exemple 3-8, contre le modèle
   :header-rows: 1
   :widths: 34 22 22 22

   * - Grandeur
     - Publié
     - Modèle
     - Écart
   * - Déperdition par mètre
     - 121 W/m
     - **120,79 W/m**
     - **−0,18 %**
   * - Résistance totale
     - 2,61 K/W
     - **2,6079 K/W**
     - −0,08 %
   * - Chute de température dans l'isolant
     - 284 °C
     - **283,6 °C**
     - −0,4 K

**Ce que les chiffres disent.** Les trois grandeurs sont justes à l'**arrondi du
livre** près : 121 W/m et 2,61 K/W sont imprimés à trois chiffres. La chaîne
complète — film intérieur, tube, isolant, surface extérieure — est donc
reproduite, et la quasi-totalité de la chute de température se fait bien dans
l'isolant (283,6 °C sur 315 °C).

**Conclusion.** La perte de charge en vapeur est validée sur Crane 7-10 à
**0,09 %** à facteur de frottement égal, et le Reynolds à **1,0 %** ; l'écart
au chiffre publié (47,1 psi) est une incohérence **de la source**, chiffrée
(+17,5 % sur v̄) et verrouillée par un test. La déperdition d'une ligne
calorifugée est validée sur Çengel 3-8 à **0,18 %**. Ce que ces deux cas ne
couvrent pas : la convection naturelle extérieure d'une ligne **nue** (voir les
pièges de :ref:`ligne_vapeur_steamline`), et la vapeur humide, validée
séparément sur Perry (éq. 6-134).
