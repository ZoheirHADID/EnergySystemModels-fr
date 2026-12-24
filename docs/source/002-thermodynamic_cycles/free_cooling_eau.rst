.. _free-cooling-eau:

Free-cooling à eau : heures sans groupe froid et économie
=========================================================

Pour produire l'eau glacée avec la tour de refroidissement par temps froid : indiquez le climat, la charge, le départ d'eau
glacée, l'échangeur et la tour. ``ThermodynamicCycles.CoolingTower.WatersideEconomizer`` donne la température humide limite,
les heures de groupe arrêté, l'économie d'électricité et, avec les prix, le temps de retour.

.. math::

   T_{h,lim} = T_{départ} - \Delta T_{éch} - \Delta T_{pompes} - \Delta T_{tour}, \qquad
   x = \frac{T_{retour} - (T_h + \Delta T_{éch} + \Delta T_{pompes} + \Delta T_{tour})}{T_{retour} - T_{départ}}

``T_h`` est la température humide de l'air, ``ΔT_éch`` le pincement de l'échangeur, ``ΔT_pompes`` l'échauffement de l'eau et
``ΔT_tour`` l'approche de la tour (eau froide moins température humide). ``x`` est la part de la charge couverte, entre 0 et 1.

.. list-table::
   :header-rows: 1
   :widths: 26 32 42

   * - ``mode``
     - Sous la limite
     - Au-dessus de la limite
   * - ``tout ou rien``
     - groupe arrêté, ``x`` = 1
     - le groupe reprend toute la charge
   * - ``prérefroidissement``
     - groupe arrêté, ``x`` = 1
     - l'échangeur, en série avant le groupe, refroidit le retour d'eau glacée : ``x`` suit l'équation

Côté électricité, le groupe évité vaut ``x`` × charge / COP. On en retire les pompes ajoutées et le supplément du ventilateur
de tour, dont la puissance varie comme l'inverse de l'écart entre l'eau froide et la température humide.

Premier calcul : 400 tons, charge presque constante
---------------------------------------------------

Donnez les heures par classe de température humide, et une charge par classe dans le même ordre. Le livre est en unités
américaines : les saisies sont converties en °C, K et kW.

.. code-block:: python

    from ThermodynamicCycles.CoolingTower.WatersideEconomizer import Object as FreeCooling

    TON = 3.516853                         # kW de froid par ton
    def C(f):
        return (f - 32) / 1.8              # °F -> °C

    # Doty (2016), fig. 9-15, p. 306-308 du PDF : heures par an, température humide (°F), charge (tons)
    classes = [(36, 57.7, 400), (99, 57.3, 396), (270, 56.9, 392), (335, 56, 388), (360, 54, 384), (353, 51.4, 380),
               (460, 48.5, 376), (384, 45, 372), (372, 40.8, 368), (380, 37.3, 364), (325, 34, 360), (398, 30.8, 356),
               (295, 27.5, 352), (245, 23.9, 348), (153, 20.4, 344), (101, 15.3, 340), (83, 10.7, 336), (51, 6, 332),
               (30, 1.3, 328), (8, -3.5, 324), (2, -8, 320)]

    site = FreeCooling()
    site.wet_bulb_table = {C(t): h for h, t, q in classes}
    site.load_kW = [q * TON for h, t, q in classes]
    site.T_supply_C = C(48)                # 8,9 °C
    site.hx_pinch_K = 2 / 1.8              # 1,1 K
    site.pump_heat_K = 1 / 1.8             # 0,6 K
    site.tower_approach_K = 7.7 / 1.8      # 4,3 K : la classe à 37,3 °F est comptée, comme dans le tableau du livre
    site.chiller_COP = TON / 0.6           # 0,6 kW/ton, soit un COP de 5,86
    site.tower_fan_ratio = 0.08 / TON      # 0,08 kW/ton
    site.tower_design_approach_K = 5.0
    site.T_condenser_C = C(70)             # 21,1 °C
    site.calculate()
    print(f"Limite : {site.wet_bulb_limit:.2f} °C humides, groupe arrêté {site.hours_full:.0f} h sur {site.hours_total:.0f}")
    print(f"Froid fourni par la tour : {site.coverage_pct:.1f} % du besoin")
    print(f"Groupe évité {site.chiller_avoided:.0f} kWh/an, ventilateur en plus {site.tower_extra:.0f} kWh/an")
    print(f"Économie : {site.savings:.0f} kWh/an, soit {site.savings_pct:.1f} %")

Sortie réelle :

.. code-block:: text

   Limite : 2.94 °C humides, groupe arrêté 2071 h sur 4740
   Froid fourni par la tour : 41.9 % du besoin
   Groupe évité 438583 kWh/an, ventilateur en plus 25480 kWh/an
   Économie : 413104 kWh/an, soit 37.5 %

