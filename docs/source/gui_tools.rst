.. _gui_tools:

Interface graphique — PyqtSimulator
===================================

``PyqtSimulator`` permet d'assembler une installation sans écrire de code : on pose
des composants, on les relie, on clique sur **Simuler**. Chaque composant appelle le
modèle Python décrit dans ce guide.

.. toctree::
   :maxdepth: 1
   :titlesonly:

   interface/scenes
   interface/noeuds
   interface/noeud_paroi_composite
   interface/noeud_series_chronologiques
   interface/creer_un_noeud

* :doc:`interface/scenes` : les exemples livrés, ce que chacun montre et calcule.
* :doc:`interface/noeuds` : les 286 éléments de la palette, avec leur modèle.
* :doc:`interface/creer_un_noeud` : ajouter son propre modèle à la palette.

.. figure:: images/schema_ihm_architecture.svg
   :alt: Architecture du simulateur PyQt
   :align: center
   :width: 100%

   Architecture générale : la fenêtre PyQt héberge une scène NodeEditor, les
   nœuds enregistrés appellent les modèles EnergySystemModels, puis les valeurs
   sont affichées ou sauvegardées.

Sans rien installer : la version web
------------------------------------

**EnergySystemModels GUI**, https://www.energysystemmodels.eu, est PyqtSimulator dans le
navigateur : mêmes nœuds, mêmes exemples, mêmes calculs, faits sur le serveur par la
bibliothèque. Elle convient aux postes où l'on ne peut pas installer Python.

* Les fichiers ``.json`` passent d'une version à l'autre dans les deux sens.
* Les données d'un classeur Excel ou CSV sont **enregistrées dans la scène** : elle se rouvre partout,
  sans le fichier d'origine.
* Chaque commande du bureau existe sur le site ; un test le contrôle à chaque version.
* Un calcul est limité à 300 s : lancer les scènes plus longues sur le bureau.
* Usage **non commercial** uniquement ; les conditions s'affichent à l'ouverture.

.. _scene_depuis_schema:

Partir d'un schéma existant (PDF, SVG, image)
---------------------------------------------

1. Menu **Fichier > Proposer une scène depuis un schéma…**, puis choisissez le fichier.
2. Vérifiez les équipements reconnus : cadre vert, type trouvé ; cadre orange, type à choisir dans la liste.
3. Contrôlez les liaisons et leur sens, puis cliquez sur **Créer la scène**.
4. Complétez les réglages signalés, puis **Simuler**. La scène s'ouvre sans calcul : ce qui n'a pas été lu garde
   la valeur par défaut du nœud.

Un équipement est reconnu par son nom, son repère (P-101) ou son symbole P&ID. Les textes d'un SVG ou d'un PDF sont lus
dans le fichier ; ceux d'une image passent par une reconnaissance optique, à relire. Au bureau, tout se fait sur le poste.
Sur le site, le schéma est envoyé au serveur le temps de la lecture et n'y est pas conservé.

Installation et lancement
-------------------------

L'interface est **livrée avec la bibliothèque** : la distribution publiée sur
PyPI contient ``PyqtSimulator`` et ses schémas d'exemple. Aucun clone du dépôt
source n'est nécessaire pour s'en servir.

.. code-block:: console

   pip install energysystemmodels
   python -m PyqtSimulator

La forme ``python -m PyqtSimulator.main`` fonctionne également. ``PyQt5`` est
nécessaire ; s'il manque, l'installer explicitement (``pip install PyQt5``).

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

La fenêtre
----------

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Élément
     - À quoi il sert
   * - Palette ``Nodes``
     - glisser un composant dans la scène
   * - **File > Exemples**
     - ouvrir une scène livrée ; c'est le meilleur point de départ
   * - **Simuler** (F5)
     - calculer la scène ; pendant le calcul, le bouton devient **Arrêter**
   * - Flèche à côté de **Simuler**
     - simulation temporelle, coup de bélier, réglage des vannes TA
       (:doc:`004-hydraulic/equilibrage_reseau`), solveur nodal imposé (Maj+F5)
   * - **Résultats > Tableau des courants** (F6)
     - débit, pression, enthalpie et température de chaque liaison, export CSV
   * - Double-clic sur un nœud
     - ouvrir ses réglages et ses résultats
   * - Texte à droite de **Simuler**
     - **statut du calcul** : à lire avant les résultats

