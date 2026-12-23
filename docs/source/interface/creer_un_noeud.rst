.. _creer_un_noeud:

Développer un nœud de l'interface
=================================

Cette page s'adresse à qui veut **ajouter un modèle à la palette**. Pour se servir
de l'interface, voir :doc:`../gui_tools`.

Convention des ports
--------------------

Les connexions échangent des listes Python courtes. Cette convention rend les
graphes faciles à sérialiser dans les fichiers ``.json``.

.. list-table::
   :header-rows: 1

   * - Type de flux
     - Format échangé
     - Unités
   * - Fluide thermodynamique
     - ``[fluid, F, P, h]``
     - ``fluid`` en chaîne, ``F`` en kg/s, ``P`` en bar, ``h`` en kJ/kg
   * - Air humide
     - ``[w, F, P, h]``
     - ``w`` en g/kg d'air sec, ``F`` en kg/s, ``P`` en bar, ``h`` en kJ/kg

Les helpers de ``PyqtSimulator.nodes.esm_node_helpers`` assurent la conversion
entre ces listes et les objets de la bibliothèque :

``make_fluid_port(arr)``
   Convertit ``[fluid, F, P, h]`` vers un ``FluidPort``.

``fluid_out(port)``
   Convertit un ``FluidPort`` de sortie vers la liste standard.

``make_air_port(arr)`` et ``air_out(port)``
   Appliquent la même logique aux ports d'air humide.

Le routage est assuré par ``CalcNode.getOutputValue(index)``. Pour un nœud à
une seule sortie, la valeur est directement ``[fluid, F, P, h]``. Pour un nœud
multi-sorties, la valeur devient ``[[fluid, F1, P, h], [fluid, F2, P, h]]`` et
l'index du socket permet de choisir la bonne branche.

Cycle d'évaluation
------------------

Lorsqu'un paramètre est modifié, le nœud est marqué comme sale et ses
descendants doivent être recalculés. L'évaluation d'un nœud de sortie remonte
le graphe jusqu'aux sources, puis propage les valeurs vers l'aval.

.. figure:: ../images/schema_ihm_evaluation.svg
   :alt: Cycle d'évaluation d'un graphe
   :align: center
   :width: 100%

   Les champs Qt déclenchent ``onInputChanged``. Le nœud aval demande ensuite
   l'évaluation des nœuds amont, récupère leurs valeurs et appelle son modèle
   physique.

Créer un nouveau nœud
---------------------

Pour exposer un modèle EnergySystemModels dans l'interface, dériver de la
classe ``CalcNode`` (``PyqtSimulator.nodes.esm_node_helpers``), comme le font
les 185 nœuds livrés. Elle évite de réécrire l'interface Qt, la
sérialisation et les labels de résultats. Le nom ``ESMNode``, qu'on rencontre
dans d'anciens scripts, n'est plus qu'un alias de compatibilité de
``CalcNode``.

Un nœud déclaratif contient :

``op_code``
   Identifiant numérique unique dans ``PyqtSimulator.calc_conf``.

``op_title``
   Nom affiché dans la palette.

``icon``
   Chemin de l'icône affichée dans la liste.

``INPUTS`` et ``OUTPUTS``
   Sockets d'entrée et de sortie.

   Pour un composant simple, ``OUTPUTS = [1]`` suffit. Pour un composant à
   deux sorties, utiliser ``OUTPUTS = [1, 1]`` et retourner une liste de deux
   ports dans le même ordre que les sockets. Extrait de ``nodes/splitter.py``
   (le séparateur de débit) :

   .. code-block:: python

      OUTPUTS = [1, 1]

      def evalOperation(self, input1, input2):
          ...
          self.value = [fluid_out(M.Outlet_b), fluid_out(M.Outlet_c)]
          return self.value

``FIELDS``
   Champs numériques affichés sous forme de ``QLineEdit``.

``CHOICES``
   Listes déroulantes affichées sous forme de ``QComboBox``.

``RESULTS``
   Labels de sortie mis à jour par le calcul.

``evalOperation(...)``
   Code métier : lecture des entrées, appel du modèle, affichage des résultats,
   retour de la valeur de sortie.

Exemple réel : nœud Batterie chaude
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Le nœud de la batterie chaude d'une CTA est le plus court des nœuds livrés, et
il montre toute la structure. Extrait intégral de ``nodes/heating_coil.py`` :

