.. _volume_batiment:

Volume de bâtiment — bilan thermique dynamique d'une zone
=========================================================

La classe ``VolumeBatiment`` **n'existe plus**. Le bilan de zone qu'elle
calculait — besoin de chauffage, renouvellement d'air, inertie, soufflage de
CTA — est désormais assuré par :doc:`buildingrc`, dans le module
``Building.BuildingRC``.

.. admonition:: Où aller selon la question
   :class: tip

   * **Le code** : :doc:`buildingrc` — ``BuildingRC``, ``ParoiMassive``, ``Sol``.
   * **Les équations** : elles sont sur cette page et restent justes ; elle
     décrit ce que ``VolumeBatiment`` calculait et que ``BuildingRC`` calcule
     maintenant.
   * **Le nœud PyqtSimulator** *Volume de bâtiment* (op 995) : il existe
     toujours, avec ses **ports d'air** neuf et extrait — voir
     :ref:`volume_batiment_noeud` ci-dessous.

   Ce qui a changé en 2026-11-29 : ``BuildingRC`` (inertie, thermostat) et
   ``VolumeBatiment`` (renouvellement, apports, besoin) ont été **fusionnés**
   en un seul moteur. Les anciens chemins ``Building.volume``,
   ``ThermodynamicCycles.Building.volume`` et ``Building.zone`` sont
   **supprimés** — seuls ``Building.BuildingRC`` et l'alias
   ``AHU.Building.BuildingRC`` subsistent.

Le bilan
--------

Sur l'air de la zone, en capacité globale (nœud parfaitement mélangé) :

.. math::

   C\,\frac{dT}{dt} = Q_{\text{chauffage}} + Q_{\text{soufflage}} + Q_{\text{apports}}
                      - Q_{\text{enveloppe}} - Q_{\text{renouvellement}}

avec :math:`C = \rho\,c_p\,V` la capacité thermique de l'air du volume. Les deux
termes de pertes ne dépendent pas du même écart de température, et c'est ce qui
justifie de les séparer :

* l'**enveloppe** échange selon :math:`UA\,(T - T_{ext})` ;
* le **renouvellement d'air** échange selon :math:`\dot m\,c_p\,(T - T_{ext})`,
  avec la masse volumique de l'air **extérieur** (c'est cet air-là qui entre).

Les deux sont calculés par les éléments du :doc:`../001-heat_transfer/reseau_thermique` — une
``Resistance`` de ``1/UA`` pour l'enveloppe, un ``Convection`` de conductance
réseau thermique, si on les branche ; le volume ne le traite pas lui-même.


Premier calcul : le besoin d'un bureau
--------------------------------------

Un bureau de 300 m³, enveloppe de 45 W/K, 0,5 volume par heure de
renouvellement, 500 W d'apports internes, par −5 °C dehors et 20 °C de consigne.

.. code-block:: python

   from Building.BuildingRC import BuildingRC

   v = BuildingRC(volume_m3=300.0,          # m3
                  t_ext_C=-5.0,             # °C dehors
                  ua_enveloppe_W_K=45.0,    # W/K
                  debit_renouv_m3h=150.0,   # 0,5 vol/h
                  t_consigne_C=20.0,        # °C
                  apports_internes_W=500.0)

   v.initialiser()                 # la zone part a sa consigne
   besoin = v.besoin_chauffage()   # W — remplit aussi pertes_enveloppe_W etc.

   print(f"Capacite       : {v.capacite_J_K / 1e3:.0f} kJ/K")
   print(f"Enveloppe      : {v.pertes_enveloppe_W:.1f} W")
   print(f"Renouvellement : {v.pertes_renouv_W:.1f} W")
   print(f"Besoin         : {besoin:.1f} W")

Sortie réelle :

.. code-block:: text

   Capacite       : 363 kJ/K
   Enveloppe      : 1125.0 W
   Renouvellement : 1379.0 W
   Besoin         : 2004.0 W

.. important::

   L'ordre des deux lignes compte : ``initialiser()`` ne fait que fixer l'état
   de départ ; ce sont ``besoin_chauffage()``, ``pertes()`` et ``pas_de_temps()``
   qui **remplissent les attributs de résultat**. Appelé avant
   ``besoin_chauffage()``, ``pertes_enveloppe_W`` vaut encore ``0.0``.


