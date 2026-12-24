.. _degres-jours-mensuels:

Degrés-jours à n'importe quelle base, depuis des moyennes mensuelles
====================================================================

Votre station publie des degrés-jours à 18 °C, et votre bâtiment équilibre à 14 °C ? Donnez la température moyenne et
l'écart-type de chaque mois. ``Building.MonthlyDegreeDays`` calcule les degrés-jours de chauffage et de froid à la base voulue.

.. math::

   DJ = N \, s \left[ Z \, F(Z) + f(Z) \right], \qquad Z = \frac{T_b - T}{s}

- ``N`` : jours du mois ; ``T`` : température moyenne du mois ;
- ``s`` : écart-type des températures moyennes **journalières** ;
- ``f`` et ``F`` : densité et fonction de répartition de la loi normale. Pour le froid, ``Z`` change de signe.

Premier calcul : un mois
------------------------

.. code-block:: python

    from Building.MonthlyDegreeDays import Object as DegresJoursMensuels

    # ASHRAE Fundamentals 2021, ch. 14, exemple 10 : Atlanta, octobre
    octobre = DegresJoursMensuels()
    octobre.T_mean_C = [17.5]
    octobre.sd_C = 3.93
    octobre.days = [31]
    octobre.base_heating_C = 15
    octobre.calculate()
    print(f"Chauffage : {octobre.hdd:.1f} K.j")
    print(f"Froid : {octobre.cdd:.1f} K.j")

Sortie réelle :

.. code-block:: text

   Chauffage : 19.4 K.j
   Froid : 96.9 K.j

L'ASHRAE publie 19,4 et 96,9 K.j. La moyenne du mois, 17,5 °C, dépasse la base ; il reste pourtant 19,4 K.j de chauffage, ceux
des jours froids. Une moyenne seule ne les voit pas.

Une année, et la table pour le chauffage
----------------------------------------

``bases_C`` demande une table. ``Building.DegreeDayHeating`` la lit et recalcule la base du bâtiment avant et après travaux.

.. code-block:: python

    from Building.DegreeDayHeating import Object as Chauffage

    annee = DegresJoursMensuels()
    annee.T_mean_C = [3, 4, 8, 11, 15, 18, 20, 20, 17, 12, 7, 4]    # climat d'exemple
    annee.sd_C = 3.0                                                # une valeur : la même pour tous les mois
    annee.base_heating_C = 18
    annee.bases_C = list(range(10, 21))
    annee.calculate()
    print(f"Base 18 °C : {annee.hdd:.0f} K.j ; base 15 °C : {annee.table[15]:.0f} K.j")

    maison = Chauffage()
    maison.heat_loss_W_K, maison.heat_loss_after_W_K = 200, 120     # isolation
    maison.T_in_C, maison.gains_kW, maison.efficiency = 20, 0.6, 0.90
    maison.degree_days_table = annee.table
    maison.calculate()
    print(f"Avant : base {maison.balance_temperature:.0f} °C, {maison.annual_use:.0f} kWh/an")
    print(f"Après : base {maison.balance_temperature_after:.0f} °C, {maison.annual_use_after:.0f} kWh/an")

Sortie réelle :

.. code-block:: text

   Base 18 °C : 2546 K.j ; base 15 °C : 1765 K.j
   Avant : base 17 °C, 12096 kWh/an
   Après : base 15 °C, 5648 kWh/an

Trouver l'écart-type
--------------------

Prenez-le dans les données de la station. À défaut, calculez-le sur des moyennes **journalières** : des températures horaires
y ajouteraient l'écart entre le jour et la nuit.

.. code-block:: python

    from Building.MonthlyDegreeDays import monthly_statistics

    moyennes_journalieres = [9.1, 11.4, 14.0, 12.2, 8.7, 6.9, 10.3, 13.5, 15.1, 11.8]    # tout le mois, plusieurs années
    T, s = monthly_statistics(moyennes_journalieres)
    print(f"moyenne {T:.2f} °C, écart-type {s:.2f} K")

