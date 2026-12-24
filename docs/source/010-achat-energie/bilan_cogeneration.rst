.. _bilan-cogeneration:

Cogénération ou production séparée : énergie, coût et retour
============================================================

Pour savoir si une cogénération est rentable : indiquez la machine, les besoins du site, la chaudière remplacée et les
prix. ``Facture.CogenerationBalance`` compare avec l'achat d'électricité au réseau et la chaleur d'une chaudière. Il
donne l'énergie primaire économisée, le gain annuel et le temps de retour simple.

.. math::

   \text{énergie primaire économisée} = \frac{E_{élec}}{\eta_{réseau}} + \frac{Q_{utile}}{\eta_{chaudière}} - E_{combustible}

.. math::

   \text{gain} = \text{coût séparé} - \text{coût avec cogénération, entretien compris}

L'électricité produite sert d'abord le site ; l'excédent est revendu. La chaleur au-delà du besoin est **perdue**. Le réseau
et la chaudière d'appoint complètent.

Premier calcul : un bilan en puissance
--------------------------------------

Sans heures de marche, la classe compare seulement les puissances.

.. code-block:: python

    from Facture.CogenerationBalance import Object as Cogeneration

    # Beggs (2009), exemple 12.1 : moteur à gaz de 80 kW électriques
    moteur = Cogeneration()
    moteur.P_elec_kW = 80
    moteur.engine_efficiency = 0.32        # rendement mécanique du moteur
    moteur.generator_efficiency = 0.95     # alternateur
    moteur.heat_recovery = 0.6816          # part récupérée de la chaleur perdue par le moteur
    moteur.boiler_efficiency = 0.70        # chaudière remplacée
    moteur.grid_efficiency = 0.35          # électricité du réseau, valeur du livre
    moteur.calculate()
    print(f"Cogénération : {moteur.P_fuel_kW:.1f} kW de gaz, {moteur.P_heat_used_kW:.1f} kW de chaleur")
    print(f"Production séparée : {moteur.separate_fuel_kW:.1f} kW")
    print(f"Rendement global : {moteur.overall_efficiency_pct:.1f} % contre {moteur.separate_efficiency_pct:.1f} %")
    print(f"Énergie primaire économisée : {moteur.primary_saving_pct:.1f} %")

Sortie réelle :

.. code-block:: text

   Cogénération : 263.2 kW de gaz, 122.0 kW de chaleur
   Production séparée : 402.8 kW
   Rendement global : 76.7 % contre 50.1 %
   Énergie primaire économisée : 34.7 %

Le livre publie 263,2 kW de gaz et 122,0 kW de chaleur, contre 402,9 kW en production séparée ; 76,7 % contre 50,1 %.

La chaleur récupérée se donne d'**une seule** façon :

- ``heat_recovery`` : part récupérée de la chaleur perdue par le moteur ;
- ``overall_efficiency_input`` : rendement global, électricité et chaleur ;
- ``P_heat_kW`` avec ``P_elec_kW``, sans les deux précédents : les deux puissances du constructeur.

Bilan annuel : caler sur l'électricité ou sur la chaleur
--------------------------------------------------------

Donnez ``P_elec_kW`` pour caler la machine sur l'électricité. Laissez-le vide et donnez ``P_heat_kW`` pour la caler sur la
chaleur : la puissance électrique s'en déduit.

.. code-block:: python

    def centre_de_loisirs():
        """Beggs (2009), exemple 12.3 : besoins, prix en livres sterling et machine, sans la puissance."""
        c = Cogeneration()
        c.engine_efficiency, c.generator_efficiency, c.heat_recovery = 0.30, 0.95, 0.70
        c.hours = 5130
        c.electricity_demand, c.heat_demand = 830000, 2600000     # kWh/an
        c.boiler_efficiency = 0.70
        c.fuel_price, c.electricity_price, c.export_price = 0.009, 0.05, 0.03
        c.maintenance_price = 0.009            # par kWh électrique produit
        c.boiler_maintenance_price = 0.001     # par kWh de chaleur, solution séparée
        return c

    a = centre_de_loisirs()
    a.P_elec_kW = 130                          # calée sur l'électricité
    a.investment = 130 * 900 - 1000 * 26.5     # machine moins chaufferie évitée, comme dans le livre
    b = centre_de_loisirs()
    b.P_heat_kW = 350                          # calée sur la chaleur
    b.investment = 203.61 * 900 - 1000 * 26.5
    for nom, c in (("Électricité", a), ("Chaleur", b)):
        c.calculate()
        print(f"{nom} : {c.P_elec_used_kW:.1f} kW électriques, {c.P_heat_used_kW:.1f} kW de chaleur")
        print(f"  gain {c.annual_gain:.0f} livres/an, retour {c.payback:.2f} ans. {c.message}")

