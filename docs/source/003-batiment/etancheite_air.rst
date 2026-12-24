.. _etancheite-air:

Test d'étanchéité à l'air : fuites et chaleur perdue
====================================================

Vous avez les relevés d'un test à la porte ventilateur (infiltrométrie, « blower door ») ? Donnez les écarts de pression et
les débits. ``Building.AirLeakageTest`` rend le taux ``n50``, la surface de fuite, l'air qui s'infiltre en moyenne sur la
saison, la chaleur perdue, puis l'économie d'un colmatage.

.. math::

   Q = C \, \Delta P^{\,n}, \qquad
   A = \frac{Q(\Delta P_r)}{C_d} \sqrt{\frac{\rho}{2 \, \Delta P_r}}, \qquad
   Q_{inf} = \frac{A_{4\,Pa}}{1000} \sqrt{C_s \, |T_i - T_e| + C_w \, v^2}

- ``C`` et ``n`` : droite des moindres carrés sur les logarithmes des points mesurés ;
- ``A`` en cm², *Q*\ :sub:`inf` en m³/s, ``v`` : vent à la station météo, en m/s ;
- ``Cs`` dépend du nombre de niveaux, ``Cw`` des niveaux et de l'abri au vent (tables de l'ASHRAE, dans la classe).

Premier calcul : une maison testée
----------------------------------

.. code-block:: python

    from Building.AirLeakageTest import Object as Test

    # Krarti (2011), exemple 6.1 : essai en pression
    maison = Test()
    maison.pressure_Pa = [7, 7.5, 8.5, 11, 10.5, 12.5, 13, 14.2, 16, 18.5, 20.5, 24.5, 28.5, 32.5]
    maison.flow_m3_h = [3398, 3823, 4163, 4842, 4290, 5352, 5437, 5651, 6286, 6711, 7221, 8240, 9005, 10194]
    maison.volume_m3 = 802.8
    maison.air_density = 1.009      # Denver, en altitude
    maison.dT_K = 7.68              # écart moyen intérieur-extérieur de la saison
    maison.wind_m_s = 3.8           # vent moyen à la station météo
    maison.stories = 2
    maison.shelter_class = 4        # zone urbaine
    maison.calculate()
    print(f"n = {maison.exponent_fit:.3f}, R² = {maison.R2:.3f}")
    print(f"n50 = {maison.n50:.1f} vol/h")
    print(f"Surface de fuite à 4 Pa : {maison.ela_4Pa:.0f} cm²")
    print(f"Infiltration moyenne : {maison.infiltration:.0f} m³/h, soit {maison.ach:.2f} vol/h")
    print(maison.message)

Sortie réelle :

.. code-block:: text

   n = 0.679, R² = 0.991
   n50 = 16.7 vol/h
   Surface de fuite à 4 Pa : 2374 cm²
   Infiltration moyenne : 554 m³/h, soit 0.69 vol/h
   Débit à 50 Pa extrapolé : 32,5 Pa au plus mesurés.

Le livre publie n = 0,679, 2 385 cm² et 0,70 vol/h. Lisez le message : cette maison s'arrête à 32,5 Pa, son débit à 50 Pa
est donc prolongé par la droite.

Chiffrer un colmatage
---------------------

Donnez le débit visé ou mesuré après travaux. Un seul point suffit : l'exposant saisi, 0,65 par défaut, remplace la droite.

.. code-block:: python

    maison.dT_K = 11                                  # hypothèses de l'exemple
    maison.hours = 5000                               # h de chauffage par an
    maison.efficiency = 0.90
    maison.pressure_after_Pa = [50]
    maison.flow_after_m3_h = [3 * maison.volume_m3]   # objectif : 3 vol/h à 50 Pa
    maison.energy_price = 0.10                        # prix d'exemple
    maison.investment = 6000
    maison.calculate()
    print(f"Avant : {maison.loss_W_K:.0f} W/K, {maison.heat_loss:.0f} kWh/an")
    print(f"Après : {maison.loss_after_W_K:.0f} W/K, {maison.heat_loss_after:.0f} kWh/an")
    print(f"Économie : {maison.savings:.0f} kWh/an, retour {maison.payback:.1f} ans")

Sortie réelle :

.. code-block:: text

   Avant : 173 W/K, 10587 kWh/an
   Après : 34 W/K, 2052 kWh/an
   Économie : 8535 kWh/an, retour 7.0 ans

Ne confondez pas les deux surfaces
----------------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 28 48

   * - Résultat
     - Conditions
     - Usage
   * - ``ela_4Pa``
     - 4 Pa, ``Cd`` = 1
     - Surface effective : la seule admise dans le calcul d'infiltration
   * - ``eqla_10Pa``
     - 10 Pa, ``Cd`` = 0,611
     - Surface équivalente : proche de la taille réelle des trous réunis

