.. _temperatures_reseau:

Températures et puissances dans un réseau
=========================================

À quoi ça sert
--------------

Le solveur de réseau (:doc:`resolution_circuit`) donne des débits et des pressions. Cette page ajoute la chaleur. Utilisez-la
pour savoir :

* quelle puissance chaque circuit reçoit, avec son débit réel ;
* à quelle température l'eau revient à la chaudière ;
* ce que coûte un bypass ouvert ou un tuyau mal calorifugé.

``HeatExchangeElement`` décrit un circuit qui prélève de la chaleur : radiateurs, batterie, atelier.
``propagate_enthalpy`` calcule ensuite les températures, mélanges compris.

Exemple : deux circuits de chauffage
------------------------------------

Les deux émetteurs sont identiques. Celui de l'atelier est au bout de 120 m de tuyau.

.. code-block:: python

   from CoolProp.CoolProp import PropsSI
   from ThermodynamicCycles.Hydraulic.network import HeatExchangeElement, HydraulicNetwork, KvElement, PipeElement

   def emetteur(Kv=8.0, UA=2030.0):
       """Environ 100 kW avec de l'eau à 80 °C dans un local à 20 °C."""
       return HeatExchangeElement(Kv, "ua", UA, T_ambient=20 + 273.15)        # UA en W/K, température en K

   def chauffage(T_depart=80.0, bypass=None, bureaux=None):
       net = HydraulicNetwork(fluid="water", T_K=T_depart + 273.15)
       net.add_node("départ", fixed_pressure=3.0e5)
       net.add_node("retour", fixed_pressure=2.7e5)                           # 0,3 bar disponible
       net.add_node("entrée atelier")
       net.add_branch("bureaux", "départ", "retour", [bureaux or emetteur()])
       net.add_branch("tuyau", "départ", "entrée atelier", [PipeElement(120, 0.0419)])
       net.add_branch("atelier", "entrée atelier", "retour", [emetteur()])
       if bypass:
           net.add_branch("bypass", "départ", "retour", [KvElement(bypass)])
       return net

   def bilan(net, T_depart=80.0, calorifuge=None):
       """Débits, puis chaleur cédée (kW) par branche et températures (°C) des nœuds."""
       r = net.solve()
       impose = {"départ": PropsSI("H", "T", T_depart + 273.15, "P", r.pressures["départ"], "water")}
       h = {n: impose["départ"] for n in net.nodes}                           # première estimation
       for _ in range(10):
           chaleur = {}
           for nom, b in net.branches.items():
               for e in b.elements:
                   if isinstance(e, HeatExchangeElement):
                       chaleur[nom] = e.heat_to_fluid_W(r.flows[nom], h[b.from_node], r.pressures[b.from_node],
                                                        "water", P_out=r.pressures[b.to_node])
           if calorifuge:
               h, _, pertes, _ = net.propagate_enthalpy_with_losses(r, impose, calorifuge, branch_heat=chaleur)
           else:
               (h, _), pertes = net.propagate_enthalpy(r, impose, chaleur), {}
       T = {n: PropsSI("T", "H", h[n], "P", r.pressures[n], "water") - 273.15 for n in net.nodes}
       return r, {n: -q / 1000 for n, q in chaleur.items()}, T, pertes

   def ligne(nom, resultat):
       r, kW, T, _ = resultat
       print(f"{nom:24s} bureaux {kW['bureaux']:5.1f} kW   atelier {kW['atelier']:5.1f} kW   "
             f"débit {sum(m for b, m in r.flows.items() if b != 'tuyau'):.2f} kg/s   retour {T['retour']:.1f} °C")

   ligne("réseau de base", bilan(chauffage()))

Sortie réelle :

.. code-block:: text

   réseau de base           bureaux  99.9 kW   atelier  93.4 kW   débit 2.05 kg/s   retour 57.5 °C

L'atelier reçoit 26 % de débit en moins que les bureaux, mais seulement 7 % de puissance en moins : son eau ressort plus
froide.

``net.solve()`` ne calcule **aucune** température. La fonction ``bilan`` s'en charge : gardez-la telle quelle et changez le
réseau. Elle suppose que chaque branche va dans le sens du débit.

**Dans l'interface** : nœud « Charge thermique (atelier, émetteur) ». Le bilan y est fait automatiquement.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Paramètre
     - Ce qu'il change
   * - ``Kv``
     - Perte de charge du circuit : débit nominal (m³/h) divisé par la racine de la perte nominale (bar).
   * - ``"ua"``, ``T_ambient``
     - Émetteur réel : conductance en W/K et température du local en **K**. La puissance suit la température de l'eau.
   * - ``"power"``
     - Puissance prélevée, en W. Négative, elle chauffe l'eau.
   * - ``"delta_t"``
     - Chute de température de l'eau, en K.
   * - ``"outlet_temperature"``
     - Température de sortie, en **K**.
   * - ``calorifuge``
     - Par tuyau : isolant, épaisseur (m), émissivité et température autour du tuyau (°C). Mêmes options que
       :doc:`../001-heat_transfer/pipe_insulation_analysis`.

