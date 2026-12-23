.. _vannes_regulation_reseau:

Réguler la pression ou le débit d'un réseau
===========================================

À quoi ça sert
--------------

Ces éléments se placent dans une branche du solveur de réseau (:doc:`resolution_circuit`). Ils représentent les vannes
automatiques d'un réseau d'eau, et les points où l'eau sort : buses, sprinklers, fuites.

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Vous voulez
     - Employez
   * - limiter la pression en aval
     - ``ControlledValveElement("PRV", …)`` : réducteur de pression
   * - garder une pression minimale en amont
     - ``ControlledValveElement("PSV", …)`` : maintien de pression
   * - limiter un débit
     - ``ControlledValveElement("FCV", …)`` : limiteur de débit
   * - imposer une chute de pression fixe
     - ``PressureBreakerElement`` : brise-charge
   * - décrire un appareil par sa courbe de perte
     - ``HeadLossCurveElement``
   * - une buse, un sprinkler, une fuite
     - ``EmitterElement``

Pour maintenir une différence de pression entre deux points, voir :doc:`regulateur_dp`.

Exemple : une rampe de lavage trop alimentée
--------------------------------------------

.. code-block:: python

   from ThermodynamicCycles.Hydraulic.network import (
       ControlledValveElement, EmitterElement, HeadLossCurveElement, HydraulicNetwork,
       PipeElement, PressureBreakerElement)

   ATM = 101325.0                                   # les pressions du solveur sont ABSOLUES

   def lavage(vanne=None, alimentation=7.0, buses=10):
       """Eau à 7 bar relatifs, 100 m de conduite de 50 mm, puis des buses de facteur K = 20."""
       net = HydraulicNetwork(fluid="water", T_K=288.15)
       net.add_node("arrivee", fixed_pressure=ATM + alimentation * 1e5)
       net.add_node("rampe")
       net.add_node("air", fixed_pressure=ATM)
       net.add_branch("conduite", "arrivee", "rampe", [PipeElement(100, 0.05)] + ([vanne] if vanne else []))
       net.add_branch("buses", "rampe", "air", [EmitterElement.k_factor(20 * buses)])   # K s'additionnent
       return net, net.solve()

   def ligne(nom, vanne=None, **options):
       net, r = lavage(vanne, **options)
       etat = getattr(vanne, "regulating", None)
       etat = "" if etat is None else "règle" if etat else "grande ouverte"
       print(f"{nom:28s} {r.flows['conduite'] / net.rho * 3600:5.1f} m³/h   rampe {(r.pressures['rampe'] - ATM) / 1e5:4.2f} bar   {etat}")
       return r

   ligne("sans vanne")
   ligne("réducteur réglé à 3 bar", ControlledValveElement("PRV", ATM + 3e5, kv_max=30))

Sortie réelle :

.. code-block:: text

   sans vanne                    25.0 m³/h   rampe 4.34 bar   
   réducteur réglé à 3 bar       20.8 m³/h   rampe 3.00 bar   règle

Le réducteur ramène la rampe à 3 bar et retire 17 % du débit. La position de la vanne est un résultat : lisez
``vanne.regulating`` pour savoir si elle règle.

**Dans l'interface** : nœuds « Réducteur de pression aval (PRV) », « Maintien de pression amont (PSV) », « Limiteur de
débit (FCV) », « Brise-charge (PBV) », « Vanne à courbe de perte (GPV) » et « Émetteur (buse, sprinkler, fuite) ».

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Paramètre
     - Ce qu'il change
   * - ``setpoint``, PRV et PSV
     - Pression à tenir, en Pa **absolus** : 101 325 + pression relative.
   * - ``setpoint``, FCV
     - Débit maximal, en **kg/s**.
   * - ``kv_max``
     - Kv de la vanne grande ouverte (m³/h sous 1 bar). Il limite le débit quand la vanne ne règle plus.
   * - ``setting_pa``
     - Brise-charge : chute de pression imposée, en Pa.
   * - ``X_Q``, ``Y_h``
     - Courbe de perte : débits (m³/h) et pertes (m).
   * - ``EmitterElement.k_factor(K, gamma)``
     - Débit en L/min = K × (pression en bar) puissance ``gamma``. K est donné par le catalogue ; ``gamma`` vaut 0,5 par
       défaut. Pour des buses identiques sur un même nœud, additionnez les K.
   * - ``EmitterElement.orifice(aire, Cd)``
     - Fuite : surface du trou en m² et coefficient de débit, sans valeur par défaut.
   * - ``EmitterElement(C, gamma)``
     - Même loi qu'EPANET : débit en m³/s, pression en mètres d'eau.

