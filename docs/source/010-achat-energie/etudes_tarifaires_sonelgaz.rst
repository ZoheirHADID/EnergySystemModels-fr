.. _etudes_tarifaires_sonelgaz:

Algérie : optimiser un contrat Sonelgaz
=======================================

.. figure:: ../images/scene_etude_tarifaire_sonelgaz_12_mois_formation_auditeur_dz.svg
   :alt: Scène PyqtSimulator : étude tarifaire Sonelgaz sur 12 mois
   :align: center
   :width: 385px

   La scène livrée : un site de 12 mois au tarif 41.

À quoi ça sert
--------------

Ces deux études partent de 12 mois de factures et chiffrent ce qu'un site algérien gagnerait à changer son contrat :

.. list-table::
   :header-rows: 1
   :widths: 30 30 40

   * - Énergie
     - Classe
     - Actions chiffrées
   * - Électricité en haute tension A
     - ``SonalgazTariffStudy``
     - Tarif T41 à T44, puissance souscrite, énergie réactive, heures de pointe
   * - Gaz en moyenne pression
     - ``SonalgazGasTariffStudy``
     - Tarif T21 ou T22

Vocabulaire de la facture : la **PMD** est la puissance mise à disposition (souscrite), la **PMA** la puissance maximale
absorbée dans le mois.

Exemple : un site de 11 GWh par an
----------------------------------

.. code-block:: python

   from Facture import SonalgazGasTariffStudy, SonalgazTariffStudy

   def etudier(**reglages):
       e = SonalgazTariffStudy.Object()
       e.annee, e.code_tarif, e.PMD_kW = 2024, "41", 5000          # contrat actuel
       # 12 mois, de janvier à décembre
       e.nuit_kWh = [202804, 217993, 201167, 115193, 286333, 146835, 247031, 369583, 305021, 281545, 275533, 297475]
       e.pointe_kWh = [141759, 145327, 118498, 97162, 133493, 137673, 173535, 217986, 218291, 193899, 167396, 183022]
       e.pleines_kWh = [428565, 458237, 405548, 327567, 480865, 454277, 536368, 666547, 663819, 574883, 571505, 548635]
       e.reactif_kvarh = [485430, 582356, 507710, 390895, 595144, 516419, 636086, 818822, 798883, 726059, 679923, 689292]
       e.PMA_kW = [2726, 2520, 2862, 2322, 2877, 2974, 3023, 3165, 3322, 3028, 3059, 2847]
       for nom, valeur in reglages.items():
           setattr(e, nom, valeur)
       e.calculate()
       return e

   e = etudier(cos_phi_vise=0.90, part_pointe_deplacee=0.10)
   def espace(x):
       return f"{x:,.0f}".replace(",", " ")

   for tarif in ("T41", "T42", "T43", "T44"):
       print(f"{tarif} : {espace(getattr(e, 'cout_' + tarif + '_DA'))} DA/an")
   print("tarif le moins cher :", e.tarif_optimal)

Sortie réelle :

.. code-block:: text

   T41 : 46 277 804 DA/an
   T42 : 51 101 189 DA/an
   T43 : 55 129 228 DA/an
   T44 : 60 741 240 DA/an
   tarif le moins cher : T41

Le site est déjà au bon tarif. Les gains viennent d'ailleurs :

.. code-block:: python

   print(f"{'':42s}{'coût (DA/an)':>14s}{'gain':>12s}")
   for action, cout, gain in e.cascade:
       print(f"{action:42s}{espace(cout):>14s}{espace(gain):>12s}")
   print(f"gain cumulé : {e.gain_cumule_pct:.1f} %")

Sortie réelle :

.. code-block:: text

                                               coût (DA/an)        gain
   Situation actuelle, T41, PMD 5000 kW          46 277 804           0
   PMD au palier de 4000 kW                      45 908 666     369 138
   Compensation au cos phi visé                  44 843 574   1 065 091
   Pointe déplacée vers la nuit                  43 077 782   1 765 792
   Tarif T41 conservé                            43 077 782           0
   gain cumulé : 6.9 %

