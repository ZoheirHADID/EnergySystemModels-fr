.. _signaux_operations:

Signaux et opérations
=====================

Une régulation a besoin de **consignes qui bougent** : un débit qui passe de 6 à
9 m³/h, une température qui suit un créneau jour/nuit. PyqtSimulator les
fabrique avec cinq **générateurs de signaux** et les combine avec quatre
**opérations** ; un **afficheur** montre une valeur transportée par une liaison
de signal.

Les formules des générateurs sont écrites une seule fois, dans
``ThermodynamicCycles.Signals.generators`` : les nœuds de la palette et la
:doc:`simulation temporelle <simulation_temporelle>` appellent les mêmes
fonctions.

----

Les cinq générateurs
--------------------

.. list-table::
   :header-rows: 1
   :widths: 14 30 56

   * - Nœud
     - Fonction Python
     - Valeur à l'instant ``t`` (champs du nœud entre parenthèses)
   * - Constante
     - ``constant(value)``
     - ``value`` (Valeur)
   * - Sinus
     - ``sine(amp, freq_hz, phase_deg, offset, t)``
     - ``amp·sin(2π·freq·t + phase) + offset`` (Amplitude, Fréquence (Hz),
       Phase (°), Décalage)
   * - Rampe
     - ``ramp(y0, slope, t)``
     - ``y0 + slope·t`` (Valeur initiale, Pente (par s))
   * - Échelon
     - ``step(before, after, t_step, t)``
     - ``before`` avant ``t_step``, ``after`` à partir de ``t_step`` (Valeur
       avant, Valeur après, Instant de bascule (s))
   * - Créneau
     - ``square(high, low, period, duty, t)``
     - ``high`` pendant la fraction ``duty`` de chaque période, ``low`` ensuite
       (Niveau haut, Niveau bas, Période (s), Rapport cyclique)

Chaque nœud porte en plus un champ **Temps t (s)** : hors simulation, le nœud
affiche la valeur du signal à cet instant-là, figée. Pendant une
**simulation temporelle**, un générateur relié à la consigne d'un PID est
évalué au **temps simulé**, pas à ce champ.

Exemple : les cinq signaux sur une minute
-----------------------------------------

.. code-block:: python

   import pandas as pd
   from ThermodynamicCycles.Signals import generators as g

   instants = range(0, 61, 10)                       # s
   table = pd.DataFrame({
       "Constante": [g.constant(7.5) for t in instants],
       "Sinus":     [g.sine(1.5, 1 / 60, 0.0, 7.5, t) for t in instants],  # période 60 s
       "Rampe":     [g.ramp(6.0, 0.05, t) for t in instants],             # +0,05 par s
       "Échelon":   [g.step(6.0, 9.0, 30.0, t) for t in instants],        # 6 -> 9 à 30 s
       "Créneau":   [g.square(9.0, 6.0, 40.0, 0.25, t) for t in instants],  # 10 s haut / 40 s
   }, index=pd.Index(instants, name="t (s)"))
   print(table.round(3))

   # Même calcul à partir des champs d'un nœud, par son code de palette
   noeud_echelon = {"before": 6, "after": 9, "tstep": 30}   # champs du nœud « Échelon »
   print([g.BY_OPCODE[860](noeud_echelon, t) for t in (29.9, 30.0)])

Sortie réelle :

.. code-block:: text

          Constante  Sinus  Rampe  Échelon  Créneau
   t (s)
   0            7.5  7.500    6.0      6.0      9.0
   10           7.5  8.799    6.5      6.0      6.0
   20           7.5  8.799    7.0      6.0      6.0
   30           7.5  7.500    7.5      9.0      6.0
   40           7.5  6.201    8.0      9.0      9.0
   50           7.5  6.201    8.5      9.0      6.0
   60           7.5  7.500    9.0      9.0      6.0
   [6.0, 9.0]

.. figure:: ../images/sim_signaux.png
   :alt: Les cinq générateurs de signaux tracés sur une minute
   :align: center
   :width: 90%

   Les cinq signaux de l'exemple, calculés par ``generators`` sur une minute.

L'échelon bascule **à** l'instant saisi (``t >= t_step``) : à 29,9 s il vaut
encore 6, à 30 s il vaut 9. Les codes de palette sont 830 (Constante), 840
(Sinus), 850 (Rampe), 860 (Échelon) et 870 (Créneau).

----

