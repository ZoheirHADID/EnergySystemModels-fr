.. _batiment_buildingrc:

Modèle thermique de bâtiment — ``Building.BuildingRC``
======================================================

.. figure:: ../images/schema_buildingrc_rc.svg
   :alt: Schéma RC de BuildingRC — nœud d'air, paroi massive facultative,
         enveloppe légère, renouvellement d'air et sol
   :width: 100%
   :align: center

   Schéma RC du modèle. Le **nœud d'air** (``C_air``, température ``T``) est le
   seul élément toujours présent. La **paroi massive** (``C_paroi``, ``T_p``)
   apporte l'inertie, entre ``R_int`` côté zone et ``R_ext`` côté extérieur.
   L'**enveloppe légère** (``UA``) et le **renouvellement d'air** relient la
   zone à ``T_ext`` ; le **sol** à ``T_sol`` est une température imposée. Les
   apports internes, la puissance injectée et le soufflage de CTA entrent dans
   le nœud d'air.


**Rôle.** C'est **le** modèle de thermique du bâtiment de la bibliothèque : une
zone parfaitement mélangée, avec inertie de paroi facultative, renouvellement
d'air, apports internes, soufflage de CTA et besoin de chauffage en régime
établi.

.. admonition:: Un seul moteur depuis le 2026-11-29
   :class: note

   La bibliothèque portait **deux** modèles de la même zone, qui savaient chacun
   ce que l'autre ignorait :

   * ``AHU.Building.BuildingRC`` — un RC à deux capacités (air + mur massif),
     donc l'**inertie** du bâti et un thermostat, mais ni apports internes, ni
     renouvellement d'air, ni besoin en régime établi ;
   * ``ThermodynamicCycles.Building.volume.VolumeBatiment`` — une zone à **une**
     capacité (air seul), avec renouvellement, apports et besoin à la consigne,
     mais **sans inertie des parois**.

   Ils sont désormais **fusionnés** dans ``Building.BuildingRC.BuildingRC``. Quand
   les deux divergeaient, c'est le choix de l'ancien ``BuildingRC`` qui
   l'emporte. Les deux anciennes classes subsistent comme **façades** de ce
   moteur et rendent leurs anciens résultats au bit près.


**Structure RC.** Un nœud d'**air** (toujours présent) et, si on la fournit, une
**paroi massive** (:class:`ParoiMassive`) qui porte l'inertie. À quoi s'ajoutent
une enveloppe **légère** sans masse (``UA`` global ou chaîne du réseau
thermique), le **renouvellement d'air** et les **apports internes**. Tous ces
termes sont facultatifs, sauf l'air.

Le schéma d'ensemble (:math:`T` = température de zone, :math:`T_p` = température
de paroi) :

.. math::

   C_{air}\frac{dT}{dt} = \dot Q_{inj} + \dot Q_{apports} + \dot Q_{souff}
      - \dot Q_{env}(T, T_{ext}) - \dot Q_{renouv}(T, T_{ext})
      + \frac{T_p - T}{R_{int}} + \frac{T_{sol} - T}{R_{sol}}

.. math::

   C_{paroi}\frac{dT_p}{dt} = \frac{T - T_p}{R_{int}} + \frac{T_{ext} - T_p}{R_{ext}}

