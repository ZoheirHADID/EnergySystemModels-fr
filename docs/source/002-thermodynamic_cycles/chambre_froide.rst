.. _chambre-froide:

Chambre froide : bilan frigorifique et puissance de la machine
==============================================================

Vous dimensionnez la machine d'une chambre froide ou vous cherchez son premier poste de charge ? Donnez les dimensions,
les températures, l'isolant, les produits entrés chaque jour, les ouvertures de porte et les apports internes.
``ThermodynamicCycles.Refrigeration.ColdRoomLoad`` rend la charge moyenne sur 24 h, poste par poste, et la puissance de
la machine qui la fournit en ``hours_run`` heures par jour.

.. math::

   Q_{parois} = U A \, (T_{ext} + \Delta T_{soleil} - T_{int}), \qquad
   Q_{produits} = \frac{m \, [c_1 (T_1 - T_f) + L_f + c_2 (T_f - T_3)]}{24\ \mathrm{h}}, \qquad
   Q_{machine} = Q_{moyen} \, (1 + marge) \, \frac{24}{h_{marche}}

.. list-table::
   :header-rows: 1
   :widths: 22 78

   * - Poste
     - Calcul
   * - Parois
     - ``U`` saisi, ou ``1/U = 1/h_in + x_ins/k_ins + 1/h_out`` ; surface = six faces, ou ``A_env``
   * - Produits
     - Chaleur sensible, latente si ``T_freeze`` est donné, emballage, respiration du stock
   * - Air, ``infiltration = "taux"``
     - Renouvellements par jour × volume × écart d'enthalpie de l'air humide, ou × ``q_air`` saisi
   * - Air, ``infiltration = "portes"``
     - Équation de Gosney et Olama pour une porte ouverte, × temps d'ouverture × ``D_f`` × ``(1 − E_door)``
   * - Internes
     - Éclairage, personnes (``272 − 6 T_in`` W par personne), ventilateurs, chacun avec ses heures par jour
   * - Dégivrage
     - Chaleur laissée dans la chambre × heures par jour

Premier calcul : une chambre de 2 000 m³ à −18 °C
-------------------------------------------------

L'exemple du livre est en kcal/h : les données sont converties en unités SI à la saisie.

.. code-block:: python

    from ThermodynamicCycles.Refrigeration.ColdRoomLoad import Object as ChambreFroide

    KCAL_H = 4186.8 / 3600        # 1 kcal/h en W

    # Dincer (2003), exemple 6.1 : chambre de 20 x 10 x 10 m à -18 °C, 50 t de produit par jour
    chambre = ChambreFroide()
    chambre.length, chambre.width, chambre.height = 20, 10, 10
    chambre.A_env = 1050                           # m², surface retenue par le livre
    chambre.T_in, chambre.T_out = -18, 45
    chambre.U = 0.03 / 0.2 * KCAL_H                # isolant de 0,2 m à 0,03 kcal/h/m/K
    chambre.m_product, chambre.T_product_in = 50000, 45
    chambre.c_1 = 5 * 4186.8 / 63                  # J/kg/K : 5 kcal/kg retirées sur 63 K
    chambre.air_changes = 2.7                      # renouvellements par jour
    chambre.q_air = 40 * 4186.8                    # J/m³ : 40 kcal par m³ d'air entré
    chambre.P_light, chambre.P_fan = 1000, 1250
    chambre.n_people, chambre.q_person = 5, 378 * KCAL_H
    chambre.P_defrost, chambre.h_defrost = 8440 * 24 / 6, 1
    chambre.hours_run = 18
    chambre.calculate()
    for nom, q in (("Parois", chambre.Q_walls), ("Produits", chambre.Q_product), ("Entrée d'air", chambre.Q_air),
                   ("Éclairage, personnes, ventilateurs", chambre.Q_internal), ("Dégivrage", chambre.Q_defrost),
                   ("Charge moyenne sur 24 h", chambre.Q_mean), ("Machine, 18 h par jour", chambre.Q_plant)):
        print(f"{nom} : {q / 1e3:.2f} kW, soit {q / KCAL_H:.1f} kcal/h")

Sortie réelle :

.. code-block:: text

   Parois : 11.54 kW, soit 9922.5 kcal/h
   Produits : 12.11 kW, soit 10416.7 kcal/h
   Entrée d'air : 10.47 kW, soit 9000.0 kcal/h
   Éclairage, personnes, ventilateurs : 4.45 kW, soit 3824.7 kcal/h
   Dégivrage : 1.41 kW, soit 1209.5 kcal/h
   Charge moyenne sur 24 h : 39.98 kW, soit 34373.3 kcal/h
   Machine, 18 h par jour : 53.30 kW, soit 45831.1 kcal/h

