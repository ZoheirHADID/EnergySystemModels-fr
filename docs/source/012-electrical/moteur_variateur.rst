Moteur asynchrone et variateur de vitesse
=========================================

À quoi ça sert
--------------

Trois classes du paquet ``Electrical`` calculent ce qu'un moteur asynchrone
triphasé prélève au réseau. Choisissez selon les données dont vous disposez :

.. list-table::
   :header-rows: 1
   :widths: 38 30 32

   * - Vous avez
     - Classe
     - Vous obtenez
   * - la plaque et la puissance absorbée à vide
     - ``MotorPartLoad``
     - rendement, pertes, courant et cos φ à charge partielle
   * - les résistances et réactances du moteur
     - ``InductionMotorEquivalentCircuit``
     - vitesse, couple, courant et détail des pertes
   * - la plaque, plus un variateur de fréquence
     - ``MotorWithDrive``
     - rendement global et puissance prise au réseau

La fonction ``vsd_efficiency_emadi`` donne le rendement type d'un variateur
quand celui du constructeur manque.

Exemple : un moteur de 37 kW à charge partielle
-----------------------------------------------

Moteur de 50 hp (37,3 kW), rendement 91,5 %, 1,0 kW absorbé à vide. Le cos φ
nominal, le réactif à vide et la tension sont facultatifs : ils ajoutent le
courant et le cos φ au résultat.

.. code-block:: python

   from Electrical.InductionMotor import MotorPartLoad

   m = MotorPartLoad()
   m.P_nominal_kW, m.eta_nominal, m.P_vide_kW = 37.3, 0.915, 1.0
   m.cos_phi_nominal, m.Q_vide_kvar, m.U_V = 0.862, 13.7, 230.0

   print("charge  absorbée  pertes  rendement  cos phi  courant")
   for charge in (1.0, 0.75, 0.50, 0.25):
       m.P_arbre_kW = charge * 37.3
       m.calculate()
       print(f"{m.charge:5.0%}  {m.P_absorbee_kW:5.2f} kW  {m.pertes_kW:4.2f} kW"
             f"  {m.eta:8.1%}  {m.cos_phi:7.3f}  {m.I_A:5.1f} A")

Sortie réelle :

.. code-block:: text

   charge  absorbée  pertes  rendement  cos phi  courant
    100%  40.77 kW  3.47 kW     91.5%    0.862  118.7 A
     75%  30.36 kW  2.39 kW     92.1%    0.842   90.5 A
     50%  20.27 kW  1.62 kW     92.0%    0.780   65.2 A
     25%  10.48 kW  1.15 kW     89.0%    0.590   44.6 A

Le rendement reste presque plat jusqu'à mi-charge, mais le cos φ chute : à un
quart de charge, le moteur prend encore 38 % de son courant nominal. Pour compenser ce
réactif, voir ``MotorPFCompensation`` dans :doc:`index`.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 32 68

   * - Paramètre
     - Ce qu'il faut saisir
   * - ``P_nominal_kW``, ``eta_nominal``
     - puissance à l'arbre et rendement de la plaque (0 à 1).
   * - ``P_vide_kW``
     - puissance absorbée à vide, à tension nominale. **Obligatoire** : essai ou
       fiche du constructeur. Elle n'est jamais estimée.
   * - ``P_arbre_kW``
     - puissance mécanique demandée par la machine entraînée.
   * - ``cos_phi_nominal``, ``Q_vide_kvar``, ``U_V``
     - à donner ensemble ou pas du tout. Refusés par ``MotorWithDrive``.
   * - ``charge_max``
     - charge maximale admise, 1,0 par défaut. La loi n'est vérifiée que jusqu'à
       la charge nominale.
   * - ``rapport_vitesse``
     - ``MotorWithDrive`` : vitesse / vitesse nominale, 1,0 par défaut et au
       plus.
   * - ``P_vide_vitesse_kW``
     - ``MotorWithDrive`` : puissance à vide **à la vitesse réduite**.
       Obligatoire dès que ``rapport_vitesse`` < 1.
   * - ``eta_variateur``
     - ``MotorWithDrive`` : rendement du constructeur. Vide, il est lu sur une
       courbe type (Emadi 2005, figure 7.49).
   * - ``U_V``, ``f_Hz``, ``paires_poles``, ``couplage``
     - circuit équivalent : tension entre phases, fréquence, paires de pôles,
       ``'triangle'`` (défaut) ou ``'etoile'``.
   * - ``R1``, ``X1``, ``R2``, ``X2``, ``Xm``, ``Rc``
     - circuit équivalent : impédances **par phase** en ohms, rotor ramené au
       stator, réactances à la fréquence ``f_Hz``.
   * - ``P_mecaniques_kW``
     - circuit équivalent : pertes par frottement et ventilation.
   * - ``glissement`` ou ``P_arbre_kW``
     - circuit équivalent : l'un **ou** l'autre.