**Résistances de la paroi massive** (demi-épaisseur de part et d'autre du nœud
de capacité, plus l'échange superficiel de chaque côté) :

.. math::

   R_{ext} = \frac{1}{h_{ext}\,A} + \frac{e}{2\,\lambda\,A}
   \qquad
   R_{int} = \frac{e}{2\,\lambda\,A} + \frac{1}{h_{int}\,A}
   \qquad
   R_{sol} = \frac{1}{h_{sol}\,A_{sol}}

Ces trois expressions sont les propriétés ``resistance_ext_K_W``,
``resistance_int_K_W`` et ``resistance_K_W`` des classes ``ParoiMassive`` et
``Sol``.

**Capacités thermiques :**

.. math::

   C_{air} = \rho_{air}\,c_{p,air}\,V
   \qquad
   C_{paroi} = \rho_{p}\,c_{p,p}\,A\,e

**Enveloppe légère et renouvellement** (par le réseau
``HeatTransfer.ThermalNetwork``) :

.. math::

   \dot Q_{env} = UA\,(T - T_{ext})
   \qquad
   \dot Q_{renouv} = \dot m_{renouv}\,c_{p,air}\,(T - T_{ext})
   \qquad
   \dot m_{renouv} = \frac{\dot V_{renouv}\,\rho(T_{ext})}{3600}

avec :math:`UA` = ``ua_enveloppe_W_K``, ou la conductance équivalente de la
chaîne ``reseau_enveloppe``. La masse volumique est prise **à la température de
l'air entrant** (``masse_volumique_variable=True`` par défaut, masse volumique
CoolProp) : c'est la densité de l'air extérieur qui entre, pas celle de la zone.

**Soufflage de CTA.** Le thermostat règle la température de soufflage :
:math:`T_{souff} = T_{froid}` si :math:`T > T_{froid}`, :math:`T_{chaud}` si
:math:`T < T_{chaud}`, sinon :math:`T`. Le débit de soufflage peut être de
l'air **neuf** : lorsqu'il en tient lieu, il **remplace** une part du
renouvellement au lieu de s'y ajouter (voir :doc:`volume_batiment`).

**Intégration.** Euler explicite, découpé en sous-pas (``sous_pas_s="auto"`` :
au plus 0,1 fois la plus petite constante de temps). Les constantes de temps
sont données par ``constantes_de_temps_s()``.

**Énergie stockée** (API historique ``Object``) :

.. math::

   E_{air} = (C_{air}\,T - E_{air,init})\;/\;3.6{\times}10^{6}\ [\mathrm{kWh}]



**Paramètres de la classe** ``BuildingRC`` (dataclass) :

.. list-table::
   :header-rows: 1
   :widths: 26 44 12 18

   * - Paramètre
     - Description
     - Unité
     - Défaut
   * - ``volume_m3``
     - Volume d'air intérieur
     - m³
     - *requis*
   * - ``t_ext_C``
     - Température extérieure
     - °C
     - *requis*
   * - ``ua_enveloppe_W_K``
     - Conductance des parois **légères** (sans masse)
     - W/K
     - ``None``
   * - ``reseau_enveloppe``
     - Chaîne d'éléments ``ThermalNetwork``, à la place de ``UA``
     - —
     - ``None``
   * - ``debit_renouv_m3h``
     - Renouvellement d'air (infiltrations + air neuf)
     - m³/h
     - ``0``
   * - ``t_consigne_C``
     - Consigne de chauffage
     - °C
     - ``20``
   * - ``t_consigne_froid_C``
     - Consigne de rafraîchissement (thermostat)
     - °C
     - ``None``
   * - ``apports_internes_W``
     - Apports internes
     - W
     - ``0``
   * - ``paroi``
     - :class:`ParoiMassive` — l'inertie du bâti
     - —
     - ``None``
   * - ``sol``
     - :class:`Sol` — échange avec un sol à température imposée
     - —
     - ``None``
   * - ``masse_volumique_variable``
     - Convertir les débits d'air avec la masse volumique **à leur température**
     - —
     - ``True``
   * - ``cp_air_J_kgK``
     - Capacité thermique massique de l'air
     - J/kg·K
     - ``1005``

Une zone **sans aucune déperdition** (ni ``UA``, ni réseau, ni paroi, ni sol) est
refusée à la construction : un volume qui ne perd rien n'a pas de sens.

**Paramètres de** ``ParoiMassive`` et ``Sol``. ``ParoiMassive`` n'a **aucun
matériau par défaut** — une valeur sans source n'est pas une valeur par défaut :

