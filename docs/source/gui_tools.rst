.. _gui_tools:

Interface graphique — PyqtSimulator
===================================

EnergySystemModels contient plusieurs briques visuelles pour construire,
tester et présenter des modèles énergétiques. Cette page sert de guide de
travail : elle explique comment lancer le simulateur PyQt, comment lire un
graphe, comment ajouter un nouveau nœud et comment documenter les résultats
avec les figures réellement produites par la bibliothèque.

Vue d'ensemble
--------------

Le simulateur graphique principal est ``PyqtSimulator``. Il s'appuie sur le
moteur ``NodeEditor`` pour manipuler des nœuds et des connexions, puis appelle
les modèles physiques de la bibliothèque : compresseur, échangeur, pompe,
batterie, humidificateur, réchauffeur, etc.

.. figure:: images/schema_ihm_architecture.svg
   :alt: Architecture du simulateur PyQt
   :align: center
   :width: 100%

   Architecture générale : la fenêtre PyQt héberge une scène NodeEditor, les
   nœuds enregistrés appellent les modèles EnergySystemModels, puis les valeurs
   sont affichées ou sauvegardées.

Le principe d'utilisation est toujours le même :

1. Lancer l'interface.
2. Créer une nouvelle scène.
3. Glisser des nœuds depuis la palette.
4. Relier les sorties aux entrées.
5. Renseigner les paramètres.
6. Évaluer le graphe ou le nœud de sortie.
7. Sauvegarder le projet au format ``.json``.

Deux catalogues complètent cette page : les **scènes d'exemple** livrées avec
l'interface (ce que chacune montre et ce qu'elle calcule réellement) et la liste
**complète des nœuds** de la palette, avec le modèle Python que chacun enveloppe.

.. toctree::
   :maxdepth: 1
   :titlesonly:

   interface/scenes
   interface/noeuds
   interface/noeud_paroi_composite
   interface/noeud_series_chronologiques

Installation et lancement
-------------------------

L'interface est **livrée avec la bibliothèque** : la distribution publiée sur
PyPI contient ``PyqtSimulator`` et ses schémas d'exemple. Aucun clone du dépôt
source n'est nécessaire pour s'en servir.

.. code-block:: console

   pip install energysystemmodels
   python -m PyqtSimulator

Les versions publiées du 3 au 9 décembre 2026 ne démarrent pas : voir
:ref:`quickstart_interface`.

La forme ``python -m PyqtSimulator.main`` fonctionne également. ``PyQt5`` est
nécessaire ; s'il manque, l'installer explicitement (``pip install PyQt5``).

Le script crée une ``QApplication``, applique le style ``Fusion`` puis ouvre
``CalculatorWindow``. La fenêtre contient une zone MDI et une palette de nœuds.
Chaque élément de la palette vient du registre ``CALC_NODES``.

Dépannage rapide
----------------

Si le simulateur ne démarre pas, vérifier dans cet ordre :

1. ``PyQt5`` est installé dans l'environnement actif.
2. Le paquet ``energysystemmodels`` est installé dans **cet** environnement
   (``pip show energysystemmodels``) — pas dans un autre interpréteur.
3. L'environnement virtuel est bien activé.

Commandes de vérification :

.. code-block:: console

   python -c "import PyQt5; print('PyQt5 OK')"
   python -c "import PyqtSimulator; print('PyqtSimulator OK')"

Symptômes fréquents et causes probables :

.. csv-table::
   :header: "Symptôme", "Cause probable", "Correctif"
   :widths: 36, 26, 38

   "``ModuleNotFoundError: No module named 'PyQt5'``", "Dépendance GUI absente", "Installer ``PyQt5`` dans le bon environnement Python"
   "``ModuleNotFoundError: No module named 'PyqtSimulator'``", "paquet absent de l'environnement actif", "``pip install energysystemmodels``"
   "Fenêtre qui s'ouvre puis se ferme immédiatement", "Environnement Python incohérent", "Réactiver le venv puis relancer la commande standard"

Interface PyqtSimulator
-----------------------

La fenêtre principale regroupe les éléments suivants :

``Nodes``
   Palette latérale. Elle liste les classes enregistrées par
   ``@register_node(...)``. Un glisser-déposer crée un nœud dans la scène.

``Zone de travail``
   Scène NodeEditor. Les nœuds y sont placés, déplacés et connectés.

``Menu fichier``
   Création, ouverture et sauvegarde des graphes. Les projets sont stockés en
   JSON par le moteur NodeEditor.

``Menu contextuel``
   Clic droit sur un nœud pour l'évaluer, le marquer invalide ou forcer le
   recalcul de ses descendants. Clic droit sur une connexion pour choisir le
   type de courbe.

``Nœud Output``
   Nœud d'affichage final. Il déclenche l'évaluation amont et présente le
   fluide, le débit, la pression, l'enthalpie, la température et le débit
   volumique.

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