.. code-block:: python

   from PyqtSimulator.calc_conf import register_node, OP_NODE_HEATING_COIL
   from PyqtSimulator.nodes.esm_node_helpers import CalcNode, make_air_port, air_out

   from AHU import HeatingCoil
   from AHU.Connect import Air_connect


   @register_node(OP_NODE_HEATING_COIL)
   class CalcNode_heating_coil(CalcNode):
       icon = "icons/cta_batterie_chaude.svg"
       op_code = OP_NODE_HEATING_COIL
       op_title = "Heating Coil"
       content_label_objname = "calc_node_heating_coil"

       # Entrée et sortie rapprochées un peu du centre (dx en px écran : +13 pousse
       # l'entrée vers la droite, −13 pousse la sortie vers la gauche).
       SOCKET_POS_INPUTS = [("left", 60, 20)]
       SOCKET_POS_OUTPUTS = [("right", 60, -20)]

       INPUTS = [2]
       OUTPUTS = [1]
       HEIGHT = 250
       FIELDS = [
           ("pdrop", "Perte de pression (bar)", 0.001),
           ("ttarget", "Temp. cible (°C)", 20),
       ]
       RESULTS = [
           ("qth", "Qth(kW)"),
       ]

       def evalOperation(self, input1, input2):
           a = make_air_port(input1)
           HEATING_COIL = HeatingCoil.Object()
           Air_connect(HEATING_COIL.Inlet, a)
           HEATING_COIL.P_drop = 1e5 * self.num("pdrop")
           HEATING_COIL.To_target = self.num("ttarget")
           HEATING_COIL.calculate()
           # Publie le modele pour le releve de flux du noeud << Etude de pincement >>
           self._model = HEATING_COIL
           self.show_result("qth", "%.3f" % HEATING_COIL.Q_th)
           self.value = air_out(HEATING_COIL.Outlet)
           return self.value

Ce qu'il faut y lire :

* ``make_air_port(input1)`` reconstruit un ``AirPort`` depuis ce que la socket
  d'entrée reçoit, et ``air_out(...)`` fait l'inverse pour la sortie. Pour un
  fluide, les équivalents sont ``make_fluid_port`` et ``fluid_out``.
* Le modèle est relié à ce port par ``Air_connect(aval.Inlet, amont)``, comme
  dans un script : voir :doc:`../ports_connexions`.
* **Les unités se convertissent dans le nœud.** Le champ affiché est en bar,
  le modèle attend des pascals : d'où ``1e5 * self.num("pdrop")``. La consigne
  ``To_target`` est déjà en °C et ``Q_th`` déjà en kW : aucun facteur.
* **Publier le modèle** : ``self._model = HEATING_COIL``. C'est lui qui remplit l'onglet
  Résultats (son ``.df``) et la liste des grandeurs à envoyer vers un afficheur. Si
  ``_model`` sert déjà à autre chose, ou ne doit pas être relevé par l'étude de pincement,
  écrire ``self._signal_model = <modèle>`` après le dernier ``calculate()``.
* Le titre affiché dans la palette est ``op_title`` — ici « Heating Coil ».

Enregistrer le nœud dans la palette
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Ajouter un code unique dans ``PyqtSimulator.calc_conf``.
2. Décorer la classe avec ``@register_node(OP_NODE_...)``.
3. Placer le fichier dans ``PyqtSimulator/nodes``.
4. Vérifier que le module est importé. Le fichier ``nodes/__init__.py`` importe
   automatiquement les fichiers ``.py`` du dossier.
5. Relancer ``PyqtSimulator``. Le nœud doit apparaître dans la palette.

Exemple de réservation d'opcode — extrait de ``calc_conf.py``, qui en déclare
186 :

.. code-block:: python

   OP_NODE_HEATING_COIL = 200

Bonnes pratiques de développement
---------------------------------

Utiliser des noms de champs explicites
   Le libellé doit contenir l'unité : ``Puissance nominale (kW)``,
   ``Pression sortie (bar)``, ``Rendement (-)``.

Limiter la logique Qt dans les nœuds
   Pour les nouveaux modèles, dériver de ``CalcNode`` et garder le code métier
   dans ``evalOperation``.