Lecture : sur ce bureau, **le renouvellement d'air coûte plus cher que
l'enveloppe** (1 379 W contre 1 125 W). Isoler les murs ne traite donc que la
moitié du problème — c'est le fait qui décide de la priorité d'un plan d'action,
et il ne se voit pas sans ce calcul.

:math:`\dot m\,c_p` pour le renouvellement. Remplacer l'enveloppe simple par une
paroi détaillée (``Convection`` + ``ConductionLayer`` + ``Convection``) ne
demande aucune modification du volume : il suffit de lui passer la chaîne
d'éléments.



Le lien avec la CTA
-------------------

Une CTA souffle dans la zone un débit d'air neuf. **Cet air neuf est le même
que le renouvellement** : souffler à 18 °C *remplace* l'entrée d'air à −5 °C, il
ne s'y ajoute pas. Le modèle traite la part qui passe par la CTA à la
température de soufflage, et le reste à la température extérieure.

.. code-block:: python

   # la CTA souffle 150 m3/h (tout le renouvellement) a 18 °C
   besoin_cta = v.besoin_chauffage(t_soufflage_C=18.0,
                                   debit_soufflage_m3h=150.0)
   print(f"Avec CTA       : {besoin_cta:.1f} W")

.. code-block:: text

   Avec CTA       : 726.6 W

Le besoin passe de **2 004 W à 727 W** : la CTA apporte 1 277 W, et ce qu'il
reste à fournir par le réseau de chauffage est l'enveloppe moins les apports.

Si la CTA souffle **à la consigne**, la part « air neuf » disparaît entièrement
du bilan :

.. code-block:: python

   besoin_zero = v.besoin_chauffage(t_soufflage_C=20.0,
                                    debit_soufflage_m3h=150.0)

.. code-block:: text

   Besoin         : 625.0 W   (1125 W d'enveloppe - 500 W d'apports)

Un débit de soufflage **supérieur** au renouvellement est accepté, mais signalé :
le complément est du recyclage, qui n'entre pas dans le bilan d'air neuf.

.. note::

   **L'erreur à ne pas commettre** — additionner l'apport de la CTA au
   renouvellement déjà compté. Le besoin augmenterait alors avec la CTA, ce qui
   est absurde, et c'est exactement ce que le modèle faisait avant correction
   (36 159 W au lieu de 3 063 W sur un atelier de 12 000 m³). Quatre tests
   verrouillent désormais ce comportement, dont un qui vérifie qu'une CTA ne
   peut **jamais** augmenter le besoin.



Le régime transitoire
---------------------

En mode établi, la zone reste à sa consigne et le besoin est la somme des
pertes. En mode « pas de temps », on avance la zone d'une durée donnée avec une
puissance imposée : c'est ce qui permet de vérifier qu'un réseau de chauffage
tient une relance, et pas seulement un régime permanent.

.. code-block:: python

   v2 = VolumeBatiment(volume_m3=300.0, t_ext_C=-5.0, ua_enveloppe_W_K=45.0,
                       debit_renouv_m3h=150.0, t_consigne_C=20.0,
                       apports_internes_W=500.0)
   v2.initialiser(10.0)                    # la zone part a 10 °C
   for _ in range(3):
       t = v2.pas_de_temps(600.0, 2004.0)  # 10 min a 2 004 W
       print(f"{t:.2f} °C")

.. code-block:: text

   11.66 °C
   13.04 °C
   14.19 °C

L'intégration est **explicite**. Au-delà d'un quart de la constante de temps
:math:`\tau = C / (UA + \dot m c_p)` — ici une dizaine de secondes —, le modèle
le signale au lieu de rendre un résultat instable.

Hypothèses et limites
---------------------

Le modèle est volontairement simple, et ces limites doivent être connues :

**Zone parfaitement mélangée.** Pas de stratification : sur un atelier de 10 m
de hauteur, la température réelle n'est pas uniforme. Le modèle convient au
dimensionnement de puissance et à la régulation, pas à l'étude du confort en
stratification.