Le livre publie 413 104 kWh/an. Le détail par classe est dans ``site.detail``.

Vérifier la limite avant tout
-----------------------------

Le livre annonce une limite de 37 °F, mais compte la classe à 37,3 °F. Refaites le calcul avec l'approche annoncée, 8 °F.

.. code-block:: python

    site.tower_approach_K = 8 / 1.8        # 48 - 2 - 1 - 8 = 37 °F
    site.calculate()
    print(f"Limite {site.wet_bulb_limit:.2f} °C : {site.hours_full:.0f} h, {site.savings:.0f} kWh/an")

Sortie réelle :

.. code-block:: text

   Limite 2.78 °C : 1691 h, 340000 kWh/an

Un écart de 0,17 K sur la limite retire 18 % de l'économie, car toute une classe de 380 h bascule. Avec des classes larges,
testez la limite à ± 1 K, ou saisissez une série horaire.

Soulager le groupe au-dessus de la limite
-----------------------------------------

Choisissez ``prérefroidissement`` si l'échangeur est en série avant le groupe. Le retour d'eau glacée devient obligatoire.

.. code-block:: python

    # Doty (2016), fig. 5-2, p. 143 du PDF : eau à 45/55 °F, cinq classes d'une heure
    pre = FreeCooling()
    pre.wet_bulb_table = {C(t): 1 for t in (30, 35, 40, 45, 50)}
    pre.load_kW = 100
    pre.T_supply_C, pre.T_return_C = C(45), C(55)          # 7,2 et 12,8 °C
    pre.hx_pinch_K, pre.tower_approach_K = 2 / 1.8, 8 / 1.8
    pre.chiller_COP = 5
    pre.mode = "prérefroidissement"
    pre.calculate()
    for t, part in zip(pre.detail.T_humide_C, pre.detail.part_couverte):
        print(f"{t:.1f} °C humides : {100 * part:.0f} % de la charge")
    print(pre.message)

Sortie réelle :

.. code-block:: text

   -1.1 °C humides : 100 % de la charge
   1.7 °C humides : 100 % de la charge
   4.4 °C humides : 50 % de la charge
   7.2 °C humides : 0 % de la charge
   10.0 °C humides : 0 % de la charge
   Ventilateur de tour non compté : économie surestimée.

Le livre donne 100, 50 et 0 % à 35, 40 et 45 °F humides. En ``tout ou rien``, la classe à 4,4 °C serait perdue.

Calculer l'approche de la tour
------------------------------

N'utilisez pas l'approche d'été pour l'hiver : à débits égaux, une même tour a une approche plus large par temps froid.
Calculez ``KaV/L`` avec les températures de la plaque, puis saisissez-le à la place de ``tower_approach_K``. Le ventilateur suit :
il tourne à sa puissance nominale quand la tour est à la limite de ce qu'elle peut refroidir.

.. code-block:: python

    from ThermodynamicCycles.CoolingTower.CoolingTower import merkel_demand, saturated_air_enthalpy
    from ThermodynamicCycles.CoolingTower.WatersideEconomizer import tower_approach

    # plaque de la tour : eau de 32 à 27 °C par 23 °C humides, soit 4 K d'approche ; L/G = 1
    KaV_L = merkel_demand(32, 27, saturated_air_enthalpy(23), 1.0, 4.19)
    print(f"KaV/L = {KaV_L:.3f}")
    for t in (23, 10, 5, 0):
        print(f"{t} °C humides : approche {tower_approach(t, 5, KaV_L, 1.0):.1f} K")

    # climat d'exemple : température humide (°C) et heures par an
    climat = {-4: 250, -1: 500, 2: 900, 5: 1200, 8: 1250, 11: 1200, 14: 1300, 17: 1200, 20: 960}

    def etude(**saisies):
        e = FreeCooling()
        e.wet_bulb_table, e.load_kW = climat, 500
        e.T_supply_C, e.hx_pinch_K, e.pump_heat_K = 15, 1.5, 0.3
        e.chiller_COP = 5
        e.tower_fan_ratio, e.tower_design_approach_K, e.T_condenser_C = 0.02, 4, 24
        for nom, valeur in saisies.items():
            setattr(e, nom, valeur)
        e.calculate()
        return e

    calculee = dict(tower_KaV_L=KaV_L, tower_LG=1.0, tower_range_K=5)
    for nom, tour in (("constante", dict(tower_approach_K=4)), ("calculée", calculee)):
        e = etude(**tour)
        print(f"approche {nom} : limite {e.wet_bulb_limit:.1f} °C, {e.hours_full:.0f} h, {e.savings:.0f} kWh/an")

