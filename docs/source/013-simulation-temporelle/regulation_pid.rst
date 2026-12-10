.. _regulation_pid:

Régulation PID
==============

Un régulateur **PID** compare une **consigne** (60 °C, 9 m³/h…) à une
**mesure**, et en déduit une **commande** entre 0 et 1 : l'ouverture d'une
vanne, la fraction de puissance d'une résistance. La bibliothèque en fournit un,
``ThermodynamicCycles.Signals.PIDController``, utilisable de deux façons :

- **en Python**, dans votre propre boucle de temps (ci-dessous, un ballon
  électrique) ;
- **dans PyqtSimulator**, où le nœud « PID » lit un capteur et pilote une vanne
  pendant la :doc:`simulation temporelle <simulation_temporelle>`.

.. figure:: ../images/schema_boucle_pid.svg
   :alt: Boucle de régulation : capteur, PID, vanne, consigne
   :align: center
   :width: 100%

   La boucle de l'exemple « Régulation de débit par PID », avec les icônes de
   la palette : le **capteur** mesure le débit, le **PID** calcule l'ouverture,
   la **vanne** l'applique ; l'**échelon** fournit la consigne.

----

Comment le PID calcule
----------------------

À chaque pas ``dt`` (le « Pas PID ») :

.. math::

   e = \text{consigne} - \text{mesure}, \qquad
   u = \text{bias} + K_p\,e + K_i \sum e\,dt + K_d\,\frac{\Delta e}{dt}

puis ``u`` est borné entre ``out_min`` et ``out_max``. Trois garde-fous, lus
dans le code :

- **anti-emballement** : quand la sortie est en butée, l'intégrale cesse de
  croître dans le sens de la butée ; ``i_min`` / ``i_max`` bornent la
  **contribution** intégrale :math:`K_i \sum e\,dt`, dans l'unité de la sortie
  (corrigé le 24/09/2026 : elles bornaient l'intégrale brute, ce qui laissait un
  écart permanent) ;
- **action inverse** (``reverse_action = True``) : l'erreur devient
  mesure − consigne, pour un actionneur qui fait **baisser** la mesure quand on
  l'ouvre (vanne d'eau glacée sur une température d'air, par exemple) ;