Lecture d'un graphe
-------------------

Pour un graphe simple ``Source -> Réchauffeur -> Output`` :

.. figure:: images/schema_ihm_rechauffeur.svg
   :alt: Graphe source, réchauffeur, sortie
   :align: center
   :width: 100%

   Le nœud source fournit le fluide. Le réchauffeur convertit la liste d'entrée
   en ``FluidPort``, appelle le modèle ``Heater.Object`` puis renvoie une liste
   de sortie compatible avec ``Output``.

Exemple d'utilisation :

1. Ajouter un nœud ``Source``.
2. Choisir le fluide, par exemple ``Water`` ou ``R134a``.
3. Définir le débit, la température et la pression.
4. Ajouter un nœud ``Réchauffeur``.
5. Renseigner ``Puissance nominale`` et ``Taux de charge``.
6. Ajouter un nœud ``Output``.
7. Relier ``Source`` vers ``Réchauffeur``, puis ``Réchauffeur`` vers
   ``Output``.
8. Évaluer ``Output``.

Résultat attendu : ``Output`` affiche l'état de sortie, tandis que le nœud
``Réchauffeur`` affiche directement la puissance transférée et la température
de sortie.

Graphes avec plusieurs sorties
------------------------------

Certains composants possèdent plusieurs sorties physiques. C'est le cas du
``Diviseur``, du ``Séparateur liq/vap`` et du ``Ballon de flash``. Dans ces
cas, le nœud renvoie une liste de valeurs, une par socket de sortie.

.. figure:: images/schema_ihm_diviseur.svg
   :alt: Exemple de nœud Diviseur avec deux sorties
   :align: center
   :width: 100%

   Le ``Diviseur`` conserve le même fluide, la même pression et la même
   enthalpie sur les deux branches. Seul le débit est réparti entre les deux
   sorties selon le ratio saisi.

Exemple d'utilisation du ``Diviseur`` :

1. Ajouter une ``Source`` avec un débit de ``1.0 kg/s``.
2. Ajouter un nœud ``Diviseur``.
3. Régler ``Fraction vers sortie 1`` à ``0.30``.
4. Ajouter deux nœuds ``Output``.
5. Relier la première sortie du ``Diviseur`` vers ``Output 1``.
6. Relier la deuxième sortie du ``Diviseur`` vers ``Output 2``.
7. Évaluer les deux sorties.

Résultat attendu :

.. list-table::
   :header-rows: 1

   * - Branche
     - Débit attendu
     - Commentaire
   * - Sortie 1
     - ``0.30 kg/s``
     - Fraction ``Ratio`` du débit d'entrée
   * - Sortie 2
     - ``0.70 kg/s``
     - Fraction ``1 - Ratio`` du débit d'entrée

Le routage est assuré par ``CalcNode.getOutputValue(index)``. Pour un nœud à
une seule sortie, la valeur est directement ``[fluid, F, P, h]``. Pour un nœud
multi-sorties, la valeur devient ``[[fluid, F1, P, h], [fluid, F2, P, h]]`` et
l'index du socket permet de choisir la bonne branche.

Stockage et calcul pas-à-pas
----------------------------

Le nœud ``Ballon de stockage`` expose le modèle ``MixedStorage``. Il estime la
température d'un ballon mélangé après un pas de temps, à partir de la
température initiale, du volume, du débit entrant et des pertes vers
l'ambiance.

.. figure:: images/schema_ihm_ballon.svg
   :alt: Exemple de ballon de stockage dans PyqtSimulator
   :align: center
   :width: 100%

   Le nœud reçoit un flux entrant, calcule l'état du ballon après ``dt`` puis
   renvoie un flux de sortie dont l'enthalpie correspond à la température du
   ballon.

Paramètres principaux :

.. list-table::
   :header-rows: 1

   * - Paramètre
     - Signification
     - Unité
   * - ``Volume``
     - Volume d'eau ou de fluide dans le ballon
     - m³
   * - ``T° initiale``
     - Température du ballon au début du pas de temps
     - °C
   * - ``T° ambiante``
     - Température extérieure pour le calcul des pertes
     - °C
   * - ``Coeff U pertes``
     - Coefficient global de pertes thermiques
     - W/m²/K
   * - ``Surface pertes``
     - Surface d'échange vers l'ambiance
     - m²
   * - ``Pas de temps``
     - Durée du calcul élémentaire
     - s

Exemple d'utilisation :

1. Créer une ``Source`` avec un fluide compatible CoolProp, par exemple
   ``Water``.
2. Définir une température d'entrée supérieure à la température initiale du
   ballon pour simuler une charge, ou inférieure pour simuler une décharge.
3. Ajouter ``Ballon de stockage``.
4. Renseigner ``Volume``, ``T° initiale``, ``T° ambiante`` et ``Pas de temps``.
5. Ajouter ``Output`` en sortie.
6. Évaluer le graphe.

