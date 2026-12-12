.. _propagation_pression:

Propagation de pression
=======================

.. figure:: ../images/param_fluid_connect.svg
   :alt: Fluid_connect déplace l'état vers l'aval et la pression vers l'amont
   :align: center
   :width: 100%

   Une connexion travaille dans les deux sens : l'état descend vers l'aval, la pression remonte.

Les modèles hydrauliques se comportent comme un **circuit électrique**, avec une
correspondance directe :

.. list-table::
   :header-rows: 1
   :widths: 30 30 40

   * - Hydraulique
     - Électrique
     - Loi
   * - Débit :math:`\dot m` (kg/s)
     - Courant :math:`I`
     - **Loi des nœuds (KCL)** : :math:`\sum \dot m_{\text{entrant}} = \sum \dot m_{\text{sortant}}`
   * - Pression :math:`P` (Pa)
     - Potentiel :math:`V`
     - Un **nœud** a un potentiel unique (pressions homogènes)
   * - Composant (résistance)
     - Résistance :math:`R`
     - :math:`\Delta P = f(\dot m)` (chute de potentiel)
   * - Circuit série
     - Résistances en série
     - **Loi des mailles (KVL)** : :math:`\sum \Delta P = P_{\text{amont}} - P_{\text{aval}}`

Sens de propagation
-------------------

Une **résistance** (tube, coude, vanne, té…) **reçoit un débit** et calcule sa
perte de charge :math:`\Delta P`. La **pompe**, elle, impose le débit à partir du
:math:`\Delta P` qu'elle voit sur sa courbe.

La **pression est un potentiel ancré en aval** (un puits / une condition limite
impose sa pression). Chaque composant remonte alors la pression **à contre-courant
du débit** :

.. math::

   P_{\text{entrée}} = P_{\text{sortie}} + \Delta P

Ce comportement est **événementiel** : la pression est une *property* du port
fluide ; l'imposer déclenche le ``callback`` du composant, qui recalcule
(``calculate()``) et propage. Si aucune pression aval n'est connue, on retombe
sur le sens direct :math:`P_{\text{sortie}} = P_{\text{entrée}} - \Delta P`.

Exemple : la pression remonte depuis l'aval
-------------------------------------------

Deux vannes en série (Kvs 4 puis 6,3) sur une ligne d'eau à 20 °C, 4 m³/h. On
calcule d'abord dans le sens direct, puis on impose la pression de sortie, comme
le ferait une bâche ou un réseau aval :

.. code-block:: python

   from ThermodynamicCycles.Source import Source
   from ThermodynamicCycles.Hydraulic import GeneralValve
   from ThermodynamicCycles.Connect import Fluid_connect

   def montage():
       """Eau 20 °C, 4 bar, 4 m3/h -> vanne Kvs 4 -> vanne Kvs 6,3."""
       SOURCE = Source.Object()
       SOURCE.fluid = "water"
       SOURCE.Pi_bar = 4.0
       SOURCE.Ti_degC = 20
       SOURCE.F_m3h = 4.0
       SOURCE.calculate()
       V1 = GeneralValve.Object()
       Fluid_connect(V1.Inlet, SOURCE.Outlet)
       V1.Kvs, V1.ouverture, V1.D_mm = 4.0, 1.0, 25
       V1.calculate()
       V2 = GeneralValve.Object()
       Fluid_connect(V2.Inlet, V1.Outlet)
       V2.Kvs, V2.ouverture, V2.D_mm = 6.3, 1.0, 32
       V2.calculate()
       return SOURCE, V1, V2

   SOURCE, V1, V2 = montage()
   print(f"Sens direct   : entrée V1 {V1.Inlet.P/1e5:.4f} bar -> sortie V1 {V1.Outlet.P/1e5:.4f} -> sortie V2 {V2.Outlet.P/1e5:.4f} bar")
   print(f"Pertes        : V1 {V1.delta_P:.0f} Pa, V2 {V2.delta_P:.0f} Pa")

   V2.Outlet.P = 2.0e5      # pression imposée en aval (bâche, réseau, puits)
   print(f"Aval imposé   : sortie V2 {V2.Outlet.P/1e5:.4f} bar <- entrée V2 {V2.Inlet.P/1e5:.4f} <- entrée V1 {V1.Inlet.P/1e5:.4f} bar")
   print(f"Source        : {SOURCE.Outlet.P/1e5:.4f} bar (saisie : 4 bar)")

Sortie réelle :

.. code-block:: text

   Sens direct   : entrée V1 4.0000 bar -> sortie V1 3.0008 -> sortie V2 2.5979 bar
   Pertes        : V1 99924 Pa, V2 40284 Pa
   Aval imposé   : sortie V2 2.0000 bar <- entrée V2 2.4028 <- entrée V1 3.4021 bar
   Source        : 3.4021 bar (saisie : 4 bar)