- **démarrage sans à-coup** : ``preset_output(u0)`` règle l'intégrale pour que
  la première commande soit ``u0`` (l'ouverture actuelle de la vanne).

----

Exemple : maintenir un ballon électrique à 60 °C
------------------------------------------------

Un ballon de 100 L, mal isolé (20 W/K), chauffé par une résistance de 6 kW. Le
PID échantillonne toutes les 60 s et règle la fraction de puissance ``u``. Le
procédé (le ballon) est écrit à la main en une ligne : c'est votre modèle, le
PID ne le connaît pas.

.. code-block:: python

   from ThermodynamicCycles.Signals.PIDController import Object as PIDController

   # Procédé : ballon de 100 L, pertes 20 W/K vers 15 °C, résistance 6 kW
   C = 100 * 4186.0        # capacité thermique, J/K
   P_max = 6000.0          # W
   UA = 20.0               # W/K
   T_amb = 15.0            # °C

   pid = PIDController()
   pid.setpoint = 60.0     # consigne, °C
   pid.Kp = 0.1            # 10 K d'écart -> pleine puissance
   pid.Ki = 0.0003         # annule l'écart résiduel
   pid.dt = 60.0           # pas du régulateur, s

   T = 15.0
   for k in range(181):                     # 3 h au pas de 60 s
       pid.Timestamp = k * 60.0             # temps en secondes
       pid.measurement = T
       u = pid.calculate()                  # fraction de puissance 0..1
       if k % 15 == 0:
           print(f"{k:4d} min  T = {T:5.2f} °C  u = {u:5.3f}")
       T += 60.0 * (u * P_max - UA * (T - T_amb)) / C   # bilan du ballon

   print(pid.df.round(3))

Sortie réelle :

.. code-block:: text

      0 min  T = 15.00 °C  u = 1.000
     15 min  T = 27.64 °C  u = 1.000
     30 min  T = 39.76 °C  u = 1.000
     45 min  T = 51.36 °C  u = 1.000
     60 min  T = 61.16 °C  u = 0.590
     75 min  T = 61.88 °C  u = 0.000
     90 min  T = 60.05 °C  u = 0.045
    105 min  T = 59.62 °C  u = 0.180
    120 min  T = 60.07 °C  u = 0.170
    135 min  T = 60.08 °C  u = 0.139
    150 min  T = 59.97 °C  u = 0.147
    165 min  T = 59.99 °C  u = 0.153
    180 min  T = 60.01 °C  u = 0.150
                     PID
   Timestamp    10800.000
   setpoint        60.000
   measurement     60.011
   error           -0.011
   output           0.150
   p               -0.001
   i                0.151
   d               -0.000

Ce qu'il faut lire :

- la résistance tourne à **pleine puissance** tant que l'écart dépasse 10 K
  (``Kp = 0,1`` : 10 K × 0,1 = 1) ;
- le ballon **dépasse** la consigne de 1,9 K, puis se stabilise à 60,0 °C en
  deux heures ;
- à l'équilibre, la commande vaut **0,150**, soit 900 W : exactement les pertes
  du ballon, 20 W/K × 45 K. C'est le **terme intégral** (``i = 0,151``) qui la
  porte ; le terme proportionnel est nul puisque l'écart est nul.

----

Le PID dans PyqtSimulator
-------------------------

L'exemple livré **3 - Hydraulique › Regulation › Regulation de debit par PID**
règle un débit d'eau : pompe → tube DN40 de 30 m → vanne de régulation (Kvs 25)
→ tube DN40 de 30 m. La consigne passe de **6 à 9 m³/h à t = 30 s** (nœud
« Échelon »).

.. figure:: ../images/scene_regulation_debit_pid.svg
   :alt: Scène PyqtSimulator de régulation de débit par PID
   :align: center
   :width: 100%

   La scène telle que l'IHM l'exporte. En bas, le circuit hydraulique ; au
   centre, le capteur de débit posé sur la vanne ; en haut, l'échelon de
   consigne et le PID. Les liaisons pointillées bleues sont des **liaisons de
   signal**.

Le câblage se fait par les **prises de signal** (liaisons pointillées) :

.. list-table::
   :header-rows: 1
   :widths: 28 22 28 22

   * - Émetteur
     - Grandeur émise
     - Récepteur
     - Grandeur reçue
   * - Capteur « Débit branche »
     - ``volume_flow_m3h``
     - PID
     - ``measurement``
   * - Échelon « Consigne débit »
     - ``y``
     - PID
     - ``setpoint``
   * - PID
     - ``output``
     - Vanne de régulation
     - ``ouverture``

Puis **Simulation temporelle** : durée 1 min, pas 1 s. La même simulation se
lance sans IHM, avec la fonction qu'appelle le bouton :

.. code-block:: python

   import json
   from pathlib import Path

   import PyqtSimulator
   from energysystemmodels import adapters      # passerelle scène IHM -> calcul

   legacy_scene_to_model = adapters.legacy_scene_to_model
   simulate_scene = adapters.nodal_network.simulate_scene

   EXEMPLES = Path(PyqtSimulator.__file__).parent / "json"
   fichier = EXEMPLES / "3 - Hydraulique" / "Regulation" / "Regulation de debit par PID.json"
   scene = json.loads(fichier.read_text(encoding="utf-8"))

   model = legacy_scene_to_model(scene).model
   sim, tr = simulate_scene(model, 60.0, 1.0, signal_links=scene["signal_links"])

   boucle = sim.pid_loops[0]
   tr_pid = boucle.trace                   # t, setpoint, measurement, output
   for k in range(0, len(tr_pid["t"]), 5):
       print(f"t = {tr_pid['t'][k]:4.0f} s  consigne {tr_pid['setpoint'][k]:.1f}  "
             f"débit {tr_pid['measurement'][k]:6.3f} m³/h  "
             f"ouverture {100 * tr_pid['output'][k]:5.1f} %")
   print(f"Débit final : {boucle.final_measurement:.3f} m³/h")

Sortie réelle :

.. code-block:: text

   t =    0 s  consigne 6.0  débit  5.148 m³/h  ouverture  56.0 %
   t =    5 s  consigne 6.0  débit  6.031 m³/h  ouverture  55.2 %
   t =   10 s  consigne 6.0  débit  5.980 m³/h  ouverture  55.8 %
   t =   15 s  consigne 6.0  débit  6.002 m³/h  ouverture  55.7 %
   t =   20 s  consigne 6.0  débit  5.999 m³/h  ouverture  55.7 %
   t =   25 s  consigne 6.0  débit  6.000 m³/h  ouverture  55.7 %
   t =   30 s  consigne 9.0  débit  6.000 m³/h  ouverture  76.7 %
   t =   35 s  consigne 9.0  débit  8.978 m³/h  ouverture  74.4 %
   t =   40 s  consigne 9.0  débit  8.968 m³/h  ouverture  75.8 %
   t =   45 s  consigne 9.0  débit  8.997 m³/h  ouverture  75.9 %
   t =   50 s  consigne 9.0  débit  9.000 m³/h  ouverture  75.9 %
   t =   55 s  consigne 9.0  débit  9.000 m³/h  ouverture  75.9 %
   t =   60 s  consigne 9.0  débit  9.000 m³/h  ouverture  75.9 %
   Débit final : 9.000 m³/h

.. figure:: ../images/sim_pid_debit.png
   :alt: Débit, consigne et ouverture de vanne en fonction du temps
   :align: center
   :width: 90%

   Les courbes de la fenêtre « Simulation temporelle », retracées depuis
   ``boucle.trace`` : consigne en pointillés, débit mesuré, ouverture de la vanne.

La vanne part de l'ouverture saisie dans son nœud (50 %, soit 5,15 m³/h) : le
PID démarre **sans à-coup** depuis cette position, rejoint 6 m³/h en une dizaine
de secondes, puis 9 m³/h après l'échelon. Pour 50 % de débit en plus, la vanne
s'ouvre de 55,7 à 75,9 % : sa caractéristique est **logarithmique** (égal
pourcentage), pas linéaire.

