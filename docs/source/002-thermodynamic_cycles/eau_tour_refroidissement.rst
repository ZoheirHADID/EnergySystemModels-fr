.. _eau-tour-refroidissement:

Eau d'une tour de refroidissement : appoint, purge et cycles
============================================================

Pour chiffrer l'eau d'une tour et le gain d'un meilleur traitement : indiquez la chaleur rejetée (ou l'évaporation mesurée)
et les cycles de concentration. ``CoolingTowerWaterBalance`` donne l'évaporation, la purge, l'appoint et, avec les prix,
le coût annuel.

.. math::

   E = \frac{x\,\dot Q}{\rho\,L_v}, \qquad
   \text{purge} + \text{entraînement} = \frac{E}{C - 1}, \qquad
   \text{appoint} = \frac{E\,C}{C - 1}

``C`` est le rapport des teneurs en sels : eau en circulation sur eau d'appoint. ``x`` est la part de la chaleur évacuée par
évaporation. L'entraînement (gouttelettes emportées) sort des sels comme la purge : il en est déduit.

Pour la température d'eau froide et la taille de la tour, voir :doc:`ejecteur_tour_refroidissement`.

Premier calcul : 440 kW rejetés
-------------------------------

.. code-block:: python

    from ThermodynamicCycles.CoolingTower.CoolingTowerWaterBalance import Object as EauTour

    # Doty (2016), p. 681 du PDF : 1,5 MMBtu/h rejetés, 4 cycles
    tour = EauTour()
    tour.heat_rejected_kW = 439.607    # 1,5 MMBtu/h
    tour.cycles = 4
    tour.calculate()
    print(f"Évaporation {tour.evaporation:.3f} m³/h, purge {tour.blowdown:.3f}, appoint {tour.makeup:.3f}")

    # Même cas avec l'évaporation arrondie du livre : 3 gal/min
    livre = EauTour()
    livre.evaporation_input = 3 * 0.2271247
    livre.cycles = 4
    livre.calculate()
    print(f"Évaporation du livre : appoint {livre.makeup:.3f} m³/h")

Sortie réelle :

.. code-block:: text

   Évaporation 0.654 m³/h, purge 0.218, appoint 0.872
   Évaporation du livre : appoint 0.908 m³/h

Le livre publie 3 gal/min évaporés, 1,0 de purge et 4,0 d'appoint, soit 0,908 m³/h. Il prend 1 000 Btu/lb de chaleur latente ; à
30 °C elle vaut 1 045 Btu/lb, d'où 4 % d'eau en moins dans le premier calcul.

Partir des analyses d'eau
-------------------------

Si vous ne connaissez pas les cycles, saisissez les deux teneurs en sels et laissez ``cycles`` vide. Les deux saisies ensemble
sont refusées.

.. code-block:: python

    # Doty (2016), p. 719 du PDF : 1 000 gal/h évaporés, 1 000 mg/L admis dans la tour
    GAL = 0.003785411784               # m³
    for nom, sels in (("eau potable", 200), ("eau brute", 400)):
        t = EauTour()
        t.evaporation_input = 1000 * GAL
        t.tds_makeup, t.tds_limit = sels, 1000
        t.calculate()
        print(f"{nom} : {t.cycles_used:.1f} cycles, purge {t.blowdown / GAL:.0f} gal/h, "
              f"appoint {t.makeup / GAL:.0f} gal/h ({t.makeup:.2f} m³/h)")

Sortie réelle :

.. code-block:: text

   eau potable : 5.0 cycles, purge 250 gal/h, appoint 1250 gal/h (4.73 m³/h)
   eau brute : 2.5 cycles, purge 667 gal/h, appoint 1667 gal/h (6.31 m³/h)

Le livre publie 250 et 667 gal/h de purge, 1 250 et 1 667 gal/h d'appoint. L'eau deux fois plus salée demande un tiers
d'appoint en plus.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 32 14 54

   * - Attribut
     - Défaut
     - Rôle
   * - ``heat_rejected_kW``
     - vide
     - Chaleur rejetée en kW : froid produit + puissance des compresseurs
   * - ``evaporation_input``
     - vide
     - Ou évaporation mesurée, en m³/h ; l'une ou l'autre
   * - ``latent_share``
     - 1,0
     - Part évacuée par évaporation ; 1 majore l'eau consommée
   * - ``T_water_C``
     - 30 °C
     - Température de l'eau, pour la chaleur latente
   * - ``cycles``
     - vide
     - Cycles de concentration, supérieurs à 1
   * - ``tds_makeup``, ``tds_limit``
     - vide
     - Ou sels de l'appoint et sels admis en circulation, en mg/L
   * - ``cycles_after``
     - vide
     - Cycles après l'action ; vide = pas de comparaison
   * - ``circulation``, ``drift_pct``
     - vide, 0 %
     - Débit en circulation (m³/h) et part emportée en gouttelettes (donnée du constructeur)
   * - ``hours``
     - vide
     - Heures de marche par an ; vide = pas de bilan annuel
   * - ``water_price``, ``treatment_price``
     - vide
     - Prix de l'eau et du traitement, par m³ d'appoint
   * - ``treatment_price_after``
     - vide
     - Prix du traitement après l'action ; vide = inchangé
   * - ``sewer_price``
     - vide
     - Prix du rejet, par m³ de purge
   * - ``currency``
     - vide
     - Libellé seulement : aucune conversion