Sortie réelle :

.. code-block:: text

   KaV/L = 1.130
   23 °C humides : approche 4.0 K
   10 °C humides : approche 7.7 K
   5 °C humides : approche 9.4 K
   0 °C humides : approche 11.3 K
   approche constante : limite 9.2 °C, 4100 h, 397772 kWh/an
   approche calculée : limite 3.1 °C, 1650 h, 158379 kWh/an

Ici, garder l'approche nominale de 4 K multiplie l'économie par 2,5. La méthode de Merkel est décrite dans
:doc:`ejecteur_tour_refroidissement`.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 34 16 50

   * - Attribut
     - Défaut
     - Rôle
   * - ``wet_bulb_table``
     - vide
     - Climat : ``{température humide °C: heures par an}``
   * - ``wet_bulb_series``
     - vide
     - Ou liste de températures humides, en °C
   * - ``dry_bulb_series``, ``humidity_series``
     - vide
     - Ou listes des températures sèches (°C) et des humidités relatives (%)
   * - ``step_hours``
     - vide (1 h)
     - Pas de temps des listes, en h
   * - ``load_kW``
     - vide
     - Charge de froid en kW : un nombre, ou une liste (Python, NumPy ou pandas) dans l'ordre du climat
   * - ``mode``
     - ``tout ou rien``
     - Ou ``prérefroidissement``
   * - ``T_supply_C``
     - vide
     - Départ d'eau glacée, en °C
   * - ``T_return_C``
     - vide
     - Retour d'eau glacée, en °C ; seulement pour le prérefroidissement
   * - ``hx_pinch_K``, ``pump_heat_K``
     - vide, 0 K
     - Pincement de l'échangeur et échauffement par les pompes
   * - ``tower_approach_K``
     - vide
     - Approche de la tour, constante
   * - ``tower_KaV_L``, ``tower_LG``, ``tower_range_K``
     - vide
     - Ou caractéristique, rapport des débits eau/air et écart de l'eau dans la tour (K)
   * - ``chiller_COP``
     - vide
     - COP du groupe, auxiliaires de tour exclus
   * - ``tower_fan_ratio``
     - vide
     - Ventilateur de tour, en kW par kW de froid ; vide = non compté
   * - ``tower_design_approach_K``, ``T_condenser_C``
     - vide
     - Avec le ventilateur : son approche nominale (K, inutile avec ``tower_KaV_L``) et l'eau de tour quand le groupe marche (°C)
   * - ``extra_pump_kW``
     - 0 kW
     - Pompes ajoutées, comptées dès que l'échangeur sert
   * - ``energy_price``, ``investment``
     - vide
     - Prix du kWh et investissement ; il faut les deux pour le temps de retour

Variante : relever le départ d'eau glacée et comparer les deux conduites. Elle reprend la fonction ``etude`` ci-dessus.

.. code-block:: python

    # variante : départ d'eau glacée et conduite, avec pompes ajoutées, prix et investissement d'exemple
    projet = dict(extra_pump_kW=6, energy_price=0.14, investment=60000)
    for depart in (12, 15, 18):
        for conduite, retour in (("tout ou rien", None), ("prérefroidissement", depart + 6)):
            e = etude(T_supply_C=depart, T_return_C=retour, mode=conduite, **calculee, **projet)
            ans = "aucun" if e.payback is None else f"{e.payback:.1f} ans"
            print(f"{depart} °C, {conduite} : arrêté {e.hours_full:.0f} h, soulagé {e.hours_partial:.0f} h, "
                  f"{e.savings:.0f} kWh/an, {e.annual_gain:.0f} EUR/an, retour {ans}")

Sortie réelle :

.. code-block:: text

   12 °C, tout ou rien : arrêté 250 h, soulagé 0 h, 22403 kWh/an, 3136 EUR/an, retour 19.1 ans
   12 °C, prérefroidissement : arrêté 250 h, soulagé 2600 h, 136742 kWh/an, 19144 EUR/an, retour 3.1 ans
   15 °C, tout ou rien : arrêté 1650 h, soulagé 0 h, 148479 kWh/an, 20787 EUR/an, retour 2.9 ans
   15 °C, prérefroidissement : arrêté 1650 h, soulagé 3650 h, 287571 kWh/an, 40260 EUR/an, retour 1.5 ans
   18 °C, tout ou rien : arrêté 2850 h, soulagé 0 h, 259896 kWh/an, 36385 EUR/an, retour 1.6 ans
   18 °C, prérefroidissement : arrêté 2850 h, soulagé 3750 h, 461218 kWh/an, 64570 EUR/an, retour 0.9 ans