Les opérations
--------------

Le groupe « Opérations Math. » de la palette compte **Add**, **Substract**,
**Multiply** et **Divide**, plus le **Mélangeur** de fluides. Chaque opération
reçoit deux entrées et accepte deux sortes de valeurs :

- deux **nombres** (la sortie d'un générateur, par exemple) : l'opération est
  l'arithmétique ordinaire ;
- des **courants de fluide** ``[fluide, débit, pression, enthalpie]`` : chaque
  opération n'y fait que ce qui a un sens physique (voir ci-dessous).

.. code-block:: python

   from types import SimpleNamespace

   import PyqtSimulator.calc_conf                    # enregistre les nœuds de la palette
   from PyqtSimulator.nodes.operations import (CalcNode_Add, CalcNode_Sub,
                                               CalcNode_Mul, CalcNode_Div)

   noeud = SimpleNamespace()                         # tient lieu de nœud graphique

   # Nombres : consigne = 7,5 + sinus d'amplitude 1,5
   print("Add      :", CalcNode_Add.evalOperation(noeud, 7.5, g.sine(1.5, 1 / 60, 0, 0, 10)))
   print("Divide   :", CalcNode_Div.evalOperation(noeud, 9.0, 3.6))

   # Courants de fluide [fluide, débit kg/s, pression Pa, enthalpie J/kg]
   depart = ["water", 2.0, 3.0e5, 293_000.0]
   retour = ["water", 1.5, 2.0e5, 126_000.0]
   print("Substract:", CalcNode_Sub.evalOperation(noeud, depart, retour))
   print("Multiply :", CalcNode_Mul.evalOperation(noeud, depart, 2.0))
   print("Add      :", CalcNode_Add.evalOperation(noeud, depart, retour))

Sortie réelle :

.. code-block:: text

   Add      : 8.799038105676658
   Divide   : 2.5
   Substract: ['water', 0.5, 250000.0, 167000.0]
   Multiply : ['water', 4.0, 300000.0, 293000.0]
   Add      : ['water', 3.5, 200000.0, 221428.57142857142]

- **Substract** sur deux courants rend l'écart de débit, la **pression
  moyenne** et l'**écart d'enthalpie** (167 kJ/kg ici, soit 40 K d'eau) ;
- **Multiply** (ou **Divide**) d'un courant par un nombre ne change que le
  **débit** : pression et enthalpie massique sont conservées ;
- **Add** de deux courants du même fluide fait le bilan du **Mélangeur** : débits
  sommés, pression minimale, enthalpie moyenne pondérée par les débits
  ((2 × 293 + 1,5 × 126) / 3,5 = 221,4 kJ/kg ici) ;
- **Add**, **Multiply** et **Divide** refusent les autres combinaisons (courant +
  nombre, courant × courant, Add de deux fluides différents…) : le nœud passe en
  erreur avec un message ;
- **Substract** et le **Mélangeur** refusent aussi deux fluides ou deux compositions
  différents (depuis la version 202612100003 ; avant, eau et air donnaient de l'« eau »).

Quelles grandeurs un composant peut-il émettre ?
------------------------------------------------

La fenêtre « Liaison de signal » propose les grandeurs du modèle **et** les résultats
affichés sur le nœud (depuis la version 202612231645). Un composant sans aucune grandeur
proposée n'a pas encore été calculé : cliquer d'abord sur **Simuler**.

La liste s'obtient aussi par script. Ici, la pompe d'un exemple livré :

.. code-block:: python

   import os
   os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")   # aucun écran nécessaire

   import json
   from pathlib import Path

   import PyqtSimulator
   from PyQt5.QtWidgets import QApplication
   from PyqtSimulator.calc_sub_window import CalculatorSubWindow
   from PyqtSimulator.nodes.signal_bus import emitted_signals, node_signal_labels

   app = QApplication.instance() or QApplication([])
   exemples = Path(PyqtSimulator.__file__).parent / "json"
   fenetre = CalculatorSubWindow()
   fenetre.scene.deserialize(json.loads(
       (exemples / "3 - Hydraulique" / "Pompe et vanne d equilibrage.json").read_text(encoding="utf-8")))
   fenetre.simulate()

   pompe = next(n for n in fenetre.scene.nodes if n.op_title == "Pompe")
   libelles = node_signal_labels(pompe)
   for attribut, valeur in emitted_signals(pompe).items():
       print(f"{attribut:8} {valeur:>8.3f}  {libelles.get(attribut, '')}".rstrip())

Sortie réelle :

.. code-block:: text

   flowop     20.175  Débit de fonctionnement (m³/h)
   q           2.057  Puissance à l'arbre (kW)
   hmt        30.380  HMT (m)
   eta         0.811  Rendement (-)
   pref        3.990  P refoulement (bar)
   npsha      10.170  NPSH disponible (m)

Remplacer le nom du fichier et ``"Pompe"`` pour interroger un autre composant.

L'afficheur
-----------

Le nœud **Afficheur** ne calcule rien : il reçoit une valeur par **liaison de
signal** (prise pointillée) et la montre dans un badge.

Ses champs de mise en forme, lus dans ``nodes/signal_display.py`` :

.. list-table::
   :header-rows: 1
   :widths: 26 20 54

   * - Champ
     - Défaut
     - Effet
   * - Operation
     - Multiplier
     - « Aucune », « Multiplier » ou « Diviser » la valeur reçue par le Facteur.
   * - Facteur
     - 1
     - 3600 pour afficher en kg/h un débit reçu en kg/s ; un facteur nul en
       division est refusé (« Afficheur: facteur de division nul. »).
   * - Unite affichee
     - (vide)
     - Texte ajouté après la valeur.
   * - Nombre de decimales
     - 2
     - Borné entre 0 et 12 ; les zéros de fin sont retirés.

Quand on relie un composant à un afficheur, l'afficheur est proposé comme récepteur, quel
que soit le sens du tracé. Le champ « Information affichée » de la liaison
(``libellé|unité|décimales|facteur``) l'emporte sur les champs du nœud ; vide, il laisse le
nœud décider.

Le badge rappelle la source (« Capteur.volume_flow_m3h | x 3600 »). La liaison
de signal elle-même — quelle grandeur d'un nœud va dans quel attribut d'un
autre — est décrite dans :doc:`../002-thermodynamic_cycles/capteur_signaux`.

L'afficheur multi-signaux
-------------------------

Le nœud **Afficheur multi-signaux** (il remplace l'Afficheur simple, conservé
pour les scènes existantes) montre **plusieurs grandeurs d'un même équipement
dans un seul badge**, une par ligne : là où l'on posait quatre afficheurs, un
seul suffit, et le schéma porte lui-même ses résultats.

**Le champ « Lignes ».** Une liaison de signal vers l'équipement le désigne
(n'importe quel attribut). Les grandeurs se listent ensuite dans le champ
« Lignes », séparées par ``;`` (ou un retour à la ligne) :

.. code-block:: text

   attribut|libellé|unité|décimales|facteur ; attribut2|… ; -

Règles lues dans ``nodes/signal_display_multi.py`` :

.. list-table::
   :header-rows: 1
   :widths: 22 22 56

   * - Champ
     - Défaut
     - Effet
   * - attribut
     - (obligatoire)
     - Nom d'un attribut du modèle (``list_model_signals`` en donne la liste),
       ou un **rapport** ``Nœud.attr / Nœud.attr`` entre deux équipements de
       la scène, calculé en **valeurs absolues**. Le nœud se désigne par son
       titre ; ``Titre#2`` vise le deuxième nœud de même titre.
   * - libellé
     - libellé métier de l'attribut
     - Texte devant la valeur.
   * - unité
     - (vide)
     - Texte après la valeur.
   * - décimales
     - 1
     - Borné entre 0 et 12 ; une valeur non entière retombe sur 1.
   * - facteur
     - 1
     - Multiplie la valeur : ``0.001`` pour passer de kW à MW, ``100`` pour un
       rapport en %.
   * - ``-`` ou ligne vide
     -
     - Insère un séparateur.

**Plusieurs couples par liaison.** Le formulaire « Liaison de signal » porte une
icône **+** : chaque ligne ajoutée transporte une grandeur de plus de
l'équipement vers l'afficheur, avec sa ligne d'information
« libellé | unité | décimales | facteur ». Le résultat est le même qu'avec le
champ « Lignes » ; les lignes portées par les liaisons s'affichent en premier.

**Exemple exécuté : la chaudière de la figure 1.7 du livre.** Les lignes d'un
afficheur ne font que lire des attributs du modèle (``read_signal``) et leur
appliquer facteur et décimales ; le même calcul en Python :

.. code-block:: python

    # La chaudière de la scène « Chaine de valeur energetique », puis les lignes
    # d'un afficheur multi-signaux évaluées comme le fait le nœud.
    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.Combustion.NG_Boiler_Efficiency_EN1295X import NG_Boiler_Efficiency
    from ThermodynamicCycles.Signals.Signals import read_signal

    chaudiere = NG_Boiler_Efficiency(
        gas_composition={"CH4": 0.90, "C2H6": 0.05, "N2": 0.03, "CO2": 0.02},
        flue_gas_temperature_C=110, O2_measured=0.05, O2_basis="dry",
        boiler_type="water_tube", design_useful_heat_kW=1000,
    )
    rho = PropsSI("D", "P", 5e5, "T", 333.15, "water")
    chaudiere.Inlet.P = 5e5                                   # 5 bar
    chaudiere.Inlet.F = 31.45 * rho / 3600                    # 31,45 m3/h d'eau à 60 °C
    chaudiere.Inlet.h = PropsSI("H", "P", 5e5, "T", 333.15, "water")
    chaudiere.To = 85                                         # départ 85 °C
    chaudiere.calculate()

    # champ « Lignes » : attribut|libellé|unité|décimales|facteur
    lignes = [("Q_ng_HHV", "Gaz entrant (PCS)", "kW", 0, 1),
              ("useful_heat_LHV", "Chaleur à l'eau", "kW", 0, 1),
              ("useful_heat_LHV", "Chaleur à l'eau", "MW", 3, 0.001)]
    for attr, libelle, unite, dec, facteur in lignes:
        v = read_signal(chaudiere, attr) * facteur
        print(f"{libelle} : {v:.{dec}f} {unite}")

    # ligne rapport « Chaudière GN.useful_heat_LHV / Chaudière GN.Q_ng_HHV|Rendement PCS|%|1|100 »
    r = abs(chaudiere.useful_heat_LHV) / abs(chaudiere.Q_ng_HHV) * 100
    print(f"Rendement PCS : {r:.1f} %")

Sortie réelle :

.. code-block:: text

   Gaz entrant (PCS) : 1057 kW
   Chaleur à l'eau : 900 kW
   Chaleur à l'eau : 0.900 MW
   Rendement PCS : 85.2 %

Dans la scène « Chaine de valeur energetique » (:doc:`../interface/scenes`), la
tuyauterie perd 72 kW et l'usage reçoit 829 kW : deux lignes rapport de plus,
``Heater_Cooler.heat_duty_kW / Chaudière GN.useful_heat_LHV|Rendement réseau|%|1|100``
et ``Heater_Cooler.heat_duty_kW / Chaudière GN.Q_ng_HHV|Rendement global|%|1|100``,
complètent le badge (829 / 900 = 92,1 % et 829 / 1 057 = 78,4 %). Le livre, qui
calcule la perte avec les propriétés de l'air ambiant et non de l'air tiédi au
contact du tuyau, donne 92,3 % et 78,6 %.

**Pièges.**

* Le rapport se calcule en **valeurs absolues** : la puissance d'un
  Heater_Cooler, négative quand il cède de la chaleur, n'a pas à être inversée.
* Une ligne rapport ne fait que diviser ce qu'on lui donne : ici
  ``useful_heat_LHV / Q_ng_HHV`` = 85,2 %, alors que l'attribut
  ``efficiency_HHV`` du modèle vaut 84,5 % (il rapporte la chaleur utile sur
  PCS). Nommez le libellé d'après ce que la ligne divise réellement.
* Un attribut absent ou un nœud introuvable affiche « — » sans erreur :
  vérifiez l'orthographe du titre du nœud et de l'attribut.
* Un attribut que le modèle ne stocke pas ne peut pas être affiché, même si le
  nœud le montre : c'est le cas du Kv de la vanne TA
  (:doc:`../004-hydraulic/TA_valve`).

**Tracé des liens.** Un lien de signal se trace droit s'il est aligné avec sa
cible, sinon en trois segments : horizontal, vertical, horizontal. Quand ce
tracé longe une liaison de fluide horizontale, le lien peut porter l'option
« vertical d'abord » (version 202612252000) : dans le fichier de la scène, la
clé ``"signal_route": "vertical"`` de la liaison le fait partir à la verticale,
avec le coude à mi-hauteur. Sans cette clé, le tracé ne change pas. L'option se
pose dans le fichier ou par l'outil ``tools/exemples_afficheurs.py --tracer`` ;
elle n'a pas encore de commande dans l'interface. Le site trace le lien de la
même façon que le bureau.

----

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 20 56

   * - Paramètre
     - Plage utile
     - Ce qu'il change
   * - ``t_step`` (Échelon)
     - dans la durée simulée
     - Instant de la marche de consigne. Laissez le système se stabiliser
       avant (l'exemple PID bascule à 30 s pour une minute simulée).
   * - ``slope`` (Rampe)
     - selon le procédé
     - Vitesse de variation de consigne, par seconde : 0,05 m³/h/s = 3 m³/h en
       une minute.
   * - ``freq_hz`` (Sinus)
     - 1/86 400 pour un cycle journalier
     - La fréquence est en **hertz** : une période de 60 s s'écrit ``1/60``.
   * - ``period``, ``duty`` (Créneau)
     - ``period`` > 0, ``duty`` 0 à 1
     - Période et fraction du temps au niveau haut (0,25 : un quart du temps).
   * - ``offset`` (Sinus), ``y0`` (Rampe)
     - —
     - Valeur moyenne ou de départ.

Variante : un créneau jour/nuit
-------------------------------

Consigne d'eau chaude à 60 °C de 6 h à 22 h, 45 °C la nuit : période 24 h,
rapport cyclique 16/24, décalé pour démarrer à 6 h.

.. code-block:: python

   # variante : créneau journalier, haut 16 h sur 24, début à 6 h
   jour = 24 * 3600.0
   for heure in (0, 5, 6, 12, 21, 22, 23):
       t = heure * 3600.0 - 6 * 3600.0          # l'origine du créneau est à 6 h
       print(f"{heure:2d} h : {g.square(60.0, 45.0, jour, 16 / 24, t):.0f} °C")

   try:
       g.square(60.0, 45.0, 0.0, 0.5, 0.0)       # période nulle
   except ValueError as exc:
       print("Refusé :", exc)

Sortie réelle :

.. code-block:: text

    0 h : 45 °C
    5 h : 45 °C
    6 h : 60 °C
   12 h : 60 °C
   21 h : 60 °C
   22 h : 45 °C
   23 h : 45 °C
   Refusé : Créneau : la période doit être strictement positive

Le créneau accepte un temps négatif (le modulo de Python le ramène dans la
période), ce qui permet de décaler son origine. Le générateur n'a pas de champ
« retard » : le décalage se fait sur ``t``.

----

Pièges
------

.. note::
   Jusqu'au 28/09/2026, **Multiply et Add opéraient terme à terme sur un
   courant** : doubler un courant doublait aussi sa pression et son enthalpie
   massique (``['water', 4.0, 600000.0, 586000.0]`` dans l'exemple ci-dessus),
   additionner deux courants sommait leurs pressions et leurs enthalpies. Une
   scène construite avant cette date sur ce comportement change de résultat.

- **Décimales : « 7,5 » et « 7.5 » sont lus de la même façon** depuis la version
  202612100003, et un texte illisible met le nœud en erreur en nommant le champ. Avant,
  « 7,5 » valait 0 ou 1 sans message : mettez la bibliothèque à jour.
- **Exception : les listes, comme la courbe d'une pompe.** La virgule y sépare les valeurs.
  Écrivez ``7.5, 8.2``. Un élément illisible est refusé : le message nomme le champ.
- **Ne laissez pas un champ vide** : il prend une valeur par défaut, sans message (1 pour la
  Constante en simulation temporelle).
- **Le pas de temps doit être bien plus court que le signal.** Avec une période d'une
  heure et un pas d'une heure, un créneau reste toujours en haut et un sinus ne bouge
  plus (contrôle ci-dessous). Prenez un pas qui divise la durée du niveau haut.
- En simulation temporelle, la consigne d'un PID doit venir **directement**
  d'un générateur : un générateur passé par Add ou Multiply avant le PID est
  refusé (« la consigne doit venir d'un générateur de signal »).
- La fréquence du Sinus est en Hz, pas en rad/s ni en heures.
- Le rapport cyclique hors de 0 à 1 est ramené dans cet intervalle sans
  message.

Contrôle
--------

.. code-block:: python

   import numpy as np

   # 1. moyenne sur 24 h d'un créneau 9 / 6 m³/h : un quart d'heure en haut par heure
   attendu = 6.0 + 0.25 * (9.0 - 6.0)
   print(f"créneau, moyenne attendue {attendu:.2f} m³/h")
   for pas in (60, 300, 900, 1800, 3600):                                   # s
       t = np.arange(0, 86400, pas)
       creneau = np.mean([g.square(9.0, 6.0, 3600.0, 0.25, x) for x in t])
       sinus = np.ptp([g.sine(1.5, 1 / 3600, 0.0, 7.5, x) for x in t])      # crête à crête, attendu 3
       print(f"  pas {pas:4d} s : créneau {creneau:.2f} m³/h, sinus {sinus:.2f} crête à crête")

   # 2. volume d'une rampe de 6 à 9 m³/h en une heure : (6 + 9) / 2 = 7,5 m³
   t = np.arange(0, 3600, 1.0) + 0.5
   print(f"rampe : {np.mean([g.ramp(6.0, 3.0 / 3600, x) for x in t]):.4f} m³ pour 7.5")

   # 3. Add de deux courants : la puissance d'enthalpie est conservée
   m = CalcNode_Add.evalOperation(noeud, depart, retour)
   entree = (2.0 * 293.0 + 1.5 * 126.0)                                     # kW
   print(f"Add : entrée {entree:.1f} kW, sortie {m[1] * m[3] / 1000:.1f} kW")

   # 4. saisie à virgule, texte illisible, fluides différents
   print("Constante « 7,5 » en simulation :", g.BY_OPCODE[830]({"value": "7,5"}, 0.0))
   air = ["air", 1.0, 2.0e5, 400_000.0]
   for essai in (lambda: g.BY_OPCODE[830]({"value": "sept"}, 0.0),
                 lambda: CalcNode_Sub.evalOperation(noeud, depart, air),
                 lambda: CalcNode_Add.evalOperation(noeud, depart, air)):
       try:
           print("accepté :", essai())
       except ValueError as exc:
           print("refusé :", exc)

Sortie réelle :

.. code-block:: text

   créneau, moyenne attendue 6.75 m³/h
     pas   60 s : créneau 6.75 m³/h, sinus 3.00 crête à crête
     pas  300 s : créneau 6.75 m³/h, sinus 3.00 crête à crête
     pas  900 s : créneau 6.75 m³/h, sinus 3.00 crête à crête
     pas 1800 s : créneau 7.50 m³/h, sinus 0.00 crête à crête
     pas 3600 s : créneau 9.00 m³/h, sinus 0.00 crête à crête
   rampe : 7.5000 m³ pour 7.5
   Add : entrée 775.0 kW, sortie 775.0 kW
   Constante « 7,5 » en simulation : 7.5
   refusé : Champ « value » : « sept » n'est pas un nombre.
   refusé : Substract : les deux courants n'ont pas le même fluide ('water' et 'air').
   refusé : Add : impossible de réunir deux fluides différents ('water' et 'air').

.. admonition:: Validation : formules comparées au calcul à la main
   :class: validation

   **Source** : aucun cas publié ; les formes de signal ont une valeur exacte.
   **Montage** : section ci-dessus (code exécuté).

   .. list-table::
      :header-rows: 1
      :widths: 52 16 16 16

      * - Grandeur
        - Attendu
        - Modèle
        - Écart
      * - Moyenne du créneau, pas de 60 à 900 s
        - 6,75 m³/h
        - 6,75 m³/h
        - 0
      * - Moyenne du créneau, pas de 1 800 s
        - 6,75 m³/h
        - 7,50 m³/h
        - +11 %
      * - Moyenne du créneau, pas de 3 600 s
        - 6,75 m³/h
        - 9,00 m³/h
        - +33 %
      * - Volume de la rampe sur une heure
        - 7,5 m³
        - 7,5 m³
        - 0
      * - Puissance d'enthalpie après Add
        - 775 kW
        - 775 kW
        - 0

   **Conclusion.** Les formules sont justes. Les écarts viennent du pas de temps, pas du
   générateur. L'afficheur et les liaisons de signal ne sont pas contrôlés ici.

Voir aussi
----------

- :doc:`regulation_pid` — la consigne d'échelon en action ;
- :doc:`simulation_temporelle` — quand les signaux sont évalués au temps
  simulé ;
- :doc:`../002-thermodynamic_cycles/capteur_signaux` — liaisons de signal.
