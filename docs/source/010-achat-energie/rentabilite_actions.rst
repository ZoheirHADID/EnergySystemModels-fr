.. _rentabilite_actions:

Rentabilité d'une action et synthèse d'un audit
===============================================

.. figure:: ../images/scene_audit_synthese_de_huit_actions_donnees_algerie_da.svg
   :alt: Scène PyqtSimulator : synthèse de huit actions d'un audit
   :align: center
   :width: 385px

   La scène livrée : la synthèse des huit actions d'un audit.

À quoi ça sert
--------------

.. list-table::
   :header-rows: 1
   :widths: 46 26 28

   * - Question
     - Classe
     - Résultat principal
   * - Cette action est-elle rentable ?
     - ``ProjectProfitability``
     - ``payback``, ``npv``, ``irr_pct``
   * - Que donne l'ensemble du plan d'actions ? Les chiffres se tiennent-ils ?
     - ``ActionPlanSummary``
     - ``total_payback``, ``atypical``, ``announced_gap_pct``

* **Temps de retour simple** : investissement divisé par le gain annuel. Il ignore ce qui se passe après.
* **VAN** (valeur actuelle nette) : somme des gains ramenés à aujourd'hui, moins l'investissement. Positive : l'action
  rapporte plus que le taux exigé.
* **TRI** (taux de rendement interne) : le taux qui annule la VAN.

Exemple : une action à 60 000 €
-------------------------------

.. code-block:: python

   from Facture import ActionPlanSummary, ProjectProfitability

   def rentabilite(**saisie):
       p = ProjectProfitability.Object()
       p.discount_rate, p.currency = 0.05, "€"          # taux de 5 %
       for nom, valeur in saisie.items():
           setattr(p, nom, valeur)
       p.calculate()
       return p

   p = rentabilite(investment=60000.0, annual_savings=11000.0, years=10)
   print(p.df.drop("Timestamp").to_string())

Sortie réelle :

.. code-block:: text

                                               ProjectProfitability
   Temps de retour simple                                  5.454545
   VAN                                                 24939.084221
   TRI                                                    12.870037
   À retenir               Rentable au taux choisi (VAN 24939,1 €).

L'action est remboursée en 5,5 ans. Sur 10 ans, elle rapporte 24 900 € de plus qu'un placement à 5 %.

La durée de vie change tout :

.. code-block:: python

   for duree in (5, 7, 10, 15):
       p = rentabilite(investment=60000.0, annual_savings=11000.0, years=duree)
       print(f"{duree:2d} ans : retour {p.payback:.1f} ans   VAN {p.npv:8.0f} €   TRI {p.irr_pct:5.1f} %")

Sortie réelle :

.. code-block:: text

    5 ans : retour 5.5 ans   VAN   -12376 €   TRI  -2.8 %
    7 ans : retour 5.5 ans   VAN     3650 €   TRI   6.7 %
   10 ans : retour 5.5 ans   VAN    24939 €   TRI  12.9 %
   15 ans : retour 5.5 ans   VAN    54176 €   TRI  16.5 %

Le temps de retour est le même partout. Seuls la VAN et le TRI voient qu'un équipement qui dure 5 ans fait perdre de
l'argent.

La synthèse d'un plan d'actions
-------------------------------

Chaque action porte son énergie économisée, son gain et son investissement :

.. code-block:: python

   s = ActionPlanSummary.Object()
   s.actions = [("Calorifugeage", 180, 9900, 12000),              # nom, MWh/an, €/an, €
                ("Fuites d'air comprimé", 95, 5200, 3000),
                ("Récupération sur fumées", 420, 23100, 85000),
                ("Éclairage LED", 60, 6600, 18000)]
   s.site_consumption, s.announced_savings = 6200, 760            # MWh/an
   s.energy_unit, s.currency = "MWh", "€"
   s.calculate()
   print(s.table.round(1).to_string())
   print(f"total : {s.total_energy:.0f} MWh/an, retour {s.total_payback:.0f} mois, "
         f"{s.site_share_pct:.0f} % de la consommation du site")
   print(s.message)

Sortie réelle :

.. code-block:: text

                            energie     gain  investissement  retour_mois   prix  atypique
   action                                                                                 
   Calorifugeage              180.0   9900.0         12000.0         14.5   55.0     False
   Fuites d'air comprimé       95.0   5200.0          3000.0          6.9   54.7     False
   Récupération sur fumées    420.0  23100.0         85000.0         44.2   55.0     False
   Éclairage LED               60.0   6600.0         18000.0         32.7  110.0      True
   total : 755 MWh/an, retour 32 mois, 12 % de la consommation du site
   Prix implicite à vérifier : Éclairage LED (médiane 55 €/MWh). Total par simple addition : majorant si des actions portent sur le même flux.

Le **prix implicite** est le gain divisé par l'énergie. L'éclairage ressort à 110 €/MWh, le double des autres. Ici, c'est
normal : il économise de l'électricité, pas du gaz. Dans un rapport d'audit, le même signal trahit souvent une erreur de
report.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 28 14 58

   * - Attribut
     - Défaut
     - Rôle
   * - ``investment``, ``annual_savings``, ``years``
     - à saisir
     - ``ProjectProfitability`` : investissement, gain annuel net constant, durée entière
   * - ``cash_flows``
     - ``None``
     - À la place des trois précédents : flux nets, année 0 comprise et négative
   * - ``discount_rate``
     - à saisir
     - Taux d'actualisation, en fraction : 0,05 pour 5 %
   * - ``actions``
     - à saisir
     - ``ActionPlanSummary`` : liste de ``(nom, énergie/an, gain/an, investissement)``
   * - ``site_consumption``
     - ``None``
     - Consommation du site, pour ``site_share_pct``
   * - ``announced_savings``
     - ``None``
     - Économie annoncée par l'audit, comparée au total
   * - ``price_tolerance``
     - ``0.05``
     - Écart à partir duquel un prix ou un total est signalé
   * - ``currency``, ``energy_unit``
     - ``''``
     - Libellés ; aucune conversion n'est faite

