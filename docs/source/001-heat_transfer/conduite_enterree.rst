.. _conduite_enterree:

Conduite enterrée
=================

.. figure:: ../images/scene_reseau_enterre_aller_et_retour_caniveau_ashrae_2024_et_2013.svg
   :alt: Scène PyqtSimulator : réseau de chaleur, réseau d'eau glacée et caniveau enterrés
   :align: center
   :width: 508px

   La scène livrée : un réseau de chaleur, un réseau d'eau glacée et un caniveau.

À quoi ça sert
--------------

Ces modèles calculent la chaleur perdue par un réseau enterré, ou gagnée par un réseau d'eau glacée. Choisissez la classe selon
votre question :

.. list-table::
   :header-rows: 1
   :widths: 46 30 24

   * - Question
     - Classe
     - Résultat principal
   * - Combien perd une conduite seule ?
     - ``BuriedPipe.Object``
     - ``q``, ``T_out``
   * - Combien perdent un aller et un retour voisins ?
     - ``BuriedPipe.BuriedPipePair``
     - ``q1``, ``q2``
   * - Et dans un caniveau ou un fourreau ?
     - ``BuriedPipe.BuriedTrench``
     - ``q_total``, ``T_air``
   * - Quelle température a le sol à cette profondeur ?
     - ``BuriedPipe.SoilTemperature``
     - ``T_soil``
   * - Quelle épaisseur d'isolant pour une perte ou une température visée ?
     - ``BuriedPipeDesign.Object``
     - ``thickness``

Exemple : 500 m de conduite à 80 °C
-----------------------------------

.. code-block:: python

   from CoolProp.CoolProp import PropsSI
   from HeatTransfer import BuriedPipe, BuriedPipeDesign

   def eau(port, T_C, F, P=6e5):
       port.fluid, port.P, port.F = "Water", P, F
       port.h = PropsSI("H", "P", P, "T", T_C + 273.15, "Water")

   c = BuriedPipe.Object()
   eau(c.Inlet, 80.0, 5.0)                 # 80 °C, 5 kg/s
   c.D = 0.1143                            # diamètre extérieur du tube DN 100 (m)
   c.layers = "40|0,027 ; 3|0,40"          # 40 mm de mousse, 3 mm de gaine
   c.depth = 0.80                          # profondeur de l'AXE (m)
   c.k_soil, c.T_soil = 1.6, 10.0          # sol humide ; température du sol loin du tube
   c.L = 500.0
   c.calculate()
   print(c.df.drop("Timestamp"))

Sortie réelle :

.. code-block:: text

                                      BuriedPipe
   Résistance du sol (m.K/W)            0.275253
   Résistance totale (m.K/W)            3.414907
   Perte linéique (W/m)                20.498363
   Perte sur la longueur (W)        10213.496387
   Température de sortie (°C)          79.513119
   Couche 1 : résistance (m.K/W)        3.127553
   Couche 1 : face extérieure (°C)     15.890292
   Couche 2 : résistance (m.K/W)        0.012101
   Couche 2 : face extérieure (°C)     15.642243
   Surface extérieure (°C)             15.642243

* **Perte linéique** : 20,5 W/m, à la température d'entrée.
* **Sur 500 m** : 10,2 kW. L'eau arrive à 79,5 °C.
* **Où est la résistance** : la mousse en porte 92 %, le sol 8 %.

La conduite est décrite de l'intérieur vers le sol. Chaque couche s'écrit ``épaisseur en mm|conductivité``, et les couches se séparent
par un point-virgule.

Un aller et un retour : isolant, sol, débit
-------------------------------------------

.. code-block:: python

   def reseau(aller=80.0, retour=60.0, isolant_mm=40, entraxe=0.35, k_soil=1.6, debit=5.0):
       r = BuriedPipe.BuriedPipePair()
       eau(r.Inlet1, aller, debit)
       eau(r.Inlet2, retour, debit)
       r.D1 = r.D2 = 0.1143
       r.layers1 = r.layers2 = f"{isolant_mm}|0,027 ; 3|0,40"
       r.depth1 = r.depth2 = 0.80
       r.spacing, r.k_soil, r.T_soil, r.L = entraxe, k_soil, 10.0, 500.0
       r.calculate()
       return r

   # variante : isolant, entraxe, sol, débit
   print("cas                       aller      retour     total      aller arrive à")
   for nom, reglages in (("40 mm d'isolant", {}), ("60 mm d'isolant", dict(isolant_mm=60)),
                         ("20 mm d'isolant", dict(isolant_mm=20)), ("entraxe 1 m", dict(entraxe=1.0)),
                         ("sol sec, 0,5 W/(m.K)", dict(k_soil=0.5)), ("débit de 1 kg/s", dict(debit=1.0))):
       r = reseau(**reglages)
       print(f"{nom:22s} {r.q1:5.1f} W/m  {r.q2:5.1f} W/m  {(r.Q1 + r.Q2)/1e3:5.1f} kW      {r.T_out1:.2f} °C")

