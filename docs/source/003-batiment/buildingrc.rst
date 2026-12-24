.. _batiment_buildingrc:

Modèle thermique de bâtiment — ``Building.BuildingRC``
======================================================

.. figure:: ../images/schema_buildingrc_rc.svg
   :alt: Modèle RC de BuildingRC — T_ext, R_mur_e, T_mur et C_mur, R_mur_i,
         T_int et C_air, R_sol vers T_sol, R_air vers T_soufflage (ports
         fluides), radiateurs et apports internes, CTA dans la scène
   :width: 100%
   :align: center

   Le modèle RC, **toutes** ses résistances et capacités. Le **mur**
   (``C_mur``, nœud ``T_mur``) entre ``R_mur_e`` et ``R_mur_i`` ; l'**air**
   (``C_air``, nœud ``T_int``) relié à ``T_ext`` par les **fenêtres**
   (``R_fenetre``, sans masse) et, en pointillés, par ``R_renouv``
   (facultatif) ; au sol par ``R_sol = R_sol,s + R_dalle`` (dalle
   facultative, ``C_sol`` infinie) ; à l'air soufflé par ``R_air`` — une seule
   branche pour l'entrée (port 0) et la sortie (air extrait) de l'air ; aux
   Le chauffage par **radiateurs** ``Q_rad`` et les **apports internes**
   ``Q_apports`` sont des **sources de flux** sur ``T_int`` : le modèle reçoit
   des puissances (``Q_rad`` par signal du nœud 997, qui calcule le
   radiateur à eau chaude ou la résistance électrique hors du modèle). La CTA
   (double flux, batterie chaude) appartient à la scène, pas au modèle.


**Un seul modèle.** ``Building.BuildingRC.BuildingRC`` est **le** modèle de
thermique du bâtiment de la bibliothèque : une zone parfaitement mélangée, avec
inertie de paroi facultative, renouvellement d'air, apports internes, ports
d'air neuf et d'air extrait, apport de chauffage par terminaux et besoin de
chauffage en régime établi. **Il n'y en a pas d'autre**, et cette page le couvre
en entier.

C'est un modèle **résistance-capacité** : un nœud d'air (toujours présent) et,
facultativement, une paroi massive qui porte l'inertie — chacun avec sa
capacité, reliés par des résistances. À quoi s'ajoutent une enveloppe légère
sans masse, le renouvellement d'air, les apports internes et le soufflage d'une
CTA.

Trois objets l'accompagnent, et **aucun n'est un modèle concurrent** :

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Objet
     - Rôle
   * - ``ParoiMassive``, ``Sol``, ``Fenetre``
     - Descripteurs d'entrée : le mur lourd, le sol, la surface vitrée
   * - ``RadiateurEauChaude``, ``ResistanceElectrique``
     - Émetteurs (``Building.emetteur``) : ils fournissent la puissance, le
       modèle la consomme
   * - ``TemperatureExterieure``
     - Une **entrée** (``Building.meteo``), pas un modèle de bâtiment

.. note::

   Les résultats de l'API historique ``Object`` sont rendus **au bit près** :
   les changements de structure n'ont pas déplacé une décimale.


Équations
---------

Deux nœuds à capacité : le mur (:math:`T_{mur}`) et l'air intérieur
(:math:`T_{int}`).

.. math::

   C_{mur}\frac{dT_{mur}}{dt} = \frac{T_{ext} - T_{mur}}{R_{mur\_e}}
      - \frac{T_{mur} - T_{int}}{R_{mur\_i}}

.. math::

   C_{air}\frac{dT_{int}}{dt} = \frac{T_{mur} - T_{int}}{R_{mur\_i}}
      + \frac{T_{ext} - T_{int}}{R_{fenetre}}
      + \frac{T_{sol} - T_{int}}{R_{sol}}
      + \frac{T_{soufflage} - T_{int}}{R_{air}}
      + \dot Q_{rad} + \dot Q_{apports}
      + \underbrace{\frac{T_{ext} - T_{int}}{R_{renouv}}}_{\text{facultatif}}

Températures **imposées** : :math:`T_{ext}` (extérieur, ou série horaire reçue
par signal), :math:`T_{sol}` (constante : la capacité du sol est supposée
infinie) et :math:`T_{soufflage}` (air entrant par le port d'entrée 0, fourni
par la CTA de la scène).

Résistances
-----------