Variante : la même tour passe de 3 à 4, 5, 6 puis 8 cycles. Le gain diminue à chaque cycle ajouté.

.. code-block:: python

    # variante : gain annuel selon les cycles obtenus par un meilleur traitement
    for cycles in (4, 5, 6, 8):
        essai = EauTour()
        essai.heat_rejected_kW, essai.latent_share = 2000, 0.85
        essai.cycles, essai.cycles_after = 3, cycles
        essai.circulation, essai.drift_pct = 340, 0.005
        essai.hours = 4000
        essai.water_price, essai.sewer_price, essai.treatment_price = 2.0, 1.5, 0.3
        essai.calculate()
        print(f"{cycles} cycles : appoint {essai.makeup_after:.2f} m³/h, {essai.water_saved_pct:.1f} % en moins, "
              f"{essai.annual_water_saved:.0f} m³/an, {essai.annual_gain:.0f} EUR/an")

Sortie réelle :

.. code-block:: text

   4 cycles : appoint 3.37 m³/h, 11.1 % en moins, 1686 m³/an, 6409 EUR/an
   5 cycles : appoint 3.16 m³/h, 16.7 % en moins, 2530 m³/an, 9613 EUR/an
   6 cycles : appoint 3.04 m³/h, 20.0 % en moins, 3036 m³/an, 11536 EUR/an
   8 cycles : appoint 2.89 m³/h, 23.8 % en moins, 3614 m³/an, 13733 EUR/an

Les prix sont des valeurs d'exemple : remplacez-les par ceux de votre facture d'eau. Si le traitement coûte plus cher après
l'action, saisissez son nouveau prix dans ``treatment_price_after`` : le surcoût est déduit du gain.

Limites
-------

- **Cycles possibles non calculés.** Ils dépendent de l'eau, du traitement et des matériaux : demandez-les au traiteur d'eau.
- **Toute la chaleur en évaporation par défaut.** L'air froid emporte aussi de la chaleur sensible : baissez ``latent_share`` si
  vous connaissez cette part.
- **Régime permanent**, sels non précipités, ni fuite ni débordement. Un appoint mesuré bien plus fort que le calcul
  signale une fuite, un flotteur mal réglé ou une purge trop ouverte.
- **Entraînement trop fort refusé** : s'il sort déjà plus de sels que la purge, le message donne le nombre de cycles
  possible.

Dans PyqtSimulator et sur le site
---------------------------------

Nœud « Eau d'une tour de refroidissement » (842). Scène « Audit - charge d'un moteur et eau de tour », dans
**Exemples > 10 - Audit, comptage et tarifs > Économies : moteurs, pompes et électricité**.
Elle rejoue les deux cas de Doty ci-dessus et le passage de 2 à 4 cycles d'Ashok Kumar.

.. warning::

   Ashok Kumar (2023, p. 95 du PDF) annonce 38 m³/h d'économie, soit 50 %, en passant de 2 à 4 cycles avec 76 m³/h
   d'appoint. Le bilan de sels donne 25,3 m³/h, soit 33 %. Les 50 % ne seraient justes qu'en partant de 1,6 cycle.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 46 18 18 18

   * - Cas (pages du PDF de Doty)
     - Calculé
     - Publié
     - Écart
   * - p. 681, évaporation de 3 gal/min : appoint
     - 4,00 gal/min
     - 4,0 gal/min
     - nul
   * - p. 647, tableau 22-5 : purge pour 2 à 12 cycles
     - 11 lignes
     - 11 lignes
     - au dernier chiffre imprimé
   * - p. 649, tableau 22-6 : baisse de l'appoint
     - 33 couples
     - 33 couples
     - au dernier chiffre imprimé
   * - p. 719, eau brute : appoint
     - 1 667 gal/h
     - 1 667 gal/h
     - < 0,1 %
   * - p. 720, 9 352 kgal évaporés par an : purge
     - 2 338 kgal
     - 2 338 kgal
     - nul

- **S. Doty**, *Commercial Energy Auditing Reference Handbook*, 3e éd., The Fairmont Press, 2016,
  ch. 22, p. 645 à 649, 681, 719 et 720 du PDF.
- **L. Ashok Kumar**, *Energy Audit and Management*, CRC Press, 2023, § 2.10.1, p. 94-95 du PDF.
- Test : ``test/Reference/test_vb164_mesures_audit.py``.

L'entraînement et les coûts sont vérifiés par bilan (sels entrants = sels sortants), pas par un cas publié.

Voir aussi
----------

- :doc:`ejecteur_tour_refroidissement` — thermique de la tour, méthode de Merkel ;
- :doc:`free_cooling_eau` — produire l'eau glacée avec la tour, groupe froid arrêté ;
- :doc:`../010-achat-energie/rentabilite_actions` — VAN et TRI à partir du gain annuel.
