.. _remplacement-equipement:

Remplacement d'un équipement : économie et temps de retour
==========================================================

Pour chiffrer une chaudière, un moteur, un groupe froid, une pompe ou une lampe plus efficace : indiquez le besoin,
les deux rendements et le prix de l'énergie. ``Facture.EquipmentReplacement`` donne les deux consommations,
l'économie annuelle et le temps de retour simple.

.. math::

   E_{avant} = \frac{P_{utile} \times h \times c}{\eta_{avant}}, \qquad
   \text{économie} = E_{avant}\left(1 - \frac{\eta_{avant}}{\eta_{après}}\right)

``c`` est le taux de charge (0 à 1). Les rendements sont des fractions (0,85), ou des COP pour le froid et les pompes à chaleur.

Premier calcul : un groupe froid
--------------------------------

.. code-block:: python

    from Facture.EquipmentReplacement import Object as Remplacement

    # Krarti (2011), exemple 9.2 ; repris par Desai (2015), exemple 9.2 en roupies
    groupe = Remplacement()
    groupe.useful_power = 800          # kW de froid
    groupe.hours = 1000                # h/an à pleine puissance
    groupe.efficiency_before = 3.5     # COP moyen saisonnier
    groupe.efficiency_after = 4.5
    groupe.energy_price = 6            # roupies/kWh
    groupe.investment = 750000         # surcoût du groupe neuf
    groupe.currency = "roupies"
    groupe.calculate()
    print(f"Économie : {groupe.savings:.0f} kWh/an ({groupe.savings_pct:.1f} %)")
    print(f"Gain : {groupe.annual_gain:.0f} roupies/an, retour en {groupe.payback:.2f} ans")

Sortie réelle :

.. code-block:: text

   Économie : 50794 kWh/an (22.2 %)
   Gain : 304762 roupies/an, retour en 2.46 ans

Le livre publie 50 800 kWh, 304 800 roupies et moins de deux ans et demi.

Partir d'une consommation constatée
-----------------------------------

Si vous avez la facture, saisissez ``use_before`` et laissez ``useful_power`` et ``hours`` vides. Les deux saisies
ensemble sont refusées : une seule doit fixer la consommation.

.. code-block:: python

    chaudiere = Remplacement()
    chaudiere.use_before = 1200000     # kWh PCS relevés sur un an
    chaudiere.efficiency_before = 0.80
    chaudiere.efficiency_after = 0.92
    chaudiere.calculate()
    print(chaudiere.message)

Sortie réelle :

.. code-block:: text

   156522 kWh économisés par an.

Sans prix ni investissement, l'économie est calculée et le temps de retour reste vide.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 32 14 54

   * - Attribut
     - Défaut
     - Rôle
   * - ``useful_power``
     - vide
     - Puissance utile en kW : arbre, froid ou chaleur
   * - ``hours``
     - vide
     - Heures de marche par an
   * - ``load_factor``
     - 1,0
     - Taux de charge moyen, de 0 à 1
   * - ``use_before``
     - vide
     - Consommation annuelle constatée, à la place des trois lignes précédentes
   * - ``efficiency_before``, ``efficiency_after``
     - vide
     - Rendements (0,85) ou COP (3,5) avant et après
   * - ``energy_price``
     - vide
     - Prix par unité d'énergie ; vide = gain non chiffré
   * - ``investment``
     - vide
     - Surcoût ou investissement ; vide = pas de temps de retour
   * - ``energy_unit``, ``currency``
     - kWh, vide
     - Libellés seulement : aucune conversion

Variante : le même groupe à 60 % de charge, pour trois COP. Un écart de prix entre deux machines se compare à cet écart de gain.

.. code-block:: python

    # variante : 60 % de charge en moyenne, gain comparé pour trois COP
    for cop in (4.0, 4.5, 5.0):
        essai = Remplacement()
        essai.useful_power, essai.hours, essai.load_factor = 800, 3000, 0.6
        essai.efficiency_before, essai.efficiency_after = 3.5, cop
        essai.energy_price, essai.currency = 0.10, "EUR"
        essai.calculate()
        print(f"COP {cop} : {essai.savings:.0f} kWh/an, {essai.annual_gain:.0f} EUR/an")

Sortie réelle :

.. code-block:: text

   COP 4.0 : 51429 kWh/an, 5143 EUR/an
   COP 4.5 : 91429 kWh/an, 9143 EUR/an
   COP 5.0 : 123429 kWh/an, 12343 EUR/an

Limites
-------

- **Même besoin avant et après.** Si le nouvel équipement change les heures ou la charge, faites deux calculs.
- **Rendement moyen annuel**, pas le rendement nominal de la plaque.
- **Temps de retour simple.** Pour la VAN et le TRI, reprenez le gain dans :doc:`rentabilite_actions`.

Dans PyqtSimulator et sur le site
---------------------------------

Nœud « Remplacement d'équipement (économie) ». Les scènes sont dans **Exemples > 10 - Audit, comptage et tarifs > Économies d'énergie**.
Chacune rejoue des exemples résolus d'un livre d'audit et note l'écart avec la valeur publiée.

.. list-table::
   :header-rows: 1
   :widths: 48 52

   * - Scène
     - Cas rejoués
   * - Remplacements à meilleur rendement (Krarti 2011)
     - moteur, transformateur, chaudière, groupe froid, eau glacée
   * - Électricité, avant et après (Krarti 2011)
     - condensateurs, éclairage, section de câble
   * - Groupe froid, courroie, moteur et pompe (Desai)
     - exemples 9.2, 11.3, 11.4 et 12.A.3
   * - Vitesse variable et rognage de roue (Desai)
     - exemples 9.1, 12.A.1, 12.A.2 et 12.A.4
   * - Chaudières, rendement et excès d'air (Desai)
     - exemples 4.1 et 4.3
   * - Conduites de vapeur et calorifuge (Desai)
     - exemples 7.2, 7.3, 15.1 et 15.2
   * - Échangeurs et tour de refroidissement (Desai)
     - exemples 16.1 à 16.3 et 12.C.1
   * - Enveloppe, consigne et portes (Doty)
     - température d'équilibre, consigne, sas, cheminée
   * - Ventilateurs, froid, eau et air neuf (Doty)
     - gaine, froid d'une chaleur interne, osmose, hotte
   * - Sidérurgie, actions et pont roulant (Dutta)
     - quatre actions d'aciérie, résistances rotoriques
   * - Four à induction et six actions (Ashok Kumar)
     - four à induction, temps de retour publiés

.. warning::

   Certains résultats imprimés sont faux. Exemple : Desai 12.A.3 (p. 269 du PDF) publie 10,94 kW d'écart entre deux
   pompes de 8 000 m³/h à 40 m ; les données du livre donnent 83,9 kW. La note de chaque scène signale ces cas.

Validation
----------

- **M. Krarti**, *Energy Audit of Building Systems*, 2e éd., CRC Press, 2011, exemples 5.2, 5.5, 8.2, 9.2 et 9.3.
- **S. Desai**, *Handbook of Energy Audit*, McGraw Hill Education (India), 2015, exemples 9.2 et 11.4 : écart de 0,1 % au plus.
- Tests : ``test/Reference/test_vb164_livres_audit.py``, ``test_vb164_desai_electricite.py``, ``test_vb164_desai_thermique.py``,
  ``test_vb164_doty_et_industries.py``.