.. list-table::
   :header-rows: 1
   :widths: 13 30 37 20

   * - Résistance
     - Formule
     - Description / paramètres
     - Dans le code
   * - :math:`R_{mur\_e}`
     - :math:`\dfrac{1}{h_{ext}\,A_{mur}} + \dfrac{e_{mur}}{2\,\lambda_{mur}\,A_{mur}}`
     - Entre l'air extérieur et la moitié externe du mur. :math:`h_{ext}` :
       échange superficiel extérieur (W/m²·K) ; :math:`e_{mur}` : épaisseur
       (m) ; :math:`\lambda_{mur}` : conductivité (W/m·K) ;
       :math:`A_{mur}` : surface des murs (m²).
     - ``ParoiMassive.resistance_ext_K_W``
   * - :math:`R_{mur\_i}`
     - :math:`\dfrac{e_{mur}}{2\,\lambda_{mur}\,A_{mur}} + \dfrac{1}{h_{int}\,A_{mur}}`
     - Entre la moitié interne du mur et l'air intérieur. :math:`h_{int}` :
       échange superficiel intérieur (W/m²·K).
     - ``ParoiMassive.resistance_int_K_W``
   * - :math:`R_{fenetre}`
     - :math:`\dfrac{1}{U_{fenetre}\,A_{fenetre}}`
     - Entre l'air intérieur et l'extérieur, par les **fenêtres** (sans
       masse). :math:`A_{fenetre}` : surface vitrée du bâtiment (m²) ;
       :math:`U_{fenetre}` : coefficient de transmission vitrage + menuiserie
       (W/m²·K). **Toujours présente**, sauf bâtiment sans fenêtres
       (:math:`A_{fenetre} = 0`). Un :math:`UA` global ou une chaîne
       ``HeatTransfer.ThermalNetwork`` restent acceptés à la place.
     - ``Fenetre(surface_m2, u_W_m2K)`` ; ``ua_enveloppe_W_K``,
       ``reseau_enveloppe``
   * - :math:`R_{sol} = R_{sol,s} + R_{dalle}`
     - :math:`\dfrac{1}{h_{sol}\,A_{sol}} + \dfrac{e_{sol}}{\lambda_{sol}\,A_{sol}}`
     - Entre l'air intérieur et le sol à :math:`T_{sol}` fixée, en deux
       résistances en série : l'échange superficiel air/plancher
       :math:`R_{sol,s}`, puis la conduction de la dalle :math:`R_{dalle}`.
       :math:`h_{sol}` : échange air/plancher (W/m²·K) ; :math:`e_{sol}`,
       :math:`\lambda_{sol}` : épaisseur (m) et conductivité (W/m·K) de la
       dalle, **facultatives** (sans elles, échange superficiel seul) ;
       :math:`A_{sol}` : surface du plancher (m²).
     - ``Sol.resistance_K_W``
   * - :math:`R_{air}`
     - :math:`\dfrac{1}{\dot m\,c_p}`
     - Air soufflé par le **port d'entrée 0** :
       :math:`\dot m = \rho(T_{soufflage})\,\dot V_{souff}/3600` (kg/s),
       :math:`c_p` : capacité thermique massique de l'air (J/kg·K). L'air
       ressort à :math:`T_{int}` : par le port de sortie 0 (air extrait) et,
       s'il y en a, par les fuites (air d'infiltration). **Une seule branche
       pour l'entrée et la sortie** : :math:`\dot m c_p (T_{soufflage} -
       T_{int})` contient déjà la chaleur emportée par l'air qui sort ; une
       seconde résistance d'extraction la compterait deux fois. Conductance
       d'**advection**, à sens unique (la chaleur suit l'air).
     - ``t_soufflage_C``, ``debit_soufflage_m3h``
   * - :math:`R_{renouv}` *(facultative)*
     - :math:`\dfrac{1}{\dot m_{ext}\,c_p}`
     - Air extérieur entrant **hors du port** à :math:`T_{ext}`, nul par
       défaut :
       :math:`\dot m_{ext} = \rho(T_{ext})\,\bigl(\dot V_{renouv} -
       \min(\dot V_{souff}, \dot V_{renouv})\bigr)/3600`. L'air neuf du port
       d'entrée **remplace** une part du renouvellement : pas de double compte.
     - ``debit_renouv_m3h``

**Bilan d'air.** Air neuf (port d'entrée 0) = air extrait (port de sortie 0)
\+ air d'**infiltration**, l'air qui quitte la zone par des fuites non
contrôlées. Par défaut l'infiltration est **nulle** : air extrait = air neuf.
L'air d'infiltration sort à :math:`T_{int}` comme l'air extrait : il ne change
pas le bilan thermique de la zone, mais il réduit le débit rendu à la CTA, donc
sa récupération de chaleur (``debit_infiltration_m3h``,
``debit_air_extrait_kg_s()`` ; champ ``qinf`` du nœud 995).

La masse volumique de l'air entrant est prise **à sa température**
(``masse_volumique_variable=True`` par défaut, CoolProp) : c'est la densité de
l'air extérieur ou soufflé, pas celle de la zone.

Capacités
---------

.. list-table::
   :header-rows: 1
   :widths: 13 30 37 20

   * - Capacité thermique
     - Formule
     - Description / paramètres
     - Dans le code
   * - :math:`C_{mur}`
     - :math:`\rho_{mur}\,c_{p,mur}\,V_{mur}`, avec :math:`V_{mur} = A_{mur}\,e_{mur}`
     - Capacité thermique du mur. :math:`\rho_{mur}` : masse volumique
       (kg/m³) ; :math:`c_{p,mur}` : capacité thermique massique (J/kg·K) ;
       :math:`V_{mur}` : volume du mur (m³). **Facultative** : sans paroi
       massive, le nœud :math:`T_{mur}` disparaît.
     - ``ParoiMassive.capacite_J_K``
   * - :math:`C_{air}`
     - :math:`\rho_{air}\,c_{p,air}\,V_{air}`
     - Capacité thermique de l'air intérieur. :math:`\rho_{air}` : masse
       volumique (kg/m³, 1,204 par défaut) ; :math:`c_{p,air}` : capacité
       thermique massique (J/kg·K, 1 005 par défaut) ; :math:`V_{air}` :
       volume d'air intérieur (m³). **Toujours présente.**
     - ``capacite_J_K``
   * - :math:`C_{sol}`
     - :math:`\infty`
     - Capacité du sol supposée **infinie** : la température du sol
       :math:`T_{sol}` est constante.
     - ``Sol.t_sol_C``

Sources de flux
---------------

.. list-table::
   :header-rows: 1
   :widths: 13 30 37 20

   * - Source
     - Expression
     - Description
     - Dans le code
   * - :math:`\dot Q_{rad}`
     - radiateur : :math:`Q_{nom}\left(\dfrac{\Delta T_{ln}}{\Delta T_{ln,nom}}\right)^n` ;
       résistance électrique : :math:`P_{élec} \le P_{nom}`
     - Apport de chauffage par **terminaux**, calculé par le nœud
       *Émetteur de chauffage* (op 997, ``Building.emetteur``) et reçu **par
       signal**.
     - ``puissance_chauffage_W`` (+ ``puissance_chauffage_kW``)
   * - :math:`\dot Q_{apports}`
     - donnée
     - Apports internes : occupants, éclairage, équipements.
     - ``apports_internes_W``

**Intégration.** Euler explicite, découpé en sous-pas (``sous_pas_s="auto"`` :
au plus 0,1 fois la plus petite constante de temps). Les constantes de temps
sont données par ``constantes_de_temps_s()``. La simulation annuelle
(``simuler_annee()``) utilise, elle, une discrétisation exacte heure par heure.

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
     - Renouvellement d'air — **entrée d'air neuf à la température extérieure**
     - m³/h
     - ``0``
   * - ``fenetre``
     - :class:`Fenetre` — la surface vitrée **définit alors l'enveloppe
       légère** ; exclusif avec ``UA`` et ``reseau_enveloppe``
     - —
     - ``None``
   * - ``debit_infiltration_m3h``
     - Air d'infiltration, **sans effet sur le besoin** : entre dans le bilan de
       masse ``air neuf = air extrait + infiltration``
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

``Fenetre`` prend ``surface_m2`` et ``u_W_m2K`` : deux champs, tous deux requis.
Quand on la fournit, c'est **elle** qui décrit l'enveloppe légère — passer aussi
``ua_enveloppe_W_K`` lève une erreur, pour éviter de compter deux fois les mêmes
parois. Une fenêtre de 10 m² à U = 1,4 W/m²·K par −5 °C dehors et 20 °C dedans
donne :math:`10 \times 1{,}4 \times 25 = 350` W de besoin.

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
   débit et une température de soufflage. Dans ``PyqtSimulator``, c'est le nœud
   *Volume de bâtiment* (op 995), décrit plus bas, qui porte les ports d'air.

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
   print(t)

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

Soufflage d'une CTA : l'air neuf est le renouvellement
-------------------------------------------------------

Une CTA souffle dans la zone un débit d'air neuf. **Cet air neuf est le même
que le renouvellement** : souffler à 18 °C *remplace* l'entrée d'air à −5 °C, il
ne s'y ajoute pas. Le modèle traite la part qui passe par la CTA à la
température de soufflage, le reste à la température extérieure.

Bureau de 300 m³, UA 45 W/K, 150 m³/h de renouvellement, 500 W d'apports :

.. code-block:: python

   from Building.BuildingRC import BuildingRC

   def bureau():
       v = BuildingRC(volume_m3=300.0, t_ext_C=-5.0, ua_enveloppe_W_K=45.0,
                      debit_renouv_m3h=150.0, t_consigne_C=20.0,
                      apports_internes_W=500.0)
       v.initialiser()
       return v

   print(bureau().besoin_chauffage())                          # sans CTA
   print(bureau().besoin_chauffage(t_soufflage_C=18.0,
                                   debit_soufflage_m3h=150.0))  # CTA a 18 degC
   print(bureau().besoin_chauffage(t_soufflage_C=20.0,
                                   debit_soufflage_m3h=150.0))  # CTA a la consigne

Sortie réelle :

.. code-block:: text

   2004.0118978977807
   726.6
   625.0

Le besoin passe de **2 004 W à 727 W** : la CTA apporte 1 277 W, et ce qu'il
reste à fournir est l'enveloppe moins les apports. Soufflée **à la consigne**,
la part « air neuf » disparaît entièrement du bilan : il ne reste que
:math:`45 \times 25 = 1125` W d'enveloppe moins 500 W d'apports, soit **625 W**.

Un débit de soufflage **supérieur** au renouvellement traverse lui aussi
**entièrement** la zone : tout l'air du port entre à :math:`T_{soufflage}` et
ressort à :math:`T_{int}` (air extrait et infiltration). Le renouvellement,
couvert, n'apporte plus rien à :math:`T_{ext}`. Avec 1 200 m³/h soufflés à
22 °C dans le même bureau :

.. math::

   \dot Q = 45 \times 25
      + \underbrace{\rho(22\,^{\circ}\mathrm{C})\,\tfrac{1200}{3600}\,1005\,(20 - 22)}_{-801{,}6\ \mathrm{W}}
      - 500 = -176{,}6\ \mathrm{W}

La CTA suffit (besoin négatif : le chauffage s'arrête). Avant le 2026-11-29,
l'excédent au-delà du renouvellement était écarté comme « recyclage » (524,8 W)
alors que ``pas_de_temps()`` le comptait : le besoin établi n'était plus le
régime permanent de la dynamique. Un test vérifie désormais, pour cinq
configurations de débits, qu'en injectant le besoin établi la zone et la paroi
ne bougent pas.

.. note::

   **L'erreur à ne pas commettre** — additionner l'apport de la CTA au
   renouvellement déjà compté. Le besoin augmenterait alors avec la CTA, ce qui
   est absurde : c'est exactement ce que le modèle faisait avant correction
   (36 159 W au lieu de 3 063 W sur un atelier de 12 000 m³). Des tests
   verrouillent ce comportement, dont un qui vérifie qu'une CTA ne peut
   **jamais** augmenter le besoin.

Le régime transitoire
---------------------

En régime établi, la zone reste à sa consigne et le besoin est la somme des
pertes. Avec ``pas_de_temps()``, on avance la zone d'une durée donnée sous une
puissance imposée : c'est ce qui permet de vérifier qu'un réseau de chauffage
tient une **relance**, et pas seulement un régime permanent.

.. code-block:: python

   v = bureau()
   v.initialiser(10.0)                     # la zone part a 10 °C
   for _ in range(3):
       print(round(float(v.pas_de_temps(600.0, 2004.0)), 2))   # 10 min a 2004 W

Sortie réelle :

.. code-block:: text

   11.59
   12.92
   14.05

L'intégration est **explicite** (Euler). Au-delà d'un quart de la constante de
temps :math:`\tau = C / (UA + \dot m c_p)` — ici une dizaine de secondes —, une
alerte est levée plutôt qu'un résultat instable rendu. En pratique, laisser
``sous_pas_s="auto"`` : le pas est découpé de lui-même.

Hypothèses et limites
---------------------

**Zone parfaitement mélangée.** Pas de stratification : sur un atelier de 10 m
de hauteur, la température réelle n'est pas uniforme. Le modèle convient au
dimensionnement de puissance et à la régulation, pas à l'étude du confort en
stratification.

**Une seule capacité par paroi.** ``ParoiMassive`` résume la diffusion dans
l'épaisseur en un nœud, ce qui suffit pour la réponse journalière d'un mur
homogène — pas pour un mur multicouche isolé par l'intérieur. Sans paroi,
:math:`C` ne contient que l'air.

**Renouvellement forfaitaire.** Le débit d'air neuf est une donnée, pas une
conséquence d'un pilotage par la qualité d'air (sonde CO₂, occupation).

**Pas d'humidité.** Le bilan est sensible seul : ni condensation, ni
humidification, ni chaleur latente.

.. _batiment_personnalisation:

Paramètres à personnaliser
--------------------------

Les six entrées de ``BuildingRC`` et les cinq de ``ParoiMassive`` couvrent tous
les cas courants. Les plages ci-dessous sont celles d'un usage réel ; une valeur
hors plage n'est pas refusée, elle change simplement de nature (un UA de 5 W/K
décrit une boîte isolée, pas un bureau).

.. list-table:: Entrées de ``BuildingRC``
   :header-rows: 1
   :widths: 20 14 12 54

   * - Paramètre
     - Défaut
     - Unité
     - Plage usuelle et effet mesuré
   * - ``volume_m3``
     - obligatoire
     - m³
     - 30 (bureau) à 5 000 (atelier) ; fixe la capacité de l'air seul
       (ρ·cp·V ≈ 1,2 kJ/m³/K). Doubler le volume double le temps de réponse.
   * - ``t_ext_C``
     - obligatoire
     - °C
     - −20 (hiver rigoureux) à 35 (canicule). Entre directement dans
       UA·(T_consigne − T_ext) : à UA = 45 W/K, **25 K d'écart = 1 125 W**.
   * - ``ua_enveloppe_W_K``
     - obligatoire
     - W/K
     - 10 (BBC) à 200 (bâtiment ancien). C'est le paramètre dominant du besoin.
   * - ``debit_renouv_m3h``
     - obligatoire
     - m³/h
     - 0 à 4×le volume par heure ; chaque m³/h pèse
       ≈ 0,34 W/K (ρ·cp de l'air).
   * - ``t_consigne_C``
     - obligatoire
     - °C
     - 16 à 22. Décaler d'1 K fait varier le besoin de UA (+45 W ici).
   * - ``apports_internes_W``
     - obligatoire
     - W
     - 0 à 30 W/m² ; se déduit du besoin. Au-delà du besoin, la valeur rendue est
       **négative** : c'est un besoin de froid, pas une erreur.

.. list-table:: Plages d'emploi des entrées de ``ParoiMassive`` (facultative)
   :header-rows: 1
   :widths: 24 16 14 46

   * - Paramètre
     - Exemple
     - Unité
     - Plage usuelle et effet mesuré
   * - ``surface_m2``
     - 200
     - m²
     - 10 à 2 000 ; proportionnelle à la capacité et à la conductance.
   * - ``epaisseur_m``
     - 0,2
     - m
     - 0,05 (cloison) à 0,60 (mur ancien) ; **entre au carré dans la capacité**.
   * - ``conductivite_W_mK``
     - 1,7
     - W/(m·K)
     - 0,04 (isolant) à 2,5 (béton) ; c'est elle qui fixe le flux de la paroi.
   * - ``masse_volumique_kg_m3``
     - 2 300
     - kg/m³
     - 800 (brique creuse) à 2 500 (béton) ; proportionnelle à la capacité.
   * - ``capacite_J_kgK``
     - 880
     - J/(kg·K)
     - 840 (brique) à 1 000 (eau) ; proportionnelle à la capacité.

La capacité de paroi se lit : :math:`\rho\,c_p\,A\,e`. À l'exemple ci-dessus,
**2300 × 880 × 200 × 0,2 = 8,096 × 10⁷ J/K**, contre ≈ 3,6 × 10⁵ J/K pour l'air
du même volume : **la paroi porte 99,6 % de l'inertie**. C'est ce qui décide
entre « réponse instantanée » et « relance de 3 heures ».

.. _batiment_emetteurs:

Les émetteurs
-------------

Les émetteurs ne sont pas des modèles de bâtiment : ce sont les **terminaux** qui
fournissent la puissance à la zone. Ils vivent dans ``Building.emetteur`` et
écrivent ``BuildingRC.puissance_chauffage_W`` (nœud 997 → nœud 995).

.. list-table::
   :header-rows: 1
   :widths: 32 68

   * - Classe
     - Ce qu'elle modélise
   * - ``ResistanceElectrique``
     - Un appoint électrique : ``puissance_nominale_W``, plafonné par le besoin
   * - ``RadiateurEauChaude``
     - Un radiateur à eau, à partir de ses conditions **nominales**
       (``t_depart_nom_C``, ``t_retour_nom_C``, ``t_ambiante_nom_C``) et d'un
       exposant ``n`` ; sa puissance suit la loi d'émission à la température de
       départ réelle

Chacun expose ``taux_charge`` : la fraction de la puissance nominale réellement
fournie. C'est cette puissance que ``BuildingRC`` consomme dans son bilan.

**Exemple : un radiateur passé en basse température.** Fiche : 1 500 W au régime
75/65/20 °C, exposant 1,3. On cherche ce qu'il donne avec une pompe à chaleur
(départ 55 °C ou moins) :

.. code-block:: python

   from Building.emetteur import RadiateurEauChaude, ResistanceElectrique

   # fiche : 1 500 W au régime 75/65/20 °C, exposant n = 1,3
   fiche = dict(puissance_nominale_W=1500, t_depart_nom_C=75, t_retour_nom_C=65,
                t_ambiante_nom_C=20, exposant_n=1.3)

   r = RadiateurEauChaude(**fiche, t_depart_C=55, debit_m3h=0.06, t_ambiante_C=20, besoin_W=800)
   r.calculer()
   print(f"départ 55 °C, 60 l/h : capacité {r.capacite_W:.0f} W, retour {r.t_retour_calcule_C:.1f} °C, "
         f"fourni {r.puissance_chauffage_W:.0f} W, charge {r.taux_charge:.2f}")

   for depart in (75, 65, 55, 45, 40):
       r = RadiateurEauChaude(**fiche, t_depart_C=depart, t_retour_C=depart - 10, t_ambiante_C=20)
       print(f"régime {depart}/{depart - 10} °C : {r.calculer():5.0f} W, "
             f"à retour 5 K plus bas : {r.puissance_a(depart - 15):5.0f} W")

   e = ResistanceElectrique(puissance_nominale_W=2000, besoin_W=2500)
   e.calculer()
   print(f"résistance 2 kW, besoin 2,5 kW : {e.puissance_chauffage_W:.0f} W, charge {e.taux_charge:.2f}")

Sortie réelle :

.. code-block:: text

   départ 55 °C, 60 l/h : capacité 749 W, retour 44.1 °C, fourni 749 W, charge 1.00
   régime 75/65 °C :  1500 W, à retour 5 K plus bas :  1394 W
   régime 65/55 °C :  1120 W, à retour 5 K plus bas :  1018 W
   régime 55/45 °C :   766 W, à retour 5 K plus bas :   670 W
   régime 45/35 °C :   445 W, à retour 5 K plus bas :   353 W
   régime 40/30 °C :   299 W, à retour 5 K plus bas :   206 W
   résistance 2 kW, besoin 2,5 kW : 2000 W, charge 1.00

**Lecture.** À 55 °C de départ et 60 l/h, le radiateur ne donne que 749 W, la
moitié de sa fiche : un besoin de 800 W n'est pas tenu (charge 1,00). À 45/35 °C,
il reste 445 W, soit 30 %. Un retour plus froid de 5 K coûte 7 à 31 % : plus le
régime est bas, plus le retour pèse. Pour passer un réseau en basse température,
comptez les radiateurs à ajouter avec ``puissance_a``, retour par retour.

**Relier le radiateur au réseau d'eau.** ``alimenter`` lit le départ et le débit sur un ``FluidPort`` ; ``retour`` rend l'eau
sortante, refroidie de la puissance émise :

.. code-block:: python

   from Building.emetteur import RadiateurEauChaude
   from ThermodynamicCycles.FluidPort.FluidPort import FluidPort

   eau = FluidPort("water", P=2e5, T=273.15 + 70, F=0.05)
   r = RadiateurEauChaude(puissance_nominale_W=2000, t_depart_nom_C=75, t_retour_nom_C=65, t_ambiante_nom_C=20,
                          exposant_n=1.3, t_depart_C=70, debit_m3h=1, t_ambiante_C=20).alimenter(eau)
   r.calculer()
   print("émis  :", round(r.puissance_chauffage_W, 1), "W")
   print("retour :", round(r.retour().T - 273.15, 2), "°C")

Sortie réelle :

.. code-block:: text

   émis  : 1782.7 W
   retour : 61.49 °C

Dans PyqtSimulator, le nœud « Émetteur de chauffage » a les mêmes raccords (version 202612241800).

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Paramètre
     - Ce qu'il change
   * - ``puissance_nominale_W``, ``t_depart_nom_C``, ``t_retour_nom_C``, ``t_ambiante_nom_C``
     - Point de la fiche du constructeur, par exemple 75/65/20 °C.
   * - ``exposant_n``
     - Exposant de la fiche. Sans fiche, 1,3 retrouve la table 2 d'ASHRAE pour un radiateur.
   * - ``t_retour_C`` **ou** ``debit_m3h``
     - L'un ou l'autre. Avec le débit, le retour est calculé par le bilan de l'eau.
   * - ``t_ambiante_C``
     - Température de la zone : le signal ``t_zone_C`` du bâtiment.
   * - ``besoin_W``
     - Plafonne la puissance fournie. Vide : l'émetteur donne sa capacité.

**Cas refusés.**

.. code-block:: python

   essais = {
       "départ 18 °C, pièce à 20 °C": lambda: RadiateurEauChaude(**fiche, t_depart_C=18, t_retour_C=16).calculer(),
       "retour ET débit donnés": lambda: RadiateurEauChaude(**fiche, t_depart_C=55, t_retour_C=45, debit_m3h=0.06),
       "exposant oublié": lambda: RadiateurEauChaude(**{**fiche, "exposant_n": 0}, t_depart_C=55, t_retour_C=45),
       "retour plus chaud que le départ": lambda: RadiateurEauChaude(**fiche, t_depart_C=50, t_retour_C=60).calculer(),
   }
   for nom, essai in essais.items():
       try:
           print(f"{nom} : accepté, {essai():.0f} W")
       except ValueError as err:
           print(f"{nom} : refusé : {err}")

Sortie réelle :

.. code-block:: text

   départ 18 °C, pièce à 20 °C : refusé : depart 18.0 degC pas plus chaud que l'ambiance 20.0 degC
   retour ET débit donnés : refusé : donner SOIT la temperature de retour, SOIT le debit d'eau
   exposant oublié : refusé : exposant n a saisir (fiche constructeur) : 0
   retour plus chaud que le départ : accepté, 939 W

**Pièges.**

* **Retour plus chaud que le départ : accepté.** Le calcul rend 939 W au lieu de
  refuser. Vérifiez vos saisies. Signalé à la bibliothèque.
* **Pas de régime sous l'ambiance.** Un départ à 35 °C avec un retour 15 K plus bas
  (20 °C dans une pièce à 20 °C) lève une erreur : il n'y a plus d'écart
  logarithmique.
* **Validation partielle.** La loi suit ASHRAE HVAC Systems and Equipment 2024,
  ch. 36, éq. (1) p. 36.3 et table 2 p. 36.4 (27 facteurs retrouvés à 0,013 près
  avec n = 1,3). L'écart logarithmique, départ différent du retour, n'a pas de
  valeur publiée détenue : la norme EN 442-2 manque.
* **Résistance électrique** : validée sur Çengel & Ghajar 2015, exemple 1-5
  p. 19-20 (1 689,6 W, 16,9 kWh en 10 h).

.. _batiment_noeud_pyqt:

Le nœud PyqtSimulator
---------------------

Le nœud **« Volume de bâtiment »** (op. 995) porte le même modèle dans
PyqtSimulator, et publie ses résultats comme **signaux** : de quoi les brancher
sur un afficheur, une régulation ou une CTA.

Au-delà de ces signaux, il expose **deux ports fluides d'air** :

* **entrée 0** — air neuf soufflé dans la zone (venu de la CTA) ;
* **sortie 0** — air extrait, à la **température de zone**.

L'air extrait conserve le débit massique de l'air entrant (la zone ne crée pas
d'air) et l'humidité absolue de l'air neuf : le volume ne modélise ni
l'humidité des occupants ni la condensation.

.. list-table::
   :header-rows: 1
   :widths: 45 55

   * - Champ
     - Rôle
   * - Volume intérieur V (m³)
     - Capacité thermique de l'air
   * - Température extérieure (°C)
     - Ambiance de calcul
   * - UA de l'enveloppe (W/K)
     - Conductance globale ; ou chaîne d'éléments
   * - Renouvellement d'air (m³/h)
     - Infiltrations + air neuf
   * - Consigne de chauffage (°C)
     - Température à tenir
   * - Apports internes (W)
     - Occupants, éclairage, procédés
   * - Température / débit de soufflage CTA
     - Repli quand aucun air n'est câblé (0 m³/h = pas de CTA)

Signaux publiés : ``besoin_chauffage_W``, ``t_zone_C``, ``pertes_enveloppe_W``,
``pertes_renouv_W``, ``capacite_J_K``, ``apports_internes_W``. Les signaux
**entrants** sont acceptés : on peut piloter la température extérieure par une
station météo ou la consigne par un régulateur.

Une scène d'exemple est livrée : **File > Exemples > 4 - Composants et utilités
> Volume de batiment - CTA et echangeur EC**. Elle enchaîne CTA à récupération,
batterie à eau chaude et volume. Résultats, variantes et pièges :
:doc:`../interface/scenes/volume_de_batiment_cta_et_echangeur_ec`.

.. note::

   **Version 202612100009 et suivantes.** Un volume sans air raccordé est calculé
   par « Simuler » ; avant, il ne l'était pas. En année horaire, si le signal
   ``t_ext_horaire_C`` n'est pas relié, la scène est en échec et le message dit
   quoi relier ; avant, elle s'affichait convergée sans aucun besoin.

Aller plus loin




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

   17390.26464023807 80960000.0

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

   L'ancien emplacement `AHU.Building.BuildingRC` reste valable : c'est un
   **alias**, le même objet et non une copie. Le chemin à utiliser est
   `Building.BuildingRC`.

Variante : jouer sur la consigne, le renouvellement et les apports
------------------------------------------------------------------

Le cas de base (300 m³, UA 45 W/K, −5 °C, consigne 20 °C) demande **1 125 W**.
Les trois variantes ci-dessous montrent où va cette puissance — exécutées, pas
recopiées :

.. code-block:: python

   # variante : consigne, renouvellement d'air, apports internes
   from Building.BuildingRC import BuildingRC

   base = dict(volume_m3=300, t_ext_C=-5, ua_enveloppe_W_K=45,
               debit_renouv_m3h=0, t_consigne_C=20, apports_internes_W=0)

   print("base          :", BuildingRC(**base).besoin_chauffage())

   print("consigne 18   :", BuildingRC(**dict(base, t_consigne_C=18)).besoin_chauffage())

   renouv = dict(base, debit_renouv_m3h=900)
   print("900 m3/h      :", round(BuildingRC(**renouv).besoin_chauffage(), 1))

   apports = dict(base, apports_internes_W=600)
   print("apports 600 W :", BuildingRC(**apports).besoin_chauffage())

   print("capacite air  :", BuildingRC(**base).capacite_J_K)

Sortie réelle :

.. code-block:: text

   base          : 1125.0
   consigne 18   : 1035.0
   900 m3/h      : 9399.1
   apports 600 W : 525.0
   capacite air  : 363006.0

**Lecture des quatre chiffres.** Baisser la consigne de 2 K retire **90 W**
(2 × UA = 2 × 45) : c'est le levier le moins coûteux et le mieux prévisible.
Passer de 0 à **900 m³/h** (3 renouvellements par heure) multiplie le besoin par
**8,4** : 900 m³/h × 0,34 W/K par m³/h ≈ 306 W/K, soit près de sept fois
l'enveloppe — le renouvellement domine tout le reste dès qu'il existe. Enfin,
600 W d'apports internes retirent 600 W au besoin (1 125 → **525 W**) : **le
besoin est affine en chacune de ces entrées, sans couplage caché.**

.. warning::

   La variante « apports internes » montre aussi la limite du modèle : au-delà du
   besoin, ``besoin_chauffage()`` devient **négatif**. C'est un besoin de froid
   (à traiter par ``simuler_annee`` en froid idéal), pas une erreur de calcul —
   et le modèle ne le signale pas comme tel.

.. seealso::

   :ref:`batiment_noeud_pyqt` — le nœud ``PyqtSimulator`` *Volume de bâtiment*,
   qui expose des **ports d'air** (entrée d'air neuf, sortie d'air extrait).

   :doc:`../008-meteo/index` — ``Building.meteo.TemperatureExterieure``, l'année
   horaire synthétique qui fournit ``T_ext`` au pas horaire.

.. admonition:: Validation : BESTEST (Judkoff & Neymark 1995), cas 600 à 920
   :class: validation

   **Source** : R. Judkoff et J. Neymark, *IEA BESTEST*, NREL/TP-472-6231
   (1995), partie III p. 3-2 à 3-4 : fourchette des résultats de huit
   logiciels de référence. ⚠️ Le rapport n'est pas dans la bibliothèque : les
   fourchettes ci-dessous sont celles transcrites par la bibliothèque dans
   ``test/Building/test_buildingrc_litterature.py``, non relues par la doc.
   **Montage** : ``test/Building/validation_bestest.py`` de la bibliothèque
   (bâtiment léger 600/620, lourd 900/920, météo DRYCOLD de Denver), rejoué
   le 09/12/2026 sur la version 52a74ab0.

   .. list-table::
      :header-rows: 1

      * - Cas
        - Chauffage (MWh)
        - Froid (MWh)
        - Pointe chaud (kW)
        - Pointe froid (kW)
      * - 600 léger
        - 4,624 (4,296-5,709)
        - 6,903 (6,137-7,964)
        - 3,828 (3,437-4,354)
        - 6,384 (5,965-6,812)
      * - 620 léger, vitrage E/O
        - 4,850 (4,613-5,944)
        - 4,315 (3,417-5,004)
        - 3,835 (3,591-4,379)
        - 3,939 (3,634-5,096)
      * - 900 lourd
        - 1,388 (1,170-2,041)
        - 2,800 (2,132-3,415)
        - 3,373 (2,850-3,797)
        - 3,477 (2,888-3,567)
      * - 920 lourd, vitrage E/O
        - 3,442 (3,313-4,300)
        - 2,720 (1,840-3,092)
        - 3,601 (3,308-4,061)
        - 2,968 (2,385-3,505)

   **Ce que disent les chiffres.** Les 16 besoins et pointes sont dans la
   fourchette des huit logiciels. Écarts documentés par la bibliothèque : la
   différence de chauffage 920 − 900 est 0,016 MWh sous la fourchette, et la
   température moyenne en évolution libre (600FF, 900FF) la dépasse
   d'environ 0,2 K.

   **Conclusion.** Validé contre BESTEST pour l'enveloppe orientée (parois,
   fenêtres, soleil). Non couverts : brise-soleil (610, 630…), réduit et
   ventilation de nuit (640, 650…). Autres confrontations de la
   bibliothèque, non rejouées ici : Wang & Xu 2006 (flux d'un mur à 1,85 %
   des CTF) et Vivian et al. 2017 (froid sous-estimé de 50 à 60 % à Vienne
   et Helsinki, écart non résolu).