Variante : autres vannes, limites du réducteur, fuite
-----------------------------------------------------

.. code-block:: python

   # variante : les autres organes, puis les limites du réducteur
   ligne("limiteur à 15 m³/h", ControlledValveElement("FCV", 15 * 999.1 / 3600, kv_max=30))     # kg/s
   ligne("maintien amont à 6 bar", ControlledValveElement("PSV", ATM + 6e5, kv_max=30))
   ligne("brise-charge de 2 bar", PressureBreakerElement(2e5, kv_max=30))
   ligne("courbe de perte", HeadLossCurveElement([0, 20, 40], [0, 5, 20]))                      # m³/h, m
   ligne("réducteur, réseau à 2,5 bar", ControlledValveElement("PRV", ATM + 3e5, kv_max=30), alimentation=2.5)
   ligne("réducteur, 20 buses", ControlledValveElement("PRV", ATM + 3e5, kv_max=30), buses=20)

   # une fuite : trou de 20 mm², coefficient de débit 0,6, sous 7 puis 3 bar
   for pression in (7.0, 3.0):
       net = HydraulicNetwork(fluid="water", T_K=288.15)
       net.add_node("conduite", fixed_pressure=ATM + pression * 1e5)
       net.add_node("air", fixed_pressure=ATM)
       net.add_branch("fuite", "conduite", "air", [EmitterElement.orifice(20e-6, Cd=0.6)])
       print(f"fuite sous {pression:.0f} bar : {net.solve().flows['fuite'] / net.rho * 3600:.2f} m³/h")

Sortie réelle :

.. code-block:: text

   limiteur à 15 m³/h            15.0 m³/h   rampe 1.56 bar   règle
   maintien amont à 6 bar        15.0 m³/h   rampe 1.56 bar   règle
   brise-charge de 2 bar         21.1 m³/h   rampe 3.09 bar   
   courbe de perte               23.6 m³/h   rampe 3.87 bar   
   réducteur, réseau à 2,5 bar   14.1 m³/h   rampe 1.39 bar   grande ouverte
   réducteur, 20 buses           31.6 m³/h   rampe 1.73 bar   grande ouverte
   fuite sous 7 bar : 1.62 m³/h
   fuite sous 3 bar : 1.06 m³/h

* **Réseau à 2,5 bar, ou 20 buses** : le réducteur est grand ouvert et la rampe reste sous 3 bar. Une telle vanne ne peut
  que réduire la pression.
* **Fuite** : passer de 7 à 3 bar la réduit d'un tiers.

.. figure:: ../images/004_vannes_pression_alimentation.svg
   :alt: Pression de la rampe et débit des buses en fonction de la pression d'alimentation, sans vanne, avec réducteur, brise-charge et courbe de perte
   :align: center
   :width: 652px

   La rampe de l'exemple (10 buses ``EmitterElement``), alimentation de 1 à 10 bar, sans vanne, avec
   ``ControlledValveElement("PRV")`` à 3 bar, ``PressureBreakerElement`` de 2 bar et ``HeadLossCurveElement``. À 7 bar
   (trait pointillé), on relit les sorties : rampe à 4,34 / 3,00 / 3,09 / 3,87 bar, débit 25,0 / 20,8 / 21,1 / 23,6 m³/h ;
   à 2,5 bar, le réducteur grand ouvert donne 14,1 m³/h. Le réducteur ne règle qu'au-delà de 5,2 à 5,4 bar
   d'alimentation, puis tient la rampe à 3 bar ; le brise-charge décale la courbe sans vanne de 2 bar et ne laisse rien
   passer tant que l'alimentation ne dépasse pas 2 bar.

Cas limites refusés
-------------------

