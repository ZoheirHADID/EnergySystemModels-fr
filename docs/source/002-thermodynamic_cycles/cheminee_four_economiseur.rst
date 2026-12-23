Cheminée, four industriel et économiseur à condensation
=======================================================

À quoi ça sert
--------------

Trois paquets suivent les fumées, du brûleur à la sortie de toit :
``ThermodynamicCycles.IndustrialFurnace`` (four), ``ThermodynamicCycles.CondensingEconomizer``
(récupération sur les fumées) et ``ThermodynamicCycles.Chimney`` (évacuation). Partez de
votre question :

.. list-table::
   :header-rows: 1
   :widths: 62 38

   * - Votre question
     - Classe
   * - Ma cheminée existe : aspire-t-elle assez ?
     - ``Chimney``
   * - Quel diamètre, quelle hauteur ou quel ventilateur ?
     - ``ChimneyDesign``
   * - Mon four existe : quel rendement, où part l'énergie ?
     - ``IndustrialFurnace``
   * - Quel combustible et quels brûleurs pour une production visée ?
     - ``IndustrialFurnaceDesign``
   * - Combien récupérer en condensant l'eau des fumées ?
     - ``CondensingEconomizer``

Débits en kg/s, puissances en W, températures en °C, longueurs en m, pressions en Pa.
Les rendements du four sont exprimés sur **PCS**.

Exemple
-------

Une cheminée de 30 m et 600 mm évacue les fumées d'un appareil au gaz de 3 MW :

.. code-block:: python

   from ThermodynamicCycles.Chimney import Chimney

   # Appareil au gaz naturel, 3 MW entrants, 5,3 % de CO2 dans les fumées sèches
   M = Chimney.fumees_par_MJ("gaz_naturel", 5.3)      # kg de fumées par MJ
   che = Chimney.Object()
   che.F_fumees_kg_s = 3.0 * M                        # 3 MJ/s
   che.T_fumees_degC, che.T_air_degC = 180.0, 15.0    # température MOYENNE des fumées
   che.H_m, che.d_m = 30.0, 0.600
   che.kf = 2.5                                       # accidents : entrée, tés, coudes, chapeau
   che.calculate()
   print(f"fumées : {M:.3f} kg/MJ, {che.F_fumees_kg_s:.2f} kg/s, {che.V_m_s:.1f} m/s")
   print(f"tirage théorique {che.Dt_Pa:.1f} Pa, pertes {che.dp_Pa:.1f} Pa")
   print(f"dépression disponible {che.Da_Pa:.1f} Pa")

Sortie réelle :

.. code-block:: text

   fumées : 0.661 kg/MJ, 1.98 kg/s, 9.0 m/s
   tirage théorique 131.1 Pa, pertes 131.2 Pa
   dépression disponible -0.1 Pa

La dépression disponible est nulle : à ce débit, la cheminée compense tout juste ses
propres pertes. Si l'appareil demande une dépression, agrandissez la cheminée ou ajoutez
un ventilateur. Une valeur positive signifie que la cheminée aspire ; une valeur
négative, que l'appareil ou un ventilateur doit pousser.

Bilan d'un four de réchauffage d'acier, 6 t/h de 40 à 1 340 °C, au fioul :