La règle rapide ``n50 / 20`` est rendue dans ``ach_rule_20``. Elle ignore le climat, la hauteur et l'abri : ne chiffrez pas
des travaux avec elle.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 34 14 52

   * - Attribut
     - Défaut
     - Rôle
   * - ``pressure_Pa``, ``flow_m3_h``
     - vide
     - Points mesurés, en Pa et m³/h ; un nombre seul est admis
   * - ``exponent``
     - 0,65
     - Exposant ``n``, lu seulement quand il n'y a qu'un point
   * - ``volume_m3``
     - vide
     - Volume chauffé ; vide = taux en vol/h non calculés
   * - ``air_density``
     - 1,204
     - Masse volumique de l'air, plus faible en altitude
   * - ``dT_K``, ``wind_m_s``
     - vide
     - Moyennes de la saison : les deux, ou aucune
   * - ``stories``
     - 1
     - Nombre de niveaux, 1 à 3
   * - ``shelter_class``
     - 3
     - Abri au vent : 1 dégagé, 3 maisons en face, 4 zone urbaine, 5 bâtiments accolés
   * - ``hours``, ``efficiency``
     - vide
     - Durée de chauffage et rendement ou COP
   * - ``pressure_after_Pa``, ``flow_after_m3_h``
     - vide
     - Test après travaux ; pressions vides = les mêmes
   * - ``energy_price``, ``investment``
     - vide
     - Vide = gain ou temps de retour non chiffré

Variante : la même maison dans trois sites.

.. code-block:: python

    # variante : trois sites
    for abri, lieu in ((1, "plaine sans obstacle"), (3, "maisons en face"), (5, "maisons accolées")):
        maison.shelter_class = abri
        maison.calculate()
        print(f"{lieu} : {maison.ach:.2f} vol/h, économie {maison.savings:.0f} kWh/an")

Sortie réelle :

.. code-block:: text

   plaine sans obstacle : 1.02 vol/h, économie 11422 kWh/an
   maisons en face : 0.86 vol/h, économie 9591 kWh/an
   maisons accolées : 0.66 vol/h, économie 7315 kWh/an

Le test est le même, l'air infiltré non : saisissez l'abri réel.

Limites
-------

- **Maison ou petit bâtiment d'un seul volume**, 1 à 3 niveaux.
- **Moyenne de saison.** Le modèle n'est pas fait pour une heure donnée.
- **Modèle simplifié, plutôt majorant.** Pour la maison de 500 cm² de l'ASHRAE, il donne 0,78 vol/h. Le modèle détaillé du même
  ouvrage, avec un conduit de cheminée, donne 0,63.
- **Infiltration seule** : la ventilation mécanique et l'humidité ne sont pas comptées.

Dans PyqtSimulator et sur le site
---------------------------------

Nœud « Test d'étanchéité à l'air » (854). Scène « Audit - etancheite, degres-jours et eau chaude (Krarti, ASHRAE, Shapiro) », dans
**Exemples > 10 - Audit, comptage et tarifs > Économies : froid et bâtiment** : les deux essais du livre et un colmatage à 3 vol/h.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 46 20 20 14

   * - Cas (pages du PDF)
     - Publié
     - Calculé
     - Écart
   * - Krarti 6.1, p. 143, pression : ``n``
     - 0,679
     - 0,679
     - nul
   * - Krarti 6.1, p. 143, dépression : ``n``
     - 0,694
     - 0,694
     - nul
   * - Krarti 6.1, surfaces à 4 Pa
     - 2 385 et 2 450 cm²
     - 2 373 et 2 440 cm²
     - −0,5 %
   * - Krarti 6.1, p. 145, infiltration, avec sa surface moyenne
     - 0,70 vol/h
     - 0,70 vol/h
     - arrondi
   * - ASHRAE 2021, ch. 16, ex. 2 à 4, p. 444
     - 0,78 ; 0,55 ; 0,89 vol/h
     - 0,78 ; 0,55 ; 0,89 vol/h
     - nul
   * - ASHRAE 2021, ch. 16, ex. 5 à 7, p. 445
     - 500 ; 690 ; 1 000 cm²
     - 500 ; 694 ; 1 000 cm²
     - +0,6 % au plus

- **M. Krarti**, *Energy Audit of Building Systems*, 2e éd., CRC Press, 2011, éq. 6.7 à 6.9, p. 142 à 145.
- **ASHRAE**, *Handbook, Fundamentals*, 2021, ch. 16, éq. 40, 41 et 48, tables 4 à 6.
- **I. Shapiro**, *Energy Audits and Improvements for Commercial Buildings*, Wiley, 2016, p. 75.
- Tests : ``test/Reference/test_vb164_etancheite_eau_chaude.py``.

.. warning::

   Exemple 6.1 de Krarti : le texte intervertit les débits à 4 Pa des deux essais, et imprime un coefficient de tirage de
   0,0266. Ses 331 pi³/min demandent 0,0299, la valeur de sa propre table.

Voir aussi
----------

- :doc:`infiltration_tirage_thermique` : air qui passe par une ouverture connue ou une porte de quai ;
- :doc:`chauffage_degres_jours` : chauffage annuel du bâtiment entier ;
- :doc:`../010-achat-energie/rentabilite_actions` : VAN et TRI de l'action.