Lecture : les pertes ne changent pas (0,999 + 0,403 = 1,402 bar), seul l'ancrage
change. Imposer 2 bar en sortie fait remonter 2 + 0,403 = 2,403 bar à l'entrée de
V2, puis 2,403 + 0,999 = 3,402 bar à l'entrée de V1 — et jusque dans la source, dont
les 4 bar saisis sont remplacés.

Ordonnanceur différé
--------------------

Dans l'exemple ci-dessus, chaque écriture de pression rappelle **aussitôt** le
composant voisin, qui recalcule et écrit à son tour : une cascade récursive. Sur un
grand réseau, elle est lente et son ordre n'est pas maîtrisé. Le module
``ThermodynamicCycles.FluidPort.propagation`` la remplace, à la demande, par une
**file** de composants à recalculer, vidée jusqu'au point fixe :

.. code-block:: python

   from ThermodynamicCycles.FluidPort.propagation import propagation_context

   SOURCE, V1, V2 = montage()
   with propagation_context() as sched:
       V2.Outlet.P = 2.0e5
       print(f"Dans le bloc  : entrée V1 {V1.Inlet.P/1e5:.4f} bar, {sched.pending()} recalcul en file")
   print(f"Après le bloc : entrée V2 {V2.Inlet.P/1e5:.4f} bar, entrée V1 {V1.Inlet.P/1e5:.4f} bar, {sched.steps} recalculs")

Sortie réelle :

.. code-block:: text

   Dans le bloc  : entrée V1 4.0000 bar, 1 recalcul en file
   Après le bloc : entrée V2 2.4028 bar, entrée V1 3.4021 bar, 3 recalculs

Dans le bloc ``with``, l'écriture est seulement **mise en file** : rien n'est
encore recalculé (l'entrée de V1 est toujours à 4 bar). À la sortie du bloc, la file
est vidée (3 recalculs) et l'on retrouve **exactement** les pressions du mode
synchrone. Sans bloc ``propagation_context`` actif, rien ne change : c'est le
comportement historique.

Les trois objets du module :

* ``propagation_context(async_mode=False)`` — le bloc ``with`` ci-dessus ; il rend
  l'ordonnanceur et le retire à la sortie (un ordonnanceur par fil d'exécution) ;
* ``PropagationScheduler`` — la file elle-même : ``pending()`` (taille de la file),
  ``solve()`` (la vider), ``steps`` (recalculs du dernier vidage) ;
* ``TwoPortPressureMixin`` — le comportement commun des composants à deux ports
  (coudes, vannes, singularités) : choix du sens, écriture « silencieuse » du port
  calculé, report de la composition de l'entrée vers la sortie. On n'y touche pas
  depuis un script ; on règle seulement ``pressure_propagation`` (ci-dessous).

Personnalisation
----------------

.. list-table::
   :header-rows: 1
   :widths: 30 20 50

   * - Paramètre
     - Défaut
     - Rôle
   * - ``pressure_propagation`` (composant à deux ports : vanne, coude, singularité)
     - ``"auto"``
     - ``"auto"`` : une sortie **imposée** fait remonter l'entrée, une sortie que le
       composant a lui-même calculée ne compte pas ; ``"forward"`` : toujours
       sortie = entrée − ΔP, la sortie saisie est recalculée ; ``"upstream"`` : dès
       qu'une sortie est connue, l'entrée est remontée
   * - ``propagation_context(async_mode=...)``
     - ``False``
     - ``False`` : la file est vidée à la sortie du bloc ``with`` ; ``True`` : le
       vidage est programmé dans la boucle Qt de l'interface (repli immédiat hors Qt)
   * - ``PropagationScheduler(max_steps=...)``
     - 1 000 000
     - nombre maximal de recalculs d'un vidage ; atteint, le vidage s'arrête (voir
       les pièges)

Variante exécutée : sortie saisie, sens direct forcé
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Avec ``pressure_propagation = "forward"``, une pression écrite en sortie n'est pas
une condition limite : le composant repart de son entrée.

.. code-block:: python

   # variante : sens direct forcé, la sortie saisie n'est pas une condition limite
   SOURCE, V1, V2 = montage()
   V2.pressure_propagation = "forward"
   V2.Outlet.P = 2.0e5
   print(f"forward       : entrée V2 {V2.Inlet.P/1e5:.4f} bar, sortie V2 {V2.Outlet.P/1e5:.4f} bar (la saisie de 2 bar est recalculée)")

Sortie réelle :

.. code-block:: text

   forward       : entrée V2 3.0008 bar, sortie V2 2.5979 bar (la saisie de 2 bar est recalculée)