Le livre publie 34 548 kcal/h au total et 46 064 kcal/h pour la machine : 0,5 % de plus. L'écart vient du livre, qui
additionne les 1 250 W de ventilateurs comme 1 250 kcal/h. Avec les valeurs qu'il additionne, son total est retrouvé :

.. code-block:: python

    chambre.P_fan, chambre.P_light = 1250 * KCAL_H, 860 * KCAL_H    # les valeurs que le livre additionne
    chambre.calculate()
    print(f"Total : {chambre.Q_mean / KCAL_H:.1f} kcal/h, machine : {chambre.Q_plant / KCAL_H:.1f} kcal/h")

Sortie réelle :

.. code-block:: text

   Total : 34548.7 kcal/h, machine : 46064.9 kcal/h

Chiffrer les ouvertures de porte
--------------------------------

Avec ``infiltration = "portes"``, donnez la porte, les passages et le temps laissé ouvert. L'air humide des deux côtés
est calculé depuis ``T_in``, ``RH_in``, ``T_out`` et ``RH_out``.

.. code-block:: python

    # chambre de 10 x 10 x 5 m à -20 °C, air voisin à 30 °C et 50 %
    depot = ChambreFroide()
    depot.length, depot.width, depot.height = 10, 10, 5
    depot.T_in, depot.T_out = -20, 30
    depot.x_ins, depot.k_ins = 0.15, 0.025         # 150 mm d'isolant
    depot.infiltration = "portes"
    depot.door_width, depot.door_height = 2, 3
    depot.passages, depot.t_passage = 200, 20      # 200 passages de 20 s par jour
    depot.t_open = 30                              # et 30 min porte laissée ouverte
    depot.calculate()
    print(f"U = {depot.U_env:.3f} W/m²/K, parois {depot.Q_walls / 1e3:.2f} kW")
    print(f"Porte : {depot.Q_air / 1e3:.2f} kW, dont sensible {depot.Q_air_sensible / 1e3:.2f} kW (R_s = {depot.R_s:.2f})")
    print(f"Eau déposée : {depot.m_frost:.0f} kg/j")
    depot.E_door = 0.5                             # rideau d'air ou lanières
    depot.calculate()
    print(f"Porte protégée à 50 % : {depot.Q_air / 1e3:.2f} kW, eau {depot.m_frost:.0f} kg/j")

Sortie réelle :

.. code-block:: text

   U = 0.161 W/m²/K, parois 3.22 kW
   Porte : 17.62 kW, dont sensible 10.70 kW (R_s = 0.61)
   Eau déposée : 234 kg/j
   Porte protégée à 50 % : 8.81 kW, eau 117 kg/j

Ici la porte pèse plus de cinq fois les parois : 97 minutes d'ouverture par jour suffisent. ``m_frost`` est l'eau que l'air
apporte ; elle finit en givre sur l'évaporateur et fixe le besoin de dégivrage.

Produits congelés dans la chambre
---------------------------------

``T_freeze`` déclenche le calcul en trois parts : avant congélation, chaleur latente, après. La fonction
``product_heat`` donne la chaleur par kilogramme.

.. code-block:: python

    from ThermodynamicCycles.Refrigeration.ColdRoomLoad import product_heat

    # ASHRAE Refrigeration 2018, exemple 1 : 100 kg de bœuf de 18 à -18 °C, congélation à -2 °C
    q = product_heat(18, -18, -2, 233e3, 3520, 2120)       # J/kg
    print(f"{100 * q / 1e3:.0f} kJ pour 100 kg")

    depot.m_product, depot.t_product = 2000, 8             # 2 t par jour, congelées en 8 h
    depot.T_product_in, depot.T_freeze = 18, -2
    depot.L_f, depot.c_1, depot.c_2 = 233e3, 3520, 2120
    depot.calculate()
    print(f"Produits : {depot.Q_product / 1e3:.2f} kW en moyenne, {depot.Q_product_peak / 1e3:.2f} kW pendant les 8 h")
    print(f"Charge moyenne : {depot.Q_mean / 1e3:.2f} kW")

Sortie réelle :

.. code-block:: text

   33732 kJ pour 100 kg
   Produits : 7.91 kW en moyenne, 23.72 kW pendant les 8 h
   Charge moyenne : 19.93 kW

