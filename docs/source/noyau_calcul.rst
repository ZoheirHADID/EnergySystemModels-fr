.. _noyau_calcul:

===============================================================
Calcul sans interface — ``energysystemmodels.service``
===============================================================

Cette page sert à **calculer un réseau hydraulique ou aéraulique depuis un
script, une tâche planifiée ou une API web**, sans ouvrir l'interface
``PyqtSimulator`` et sans assembler les composants objet par objet.

On donne au calcul une **description du réseau** — une scène enregistrée par
l'interface, ou un dictionnaire que l'on écrit soi-même —, il rend un
dictionnaire de résultats, composant par composant. C'est le même solveur que le
bouton **Simuler** de l'interface (le solveur *nodal* : débits de branche et
pressions de nœud, résolus ensemble par Newton).

À quoi ça sert, concrètement :

- rejouer en lot les scènes d'un audit (une scène par variante de réglage) ;
- brancher le calcul derrière un formulaire web ou une API ;
- vérifier, dans un test, qu'un réseau dessiné dans l'interface donne toujours
  le même point de fonctionnement.

.. figure:: images/noyau_calcul_lot_vanne_ta.svg
   :alt: Débit, perte de charge de vanne et HMT de pompe pour huit ouvertures de vanne, calculés par service.solve
   :align: center
   :width: 652px

   Rejeu en lot : la scène de l'exemple ci-dessous, « Pompe et vanne d'équilibrage », recalculée par
   ``service.solve`` pour huit ouvertures de la vanne TA (0,5 à 4 tours ; seul ``turns`` change dans le
   JSON). Les huit calculs convergent. À gauche : de 0,5 à 4 tours, le débit passe de 3,36 à 20,18 m³/h et
   la perte de charge de la vanne de 164,9 à 39,0 kPa. À droite : les points de fonctionnement calculés
   suivent les trois points de courbe saisis dans la pompe (2, 15, 30 m³/h).

----

Fiche de lecture du module
==========================

Relevée dans ``src/energysystemmodels/`` (``service.py``, ``domain.py``,
``results.py``, ``adapters/nodal_network.py``).

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Élément
     - Ce qu'il fait
   * - ``service.solve(charge, tolerance=None, max_components=None)``
     - Point d'entrée. ``charge`` est un dictionnaire, ou son texte JSON
       (``str`` ou ``bytes``) : un modèle (clé ``components``) ou une scène
       ``PyqtSimulator`` (clés ``nodes`` et ``edges``). Rend un dictionnaire
       sérialisable en JSON strict (ni NaN, ni infini, ni type numpy).
   * - ``service.parse_model(charge)``
     - Traduit la charge en ``SystemModel`` sans calculer : pour lire ce que
       le solveur va recevoir.
   * - ``service.capabilities()``
     - Ce que le service sait calculer : types de composants, statuts, codes
       d'erreur.
   * - ``SystemModel``, ``ComponentSpec``, ``ConnectionSpec``, ``PortRef``
     - Description figée (immuable) du réseau : des composants
       (``id``, ``type``, ``parameters``) et des liaisons
       (``source`` → ``target``, chacune un couple composant / port).
   * - ``service.ServiceError``
     - **Seule** exception levée : une requête que l'on ne peut pas calculer.
       Elle porte un ``code`` stable : ``invalid_json``, ``invalid_payload``,
       ``invalid_model``, ``too_large``.

Deux règles décident de la lecture des résultats :

- **Un calcul qui ne converge pas n'est pas une erreur** : c'est un résultat, de
  statut ``not_converged`` ou ``failed``, avec son résidu mesuré. Il faut donc
  **toujours lire** ``resultat["status"]`` avant d'exploiter les valeurs.
- **Les unités du résultat sont celles des ports** : pressions en Pa, débits en
  kg/s, puissances en W (cf. :doc:`ports_connexions`). Les paramètres des
  composants, eux, sont en unités de saisie de l'interface (bar, °C, mm, m³/h).

Le statut est l'un de ``converged``, ``not_converged``, ``invalid_model``,
``cancelled``, ``failed``. ``invalid_model`` ne parvient jamais à l'appelant :
``solve`` le transforme en ``ServiceError``.

