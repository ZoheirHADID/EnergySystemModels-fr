.. _dp_regulator:

Régulateur de pression différentielle
=====================================

.. figure:: ../images/schema_dpregulator.svg
   :alt: Schéma de DpRegulator : forme, ports et connexions
   :align: center
   :width: 100%

   Forme, ports et raccordement de ``DpRegulator`` ; paramètres sous leur
   nom de code, avec leur valeur par défaut.

À quoi ça sert
--------------

Un régulateur de pression différentielle (type IMI TA **STAP**, **STAM**,
**STAP-R**) maintient une pression différentielle constante sur une colonne ou un
circuit, quelles que soient les variations de pression du réseau. Le modèle calcule
la perte qu'il doit absorber pour tenir sa consigne :

.. math::

   \Delta P_{reg} = \max\left(\Delta P_{open},\; P_{in} - p_{return} - dp_{setpoint}\right)

où :math:`\Delta P_{open} = (Q / K_{v,max})^2 \cdot 10^5` est sa perte grand
ouvert. Tant que la pression le permet, il régule ; sinon il s'ouvre en grand.
Dans ``PyqtSimulator``, c'est le nœud **« Régulateur de Δp »**, présent dans les
scènes *Régulateur de pression différentielle (STAP)* et *Usine — réseau
industriel maillé*.

Exemple minimal
---------------

.. code-block:: python

   from ThermodynamicCycles.Source import Source
   from ThermodynamicCycles.Hydraulic import DpRegulator
   from ThermodynamicCycles.Connect import Fluid_connect

   # Amont : départ de colonne, eau à 60 °C, 3 bar, 0,5 kg/s
   SOURCE = Source.Object()
   SOURCE.fluid = "water"
   SOURCE.Pi_bar = 3.0        # bar
   SOURCE.Ti_degC = 60        # °C
   SOURCE.F = 0.5             # kg/s
   SOURCE.calculate()

   # Régulateur STAP DN25 : tient 20 kPa entre sa sortie et le retour de colonne
   REG = DpRegulator.Object()
   Fluid_connect(REG.Inlet, SOURCE.Outlet)
   REG.dn = "STAP-DN25"          # type IMI TA -> Kv max du catalogue
   REG.dp_setpoint = 20000.0     # Pa, consigne
   REG.p_return = 250000.0       # Pa, pression au retour (capillaire)
   REG.calculate()

   print(REG.df.drop("Timestamp"))

Sortie réelle :

.. code-block:: text

                  DpRegulator
   fluid                water
   F_kgs                  0.5
   Q_m3h             1.830603
   dn               STAP-DN25
   Kv_max                 6.3
   dp_setpoint_Pa     20000.0
   p_return_Pa       250000.0
   dp_open_Pa       8443.2003
   dP_Pa              30000.0
   regulating            True
   P_out_Pa          270000.0
   P_in_Pa           300000.0

Lecture : l'entrée est à 3 bar, le retour à 2,5 bar ; pour tenir 20 kPa entre sa
sortie et le retour, le régulateur absorbe 30 kPa. Grand ouvert, il n'en perdrait
que 8,4 kPa (``dp_open_Pa``) : il est donc bien **en régulation**
(``regulating = True``).

Ce qu'on personnalise
---------------------

.. list-table::
   :header-rows: 1
   :widths: 22 44 18 16

   * - Paramètre
     - Effet
     - Valeurs
     - Source
   * - ``dn``
     - type du régulateur ; donne son Kv maximal dans le catalogue IMI TA
     - ``'STAP-DN15'`` … (voir ``DpRegulator.regulator_types()``)
     - documentation IMI TA
   * - ``kv_max`` (m³/h)
     - Kv maximal saisi directement, utilisé **seulement** si ``dn = None``
     - > 0
     - constructeur
   * - ``dp_setpoint`` (Pa)
     - consigne de pression différentielle
     - 10 000 à 60 000 (plage courante STAP)
     - commentaire du code
   * - ``p_return`` (Pa)
     - pression au point de référence (capillaire relié au retour) ; **sans
       elle, pas de régulation**
     - pression du retour
     - —

Variante exécutée : la pression au retour, puis la consigne.