Le manuel publie 33 732 kJ. ``Q_mean`` ne compte que la moyenne des produits sur 24 h : si la machine doit tenir la mise
en température, vérifiez-la avec ``Q_product_peak``.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 30 12 12 46

   * - Attribut
     - Unité
     - Défaut
     - Rôle
   * - ``length``, ``width``, ``height``
     - m
     - vide
     - Dimensions intérieures
   * - ``A_env``
     - m²
     - vide
     - Surface d'enveloppe ; vide = les six faces
   * - ``T_in``, ``T_out``
     - °C
     - vide
     - Chambre et extérieur, avec ``T_in < T_out``
   * - ``RH_in``, ``RH_out``
     - %
     - 90 ; 50
     - Humidités relatives
   * - ``P``
     - Pa
     - 101 325
     - Pression atmosphérique
   * - ``dT_sun``
     - K
     - 0
     - Majoration moyenne de la température extérieure pour le soleil
   * - ``x_ins``, ``k_ins``
     - m, W/m/K
     - vide
     - Isolant, lus si ``U`` est vide
   * - ``h_in``, ``h_out``
     - W/m²/K
     - 9,1 ; 9,1
     - Coefficients de surface
   * - ``U``
     - W/m²/K
     - vide
     - Coefficient d'enveloppe ; vide = calculé
   * - ``m_product``, ``t_product``
     - kg, h
     - 0 ; 24
     - Masse entrée par jour, durée de mise en température
   * - ``T_product_in``, ``T_product_out``
     - °C
     - vide
     - Entrée et fin du produit ; fin vide = température de la chambre
   * - ``T_freeze``, ``L_f``
     - °C, J/kg
     - vide ; 0
     - Début de congélation (vide = sans congélation), chaleur latente
   * - ``c_1``, ``c_2``
     - J/kg/K
     - vide
     - Chaleur massique avant congélation, puis congelé
   * - ``m_pack``, ``c_pack``
     - kg, J/kg/K
     - 0 ; 0
     - Emballage entré par jour
   * - ``m_stored``, ``q_resp``
     - kg, W/kg
     - 0 ; 0
     - Stock qui respire (fruits, légumes) et sa chaleur de respiration
   * - ``infiltration``
     - –
     - ``taux``
     - ``taux`` ou ``portes``
   * - ``air_changes``, ``q_air``
     - 1/j, J/m³
     - 0 ; vide
     - Renouvellements par jour ; chaleur par m³ d'air (vide = calculée)
   * - ``door_width``, ``door_height``
     - m
     - vide
     - Porte
   * - ``passages``, ``t_passage``, ``t_open``
     - 1/j, s, min
     - 0 ; 20 ; 0
     - Passages par jour, durée de chacun, temps laissé ouvert par jour
   * - ``D_f``, ``E_door``
     - –
     - 0,8 ; 0
     - Facteur d'écoulement, efficacité de la protection de porte (0 à 1)
   * - ``P_light``, ``h_light``
     - W, h
     - 0 ; 24
     - Éclairage
   * - ``n_people``, ``h_people``, ``q_person``
     - –, h, W
     - 0 ; 24 ; vide
     - Personnes ; chaleur par personne vide = ``272 − 6 T_in``
   * - ``P_fan``, ``h_fan``
     - W, h
     - 0 ; 24
     - Ventilateurs et machines dans la chambre
   * - ``P_defrost``, ``h_defrost``
     - W, h
     - 0 ; 0
     - Dégivrage : chaleur laissée dans la chambre
   * - ``margin``
     - –
     - 0
     - Marge sur la charge moyenne (0,10 = 10 %)
   * - ``hours_run``
     - h
     - 24
     - Heures de marche de la machine par jour

Résultats : ``Q_mean``, ``Q_plant``, ``Q_walls``, ``Q_product``, ``Q_product_peak``, ``Q_air``, ``Q_air_sensible``,
``Q_internal``, ``Q_defrost`` (W), ``R_s``, ``m_frost`` (kg/j), ``U_env`` (W/m²/K), ``T_coolant_out`` (°C).

Variante : une chambre positive sur une boucle d'eau glycolée. Le frigoporteur relié à ``Coolant_Inlet`` se réchauffe
de ``Q_plant``.

.. code-block:: python

    from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI

    # variante : chambre à +5 °C sur une boucle d'eau glycolée à -5 °C
    frais = ChambreFroide()
    frais.length, frais.width, frais.height = 10, 10, 5
    frais.U, frais.T_in, frais.T_out = 0.2, 5, 30
    frais.air_changes = 3
    frais.margin, frais.hours_run = 0.10, 16
    glycol = frais.Coolant_Inlet
    glycol.fluid, glycol.F, glycol.P = "INCOMP::MEG-40%", 0.3, 3e5
    glycol.h = ThermoPropsSI("H", "P", glycol.P, "T", 268.15, glycol.fluid)
    frais.calculate()
    print(f"Charge moyenne : {frais.Q_mean / 1e3:.2f} kW, machine : {frais.Q_plant / 1e3:.2f} kW")
    print(f"Retour du glycol : {frais.T_coolant_out:.2f} °C")
    glycol.F = 0.05
    try:
        frais.calculate()
    except ValueError as refus:
        print(refus)