Premier calcul : chauffer de l'eau
----------------------------------

.. figure:: images/schema_ihm_rechauffeur.svg
   :alt: Graphe source, réchauffeur, sortie
   :align: center
   :width: 100%

   Une source, un réchauffeur (``Heater_Cooler`` dans la palette), une sortie.

1. Poser une ``Source``. Choisir le fluide ``Water`` : **le fluide proposé au départ
   est l'ammoniac**. Saisir 1 kg/s, 20 °C, 3 bar.
2. Poser un ``Heater_Cooler``. Mettre la consigne sur « Puissance imposée » et saisir
   50 kW.
3. Poser une ``Sortie``.
4. Relier ``Source`` → ``Heater_Cooler`` → ``Sortie``, en partant toujours d'une
   sortie vers une entrée.
5. Cliquer sur **Simuler**. La ``Sortie`` doit afficher environ 32 °C.

Le même calcul par script, sans ouvrir de fenêtre :

.. code-block:: python

   import contextlib, io
   from PyQt5.QtWidgets import QApplication
   import PyqtSimulator.nodes                       # charge la palette
   from PyqtSimulator.calc_conf import CALC_NODES
   from PyqtSimulator.calc_sub_window import CalculatorSubWindow
   from NodeEditor.nodeeditor.node_edge import Edge

   app = QApplication.instance() or QApplication([])
   PALETTE = {classe.op_title: classe for classe in CALC_NODES.values()}

   def simuler(fenetre):
       """Clique sur « Simuler » et rend le statut publié."""
       etats = []
       fenetre.calculationStateChanged.connect(etats.append)
       with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
           fenetre.simulate()
           while fenetre._calc_running:
               app.processEvents()
       return etats[-1]

   def chauffage(puissance_kW):
       fenetre = CalculatorSubWindow()
       source = PALETTE["Source"](fenetre.scene)
       source.set_choice_text("fluid", "Water")
       for champ, valeur in {"f": "1", "t": "20", "p": "3"}.items():
           source.set_param_text(champ, valeur)
       chauffe = PALETTE["Heater_Cooler"](fenetre.scene)
       chauffe.set_choice_text("mode", "Puissance imposée")
       chauffe.set_param_text("qtarget", str(puissance_kW))
       sortie = PALETTE["Sortie"](fenetre.scene)
       Edge(fenetre.scene, source.outputs[0], chauffe.inputs[0], edge_type=2)
       Edge(fenetre.scene, chauffe.outputs[0], sortie.inputs[0], edge_type=2)
       return fenetre, sortie

   fenetre, sortie = chauffage(50)
   etat = simuler(fenetre)
   print(f"statut {etat['status']} ; sortie {sortie.T:.2f} °C")
   print(f"à la main : {20 + 50 / (1 * 4.18):.2f} °C")

Sortie :

.. code-block:: text

   statut converged ; sortie 31.96 °C
   à la main : 31.96 °C

Les clés des champs (``f``, ``t``, ``p``…) sont celles de ``FIELDS`` et ``CHOICES``
de chaque nœud : ``print(PALETTE["Source"].FIELDS)`` les donne avec leur libellé.

Lire le statut
--------------

.. list-table::
   :header-rows: 1
   :widths: 36 12 52

   * - Texte affiché
     - Couleur
     - Ce qu'il faut en faire
   * - « Terminé ✓ »
     - vert
     - réseau résolu par le solveur nodal : débits et pressions vérifiés
   * - « Terminé · … cohérence physique non vérifiée »
     - gris
     - le calcul est stable, **mais rien ne dit qu'il a un sens** : contrôlez un bilan et
       les pressions
   * - « Terminé · convergence non mesurée »
     - gris
     - réseau calculé en une seule passe ; recoupez une perte de charge, ou essayez
       Maj+F5
   * - « Terminé avec incohérence physique ⚠ »
     - orange
     - un bilan ou une pression est faux : ne pas utiliser les résultats
   * - « Non convergé ✗ »
     - rouge
     - ne pas utiliser les résultats ; survolez le texte pour lire la cause
   * - « Paramètres modifiés : résultats non recalculés »
     - jaune
     - les valeurs affichées sont **les anciennes** : cliquer sur **Simuler**