.. code-block:: python

   for nom, calcul in (
           ("type inconnu", lambda: ControlledValveElement("TRV", ATM + 3e5, kv_max=30)),
           ("vanne sans Kv", lambda: ControlledValveElement("PRV", ATM + 3e5, kv_max=0)),
           ("coefficient en %", lambda: EmitterElement.orifice(20e-6, Cd=60)),
           ("débits en double", lambda: HeadLossCurveElement([0, 20, 20], [0, 5, 20])),
           ("perte négative", lambda: HeadLossCurveElement([0, 20, 40], [0, -5, -20])),
           ("perte décroissante", lambda: HeadLossCurveElement([0, 20, 40], [20, 5, 0]))):
       try:
           calcul()
           print(nom, ": accepté")
       except ValueError as exc:
           print(f"{nom} : {exc}")

   # acceptés, mais à repérer
   ligne("3 bar sans l'atmosphère", ControlledValveElement("PRV", 3e5, kv_max=30))
   r = ligne("brise-charge de 9 bar", PressureBreakerElement(9e5, kv_max=30))
   print("   ", r.warnings[0])
   _, r = lavage(ControlledValveElement("PRV", 3.0, kv_max=30))      # consigne en bar au lieu de Pa
   print("consigne saisie en bar : convergé", r.converged)

Sortie réelle :

.. code-block:: text

   type inconnu : vanne 'TRV' inconnue ; attendu 'PRV' | 'PSV' | 'FCV'
   vanne sans Kv : kv_max doit etre > 0, recu 0
   coefficient en % : orifice : aire > 0 et Cd dans ]0 ; 1] requis, recu 2e-05, 60.0
   débits en double : courbe de perte : debits strictement croissants, recu [0.0, 20.0, 20.0]
   perte négative : courbe de perte : pertes >= 0 requises, recu [0.0, -5.0, -20.0]
   perte décroissante : courbe de perte : une perte de charge ne diminue pas quand le debit augmente, recu [20.0, 5.0, 0.0]
   3 bar sans l'atmosphère       16.9 m³/h   rampe 1.99 bar   règle
   brise-charge de 9 bar          0.0 m³/h   rampe 0.00 bar
       pression ABSOLUE negative (-0.987 bar) en conduite / brise-charge 9 bar : resultat non physique (le liquide se vaporise bien avant)
   consigne saisie en bar : convergé False

Pièges
------

* **Oublier l'atmosphère** : une consigne de 3e5 Pa donne 1,99 bar relatif, sans message.
* **Vérifier la convergence** : avec une consigne absurde, le solveur rend un résultat, mais ``r.converged`` vaut
  ``False``. Lisez aussi ``r.warnings``.
* **Un émetteur se raccorde à l'air libre** : le second nœud de sa branche doit être à la pression atmosphérique.
* **Un brise-charge n'est pas un réducteur** : il retire toujours la même pression, quelle que soit l'alimentation.
* **Une courbe de perte se saisit débits puis pertes**, dans le même ordre : une perte qui baisse quand le débit monte est
  refusée.
* **Régime permanent seulement** : ni temps de réponse, ni battement de la vanne, ni coup de bélier.

Contrôle : EPANET 2.2
---------------------