----

Paramètres à personnaliser
--------------------------

Les attributs du modèle et les champs du nœud « PID » qui les renseignent :

.. list-table::
   :header-rows: 1
   :widths: 18 20 14 48

   * - Modèle
     - Champ du nœud
     - Défaut (modèle / nœud)
     - Effet et réglage
   * - ``setpoint``
     - Consigne défaut (``sp``)
     - 0 / 60
     - Consigne fixe ; ignorée si un générateur est relié à ``setpoint``.
   * - ``measurement``
     - Mesure défaut (``pv``)
     - 0 / 50
     - Valeur de secours ; en simulation, c'est le capteur relié qui la fournit.
   * - ``Kp``
     - Kp
     - 0,02 / 0,015
     - Gain proportionnel : 1/Kp est l'écart (en unité de mesure) qui met la
       sortie en butée. Trop fort : oscillations.
   * - ``Ki``
     - Ki
     - 0 / 0,003
     - Gain intégral (par seconde) : annule l'écart permanent. Trop fort :
       dépassement, pompage.
   * - ``Kd``
     - Kd
     - 0 / 0
     - Gain dérivé : amortit, mais amplifie le bruit de mesure. Rarement utile
       en CVC.
   * - ``dt``
     - Pas PID (s)
     - 1 / 1
     - Période d'échantillonnage. Les gains ne valent que pour ce pas.
   * - ``reverse_action``
     - Sens d'action PID
     - ``False`` / Direct
     - Direct : ouvrir fait monter la mesure (débit, chauffage). Inverse :
       ouvrir la fait baisser (refroidissement).
   * - ``out_min`` / ``out_max``
     - Sortie min / max
     - 0 / 1
     - Bornes de la commande (ouverture minimale d'une vanne, par exemple).
   * - ``i_min`` / ``i_max``
     - Intégrale min / max
     - −2 / 2
     - Bornes de la contribution intégrale, dans l'unité de la sortie.
   * - ``bias``
     - Bias
     - 0 / 0
     - Commande de repos, ajoutée à la sortie.
   * - —
     - PID asynchrone temps réel
     - Oui
     - IHM seulement : le nœud recalcule tout seul toutes les ``dt`` secondes
       (horloge murale), hors simulation temporelle.

Variante : un régulateur sans action intégrale
----------------------------------------------

Même ballon, ``Ki = 0`` : un régulateur **proportionnel seul**.

.. code-block:: python

   # variante : proportionnel seul (Ki = 0), tout le reste identique
   pid_p = PIDController()
   pid_p.setpoint, pid_p.Kp, pid_p.Ki, pid_p.dt = 60.0, 0.1, 0.0, 60.0

   T = 15.0
   for k in range(181):
       pid_p.Timestamp = k * 60.0
       pid_p.measurement = T
       u = pid_p.calculate()
       T += 60.0 * (u * P_max - UA * (T - T_amb)) / C

   print(f"Température au bout de 3 h : {T:.2f} °C (consigne 60 °C)")
   print(f"Écart permanent : {60.0 - T:.2f} K, commande {u:.3f}")

Sortie réelle :

.. code-block:: text

   Température au bout de 3 h : 58.55 °C (consigne 60 °C)
   Écart permanent : 1.45 K, commande 0.145

Sans intégrale, il **reste 1,45 K d'écart** : pour fournir les 870 W de pertes
du ballon à 58,55 °C (``u = 0,145``), un régulateur proportionnel a besoin d'un
écart ``0,145 / Kp = 1,45 K``. Plus le ballon perd, plus l'écart grandit. C'est la raison
d'être du terme ``Ki``.

Variante : un pas de simulation plus long que le pas du PID
-----------------------------------------------------------

Dans la scène, le « Pas PID » vaut 1 s. Simuler au pas de 5 s est **refusé** :

.. code-block:: python

   # variante : pas de simulation 5 s pour un PID réglé à 1 s
   try:
       simulate_scene(model, 60.0, 5.0, signal_links=scene["signal_links"])
   except ValueError as exc:
       print(exc)

Sortie réelle :

.. code-block:: text

   PID 'PID débit' : le pas de simulation (5 s) depasse le pas du regulateur (« Pas PID » = 1 s) ; ses gains n'ont de sens qu'a ce pas. Choisir un pas de simulation <= 1 s.

Le refus est voulu : des gains réglés pour agir chaque seconde, appliqués toutes
les 10 s, font claquer la vanne entre 0 et 100 % et osciller le débit entre 1 et
11 m³/h (mesuré par les tests de la bibliothèque).

----

Pièges
------

.. warning::
   **Choisir le sens d'action.** Le nœud « PID » et le modèle Python partent en
   action **Direct** (``reverse_action = False``) : ouvrir la vanne fait monter
   la mesure (débit, chauffage). Pour un **refroidissement** ou toute boucle où
   ouvrir fait **baisser** la mesure, passez « Sens d'action PID » à
   **Inverse** ; sinon la vanne se ferme quand la mesure est trop haute.
   (Avant le 28/09/2026, le nœud partait en « Inverse » par défaut ; corrigé.)

.. warning::
   **Le pas d'intégration suit ``Timestamp``.** Quand ``Timestamp`` est
   renseigné, l'écart **réel** entre deux appels sert de pas, sans plafond :
   nombre de secondes, ``datetime`` ou ``pandas.Timestamp`` (convertis en
   secondes). Un même instant rappelé recalcule la sortie **sans intégrer** ;
   un horodatage qui **recule**, illisible, ou un mélange nombres / dates lève
   une ``ValueError`` (``reset()`` pour repartir de zéro). Sans ``Timestamp``,
   chaque appel compte ``dt``. (Avant le 28/09/2026, l'écart était plafonné à
   60 s et une date était ignorée ; corrigé.)

- En simulation temporelle, le PID ne pilote qu'une **vanne générique** (champ
  ``ouverture``) et ne lit qu'une **pression ou un débit** : le réseau nodal est
  isotherme, une mesure de température est refusée avec un message explicite.