.. list-table::
   :header-rows: 1
   :widths: 40 45 15

   * - Champ
     - Description
     - Unité
   * - ``surface_m2``
     - Surface d'échange (intérieur = extérieur)
     - m²
   * - ``epaisseur_m``
     - Épaisseur du mur
     - m
   * - ``conductivite_W_mK``
     - Conductivité thermique :math:`\lambda`
     - W/m·K
   * - ``masse_volumique_kg_m3``
     - Masse volumique :math:`\rho`
     - kg/m³
   * - ``capacite_J_kgK``
     - Capacité thermique massique :math:`c_p`
     - J/kg·K
   * - ``h_int_W_m2K`` / ``h_ext_W_m2K``
     - Coefficients d'échange superficiel (convection + rayonnement linéarisé)
     - W/m²·K

``Sol`` prend ``surface_m2``, ``h_W_m2K`` et ``t_sol_C``.

**Résultats remplis par le modèle** — ce ne sont pas des paramètres d'entrée :

.. list-table::
   :header-rows: 1
   :widths: 30 55 15

   * - Attribut
     - Contenu
     - Unité
   * - ``t_zone_C``
     - Température de zone atteinte
     - °C
   * - ``besoin_chauffage_W``
     - Besoin de chauffage (après appel)
     - W
   * - ``pertes_enveloppe_W`` / ``pertes_renouv_W``
     - Détail des pertes
     - W
   * - ``pertes_paroi_W`` / ``pertes_sol_W``
     - Pertes par la paroi massive et par le sol
     - W
   * - ``capacite_J_K``
     - Capacité thermique de l'air
     - J/K
   * - ``t_paroi_C``
     - Température de la paroi massive
     - °C
   * - ``flux_soufflage_W``
     - Puissance apportée par le soufflage
     - W
   * - ``t_soufflage_effective_C``
     - Température de soufflage réellement appliquée
     - °C
   * - ``avertissements``
     - Messages levés pendant le calcul (remis à zéro à chaque appel)
     - —

**Pilotage par signal et résultats annuels.** Ces attributs sont renseignés par
d'autres nœuds, ou par ``simuler_annee()`` :

.. list-table::
   :header-rows: 1
   :widths: 32 53 15

   * - Attribut
     - Contenu
     - Unité
   * - ``puissance_chauffage_W`` / ``_kW``
     - Appoint injecté dans la zone — **pilotable par signal** depuis une
       chaudière ou un émetteur. Les deux unités s'additionnent
       (``appoint_chauffage_W`` donne le total)
     - W / kW
   * - ``t_ext_horaire_C``
     - Année horaire reçue par signal d'un nœud météo (8 760 ou 8 784 valeurs)
     - °C
   * - ``besoin_annuel_chauffage_kWh``
     - Besoin annuel de chauffage, après ``simuler_annee()``
     - kWh
   * - ``puissance_max_chauffage_W``
     - Puissance maximale appelée dans l'année
     - W
   * - ``heures_sous_consigne_h``
     - Heures où la puissance plafonnée n'a pas suffi
     - h
   * - ``t_zone_min_C`` / ``t_zone_max_C``
     - Extrêmes de la température de zone sur l'année
     - °C
   * - ``t_zone_horaire_C`` / ``q_chauffage_horaire_W``
     - Séries horaires (le froid y est négatif)
     - °C / W

.. note::

   ``sous_pas_s`` règle le découpage d'un pas : ``"auto"`` (par défaut, au plus
   0,1 fois la plus petite constante de temps), un nombre de secondes, ou
   ``None`` pour un seul pas explicite. Le laisser à ``"auto"`` sauf raison
   mesurée.


**Méthodes principales.**