.. code-block:: python

   from ThermodynamicCycles.Source import Source
   from ThermodynamicCycles.Hydraulic import DpRegulator
   from ThermodynamicCycles.Connect import Fluid_connect

   # variante : pression de retour et consigne
   print("p_return (Pa)  consigne (Pa)  dP absorbée (Pa)  régule   P_out - p_return (Pa)")
   for p_return, consigne in ((250000.0, 20000.0), (270000.0, 20000.0), (279000.0, 20000.0),
                              (250000.0, 40000.0)):
       SOURCE = Source.Object()
       SOURCE.fluid = "water"; SOURCE.Pi_bar = 3.0; SOURCE.Ti_degC = 60; SOURCE.F = 0.5
       SOURCE.calculate()
       REG = DpRegulator.Object()
       Fluid_connect(REG.Inlet, SOURCE.Outlet)
       REG.dn = "STAP-DN25"
       REG.dp_setpoint = consigne
       REG.p_return = p_return
       REG.calculate()
       print(f"{p_return:12.0f}  {consigne:12.0f}  {REG.delta_P:16.1f}  {str(REG.regulating):7s}"
             f"  {REG.Outlet.P - p_return:10.1f}")

Sortie réelle :

.. code-block:: text

   p_return (Pa)  consigne (Pa)  dP absorbée (Pa)  régule   P_out - p_return (Pa)
         250000         20000           30000.0  True        20000.0
         270000         20000           10000.0  True        20000.0
         279000         20000            8443.2  False       12556.8
         250000         40000           10000.0  True        40000.0

Ce que ça dit :

* tant qu'il régule, le régulateur tient **exactement** la consigne
  (P_out − p_return = 20 000 Pa, puis 40 000 Pa) en absorbant la différence ;
* quand le retour remonte à 2,79 bar, la pression disponible ne suffit plus : il
  s'ouvre en grand (``regulating = False``), n'absorbe plus que sa perte propre
  (8 443 Pa), et le différentiel **tombe sous la consigne** (12 557 Pa au lieu
  de 20 000). C'est le signe d'un circuit sous-alimenté.

Éprouver le modèle
------------------

.. code-block:: python

   from ThermodynamicCycles.Source import Source
   from ThermodynamicCycles.Hydraulic import DpRegulator
   from ThermodynamicCycles.Connect import Fluid_connect

   def regulateur(**reglages):
       SOURCE = Source.Object()
       SOURCE.fluid = "water"; SOURCE.Pi_bar = 3.0; SOURCE.Ti_degC = 60; SOURCE.F = 0.5
       SOURCE.calculate()
       R = DpRegulator.Object()
       Fluid_connect(R.Inlet, SOURCE.Outlet)
       for cle, valeur in reglages.items():
           setattr(R, cle, valeur)
       return R

   # 1) Sans pression de référence, le régulateur est calculé grand ouvert
   R = regulateur(); R.calculate()
   print("p_return = None -> regulating =", R.regulating, "| dP =", round(R.delta_P, 1), "Pa")

   # 2) Un type de régulateur absent du catalogue IMI TA est refusé
   R = regulateur(dn="STAP-DN99")
   try:
       R.calculate()
   except ValueError as e:
       print("refusé :", str(e)[:78], "…")

   # 3) Un Kv nul est refusé
   R = regulateur(dn=None, kv_max=0.0)
   try:
       R.calculate()
   except ValueError as e:
       print("refusé :", e)

Sortie réelle :

.. code-block:: text

   p_return = None -> regulating = None | dP = 8443.2 Pa
   refusé : type de regulateur inconnu 'STAP-DN99' (STAP / STAM / STAP-R attendus) ; dispo …
   refusé : Kv_max doit etre > 0 (dn ou kv_max)

* sans ``p_return``, le régulateur est calculé **grand ouvert** et
  ``regulating`` vaut ``None`` : pensez à lui donner la pression de référence ;
* un type absent du catalogue est refusé par ``ValueError``, dont le message
  liste les types disponibles ;
* un Kv nul ou négatif est refusé.

Toutes les entrées
------------------