Pièges
------

* **La source est écrasée.** Imposer une pression aval **et** une pression de
  source surdétermine la ligne : c'est l'aval qui gagne, et la source affiche la
  pression remontée (3,4021 bar au lieu des 4 saisis, exemple ci-dessus). Pour
  trouver le débit qui relie deux pressions connues, il faut un solveur de réseau
  (:doc:`resolution_circuit`), pas la propagation.
* **Un coude écrête sa sortie à 1 bar absolu, sans le dire.** Les composants qui
  passent par ``TwoPortPressureMixin`` (coudes, singularités) n'écrivent jamais
  une pression inférieure à 1 bar absolu (``MIN_VALID_PRESSURE_PA = 1e5``), mais
  publient leur vraie perte de charge — la loi des mailles n'est plus tenue :

  .. code-block:: python

     import math
     from ThermodynamicCycles.Hydraulic import CurvedBend

     S = Source.Object(); S.fluid = "water"; S.Pi_bar = 1.02; S.Ti_degC = 20; S.F_m3h = 40.0; S.calculate()
     COUDE = CurvedBend.Object(); Fluid_connect(COUDE.Inlet, S.Outlet)
     COUDE.d_hyd, COUDE.R_0, COUDE.delta = 0.05, 0.05, math.pi / 2
     COUDE.calculate()
     print(f"Coude : dP publié {COUDE.delta_P:.0f} Pa, sortie {COUDE.Outlet.P:.0f} Pa, entrée - dP = {COUDE.Inlet.P - COUDE.delta_P:.0f} Pa")

  Sortie réelle :

  .. code-block:: text

     Coude : dP publié 3830 Pa, sortie 100000 Pa, entrée - dP = 98170 Pa

  Une ligne d'aspiration ou un circuit en dépression se calcule donc faux sans
  avertissement : vérifier ``Inlet.P - delta_P`` contre ``Outlet.P``. Défaut signalé
  (``BUGS_LIB.md``). La vanne générique, elle, n'écrête pas.
* **Une erreur pendant le vidage est avalée.** ``solve()`` ignore l'exception d'un
  composant incomplet pour ne pas interrompre la propagation : un composant mal
  renseigné garde ses anciennes valeurs. Contrôler les sorties après le bloc.
* **``max_steps`` atteint = arrêt muet.** Le vidage s'interrompt, la file n'est pas
  vide et rien ne le signale : comparer ``sched.steps`` à ``max_steps``, ou
  ``sched.pending()`` à 0.
* **Le tube droit ne garde pas exactement la pression imposée.** ``StraightPipe``
  a sa propre logique (pas ``TwoPortPressureMixin``) : avec ``Outlet.P = 2e5``,
  il remonte l'entrée puis recalcule la sortie à la masse volumique de la nouvelle
  entrée, et rend 200 000,77 Pa au lieu de 200 000. L'écart est négligeable en
  eau, mais la sortie n'est plus considérée comme imposée au calcul suivant.
  Défaut signalé (``BUGS_LIB.md``).

.. admonition:: Validation
   :class: important

   La propagation est un mécanisme de calcul (sens de passage, ordre des
   recalculs), pas un modèle physique : il n'y a pas de référence publiée à
   confronter. Les pertes de charge propagées sont celles des composants,
   validés dans leurs pages. Ce que la bibliothèque contrôle (tests relancés le
   12/12/2026, tous verts) :

   * ``test/Hydraulic/test_pressure_propagation.py`` (13 tests) : pour les
     coudes courbe et vif, la contraction et l'expansion brusques, une sortie
     imposée remonte la pression d'entrée, l'écriture de ``Outlet.P`` déclenche
     seule le recalcul, et l'expansion fait remonter la pression statique ;
   * ``test/Hydraulic/test_backend_series_propagation.py`` (3 tests) : sur une
     série pompe + réseau, la pression d'aspiration propagée égale la pression
     de source moins la perte du réseau à 1 Pa près, et la HMT couvre la perte
     totale à 0,1 bar près ;
   * ``test/Hydraulic/test_etat_global_par_thread.py`` (7 tests) : un
     ``propagation_context`` ouvert dans un thread ne capte pas les écritures
     d'un autre thread.

Composants supportés
--------------------

Le principe (conserver la température, recalculer :math:`h`, propager la
pression aval→amont) est implémenté **dans les modèles** : tube droit, vanne TA,
vanne 3 voies, coudes, réduction et élargissement de section, tés, et la
``Source``, qui conserve :math:`T` et recalcule :math:`h` à la pression réseau
imposée.

La suite : :doc:`loi_des_noeuds`, puis :doc:`resolution_circuit`. Les ports eux-mêmes : :doc:`../ports_connexions`.