.. list-table::
   :header-rows: 1
   :widths: 42 58

   * - Méthode
     - Rôle
   * - ``besoin_chauffage(t_soufflage_C=None, debit_soufflage_m3h=0.0)``
     - Puissance à injecter pour tenir la consigne (W)
   * - ``initialiser(t_initiale_C=None, t_paroi_C=None)``
     - Fixe l'état de départ
   * - ``pas_de_temps(dt_s, q_injecte_W=0.0, ...)``
     - Avance d'un pas (Euler, sous-pas automatiques)
   * - ``temperature_soufflage_thermostat(t_zone_C=None)``
     - Température de soufflage réglée par le thermostat
   * - ``constantes_de_temps_s(...)``
     - Constantes de temps du modèle, pour choisir le pas
   * - ``energie_stockee_J(t_reference_C=0.0)``
     - Énergie stockée dans l'air et la paroi
   * - ``pertes(t_zone_C)``
     - Pertes de l'enveloppe légère et du renouvellement, en W
   * - ``temperature_equilibre(...)``
     - Question **inverse** : à quelle température la zone se stabilise-t-elle
       sous un appoint donné
   * - ``simuler_annee(...)``
     - Année horaire : besoin annuel, puissance max, heures sous consigne

.. warning::

   Ce modèle **n'a pas de port** ``AirPort`` : l'action de la CTA y entre par un
   débit et une température de soufflage. Dans ``PyqtSimulator``, le nœud qui
   porte des ports air est :doc:`volume_batiment` (nœud *Volume de bâtiment*,
   op 995), qui expose une entrée d'air neuf et une sortie d'air extrait.

Deux questions inverses : l'appoint et l'année
----------------------------------------------

**``temperature_equilibre()``** répond à la question inverse de
``besoin_chauffage()`` : *si l'émetteur ne fournit que telle puissance, à quelle
température la zone se stabilise-t-elle ?* Tant que l'enveloppe est linéaire, le
besoin est affine en température et une sécante converge en une itération. Le
résidu est **mesuré** ; s'il ne descend pas sous la tolérance, une
``RuntimeError`` est levée plutôt que de rendre une valeur approchée en silence.

.. code-block:: python

   from Building.BuildingRC import BuildingRC

   zone = BuildingRC(volume_m3=300, t_ext_C=-5, ua_enveloppe_W_K=45,
                     debit_renouv_m3h=0, t_consigne_C=20,
                     apports_internes_W=0)
   besoin = zone.besoin_chauffage()          # 1125.0 W a 20 degC
   t = zone.temperature_equilibre(q_chauffage_W=besoin / 2.0)

Sortie réelle :

.. code-block:: text

   7.5

Contrôle qui tient l'assertion : à 7,5 °C, ``besoin_chauffage()`` vaut
**562,5 W**, soit exactement la moitié de 1125 W — la zone se stabilise bien là
où le besoin égale l'appoint.

**``simuler_annee()``** fait l'année heure par heure, chauffage et froid
**idéaux**. À chaque heure, l'émetteur fournit la puissance constante qui ramène
la zone à sa consigne en fin d'heure (zéro si elle n'en a pas besoin), plafonnée
par ``puissance_max_W``.