Sur les 117 exemples livrés au 10/12/2026, simulés ce jour-là : 19 « Terminé ✓ », 87 stables
sans contrôle physique, 10 non mesurés, 1 non convergé. Le gris est donc le cas courant.
Le non convergé est le compresseur d'air à vitesse variable : son régulateur n'a de sens
que dans le temps (:ref:`scene_air_comprime_compresseur_a_vitesse_variable_ballon_et_purge`).

Lire tous les résultats d'un composant
--------------------------------------

Double-cliquer sur un composant, onglet **Résultats**. La fenêtre montre, dans cet ordre
(depuis la version 202612231645) :

1. le tableau ``.df`` de la classe de calcul, le même que dans un script Python ;
2. « Résultats du nœud » : les valeurs affichées sur le composant ;
3. « Autres grandeurs du modèle » : ce que la classe a calculé et que son ``.df`` ne porte
   pas, sous le nom de l'attribut Python et dans l'unité de la classe (Pa, K, W, J/kg).

Pompes, tuyaux et vannes résolus en réseau n'ont que la partie 2 : le solveur nodal calcule
tout le réseau d'un coup, sans objet par composant.

Boucles fermées : le nœud « Bouclage »
--------------------------------------

Un cycle frigorifique ou un recyclage revient sur lui-même. Il faut dire au calcul où
commencer : c'est le rôle du nœud **Bouclage (recyclage)**. On y saisit une
estimation de l'état du fluide ; le calcul tourne jusqu'à retrouver cet état.

Exemple sur la scène livrée « 1 - Cycle mono-etage » : on l'abîme de plusieurs façons
et on lit le statut.

.. code-block:: python

   # variante : une scène livrée, puis sept modifications
   import copy, json, tempfile
   from pathlib import Path
   import PyqtSimulator

   exemples = Path(PyqtSimulator.__file__).parent / "json"
   cycle = json.loads(next(exemples.rglob("1 - Cycle mono-etage.json")).read_text(encoding="utf-8"))

   def noeud(scene, titre):
       return next(n for n in scene["nodes"] if n["title"].startswith(titre))

   def regler(titre, **champs):
       return lambda scene: noeud(scene, titre)["content"].update(champs)

   def couper(amont, aval):
       def agir(scene):
           bouts = {noeud(scene, amont)["outputs"][0]["id"], noeud(scene, aval)["inputs"][0]["id"]}
           scene["edges"] = [e for e in scene["edges"] if {e["start"], e["end"]} != bouts]
       return agir

   def essai(titre, modifier):
       scene = copy.deepcopy(cycle)
       modifier(scene)
       with tempfile.TemporaryDirectory() as dossier:
           fichier = Path(dossier) / "scene.json"
           fichier.write_text(json.dumps(scene), encoding="utf-8")
           fenetre = CalculatorSubWindow()
           with contextlib.redirect_stdout(io.StringIO()):
               fenetre.fileLoad(str(fichier))
           etat = simuler(fenetre)
       print(f"{titre} -> {etat['status']}")
       print("   ", etat["message"].replace("\n", "\n    "))
       for n in fenetre.scene.nodes:
           if n.isInvalid():
               print(f"    [{n.title}] {n.grNode.toolTip()[:62]}")

   essai("scène livrée", lambda scene: None)
   essai("estimation fausse (365 kJ/kg)", regler("Bouclage", h="365"))
   essai("une seule itération permise", regler("Bouclage", h="365", maxit="1"))
   essai("liaison oubliée", couper("Condenseur", "Detendeur"))
   essai("texte dans un champ", regler("Condenseur", subcooling="deux"))
   essai("détendeur à 25 bar, condenseur à 18,7", regler("Detendeur", lp="25"))
   essai("rendement de compresseur de 1,6", regler("Compresseur", eta="1.6"))
   essai("sous-refroidissement de -5 K", regler("Condenseur", subcooling="-5"))

Sortie :

