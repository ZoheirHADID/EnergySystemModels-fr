.. _stockage-glace:

Stockage de glace : taille du groupe et du stock
================================================

Pour produire du froid la nuit et réduire la pointe du jour : indiquez la charge froide heure par heure, les heures creuses et
les performances du groupe. ``ThermodynamicCycles.Refrigeration.IceStorageStrategy`` donne la puissance du groupe, la
capacité du stock, le coût du jour et le temps de retour, pour quatre stratégies.

En production de glace, le groupe ne donne qu'une part ``f`` de sa puissance nominale ``P``. Le bilan d'une journée fixe
``P`` :

.. math::

   \sum_{jour} Q_{stock} = \eta_{stock} \, f \sum_{heures\ creuses} (P - Q_{charge})

.. list-table::
   :header-rows: 1
   :widths: 32 68

   * - Stratégie
     - Fonctionnement en heures pleines
   * - ``sans stockage``
     - le groupe suit la charge ; il sert de référence
   * - ``stockage total``
     - le groupe est arrêté, le stock fournit tout
   * - ``partiel, priorité groupe``
     - le groupe tourne d'abord, le stock couvre ce qui dépasse. C'est le plus petit groupe
   * - ``partiel, priorité stock``
     - le stock fournit d'abord, au plus la pointe moins ``P`` ; le groupe complète

Premier calcul : un immeuble de 620 kW
--------------------------------------

Donnez 24 valeurs : la première couvre de 0 h à 1 h.

.. code-block:: python

    from ThermodynamicCycles.Refrigeration.IceStorageStrategy import Object as StockageGlace

    # Beggs (2009), exemple 13.1 : 5 210 kWh de froid par jour, pointe de 620 kW
    immeuble = StockageGlace()
    immeuble.load_profile = [0] * 8 + [400, 440, 480, 520, 560, 600, 620, 590, 540, 460] + [0] * 6
    immeuble.offpeak_start, immeuble.offpeak_end = 0, 7      # heures creuses de 0 h à 7 h
    immeuble.COP_direct = 3.0
    immeuble.COP_ice = 2.25
    immeuble.ice_capacity_factor = 0.75       # part de la puissance nominale disponible en glace
    immeuble.price_peak, immeuble.price_offpeak = 0.055, 0.0257    # livres sterling/kWh
    immeuble.chiller_cost, immeuble.storage_cost = 240, 25         # par kW, par kWh
    immeuble.days = 365
    immeuble.strategy = "partiel, priorité groupe"
    immeuble.calculate()
    print(f"Groupe : {immeuble.chiller_kW:.1f} kW, au lieu de {immeuble.peak_load:.0f} kW")
    print(f"Stock : {immeuble.storage_kWh:.1f} kWh, {immeuble.tank_volume:.1f} m³, {immeuble.ice_mass:.0f} kg de glace")
    print(f"Coût : {immeuble.daily_cost:.2f} livres/jour, gain {immeuble.annual_gain:.0f} livres/an")
    print(immeuble.message)

Sortie réelle :

.. code-block:: text

   Groupe : 341.6 kW, au lieu de 620 kW
   Stock : 1793.6 kWh, 41.3 m³, 19355 kg de glace
   Coût : 83.12 livres/jour, gain 4524 livres/an
   Moins cher à installer et à exploiter que le groupe seul.

Le livre publie 341,6 kW, 1 793,6 kWh et 83,11 livres par jour. Il ne donne que le total et la pointe de la journée : la
répartition horaire est choisie ici. Elle ne change rien tant que chaque heure dépasse la puissance du groupe.

Comparer les quatre stratégies
------------------------------

Un seul calcul remplit ``comparison``, quelle que soit la stratégie choisie.

.. code-block:: python

    for nom, r in immeuble.comparison.items():
        retour = r["Temps de retour simple (ans)"]
        print(f"{nom} : {r['Puissance nominale du groupe (kW)']:.1f} kW, "
              f"stock {r['Capacité du stock (kWh)']:.0f} kWh, "
              f"{r['Coût du jour (monnaie/j)']:.2f} livres/jour, "
              f"investissement {r['Investissement (monnaie)']:.0f}, "
              f"retour {'-' if retour is None or retour != retour else format(retour, '.2f')}")

Sortie réelle :