.. code-block:: python

   from ThermodynamicCycles.Hydraulic.network import HazenWilliamsPipeElement

   RHO, G = 998.2, 9.80665
   pression = lambda charge_m: ATM + RHO * G * charge_m

   def essai(vanne, buse=None):
       """Réservoir à 60 m, conduite, vanne, conduite, réservoir à 10 m (2 x 500 m, 200 mm, C = 110)."""
       net = HydraulicNetwork(fluid="water", T_K=293.15, rho=RHO, mu=1.002e-3)
       net.add_node("haut", fixed_pressure=pression(60))
       net.add_node("bas", fixed_pressure=pression(10))
       net.add_node("amont")
       net.add_node("aval")
       net.add_branch("P1", "haut", "amont", [HazenWilliamsPipeElement(500, 0.2, C=110)])
       net.add_branch("vanne", "amont", "aval", [vanne])
       net.add_branch("P2", "aval", "bas", [HazenWilliamsPipeElement(500, 0.2, C=110)])
       if buse:
           net.add_node("air", fixed_pressure=ATM)
           net.add_branch("buse", "aval", "air", [buse])
       r = net.solve()
       charge = lambda noeud: (r.pressures[noeud] - ATM) / (RHO * G)
       return r.flows["P1"] / RHO * 3600, charge("amont"), charge("aval")

   # débit de P1 (m³/h), charges amont et aval de la vanne (m) calculés par EPANET 2.2
   for nom, args, epanet in (
           ("PRV à 25 m", [ControlledValveElement("PRV", pression(25), 1e6)], (240.95, 45.00, 25.00)),
           ("PSV à 50 m", [ControlledValveElement("PSV", pression(50), 1e6)], (193.58, 50.00, 20.00)),
           ("FCV à 144 m³/h", [ControlledValveElement("FCV", 0.04 * RHO, 1e6)], (144.00, 54.22, 15.78)),
           ("brise-charge 15 m", [PressureBreakerElement(15 * RHO * G, 1e6)], (261.87, 42.50, 27.50)),
           ("courbe de perte", [HeadLossCurveElement([0, 108, 216, 360], [0, 8, 25, 60])], (217.10, 47.63, 22.37)),
           ("PRV et émetteur", [ControlledValveElement("PRV", pression(25), 1e6), EmitterElement(0.002)], (276.95, 40.59, 25.00))):
       q, h1, h2 = essai(*args)
       print(f"{nom:18s} EPANET {epanet[0]:.2f} m³/h, {epanet[1]:.2f} / {epanet[2]:.2f} m   "
             f"modèle {q:.2f} m³/h, {h1:.2f} / {h2:.2f} m")

Sortie réelle :

.. code-block:: text

   PRV à 25 m         EPANET 240.95 m³/h, 45.00 / 25.00 m   modèle 240.92 m³/h, 45.00 / 25.00 m
   PSV à 50 m         EPANET 193.58 m³/h, 50.00 / 20.00 m   modèle 193.55 m³/h, 50.00 / 20.00 m
   FCV à 144 m³/h     EPANET 144.00 m³/h, 54.22 / 15.78 m   modèle 144.00 m³/h, 54.22 / 15.78 m
   brise-charge 15 m  EPANET 261.87 m³/h, 42.50 / 27.50 m   modèle 261.84 m³/h, 42.50 / 27.50 m
   courbe de perte    EPANET 217.10 m³/h, 47.63 / 22.37 m   modèle 217.09 m³/h, 47.63 / 22.37 m
   PRV et émetteur    EPANET 276.95 m³/h, 40.59 / 25.00 m   modèle 276.92 m³/h, 40.59 / 25.00 m

.. admonition:: Validation : EPANET 2.2
   :class: validation

   **Source** : EPANET 2.2, logiciel de calcul de réseaux d'eau de l'agence américaine de l'environnement, exécuté par
   le module Python ``wntr`` 1.5.0 le 10/12/2026.
   **Montage** : deux réservoirs reliés par deux conduites et une vanne, code ci-dessus ; même réseau décrit dans
   EPANET. Ses résultats sont recopiés dans le code, pour qu'il s'exécute sans ``wntr``.

   .. list-table::
      :header-rows: 1
      :widths: 40 20 20 20

      * - Organe
        - EPANET, débit (m³/h)
        - Modèle, débit (m³/h)
        - Écart
      * - PRV à 25 m
        - 240,95
        - 240,92
        - −0,01 %
      * - PSV à 50 m
        - 193,58
        - 193,55
        - −0,01 %
      * - FCV à 144 m³/h
        - 144,00
        - 144,00
        - 0,00 %
      * - brise-charge 15 m
        - 261,87
        - 261,84
        - −0,01 %
      * - courbe de perte
        - 217,10
        - 217,09
        - −0,01 %
      * - PRV et émetteur
        - 276,95
        - 276,92
        - −0,01 %

   **Ce que disent les chiffres.** Les débits concordent à 0,02 % et les charges de part et d'autre de la vanne au
   centimètre.

   **Conclusion.** Les vannes sont validées en train de régler, contre un logiciel de référence et non contre des
   mesures. Les vannes grandes ouvertes, les facteurs K et les fuites de l'exemple ne sont pas comparés ici.

Voir aussi
----------

- :doc:`resolution_circuit` — construire et résoudre un réseau ;
- :doc:`pompe_reseau` — choisir la courbe d'une pompe ;
- :doc:`regulateur_dp` — régulateur de pression différentielle.