.. code-block:: text

   scène livrée -> converged
       Boucles fermées : point fixe atteint en 1 itération(s), résidu 0.00e+00.
   estimation fausse (365 kJ/kg) -> converged
       Boucles fermées : point fixe atteint en 2 itération(s), résidu 0.00e+00.
   une seule itération permise -> failed
       Boucles fermées NON convergées après 1 itération(s), résidu 5.18e-02.
   liaison oubliée -> failed
       2 nœud(s) restent invalide(s) apres la passe.
       • Détendeur : Connect all inputs
       • Evaporateur : Entrée amont indisponible : le nœud amont n'est pas calculé (erreur en amont, entrée non connectée ou réseau maillé — utiliser « Forcer le solveur nodal »).
       Analyse de la scène :
       • « Detendeur BP » : entrée de fluide n°1 non reliée.
       [Detendeur BP] Entrée de fluide n°1 non reliée : relier un courant amont.
       [Evaporateur] Entrée amont indisponible : le nœud amont n'est pas calculé (e
   texte dans un champ -> failed
       3 nœud(s) restent invalide(s) apres la passe.
       • Condenseur : Champ « subcooling » : « deux » n'est pas un nombre.
       • Détendeur : Entrée amont indisponible : le nœud amont n'est pas calculé (erreur en amont, entrée non connectée ou réseau maillé — utiliser « Forcer le solveur nodal »).
       • Evaporateur : Entrée amont indisponible : le nœud amont n'est pas calculé (erreur en amont, entrée non connectée ou réseau maillé — utiliser « Forcer le solveur nodal »).
       [Condenseur] Champ « subcooling » : « deux » n'est pas un nombre.
       [Detendeur BP] Entrée amont indisponible : le nœud amont n'est pas calculé (e
       [Evaporateur] Entrée amont indisponible : le nœud amont n'est pas calculé (e
   détendeur à 25 bar, condenseur à 18,7 -> failed
       2 nœud(s) restent invalide(s) apres la passe.
       • Détendeur : pression de sortie 25 bar supérieure à l'entrée 18.7 bar.
       • Evaporateur : Entrée amont indisponible : le nœud amont n'est pas calculé (erreur en amont, entrée non connectée ou réseau maillé — utiliser « Forcer le solveur nodal »).
       [Detendeur BP] Détendeur : pression de sortie 25 bar supérieure à l'entrée 18
       [Evaporateur] Entrée amont indisponible : le nœud amont n'est pas calculé (e
   rendement de compresseur de 1,6 -> failed
       4 nœud(s) restent invalide(s) apres la passe.
       • Compresseur : rendement isentropique eta_is = 1.6, attendu entre 0 (exclu) et 1 (0.75 pour 75 %).
       • Condenseur : Entrée amont indisponible : le nœud amont n'est pas calculé (erreur en amont, entrée non connectée ou réseau maillé — utiliser « Forcer le solveur nodal »).
       • Détendeur : Entrée amont indisponible : le nœud amont n'est pas calculé (erreur en amont, entrée non connectée ou réseau maillé — utiliser « Forcer le solveur nodal »).
       • … et 1 autre(s)
       [Compresseur] Compresseur : rendement isentropique eta_is = 1.6, attendu ent
       [Condenseur] Entrée amont indisponible : le nœud amont n'est pas calculé (e
       [Detendeur BP] Entrée amont indisponible : le nœud amont n'est pas calculé (e
       [Evaporateur] Entrée amont indisponible : le nœud amont n'est pas calculé (e
   sous-refroidissement de -5 K -> failed
       3 nœud(s) restent invalide(s) apres la passe.
       • Condenseur : Condenser : subcooling = -5.0 K, sous-refroidissement >= 0 attendu
       • Détendeur : Entrée amont indisponible : le nœud amont n'est pas calculé (erreur en amont, entrée non connectée ou réseau maillé — utiliser « Forcer le solveur nodal »).
       • Evaporateur : Entrée amont indisponible : le nœud amont n'est pas calculé (erreur en amont, entrée non connectée ou réseau maillé — utiliser « Forcer le solveur nodal »).
       [Condenseur] Condenser : subcooling = -5.0 K, sous-refroidissement >= 0 att
       [Detendeur BP] Entrée amont indisponible : le nœud amont n'est pas calculé (e
       [Evaporateur] Entrée amont indisponible : le nœud amont n'est pas calculé (e

* **Une estimation fausse n'empêche pas le calcul** : deux itérations suffisent ici.
* **Corrigez le nœud en erreur le plus en amont.** Les suivants ne font que répéter
  qu'ils n'ont rien reçu.
* **« Convergé » ne veut pas dire « juste ».** Les saisies impossibles sont refusées : un
  détendeur qui *remonte* la pression, un rendement de 1,6, un sous-refroidissement négatif.
  Une valeur possible mais fausse passe sans message : le statut dit que le calcul s'est
  stabilisé, rien de plus.