.. code-block:: text

   sans stockage : 620.0 kW, stock 0 kWh, 95.52 livres/jour, investissement 148800, retour -
   stockage total : 992.4 kW, stock 5210 kWh, 59.51 livres/jour, investissement 368421, retour 16.71
   partiel, priorité groupe : 341.6 kW, stock 1794 kWh, 83.12 livres/jour, investissement 126834, retour 0.00
   partiel, priorité stock : 406.6 kW, stock 2134 kWh, 80.77 livres/jour, investissement 150934, retour 0.40

Le stockage total donne le jour le moins cher, mais il lui faut un groupe plus gros que sans stockage : sept heures creuses
ne suffisent pas. Un retour de 0,00 signifie que l'installation coûte **moins cher** que le groupe seul.

Lire la marche heure par heure
------------------------------

``schedule`` contient la journée de la stratégie choisie.

.. code-block:: python

    marche = immeuble.schedule
    for heure in (3, 8, 14, 17):
        h = marche.loc[heure]
        print(f"{heure} h : charge {h['charge (kW)']:.0f} kW, groupe {h['groupe, froid direct (kW)']:.0f} kW, "
              f"glace produite {h['groupe, glace (kW)']:.0f} kW, stock {h['stock (kW)']:.0f} kW")

Sortie réelle :

.. code-block:: text

   3 h : charge 0 kW, groupe 0 kW, glace produite 256 kW, stock 0 kW
   8 h : charge 400 kW, groupe 342 kW, glace produite 0 kW, stock 58 kW
   14 h : charge 620 kW, groupe 342 kW, glace produite 0 kW, stock 278 kW
   17 h : charge 460 kW, groupe 342 kW, glace produite 0 kW, stock 118 kW

Les 256 kW de glace sont 75 % des 341,6 kW du groupe. Le stock fournit au plus 278 kW : vérifiez cette puissance de fusion
auprès du constructeur du bac.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 34 16 50

   * - Attribut
     - Défaut
     - Rôle
   * - ``load_profile``
     - vide
     - 24 charges froides, en kW : liste Python ou tableau NumPy
   * - ``offpeak_start``, ``offpeak_end``
     - vide
     - Heures creuses, en heures entières ; 22 et 6 passent minuit
   * - ``COP_direct``, ``COP_ice``
     - vide
     - COP du groupe en froid direct et en glace
   * - ``ice_capacity_factor``
     - vide
     - Part de la puissance nominale en glace (0 à 1)
   * - ``storage_efficiency``
     - 1,0
     - Rendement du stock ; 1 = sans perte
   * - ``tank_volume_per_kWh``
     - 0,023 m³/kWh
     - Volume du bac : 0,019 à 0,023 pour des tubes à fusion interne, 0,048 pour de la glace en capsules
   * - ``price_peak``, ``price_offpeak``
     - vide
     - Prix du kWh électrique en heures pleines et creuses
   * - ``demand_price``
     - 0
     - Prime annuelle par kW de pointe électrique en heures pleines
   * - ``days``
     - vide
     - Jours identiques par an ; vide = pas de gain annuel
   * - ``chiller_cost``, ``storage_cost``
     - vide
     - Prix du groupe par kW froid, du stock par kWh
   * - ``strategy``
     - ``partiel, priorité groupe``
     - Stratégie détaillée dans ``df`` et ``schedule``

Variante : une charge résiduelle la nuit, huit heures creuses à cheval sur minuit et une prime sur la pointe.

.. code-block:: python

    # variante : charge de nuit, heures creuses de 22 h à 6 h, prime sur la pointe
    profil = [80] * 7 + [200, 350, 450, 520, 580, 620, 650, 640, 600, 520, 380, 250] + [120] * 5
    for strategie in ("stockage total", "partiel, priorité groupe", "partiel, priorité stock"):
        site = StockageGlace()
        site.load_profile = profil
        site.offpeak_start, site.offpeak_end = 22, 6
        site.COP_direct, site.COP_ice, site.ice_capacity_factor = 4.0, 3.0, 0.70
        site.storage_efficiency = 0.95
        site.price_peak, site.price_offpeak = 0.16, 0.10       # prix d'exemple
        site.demand_price, site.days = 60, 120                 # par kW et par an ; jours de froid
        site.chiller_cost, site.storage_cost = 300, 40
        site.strategy = strategie
        site.calculate()
        retour = "aucun" if site.payback is None else f"{site.payback:.1f} ans"
        print(f"{strategie} : {site.chiller_kW:.0f} kW, {site.storage_kWh:.0f} kWh, "
              f"énergie {site.daily_gain:.1f} EUR/jour, total {site.annual_gain:.0f} EUR/an, retour {retour}")