La discrétisation est **exacte** (exponentielle de matrice, entrées constantes
sur l'heure), donc stable quel que soit le rapport entre l'heure et les
constantes de temps — contrairement à Euler. L'enveloppe doit être **linéaire** :
une chaîne non linéaire (rayonnement) est **refusée** explicitement, pas
approximée.

.. code-block:: python

   import math
   from Building.BuildingRC import BuildingRC

   # annee synthetique : 10 degC de moyenne, +/- 10 degC
   serie = [10.0 + 10.0 * math.sin(2 * math.pi * (h / 8760.0 - 0.25))
            for h in range(8760)]

   zone = BuildingRC(volume_m3=300, ua_enveloppe_W_K=45, debit_renouv_m3h=0,
                     t_consigne_C=20, t_ext_C=serie[0])
   kWh = zone.simuler_annee(t_ext_horaire_C=serie)

   print(kWh, zone.puissance_max_chauffage_W, zone.t_zone_min_C)

Sortie réelle :

.. code-block:: text

   3942.0 900.0 20.0

La série compte **8 760** valeurs (8 784 en année bissextile) : toute autre
longueur lève une erreur. Le résultat est exploitable comme dimensionnement —
900 W de puissance max, 3 942 kWh/an.

.. note::

   ``t_ext_horaire_C`` peut venir **par signal** : c'est ce que publie
   :doc:`../008-meteo/index` (``Building.meteo.TemperatureExterieure``). Dans ce
   cas, ne pas la passer en argument — le nœud la fournit.



**Exemple 1 — API courante** (dataclass, enveloppe légère seule). Bureau de
300 m³, UA de 45 W/K, à −5 °C extérieur, consigne 20 °C :

.. code-block:: python

   from Building.BuildingRC import BuildingRC

   zone = BuildingRC(volume_m3=300, t_ext_C=-5, ua_enveloppe_W_K=45,
                     debit_renouv_m3h=0, t_consigne_C=20,
                     apports_internes_W=0)

   print(zone.besoin_chauffage())

Sortie réelle :

.. code-block:: text

   1125.0

soit exactement :math:`UA\,(T_{consigne} - T_{ext}) = 45 \times 25`.

**Exemple 2 — avec inertie** (paroi massive, béton) :

.. code-block:: python

   from Building.BuildingRC import BuildingRC, ParoiMassive

   paroi = ParoiMassive(surface_m2=200, epaisseur_m=0.2,
                        conductivite_W_mK=1.7, masse_volumique_kg_m3=2300,
                        capacite_J_kgK=880, h_int_W_m2K=7.7, h_ext_W_m2K=25.0)

   zone = BuildingRC(volume_m3=300, t_ext_C=-5, ua_enveloppe_W_K=0,
                     debit_renouv_m3h=0, t_consigne_C=20, paroi=paroi)
   zone.initialiser(20.0, 20.0)
   print(zone.besoin_chauffage(), paroi.capacite_J_K)

Sortie réelle :

.. code-block:: text

   17390.26504... 80960000.0

La capacité de paroi vaut :math:`\rho\,c_p\,A\,e = 2300 \times 880 \times 200
\times 0{,}2 = 8{,}096 \times 10^{7}` J/K.

**Exemple 3 — API historique** ``Object`` (attributs, conservée). Le résultat
est **au bit près** celui de l'ancien module :

.. code-block:: python

   from Building.BuildingRC import Object as BuildingRC

   local = BuildingRC()
   local.T_ext = -2.0
   local.debit_soufflage = 500     # m³/h
   local.T_int = 18.0

   for _ in range(60):             # 60 pas de 60 s = 1 h
       local.calculate(dt=60)
   print(local.T_int, local.Q_total, local.E_mur)

Sortie réelle :

.. code-block:: text

   18.18538828587805 -162763.9071177696 -171.27880431530977

.. note::

   **Anciens chemins d'import — ce qui reste, ce qui a disparu.**

   Fonctionne encore, en **alias** (même objet, pas une copie) :

   * ``from AHU.Building.BuildingRC import Object`` — l'ancien emplacement.

   **Supprimés** (vérifié par import, pas supposé) :

   * ``Building.volume`` et ``ThermodynamicCycles.Building.volume``
     (``VolumeBatiment``) — le bilan de zone est passé dans ``BuildingRC`` ;
   * ``Building.zone`` (``ZoneThermique``) — nom de la première version de la
     fusion, jamais publié comme API stable.

   Le chemin à utiliser est ``Building.BuildingRC``. Les résultats de l'API
   ``Object`` sont **inchangés au bit près** : la fusion n'a pas déplacé une
   seule décimale de vos anciens calculs.


.. seealso::

   :doc:`volume_batiment` — ``VolumeBatiment`` et le nœud ``PyqtSimulator``
   *Volume de bâtiment*, qui expose des **ports d'air**. Depuis la fusion, c'est
   une **façade** de ``BuildingRC`` : mêmes équations, mais une API d'attributs
   et, dans le simulateur, une entrée d'air neuf et une sortie d'air extrait.

   :doc:`../008-meteo/index` — ``Building.meteo.TemperatureExterieure``, l'année
   horaire synthétique qui fournit ``T_ext`` au pas horaire.