.. list-table::
   :header-rows: 1
   :widths: 26 26 48

   * - Entrée
     - Défaut
     - Rôle
   * - ``dn``
     - ``'STAP-DN25'``
     - cle TA_Valve -> Kv max ; None -> kv_max direct
   * - ``kv_max``
     - ``None``
     - m3/h, utilise si dn est None
   * - ``dp_setpoint``
     - ``20000.0``
     - Pa (20 kPa, plage courante STAP 10-60 kPa)
   * - ``p_return``
     - ``None``
     - Pa, pression au point de reference (capillaire)
   * - ``delta_P``
     - ``None``
     - **résultat**, recalculé à chaque appel : perte de charge du régulateur (Pa)
   * - ``regulating``
     - ``None``
     - **résultat**, recalculé à chaque appel : ``True`` s'il régule, ``False`` s'il est grand ouvert, ``None`` sans ``p_return``

Lignes du ``df`` de sortie : ``fluid``, ``F_kgs``, ``Q_m3h``, ``dn``, ``Kv_max``, ``dp_setpoint_Pa``, ``p_return_Pa``, ``dp_open_Pa``, ``dP_Pa``, ``regulating``, ``P_out_Pa``.

.. note::

   Les trois blocs Python de cette page décrivent l'API du modèle et s'exécutent
   chacun de son côté ; les **résultats de la scène** livrée, plus bas, constituent
   un relevé d'interface et non une sortie de ces blocs.

.. _regulateur_dp_scene:

La scène livrée : deux colonnes, un STAP, un circuit non régulé
----------------------------------------------------------------

**Où la trouver.** Menu **Fichier > Exemples > 3 - Hydraulique > Regulation >
Regulateur de pression differentielle (STAP)**. C'est le cas d'usage réel : un
STAP en pied de colonne tient 20 kPa sur les **deux étages** qu'il alimente,
pendant qu'un **autre circuit**, non régulé, partage le même réseau — c'est lui
qui fait varier la pression amont et met le régulateur à l'épreuve.

La scène compte **dix-neuf nœuds** : une bâche, une pompe à courbe, un té de
départ, deux étages (tuyau + vanne TA), le STAP, un circuit non régulé, et des
capteurs de débit.

**Paramètres de la scène** — relevés dans le fichier livré :

.. list-table:: Paramètres
   :header-rows: 1
   :widths: 16 24 20 40

   * - Nœud
     - Paramètre
     - Valeur
     - Ce qu'elle impose
   * - Bâche (10)
     - ``p`` / ``choice_boundary``
     - **2,0 bar** / *Pression imposée*
     - la pression de retour, référence du ΔP
   * - Pompe (260)
     - ``choice_mode``
     - *Courbe (3 points)*
     - Q-HMT : (5 ; 20 ; 35) m³/h → (32 ; 28 ; 20) m et rendements (0,45 ; 0,72 ; 0,62)
   * - Pompe (260)
     - ``pdis``
     - **5,0 bar**
     - pression de refoulement visée
   * - STAP (945)
     - ``setpoint``
     - **20 kPa**
     - la consigne de pression différentielle
   * - STAP (945)
     - ``choice_dn``
     - *STAP-DN50*
     - le catalogue (Kv max)
   * - STAP (945)
     - ``circuit_end``
     - *Retour colonne régulée*
     - **le nœud dont la pression sert de référence** au ΔP tenu
   * - TA étage 1 (520)
     - ``choice_dn`` / ``turns``
     - *STAD-DN32* / **2,5 tours**
     - l'équilibrage de l'étage 1
   * - TA étage 2 (520)
     - ``choice_dn`` / ``turns``
     - *STAD-DN32* / **2,5 tours**
     - l'équilibrage de l'étage 2

.. note::

   ``circuit_end`` est le paramètre qui décide de tout : c'est **lui** qui dit au
   régulateur *entre quels deux points* il doit tenir 20 kPa. Le mettre sur le
   mauvais nœud ne provoque aucune erreur — le régulateur tient alors un ΔP juste,
   mais pas celui qu'on voulait.

**Paramètres et valeurs de la scène livrée** (relevé d'interface du 10/12/2026,
exécution hors IHM : ``fileLoad`` puis ``simulate()``, nœud par nœud) :