Sortie réelle :

.. code-block:: text

   moyenne 11.30 °C, écart-type 2.57 K

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 30 14 56

   * - Attribut
     - Défaut
     - Rôle
   * - ``T_mean_C``
     - vide
     - Températures moyennes, une par mois, 12 au plus
   * - ``sd_C``
     - vide
     - Écart-type : une liste ou une valeur commune. Aucun n'est supposé
   * - ``days``
     - vide
     - Jours de chaque mois ; vide = calendrier, avec 12 mois
   * - ``base_heating_C``
     - 18
     - Base de chauffage
   * - ``base_cooling_C``
     - vide
     - Base de froid ; vide = la même
   * - ``bases_C``
     - vide
     - Bases de la table ; elles doivent encadrer la base du bâtiment, avant et après

Variante : ce que change l'écart-type, sur le mois d'octobre d'Atlanta.

.. code-block:: python

    # variante : écart-type
    for s in (0, 2, 3.93, 6):
        octobre.sd_C = s
        octobre.calculate()
        print(f"écart-type {s} K : chauffage {octobre.hdd:.1f} K.j, froid {octobre.cdd:.1f} K.j")

Sortie réelle :

.. code-block:: text

   écart-type 0 K : chauffage 0.0 K.j, froid 77.5 K.j
   écart-type 2 K : chauffage 3.1 K.j, froid 80.6 K.j
   écart-type 3.93 K : chauffage 19.4 K.j, froid 96.9 K.j
   écart-type 6 K : chauffage 41.8 K.j, froid 119.3 K.j

L'écart entre froid et chauffage reste de 77,5 K.j : il ne dépend que de la moyenne.

Limites
-------

- **Loi normale.** L'ASHRAE annonce un écart de 5 K.j par mois pour la plupart des stations.
- **Mois de demi-saison sensibles à l'écart-type.** En plein hiver, il ne compte presque pas.
- **Vous avez des températures journalières ou horaires ?** Comptez directement avec ``degree_days_by_base``
  (:doc:`chauffage_degres_jours`).

Dans PyqtSimulator et sur le site
---------------------------------

Nœud « Degrés-jours mensuels » (855) ; son signal « Degrés-jours de chauffage » se relie au nœud « Chauffage par
degrés-jours ». Scène « Audit - etancheite, degres-jours et eau chaude (Krarti, ASHRAE, Shapiro) », dans
**Exemples > 10 - Audit, comptage et tarifs > Économies : froid et bâtiment**.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 46 20 20 14

   * - Cas (pages du PDF)
     - Publié
     - Calculé
     - Écart
   * - ASHRAE 2021, ch. 14, ex. 10, p. 316, chauffage
     - 19,4 K.j
     - 19,4 K.j
     - nul
   * - ASHRAE 2021, ch. 14, ex. 10, p. 316, froid
     - 96,9 K.j
     - 96,9 K.j
     - nul
   * - Krarti 6.2, p. 153, Denver, mai, chauffage
     - 156,5 °F.j
     - 156,5 °F.j
     - nul
   * - Krarti 6.2, p. 153, Denver, mai, froid
     - 69,7 °F.j
     - 69,7 °F.j
     - nul

- **ASHRAE**, *Handbook, Fundamentals*, 2021, ch. 14, éq. 32 à 37, p. 14.12 et 14.13.
- **M. Krarti**, *Energy Audit of Building Systems*, 2e éd., CRC Press, 2011, éq. 6.30 à 6.35, p. 152-153.
- Contrôle : 900 jours tirés d'une loi normale, à 1 % du décompte jour par jour pour le chauffage.
- Tests : ``test/Reference/test_vb164_etancheite_eau_chaude.py``.

Voir aussi
----------

- :doc:`chauffage_degres_jours` : de ces degrés-jours à une consommation ;
- :doc:`../008-meteo/degres_jours` : degrés-jours d'une journée à partir de ses extrêmes.
