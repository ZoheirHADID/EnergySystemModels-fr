.. _facture-generique:

Facture d'électricité générique : puissance, cos φ et économie
==============================================================

Pour recalculer une facture d'électricité dont le tarif n'a pas sa propre classe : recopiez les prix du contrat et les
relevés du mois. ``Facture.GenericTariff`` donne chaque terme, le total, le prix moyen du kWh et le facteur de charge.
Ajoutez une seconde situation (pointe écrêtée, meilleur cos φ) pour chiffrer l'économie.

.. math::

   \text{total} = (\text{abonnement} + \text{énergie} + \text{prime de puissance} + \text{réactif}) \times (1 + \text{taxe})

.. math::

   P_{facturée} = \max\left(P_{pointe,\,corrigée},\; r \times P_{pointe\ antérieure},\; P_{minimum}\right)

``r`` est la part de la pointe antérieure que le contrat facture toujours. Aucun prix, seuil ni taux n'est fourni : tous
viennent de votre contrat. Pour les tarifs réglementés, utilisez les classes du pays : :doc:`contrat_electricite` (France)
et :doc:`etudes_tarifaires_sonelgaz` (Algérie).

Premier calcul : une pointe de juillet payée en septembre
---------------------------------------------------------

.. code-block:: python

    from Facture.GenericTariff import Object as Tarif

    # Capehart (2008), exemple 3-1 : facture de septembre
    septembre = Tarif()
    septembre.energy_kWh = 54000
    septembre.energy_price = [0.03528, 0.03113]     # deux tranches
    septembre.energy_blocks = [2000000]             # largeur de la première, en kWh
    septembre.energy_adder = 0.0115                 # ajustement par kWh
    septembre.demand_kW = 250
    septembre.demand_price = 13.27
    septembre.previous_peak_kW = 500                # pointe de juillet
    septembre.ratchet_fraction = 0.65               # part de cette pointe toujours facturée
    septembre.power_factor = 0.75
    septembre.power_factor_rule = "seuil"
    septembre.power_factor_reference = 0.80
    septembre.fixed_charge = 151
    septembre.tax_pct = 6
    septembre.hours = 720
    septembre.currency = "EUR"
    septembre.calculate()
    print(f"Puissance facturée : {septembre.billed_demand:.0f} kW")
    print(f"Énergie {septembre.energy_charge:.2f}, prime {septembre.demand_charge:.2f}, taxe {septembre.tax:.2f} EUR")
    print(f"Total : {septembre.total:.2f} EUR, soit {septembre.average_price:.4f} EUR/kWh")
    print(f"Facteur de charge : {septembre.load_factor:.2f}")
    print(septembre.message)

Sortie réelle :

.. code-block:: text

   Puissance facturée : 325 kW
   Énergie 2526.12, prime 4312.75, taxe 419.39 EUR
   Total : 7409.26 EUR, soit 0.1372 EUR/kWh
   Facteur de charge : 0.30
   Le minimum facturé (pointe antérieure ou contrat) dépasse la pointe du mois.

Le livre publie 7 409,26. Le site n'a appelé que 250 kW, soit 266,7 kW après correction du cos φ. Il en paie 325 : 65 % des
500 kW de juillet.

Relever le cos φ
----------------

Remplissez un champ ``…_after``. Les champs laissés vides restent inchangés, au même tarif.

.. code-block:: python

    # Krarti (2011), exemples 2.1 et 2.2 : 300 kW, cos φ relevé de 0,60 à 0,85
    usine = Tarif()
    usine.energy_kWh, usine.energy_price = 50000, 0.03
    usine.demand_kW, usine.demand_price = 300, 20
    usine.fixed_charge = 450
    usine.power_factor, usine.power_factor_after = 0.60, 0.85
    usine.power_factor_rule, usine.power_factor_reference = "seuil", 0.80
    usine.calculate()
    print(f"{usine.billed_demand:.0f} kW facturés, total {usine.total:.0f} dollars")
    print(f"Après : {usine.total_after:.0f} dollars, économie {usine.savings:.0f} dollars ({usine.savings_pct:.1f} %)")

    usine.previous_peak_kW, usine.ratchet_fraction = 700, 0.70
    usine.calculate()
    print(f"Avec une pointe antérieure de 700 kW : {usine.total:.0f} dollars, économie {usine.savings:.0f}")
    print(usine.message)

Sortie réelle :

.. code-block:: text

   400 kW facturés, total 9950 dollars
   Après : 7950 dollars, économie 2000 dollars (20.1 %)
   Avec une pointe antérieure de 700 kW : 11750 dollars, économie 0
   Le minimum facturé (pointe antérieure ou contrat) dépasse la pointe du mois.