.. code-block:: python

   from ThermodynamicCycles.IndustrialFurnace import IndustrialFurnace

   KCAL = 4186.8                                      # J
   four = IndustrialFurnace.Object()
   four.F_combustible_kg_s = 368.0 / 3600             # fioul mesuré
   four.F_charge_kg_s, four.cp_charge = 6000.0 / 3600, 0.12 * KCAL
   four.T_charge_entree_degC, four.T_charge_sortie_degC = 40.0, 1340.0
   four.PCS_J_kg = 10000 * KCAL
   four.air_theorique, four.H2, four.humidite = 14.0, 0.1123, 0.15   # kg par kg de fioul
   four.O2_pct, four.T_fumees_degC = 12.0, 750.0      # après le récupérateur
   four.T_four_degC, four.T_amb_degC = 1340.0, 40.0
   four.ouvertures = [(1.0, 0.71)]                    # (m2, facteur de forme)
   four.parois = [(70.18, 122.0, 1456.1),             # (m2, °C, W/m2)
                  (12.6, 80.0, 860.6)]                # seconde zone, moins chaude
   four.calculate()
   print(f"combustible {four.Q_combustible_W / 1000:.0f} kW PCS, charge {four.Q_utile_W / 1000:.0f} kW")
   for poste, part in four.pertes.items():
       print(f"  {poste:14s} {part:6.1%}")
   print(f"rendement direct {four.rendement_direct:.1%}, indirect {four.rendement_indirect:.1%}")
   print(f"écart {100 * four.ecart_bilan:.1f} points")

Sortie réelle :

.. code-block:: text

   combustible 4280 kW PCS, charge 1089 kW
     fumees          57.4%
     humidite         1.4%
     eau_hydrogene    9.1%
     ouvertures       5.1%
     parois           2.6%
   rendement direct 25.4%, indirect 24.4%
   écart 1.0 points

Les fumées emportent 57 % du combustible : c'est le premier poste à traiter. Le
rendement direct vient de la charge chauffée, l'indirect de la somme des pertes. Leur
écart regroupe les erreurs de mesure et les pertes non comptées ; s'il dépasse quelques
points, vérifiez les mesures avant de conclure.

Économiseur à condensation, 1 kg/s de fumées de gaz naturel refroidies de 150 à 35 °C :

.. code-block:: python

   from CoolProp.CoolProp import PropsSI
   from ThermodynamicCycles.CondensingEconomizer import CondensingEconomizer

   # Méthane brûlé avec 15 % d'excès d'air : moles par mole de CH4, ramenées à une somme de 1
   moles = {"CO2": 1.0, "H2O": 2.0, "O2": 0.3, "N2": 2.3 * 3.76}
   total = sum(moles.values())

   eco = CondensingEconomizer.Object()
   eco.F_fumees_kg_s = 1.0
   eco.composition = {gaz: n / total for gaz, n in moles.items()}
   eco.T_fumees_entree_degC, eco.T_fumees_sortie_degC = 150.0, 35.0
   eco.Inlet.fluid, eco.Inlet.F, eco.Inlet.P = "Water", 3.0, 3e5
   eco.Inlet.h = PropsSI("H", "P", 3e5, "T", 15 + 273.15, "Water")
   eco.calculate()

   T_eau = PropsSI("T", "P", eco.Outlet.P, "H", eco.Outlet.h, "Water") - 273.15
   print(f"point de rosée {eco.T_rosee_degC:.1f} °C")
   print(f"puissance {eco.Q_W / 1000:.0f} kW, dont {eco.Q_latent_W / 1000:.0f} kW de condensation")
   print(f"condensat {eco.condensat_kg_s * 3600:.0f} kg/h, {eco.fraction_condensee:.0%} de la vapeur")
   print(f"eau : 15 -> {T_eau:.1f} °C, pincement {eco.pincement_K:.1f} K")

Sortie réelle :

.. code-block:: text

   point de rosée 56.5 °C
   puissance 314 kW, dont 188 kW de condensation
   condensat 276 kg/h, 71% de la vapeur
   eau : 15 -> 40.0 °C, pincement 20.0 K

La condensation fournit ici 60 % de la puissance.

Paramètres à personnaliser
--------------------------