* **PMD** : la plus forte PMA est de 3 322 kW. Le palier de 4 000 kW suffit, sans aucun travaux.
* **Énergie réactive** : comparez ce gain annuel au prix d'une batterie de condensateurs.
* **Heures de pointe** : déplacer 10 % de cette énergie vers la nuit rapporte le plus.

Les gains de ce tableau s'additionnent : chaque ligne repart de la facture précédente. Les attributs ``gain_PMD_DA``,
``gain_reactif_DA`` et ``gain_pointe_DA`` chiffrent au contraire chaque action prise seule.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 30 14 56

   * - Attribut
     - Défaut
     - Rôle
   * - ``annee``
     - à saisir
     - Année civile des 12 factures
   * - ``nuit_kWh``, ``pointe_kWh``, ``pleines_kWh``
     - à saisir
     - Énergies **facturées**, 12 valeurs de janvier à décembre
   * - ``reactif_kvarh``, ``PMA_kW``
     - à saisir
     - Énergie réactive et puissance maximale absorbée, 12 valeurs
   * - ``code_tarif``, ``PMD_kW``
     - ``'41'``, à saisir
     - Contrat actuel
   * - ``cos_phi_vise``
     - ``None``
     - Cos φ après compensation. Vide : pas de compensation étudiée.
   * - ``part_pointe_deplacee``
     - ``0``
     - Part de l'énergie de pointe reportée la nuit, de 0 à 1
   * - ``taxe_habitation_DA``
     - ``None``
     - Taxe d'habitation mensuelle ; vide, celle du module de facture
   * - ``gaz_th``, ``DMD_th_h``
     - à saisir
     - Gaz : consommation des 12 mois (th) et débit mis à disposition (th/h)

Variante : le gaz, T21 ou T22
-----------------------------

Le T21 a un abonnement plus cher et une énergie moins chère. Il convient donc aux gros consommateurs. La classe donne le
seuil entre les deux :

.. code-block:: python

   # variante : consommation mensuelle et débit mis à disposition
   def gaz(par_mois, debit=1000, tarif="22"):
       g = SonalgazGasTariffStudy.Object()
       g.annee, g.code_tarif = 2024, tarif
       g.DMD_th_h, g.gaz_th = debit, [par_mois] * 12
       g.calculate()
       return g

   for th in (30000, 60000, 100000, 200000):
       g = gaz(th)
       print(f"{th:6d} th/mois : {g.tarif_optimal} le moins cher, gain {g.gain_DA:7.0f} DA/an en quittant le T22")
   for debit in (500, 1000, 5000):
       print(f"débit de {debit:4d} th/h : seuil à {gaz(100000, debit).seuil_th_mois:6.0f} th/mois")

Sortie réelle :

.. code-block:: text

    30000 th/mois : T22 le moins cher, gain       0 DA/an en quittant le T22
    60000 th/mois : T22 le moins cher, gain       0 DA/an en quittant le T22
   100000 th/mois : T21 le moins cher, gain   79761 DA/an en quittant le T22
   200000 th/mois : T21 le moins cher, gain  395063 DA/an en quittant le T22
   débit de  500 th/h : seuil à  53417 th/mois
   débit de 1000 th/h : seuil à  74703 th/mois
   débit de 5000 th/h : seuil à 244993 th/mois

Plus le débit souscrit est grand, plus il faut consommer pour que le T21 soit intéressant.

Cas refusés
-----------

.. code-block:: python

   essais = [
       ("11 mois", lambda: etudier(PMA_kW=[2726] * 11)),
       ("tarif basse tension", lambda: etudier(code_tarif="11")),
       ("cos phi impossible", lambda: etudier(cos_phi_vise=1.2)),
       ("trop de puissance", lambda: etudier(PMA_kW=[16000] * 12)),
       ("gaz en T11", lambda: gaz(30000, tarif="11")),
   ]
   for nom, essai in essais:
       try:
           essai()
           print(nom, ": accepté")
       except ValueError as x:
           print(f"{nom} : {x}")
   print("année 2026 :", etudier(annee=2026).avertissement)