- La consigne variable doit venir d'un **générateur** (Constante, Échelon,
  Rampe, Sinus, Créneau) : voir :doc:`signaux_operations`.
- Un PID posé mais relié à rien est ignoré ; relié à moitié (mesure sans
  sortie), il est refusé : « il faut UN lien capteur -> « measurement » et UN
  lien « output » -> vanne ».

Voir aussi
----------

- :doc:`simulation_temporelle` — le bouton, le pas de temps, l'historique ;
- :doc:`signaux_operations` — les générateurs de consigne ;
- :doc:`retards_mesure` — d'où viennent le retard et la constante de temps ;
- :doc:`../002-thermodynamic_cycles/capteur_signaux` — capteur et bus de
  signaux ;
- :doc:`../004-hydraulic/vanne_generique` — la vanne que le PID pilote.

Régler Kp et Ki, et contrôle sur un article publié
--------------------------------------------------

Pour régler un PI, donnez un petit échelon à la commande, régulateur arrêté, et relevez trois
valeurs :

* le **gain** : variation finale de la mesure divisée par celle de la commande ;
* le **retard** : temps avant que la mesure ne bouge ;
* la **constante de temps** : temps, après le retard, pour faire 63 % de la variation.

La fonction ``reglage_pi`` en déduit ``Kp`` et ``Ki`` (règle de Skogestad, 2003). Prenez un
pas de régulateur d'au plus **un dixième du retard**.

Le reste du bloc rejoue trois procédés publiés dans le même article. IAE est l'écart cumulé,
TV le mouvement total de la commande ; les deux premières colonnes sont pour un échelon de
consigne, les deux suivantes pour une perturbation.