Sortie réelle :

.. code-block:: text

   Électricité : 130.0 kW électriques, 223.5 kW de chaleur
     gain 23625 livres/an, retour 3.83 ans. Toute l'énergie produite est utilisée.
   Chaleur : 203.6 kW électriques, 350.0 kW de chaleur
     gain 31237 livres/an, retour 5.02 ans. 21 % de l'électricité est revendue.

Le livre publie 3,8 et 5,02 ans.

Ne déduire que la chaufferie vraiment évitée
--------------------------------------------

Le livre retire de l'investissement toute la chaufferie de 1 000 kW. Or la chaudière d'appoint brûle encore du gaz : il faut
la garder. Ne retirez que la puissance récupérée sur la machine.

.. code-block:: python

    for nom, c, prix_machine in (("Électricité", a, 130 * 900), ("Chaleur", b, 203.61 * 900)):
        c.investment = prix_machine - c.P_heat_used_kW * 26.5   # seule la puissance récupérée est évitée
        c.calculate()
        print(f"{nom} : appoint {c.heat_backup:.0f} kWh/an, retour {c.payback:.2f} ans")

Sortie réelle :

.. code-block:: text

   Électricité : appoint 1453400 kWh/an, retour 4.70 ans
   Chaleur : appoint 804500 kWh/an, retour 5.57 ans

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 34 14 52

   * - Attribut
     - Défaut
     - Rôle
   * - ``P_elec_kW``, ``P_heat_kW``
     - vide
     - Puissance électrique ou de chaleur, en kW
   * - ``engine_efficiency``
     - vide
     - Rendement mécanique du moteur, ou rendement électrique si l'alternateur est laissé à 1
   * - ``generator_efficiency``
     - 1,0
     - Rendement de l'alternateur
   * - ``heat_recovery``, ``overall_efficiency_input``
     - vide
     - Chaleur récupérée : l'un ou l'autre
   * - ``hours``
     - vide
     - Heures de marche sur la période ; vide = bilan en puissance
   * - ``electricity_demand``, ``heat_demand``
     - vide
     - Besoins du site en kWh sur la même période ; vide = toute la production est utilisée
   * - ``boiler_efficiency``
     - vide
     - Rendement de la chaudière remplacée et de l'appoint
   * - ``grid_efficiency``
     - vide
     - Rendement de l'électricité du réseau ; vide = pas d'énergie primaire. Il dépend du pays et de l'année
   * - ``fuel_price``, ``electricity_price``, ``export_price``
     - vide
     - Prix par kWh ; le prix de revente est exigé dès qu'il y a un excédent
   * - ``maintenance_price``
     - 0
     - Entretien de toute l'installation avec cogénération, par kWh électrique
   * - ``boiler_maintenance_price``
     - 0
     - Entretien de la solution séparée, par kWh de chaleur
   * - ``investment``
     - vide
     - Investissement, diminué de ce que la machine évite d'acheter

Variante : une machine de 100 kW dans un site chauffé surtout l'hiver, calculée sur l'année puis mois par mois.

.. code-block:: python

    # variante : la même machine, bilan sur l'année entière puis mois par mois
    besoin_chaleur = [190, 165, 140, 95, 50, 25, 20, 20, 35, 85, 145, 180]     # MWh par mois

    def machine(heures, elec, chaleur):
        c = Cogeneration()
        c.P_elec_kW, c.engine_efficiency, c.overall_efficiency_input = 100, 0.36, 0.86
        c.boiler_efficiency, c.grid_efficiency = 0.90, 0.45      # hypothèses à remplacer
        c.fuel_price, c.electricity_price, c.export_price = 0.05, 0.15, 0.06
        c.maintenance_price = 0.02
        c.hours, c.electricity_demand, c.heat_demand = heures, elec, chaleur
        c.calculate()
        return c

    annee = machine(12 * 650, 12 * 80000, 1000 * sum(besoin_chaleur))
    mois = [machine(650, 80000, 1000 * q) for q in besoin_chaleur]
    print(f"Année entière : chaleur utile {annee.heat_used:.0f} kWh, gain {annee.annual_gain:.0f} EUR/an")
    print(f"Mois par mois : chaleur utile {sum(m.heat_used for m in mois):.0f} kWh, "
          f"gain {sum(m.annual_gain for m in mois):.0f} EUR/an")
    print(f"Énergie primaire en janvier : {mois[0].primary_saving_pct:.1f} %, en juillet : {mois[6].primary_saving_pct:.1f} %")
    print(f"Juillet : {mois[6].message}")