Sortie réelle :

.. code-block:: text

   11 mois : PMA : liste de 12 valeurs attendue, de janvier à décembre
   tarif basse tension : Tarif actuel '11' : 41, 42, 43, 44 attendu
   cos phi impossible : Cos phi visé : valeur 1.2 hors du domaine (plus de 0, au plus 1)
   trop de puissance : PMA de 16000 kW : au-delà de la plus forte PMD HTA (15000 kW)
   gaz en T11 : Tarif actuel '11' : 21 ou 22 attendu
   année 2026 : barème de 2016 non confirmé après le 31/03/2025

Pièges
------

* **Barème de 2016.** La dernière facture réelle qui le confirme date de mars 2025. Pour une période plus récente, l'étude
  calcule mais affiche une réserve : comparez une facture avant de conclure.
* **Énergies facturées, pas mesurées.** Si votre compteur est côté basse tension, Sonelgaz majore les relevés pour les pertes
  du transformateur.
* **La PMA ne baisse pas quand la pointe est déplacée.** Le gain sur la puissance n'est donc pas compté.
* ``kvar_moyen`` **n'est pas une puissance de batterie.** C'est une moyenne sur 24 h : une étude de compensation reste
  nécessaire.
* **Paliers de PMD** : ils viennent de la brochure de la CREG, qui cite une décision de 2013. La décision elle-même n'a pas
  été lue.

Dans PyqtSimulator
------------------

Deux nœuds autonomes : **« Étude tarifaire Sonelgaz (Algérie) »** (op 802) et **« Gaz Sonelgaz (Algérie) : T21 / T22 »**
(op 803).

Scènes livrées : :doc:`../interface/scenes/etude_tarifaire_sonelgaz_12_mois_formation_auditeur_dz` et
:doc:`../interface/scenes/gaz_sonelgaz_t21_contre_t22_algerie_creg_2016`.

.. admonition:: Validation : corrigé de la formation « Auditeur énergétique DZ », brochure CREG 2016
   :class: validation

   Valeurs reprises du test ``test/Facture/Algerie/test_sonalgaz_tariff_study.py`` de la bibliothèque. Le site de l'exemple
   ci-dessus est celui du corrigé.

   .. list-table::
      :header-rows: 1
      :widths: 40 24 24 12

      * - Grandeur
        - Corrigé
        - Modèle
        - Écart
      * - Coût annuel T41 (DA)
        - 46 277 803,62
        - 46 277 803,63
        - 0
      * - Coût annuel T42 (DA)
        - 51 101 188,82
        - 51 101 188,81
        - 0
      * - Coût annuel T43 (DA)
        - 55 129 227,80
        - 55 129 227,80
        - 0
      * - Coût annuel T44 (DA)
        - 60 738 624,06
        - 60 741 240,01
        - +0,004 %
      * - PMD de 5 000 à 4 000 kW (DA hors taxes)
        - 310 200
        - 310 200
        - 0
      * - Malus réactif (DA hors taxes)
        - 879 336,37
        - 879 336,37
        - 0

   L'écart du T44 vient du classeur, qui utilise 375,60 au lieu de 375,62 centimes par kWh.

   **Non validé** : la compensation, le déplacement de pointe, le gain cumulé et l'étude du gaz n'ont pas de corrigé. Pour le
   gaz, le seuil est vérifié par un calcul à la main avec les prix de la brochure.

Voir aussi
----------

* :doc:`guide_audit_facture` : recalculer une facture Sonelgaz, ligne par ligne ;
* :doc:`rentabilite_actions` : retour, VAN et TRI ;
* :doc:`../012-electrical/index` : compensation de l'énergie réactive.
