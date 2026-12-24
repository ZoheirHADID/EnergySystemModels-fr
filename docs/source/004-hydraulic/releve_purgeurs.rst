.. _releve-purgeurs:

Relevé de purgeurs : vapeur perdue et économie après réparation
===============================================================

Vous avez contrôlé les purgeurs un par un ? Donnez une ligne par purgeur : diamètre, pressions, état, service, heures.
``ThermodynamicCycles.Hydraulic.SteamTrapSurvey`` rend la vapeur perdue par chacun, le total, la chaleur perdue, le combustible
économisé après réparation et le purgeur qui perd le plus.

Deux méthodes, au choix (``method``) :

.. math::

   L = \frac{F_T \, F_S \, C_V \, h \, \sqrt{P_e^2 - P_s^2}}{150}, \qquad C_V = 3{,}43 \, D^2
   \qquad \text{(« bref », défaut)}

.. math::

   L = F_T \, C_d \, \frac{\pi D^2}{4} \, G \, h \qquad \text{(« isentropique »)}

- ``bref`` : ``L`` en t/an, pressions en atmosphères absolues, ``D`` en cm, ``h`` en heures par an ;
- ``isentropique`` : ``G`` est le débit surfacique de la détente isentropique de la vapeur saturée (CoolProp) ; ``Cd`` est à
  donner.

.. list-table::
   :header-rows: 1
   :widths: 30 20 50

   * - État
     - *F*\ :sub:`T`
     - Compté comme à réparer
   * - ``soufflage``
     - 1
     - oui
   * - ``fuite``
     - 0,25
     - oui
   * - ``cycle_rapide``
     - 0,20
     - oui
   * - ``bouche``, ``noye``
     - 0
     - oui : pas de vapeur perdue, mais purgeur défaillant
   * - ``ok``, ``hors_service``, ``non_teste``
     - 0
     - non

Service (*F*\ :sub:`S`, méthode ``bref``) : ``procede`` 0,9, ``tracage`` 1,4, ``vapeur`` 2,1 (ligne sans condensat).

Premier calcul : un purgeur qui fuit
------------------------------------

.. code-block:: python

    from ThermodynamicCycles.Hydraulic import SteamTrapSurvey

    ATM = 1.01325                       # bar

    # BREF ENE (2009), p. 157 : purgeur de 1,5 cm qui fuit, sur un procédé, 16 -> 1 atm, 6000 h/an
    releve = SteamTrapSurvey.Object()
    releve.traps = [('P1', 15, 16 * ATM, ATM, 'fuite', 'procede', 6000)]
    releve.eta_boiler = 0.85
    releve.calculate()
    print(f"Vapeur perdue : {releve.steam_lost:.0f} t/an")
    print(f"Chaleur perdue : {releve.heat_lost:.0f} GJ/an")
    print(f"Combustible économisé après réparation : {releve.fuel_saved:.0f} GJ/an")

Sortie réelle :

.. code-block:: text

   Vapeur perdue : 1109 t/an
   Chaleur perdue : 3028 GJ/an
   Combustible économisé après réparation : 3562 GJ/an

Le document publie 1 110 t/an. La chaleur et le combustible ne sont pas publiés : le rendement de 85 % est une valeur d'exemple.

Chaque ligne de ``traps`` : (repère, diamètre en **mm**, pression amont en **bar absolus**, pression aval en bar absolus, état,
service, heures par an).

Un relevé de plusieurs purgeurs
-------------------------------

.. code-block:: python

    # valeurs d'exemple : cinq purgeurs de 5 mm à 8 bar absolus, 8000 h/an
    releve.traps = [
        ('A', 5, 8, 1.013, 'ok', 'procede', 8000),
        ('B', 5, 8, 1.013, 'fuite', 'tracage', 8000),
        ('C', 5, 8, 1.013, 'soufflage', 'tracage', 8000),
        ('D', 5, 8, 1.013, 'bouche', 'tracage', 8000),
        ('E', 5, 8, 1.013, 'non_teste', 'tracage', 8000),
    ]
    releve.calculate()
    print(f"{releve.n_traps} purgeurs relevés, {releve.n_faulty} à réparer, {releve.n_untested} non testé(s)")
    for repere, perte in releve.losses.items():
        print(f"  {repere} : {perte:.0f} t/an")
    print(f"Total : {releve.steam_lost:.0f} t/an, {releve.fuel_saved:.0f} GJ/an de combustible ; le pire : {releve.worst}")

Sortie réelle :

.. code-block:: text

   5 purgeurs relevés, 3 à réparer, 1 non testé(s)
     A : 0 t/an
     B : 125 t/an
     C : 501 t/an
     D : 0 t/an
     E : 0 t/an
   Total : 627 t/an, 1995 GJ/an de combustible ; le pire : C

Le purgeur bouché ``D`` ne perd pas de vapeur, mais il est compté dans les trois à réparer. Le purgeur non testé ``E`` compte
pour zéro : la perte réelle du parc peut être plus forte.

Variante : la détente isentropique
----------------------------------

.. code-block:: python

    # variante : le même relevé par la détente isentropique, orifice à Cd = 0,8
    releve.method = 'isentropique'
    releve.Cd = 0.8
    releve.calculate()
    for repere, perte in releve.losses.items():
        print(f"  {repere} : {perte:.0f} t/an")
    print(f"Total : {releve.steam_lost:.0f} t/an, {releve.fuel_saved:.0f} GJ/an de combustible")