Relevez d'abord le départ d'eau glacée si vos usages l'acceptent. Climat, prix et investissement sont des valeurs d'exemple,
et l'investissement est le même pour les deux conduites : remplacez-les par ceux de votre site.

Limites
-------

- **COP constant.** Un groupe consomme moins par temps froid si l'eau du condenseur est plus froide : l'économie est alors
  surestimée. Saisissez le COP d'hiver, voir :doc:`groupe_froid_charge_partielle`.
- **Échangeur non dimensionné.** Il est supposé passer toute la charge au pincement saisi. Voir :doc:`echangeur_plaques`.
- **Prérefroidissement.** L'eau de la tour va à l'échangeur bien plus froide que ``T_condenser_C`` : prévoyez une cellule ou un
  circuit pour chaque niveau de température, ou un groupe qui accepte l'eau froide.
- **Écart d'eau constant dans la tour.** L'approche calculée ne suit pas la charge.
- **Gel et eau d'appoint non traités.** Pour l'eau, voir :doc:`eau_tour_refroidissement`.
- **Pas de durée minimale de marche.** Des heures isolées ne sont pas toutes utilisables.

Dans PyqtSimulator et sur le site
---------------------------------

Nœud « Free-cooling à eau » (852). Scène « Audit - free-cooling a eau (Doty 2016) », dans
**Exemples > 10 - Audit, comptage et tarifs > Économies : froid et bâtiment** : six cas de Doty, dont la limite annoncée
et la limite réellement comptée côte à côte.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 46 22 22 10

   * - Cas (pages du PDF de Doty)
     - Publié
     - Calculé
     - Écart
   * - Fig. 9-15, p. 306-308, charge presque constante
     - 413 104 kWh/an
     - 413 104 kWh/an
     - nul
   * - Fig. 9-15, les 12 classes utiles
     - 12 valeurs
     - 12 valeurs
     - 1 kWh au plus
   * - Fig. 9-14, p. 303-305, charge liée au climat
     - 21 160 kWh/an
     - 21 160 kWh/an
     - nul
   * - Ex. B, p. 342-343, 250 tons : puissance évitée
     - 231,25 kW
     - 231,25 kW
     - nul
   * - P. 141, El Paso : limite et heures
     - 35 °F ; 1 042 h
     - 35 °F ; 1 042 h
     - nul
   * - Ex. 1, p. 797 : départ à 45 puis 55 °F
     - 2 606 puis 4 792 h
     - 2 606 puis 4 792 h
     - nul
   * - Fig. 5-2, p. 143, prérefroidissement
     - 100, 50 et 0 %
     - 100, 50 et 0 %
     - nul

- **S. Doty**, *Commercial Energy Auditing Reference Handbook*, 3e éd., The Fairmont Press, 2016, p. 141 à 143, 300 à 308,
  342-343 et 797 du PDF.
- **L. Jayamaha**, *Energy-Efficient Building Systems*, McGraw-Hill, 2007, p. 157-158 du PDF : montage de l'échangeur, sans
  cas chiffré.
- **Approche calculée** : 5,07 K pour 5,0 K publiés par Jaber et Webb (1989), à 35 °C d'eau chaude et 20 °C humides. Aucun cas
  publié ne la contrôle par temps froid.
- **Non validés par un cas publié** : le gain annuel, les pompes ajoutées et le temps de retour. Ils sont contrôlés par un
  calcul à la main dans le test.
- Test : ``test/Reference/test_vb164_free_cooling.py``.

.. warning::

   Trois erreurs à corriger en lisant Doty :

   - **Fig. 9-14 et 9-15** : la limite annoncée est 37 °F, mais la classe à 37,3 °F est comptée. Avec 37 °F, l'économie tombe
     de 413 104 à 340 000 kWh/an (−18 %) et de 21 160 à 6 554 kWh/an (−69 %).
   - **Ex. B, p. 342-343** : la puissance avant l'action est imprimée 256,5 kW ; la somme donne 256,25 kW. Le résultat du livre
     est juste.
   - **Ex. 2, p. 797** : les 4 143 h « sous 50 °F humides » à Chicago viennent de la colonne des températures sèches. Le tableau
     de la p. 1004 donne 4 869 h humides.

Voir aussi
----------

- :doc:`eau_tour_refroidissement` : appoint, purge et coût de l'eau de la tour ;
- :doc:`ejecteur_tour_refroidissement` : température d'eau froide et taille de la tour, méthode de Merkel ;
- :doc:`stockage_glace` : produire le froid la nuit pour réduire la pointe ;
- :doc:`../010-achat-energie/rentabilite_actions` : VAN et TRI à partir du gain annuel.