.. code-block:: python

   import math

   def reglage_pi(gain, constante, retard):
       """Kp et Ki d'un PI (Skogestad 2003, éq. 29-30). Temps en s."""
       Kp = 0.5 * constante / (gain * retard)
       return Kp, Kp / min(constante, 8 * retard)

   def boucle(procede, Kp, Ki, dt, consigne=0.0, charge=0.0, gain=1.0):
       """Boucle fermée, retard de 1 s : écart cumulé, mouvement de la commande, mesures."""
       pid = PIDController()
       pid.Kp, pid.Ki, pid.dt, pid.setpoint = Kp, Ki, dt, consigne
       pid.out_min, pid.out_max, pid.i_min, pid.i_max = -1e6, 1e6, -1e6, 1e6    # sans butée
       file, y, avant, iae, tv, mesures = [0.0] * round(1 / dt), 0.0, 0.0, 0.0, 0.0, []
       for _ in range(round(100 / dt)):
           pid.measurement = y
           u = pid.calculate()
           iae, tv, avant = iae + abs(consigne - y) * dt, tv + abs(u - avant), u
           file.append(gain * (u + charge))
           e = file.pop(0)                                      # commande reçue 1 s plus tard
           if procede == "retard pur":
               y = e
           elif procede == "intégrateur":
               y += e * dt
           else:                                                # premier ordre, constante 4 s
               y = e + (y - e) * math.exp(-dt / 4)
           mesures.append(y)
       return iae, tv, mesures

   # tableau 3 : réglage, puis IAE et TV publiés (consigne, charge)
   CAS = {"retard pur": ((0.0, 0.5), (2.17, 1.08, 2.17, 1.08)),
          "intégrateur": ((0.5, 0.5 / 8), (3.92, 1.22, 16.0, 1.55)),
          "premier ordre": (reglage_pi(1.0, 4.0, 1.0), (2.17, 4.11, 2.0, 1.08))}
   for nom, (gains, publie) in CAS.items():
       calcul = (*boucle(nom, *gains, 0.02, consigne=1.0)[:2], *boucle(nom, *gains, 0.02, charge=1.0)[:2])
       print(f"{nom:13s} publié " + " ".join(f"{x:5.2f}" for x in publie)
             + "   modèle " + " ".join(f"{x:5.2f}" for x in calcul))

   # effet du pas du régulateur, premier ordre
   for dt in (0.02, 0.1, 0.5, 1.0):
       y = boucle("premier ordre", *CAS["premier ordre"][0], dt, consigne=1.0)[2]
       print(f"pas = retard x {dt:4.2f} : dépassement {100 * (max(y) - 1):4.1f} %")

   # le gain du procédé augmente sans que le PI soit réglé de nouveau (marge publiée : 3,14)
   for gain in (1.0, 2.0, 3.0, 3.3):
       y = boucle("premier ordre", *CAS["premier ordre"][0], 0.02, consigne=1.0, gain=gain)[2]
       fin = max(abs(v - 1) for v in y[-500:])
       print(f"gain x {gain} : dépassement {100 * (max(y[:1000]) - 1):4.0f} %, "
             f"{'stable' if fin < 0.5 else 'INSTABLE'}")

Sortie réelle :

.. code-block:: text

   retard pur    publié  2.17  1.08  2.17  1.08   modèle  2.18  1.09  2.18  1.09
   intégrateur   publié  3.92  1.22 16.00  1.55   modèle  3.94  1.22 16.00  1.56
   premier ordre publié  2.17  4.11  2.00  1.08   modèle  2.18  4.15  2.00  1.09
   pas = retard x 0.02 : dépassement  4.4 %
   pas = retard x 0.10 : dépassement  5.8 %
   pas = retard x 0.50 : dépassement 14.9 %
   pas = retard x 1.00 : dépassement 32.1 %
   gain x 1.0 : dépassement    4 %, stable
   gain x 2.0 : dépassement   51 %, stable
   gain x 3.0 : dépassement  102 %, stable
   gain x 3.3 : dépassement  233 %, INSTABLE

.. admonition:: Validation : Skogestad 2003, tableau 3 p. 298
   :class: validation

   **Source** : S. Skogestad, « Simple analytic rules for model reduction and PID controller
   tuning », *Journal of Process Control* 13 (2003) 291-309, tableau 3 p. 298 (cas 1, 2 et 5),
   tableau 2 et éq. 29-30 p. 297, relus.
   **Montage** : section ci-dessus (code exécuté), retard de 1 s, pas de 0,02 s, sans butée.

   .. list-table::
      :header-rows: 1
      :widths: 46 18 18 18

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - Intégrateur, IAE, consigne
        - 3,92
        - 3,94
        - +0,5 %
      * - Intégrateur, TV, consigne
        - 1,22
        - 1,22
        - +0,0 %
      * - Intégrateur, IAE, perturbation
        - 16,00
        - 16,00
        - +0,0 %
      * - Intégrateur, TV, perturbation
        - 1,55
        - 1,56
        - +0,6 %
      * - Premier ordre, IAE, consigne
        - 2,17
        - 2,18
        - +0,5 %
      * - Premier ordre, TV, consigne
        - 4,11
        - 4,15
        - +1,0 %
      * - Premier ordre, IAE, perturbation
        - 2,00
        - 2,00
        - +0,0 %
      * - Premier ordre, TV, perturbation
        - 1,08
        - 1,09
        - +0,9 %

   **Ce que disent les chiffres.** Les douze valeurs sont retrouvées à 1,0 % près.
   L'article suppose un régulateur continu ; le faible écart vient du pas de 0,02 s. Quand le
   pas atteint la moitié du retard, le dépassement triple.

   **Conclusion.** Actions proportionnelle et intégrale validées. L'action dérivée, les butées
   et l'anti-emballement ne sont pas comparés à une référence publiée, ni la scène de
   régulation de débit.