``Chimney.Object`` et ``ChimneyDesign.Object``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Attribut
     - Rôle
   * - ``F_fumees_kg_s``
     - débit de fumées. ``Chimney.fumees_par_MJ(combustible, CO2_pct)`` donne les kg par MJ
       brûlé pour ``"gaz_naturel"``, ``"GPL"``, ``"fioul_domestique"``, ``"fioul_lourd"``,
       ``"charbon_bitumineux"`` et ``"bois"`` ; CO₂ en % sur fumées sèches.
   * - ``T_fumees_degC``, ``T_air_degC``
     - température **moyenne** des fumées dans la cheminée ; air extérieur (15 °C par défaut).
   * - ``B_Pa``
     - pression atmosphérique locale (101 325 Pa par défaut). Corrigez-la en altitude.
   * - ``H_m``, ``d_m``
     - hauteur au-dessus du raccordement et diamètre intérieur.
   * - ``L_raccordement_m``, ``kf``
     - longueur du conduit de raccordement et somme des pertes des accidents (0 par défaut).
   * - ``F``
     - coefficient de frottement, 0,033 par défaut.
   * - ``Cu``, ``Db_Pa``
     - ``Chimney`` seul : multiplicateur de l'écart à l'ambiance si ``T_fumees_degC`` est la
       température d'entrée (1 par défaut) ; surpression d'un ventilateur (0 par défaut).
   * - ``mu_Pa_s``
     - ``Chimney`` seul : viscosité des fumées, exigée avec ``F = None`` (frottement calculé
       par le nombre de Reynolds).
   * - ``rho_fumees``, ``rho_air``
     - ``Chimney`` seul : masses volumiques imposées (kg/m³), à la place de celle de l'air à
       la même température.
   * - ``inconnue``
     - ``ChimneyDesign`` seul : ``"diametre"`` (par défaut, donnez ``H_m``), ``"hauteur"``
       (donnez ``d_m``) ou ``"surpression"`` (donnez les deux).
   * - ``Da_requis_Pa``
     - ``ChimneyDesign`` seul : dépression exigée par l'appareil ; négative s'il pousse
       (0 par défaut).