Sortie réelle :

.. code-block:: text

   cas                       aller      retour     total      aller arrive à
   40 mm d'isolant         19.9 W/m   13.7 W/m   16.8 kW      79.53 °C
   60 mm d'isolant         15.2 W/m   10.6 W/m   12.9 kW      79.64 °C
   20 mm d'isolant         32.0 W/m   21.7 W/m   26.7 kW      79.24 °C
   entraxe 1 m             20.2 W/m   14.3 W/m   17.2 kW      79.52 °C
   sol sec, 0,5 W/(m.K)    16.1 W/m   10.5 W/m   13.3 kW      79.62 °C
   débit de 1 kg/s         19.9 W/m   13.7 W/m   16.5 kW      77.67 °C

* **Isolant** : c'est le réglage qui compte. Passer de 40 à 60 mm retire 23 % de pertes.
* **Entraxe** : écarter les tubes de 0,35 à 1 m change la perte de 2 % seulement.
* **Sol sec** : il isole mieux, 21 % de pertes en moins. Un sol gorgé d'eau fait l'inverse.
* **Débit** : la perte ne baisse presque pas, donc l'eau se refroidit cinq fois plus. À faible débit, vérifiez la température au
  dernier abonné.

Température du sol
------------------

``T_soil`` est la température du sol **loin** de la conduite, à la même profondeur. Calculez-la pour la saison qui vous intéresse :

.. code-block:: python

   sol = BuriedPipe.SoilTemperature()
   sol.T_mean, sol.amplitude = 12.0, 9.0               # moyenne annuelle et amplitude en surface (°C, K)
   sol.k_soil, sol.rho_dry, sol.moisture_pct = 1.6, 1600.0, 15.0
   print("profondeur   au plus froid   au plus chaud")
   for z in (0.0, 0.8, 2.0, 5.0):
       T = []
       for saison in ("minimum", "maximum"):
           sol.depth, sol.season = z, saison
           sol.calculate()
           T.append(sol.T_soil)
       print(f"{z:6.1f} m   {T[0]:10.1f} °C   {T[1]:10.1f} °C")

Sortie réelle :

.. code-block:: text

   profondeur   au plus froid   au plus chaud
      0.0 m          3.0 °C         21.0 °C
      0.8 m          5.3 °C         18.7 °C
      2.0 m          7.7 °C         16.3 °C
      5.0 m         10.6 °C         13.4 °C

À 0,8 m, le sol varie de 5,3 à 18,7 °C dans l'année. Prenez le minimum pour la pointe d'hiver d'un réseau de chaleur, le maximum
pour un réseau d'eau glacée.

Variante : caniveau, et choix de l'isolant
------------------------------------------

.. code-block:: python

   g = BuriedPipe.BuriedTrench()
   g.T_fluid1, g.T_fluid2 = 80.0, 60.0                 # températures saisies : pas de port
   g.D1 = g.D2 = 0.1143
   g.layers1 = g.layers2 = "40|0,040"                  # laine minérale
   g.width, g.height, g.wall_thickness, g.k_wall = 0.80, 0.50, 0.12, 1.7
   g.depth, g.k_soil, g.T_soil, g.L = 0.90, 1.6, 10.0, 500.0
   g.calculate()
   print(f"caniveau : {g.q_total:.1f} W/m, air à {g.T_air:.1f} °C, {g.Q1/1e3 + g.Q2/1e3:.1f} kW sur 500 m")

   p = BuriedPipeDesign.Object()
   p.T_fluid, p.D, p.depth, p.k_soil, p.T_soil = 80.0, 0.1143, 0.80, 1.6, 10.0
   p.layers, p.layer = "0|0,027 ; 3|0,40", 1            # la couche 1 est cherchée
   p.target, p.q_max, p.step = "perte", 15.0, 0.005
   p.calculate()
   print(f"isolant : {1000*p.thickness:.0f} mm pour {p.q:.1f} W/m ({p.q_bare:.0f} W/m sans isolant)")

Sortie réelle :

.. code-block:: text

   caniveau : 47.5 W/m, air à 17.6 °C, 23.7 kW sur 500 m
   isolant : 65 mm pour 14.8 W/m (202 W/m sans isolant)