* **Le débit de la boucle est celui du nœud Bouclage** : rien d'autre ne le fixe dans
  ce cycle. Réglez-le pour obtenir la puissance voulue.

Sans nœud Bouclage, la boucle n'est pas calculée du tout : le statut est « Non
convergé ✗ » et l'infobulle indique où en ajouter un.
Même avec un capteur dans la boucle, le calcul s'arrête en une à deux secondes et nomme les équipements concernés (depuis le
24/12/2026 ; avant, il tournait sans fin).

Personnaliser le Bouclage
~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 16 54

   * - Champ
     - Défaut
     - Effet
   * - débit
     - un kg/s
     - **fixe** le débit de la boucle, ce n'est pas une estimation
   * - enthalpie estimée
     - 400 kJ/kg
     - point de départ ; prendre l'ordre de grandeur attendu à cet endroit
   * - pression estimée
     - 1,013 bar
     - point de départ ; prendre la pression d'aspiration
   * - tolérance relative
     - un millionième
     - écart admis entre l'état saisi et l'état revenu après un tour
   * - itérations max
     - deux cents
     - à augmenter si l'infobulle dit « NON convergées » et que le résidu baisse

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
4. Ajouter deux nœuds ``Sortie``.
5. Relier la première sortie du ``Diviseur`` vers la première ``Sortie``.
6. Relier la deuxième sortie du ``Diviseur`` vers la seconde.
7. Cliquer sur **Simuler**.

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
5. Ajouter une ``Sortie``.
6. Cliquer sur **Simuler**.

Résultats affichés localement :

``T° ballon``
   Température du volume mélangé après le pas de temps.

``Puissance stockage``
   Puissance moyenne stockée ou restituée pendant le pas de temps.

Limite importante : dans l'interface actuelle, le nœud crée une nouvelle
instance du modèle à chaque évaluation. Il représente donc un pas de temps
isolé depuis ``T° initiale``. Pour simuler une série temporelle complète, il
faut mettre à jour ``T° initiale`` entre les pas ou utiliser un script Python
qui conserve l'objet ``MixedStorage`` entre deux appels à ``calculate()``
(:doc:`013-simulation-temporelle/index`).

Pièges
------

* **Modifier un champ ne recalcule pas.** Cliquez sur **Simuler** après chaque
  changement.
* **Ouvrir une scène ne la calcule pas non plus.**
* **Deux conventions de pression.** Les liaisons transportent des bar absolus et des
  kJ/kg ; les scripts Python, souvent des Pa et des J/kg.
* **Virgule décimale** : « 7,5 » vaut 7,5 dans un champ simple. Dans une liste (courbe
  de pompe), la virgule sépare les valeurs : écrire ``7.5, 8.2``.
* **« Utiliser Simuler (réseau nodal) »** dans une infobulle : ce bouton s'appelle
  maintenant « Forcer le solveur nodal », sous la flèche de **Simuler**.
* **Trois exemples livrés s'affichent en échec** alors que leurs composants sont
  calculés : les deux scènes d'air comprimé (la ``Sortie`` ne sait pas afficher un
  mélange de gaz) et l'autoconsommation avec batterie. Lisez les résultats sur les
  composants, pas sur la ``Sortie``.

Contrôle
--------

Le premier calcul se refait à la main, Q = m · cp · ΔT, avec cp = 4,18 kJ/(kg·K) :
la sortie est à 31,96 °C pour 31,96 °C dans l'interface. L'interface n'a pas de calcul
propre : la validation est celle de chaque modèle, sur sa page. Les cycles livrés
tirés de Moran & Shapiro sont comparés au livre dans :doc:`interface/scenes`.

Dépannage
---------

``ModuleNotFoundError: PyqtSimulator``
   Installer le paquet dans l'environnement actif : ``pip install
   energysystemmodels``.

Une connexion est refusée
   Le moteur empêche de relier deux entrées, deux sorties ou un nœud à lui-même.
   Repartir de la sortie du nœud amont vers l'entrée du nœud aval.

Voir aussi
----------

* :doc:`quickstart` — le même genre de calcul en Python.
* :doc:`ports_connexions` — ce que transporte une liaison.
* :doc:`013-simulation-temporelle/index` — simuler dans le temps.