.. code-block:: text

   État du réseau : converged, résidu max 1.3e-15 < tolérance 1e-08 (33 évaluations)

   Bâche (10)                 p_eff = 2.000 bar
   Pompe (260)                pref = 4.3455 bar   P arbre = 2.620 kW
                              hmt  = 23.96 m      eta = 0.709  flowop = 28.497 m³/h
   Aller colonne (530)        v = 0.6790 m/s  re = 33837  dp = 2338.74 Pa
   STAP colonne (945)         dp = 189690.95 Pa   pout = 2.3950 bar
                              mode = régule (consigne tenue)
   Étage 1 (530)              v = 0.9688 m/s  re = 30900  dp = 5938.74 Pa
   Équilibrage étage 1 (520)  dp = 13022.12 Pa  kv = 7.770  q = 2.805 m³/h
   Étage 2 (530)              v = 0.6888 m/s  re = 21969  dp = 5282.06 Pa
   Équilibrage étage 2 (520)  dp = 14584.11 Pa  kv = 5.220  q = 1.994 m³/h
   Autre circuit (530)        v = 3.3525 m/s  re = 167072 dp = 94808.87 Pa
   Équilibrage autre (520)    dp = 121384.32 Pa kv = 21.500 q = 23.698 m³/h
   Capteur Q étage 1          display = 2.8 m³/h
   Capteur Q étage 2          display = 2.0 m³/h

**Ce que ces chiffres disent, et pourquoi c'est l'usage réel du STAP.** Le
régulateur annonce ``mode = régule`` et absorbe **189,7 kPa** entre sa sortie et
le retour de la colonne : il tient bien ses 20 kPa, et c'est **lui** qui encaisse
tout l'écart de pression du réseau. Les deux étages reçoivent **2,8** et
**2,0 m³/h**, et leurs vannes TA (7,77 et 5,22 de Kv) ne sont là que pour égaliser
les deux — elles ne participent pas à la régulation.

Le **circuit non régulé**, lui, prend **23,7 m³/h**, soit **83 %** du débit total
de la pompe (28,5 m³/h). C'est ce qui rend le cas intéressant : sans STAP, une
variation de ce circuit déplacerait toute la pression disponible sur les colonnes.
Le STAP la découple — c'est exactement ce qu'on lui demande, et la scène le
montre en une seule exécution.

.. admonition:: Ce que cette section ne prétend pas
   :class: note

   La scène **n'est pas** une validation au sens de l'encadré ci-dessous : elle
   montre le régulateur en situation. La validation, elle, porte sur le Kv du
   régulateur (ISA-75.01.01 / IEC 60534-2-1).

.. _regulateur_dp_scene_buses:

L'autre scène : un dépresseur, deux buses, un limiteur de débit
----------------------------------------------------------------

**Où la trouver.** Menu **Fichier > Exemples > 3 - Hydraulique > Regulation >
Reducteur de pression et buses**. Le montage est courant en industrie : un réseau
à 6 bar, un dépresseur qui tient **3,5 bar**, puis un collecteur qui alimente deux
antennes — l'une avec une **buse libre** (K = 80), l'autre avec une buse plus grosse
(K = 115) mais protégée par un **limiteur à 3 m³/h**.

La scène compte **douze nœuds**.

**Paramètres**, relevés dans le fichier livré :

.. list-table:: Paramètres de la scène
   :header-rows: 1
   :widths: 20 22 18 40

   * - Nœud
     - Paramètre
     - Valeur
     - Ce qu'elle impose
   * - Réseau (10)
     - ``p``
     - **6,0 bar**
     - pression amont imposée
   * - Tuyau DN50 (530)
     - ``dmm`` / ``length``
     - **50 mm** / **30 m**
     - la perte de charge d'amenée
   * - Détenseur PRV (966)
     - ``setpoint`` / ``kvmax``
     - **3,5 bar** / 40
     - la pression tenue en aval
   * - Antennes (530)
     - ``dmm`` / ``length``
     - **25 mm** / **15 m**
     - deux antennes identiques
   * - Buse A (971)
     - ``k`` / ``choice_law``
     - **80** / *Facteur K (L/min/bar^γ)*
     - buse libre, γ = 0,5
   * - Limiteur FCV (968)
     - ``setpoint`` / ``kvmax``
     - **3,0 m³/h** / 25
     - bride le débit de la seconde branche
   * - Buse B (971)
     - ``k``
     - **115**
     - buse plus grosse, mais bridée en amont