Résultats affichés localement :

``T° ballon``
   Température du volume mélangé après le pas de temps.

``Puissance stockage``
   Puissance moyenne stockée ou restituée pendant le pas de temps.

Limite importante : dans l'interface actuelle, le nœud crée une nouvelle
instance du modèle à chaque évaluation. Il représente donc un pas de temps
isolé depuis ``T° initiale``. Pour simuler une série temporelle complète, il
faut mettre à jour ``T° initiale`` entre les pas ou utiliser un script Python
qui conserve l'objet ``MixedStorage`` entre deux appels à ``calculate()``.

Cycle d'évaluation
------------------

Lorsqu'un paramètre est modifié, le nœud est marqué comme sale et ses
descendants doivent être recalculés. L'évaluation d'un nœud de sortie remonte
le graphe jusqu'aux sources, puis propage les valeurs vers l'aval.

.. figure:: images/schema_ihm_evaluation.svg
   :alt: Cycle d'évaluation d'un graphe
   :align: center
   :width: 100%

   Les champs Qt déclenchent ``onInputChanged``. Le nœud aval demande ensuite
   l'évaluation des nœuds amont, récupère leurs valeurs et appelle son modèle
   physique.

Les points importants pour l'utilisateur sont :

1. Un nœud sans entrée connectée devient invalide.
2. Une saisie numérique invalide doit être corrigée avant d'obtenir un résultat
   fiable.
3. Le nœud ``Output`` est le meilleur point de contrôle : il force le calcul
   de toute la chaîne amont.
4. Les unités affichées ne sont pas toujours celles utilisées en interne. Par
   exemple, la pression circule en bar dans le graphe mais les modèles peuvent
   utiliser le pascal.

Créer un nouveau nœud
---------------------

Pour exposer un modèle EnergySystemModels dans l'interface, dériver de la
classe ``CalcNode`` (``PyqtSimulator.nodes.esm_node_helpers``), comme le font
les 118 nœuds de composant livrés. Elle évite de réécrire l'interface Qt, la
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
  dans un script : voir :doc:`ports_connexions`.
* **Les unités se convertissent dans le nœud.** Le champ affiché est en bar,
  le modèle attend des pascals : d'où ``1e5 * self.num("pdrop")``. La consigne
  ``To_target`` est déjà en °C et ``Q_th`` déjà en kW : aucun facteur.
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
126 :

.. code-block:: python

   OP_NODE_HEATING_COIL = 200

Bonnes pratiques de développement
---------------------------------

Utiliser des noms de champs explicites
   Le libellé doit contenir l'unité : ``Puissance nominale (kW)``,
   ``Pression sortie (bar)``, ``Rendement (-)``.

Limiter la logique Qt dans les nœuds
   Pour les nouveaux modèles, préférer ``ESMNode`` et garder le code métier
   dans ``evalOperation``.

Valider les unités à chaque conversion
   Les ports internes des modèles utilisent souvent le pascal et le joule par
   kilogramme. Les graphes utilisent plutôt le bar et le kJ/kg.

Afficher les résultats utiles localement
   Un nœud de composant peut afficher ses indicateurs propres : puissance,
   rendement, température de sortie, humidité relative, COP, perte de charge.

Tester avec un graphe minimal
   Avant d'intégrer un composant complexe, tester ``Source -> composant ->
   Output``. Ajouter ensuite les branches multiples.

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

Ouvrir ensuite ``docs\_build\html\gui_tools.html`` pour vérifier la mise en
forme. Contrôler en particulier :

1. Les chemins ``.. figure:: images/...``.
2. Les unités dans les tableaux.
3. La lisibilité des schémas sur une largeur réduite.
4. La présence des plots lorsque l'exemple appelle une méthode ``plot``.

Dépannage
---------

``ModuleNotFoundError: PyqtSimulator``
   Installer le paquet dans l'environnement actif : ``pip install
   energysystemmodels``.

``QApplication`` ou ``PyQt5`` introuvable
   Installer ``PyQt5`` dans l'environnement actif.

``CoolProp`` introuvable
   Installer les dépendances scientifiques utilisées par les composants
   thermodynamiques.

Un nœud n'apparaît pas dans la palette
   Vérifier l'opcode, le décorateur ``@register_node``, le nom du fichier dans
   ``PyqtSimulator/nodes`` et les erreurs d'import au démarrage.

Un résultat ne se met pas à jour
   Vérifier que les champs sont connectés à ``onInputChanged``. Avec
   ``ESMNode``, cette connexion est automatique pour ``FIELDS`` et ``CHOICES``.

Une connexion est refusée
   Le moteur empêche de relier deux entrées, deux sorties ou un nœud à lui-même.
   Repartir de la sortie du nœud amont vers l'entrée du nœud aval.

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