Le livre publie 9 950 et 7 950 dollars, puis 11 750 avec la pointe antérieure. Dans ce dernier cas, corriger le cos φ ne
rapporte rien tant que la pointe antérieure fixe la puissance facturée. Si la correction réduit aussi cette pointe,
saisissez ``previous_peak_after``.

Quatre règles pour ``power_factor_rule`` :

.. list-table::
   :header-rows: 1
   :widths: 16 50 34

   * - Règle
     - Ce qui est facturé
     - Champs à remplir
   * - ``aucune``
     - rien (défaut)
     - aucun
   * - ``kVA``
     - la prime porte sur kW / cos φ
     - ``power_factor``
   * - ``seuil``
     - kW × cos φ de référence / cos φ, sous la référence seulement
     - ``power_factor``, ``power_factor_reference``
   * - ``kvar``
     - chaque kvar au-delà d'une franchise
     - ``reactive_kvar`` ou ``power_factor``, ``reactive_price``, ``reactive_free_fraction``

Tranches ou postes horaires
---------------------------

Pour des **tranches**, donnez la largeur de chacune, sauf la dernière qui est sans limite : trois prix, deux largeurs. Pour des
**postes**, donnez l'énergie en liste, avec un prix par poste. Les deux ensemble sont refusés.

.. code-block:: python

    # Krarti (2011), exemple 2.7 : un prix par poste horaire
    postes = Tarif()
    postes.energy_kWh = [1100, 900]          # heures pleines, heures creuses
    postes.energy_price = [0.15, 0.0335]
    postes.fixed_charge, postes.tax_pct = 9.85, 3
    postes.calculate()
    print(f"Postes : {postes.total:.2f} dollars")

    # Krarti (2011), exemple 2.6 : tranches d'énergie et de puissance, 150 kvar facturés
    tranches = Tarif()
    tranches.energy_kWh = 70000
    tranches.energy_price, tranches.energy_blocks = [0.059, 0.042, 0.039], [40000, 60000]
    tranches.energy_adder = 0.01605
    tranches.demand_kW = 400
    tranches.demand_price, tranches.demand_blocks = [12.39, 11.29], [50]
    tranches.power_factor_rule = "kvar"
    tranches.reactive_kvar, tranches.reactive_price = 150, 0.20
    tranches.calculate()
    print(f"Tranches : prime {tranches.demand_charge:.0f}, réactif {tranches.reactive_charge:.0f}, "
          f"total {tranches.total:.2f} dollars")

Sortie réelle :

.. code-block:: text

   Postes : 211.15 dollars
   Tranches : prime 4571, réactif 30, total 9344.50 dollars

Le livre publie 211,15 et 9 344,50 dollars.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 34 14 52

   * - Attribut
     - Défaut
     - Rôle
   * - ``energy_kWh``, ``energy_price``
     - vide
     - Énergie et prix : un nombre, ou une liste
   * - ``energy_blocks``
     - vide
     - Largeur des tranches, en kWh
   * - ``energy_adder``
     - 0
     - Montant ajouté à chaque kWh ; négatif accepté
   * - ``demand_kW``, ``demand_price``, ``demand_blocks``
     - vide
     - Pointe mesurée, prime par kW, largeur des tranches de puissance
   * - ``previous_peak_kW``, ``ratchet_fraction``
     - vide
     - Pointe antérieure, déjà corrigée du cos φ, et part facturée (0 à 1). À saisir ensemble
   * - ``minimum_demand_kW``
     - 0
     - Puissance minimale du contrat
   * - ``fixed_charge``, ``tax_pct``
     - 0
     - Abonnement ; taxe en % du total
   * - ``hours``
     - vide
     - Heures de la période, pour le facteur de charge
   * - ``periods``
     - 1
     - Nombre de périodes identiques
   * - ``energy_after``, ``demand_after``, ``power_factor_after``, ``previous_peak_after``
     - vide
     - Seconde situation ; vide = inchangé
   * - ``currency``
     - vide
     - Libellé seulement : aucune conversion

Variante : un site écrête sa pointe de 500 kW. Le contrat facture au moins 70 % d'une pointe antérieure de 520 kW.

.. code-block:: python

    # variante : écrêter la pointe d'un site ; la pointe antérieure limite le gain
    for pointe in (450, 400, 350, 300):
        site = Tarif()
        site.energy_kWh, site.energy_price = [90000, 60000], [0.14, 0.09]     # prix d'exemple
        site.demand_kW, site.demand_price = 500, 12
        site.previous_peak_kW, site.ratchet_fraction = 520, 0.70
        site.demand_after = pointe
        site.hours, site.periods = 730, 12
        site.calculate()
        print(f"{pointe} kW : {site.savings_all_periods:.0f} EUR/an, "
              f"facteur de charge {site.load_factor_after:.2f}. {site.message}")