.. _pid_adaptatif:

Le PID adaptatif — ``AdaptivePIDController``
--------------------------------------------

**Module documenté :** ``ThermodynamicCycles.Signals.AdaptivePIDController``.

**Pourquoi un PID adaptatif.** Les réglages d'un PID supposent un **gain de procédé
constant**. Or beaucoup de procédés industriels ne le sont pas — ASHRAE
Fundamentals 2021 le dit explicitement (ch. 7 p. 7.2) : *« many control components
are nonlinear and have gains that depend on the operating conditions »*, et donne
le cas type p. 7.3 — une vanne trois voies de départ chauffage dont le primaire
passe de 40 à 70 °C voit son gain multiplié par :math:`(70 - T_{retour})/(40 -
T_{retour})`. **Un PI réglé une fois devient trop nerveux, puis oscille.**

**La loi de recalage**, et d'où elle vient. Les réglages en boucle ouverte
d'ASHRAE (méthode « first-order-plus-dead-time », p. 7.20, éq. 10 à 16) donnent
une bande proportionnelle **proportionnelle au gain** (PI :
:math:`PB = 0,9\,K/(T_c/T_D)`, éq. 12) et des temps intégral et dérivé qui **n'en
dépendent pas** (:math:`T_i = 3,33\,T_D`, éq. 13 ; :math:`T_d = 0,5\,T_D`, éq. 16).
Comme le gain proportionnel est l'inverse de la bande (p. 7.3), un réglage
:math:`(K_{p0}, K_{i0}, K_{d0})` valide pour un gain :math:`K_0` se transpose à un
gain :math:`K` par :

.. math::

   K_p = K_{p0}\,\frac{K_0}{K}, \qquad
   K_i = K_{i0}\,\frac{K_0}{K}, \qquad
   K_d = K_{d0}\,\frac{K_0}{K}

Les rapports :math:`T_i = K_p/K_i` et :math:`T_d = K_d/K_p` sont **inchangés**, et
le **gain de boucle** :math:`K_p K` reste celui du réglage d'origine. Le terme
intégral est conservé au changement de gain : la sortie ne saute pas.

**D'où vient le gain du procédé.** Trois modes :

* ``adaptation = 'signal'`` — le gain est **reçu** par un lien de signal, d'un
  équipement qui le calcule à partir de sa physique (par exemple
  ``Valve3Way.gain_T_per_opening``) ; c'est l'ordonnancement de gains par modèle ;
* ``adaptation = 'online'`` (valeur par défaut) — le gain est **estimé** pendant la marche, à
  partir des commandes et des mesures ; il faut donner ``K0``, ``time_constant_s`` et
  ``dead_time_s`` ;
* ``adaptation = 'off'`` — le comportement est **exactement** celui d'un PID à
  gains fixes (la classe hérite de ``PIDController``).

Exemple : le réglage suit le gain
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Un PI réglé à :math:`K_{p0} = 1,0` et :math:`K_{i0} = 0,5` pour un gain de
procédé :math:`K_0 = 1` ; on fait varier le gain réel :

.. code-block:: python

   from ThermodynamicCycles.Signals import AdaptivePIDController as A

   for K in (0.5, 1.0, 2.0, 4.0):
       c = A.Object()
       c.adaptation = "signal"
       c.Kp0, c.Ki0, c.Kd0, c.K0 = 1.0, 0.5, 0.0, 1.0
       c.setpoint, c.measurement = 20.0, 18.0
       c.dt = 60.0
       c.process_gain = K
       c.calculate()
       print(f"gain {K:4} : Kp = {c.Kp:6.4f}  Ki = {c.Ki:6.4f}  "
             f"ratio = {c.gain_ratio:6.4f}")

Sortie réelle :

.. code-block:: text

   gain  0.5 : Kp = 2.0000  Ki = 1.0000  ratio = 2.0000
   gain  1.0 : Kp = 1.0000  Ki = 0.5000  ratio = 1.0000
   gain  2.0 : Kp = 0.5000  Ki = 0.2500  ratio = 0.5000
   gain  4.0 : Kp = 0.2500  Ki = 0.1250  ratio = 0.2500