Pour trouver le ``UA`` d'un émetteur à partir de sa fiche : UA = −débit × 4 190 × ln(1 − chute de l'eau / (température
d'entrée − température du local)), avec le débit en kg/s.

Variante : bypass, température de départ, calorifuge
----------------------------------------------------

.. code-block:: python

   # variante : bypass ouvert, départ plus froid, puissance imposée
   ligne("bypass resté ouvert", bilan(chauffage(bypass=5.0)))
   ligne("départ à 60 °C", bilan(chauffage(T_depart=60.0), T_depart=60.0))
   impose = HeatExchangeElement(8.0, "power", 100e3)                          # 100 kW quoi qu'il arrive
   ligne("60 °C, bureaux imposés", bilan(chauffage(T_depart=60.0, bureaux=impose), T_depart=60.0))

   # pertes du tuyau de l'atelier, dans un local à 10 °C
   for epaisseur in (0.01, 0.04):
       r, kW, T, pertes = bilan(chauffage(), calorifuge={"tuyau": dict(
           insulation="laine minérale", insulation_thickness=epaisseur, emissivity=0.9, Tamb=10)})
       print(f"calorifuge {epaisseur * 1000:.0f} mm : perte {pertes['tuyau'] / 1000:.1f} kW, "
             f"eau à {T['entrée atelier']:.1f} °C à l'atelier, qui reçoit {kW['atelier']:.1f} kW")

Sortie réelle :

.. code-block:: text

   bypass resté ouvert      bureaux  99.9 kW   atelier  93.4 kW   débit 2.79 kg/s   retour 63.5 °C
   départ à 60 °C           bureaux  66.7 kW   atelier  62.3 kW   débit 2.07 kg/s   retour 45.1 °C
   60 °C, bureaux imposés   bureaux 100.0 kW   atelier  62.3 kW   débit 2.07 kg/s   retour 41.3 °C
   calorifuge 10 mm : perte 4.5 kW, eau à 78.8 °C à l'atelier, qui reçoit 91.5 kW
   calorifuge 40 mm : perte 2.0 kW, eau à 79.5 °C à l'atelier, qui reçoit 92.5 kW

* **Bypass ouvert** : les locaux reçoivent la même puissance, mais le retour passe de 57,5 à 63,5 °C et la pompe débite
  36 % de plus. Un retour plus chaud réduit la condensation d'une chaudière.
* **Départ à 60 °C** : les émetteurs en ``"ua"`` donnent un tiers de puissance en moins. La puissance imposée ne bouge pas.
* **Calorifuge** : passer de 10 à 40 mm économise 2,5 kW sur 120 m.

.. figure:: ../images/004_reseau_emetteurs_temperature_depart.svg
   :alt: Chaleur cédée par les deux émetteurs et température de retour selon la température de départ
   :align: center
   :width: 652px

   Réseau de base de l'exemple, départ de 50 à 90 °C, émetteurs ``HeatExchangeElement`` en ``"ua"``. La puissance des
   bureaux passe de 50,1 à 116,4 kW, presque proportionnelle à l'écart entre le départ et le local ; l'atelier reste à
   93-94 % des bureaux. Les pointillés redonnent la sortie : 99,9 et 93,4 kW, retour à 57,5 °C pour 80 °C ; 66,7 et
   62,3 kW, retour à 45,1 °C pour 60 °C.

Cas limites refusés
-------------------

.. code-block:: python

   for nom, arguments in (
           ("consigne inconnue", dict(mode="flux", value=1000)),
           ("UA sans température", dict(mode="ua", value=2030)),
           ("UA négatif", dict(mode="ua", value=-2030, T_ambient=293.15)),
           ("sortie négative", dict(mode="outlet_temperature", value=-5))):
       try:
           HeatExchangeElement(8.0, **arguments)
           print(nom, ": accepté")
       except ValueError as exc:
           print(f"{nom} : {exc}")

   # la température en °C n'est refusée qu'au calcul
   try:
       bilan(chauffage(bureaux=HeatExchangeElement(8.0, "ua", 2030, T_ambient=20)))
   except ValueError as exc:
       print("local à 20 au lieu de 293,15 :", str(exc)[:68])

   # acceptés : à repérer dans les résultats
   ligne("UA saisi en kW/K", bilan(chauffage(bureaux=emetteur(UA=2.03))))
   ligne("300 kW imposés", bilan(chauffage(bureaux=HeatExchangeElement(8.0, "power", 300e3))))

Sortie réelle :

.. code-block:: text

   consigne inconnue : mode inconnu 'flux' ; attendu power | delta_t | outlet_temperature | ua
   UA sans température : temperature d'ambiance en kelvins > 0 requise pour la consigne 'ua', recu None
   UA négatif : UA > 0 requis (W/K), recu -2030
   sortie négative : temperature de sortie en kelvins > 0 requise, recu -5
   local à 20 au lieu de 293,15 : For now, we don't support T [20 K] below Tmelt(p) [273.14 K] : Props
   UA saisi en kW/K         bureaux   0.1 kW   atelier  93.4 kW   débit 2.05 kg/s   retour 69.1 °C
   300 kW imposés           bureaux 300.0 kW   atelier  93.4 kW   débit 2.05 kg/s   retour 34.2 °C

Pièges
------

* **Une puissance imposée est toujours fournie**, même si l'eau est trop froide. Avec 300 kW, l'eau des bureaux sort plus
  froide que le local. Préférez ``"ua"`` pour étudier un changement de température ou de débit.
* **Boucle qui se réalimente elle-même** : avec une puissance ou une chute imposée, il n'existe pas d'équilibre. Employez
  ``"ua"``.
* **Les débits ne suivent pas la température.** La masse volumique et la viscosité sont celles de ``T_K``, partout.
* **UA constant.** Celui d'un radiateur réel baisse quand l'eau est plus froide : à 60 °C, la puissance est surestimée.
* **Il faut au moins un nœud de température connue**, sinon ``propagate_enthalpy`` refuse le calcul.

Contrôle : Çengel et mélange à la main
--------------------------------------

.. code-block:: python

   # 1. Çengel, exemple 8-1 : 0,3 kg/s d'eau à 15 °C, paroi à 120 °C, 800 W/m².K sur 4,78 m²
   h = PropsSI("H", "T", 288.15, "P", 3e5, "water")
   tube = HeatExchangeElement(5.0, "ua", 800 * 4.78, T_ambient=393.15)
   Q = tube.heat_to_fluid_W(0.3, h, 3e5, "water")
   print(f"chaleur (kW)          publié 125.6   modèle {Q / 1000:.1f}")
   print(f"température (°C)      publié 115     modèle {PropsSI('T', 'P', 3e5, 'H', h + Q / 0.3, 'water') - 273.15:.1f}")

   # 2. retour du réseau avec bypass : mélange calculé à la main, cp de l'eau 4,19 kJ/kg.K
   r, kW, T, _ = bilan(chauffage(bypass=5.0))
   debit = r.flows["bureaux"] + r.flows["atelier"] + r.flows["bypass"]
   print(f"retour mélangé (°C)   à la main {80 - sum(kW.values()) / (debit * 4.19):.1f}   modèle {T['retour']:.1f}")

Sortie réelle :

.. code-block:: text

   chaleur (kW)          publié 125.6   modèle 125.8
   température (°C)      publié 115     modèle 115.0
   retour mélangé (°C)   à la main 63.5   modèle 63.5

.. admonition:: Validation : Çengel et Ghajar
   :class: validation

   **Source** : Y. A. Çengel, A. J. Ghajar, *Heat and Mass Transfer*, 5ᵉ éd., McGraw-Hill, 2015, exemple 8-1 p. 484-485.
   **Montage** : l'ouvrage cherche la surface qui chauffe l'eau de 15 à 115 °C. Le calcul est fait ici en sens inverse : avec la
   surface trouvée, 4,78 m², le modèle doit rendre 115 °C. Le mélange au retour est refait à la main.

   .. list-table::
      :header-rows: 1
      :widths: 28 16 16 16 24

      * - Grandeur
        - Attendu
        - Modèle
        - Écart
        - Référence
      * - chaleur (kW)
        - 125.6
        - 125.8
        - +0,2 %
        - Çengel, ex. 8-1
      * - température (°C)
        - 115
        - 115.0
        - 0,0 K
        - Çengel, ex. 8-1
      * - retour mélangé (°C)
        - 63.5
        - 63.5
        - 0,0 K
        - bilan à la main

   **Ce que disent les chiffres.** L'écart de 0,2 % vient de la chaleur massique de l'eau, constante dans l'ouvrage.

   **Conclusion.** La consigne ``"ua"`` et le mélange sont validés. Les pertes du tuyau ne sont pas contrôlées ici, et aucun
   réseau mesuré n'est comparé.

Voir aussi
----------

- :doc:`resolution_circuit` — construire et résoudre un réseau ;
- :doc:`vannes_regulation_reseau` et :doc:`TA_valve` — régler les débits ;
- :doc:`../001-heat_transfer/pipe_insulation_analysis` — calorifuge d'un tuyau.