Variante : ajouter un variateur
-------------------------------

Pompe de 125 hp (93,25 kW) d'abord à pleine vitesse, puis à 80 % de la vitesse
avec 40 kW à l'arbre. La valeur de 1,5 kW à vide et le rendement de 96 % sont
des valeurs d'exemple : remplacez-les par celles de votre matériel.

.. code-block:: python

   from Electrical.VariableSpeedDrive import MotorWithDrive, vsd_efficiency_emadi

   # variante : le même calcul avec un variateur
   d = MotorWithDrive()
   d.P_nominal_kW, d.eta_nominal, d.P_vide_kW = 93.25, 0.925, 2.0

   # Pleine vitesse : rendement du variateur lu sur la courbe type
   d.P_arbre_kW = 93.25
   d.calculate()
   print(f"pleine vitesse : moteur {d.eta:.1%}, variateur {d.eta_vsd:.1%}, "
         f"réseau {d.P_absorbee_kW:.1f} kW")

   # 80 % de la vitesse, sans la puissance à vide correspondante : refusé
   d.rapport_vitesse, d.P_arbre_kW = 0.8, 40.0
   try:
       d.calculate()
   except ValueError as e:
       print("refusé :", e)

   # Avec les données du matériel à cette vitesse
   d.P_vide_vitesse_kW, d.eta_variateur = 1.5, 0.96
   d.calculate()
   print(f"80 % de vitesse : couple {d.charge:.1%}, global {d.eta_global:.1%}, "
         f"réseau {d.P_absorbee_kW:.1f} kW "
         f"(pertes moteur {d.pertes_kW:.2f}, variateur {d.pertes_variateur_kW:.2f})")

   print(f"variateur type à mi-charge, 30 Hz : {vsd_efficiency_emadi(0.5, 30):.1%}")

Sortie réelle :

.. code-block:: text

   pleine vitesse : moteur 92.5%, variateur 97.3%, réseau 103.6 kW
   refusé : P_vide_vitesse_kW est requis à vitesse réduite : les pertes à vide y diffèrent de P_vide_kW et aucune loi publiée n'est détenue
   80 % de vitesse : couple 53.6%, global 89.1%, réseau 44.9 kW (pertes moteur 3.10, variateur 1.80)
   variateur type à mi-charge, 30 Hz : 94.6%

À pleine vitesse, le variateur ajoute ses pertes sans rien économiser. Le gain
vient de la baisse de puissance à l'arbre, à calculer avec la pompe ou le
ventilateur (:doc:`pompe <../002-thermodynamic_cycles/pompe>`). Pour l'énergie d'une année à
plusieurs débits, utilisez ``VariableFlowProfile`` : :doc:`debit_variable`.

Variante : partir du circuit équivalent
---------------------------------------

.. code-block:: python

   from Electrical.InductionMotor import InductionMotorEquivalentCircuit

   c = InductionMotorEquivalentCircuit()
   c.U_V, c.f_Hz, c.paires_poles, c.couplage = 440.0, 60.0, 2, "triangle"
   c.R1, c.X1, c.R2, c.X2, c.Xm, c.Rc = 0.2, 1.0, 0.3, 1.0, 40.0, 250.0
   c.P_mecaniques_kW = 2.5

   c.glissement = 0.04
   c.calculate()
   print(f"{c.N_tr_min:.0f} tr/min, {c.couple_Nm:.0f} N.m, {c.I_ligne_A:.1f} A en ligne")
   print(f"utile {c.P_utile_kW:.2f} kW, absorbée {c.P_absorbee_kW:.2f} kW, rendement {c.eta:.1%}")
   print(f"pertes : stator {c.pertes_stator_kW:.2f}, rotor {c.pertes_rotor_kW:.2f}, "
         f"fer {c.pertes_fer_kW:.2f}, mécaniques {c.P_mecaniques_kW:.2f} kW")

   # Même moteur, puissance demandée au lieu du glissement
   c.glissement, c.P_arbre_kW = None, 30.0
   c.calculate()
   print(f"30 kW à l'arbre : glissement {c.s:.2%}, rendement {c.eta:.1%}")

   c.P_arbre_kW = 1000.0
   try:
       c.calculate()
   except ValueError as e:
       print("refusé :", e)

Sortie réelle :

.. code-block:: text

   1728 tr/min, 348 N.m, 100.2 A en ligne
   utile 60.48 kW, absorbée 69.61 kW, rendement 86.9%
   pertes : stator 2.01, rotor 2.62, fer 2.00, mécaniques 2.50 kW
   30 kW à l'arbre : glissement 1.87%, rendement 83.8%
   refusé : P_arbre_kW = 1000 kW dépasse la puissance maximale du moteur (106.6 kW)