Variante : un gros entretien en cours de route
----------------------------------------------

15 000 € de remplacement la sixième année :

.. code-block:: python

   # variante : flux nets saisis année par année
   flux = [-60000] + [11000] * 5 + [11000 - 15000] + [11000] * 4
   p = rentabilite(cash_flows=flux)
   print(f"retour {p.payback:.1f} ans, VAN {p.npv:.0f} €, TRI {p.irr_pct}")
   print(p.message)

   for taux in (0.03, 0.05, 0.08, 0.12):
       print(f"taux {100*taux:4.0f} % : VAN {rentabilite(cash_flows=flux, discount_rate=taux).npv:7.0f} €")

Sortie réelle :

.. code-block:: text

   retour 6.3 ans, VAN 13746 €, TRI None
   Rentable au taux choisi (VAN 13745,9 €). Pas de TRI : les flux changent 3 fois de signe : le TRI peut ne pas être unique, la dichotomie n'en rendrait qu'un — utiliser la VAN.
   taux    3 % : VAN   21270 €
   taux    5 % : VAN   13746 €
   taux    8 % : VAN    4358 €
   taux   12 % : VAN   -5447 €

Le TRI n'est pas donné : avec plusieurs changements de signe, il peut en exister plusieurs. Comparez alors les VAN.

Cas refusés
-----------

.. code-block:: python

   def action_incomplete():
       s.actions = [("Calorifugeage", 180, 9900)]
       s.calculate()

   essais = [
       ("gain négatif", lambda: rentabilite(investment=60000.0, annual_savings=-100.0, years=10)),
       ("taux en pour cent", lambda: rentabilite(investment=60000.0, annual_savings=11000.0, years=10, discount_rate=5)),
       ("deux saisies à la fois", lambda: rentabilite(investment=60000.0, cash_flows=[-60000, 11000])),
       ("durée oubliée", lambda: rentabilite(investment=60000.0, annual_savings=11000.0)),
       ("action incomplète", action_incomplete),
   ]
   for nom, essai in essais:
       try:
           essai()
           print(nom, ": accepté")
       except ValueError as e:
           print(f"{nom} : {e}")

Sortie réelle :

.. code-block:: text

   gain négatif : gain annuel -100.0 : sans gain positif l'investissement n'est jamais remboursé
   taux en pour cent : taux d'actualisation 5 : fraction de 0 à 1 attendue (0,05 pour 5 %)
   deux saisies à la fois : flux nets saisis : vider aussi investissement, une seule saisie est lue
   durée oubliée : donnée manquante : durée
   action incomplète : action 1 : quatre valeurs attendues (nom, énergie, gain, investissement ; décimales : point, pas virgule)

Pièges
------

* **Le total du plan est un majorant.** Deux actions sur la même chaudière ne s'additionnent pas : la seconde agit sur une
  consommation déjà réduite.
* **Ni impôt, ni subvention, ni emprunt**, sauf si vous les mettez dans ``cash_flows``.
* **Prix de l'énergie constant.** Pour une hausse, saisissez des flux croissants.
* **Monnaie constante** : prenez un taux d'actualisation hors inflation.

Dans PyqtSimulator
------------------

Deux nœuds autonomes : **« Rentabilité (retour, VAN, TRI) »** (op 805) et **« Synthèse des actions d'audit »** (op 806).

Scènes livrées : :doc:`../interface/scenes/audit_rentabilite_retour_van_et_tri_towler_2022_ex_9_4` et
:doc:`../interface/scenes/audit_synthese_de_huit_actions_donnees_algerie_da`.

.. admonition:: Validation : Towler et Sinnott 2022, BREF efficacité énergétique 2009
   :class: validation

   Valeurs reprises du test ``test/Reference/test_vb151_droite_rentabilite_actions.py`` de la bibliothèque.

   .. list-table::
      :header-rows: 1
      :widths: 52 18 18 12

      * - Cas
        - Publié
        - Modèle
        - Écart
      * - VAN à 12 % (Towler 2022, exemple 9.4, p. 320)
        - 146,40 M$
        - 146,398 M$
        - 0
      * - TRI, même exemple
        - 44,35 %
        - 44,348 %
        - 0
      * - VAN à 5 % (BREF 2009, tableau 3.26, p. 225)
        - 536 €
        - 536,5 €
        - +0,1 %
      * - TRI, même tableau
        - 6,7 %
        - 7,16 %
        - +0,5 point

   Le TRI imprimé dans le BREF est faux : à 6,7 %, la VAN vaut encore 106 €.

   **Non validé** : la synthèse des actions n'a pas de cas publié. Son calcul est vérifié à la main.

Voir aussi
----------

* :doc:`../007-ipmvp/droite_energie_production` : prouver l'économie après travaux ;
* :doc:`etudes_tarifaires_sonelgaz` : gains tarifaires en Algérie ;
* :doc:`guide_audit_facture` : contrôler les factures avant de chiffrer un gain ;
* :doc:`bilan_cogeneration` et :doc:`facture_generique` : gain annuel d'une cogénération, d'une pointe écrêtée.