**Inertie des parois absente de la capacité.** :math:`C` ne contient que l'air.
Pour compter l'inertie d'un mur, ``CompositeWall.activer_inertie()`` la calcule
(``C = A Σ ρc_p·e``), mais **demande les capacités volumiques** des matériaux à
l'appelant : la bibliothèque ne les fournit pas et ne les devine pas, pour la
même raison que les conductivités — leurs sources ne sont pas détenues.

**Renouvellement forfaitaire.** Le débit d'air neuf est une donnée, pas une
conséquence d'un pilotage par la qualité d'air (sonde CO₂, occupation).

**Pas de rayonnement séparé.** Il est dans les éléments de rayonnement du


.. _volume_batiment_noeud:

Le nœud PyqtSimulator
---------------------

Le nœud **« Volume de bâtiment »** (op. 995) expose le même modèle dans
PyqtSimulator, sans port fluide : il publie ses résultats comme **signaux**, ce
qui permet de les brancher sur un afficheur, une régulation ou une CTA.

==============================  ================================================
Champ                           Rôle
==============================  ================================================
Volume intérieur V (m³)         Capacité thermique de l'air
Température extérieure (°C)     Ambiance de calcul
UA de l'enveloppe (W/K)         Conductance globale ; ou chaîne d'éléments
Renouvellement d'air (m³/h)     Infiltrations + air neuf
Consigne de chauffage (°C)      Température à tenir
Apports internes (W)            Occupants, éclairage, procédés
Température de soufflage CTA    °C de l'air neuf (0 m³/h = pas de CTA)
Débit de soufflage CTA          m³/h ; au-delà du renouvellement = recyclage
==============================  ================================================

Signaux publiés : ``besoin_chauffage_W``, ``T_zone_C``,
``pertes_enveloppe_W``, ``pertes_renouv_W``, ``capacite_J_K``,
``apports_internes_W``. Les signaux **entrants** sont acceptés
(``inject_incoming``) : on peut piloter la température extérieure par une
station météo ou la consigne par un régulateur.

Une scène d'exemple complète est livrée : **File > Exemples > 4 - Composants et
utilités > Volume de batiment - CTA et echangeur EC**. Elle enchaîne air neuf et
air repris, CTA à récupération, batterie chaude à eau, volume, et circuit EC
avec vanne réglante et puits.

.. warning::

   **Dans cette scène d'exemple, la régulation est manuelle.** Le PID n'y est
   pas câblé en asservissement : sans mesure bouclée, il sort 0, ce qui ferme la
   vanne et fait diverger sa perte de charge à 3,4 GPa — mesuré. Une boucle
   fermée demande un **capteur** de température de départ piqué en sortie de
   vanne, relié à l'entrée ``measurement`` du PID.

La référence
------------

.. warning::

   **Cette page décrit un modèle qui n'est plus dans la bibliothèque.**
   ``Building.volume`` et ``ThermodynamicCycles.Building.volume`` ont été
   retirés lors de la refonte de ``Building.BuildingRC`` : la classe
   ``VolumeBatiment`` n'existe plus, et ``Building.zone`` non plus.

   La partie physique de cette page (bilan d'une zone, renouvellement d'air,
   double compte de l'air neuf évité, réseau d'enveloppe) reste juste et utile :
   ces équations sont désormais **celles de** :doc:`buildingrc`. C'est la
   référence de code ci-dessous qui n'a plus de cible.

   Pour le code, voir :doc:`buildingrc`. Pour le **nœud** ``PyqtSimulator``
   *Volume de bâtiment* (op 995), qui existe toujours, voir
   :doc:`../gui_tools`.

Ces quatre méthodes de ``VolumeBatiment`` — ``pertes``, ``besoin_chauffage``,
``pas_de_temps`` et ``initialiser`` — n'ont plus de classe porteuse. Elles ont
été fondues dans ``BuildingRC``, qui expose ``pertes``, ``besoin_chauffage``,
``pas_de_temps`` et ``initialiser`` sous les mêmes noms (voir la table des
méthodes de :doc:`buildingrc`).

Voir aussi
----------

* :doc:`../001-heat_transfer/reseau_thermique` — les éléments de résistance que le volume emploie
* :doc:`../001-heat_transfer/composite_wall_heat_transfer` — la paroi, et son option d'inertie
* :doc:`../003-ahu_modules/index` — la CTA qui souffle dans la zone

réseau thermique, si on les branche ; le volume ne le traite pas lui-même.
