.. _simulation_temporelle:

Lancer une simulation temporelle
================================

Le bouton **Simuler** de PyqtSimulator calcule un **régime permanent** : une
photo du réseau. L'entrée **Simuler ▾ > Simulation temporelle…** calcule un **film** :
l'évolution, pas de temps après pas de temps, de ce qui a une mémoire — le
niveau d'une bâche, l'intégrale d'un régulateur PID. À chaque pas, le réseau
hydraulique est résolu (solveur nodal), puis les régulations agissent.

.. figure:: ../images/schema_simulation_temporelle.svg
   :alt: Régime permanent contre simulation temporelle — une photo figée d'un
         côté, une courbe pas de temps après pas de temps de l'autre
   :width: 100%
   :align: center

   **Simuler** donne une photo : les débits se stabilisent, le niveau ne bouge
   pas, rien n'a de mémoire. **Simulation temporelle** donne un film : à chaque
   pas, le réseau est résolu puis les régulations agissent, et seuls les
   éléments qui ont une mémoire (bâche, PID) évoluent.

   Attention au cas en bas de figure : le ballon stratifié n'utilise ni l'un ni
   l'autre — il a sa propre horloge, interne au nœud
   (:doc:`ballon_stratifie_temps`).


Ce que le bouton simule, et ce qu'il ne simule pas :

.. list-table::
   :header-rows: 1
   :widths: 30 30 40

   * - Élément de la scène
     - Pris en charge par
     - Page
   * - Bâche à niveau variable, pompe régulée sur niveau
     - **Simulation temporelle**
     - :doc:`bache_niveau`
   * - Nœud « PID » relié à un capteur et à une vanne
     - **Simulation temporelle**
     - :doc:`regulation_pid`
   * - Tout équipement relié à un nœud « Séries chronologiques »
     - **Simulation temporelle**, pas à pas
     - :doc:`../interface/noeud_series_chronologiques`
   * - Ballon, batterie, sonde à constante de temps, tuyau à retard
     - **Simulation temporelle**, pas à pas ; le ballon stratifié a aussi sa
       propre horloge, dans le nœud
     - :doc:`ballon_stratifie_temps`
   * - Chambre froide bang-bang
     - sa propre boucle (durée saisie dans le nœud)
     - :doc:`chambre_froide`
   * - Fermeture brutale d'une vanne
     - **Simuler ▾ > Coup de bélier…**
     - :doc:`coup_de_belier`

Le mode est choisi par la scène :

* **réseau hydraulique avec bâche ou PID** : le réseau est intégré par
  ``HydraulicNetwork.simulate`` ;
* **toute autre scène** (depuis la version 202612241600) : elle est calculée pas
  à pas. À chaque pas, les séries prennent la valeur de l'instant, les
  équipements à mémoire avancent du pas, les autres sont en régime permanent.

En mode pas à pas, le pas choisi se compare à celui du fichier : plus petit, la
valeur est tenue ; plus grand, le fichier est agrégé avec les méthodes choisies
dans le nœud. La simulation s'arrête à la fin du fichier.

Une scène où rien ne varie dans le temps est refusée, avec la raison : série non
reliée, ou aucun équipement à mémoire.

----

Dans l'IHM
----------

1. Ouvrir ou construire la scène, puis cliquer **Simulation temporelle** dans
   la barre d'outils.
2. Saisir la **durée simulée** et choisir son unité : secondes, minutes, heures,
   jours ou semaines (un an au plus). Proposé : 2 minutes si la scène contient
   un PID (une régulation se joue en secondes), 6 heures sinon (une bâche se
   vide en heures). Votre dernière saisie reste sur le poste et revient à
   l'ouverture suivante.
3. Saisir le **pas de temps**, avec sa propre unité (de 0,01 s à 1 jour).
   Proposé : 1 seconde avec un PID, 1 minute sinon. Le nombre de pas s'affiche
   dessous. Le pas ne peut pas dépasser le « Pas PID » d'un régulateur (voir
   :doc:`regulation_pid`).