``IndustrialFurnace.Object`` et ``IndustrialFurnaceDesign.Object``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Attribut
     - Rôle
   * - ``F_combustible_kg_s``
     - ``IndustrialFurnace`` seul : débit de combustible mesuré. En dimensionnement, c'est un
       résultat : ``F_combustible_calcule_kg_s``.
   * - ``F_charge_kg_s``, ``cp_charge``
     - débit de charge et chaleur massique **moyenne** (J/(kg·K)) entre l'entrée et la sortie.
   * - ``T_charge_entree_degC``, ``T_charge_sortie_degC``
     - températures de la charge.
   * - ``PCS_J_kg``, ``air_theorique``
     - PCS (J/kg) et air théorique (kg d'air par kg de combustible).
   * - ``H2``, ``humidite``
     - hydrogène et eau du combustible, en **fraction** massique (0,1123 et non 11,23).
   * - ``O2_pct``
     - oxygène des fumées (%), qui fixe l'excès d'air.
   * - ``T_fumees_degC``
     - fumées, mesurées **après** le récupérateur.
   * - ``T_four_degC``, ``T_amb_degC``
     - four et ambiance (25 °C par défaut).
   * - ``ouvertures``, ``emissivite``
     - liste de couples (aire en m², facteur de forme entre 0 et 1) et émissivité (0,8 par
       défaut). Le facteur de forme se lit sur la figure 4.13 de la source.
   * - ``parois``
     - liste de triplets (aire en m², température de surface, flux en W/m²). Avec ``None`` à la
       place du flux, la classe l'estime d'après la température, jusqu'à 200 °C.

``CondensingEconomizer.Object``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

L'eau à chauffer entre par ``Inlet`` et sort par ``Outlet``.

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Attribut
     - Rôle
   * - ``F_fumees_kg_s``
     - débit de fumées humides.
   * - ``composition``
     - fractions molaires **humides**, de somme 1 : ``{"CO2": …, "H2O": …, "O2": …, "N2": …}``.
   * - ``T_fumees_entree_degC``, ``T_fumees_sortie_degC``
     - entrée, et sortie **imposée** : c'est la consigne.
   * - ``P_fumees_Pa``
     - pression absolue des fumées (101 325 Pa par défaut).

Résultats : ``Q_W``, ``Q_latent_W``, ``condensat_kg_s``, ``fraction_condensee``,
``T_rosee_degC`` et ``pincement_K``.

Variante : dimensionner la cheminée
-----------------------------------

.. code-block:: python

   from ThermodynamicCycles.Chimney import Chimney, ChimneyDesign

   def etude(**donnees):
       c = ChimneyDesign.Object()
       c.F_fumees_kg_s, c.T_fumees_degC, c.kf = 1.983, 180.0, 2.5
       for nom, valeur in donnees.items():
           setattr(c, nom, valeur)
       c.calculate()
       return c

   # variante : la chaudière demande 20 Pa de dépression, que faut-il ?
   d = etude(inconnue="diametre", H_m=30.0, Da_requis_Pa=20.0)
   print(f"30 m de haut  : diamètre {d.d_calcule_m * 1000:.0f} mm, {d.V_m_s:.1f} m/s")
   h = etude(inconnue="hauteur", d_m=0.700, Da_requis_Pa=20.0)
   print(f"700 mm        : hauteur {h.H_calculee_m:.1f} m, {h.V_m_s:.1f} m/s")
   s = etude(inconnue="surpression", H_m=15.0, d_m=0.500, Da_requis_Pa=20.0)
   print(f"15 m, 500 mm  : ventilateur {s.Db_Pa:.0f} Pa aux fumées, {s.Db_air_ambiant_Pa:.0f} Pa à l'air ambiant")

   # Relecture avec le diamètre commercial
   c = Chimney.Object()
   c.F_fumees_kg_s, c.T_fumees_degC, c.kf, c.H_m, c.d_m = 1.983, 180.0, 2.5, 30.0, 0.650
   c.calculate()
   print(f"650 mm retenu : {c.Da_Pa:.1f} Pa disponibles")

   for cas in (dict(H_m=5.0, Da_requis_Pa=50.0), dict(inconnue="hauteur", d_m=0.40)):
       try:
           etude(**cas)
       except ValueError as e:
           print("refusé :", e)

Sortie réelle :

.. code-block:: text

   30 m de haut  : diamètre 623 mm, 8.4 m/s
   700 mm        : hauteur 17.6 m, 6.6 m/s
   15 m, 500 mm  : ventilateur 183 Pa aux fumées, 288 Pa à l'air ambiant
   650 mm retenu : 38.8 Pa disponibles
   refusé : tirage de 21.8 Pa sous la dépression exigée : aucune section ne suffit, augmenter la hauteur
   refusé : le frottement croît plus vite que le tirage : augmenter le diamètre

Prenez le diamètre commercial au-dessus du diamètre calculé, puis relisez le tirage avec
``Chimney``. Pour choisir le ventilateur sur sa courbe, tracée pour l'air ambiant,
utilisez la seconde surpression.

Variante : le tirage selon la saison
------------------------------------

.. code-block:: python

   from ThermodynamicCycles.Chimney import Chimney

   # variante : même cheminée, autre saison
   che = Chimney.Object()
   che.F_fumees_kg_s, che.T_fumees_degC = 1.983, 180.0
   che.H_m, che.d_m, che.kf = 30.0, 0.650, 2.5
   for T in (-10.0, 15.0, 35.0):
       che.T_air_degC = T
       che.calculate()
       print(f"air à {T:.0f} °C : tirage {che.Dt_Pa:.0f} Pa, disponible {che.Da_Pa:.0f} Pa")

Sortie réelle :

.. code-block:: text

   air à -10 °C : tirage 165 Pa, disponible 73 Pa
   air à 15 °C : tirage 131 Pa, disponible 39 Pa
   air à 35 °C : tirage 108 Pa, disponible 15 Pa

Le tirage baisse quand il fait chaud. Dimensionnez avec la température extérieure la plus
élevée où l'appareil fonctionne.

Variante : économiser le combustible du four
--------------------------------------------

.. code-block:: python

   from ThermodynamicCycles.IndustrialFurnace import IndustrialFurnaceDesign

   four = IndustrialFurnaceDesign.Object()
   four.F_charge_kg_s, four.cp_charge = 6000.0 / 3600, 502.4
   four.T_charge_entree_degC, four.T_charge_sortie_degC = 40.0, 1340.0
   four.PCS_J_kg, four.air_theorique, four.H2, four.humidite = 41.868e6, 14.0, 0.1123, 0.15
   four.T_four_degC, four.T_amb_degC = 1340.0, 40.0
   four.ouvertures = [(1.0, 0.71)]
   four.parois = [(70.18, 122.0, 1456.1), (12.6, 80.0, 860.6)]

   # variante : régler la combustion, puis récupérer davantage sur les fumées
   for O2, Tf in ((12.0, 750.0), (5.0, 750.0), (3.0, 750.0), (3.0, 450.0), (19.0, 750.0)):
       four.O2_pct, four.T_fumees_degC = O2, Tf
       try:
           four.calculate()
           print(f"O2 {O2:4.1f} %, fumées {Tf:.0f} °C : {four.F_combustible_calcule_kg_s * 3600:.0f} kg/h, "
                 f"brûleurs {four.P_bruleurs_W / 1e6:.2f} MW, rendement {four.rendement:.1%}")
       except ValueError as e:
           print(f"O2 {O2:4.1f} %, fumées {Tf:.0f} °C refusé :", e)

Sortie réelle :

.. code-block:: text

   O2 12.0 %, fumées 750 °C : 380 kg/h, brûleurs 4.42 MW, rendement 24.7%
   O2  5.0 %, fumées 750 °C : 216 kg/h, brûleurs 2.51 MW, rendement 43.3%
   O2  3.0 %, fumées 750 °C : 203 kg/h, brûleurs 2.37 MW, rendement 46.0%
   O2  3.0 %, fumées 450 °C : 165 kg/h, brûleurs 1.92 MW, rendement 56.8%
   O2 19.0 %, fumées 750 °C refusé : les fumées emportent tout le PCS : baisser O2 ou leur température

Ramener l'oxygène de 12 à 3 % réduit ici la consommation de près de moitié. Commencez par
ce réglage : il précède tout investissement dans un récupérateur. Le calcul garde la
même température de fumées ; sur le four réel, mesurez-la de nouveau après réglage.

Variante : la température de retour d'eau
-----------------------------------------

.. code-block:: python

   from CoolProp.CoolProp import PropsSI
   from ThermodynamicCycles.CondensingEconomizer import CondensingEconomizer

   moles = {"CO2": 1.0, "H2O": 2.0, "O2": 0.3, "N2": 2.3 * 3.76}
   total = sum(moles.values())

   def essai(T_eau, T_sortie, F_eau):
       eco = CondensingEconomizer.Object()
       eco.F_fumees_kg_s, eco.T_fumees_entree_degC, eco.T_fumees_sortie_degC = 1.0, 150.0, T_sortie
       eco.composition = {gaz: n / total for gaz, n in moles.items()}
       eco.Inlet.fluid, eco.Inlet.F, eco.Inlet.P = "Water", F_eau, 3e5
       eco.Inlet.h = PropsSI("H", "P", 3e5, "T", T_eau + 273.15, "Water")
       eco.calculate()
       return eco

   # variante : le retour d'eau décide de la condensation
   for T_eau, T_sortie, F_eau in ((15, 35, 3.0), (30, 40, 3.0), (45, 55, 3.0), (60, 70, 3.0),
                                  (40, 35, 3.0), (15, 35, 1.0)):
       cas = f"eau {T_eau} °C, {F_eau:.0f} kg/s, fumées à {T_sortie} °C"
       try:
           eco = essai(T_eau, T_sortie, F_eau)
           print(f"{cas} : {eco.Q_W / 1000:.0f} kW, {eco.fraction_condensee:.0%} condensé, "
                 f"pincement {eco.pincement_K:.1f} K")
       except ValueError as e:
           print(f"{cas} refusé :", e)

Sortie réelle :

.. code-block:: text

   eau 15 °C, 3 kg/s, fumées à 35 °C : 314 kW, 71% condensé, pincement 20.0 K
   eau 30 °C, 3 kg/s, fumées à 40 °C : 282 kW, 61% condensé, pincement 10.0 K
   eau 45 °C, 3 kg/s, fumées à 55 °C : 128 kW, 8% condensé, pincement 10.0 K
   eau 60 °C, 3 kg/s, fumées à 70 °C : 89 kW, 0% condensé, pincement 10.0 K
   eau 40 °C, 3 kg/s, fumées à 35 °C refusé : croisement de 5.0 K : relever la sortie des fumées ou le débit d'eau
   eau 15 °C, 1 kg/s, fumées à 35 °C refusé : croisement de 7.5 K : relever la sortie des fumées ou le débit d'eau

Sous 56,5 °C, l'eau des fumées condense. Avec un retour à 60 °C, il n'y a aucune
condensation et la puissance est divisée par plus de trois. Alimentez l'économiseur avec
l'eau la plus froide du site : appoint, eau chaude sanitaire ou retour basse température.
Les deux refus ont des causes différentes : eau plus chaude que la sortie demandée, puis
débit d'eau trop faible.

Variante : la cheminée après l'économiseur
------------------------------------------

Des fumées froides tirent mal. Vérifiez la cheminée avant de poser un économiseur :

.. code-block:: python

   from ThermodynamicCycles.Chimney import ChimneyDesign

   # variante : les mêmes 1,98 kg/s de fumées, à 180 °C puis à 40 °C après un économiseur à condensation
   for T in (180.0, 40.0):
       c = ChimneyDesign.Object()
       c.inconnue, c.H_m, c.d_m = "surpression", 30.0, 0.600
       c.F_fumees_kg_s, c.T_fumees_degC, c.kf = 1.983, T, 2.5
       c.calculate()
       print(f"{T:.0f} °C : tirage {c.Dt_Pa:.0f} Pa, pertes {c.dp_Pa:.0f} Pa, ventilateur {c.Db_Pa:.0f} Pa")

Sortie réelle :

.. code-block:: text

   180 °C : tirage 131 Pa, pertes 131 Pa, ventilateur 0 Pa
   40 °C : tirage 29 Pa, pertes 91 Pa, ventilateur 62 Pa

Le tirage naturel ne suffit plus : il faut un ventilateur. Le calcul garde le débit de
fumées inchangé, donc sans déduire le condensat.

Pièges
------

- **Température moyenne des fumées.** ``T_fumees_degC`` n'est pas la température de sortie
  de chaudière. Si vous n'avez que celle-ci, donnez ``Cu``, à lire sur la figure 3 du
  chapitre ASHRAE ; la classe ne le calcule pas.
- **Tirage négatif sans erreur.** ``Chimney`` calcule aussi une cheminée qui refoule :
  lisez le signe de ``Da_Pa``.
- **Accidents oubliés.** ``kf`` vaut 0 par défaut, ce qui surestime le tirage disponible.
- **Frottement en dimensionnement.** ``ChimneyDesign`` exige un nombre pour ``F`` : le
  calcul par Reynolds (``F = None``) n'existe que dans ``Chimney``.
- **Vent, condensation dans le conduit, dispersion du panache** : non traités. La hauteur
  calculée est celle du tirage, pas la hauteur réglementaire de rejet.
- **Récupérateur du four.** Mesurez les fumées après lui. Avant, vous compteriez comme
  perdue une chaleur qui revient au four par l'air préchauffé.
- **Flux de paroi.** La formule simplifiée peut sous-estimer la perte (jusqu'à 35 % dans
  l'exemple du four, voir plus bas) : préférez un flux mesuré.
- **Four en régime permanent.** Ni mise en chauffe, ni chaleur stockée dans la maçonnerie,
  ni calamine, ni supports, ni imbrûlés.
- **Fumées déjà sous le point de rosée à l'entrée.** ``condensat_kg_s`` ne compte que l'eau
  condensée dans l'échangeur, pas celle qui est déjà liquide à l'entrée.
- **Surface d'échange non calculée.** La sortie des fumées est imposée : ``pincement_K``
  dit si elle est possible en contre-courant, pas quelle surface il faut.
- **Rosée acide non traitée.** Avec un combustible soufré, l'acide condense au-dessus du
  point de rosée de l'eau.
- **Après un refus**, tous les résultats valent ``None`` : corrigez la donnée et relancez
  ``calculate()``.

Validation
----------

Cheminée : test ``test/Reference/test_ashrae_2008_cheminee.py``, contre ASHRAE Handbook,
HVAC Systems and Equipment 2008 (SI), chapitre 34, et Ganapathy 2003.

.. list-table::
   :header-rows: 1
   :widths: 52 24 24

   * - Grandeur
     - Calculé
     - Publié
   * - Ex. 1 p. 34.12 (gaz, 600 mm, 30 m) : tirage théorique
     - 131,1
     - 131 Pa
   * - Même exemple : vitesse et débit-volume
     - 9,01 ; 2,548
     - 9,01 m/s ; 2,55 m³/s
   * - Ex. 2 p. 34.13 (incinérateur, 2 400 m), 460 mm : pertes de charge
     - 241,9
     - 243 Pa
   * - Ex. 2 p. 34.14, 610 mm : pertes de charge
     - 82,9
     - 83,0 Pa
   * - Ex. 2 p. 34.15 : hauteur en 610 mm
     - 9,43
     - 9,464 m
   * - Ex. 3 p. 34.15 (deux chaudières au fioul) : diamètres
     - 275,4 ; 263,7 ; 362,6
     - 276 ; 264 ; 364 mm
   * - Ex. 4 p. 34.16 (six chaudières au gaz) : diamètres
     - 544,5 ; 688,0 ; 672,0
     - 547 ; 691 ; 675 mm
   * - Ex. 5 p. 34.16 : surpression aux fumées et à l'air ambiant
     - 92,4 ; 145,3
     - 93 ; 146 Pa
   * - Ex. 6 p. 34.17 : surpression aux fumées et à l'air ambiant
     - 49,9 ; 78,5
     - 51,1 ; 80,4 Pa
   * - Ganapathy, Q7.35 (48 in, 50 ft) : tirage net
     - 0,238
     - 0,237 in d'eau

Four : test ``test/Reference/test_bee_four_rechauffage.py``, contre Bureau of Energy
Efficiency, *Energy Efficiency in Thermal Utilities*, chapitre 4, p. 99 à 104 (four de
l'exemple ci-dessus), et chapitre 5, p. 127 et 128, pour la formule de paroi.

.. list-table::
   :header-rows: 1
   :widths: 52 24 24

   * - Grandeur
     - Calculé
     - Publié
   * - Pertes par les fumées
     - 57,37
     - 57,29 %
   * - Humidité du combustible ; eau de l'hydrogène
     - 1,36 ; 9,13
     - 1,36 ; 9,13 %
   * - Parois, avec les flux de la source
     - 2,64
     - 2,64 %
   * - Ouvertures
     - 5,09
     - 5,56 %
   * - Rendement direct ; indirect
     - 25,43 ; 24,42
     - 25,43 ; 24,02 %
   * - Fioul nécessaire (``IndustrialFurnaceDesign``)
     - 379,7
     - 368 kg/h mesurés
   * - Formule de paroi, à 170 et 65 °C
     - 2 501 ; 480
     - 2 500 ; 480 kcal/(h·m²)

Économiseur : test ``test/Reference/test_cengel_condensation_fumees.py``, contre Çengel et
Boles, *Thermodynamics*, corrigé de la 7e édition, chapitre 15, et Taplin 2014, p. 236.

.. list-table::
   :header-rows: 1
   :widths: 52 24 24

   * - Grandeur
     - Calculé
     - Publié
   * - Points de rosée, problèmes 15-57, 15-65 et 15-66
     - 46,10 ; 41,60 ; 56,38
     - 46,1 ; 41,5 ; 56,2 °C
   * - Taplin : gaz naturel, 10 % d'excès d'air, point de rosée
     - 57,4
     - 58,3 °C
   * - Problème 15-31 : part de l'eau condensée à 25 °C
     - 83,6
     - 83,6 %
   * - Problème 15-65 : eau condensée à 25 °C, par kmol de propane
     - 2,502
     - 2,5 kmol
   * - Problème 15-66 : chaleur sensible pour 65 K, par kmol de combustible
     - 33 744
     - 33 946 kJ

Écarts expliqués
~~~~~~~~~~~~~~~~

- **Hauteur en 460 mm, exemple 2 d'ASHRAE.** La source juge ce diamètre impossible quelle
  que soit la hauteur, car elle rapporte à la longueur toutes les pertes, tés compris.
  Avec ses propres équations, 67 m suffisent.
- **Surpression de l'exemple 6.** La source lit 4,3 Pa/m sur sa table 6 ; l'équation 7
  donne 4,37.
- **Ouvertures du four.** La source lit 36 kcal/(cm²·h) sur un abaque. Le corps noir en
  émet 33,0 à 1 340 °C.
- **Formule de paroi.** Elle donne 1 156 et 480 kcal/(h·m²) là où l'exemple du four lit
  1 252 et 740 sur la figure 4.26.
- **Fioul nécessaire.** Les 3,2 % d'écart viennent de la différence entre les rendements
  direct et indirect de la source.

Ce qui n'est pas validé
~~~~~~~~~~~~~~~~~~~~~~~

- **Puissance d'un économiseur complet** : comparée à aucun exemple publié. Point de rosée,
  quantité condensée, chaleur latente et chaleur sensible sont validés séparément. Le
  contrôle du pincement n'a pas non plus de référence publiée.
- **Gains du four** (oxygène, récupération) : seul le point à 12 % d'oxygène et 750 °C
  est comparé à la source.
- **Cheminée après économiseur** : aucun exemple publié à 40 °C.

Dans PyqtSimulator
------------------

Cinq nœuds reprennent ces classes :

- « Cheminée (tirage) » et « Cheminée (dimensionnement) » ;
- « Four industriel (bilan) » et « Four industriel (puissance des brûleurs) » ;
- « Économiseur à condensation », dont l'entrée et la sortie d'eau se raccordent.

Les quatre premiers sont préremplis avec les cas publiés d'ASHRAE et du BEE. Les données
de l'économiseur sont celles de l'exemple ci-dessus, pas un cas publié.

Deux exemples sont prêts à calculer dans *File > Exemples > Composants et utilités* :
*Cheminee - tirage et hauteur (ASHRAE S&E 2008 ch. 34)* et *Four industriel - bilan (BEE
ch. 4)*. Aucun ne contient l'économiseur.

Voir aussi
----------

- :doc:`centrale_vapeur` — chaudière, dégazeur et condenseur de turbine ;
- :doc:`ng_boiler_efficiency` — rendement d'une chaudière au gaz naturel ;
- :doc:`chaudiere_fioul` — chaudière au fioul ;
- :doc:`chaudiere_biomasse` — chaudière à combustible solide ;
- :doc:`../005-aeraulic/ventilateur` — ventilateurs.