Sortie réelle :

.. code-block:: text

     A : 0 t/an
     B : 131 t/an
     C : 526 t/an
     D : 0 t/an
     E : 0 t/an
   Total : 657 t/an, 2091 GJ/an de combustible

Cette méthode ignore le service : *F*\ :sub:`S` n'entre que dans l'équation du BREF. Prenez-la quand le diamètre de l'orifice
est connu ; ``Cd`` = 0,8 est ici une valeur d'exemple.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 22 10 12 56

   * - Attribut
     - Unité
     - Défaut
     - Rôle
   * - ``traps``
     - —
     - liste vide
     - Une ligne par purgeur : (repère, D mm, P amont bar abs, P aval bar abs, état, service, h/an)
   * - ``method``
     - —
     - ``bref``
     - Débit de vapeur perdue : ``bref`` ou ``isentropique``
   * - ``Cd``
     - —
     - vide
     - Coefficient de débit, méthode ``isentropique`` ; à donner
   * - ``T_makeup_degC``
     - °C
     - 15
     - Température de l'eau d'appoint
   * - ``eta_boiler``
     - —
     - vide
     - Rendement de la chaudière ; à donner

Résultats : ``n_traps``, ``n_faulty``, ``n_untested``, ``steam_lost`` (t/an), ``heat_lost`` (GJ/an), ``fuel_saved`` (GJ/an),
``worst`` (repère), et le dictionnaire ``losses`` (t/an par repère).

Refus, avec le repère du purgeur dans le message : état ou service inconnu, repère en double, ligne incomplète, pression amont
inférieure à l'aval, durée au-delà de 8 784 h.

Limites
-------

- **Éq. 3.5 du BREF : ordre de grandeur.** Elle ne vérifie pas le régime critique.
- **Les deux méthodes ne se comparent pas terme à terme** : *F*\ :sub:`S` porte à la fois la section réelle et le condensat.
- **Relevé réel seulement** : la classe ne fait pas d'estimation statistique d'un parc non relevé.
- **Purgeur dans un réseau** : employez ``SteamTrap`` (:ref:`purgeur_vapeur`), qui est raccordé à la ligne.

Dans PyqtSimulator et sur le site
---------------------------------

Nœud « Relevé de purgeurs » (492) : autonome, ni entrée ni sortie. Le champ ``traps`` reçoit la liste des lignes.

Scène « Vapeur - purge, condensats, purgeurs et vannes nues (BREF 2009) », dans
**Exemples > 4 - Chaufferie, vapeur et combustion > Réseau de vapeur et condensats** : le purgeur de 1,5 cm du BREF.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 46 20 20 14

   * - Cas
     - Publié
     - Calculé
     - Écart
   * - BREF ENE 2009, p. 157 : *C*\ :sub:`V` pour D = 1,5 cm
     - 7,72
     - 7,72
     - nul
   * - BREF, p. 157 : fuite, procédé, 6 000 h, 16 → 1 atm
     - 1 110 t/an
     - 1 109 t/an
     - −0,1 %
   * - BREF, p. 157 : le même en soufflage (66 570 EUR à 15 EUR/t)
     - 4 438 t/an
     - 4 437 t/an
     - nul

Méthode ``isentropique`` contre la Table 3.12 du BREF, p. 155 (kg/h à 7, 10 et 20 bar effectifs), calcul avec ``Cd`` = 1 :

.. list-table::
   :header-rows: 1
   :widths: 16 28 28 28

   * - Orifice
     - Publié (kg/h)
     - Calculé, ``Cd`` = 1 (kg/h)
     - ``Cd`` qui redonne l'imprimé
   * - 3 mm
     - 24 ; 34,4 ; 65,8
     - 29,6 ; 40,4 ; 76,0
     - 0,81 à 0,87
   * - 4 mm
     - 54 ; 77 ; 148
     - 52,6 ; 71,8 ; 135,2
     - 1,03 à 1,10
   * - 6 mm
     - 96 ; 137 ; 263
     - 118,4 ; 161,5 ; 304,1
     - 0,81 à 0,86
   * - 8 mm
     - 215 ; 309 ; 591
     - 210,6 ; 287,1 ; 540,6
     - 1,02 à 1,09

- **Commission européenne**, *Reference Document on Best Available Techniques for Energy Efficiency* (BREF ENE), 2009,
  § 3.2.12, éq. 3.5 et Tables 3.12 à 3.15, p. 155 à 157.
- Tests : ``test/Reference/test_vb154_steam_savings.py``.

.. warning::

   - Table 3.12 du BREF : elle n'est pas proportionnelle à D² d'une ligne à l'autre. Aucun ``Cd`` unique ne la reproduit à mieux
     que 15 %.
   - Le BREF appelle ``D`` « rayon » p. 157, mais son exemple (*C*\ :sub:`V` = 7,72 pour 1,5) l'emploie comme un diamètre. La
     classe prend un diamètre.

Voir aussi
----------

- :ref:`purgeur_vapeur` : le purgeur en ligne dans un réseau ;
- :doc:`../002-thermodynamic_cycles/purge_condensats_economies` : purge de chaudière et retour de condensats ;
- :doc:`../001-heat_transfer/vannes_brides_nues` : vannes et brides nues ;
- :doc:`../010-achat-energie/rentabilite_actions` : VAN et TRI de la réparation.