4. La fenêtre **Simulation temporelle** s'ouvre : courbes (niveaux des bâches,
   puissance des pompes, mesure/consigne et ouverture de chaque PID) et, en
   dessous, un résumé — durée, nombre de pas, « terminée » ou « INTERROMPUE »,
   énergie de chaque pompe, événements (⚠ bâche vide, débordement, régime non
   convergé).
   En mode pas à pas : un graphique par unité, avec les grandeurs qui varient, et
   l'export CSV de toutes les valeurs.
5. La fenêtre n'est pas bloquante : fermez-la, le bouton **Résultats
   temporels** la rouvre.

Chaque nœud garde son **historique horodaté** : l'onglet « Résultats » du nœud
affiche une ligne par instant simulé, et l'export CSV du nœud l'enregistre. Il
est effacé au calcul suivant. Les valeurs saisies (niveau initial, ouverture de
vanne) ne sont **jamais modifiées** par la simulation.

Le schéma d'intégration est celui de ``HydraulicNetwork.simulate`` : ``heun``
(prédicteur-correcteur, deux résolutions par pas) dans l'IHM ; ``euler``
(celui d'EPANET) disponible en Python.

----

Exemple : l'historique d'une simulation, en Python
--------------------------------------------------

Le bouton appelle ``simulate_scene`` ; on peut l'appeler sans IHM sur n'importe
quelle scène enregistrée. Ici, l'exemple livré « Régulation de débit par PID »,
40 s au pas de 1 s :

.. code-block:: python

   import json
   from pathlib import Path

   import PyqtSimulator
   from PyqtSimulator.time_simulation_dialog import pid_summary_lines
   from energysystemmodels import adapters      # passerelle scène IHM -> calcul

   legacy_scene_to_model = adapters.legacy_scene_to_model
   simulate_scene = adapters.nodal_network.simulate_scene

   EXEMPLES = Path(PyqtSimulator.__file__).parent / "json"
   fichier = EXEMPLES / "3 - Hydraulique" / "Regulation" / "Regulation de debit par PID.json"
   scene = json.loads(fichier.read_text(encoding="utf-8"))

   model = legacy_scene_to_model(scene).model
   sim, tr = simulate_scene(model, 40.0, 1.0, signal_links=scene["signal_links"])

   print(f"{sim.steps} pas, terminée : {sim.completed}, événements : {sim.events}")
   print(*pid_summary_lines(sim), sep="\n")      # le résumé de la fenêtre
   print(f"Débit final : {sim.pid_loops[0].final_measurement:.3f} m³/h")

   # Historique horodaté : un DataFrame par nœud, une colonne par instant
   titres = {str(n["id"]): n["title"] for n in scene["nodes"]}
   historique = {titres[cid]: df for cid, df in sim.component_history.items()}
   print(list(historique))

   vanne = historique["Vanne de régulation (Kvs 25)"]
   print(vanne.loc[["opening", "kv_effective", "delta_p"]].T.iloc[::10].astype(float).round(3))

Sortie réelle :

.. code-block:: text

   40 pas, terminée : True, événements : []
   PID débit : consigne 9 m³/h, mesure 8.968 m³/h, ouverture vanne 75.8 %
   Débit final : 8.990 m³/h
   ['Bâche / vase', 'Pompe', 'Aller DN40', 'Vanne de régulation (Kvs 25)', 'Retour DN40', 'Retour bâche', 'Débit branche', 'PID débit']
         opening  kv_effective     delta_p
   0.0     0.560         5.353  127119.559
   10.0    0.558         5.316  127603.094
   20.0    0.557         5.307  127709.827
   30.0    0.767        11.068   67572.837
   40.0    0.758        10.731   70127.764

Ce qu'on lit : la vanne est ouverte à 56 % pendant les 30 premières secondes,
son Kv effectif vaut 5,3 m³/h et elle « mange » 1,27 bar ; après l'échelon de
consigne, elle s'ouvre à 76 %, son Kv double et sa perte de charge tombe à
0,7 bar. Chaque nœud a son tableau : ``historique["Pompe"]`` donne la hauteur et
la puissance hydraulique de la pompe à chaque instant.

L'export se fait comme pour tout ``DataFrame`` :

.. code-block:: python

   # suite : enregistrer l'historique de la vanne, une ligne par instant
   vanne.T.to_csv("historique_vanne.csv", sep=";", decimal=",")
   print(vanne.T.shape)

Sortie réelle :

.. code-block:: text

   (41, 8)

41 lignes : l'instant initial plus les 40 pas.

----

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 22 18 60

   * - Paramètre
     - Dans l'IHM
     - Effet
   * - ``duration_s``
     - Durée simulée (min)
     - Durée du film. En Python, en **secondes**.
   * - ``dt_s``
     - Pas de temps (s)
     - Finesse du film. Plus petit : plus précis, plus long. Plafonné par le
       « Pas PID » de chaque régulateur.
   * - ``method``
     - — (``heun``)
     - ``"heun"`` (ordre 2, deux résolutions par pas) ou ``"euler"``
       (EPANET, une résolution par pas).
   * - ``signal_links``
     - liaisons de signal
     - Liste des liaisons de la scène (``scene["signal_links"]``) : sans elles,
       aucun PID n'est câblé.

Variante : un pas de temps deux fois plus fin
---------------------------------------------

.. code-block:: python

   # variante : pas de 0,5 s au lieu de 1 s (autorisé : inférieur au Pas PID)
   sim_fin, _ = simulate_scene(model, 40.0, 0.5, signal_links=scene["signal_links"])
   boucle = sim_fin.pid_loops[0]
   print(f"{sim_fin.steps} pas, débit final {boucle.final_measurement:.3f} m³/h, "
         f"ouverture finale {100 * boucle.trace['output'][-1]:.1f} %")

Sortie réelle :

.. code-block:: text

   80 pas, débit final 8.974 m³/h, ouverture finale 75.7 %

Deux fois plus de pas pour un résultat voisin : à t = 40 s, dix secondes après
l'échelon, le débit n'a pas tout à fait rejoint 9 m³/h dans les deux cas
(8,990 et 8,974 m³/h). Le PID agit alors toutes les 0,5 s ; son intégrale
utilise l'écart de temps réel entre deux actions, donc son réglage reste
cohérent. L'inverse (un pas **plus grand** que le Pas PID) est refusé.

----

Pièges
------

- La durée se saisit en **minutes** dans l'IHM, en **secondes** en Python.
- **Pompe commandée par deux niveaux** : ne lisez pas le niveau à un instant précis. La
  pompe ne bascule qu'à un pas de temps ; le retard s'ajoute à chaque cycle. Dans
  l'exemple livré, le niveau après 6 h change de 25 cm entre un pas de 300 s et un pas de
  30 s. Lisez plutôt les niveaux extrêmes et les kWh par m³ pompé (contrôle ci-dessous).
- Le réseau est **isotherme** : les températures n'évoluent pas pendant la
  simulation temporelle. Pour un stockage thermique, voir
  :doc:`ballon_stratifie_temps`.
- Un PID lit la mesure du **pas précédent** (régulateur échantillonné) :
  la trace ``measurement`` a un pas de retard sur le régime ; la valeur
  ``final_measurement`` est celle du dernier régime résolu.
- Lancer **Simuler** après une simulation temporelle efface l'historique
  horodaté des nœuds.

Contrôle
--------

Comptez une à deux minutes de calcul.

.. code-block:: python

   import numpy as np

   # 1. régulation de débit : après 120 s, la mesure doit rejoindre la consigne de 9 m³/h
   for pas in (1.0, 0.5):
       sim, tr = simulate_scene(model, 120.0, pas, signal_links=scene["signal_links"])
       pid = sim.pid_loops[0]
       print(f"PID, pas {pas} s : {pid.final_measurement:.4f} m³/h, "
             f"ouverture {100 * pid.trace['output'][-1]:.2f} %")
   v = {titres[c]: df for c, df in sim.component_history.items()}["Vanne de régulation (Kvs 25)"].T.iloc[-1]
   a_la_main = (9.0 / v["kv_effective"]) ** 2 * tr.network.rho / 999.1         # bar, eau à 15 °C : 999,1 kg/m³
   print(f"vanne : (Q/Kv)² = {a_la_main:.4f} bar, modèle {v['delta_p'] / 1e5:.4f} bar")

   # 2. remplissage d'une bâche de 3 m² : marche de la pompe à 2 m, arrêt à 3 m, sur 6 h
   fichier = EXEMPLES / "3 - Hydraulique" / "Baches" / "Remplissage regule par niveau.json"
   bache = json.loads(fichier.read_text(encoding="utf-8"))
   for method, pas in (("heun", 300.0), ("heun", 60.0), ("heun", 30.0), ("euler", 60.0)):
       sim, tr = simulate_scene(legacy_scene_to_model(bache).model, 6 * 3600.0, pas, method=method)
       h = np.array(next(iter(sim.levels.values())))
       entree, sortie = (np.sum(np.array(q[:-1]) * np.diff(sim.times)) / tr.network.rho
                         for q in sim.flows.values())                           # m³
       kWh = sum(sim.pump_energy_kWh.values())
       print(f"{method}, pas {pas:3.0f} s : niveau {h.min():.3f} à {h.max():.3f} m, final {h[-1]:.3f} m ; "
             f"stock {3 * (h[-1] - h[0]):+.3f} m³, entrées - sorties {entree - sortie:+.3f} m³ ; "
             f"{kWh:.3f} kWh, {1000 * kWh / entree:.1f} Wh/m³")

Sortie réelle :

.. code-block:: text

   PID, pas 1.0 s : 9.0000 m³/h, ouverture 75.91 %
   PID, pas 0.5 s : 9.0000 m³/h, ouverture 75.91 %
   vanne : (Q/Kv)² = 0.6990 bar, modèle 0.6990 bar
   heun, pas 300 s : niveau 1.973 à 3.014 m, final 1.980 m ; stock -1.559 m³, entrées - sorties -1.538 m³ ; 0.635 kWh, 61.9 Wh/m³
   heun, pas  60 s : niveau 1.991 à 3.027 m, final 2.063 m ; stock -1.310 m³, entrées - sorties -1.305 m³ ; 0.651 kWh, 62.0 Wh/m³
   heun, pas  30 s : niveau 1.996 à 3.015 m, final 2.230 m ; stock -0.810 m³, entrées - sorties -0.808 m³ ; 0.680 kWh, 62.0 Wh/m³
   euler, pas  60 s : niveau 1.991 à 3.029 m, final 2.064 m ; stock -1.307 m³, entrées - sorties -1.307 m³ ; 0.651 kWh, 62.0 Wh/m³

.. admonition:: Validation : régime final et bilan d'eau refaits à la main
   :class: validation

   **Source** : aucun cas publié pour ces deux scènes. Le même calcul pas à pas est comparé à
   une solution exacte et au réseau Net1 d'EPANET dans :doc:`bache_niveau`, et les régulateurs
   à un article dans :doc:`regulation_pid`.
   **Montage** : section ci-dessus (code exécuté).

   .. list-table::
      :header-rows: 1
      :widths: 46 18 18 18

      * - Grandeur
        - Attendu
        - Modèle
        - Écart
      * - Débit régulé après 120 s
        - 9 m³/h
        - 9,0000 m³/h
        - 0
      * - Perte de charge de la vanne
        - 0,6990 bar
        - 0,6990 bar
        - moins de 0,1 %
      * - Variation du stock sur 6 h, ``euler``, 60 s
        - −1,307 m³
        - −1,307 m³
        - moins de 1 L
      * - Variation du stock sur 6 h, ``heun``, 60 s
        - −1,305 m³
        - −1,310 m³
        - 5 L
      * - Variation du stock sur 6 h, ``heun``, 300 s
        - −1,538 m³
        - −1,559 m³
        - 21 L

   **Ce que disent les chiffres.** « Attendu » est, pour le stock, la somme des débits enregistrés
   au début de chaque pas. ``euler`` fait la même somme. ``heun`` utilise aussi un débit en fin de
   pas, d'où l'écart, qui diminue avec le pas.

   **Conclusion.** La régulation rejoint sa consigne et l'eau est conservée. L'énergie par m³
   pompé ne dépend presque pas du pas (61,9 à 62,0 Wh/m³) ; le niveau final et l'énergie totale
   en dépendent. Les fenêtres et l'export de l'interface ne sont pas contrôlés ici.

Voir aussi
----------

- :doc:`regulation_pid`, :doc:`bache_niveau` — les deux mécanismes que ce
  bouton anime ;
- :doc:`../004-hydraulic/resolution_circuit` — le calcul permanent répété à
  chaque pas.