----

Exemple : calculer une scène de l'interface
===========================================

La scène livrée « Pompe et vanne d'équilibrage » (une pompe à courbe, une vanne
TA STAD-DN50 ouverte à 4 tours, refoulement à 3,6 bar) :

.. code-block:: python

   import json
   from pathlib import Path

   import PyqtSimulator
   from energysystemmodels import service

   EXEMPLES = Path(PyqtSimulator.__file__).parent / "json"
   fichier = EXEMPLES / "3 - Hydraulique" / "Pompe et vanne d equilibrage.json"
   scene = json.loads(fichier.read_text(encoding="utf-8"))

   resultat = service.solve(scene)          # dict JSON strict

   print(resultat["status"], "|", resultat["message"])
   titres = {str(n["id"]): n["title"] for n in scene["nodes"]}
   for c in resultat["component_results"]:
       v = c["values"]
       if "head" in v:
           print(f"{titres[c['component_id']]:<10} HMT {v['head']:.2f} m, "
                 f"débit {v['mass_flow']:.3f} kg/s, P hydraulique {v['hydraulic_power']:.0f} W")
       elif "ta_kv" in v:
           print(f"{titres[c['component_id']]:<10} dP {v['delta_p'] / 1000:.1f} kPa, "
                 f"débit {v['ta_flow_m3h']:.2f} m3/h, Kv {v['ta_kv']}")

Sortie réelle :

.. code-block:: text

   converged | Résidu max 0.0e+00 < tolérance 1e-08 (14 évaluations).
   Pompe      HMT 30.38 m, débit 5.599 kg/s, P hydraulique 1668 W
   Vanne TA   dP 39.0 kPa, débit 20.18 m3/h, Kv 32.3

C'est le point de fonctionnement que montre l'interface après **Simuler**
(20,18 m³/h sous 30,4 m, 39,0 kPa dans la vanne — cf. :doc:`interface/scenes`).
Le résultat porte les clés ``status``, ``message``, ``iterations``,
``residual_norm``, ``component_results`` (une entrée par composant :
``component_id``, ``valid``, ``message``, ``values``) et ``state``.

Ce que le solveur reçoit
------------------------

``parse_model`` montre la scène traduite, avec les paramètres **tels que
l'interface les a enregistrés** — des chaînes de caractères, en unités de
saisie :

.. code-block:: python

   modele = service.parse_model(scene)      # la scène traduite en SystemModel
   print(len(modele.components), "composants,", len(modele.connections), "liaisons")
   for comp in modele.components:
       if comp.type.startswith(("boundary", "hydraulic")):
           print(f"{comp.type:<20} {comp.parameter_dict()}")

Sortie réelle :

.. code-block:: text

   10 composants, 8 liaisons
   boundary.source      {'choice_boundary': 'Pression imposée', 'choice_flow_unit': 'kg/s', 'choice_fluid': 'water', 'f': '2.069', 'p': '1.01325', 't': '15'}
   boundary.sink        {'pimp': '3.6'}
   hydraulic.pump       {'choice_mode': 'Courbe (3 points)', 'etais': '0.7', 'flow': '1.0', 'pdis': '5.0', 'xf': '2, 15, 30', 'yeta': '0.4, 0.8, 0.6', 'yhmt': '44, 35, 20'}
   hydraulic.ta_valve   {'choice_dn': 'STAD-DN50', 'turns': '4'}

Les six autres composants sont les capteurs et l'afficheur de la scène. La
source est ici à **pression imposée** : son débit ``f`` n'est qu'un point de
départ, le débit réel résulte de la courbe de pompe croisée avec la résistance
du réseau.

Sous le service : les classes du noyau
--------------------------------------

``service.solve`` enchaîne trois objets que l'on peut aussi appeler un par un :
la scène devient un ``SystemModel``, enveloppé dans une requête ``SolveRequest``,
que le solveur nodal transforme en ``SolveResult``. Le dictionnaire que rend
``service.solve`` est ce ``SolveResult`` mis en JSON.

.. code-block:: python

   from energysystemmodels import adapters, results

   requete = results.SolveRequest.create(modele)    # modèle de la section précédente
   res = adapters.NodalNetworkSolver().solve(requete)
   print(type(res).__name__, res.status.value, res.residual_norm)
   print(type(res.component_results[0]).__name__, len(res.component_results))