Dans ``BuriedPipeDesign``, l'épaisseur de la couche cherchée est ignorée : écrivez 0. Trois cibles existent : ``'perte'``,
``'couche_protegee'`` (un isolant qui craint la chaleur) et ``'temperature_surface'``. L'épaisseur avance par ``step`` : arrondissez
au produit disponible.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 30 16 54

   * - Attribut
     - Défaut
     - Rôle
   * - ``Inlet`` ou ``T_fluid``
     - à saisir
     - Port alimenté : la température évolue le long du tube et ``T_out`` est calculée. ``T_fluid`` (°C) : température uniforme.
       Donnez l'un **ou** l'autre.
   * - ``D``
     - à saisir
     - Diamètre de la surface à la température du fluide (m) : extérieur du tube si sa paroi est négligée
   * - ``layers``
     - ``''``
     - Couches vers le sol. ``k`` accepte aussi ``air`` (lame d'air), ``neglige`` (résistance nulle) ou une table selon la
       température : ``0,045@100/0,052@150``
   * - ``depth``
     - à saisir
     - Profondeur de l'**axe** (m) ; centre du caniveau pour ``BuriedTrench``
   * - ``k_soil``, ``T_soil``
     - à saisir
     - Conductivité du sol, W/(m.K), et température du sol non perturbé (°C)
   * - ``h_surface``
     - ``None``
     - Coefficient d'échange à la surface du sol, W/(m².K). Vide : surface à la température du sol.
   * - ``L``, ``P_drop``
     - ``1`` ; ``0``
     - Longueur (m) et perte de charge imposée (Pa)
   * - ``spacing``, ``flow``
     - à saisir ; ``'contre_courant'``
     - Deux conduites : entraxe horizontal (m) et sens, ``'contre_courant'`` ou ``'co_courant'``
   * - ``enclosure``
     - ``'caniveau'``
     - ``'caniveau'`` (``width``, ``height``, ``wall_thickness``, ``k_wall``) ou ``'fourreau'`` (``D_casing``)
   * - ``T_mean``, ``amplitude``, ``season``
     - à saisir ; ``'maximum'``
     - Sol : moyenne annuelle et amplitude en surface ; ``'maximum'``, ``'minimum'`` ou ``'jour'`` (avec ``day`` et ``t_lag``)
   * - ``target``, ``q_max``, ``T_max``
     - ``'perte'``
     - Dimensionnement : cible et valeur visée, en W/m ou en °C
   * - ``step``, ``thickness_max``
     - ``0.005`` ; ``0.3``
     - Dimensionnement : pas et épaisseur maximale essayée (m)

Pour deux conduites, les attributs portent un numéro : ``Inlet1``, ``D1``, ``layers1``, ``depth1``. Autres résultats : ``Q`` (W),
``R_soil``, ``R_layers``, ``R_total`` (m.K/W), ``T_faces`` et ``T_surface`` (°C).

Cas refusés
-----------

.. code-block:: python

   def modifier(**reglages):
       c = BuriedPipe.Object()
       c.T_fluid, c.D, c.layers, c.depth, c.k_soil, c.T_soil = 80.0, 0.1143, "40|0,027", 0.80, 1.6, 10.0
       for nom, valeur in reglages.items():
           setattr(c, nom, valeur)
       c.calculate()

   def vapeur():
       c = BuriedPipe.Object()
       eau(c.Inlet, 160.0, 0.02)
       c.D, c.layers, c.depth, c.k_soil, c.T_soil, c.L = 0.1143, "40|0,027", 0.80, 1.6, 10.0, 500.0
       c.calculate()

   essais = [
       ("profondeur comptée au-dessus du tube", lambda: modifier(depth=0.05)),
       ("couche mal écrite", lambda: modifier(layers="40 mm|0,027")),
       ("k hors de sa table", lambda: modifier(layers="40|0,022@10/0,024@40")),
       ("tubes trop proches", lambda: reseau(entraxe=0.15)),
       ("vapeur qui condense", vapeur),
   ]
   for nom, essai in essais:
       try:
           essai()
           print(nom, ": accepté")
       except ValueError as e:
           print(f"{nom} : {e}")

Sortie réelle :

.. code-block:: text

   profondeur comptée au-dessus du tube : depth = 0.050 m : profondeur de l'axe <= rayon extérieur 0.097 m
   couche mal écrite : couche illisible : '40 mm|0,027' (attendu « épaisseur_mm|k »)
   k hors de sa table : température moyenne de couche 47.6 °C hors de la table k(T) donnée de 10 à 40 °C
   tubes trop proches : conduites superposées : distance des axes 0.150 m < somme des rayons 0.200 m
   vapeur qui condense : Inlet : le fluide atteint sa saturation (158.8 °C) en ligne, non traité

Pièges
------

* **Températures en °C** pour ``T_fluid``, ``T_soil``, ``T_out`` et ``T_faces``, contrairement à la plupart des classes de la
  bibliothèque, qui parlent en kelvins.
* **``q`` et ``Q / L`` diffèrent.** ``q`` vaut à l'entrée ; ``Q`` suit le refroidissement de l'eau.
* **Une perte négative est un gain.** C'est le cas normal d'un réseau d'eau glacée en été.
* **Régime permanent.** Le gel, l'eau souterraine et l'inertie du sol ne sont pas calculés. Pour une année, additionnez des mois.
* **Tubes nus très proches** : la méthode surestime la résistance du sol, de 32 % pour un entraxe de 2,5 rayons et de 5 % pour 4.
  Regardez ``spacing_ratio``. L'isolant réduit cette erreur.
* **Caniveau** : sa largeur extérieure doit dépasser sa hauteur, sinon le calcul est refusé.
* **Perte de charge** : elle n'est pas calculée ici ; voir :doc:`../004-hydraulic/perte_pression_lineaire`.

Dans PyqtSimulator
------------------

Cinq nœuds : **« Conduite enterrée »** (op 796), **« Conduites enterrées : aller et retour »** (op 797), **« Conduites en caniveau ou
en fourreau »** (op 798), **« Température du sol »** (op 799) et **« Isolant d'une conduite enterrée (dimensionnement) »** (op 801).

Ils sont pré-remplis avec des exemples de l'ASHRAE et une température saisie. Pour relier une source, **videz** d'abord le champ de
température du fluide. Le nœud « Température du sol » transmet sa valeur par une liaison de signal.

Scènes livrées :

* :doc:`../interface/scenes/reseau_enterre_aller_et_retour_caniveau_ashrae_2024_et_2013` ;
* :doc:`../interface/scenes/conduite_enterree_epaisseur_d_isolant_et_temperature_du_sol_ashrae_2024`.

.. admonition:: Validation : ASHRAE 2024, ASHRAE 2013, Thirumaleshwar 2013
   :class: validation

   **Source** : ASHRAE Handbook *HVAC Systems and Equipment* 2024 (SI), ch. 12 p. 12.17 à 12.26 ; ASHRAE *District Cooling Guide* 2013,
   ch. 4 p. 4.23 à 4.41. Valeurs reprises du test ``test/Reference/test_vb141_buried_pipe.py`` de la bibliothèque.

   .. list-table::
      :header-rows: 1
      :widths: 54 18 16 12

      * - Cas
        - Publié
        - Modèle
        - Écart
      * - 2024, ex. 3 : tube nu, eau glacée
        - −17 W/m
        - −16,7 W/m
        - −2 %
      * - 2024, ex. 4 : même tube isolé, résistance
        - 3,85 m.K/W
        - 3,85 m.K/W
        - 0
      * - 2024, ex. 5 : lame d'air, k selon la température
        - 78,1 W/m
        - 78,0 W/m
        - −0,1 %
      * - 2024, ex. 6 : deux isolants
        - 49,5 W/m
        - 49,5 W/m
        - 0
      * - 2024, ex. 8 : deux conduites en fourreau
        - 76,5 W/m
        - 76,4 W/m
        - −0,1 %
      * - 2024, ex. 9 : aller et retour
        - 25,7 ; 11,5 W/m
        - 25,7 ; 11,6 W/m
        - 0 ; +0,9 %
      * - 2024, ex. 10 : caniveau
        - 79,3 W/m
        - 79,2 W/m
        - −0,1 %
      * - 2013, ex. 4.5 p. 4.33 : deux conduites de 42 pouces
        - −31,1 ; −18,6 Btu/(h.ft)
        - −31,6 ; −19,0
        - +1,6 ; +2,2 %
      * - 2013, ex. 4.7 p. 4.39 : aller et retour nus
        - −86,5 ; −46,7 Btu/(h.ft)
        - −86,6 ; −46,7
        - +0,1 % ; 0
      * - Dimensionnement, 2024, ex. 6 : silicate, mousse à 120 °C
        - environ 125 mm
        - 120 mm
        - −4 %
      * - Thirumaleshwar 2013, prob. 1H.2 p. 389
        - 840,8 W
        - 859,9 W
        - +2,3 %

   **Ce que disent les chiffres.** Les plus grands écarts viennent des sources : rayons arrondis dans l'exemple 4.5, formule approchée
   hors de sa limite chez Thirumaleshwar. Le modèle emploie la formule exacte.

   **Non validé** : la température le long du tube avec un débit, le film en surface du sol et le film de paroi du caniveau. Ils sont
   vérifiés par bilan et par cas limites, faute d'exemple publié chiffré.

Voir aussi
----------

* :doc:`pipe_insulation_analysis` : conduite calorifugée à l'air libre ;
* :doc:`../004-hydraulic/temperatures_reseau` : températures dans un réseau maillé ;
* :doc:`../002-thermodynamic_cycles/geothermie_solaire` : échangeur dans le sol.