Pièges
------

- **Puissance à vide.** ``P_vide_kW`` est la puissance active absorbée, moteur
  désaccouplé. Une valeur supérieure aux pertes nominales est refusée.
- **Charge en puissance, pas en courant.** À vide, le moteur de l'exemple prend
  déjà 29 % de son courant nominal : un courant mesuré ne donne pas
  directement la charge.
- **Vitesse réduite.** Ne reprenez pas la puissance à vide nominale : les pertes
  à vide changent avec la vitesse. La bibliothèque la réclame au lieu de
  l'estimer.
- **Charge du variateur = couple réduit.** ``charge`` vaut (P / P nominale)
  divisé par le rapport de vitesse, pas le rapport des puissances.
- **Courbe type du variateur.** Elle est lue sur un graphique d'appareil des
  années 2000, pour un réseau 60 Hz, de 25 à 100 % de charge et de 15 à 60 Hz.
  ``MotorWithDrive`` y entre avec 60 × rapport de vitesse, même pour un réseau
  50 Hz : c'est une hypothèse. Préférez la valeur du constructeur.
- **Harmoniques non comptées.** Le rendement avec variateur est légèrement
  optimiste.
- **Survitesse refusée** : ``rapport_vitesse`` ne dépasse pas 1.

Validation
----------

Test ``test/Reference/test_moteur_variateur_emadi_hughes.py`` de la bibliothèque.
Sources : Emadi, *Energy-Efficient Electric Motors*, 3e éd. (2005), et Hughes et
Drury, *Electric Motors and Drives*, 4e éd. (2013).

.. list-table::
   :header-rows: 1
   :widths: 46 20 20 14

   * - Grandeur
     - Calculé
     - Publié
     - Écart
   * - Emadi, tab. 4.3 p. 104 : rendement à 3/4 de charge
     - 92,14 %
     - 92,2 %
     - −0,1 point
   * - Rendement à 1/2 charge
     - 92,02 %
     - 92,0 %
     - < 0,1 point
   * - Rendement à 1/4 de charge
     - 88,99 %
     - 88,7 %
     - +0,3 point
   * - Courant à 3/4, 1/2 et 1/4 de charge
     - 90,5 / 65,2 / 44,6 A
     - 89,4 / 64,8 / 44,1 A
     - ≤ +1,3 %
   * - Réactif à 3/4 de charge
     - 19,5 kvar
     - 18,6 kvar
     - **+4,7 %**
   * - Emadi, tab. 7.4 p. 265 : pompe de 125 hp avec variateur, plein débit
     - 103,6 kW
     - 103,96 kW
     - −0,3 %
   * - Hughes, ex. A2.6 p. 401-404 : courant de phase
     - 57,8 A
     - 57,82 A
     - ≤ 0,2 %
   * - Puissance utile
     - 60,48 kW
     - 60,46 kW
     - < 0,1 %
   * - Rendement
     - 86,9 %
     - 86,9 %
     - —

La pleine charge et la marche à vide d'Emadi sont des données d'entrée ; seules
les charges intermédiaires sont prédites. L'écart sur le réactif est déclaré
dans la classe.

**Ce qui n'est pas validé :**

- **le variateur à débit réduit** (75 et 50 %) : le livre ne publie ni la vitesse
  ni les pertes à vide correspondantes. Le point à 80 % de vitesse ci-dessus
  illustre le calcul, il ne le valide pas ;
- **les classes de rendement IE** : ces classes ne les emploient pas. Saisissez le
  rendement de la plaque. S'il manque, :doc:`rendement_moteur_ue` donne les minimaux
  IE2 et IE3 d'un règlement européen de 2009, remplacé depuis ; IE4 n'y est pas.

Dans PyqtSimulator
------------------

Trois nœuds reprennent ces classes : « Moteur à charge partielle », « Moteur (circuit
équivalent) » et « Moteur avec variateur ».

Voir aussi
----------

- :doc:`charge_moteur_mesuree` — estimer la charge d'un moteur en service (vitesse ou courant) ;
- :doc:`rendement_moteur_ue` — rendement minimal IE2 ou IE3 d'un moteur neuf (Union européenne) ;
- :doc:`debit_variable` — énergie annuelle et gain d'un variateur, selon le profil de débit ;
- :doc:`index` — compensation du réactif d'un moteur et pertes de transformateur ;
- :doc:`../002-thermodynamic_cycles/pompe` — puissance à l'arbre d'une pompe ;
- :doc:`../005-aeraulic/index` — ventilateurs et réseaux d'air ;
- :doc:`../010-achat-energie/index` — facturation de l'énergie réactive.