Valider les unités à chaque conversion
   Les ports internes des modèles utilisent souvent le pascal et le joule par
   kilogramme. Les graphes utilisent plutôt le bar et le kJ/kg.

Afficher les résultats utiles localement
   Un nœud de composant peut afficher ses indicateurs propres : puissance,
   rendement, température de sortie, humidité relative, COP, perte de charge.

Tester avec un graphe minimal
   Avant d'intégrer un composant complexe, tester ``Source -> composant ->
   Sortie``. Ajouter ensuite les branches multiples.

Documenter le comportement
   Chaque nouveau nœud important doit avoir un exemple dans la documentation :
   schéma du graphe, paramètres, résultats attendus, limites et figure si une
   méthode ``plot()`` existe.

Résultats et figures dans la documentation
------------------------------------------

La documentation doit distinguer trois types de visuels :

``Schéma de graphe``
   Figure pédagogique montrant les nœuds et les connexions. Ces schémas sont
   générés depuis ``docs/source/diagrams/*.json`` par
   ``docs/generate_diagrams.py``.

``Table de résultats``
   Valeurs numériques issues d'un exemple reproductible. Les unités doivent
   être visibles dans l'en-tête ou dans la première colonne.

``Plot du modèle``
   Figure produite par une méthode réelle de la bibliothèque : par exemple
   ``ch.plot()``, ``calc.plot()`` ou ``calc.plot_detail()``. Il ne faut pas
   remplacer ces méthodes par un tracé manuel arbitraire lorsque le modèle
   fournit déjà sa propre fonction de visualisation.

Workflow recommandé pour une page d'exemple :

1. Décrire le cas étudié et les hypothèses.
2. Afficher le schéma des nœuds connectés.
3. Donner le code minimal reproductible.
4. Afficher les résultats dans une table.
5. Afficher les plots réellement générés par les fonctions du modèle.
6. Ajouter une courte interprétation métier.

Générer les schémas et plots
----------------------------

Depuis le dépôt ``EnergySystemModels-fr`` :

.. code-block:: powershell

   cd EnergySystemModels-fr
   python docs\generate_diagrams.py

Pour les plots réellement exposés par les modèles (les deux dépôts sont côte à
côte) :

.. code-block:: powershell

   pip install energysystemmodels
   cd EnergySystemModels-fr
   $env:PYTHONIOENCODING = "utf-8"
   python docs\generate_model_plots.py

Le fichier ``generate_model_plots.py`` doit rester strict : il appelle les
méthodes de plot de la bibliothèque et sauvegarde les figures dans
``docs/source/images``. Les figures de remplacement ne sont acceptables que
pour les exemples sans méthode graphique déterministe, et elles doivent être
signalées comme telles dans le script.

Construire la documentation
---------------------------

.. code-block:: powershell

   cd EnergySystemModels-fr
   python -m sphinx -b html docs\source docs\_build\html

Ouvrir ensuite ``docs\_build\html\index.html`` pour vérifier la mise en
forme. Contrôler en particulier :

1. Les chemins ``.. figure:: images/...``.
2. Les unités dans les tableaux.
3. La lisibilité des schémas sur une largeur réduite.
4. La présence des plots lorsque l'exemple appelle une méthode ``plot``.

Dépannage
---------

Un nœud n'apparaît pas dans la palette
   Vérifier l'opcode, le décorateur ``@register_node``, le nom du fichier dans
   ``PyqtSimulator/nodes`` et les erreurs d'import au démarrage.

Un résultat ne se met pas à jour
   Avec ``CalcNode``, les champs de ``FIELDS`` et ``CHOICES`` marquent seuls le nœud
   « à recalculer ». Il faut ensuite cliquer sur **Simuler**.

Un plot manque dans ReadTheDocs
   Vérifier que la figure est générée dans ``docs/source/images`` avant le build
   et que le document référence exactement le bon nom de fichier.

Checklist pour finaliser un exemple
-----------------------------------

Avant de considérer une page comme complète :

1. Le scénario est compréhensible sans lire le code source.
2. Les nœuds et connexions sont schématisés.
3. Les paramètres d'entrée sont listés avec unités.
4. Les résultats sont affichés dans une table lisible.
5. Les plots existants du modèle sont affichés.
6. Les limites de validité sont indiquées.
7. Le code est reproductible depuis un environnement propre.
8. Le build Sphinx passe sans erreur liée à la page.