**Ce que ça apprend.** Le gain de procédé **divisé par deux** double les gains du
régulateur ; **multiplié par quatre** les divise par quatre. Et le produit
:math:`K_p \times K` vaut **toujours 1,0** — c'est le gain de boucle du réglage
d'origine, préservé. C'est exactement ce qu'on veut : le régulateur réagit
**toujours pareil**, quel que soit le point de fonctionnement du procédé.

**Le piège que ce modèle évite.** Sans adaptation, un PI réglé pour un gain de 1 a un gain de
boucle quatre fois trop fort quand le gain passe à 4, et deux fois trop faible à 0,5. Avec la
règle de réglage ci-dessus, la boucle devient instable dès que le gain est multiplié par
3,14 (contrôle précédent).

.. _pid_adaptatif_boucle:

En boucle fermée : un départ chauffage dont le primaire change
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Une vanne mélange le primaire et un retour à 25 °C. L'eau met 50 s à atteindre la sonde, qui a une constante de temps de
30 s. Le PI est réglé avec un primaire à 40 °C. Au bout d'une heure, le primaire passe à 80 °C : le gain de la vanne passe de
15 à 55 K, soit 3,7 fois plus.

.. code-block:: python

   import math
   import random
   from ThermodynamicCycles.Signals.AdaptivePIDController import Object as PIDAdaptatif

   RETOUR, RETARD, SONDE, PAS = 25.0, 50.0, 30.0, 5.0        # °C, s de trajet dans le tuyau, s de sonde, s

   def depart(bruit=0.0, **reglages):
       """Départ chauffage, 2 h : le primaire passe de 40 à 80 °C au bout de 1 h. bruit : écart-type de la sonde (K)."""
       pid = PIDAdaptatif()
       pid.K0 = 40.0 - RETOUR                                # gain au réglage : 15 K de la vanne fermée à ouverte
       pid.Kp0 = 0.5 * SONDE / (pid.K0 * RETARD)             # règle de Skogestad, voir plus haut
       pid.Ki0 = pid.Kp0 / SONDE
       pid.time_constant_s, pid.dead_time_s, pid.dt = SONDE, RETARD, PAS
       for nom, valeur in reglages.items():
           setattr(pid, nom, valeur)
       tuyau, mesure, ecart, course, avant = [RETOUR] * round(RETARD / PAS), RETOUR, 0.0, 0.0, 0.0
       alea = random.Random(1)
       for k in range(round(7200 / PAS)):
           t = k * PAS
           primaire = 40.0 if t < 3600 else 80.0
           pid.Timestamp, pid.measurement = t, mesure + alea.gauss(0.0, bruit)
           pid.setpoint = 30.0 if int(t // 600) % 2 == 0 else 35.0     # consigne changée toutes les 10 min
           if pid.adaptation == "signal":
               pid.process_gain = primaire - RETOUR
           ouverture = pid.calculate()
           tuyau.append(RETOUR + ouverture * (primaire - RETOUR))
           arrivee = tuyau.pop(0)
           mesure = arrivee + (mesure - arrivee) * math.exp(-PAS / SONDE)
           if t >= 4800:                                     # bilan de 1 h 20 à 2 h
               ecart += abs(pid.setpoint - mesure) / (2400 / PAS)
               course += abs(ouverture - avant)
           avant = ouverture
       gain = "-" if pid.process_gain is None else f"{pid.process_gain:.1f}"
       return f"écart moyen {ecart:5.2f} K   course de vanne {course:5.1f}   gain vu {gain:>5}"

   CAS = {
       "gains fixes ('off')":            dict(adaptation="off"),
       "gain reçu ('signal')":           dict(adaptation="signal"),
       "gain estimé ('online')":         dict(),
       "  seuil 2 K":                    dict(change_threshold=2.0),
       "  mémoire 1 200 s":              dict(memory_s=1200.0),
       "  ratio_max = 2":                dict(ratio_max=2.0),
       "  retard saisi 25 s":            dict(dead_time_s=25.0),
       "  retard saisi 100 s":           dict(dead_time_s=100.0),
       "  sonde à ±0,2 K":               dict(bruit=0.2),
       "  sonde à ±0,2 K, seuil 2 K":    dict(bruit=0.2, change_threshold=2.0),
       "  sonde à ±0,2 K, seuil 5 K":    dict(bruit=0.2, change_threshold=5.0),
   }
   print("gain réel après le changement : 55 K")
   for nom, reglages in CAS.items():
       print(f"{nom:28}", depart(**reglages))
   try:
       PIDAdaptatif().calculate()
   except ValueError as erreur:
       print("sans constante de temps, refusé :", erreur)

Sortie réelle (« course de vanne » : 1 = un trajet complet) :

.. code-block:: text

   gain réel après le changement : 55 K
   gains fixes ('off')          écart moyen  4.17 K   course de vanne   8.9   gain vu     -
   gain reçu ('signal')         écart moyen  0.86 K   course de vanne   0.4   gain vu  55.0
   gain estimé ('online')       écart moyen  0.99 K   course de vanne   0.8   gain vu  54.1
     seuil 2 K                  écart moyen  0.86 K   course de vanne   0.4   gain vu  55.1
     mémoire 1 200 s            écart moyen  1.91 K   course de vanne   3.3   gain vu  24.2
     ratio_max = 2              écart moyen  1.19 K   course de vanne   1.3   gain vu  54.3
     retard saisi 25 s          écart moyen  0.99 K   course de vanne   0.8   gain vu  55.7
     retard saisi 100 s         écart moyen  5.48 K   course de vanne  12.7   gain vu  -5.5
     sonde à ±0,2 K             écart moyen  0.99 K   course de vanne   1.4   gain vu  54.5
     sonde à ±0,2 K, seuil 2 K  écart moyen  1.54 K   course de vanne   0.9   gain vu 122.1
     sonde à ±0,2 K, seuil 5 K  écart moyen  0.89 K   course de vanne   1.0   gain vu  58.5
   sans constante de temps, refusé : PID adaptatif en ligne : la constante de temps du procédé (time_constant_s) est obligatoire et > 0.

* **À gains fixes, la boucle oscille** : 4,2 K d'écart moyen, et une vanne qui parcourt neuf fois sa course en 40 min.
* **Si le gain se calcule, transmettez-le** (``'signal'``) : c'est le plus sûr. La vanne trois voies le publie dans
  ``gain_T_per_opening``.
* **Sinon, l'estimation suffit** : 54,1 K estimés pour 55 réels, et un écart presque aussi faible.

Ce qu'on personnalise
^^^^^^^^^^^^^^^^^^^^^

.. list-table::
   :header-rows: 1
   :widths: 26 20 54

   * - Réglage
     - Défaut
     - Comment le choisir
   * - ``K0``
     - obligatoire
     - Gain du procédé le jour du réglage : variation de la mesure pour une commande de 0 à 1
   * - ``time_constant_s``
     - obligatoire (``'online'``)
     - Mesurée sur un échelon de commande, comme pour le PI
   * - ``dead_time_s``
     - 0
     - Retard mesuré sur le même échelon. **Ne le surestimez pas**
   * - ``memory_s``
     - 5 × (constante + retard)
     - Durée de mesures prise en compte. Plus longue, elle filtre mieux mais suit moins vite
   * - ``change_threshold``
     - vide (inactif)
     - Écart de prévision (K) qui fait oublier les anciennes mesures. Bien au-dessus du bruit de la sonde : sur ce cas, 5 K convient pour un écart-type de 0,2 K, 2 K non
   * - ``change_discount``
     - 0,05
     - Part des anciennes mesures gardée à ce moment
   * - ``du_min``
     - 0,005
     - Mouvement de commande sous lequel l'estimation est gelée
   * - ``ratio_min``, ``ratio_max``
     - 0,1 et 10
     - Bornes du gain estimé, en multiples de ``K0``

Pièges
^^^^^^

* **Un retard saisi trop long est pire que pas d'adaptation.** À 100 s au lieu de 50, le gain estimé devient négatif. Le
  régulateur garde alors le réglage d'origine et la boucle oscille. À 25 s, l'effet est négligeable : dans le doute, saisissez
  un retard court.
* **Un seuil trop bas prend le bruit pour un changement.** Avec une sonde à ±0,2 K et un seuil de 2 K, le gain estimé monte à
  122 K et la régulation devient molle. Sans seuil, le même bruit ne gêne pas.
* **Une borne trop serrée bride l'adaptation** : avec ``ratio_max = 2``, le gain n'est corrigé qu'à moitié.
* **Rien ne bouge, rien ne s'apprend.** À consigne et charge constantes, l'estimation reste gelée. Lisez
  ``adaptation_status`` : il dit si le réglage est adapté, borné ou resté à la référence.

.. admonition:: Ce qui est contrôlé, et ce qui ne l'est pas
   :class: note

   Le gain estimé est comparé au gain exact du procédé simulé : 54,1 K pour 55, et 55,1 K avec un seuil de 2 K. Aucun essai
   réel ni exemple publié n'est rejoué. Le procédé simulé est linéaire à chaque régime : une vanne à égal pourcentage
   donnerait un gain moyen sur la plage parcourue.