Sortie réelle :

.. code-block:: text

   stockage total : 1255 kW, 6200 kWh, énergie 30.5 EUR/jour, total 13405 EUR/an, retour 32.1 ans
   partiel, priorité groupe : 380 kW, 1542 kWh, énergie 7.6 EUR/jour, total 4962 EUR/an, retour 0.0 ans
   partiel, priorité stock : 503 kW, 2199 kWh, énergie 10.8 EUR/jour, total 3495 EUR/an, retour 12.6 ans

La charge de nuit est servie en direct : elle prend une partie de la puissance qui ferait de la glace. La priorité groupe
gagne moins sur l'énergie que la priorité stock, mais plus au total : son petit groupe réduit davantage la pointe facturée.
Son retour nul vient encore d'une installation moins chère que le groupe seul.

Limites
-------

- **Une seule journée type.** Répéter une journée de pointe sur ``days`` jours surestime le gain annuel. Calculez plusieurs
  journées et additionnez.
- **COP constants.** Ils ne suivent ni la charge ni la température extérieure. Prenez-les dans
  :doc:`groupe_froid_charge_partielle` ou chez le constructeur.
- **Transfert de chaleur du bac non calculé**, pompes à eau glycolée non comptées.
- **Gain annuel** : il faut les deux prix du kWh **et** ``days``. Sinon la prime saisie n'est pas comptée ; le message le signale.
- **Toutes les données de glace sont exigées**, même pour ``sans stockage``, car les quatre stratégies sont comparées.

Dans PyqtSimulator et sur le site
---------------------------------

Nœud « Stockage de glace » (848). Scène « Audit - tarif electrique et stockage de glace », dans
**Exemples > 10 - Audit, comptage et tarifs > Tarifs et comptage** : les quatre stratégies côte à côte. La même scène contient
les cas de :doc:`../010-achat-energie/facture_generique`.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 42 24 24 10

   * - Cas (pages du PDF)
     - Publié
     - Calculé
     - Écart
   * - Beggs 13.1, p. 288-290, stockage total
     - 992,4 kW ; 59,51 livres/jour
     - 992,4 kW ; 59,51 livres/jour
     - nul
   * - Beggs 13.1, priorité groupe
     - 341,6 kW ; 83,11 livres/jour
     - 341,6 kW ; 83,12 livres/jour
     - +0,01 %
   * - Beggs 13.1, priorité stock
     - 406,6 kW ; 80,77 livres/jour
     - 406,6 kW ; 80,77 livres/jour
     - nul
   * - Beggs, fig. 13.13, p. 283-285, priorité stock
     - 340,2 kW (lu)
     - 340,1 kW
     - −0,03 %
   * - Beggs, fig. 13.12, p. 283-285, priorité groupe
     - 262,1 kW (lu)
     - 266,7 kW
     - +1,8 %
   * - Krarti 12.1, p. 286-287
     - 16 667 dollars/an ; 7,3 ans
     - 16 667 dollars/an ; 7,34 ans
     - arrondi

- **C. Beggs**, *Energy: Management, Supply and Conservation*, 2e éd., Butterworth-Heinemann, 2009, § 13.9, éq. 13.7 à 13.16, p. 282 à 290.
- **M. Krarti**, *Energy Audit of Building Systems*, 2e éd., CRC Press, 2011, p. 277 (volume des bacs) et 285 à 287.
- L'écart de 0,01 % vient du livre, qui arrondit la puissance à 341,6 kW avant de calculer le coût.
- Figure 13.12 : la figure du livre ne ferme elle-même son bilan de glace qu'à 3 %.
- Tests : ``test/Reference/test_vb164_tarifs_et_glace.py``.

.. warning::

   Deux points à corriger en lisant ces exemples :

   - **Beggs 13.1** publie un retour de −4,85 ans en priorité groupe. Ce n'est pas une durée : l'investissement baisse de
     21 967 livres. La classe rend 0.
   - **Krarti 12.1** écrit le prix du stock par kW dans l'énoncé et l'applique par kWh. C'est un prix par kWh.

Voir aussi
----------

- :doc:`chiller` : cycle et COP du groupe ;
- :doc:`ballon_stratifie` : stockage d'eau, sans changement d'état ;
- :doc:`../010-achat-energie/facture_generique` : calculer la prime de puissance évitée.