**Paramètres et valeurs de la scène livrée** (relevé d'interface du 06/12/2026,
exécution hors IHM : ``fileLoad`` puis ``simulate()``, nœud par nœud) :

.. code-block:: text

   État : converged, résidu max 2.2e-16 < tolérance 1e-08 (21 évaluations)

   Réseau 6 bar (10)         p_eff = 6.000 bar
   Tuyau DN50 - 30 m (530)   v = 1.2829 m/s  re = 63951  dp = 11427.64 Pa
                             pout = 5.8857 bar
   Détenseur 3,5 bar (966)   dp = 238572.36 Pa  pout = 3.5000 bar
                             qv = 9.0681 m³/h  pin = 5.8857 bar
                             mode = régule (consigne tenue)
   Antenne A DN25 (530)      v = 3.4338 m/s  re = 85588  dp = 88920.80 Pa
                             pout = 2.6114 bar
   Buse A (K 80) (971)       qv = 6.0681 m³/h   pin = 2.6114 bar
   Antenne B DN25 (530)      v = 1.6977 m/s  re = 42314  dp = 23197.07 Pa
                             pout = 3.2595 bar
   Buse B (K 115) (971)      qv = 3.0000 m³/h   pin = 1.2023 bar
   Capteur Q buse A          display = 6.1 m³/h
   Capteur Q buse B          display = 3.0 m³/h

**Ce que ces chiffres disent.** Le dépresseur **tient exactement 3,5 bar** et
absorbe **238,6 kPa** : c'est lui qui encaisse l'écart entre les 5,89 bar du
réseau et la consigne. Les deux antennes sont **identiques** (25 mm, 15 m) et
pourtant leurs pertes de charge diffèrent d'un facteur **3,8** — 88,9 kPa contre
23,2 kPa — parce que les débits diffèrent : 6,07 contre 3,00 m³/h.

Le **limiteur fait son travail** : la buse B a un K de **115**, soit 44 % de plus
que la buse A, mais son débit est **bridé à 3,000 m³/h** exactement. C'est la
valeur de consigne du nœud 968, et elle est **tenue au chiffre près**. Sans lui, la
buse B passerait environ **7,3 m³/h** (le rapport des K appliqué au débit de A) et
déséquilibrerait tout le collecteur.

.. admonition:: Ce que cette section ne prétend pas
   :class: note

   Comme la précédente : la scène **montre** deux régulateurs en série dans un
   réseau, elle ne **valide** pas leurs lois (Kv ISA-75.01.01 pour le dépresseur,
   loi de buse pour l'émetteur).


Pour aller plus loin
--------------------

* :doc:`TA_valve` — la vanne d'équilibrage TA, dont le régulateur reprend le
  catalogue Kv.
* :doc:`resolution_circuit` — dans un réseau résolu par le solveur nodal, la
  pression de référence est celle du nœud d'arrivée de la branche.
* :doc:`index` — tous les modèles hydrauliques.

.. admonition:: Validation : non faite, source non détenue
   :class: validation

   **État.** Aucune valeur de cette page n'est confrontée à une source publiée.

   - Les **Kv max** des STAP / STAM / STAP-R (6,3 pour un STAP-DN25…) viennent du
     catalogue de ``TA_Valve``, qui ne cite pas la fiche IMI TA dont ils sont tirés.
     La fiche n'est pas dans la bibliothèque (recherche du 08/12/2026).
   - L'ancien encadré renvoyait à ANSI/ISA-75.01.01 et CEI 60534-2-1 : ces normes
     définissent le Kv d'une vanne, pas le comportement d'un régulateur de ΔP.

   **Consigne.** Pour un dimensionnement, relever le Kv max sur la fiche du
   fabricant et le saisir dans ``kv_max`` plutôt que de passer par ``dn``.

   **Ce qui est vérifié par l'exemple** : la loi du modèle elle-même
   (ΔP_reg = max(ΔP_open, P_in − p_return − dp_setpoint)), pas une valeur externe.