Sortie réelle :

.. code-block:: text

   Année entière : chaleur utile 1083333 kWh, gain 53252 EUR/an
   Mois par mois : chaleur utile 776667 kWh, gain 36215 EUR/an
   Énergie primaire en janvier : 26.2 %, en juillet : -8.3 %
   Juillet : 78 % de la chaleur est perdue. Aucune économie d'énergie primaire.

Le calcul annuel fait servir en hiver la chaleur produite en été : il surestime ici le gain de 47 %. En juillet, la machine
consomme plus d'énergie primaire que la production séparée. Calculez mois par mois dès que le besoin de chaleur varie,
et essayez un arrêt en été.

Limites
-------

- **Puissance constante** pendant les heures de marche : pas de charge partielle ni de démarrages.
- **Totaux de la période**, pas heure par heure : l'autoconsommation et la chaleur utile sont des maximums.
- **Même pouvoir calorifique partout.** Donnez les rendements, le combustible et son prix sur le PCI, ou tous sur le PCS.
- **Énergie primaire du combustible = son contenu**, sans extraction ni transport.
- **Aucune aide ni règle nationale** : ni prime, ni critère réglementaire de rendement.
- **Temps de retour simple.** Pour la VAN et le TRI, reprenez le gain dans :doc:`rentabilite_actions`.

Dans PyqtSimulator et sur le site
---------------------------------

Nœud « Cogénération ou production séparée » (846). Scène « Audit - degres-jours et cogeneration (Beggs et Krarti) », dans
**Exemples > 10 - Audit, comptage et tarifs > Économies : froid et bâtiment** : moteur de 80 kW, machine calée sur
l'électricité puis sur la chaleur, hôpital de 60 kW. La même scène contient les cas de :doc:`../003-batiment/chauffage_degres_jours`.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 40 24 24 12

   * - Cas (pages du PDF)
     - Publié
     - Calculé
     - Écart
   * - Beggs 12.1, p. 245-247
     - 263,2 kW ; 402,9 kW
     - 263,2 kW ; 402,8 kW
     - −0,02 %
   * - Beggs 12.2, p. 255-256, hôtel
     - 25 627,92 livres/an ; 4,51 ans
     - 25 627,92 livres/an ; 4,51 ans
     - nul
   * - Beggs 12.3, p. 256-260, sur l'électricité
     - 53 903,57 livres/an ; 3,8 ans
     - 53 903,67 livres/an ; 3,83 ans
     - arrondi
   * - Beggs 12.3, sur la chaleur
     - 46 292,91 livres/an ; 5,02 ans
     - 46 291,39 livres/an ; 5,02 ans
     - −0,003 %
   * - Krarti 13.2, p. 303-304, chaudière à 65 %
     - 21 580 dollars/an ; 7,0 ans
     - 21 550 dollars/an ; 6,96 ans
     - −0,14 %

- **C. Beggs**, *Energy: Management, Supply and Conservation*, 2e éd., Butterworth-Heinemann, 2009, § 12.2 et 12.9.
- **M. Krarti**, *Energy Audit of Building Systems*, 2e éd., CRC Press, 2011, éq. 13.1, 13.3 et 13.4, p. 301 à 305.
- Tests : ``test/Reference/test_vb164_bilans_audit.py``.

.. warning::

   Quatre erreurs relevées dans ces exemples :

   - **Beggs 12.3** imprime 454,14 kW de gaz. La valeur juste est 456,14 kW, et son coût l'utilise bien.
   - **Beggs 12.3** oublie la chaudière d'appoint : 4,70 et 5,57 ans au lieu de 3,8 et 5,02 ans.
   - **Krarti 13.2** donne une chaudière à 70 % dans l'énoncé et calcule avec 65 %. À 70 %, le gain est de
     19 947 dollars/an et le retour de 7,52 ans.
   - **Krarti 13.3**, p. 305-306, oublie le rendement de la chaudière d'appoint : il faut 505 MWh de fioul en
     janvier (12 304 gallons), pas 353 (8 614). Le gain du mois passe de 15 804 à 13 146 dollars.

Voir aussi
----------

- :doc:`../002-thermodynamic_cycles/combustion_moteurs` : calcul de la combustion et des moteurs ;
- :doc:`remplacement_equipement` : remplacer la chaudière sans produire d'électricité ;
- :doc:`facture_generique` : obtenir le prix de l'électricité évitée, prime de puissance comprise.