Sortie réelle :

.. code-block:: text

   Charge moyenne : 3.03 kW, machine : 5.00 kW
   Retour du glycol : -0.13 °C
   retour du frigoporteur à 23.8 °C, au-dessus de la chambre à 5.0 °C : augmenter son débit

Un débit trop faible est refusé : le frigoporteur ne peut pas revenir plus chaud que la chambre.

Limites
-------

- **Régime moyen sur la journée** : ni inertie des parois et du stock, ni pointe horaire. Air extérieur constant.
- **Équation des portes** : écart de masse volumique entre deux ambiances calmes. Un courant d'air traversant n'est pas
  traité.
- **Air neuf mécanique** : à donner en renouvellements par jour.
- **Propriétés des produits à fournir** : chaleurs massiques, chaleur latente, début de congélation.
- **Durée de mise en température saisie, pas calculée** : voir :doc:`refroidissement_aliments` et
  :doc:`congelation_aliments`.

Dans PyqtSimulator et sur le site
---------------------------------

Nœud « Chambre froide (bilan frigorifique) » (833). Une entrée facultative à gauche (``Coolant_Inlet``, le frigoporteur)
et une sortie à droite (``Coolant_Outlet``, le frigoporteur réchauffé). Le nœud s'ouvre sur l'exemple 6.1 de Dincer.

Scène « Froid - chambre froide (Dincer 2003) », dans
**Exemples > 2 - Froid et pompes à chaleur > Aliments, chambres froides et stockage** : le nœud « Chambre à -18 °C »
et la note de référence avec les valeurs du livre en watts.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 46 18 18 18

   * - Cas
     - Publié
     - Calculé
     - Écart
   * - ASHRAE 2018, ch. 24, exemple 1, p. 24.3 : 100 kg de bœuf
     - 33 732 kJ
     - 33 732 kJ
     - nul
   * - Dincer 2003, exemple 6.1, p. 405 et 406 : parois
     - 9 922,5 kcal/h
     - 9 922,5 kcal/h
     - nul
   * - Même exemple : produits
     - 10 416,6 kcal/h
     - 10 416,7 kcal/h
     - nul
   * - Même exemple : air
     - 9 000 kcal/h
     - 9 000,0 kcal/h
     - nul
   * - Même exemple : dégivrage
     - 1 209 kcal/h
     - 1 209,5 kcal/h
     - arrondi
   * - Même exemple : total
     - 34 548 kcal/h
     - 34 373 kcal/h
     - **−0,5 %**
   * - Même exemple : machine sur 18 h
     - 46 064 kcal/h
     - 45 831 kcal/h
     - **−0,5 %**
   * - Même exemple, total avec les valeurs additionnées par le livre
     - 34 548,1 kcal/h
     - 34 548,7 kcal/h
     - 0,002 %
   * - ASHRAE 2018, ch. 24, tables 9 et 10, p. 24.6 et 24.7 : 14 rapports sensible sur total
     - 0,50 à 0,78
     - 0,490 à 0,771
     - −3,4 à +1,6 %
   * - ASHRAE 2018, ch. 24, fig. 9, p. 24.6 : flux sensible d'une porte de 2,5 m, 10 lectures
     - 8,5 à 59 kW par m² de porte (lu)
     - 8,2 à 58,2 kW par m² de porte
     - −3,6 à −0,9 %

- **ASHRAE**, *Handbook, Refrigeration*, édition SI, 2018, ch. 24, éq. 1 à 17, tables 7, 9 et 10, exemple 1,
  p. 24.1 à 24.7.
- **I. Dincer**, *Refrigeration Systems and Applications*, Wiley, 2003, ch. 6, exemple 6.1, p. 405 et 406.
- Figure 9 : les valeurs publiées sont lues sur la courbe ; le calcul est toujours un peu en dessous.
- Tests : ``test/Reference/test_vb142_cold_room.py``.

.. warning::

   Exemple 6.1 de Dincer, deux fautes :

   - les ventilateurs, 1 250 W, sont additionnés comme 1 250 kcal/h. Le total juste est 34 373 kcal/h, pas 34 548 ;
   - l'énoncé écrit 2,1 renouvellements d'air par jour, le calcul du livre en prend 2,7. 2,7 est retenu ici.

Voir aussi
----------

- :doc:`refroidissement_aliments` et :doc:`congelation_aliments` : durée de mise en température des produits ;
- :doc:`givrage` : givre déposé sur une surface froide ;
- :doc:`refrigeration` : cycle de la machine frigorifique ;
- :doc:`stockage_nodules` : lisser la puissance de la machine par un stockage.