Sortie réelle :

.. code-block:: text

   450 kW : 7200 EUR/an, facteur de charge 0.46. Facture calculée.
   400 kW : 14400 EUR/an, facteur de charge 0.51. Facture calculée.
   350 kW : 19584 EUR/an, facteur de charge 0.59. Après : le minimum facturé limite le gain sur la puissance.
   300 kW : 19584 EUR/an, facteur de charge 0.68. Après : le minimum facturé limite le gain sur la puissance.

Sous 364 kW (70 % de 520), écrêter davantage ne rapporte plus rien cette année. Ne payez pas une batterie ou un groupe pour
descendre plus bas avant que la pointe antérieure sorte du calcul.

Limites
-------

- **Une seule taxe**, sur le total. Si vos taxes ont des assiettes différentes, intégrez-les aux prix.
- **Ni facture minimale, ni dépassement de puissance souscrite, ni prix horaire.**
- **Périodes identiques.** Pour douze mois différents, faites douze calculs et additionnez.
- **Prime oubliée.** Sans ``demand_price``, la puissance n'est pas facturée ; le message le signale.
- **Comparer deux tarifs** demande deux calculs : la seconde situation garde les prix de la première.

Dans PyqtSimulator et sur le site
---------------------------------

Nœud « Facture d'électricité générique » (847). Scène « Audit - tarif electrique et stockage de glace », dans
**Exemples > 10 - Audit, comptage et tarifs > Tarifs et comptage** : facture de septembre, cos φ de 0,60 à 0,85, tranches et
kvar, facteur de charge d'une usine. La même scène contient les cas de :doc:`../002-thermodynamic_cycles/stockage_glace`.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 46 22 22 10

   * - Cas (pages du PDF)
     - Publié
     - Calculé
     - Écart
   * - Capehart 3-1, p. 121
     - 7 409,26
     - 7 409,26
     - nul
   * - Capehart 3-2, p. 132, prime de 12 mois
     - 18 385,38
     - 18 385,38
     - nul
   * - Capehart 3-3, p. 136, pointe d'une demi-heure
     - 15 171,80
     - 15 171,80
     - nul
   * - Krarti 2.1 à 2.3, p. 48-50
     - 9 950 ; 11 750 ; 13 375
     - 9 950 ; 11 750 ; 13 375
     - nul
   * - Krarti 2.5 à 2.7, p. 53-55
     - 96,76 ; 9 344,50 ; 211,15
     - 96,76 ; 9 344,50 ; 211,15
     - nul
   * - Krarti 2.8, p. 58
     - 65 684,05
     - 65 684,05
     - nul
   * - Krarti 2.11, p. 63 (gaz, mêmes règles)
     - 56 305,60
     - 56 305,60
     - nul

- **B. Capehart, W. Turner, W. Kennedy**, *Guide to Energy Management*, 5e éd., The Fairmont Press, 2008, chapitre 3, p. 113 à 122 et 132 à 136.
- **M. Krarti**, *Energy Audit of Building Systems*, 2e éd., CRC Press, 2011, éq. 2.1 et exemples, p. 48 à 63.
- **A. Thumann et al.**, *Handbook of Energy Audits*, 9e éd., The Fairmont Press, 2013, p. 27-28 : facteur de charge de 0,556, imprimé 0,55.
- Capehart 3-2 : l'ajustement mensuel n'est pas publié ; le test le déduit du coût des kWh et vérifie la prime et le total.
- Tests : ``test/Reference/test_vb164_tarifs_et_glace.py``.

.. warning::

   Quatre erreurs relevées dans ces exemples :

   - **Thumann, p. 27** : l'énoncé écrit 200 kW, le corrigé calcule avec 2 000 kW. À 200 kW, le facteur de charge vaudrait
     5,6 ; la classe refuse toute valeur au-dessus de 1.
   - **Krarti 2.4, p. 51** : l'énoncé écarte la clause de cos φ, le corrigé garde les 400 kW qui en viennent. L'économie est
     de 1 550 dollars, pas de 2 050.
   - **Krarti 2.8, p. 58** : la facture de référence reprend l'énergie de l'autre facture. Elle vaut 61 688,04 dollars, pas
     62 409,05.
   - **Krarti 2.10, p. 63** : 4 % de 49,22 dollars font 1,97, pas 8,05. Le total est de 51,19 dollars, pas de 57,27.

Voir aussi
----------

- :doc:`guide_audit_facture` : contrôler une facture ligne par ligne ;
- :doc:`rentabilite_actions` : VAN et TRI de l'économie obtenue.