Sortie réelle :

.. code-block:: text

   SolveResult converged 0.0
   ComponentResult 10

Les autres classes du paquet ``energysystemmodels`` servent à l'interface et aux
intégrations ; un script de calcul n'a pas à les instancier. Leur rôle, relevé
dans les sources :

.. list-table::
   :header-rows: 1
   :widths: 36 64

   * - Classe
     - Rôle
   * - ``results.SolveRequest``, ``results.SolveResult``,
       ``results.ComponentResult``, ``results.SolveStatus``
     - Requête (modèle, options, état précédent) et résultat (statut, résidu,
       un ``ComponentResult`` par composant). ``SolveStatus`` : ``converged``,
       ``not_converged``, ``invalid_model``, ``cancelled``, ``failed``.
   * - ``compiler.CompiledSystem``
     - Modèle compilé : index des composants et ordre d'exécution.
   * - ``planning.CalculationPlan``, ``planning.CalculationStage``,
       ``planning.CalculationBlock``, ``planning.OrderConstraint``,
       ``planning.TearConnection``
     - Plan de calcul : des étapes, dont les blocs ne dépendent pas les uns des
       autres ; un bloc est un groupe traité d'un seul tenant ; une contrainte
       d'ordre impose « tel composant avant tel autre » ; une liaison coupée
       ouvre un recyclage.
   * - ``execution.PlanExecutor``, ``execution.ExecutionReport``,
       ``execution.ExecutionStatus``, ``execution.BlockExecutionResult``,
       ``execution.ExecutionProgress``, ``execution.CancellationToken``,
       ``execution.ExecutionCancelled``
     - Exécution du plan dans l'ordre des dépendances, avec progression,
       compte rendu par bloc et annulation coopérative (le jeton d'annulation
       est partagé entre fils d'exécution).
   * - ``solver.Solver``, ``solver.ValidationSolver``,
       ``solver.HydraulicSteadyStateSolver``
     - Interface commune des solveurs ; ``ValidationSolver`` compile le modèle
       et parcourt le plan **sans rien calculer** (contrôle qu'un modèle est
       calculable) ; ``HydraulicSteadyStateSolver`` résout le débit entre deux
       pressions limites.
   * - ``runtime.Backend``, ``runtime.InProcessBackend``,
       ``runtime.ProcessBackend``
     - Où tourne le solveur : dans le processus appelant, ou dans un processus
       séparé (l'interface reste réactive).
   * - ``nodal_network.NodalNetworkSolver``, ``nodal_network.NetworkTranslation``,
       ``nodal_network.PidLoop``
     - Solveur nodal (celui de ``service.solve``), traduction composant/port →
       branche/nœud, boucle de régulation capteur → PID → vanne.
   * - ``legacy_pyqt.LegacyScene``, ``branch_equivalent.BranchEquivalent``
     - Scène de l'interface chargée (modèle et disposition) ; grandeurs d'une
       branche résolue réduite à un équivalent (Kv, puissance).
   * - ``base.ComponentKernel``, ``base.KernelRegistry``,
       ``base.KernelEvaluation``, ``base.HydraulicState``
     - Noyau d'un type de composant, registre des noyaux par type, résultat
       d'une évaluation, état hydraulique d'un port (fluide, débit, pression,
       enthalpie, température).
   * - ``hydraulic.SingularityKernel``
     - Noyau générique des singularités à une entrée et une sortie, dont
       dérivent sept noyaux (entrée en puits, lit d'Ergun, décharge libre,
       clapet mobile, papillon rectangulaire, grille, plaque perforée épaisse) ;
       il publie la vitesse de référence du ζ sous ``velocity``.

----

Paramètres à personnaliser
==========================

Pour écrire un modèle à la main, chaque composant reçoit les **noms de champ de
l'interface**. Ceux des trois composants de la variante ci-dessous, relevés dans
``adapters/nodal_network.py`` :

.. list-table::
   :header-rows: 1
   :widths: 22 18 15 45

   * - Composant
     - Paramètre
     - Unité
     - Effet
   * - ``boundary.source``
     - ``choice_fluid``, ``t``
     - —, °C
     - Fluide et température **de tout le réseau** (celles de la première
       source : le réseau nodal est mono-fluide).
   * -
     - ``choice_boundary``
     - —
     - ``"Débit imposé"`` : la source injecte ``f`` ; ``"Pression imposée"`` :
       elle fixe ``p`` et le débit se calcule.
   * -
     - ``f``, ``choice_flow_unit``
     - kg/s, kg/h, m3/h, m3/s
     - Débit injecté (mode débit imposé). Voir le piège sur ``m3/h``.
   * -
     - ``p``
     - bar
     - Pression fixée (mode pression imposée) ; sinon pression de référence.
   * - ``hydraulic.straight_pipe``
     - ``length``
     - m
     - Longueur du tronçon (défaut 10).
   * -
     - ``dmm``
     - mm
     - Diamètre intérieur (défaut 40).
   * -
     - ``rough``
     - mm
     - Rugosité absolue (défaut 0,0015, tube étiré ; acier du commerce 0,046).
   * - ``boundary.sink``
     - ``pimp``
     - bar
     - Pression imposée en sortie, **obligatoire et > 0** pour ce solveur.
   * - ``solve(...)``
     - ``tolerance``
     - —
     - Résidu maximal admis (défaut 1e-8).
   * -
     - ``max_components``
     - —
     - Limite fixée par l'application hôte ; au-delà, ``too_large``.

Les ports se nomment ``output_0`` (sortie) et ``input_0`` (entrée) ; un té ou un
collecteur en a plusieurs (``output_1``…). La liste complète des types se lit
dans ``service.capabilities()["component_types"]`` (48 types : 37
``hydraulic.*``, 8 ``aeraulic.*``, les deux bornes et le capteur
``instrument.sensor``). Les nœuds de signal d'une scène (afficheurs) passent
sans être calculés.

.. _noyaux_par_type:

Quel noyau calcule quel composant
---------------------------------

``solve()`` passe par le solveur nodal (``adapters/nodal_network.py``, Newton sur les
pressions). Le solveur séquentiel ``KernelSequentialSolver`` (``solver.py``) calcule, lui,
composant par composant, chacun par son **noyau** (``hydraulic.*Kernel``,
``aeraulic.*Kernel``). Un noyau n'a pas de physique propre : il appelle le modèle du
composant de même nom (``StraightPipeKernel`` → ``StraightPipe.Object``, ``PumpKernel`` → ``Pump.Object``…)
et en hérite la validation, décrite sur la page du composant. Relevé dans le registre
``default_hydraulic_registry()`` (``kernels/hydraulic.py``) : 31 types ont un noyau, sur les 48
que ``service.capabilities()`` accepte.

.. list-table::
   :header-rows: 1
   :widths: 18 82

   * - Famille
     - Type → noyau
   * - ``aeraulic``
     - ``bend`` → ``AeraulicBendKernel`` ; ``damper`` → ``AeraulicDamperKernel`` ; ``fan_system_effect`` → ``FanSystemEffectKernel`` ; ``filter`` → ``AeraulicFilterKernel`` ; ``iris_damper`` → ``AeraulicIrisDamperKernel`` ; ``obstruction`` → ``AeraulicObstructionKernel`` ; ``straight_pipe`` → ``AeraulicStraightPipeKernel`` ; ``tee`` → ``AeraulicTeeKernel``
   * - ``boundary``
     - ``sink`` → ``SinkKernel`` ; ``source`` → ``SourceKernel``
   * - ``hydraulic``
     - ``coil`` → ``CoilKernel`` ; ``converging_tee`` → ``ConvergingTeeKernel`` ; ``curved_bend`` → ``CurvedBendKernel`` ; ``diverging_tee`` → ``DivergingTeeKernel`` ; ``dp_regulator`` → ``DpRegulatorKernel`` ; ``edged_bend`` → ``EdgedBendKernel`` ; ``entrance_shaft`` → ``EntranceShaftKernel`` ; ``ergun_packed_bed`` → ``ErgunPackedBedKernel`` ; ``free_discharge`` → ``FreeDischargeKernel`` ; ``gradual_contraction`` → ``GradualContractionKernel`` ; ``gradual_expansion`` → ``GradualExpansionKernel`` ; ``movable_flap`` → ``MovableFlapKernel`` ; ``pump`` → ``PumpKernel`` ; ``rect_butterfly_valve`` → ``RectButterflyValveKernel`` ; ``screen_grid`` → ``ScreenGridKernel`` ; ``straight_pipe`` → ``StraightPipeKernel`` ; ``sudden_contraction`` → ``SuddenContractionKernel`` ; ``sudden_expansion`` → ``SuddenExpansionKernel`` ; ``ta_valve`` → ``TAValveKernel`` ; ``thick_grid_plate`` → ``ThickGridPlateKernel``
   * - ``instrument``
     - ``sensor`` → ``SensorKernel``

Les 17 types sans noyau (robinetterie, vannes de régulation PRV, PSV, FCV, émetteur, bâche,
charge thermique…) ne se calculent que par le solveur nodal, donc par ``solve()``.

Variante exécutée : un tronçon décrit à la main
-----------------------------------------------

Le tronçon d'eau glacée de :doc:`004-hydraulic/perte_pression_lineaire`
(90 m³/h, 250 m, acier du commerce, 7 °C), écrit cette fois comme un modèle,
sans fichier de scène :

.. code-block:: python

   # variante : un tronçon d'eau glacée décrit à la main, sans fichier de scène
   from energysystemmodels import service

   def troncon(debit_m3h, dn_mm, longueur=250.0, t_degC=7.0):
       """Source à débit imposé -> tube droit -> puits à 1 bar."""
       return {
           "components": [
               {"id": "source", "type": "boundary.source",
                "parameters": {"choice_fluid": "water", "t": t_degC, "p": 4.0,
                               "choice_boundary": "Débit imposé",
                               "f": debit_m3h, "choice_flow_unit": "m3/h"}},
               {"id": "tube", "type": "hydraulic.straight_pipe",
                "parameters": {"length": longueur, "dmm": dn_mm, "rough": 0.046}},
               {"id": "puits", "type": "boundary.sink", "parameters": {"pimp": 1.0}},
           ],
           "connections": [
               {"source": {"component_id": "source", "port": "output_0"},
                "target": {"component_id": "tube", "port": "input_0"}},
               {"source": {"component_id": "tube", "port": "output_0"},
                "target": {"component_id": "puits", "port": "input_0"}},
           ],
       }

   for dn in (100, 125, 150):
       r = service.solve(troncon(90.0, dn))
       tube = next(c["values"] for c in r["component_results"] if c["component_id"] == "tube")
       print(f"DN{dn:<4d} {r['status']}  V={tube['velocity']:4.2f} m/s  "
             f"dP={tube['delta_p']:7.0f} Pa  Re={tube['reynolds']:7.0f}")

Sortie réelle :

.. code-block:: text

   DN100  converged  V=3.18 m/s  dP= 234748 Pa  Re= 223122
   DN125  converged  V=2.04 m/s  dP=  76468 Pa  Re= 178498
   DN150  converged  V=1.41 m/s  dP=  30823 Pa  Re= 148748

Le modèle ``StraightPipe`` appelé directement donne 234 748 / 76 468 /
30 823 Pa : les deux chemins donnent le même résultat. Le dictionnaire se
sérialise tel quel en JSON (``json.dumps``) : c'est la forme à envoyer à une API.

----

Cas limites : ce que le service refuse
======================================

Une requête incalculable lève ``ServiceError`` ; un réseau calculable mais sans
solution rend un résultat non convergé :

.. code-block:: python

   ServiceError = service.ServiceError     # la seule exception du service

   def essai(nom, charge, **options):
       try:
           r = service.solve(charge, **options)
           print(f"{nom:<28} résultat : {r['status']}, résidu {r['residual_norm']}")
       except ServiceError as err:
           print(f"{nom:<28} refusé : {err.code} -- {err.message[:70]}")

   essai("texte tronqué", '{"components": [')
   essai("ni modèle ni scène", {"bonjour": 1})

   inconnu = troncon(90.0, 125)
   inconnu["components"][1]["type"] = "hydraulic.tuyau"
   essai("type de composant inconnu", inconnu)

   sans_pression = troncon(90.0, 125)
   sans_pression["components"][2]["parameters"] = {"pimp": 0}
   essai("puits sans pression", sans_pression)

   essai("limite de l'hôte", troncon(90.0, 125), max_components=2)

   # Bâche reliée directement au puits : deux pressions imposées, aucune résistance
   bache = troncon(90.0, 125)
   bache["components"][1] = {"id": "tube", "type": "hydraulic.tank", "parameters": {}}
   essai("bâche entre deux pressions", bache)

Sortie réelle :

.. code-block:: text

   texte tronqué                refusé : invalid_json -- JSON illisible : Expecting value: line 1 column 17 (char 16)
   ni modèle ni scène           refusé : invalid_payload -- ni modèle (clé « components ») ni scène PyqtSimulator (clés « nodes »
   type de composant inconnu    refusé : invalid_model -- type de composant non traduit : hydraulic.tuyau (tube)
   puits sans pression          refusé : invalid_model -- puits puits sans pression imposee (pimp) : renseigner sa « Pression im
   limite de l'hôte             refusé : too_large -- 3 composants pour une limite de 2
   bâche entre deux pressions   résultat : not_converged, résidu 0.16035700397725594

Dans une API web, le ``code`` se traduit en statut HTTP (requête invalide ou trop
grosse) ; le cas ``not_converged`` se rend au client comme un résultat, avec son
résidu, et ne doit **pas** être affiché comme un point de fonctionnement.

----

Pièges
======

**Un débit en m³/h est converti à la température de la source.** Le débit
massique baisse donc quand l'eau est chaude. Le même tronçon, à 7 puis à 80 °C :

.. code-block:: python

   for t in (7.0, 80.0):
       r = service.solve(troncon(90.0, 125, t_degC=t))
       tube = next(c["values"] for c in r["component_results"] if c["component_id"] == "tube")
       print(f"{t:4.0f} °C : {tube['mass_flow']:.3f} kg/s, V={tube['velocity']:.3f} m/s, "
             f"dP={tube['delta_p']:.0f} Pa")

Sortie réelle :

.. code-block:: text

    7 °C : 25.001 kg/s, V=2.037 m/s, dP=76468 Pa
   80 °C : 24.298 kg/s, V=2.037 m/s, dP=66890 Pa

À 80 °C, l'eau pèse 971,8 kg/m³ : 90 m³/h valent 24,30 kg/s. Si votre débit
est connu en masse, saisissez-le en kg/s. Les anciennes versions comptaient
1 000 kg/m³ à toute température : sur ce tronçon à 80 °C, la perte de charge
était 5,7 % trop forte.

**Le puits doit avoir une pression.** ``pimp = 0`` (« libre ») n'est accepté que
par le moteur historique de l'interface ; ce service le refuse.

**Un seul fluide, une seule température par réseau.** Ce sont ceux de la
première source ; deux sources de fluides différents sont refusées
(``invalid_model``). Le service ne calcule pas les échanges thermiques entre
composants : pour une boucle chaude ou un cycle, voir
:doc:`013-simulation-temporelle/simulation_temporelle` et
:doc:`002-thermodynamic_cycles/index`.

**Les paramètres sont des noms de champ de l'interface, pas des attributs
Python.** ``dmm`` en mm et ``length`` en m pour le tube, là où
``StraightPipe`` attend ``d_hyd`` et ``L`` en m. Pour retrouver le nom d'un
champ, enregistrer une scène dans l'interface et lire ``parse_model``.

**Les conditions aux limites du modèle ne pilotent pas le calcul.**
``SystemModel.boundary_conditions`` (des ``BoundaryCondition`` : port visé, ``variable``,
``value``, ``unit``) est relu depuis la scène et contrôlé (un composant inconnu est
refusé), mais le solveur prend les pressions et débits **dans les paramètres des
bornes** (``p``, ``pimp``, ``f``). Changer ``value`` ne change pas le résultat ; un
avertissement le signale dans ``["state"]["diagnostics"]["warnings"]`` :

.. code-block:: python

   import json
   from pathlib import Path

   import PyqtSimulator
   from energysystemmodels import service

   EXEMPLES = Path(PyqtSimulator.__file__).parent / "json"
   fichier = EXEMPLES / "3 - Hydraulique" / "Pompe et vanne d equilibrage.json"
   modele = service.parse_model(json.loads(fichier.read_text(encoding="utf-8")))

   for bc in modele.boundary_conditions:
       print(bc.target.component_id, bc.variable, bc.value, bc.unit)

   d = modele.to_dict()
   avant = service.solve(d)
   for bc in d["boundary_conditions"]:
       bc["value"] = 99.0                       # valeur absurde
   apres = service.solve(d)
   print("résultats identiques :", avant["component_results"] == apres["component_results"])
   for message in apres["state"]["diagnostics"]["warnings"]:
       print("averti :", message)

   d["boundary_conditions"][0]["target"]["component_id"] = "inconnu"
   try:
       service.solve(d)
   except service.ServiceError as err:
       print("refusé :", err.code)

Sortie réelle :

.. code-block:: text

   1788333274992 pressure 1.01325 bar
   1788333276000 pressure 3.6 bar
   résultats identiques : True
   averti : condition aux limites ignorée : pressure = 99.0 sur 1788333274992 ; le solveur emploie p = '1.01325'
   averti : condition aux limites ignorée : pressure = 99.0 sur 1788333276000 ; le solveur emploie pimp = '3.6'
   refusé : invalid_model

Modifiez les paramètres de ``boundary.source`` et ``boundary.sink``, pas
``boundary_conditions``.

**Un composant non relié n'est pas ignoré** : il revient avec
``valid = False`` et un message « Non relié », pendant que le reste du réseau se
calcule. Filtrer sur ``valid`` avant d'agréger.

.. admonition:: Validation
   :class: important

   ``service.solve`` traduit la description en réseau ``HydraulicNetwork``
   (``adapters/nodal_network.py``) et le résout par Newton : les tests ci-dessous
   portent soit sur la façade, soit sur ce solveur. Tous passent (relancés le
   12/12/2026).

   * **EPANET 2** (US EPA), réseaux de référence Net1, Net2 et Net3 :
     ``test/Reference/test_epanet_net1_net2_net3.py``. Écarts relevés : débits à
     0,01 / 0,06 / 0,064 % du plus grand débit, charges à 7 / 3,5 / 15 mm ;
     tolérances du test 0,2 % et 5 cm. Sauté si ``wntr`` n'est pas installé.
   * **Menon 2010**, *Piping Calculations Manual*, éq. 2.38 (répartition entre
     deux conduites en parallèle) : ``test/Hydraulic/test_hazen_williams_menon.py``,
     rapport de débits retrouvé à 2e-3 près sur trois couples de conduites.
   * **Façade** : ``test/Core/test_service_facade.py`` vérifie que le résultat
     est exactement celui de l'appel direct du solveur nodal (la façade
     n'ajoute aucun calcul), que scène et modèle donnent le même résultat, et
     qu'une non-convergence est un résultat et non une erreur.
   * **Scènes livrées** : ``test/Hydraulic/test_examples_hydrauliques_valides.py``
     exige que chaque exemple de « 3 - Hydraulique », dont « Pompe et vanne
     d'équilibrage », se traduise, converge et reste physiquement cohérent (pas
     de pression sous la pression de vapeur, pas de pompe à contre-sens).

   * **Noyaux de singularités** (``*Kernel``) :
     ``test/Core/test_singularity_backend_kernels.py`` et
     ``test/Core/test_hydraulic_kernels.py`` vérifient que chaque noyau rend
     exactement ce que rend le composant appelé directement. Les coefficients
     sont donc ceux des composants, validés dans leurs propres pages
     (Idel'chik, Crane, ASHRAE) : voir :doc:`004-hydraulic/index`.

----

Pour aller plus loin
====================

- :doc:`ports_connexions` — ce que transporte un port et dans quelles unités ;
- :doc:`004-hydraulic/index` — chaque modèle hydraulique, et son nœud dans
  l'interface ;
- :doc:`interface/scenes` — les scènes livrées et leur résultat après
  **Simuler** ;
- :doc:`api` — les imports des modèles un par un.
