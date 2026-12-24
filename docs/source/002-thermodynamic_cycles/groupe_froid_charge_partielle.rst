.. _groupe_froid_charge_partielle:

Groupe froid à charge partielle — ``GroupeFroidChargePartielle``
================================================================

À quoi ça sert
--------------

Un groupe froid tourne rarement à pleine charge, et son EER change avec la charge. Ce modèle calcule
l'électricité appelée pour une demande de froid donnée, à partir de la **courbe de votre machine**.
Utilisez-le pour :

* estimer une consommation saisonnière ;
* comparer un gros groupe et plusieurs petits ;
* voir le poids des auxiliaires à faible charge.

:doc:`chiller` calcule le cycle au point nominal, mais son EER ne change pas quand on réduit le débit. Son
résultat peut servir ici d'EER nominal.

Exemple : un groupe à vis de 1 000 kW
-------------------------------------

.. code-block:: python

   from ThermodynamicCycles.ChillerPerf.part_load import CourbePLR, GroupeFroidChargePartielle

   # (charge %, puissance électrique %) d'un groupe à vis, relevées sur une courbe publiée
   releve = [(15, 23.9), (25, 29.7), (35, 36.1), (45, 42.6), (55, 51.3),
             (65, 60.7), (75, 71.4), (85, 82.3), (100, 100.0)]

   # la classe attend (taux de charge, EER / EER nominal), soit charge / puissance
   courbe = CourbePLR([(q / 100, q / w) for q, w in releve], plr_coupure=0.10)
   groupe = GroupeFroidChargePartielle(eer_nominal=5.0, courbe=courbe,
                                       puissance_aux_fixe_kW=8.0, puissance_aux_variable_kW=12.0)

   capacite = 1000.0
   print("demande   EER compresseur   électricité   EER avec auxiliaires")
   for demande in (1000, 750, 500, 250, 150):
       r = groupe.calculer(demande, capacite)
       print(f"{demande:5d} kW {r['eer_reel']:12.2f} {r['w_total_kW']:14.1f} kW {r['q_froid_kW'] / r['w_total_kW']:14.2f}")

Sortie réelle :

.. code-block:: text

   demande   EER compresseur   électricité   EER avec auxiliaires
    1000 kW         5.00          220.0 kW           4.55
     750 kW         5.25          159.8 kW           4.69
     500 kW         5.32          108.0 kW           4.63
     250 kW         4.21           70.4 kW           3.55
     150 kW         3.14           57.6 kW           2.60

L'EER du compresseur est meilleur à mi-charge qu'à pleine charge, puis il chute. Les auxiliaires accentuent la
chute : à 150 kW, l'EER complet n'est plus que de 2,60. L'EER nominal de 5 et les auxiliaires sont des valeurs
d'exemple.

.. figure:: ../images/002_groupe_froid_eer_charge.svg
   :alt: EER du compresseur, EER avec auxiliaires et puissance électrique du groupe à vis de 1 000 kW selon le taux de charge
   :align: center
   :width: 652px

   Le même groupe, demande balayée de 110 à 1 000 kW. À gauche, l'EER du compresseur culmine à 5,36 vers 55 % de
   charge ; avec les auxiliaires, le maximum tombe à 4,74 vers 65 %. Les points redonnent le tableau ci-dessus, par
   exemple 5,32 et 4,63 à 500 kW, 108,0 kW électriques à droite. Sous 15 % (bande rouge), le facteur est extrapolé
   à plat ; à 10 % et moins, le groupe est arrêté. La droite en tirets (EER 5 constant, sans auxiliaires) reste
   sous la puissance totale sur toute la plage, et l'écart grandit à faible charge : 57,6 kW contre 30 kW à 150 kW.

**Dans l'interface** : nœud « Groupe froid à charge partielle ». Une scène livrée reprend cette courbe :
:doc:`../interface/scenes/groupe_froid_a_charge_partielle_ashrae_2024_ch_43_fig_13`.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 30 14 56

   * - Paramètre
     - Défaut
     - Ce qu'il change
   * - ``points``
     - à saisir
     - Couples (taux de charge entre 0 et 1, EER / EER nominal). Au moins deux, issus du constructeur ou de
       mesures. Le point (1 ; 1) doit y figurer.
   * - ``plr_coupure``
     - ``0.25``
     - Taux de charge minimal. À cette valeur ou en dessous, le groupe est arrêté.
   * - ``eer_nominal``
     - à saisir
     - EER du compresseur à pleine charge, **sans** les auxiliaires saisis à part.
   * - ``puissance_aux_fixe_kW``
     - ``0``
     - Auxiliaires constants dès que le groupe tourne.
   * - ``puissance_aux_variable_kW``
     - ``0``
     - Auxiliaires à pleine charge, réduits en proportion de la charge.

Variante : un gros groupe ou deux petits
----------------------------------------

.. code-block:: python

   # variante : une saison, avec un groupe de 1 000 kW ou deux groupes de 500 kW
   saison = [(900, 100), (700, 400), (500, 900), (300, 1200), (150, 1400)]      # (kW demandés, heures)

   demi = GroupeFroidChargePartielle(eer_nominal=5.0, courbe=courbe,
                                     puissance_aux_fixe_kW=4.0, puissance_aux_variable_kW=6.0)

   def un_gros(demande):
       return groupe.calculer(demande, 1000.0)["w_total_kW"]

   def deux_petits(demande):
       n = 1 if demande <= 500 else 2            # le second ne démarre que si le premier ne suffit pas
       return n * demi.calculer(demande / n, 500.0)["w_total_kW"]

   froid = sum(q * h for q, h in saison)
   for nom, puissance in (("un groupe de 1 000 kW", un_gros), ("deux groupes de 500 kW", deux_petits)):
       elec = sum(puissance(q) * h for q, h in saison)
       print(f"{nom:23s} {froid / 1000:.0f} MWh de froid, {elec / 1000:.1f} MWh électriques, EER saisonnier {froid / elec:.2f}")

   print(f"calcul à EER nominal    {froid / 5.0 / 1000:.1f} MWh électriques")

Sortie réelle :

.. code-block:: text

   un groupe de 1 000 kW   1390 MWh de froid, 350.1 MWh électriques, EER saisonnier 3.97
   deux groupes de 500 kW  1390 MWh de froid, 308.7 MWh électriques, EER saisonnier 4.50
   calcul à EER nominal    278.0 MWh électriques

Deux petits groupes consomment ici 12 % de moins, car un seul tourne pendant les heures peu chargées. Le calcul
à EER nominal, lui, oublie un cinquième de la consommation du gros groupe. Les heures de la saison sont un
exemple : remplacez-les par les vôtres.

Cas limites
-----------

.. code-block:: python

   for nom, calcul in (
           ("un seul point", lambda: CourbePLR([(1.0, 1.0)])),
           ("charge en %", lambda: CourbePLR([(25, 0.8), (100, 1.0)])),
           ("demande négative", lambda: groupe.calculer(-50.0, capacite))):
       try:
           calcul()
           print(nom, ": accepté")
       except ValueError as exc:
           print(f"{nom} : {exc}")

   # acceptés, mais avec un avertissement à lire
   for demande in (80, 120, 1300):
       r = groupe.calculer(demande, capacite)
       print(f"{demande} kW demandés : {r['q_froid_kW']:.0f} kW rendus, {r['non_couvert_kW']:.0f} kW non couverts, "
             f"{r['w_comp_kW']:.1f} kW au compresseur")
       print("   ", r["avertissements"][0])

Sortie réelle :

.. code-block:: text

   un seul point : il faut au moins deux points (PLR, facteur) mesures : une courbe PLR ne se deduit pas, elle s'essaie (AHRI 550/590, EN 14511) ou vient du constructeur
   charge en % : les PLR doivent etre dans [0 ; 1] (recu 25.00 a 100.00)
   demande négative : demande de froid negative (-50.0) : une machine ne produit pas de chaleur par ce modele
   80 kW demandés : 0 kW rendus, 80 kW non couverts, 0.0 kW au compresseur
       PLR = 0.080 sous le seuil de coupure 0.10 : groupe a l'arret, la demande n'est pas couverte
   120 kW demandés : 120 kW rendus, 0 kW non couverts, 38.2 kW au compresseur
       PLR = 0.120 hors de la plage mesuree [0.15 ; 1.00] : facteur extrapole a plat
   1300 kW demandés : 1000 kW rendus, 300 kW non couverts, 200.0 kW au compresseur
       PLR = 1.300 > 1 : la demande depasse la capacite, le groupe ne peut la fournir seul (appoint ou seconde machine requis)

.. figure:: ../images/002_courbe_plr_facteur.svg
   :alt: Facteur EER sur EER nominal de la CourbePLR de l'exemple et puissance relative du compresseur selon le taux de charge
   :align: center
   :width: 652px

   La ``CourbePLR`` de l'exemple, taux de charge balayé de 0 à 100 %. À gauche, le facteur interpolé passe par
   les 9 points saisis, culmine à 1,072 vers 55 % et vaut 1,064 à 50 % (EER 5,32 à 500 kW dans le tableau). Entre 10
   et 15 % (bande beige), il reste à 0,628, la valeur du premier point ; à 10 % et moins (bande rouge), il vaut 0 :
   groupe arrêté. À droite, la puissance du compresseur en % de sa valeur nominale : 19,1 % à 12 % de charge,
   soit les 38,2 kW au compresseur pour 120 kW ci-dessus. Les 14 points de contrôle (croix) sont ceux de la
   section « Contrôle » plus bas.

**Au-delà de la capacité, le groupe rend sa capacité.** Pour 1 300 kW demandés à un groupe de 1 000 kW, vous lisez 1 000 kW
dans ``q_froid_kW`` et 300 kW dans ``non_couvert_kW``. Jusqu'à la version 202612230300, le modèle rendait 1 300 kW : refaites
les bilans où la demande dépassait la capacité.

Pièges
------

* **``eer_reel`` ne compte pas les auxiliaires.** Pour l'EER complet, divisez ``q_froid_kW`` par
  ``w_total_kW``.
* **Les auxiliaires ne doivent être comptés qu'une fois.** Si l'EER du constructeur les inclut déjà, laissez
  les deux puissances à zéro.
* **La courbe vaut pour ses conditions d'essai.** Celle de l'exemple suppose une eau de condenseur plus froide
  à charge réduite. À température constante, la même figure donne une puissance plus élevée.
* **Sous le seuil, la demande n'est pas couverte.** Le modèle ne simule pas les marches-arrêts. Additionnez
  ``q_froid_kW``, pas la demande, et contrôlez le cumul de ``non_couvert_kW`` sur la saison.
* **Sous le premier point mesuré, l'EER est supposé constant** : la consommation est sous-estimée.

Contrôle : la courbe publiée par l'ASHRAE
-----------------------------------------

.. code-block:: python

   # points de la même courbe qui n'ont pas servi à la construire
   controle = {18: 25.6, 22: 27.8, 28: 31.7, 32: 34.1, 42: 40.8, 48: 45.4, 52: 48.9, 58: 53.8,
               62: 57.7, 68: 63.8, 72: 68.1, 78: 74.7, 82: 78.9, 88: 85.7}

   def puissance_relative(q):
       return 100 * groupe.calculer(q * 10.0, capacite)["w_comp_kW"] / (capacite / 5.0)

   for q in (22, 52, 72, 88):
       print(f"charge {q} % : lu {controle[q]:.1f} %, modèle {puissance_relative(q):.1f} %")
   print(f"écart maximal sur {len(controle)} points : "
         f"{max(abs(puissance_relative(q) - w) for q, w in controle.items()):.2f} point")
   print(f"charge 12 %, sous le premier point : lu 22.4 %, modèle {puissance_relative(12):.1f} %")

Sortie réelle :

.. code-block:: text

   charge 22 % : lu 27.8 %, modèle 28.3 %
   charge 52 % : lu 48.9 %, modèle 48.7 %
   charge 72 % : lu 68.1 %, modèle 68.1 %
   charge 88 % : lu 85.7 %, modèle 85.7 %
   écart maximal sur 14 points : 0.50 point
   charge 12 %, sous le premier point : lu 22.4 %, modèle 19.1 %

.. admonition:: Validation : ASHRAE 2024, figure 13
   :class: validation

   **Source** : *ASHRAE Handbook, HVAC Systems and Equipment*, 2024 (SI), chapitre 43, figure 13, p. 43.15 : groupe
   à vis, eau de condenseur abaissée de 5 K. Figure relue ; les valeurs sont celles relevées sur l'image par le
   test de la bibliothèque, à 0,3 point près.
   **Montage** : courbe construite sur 9 points, comparée à 14 autres points (code ci-dessus). Les puissances
   sont en % de la puissance nominale du compresseur.

   .. list-table::
      :header-rows: 1
      :widths: 34 22 22 22

      * - Point
        - Lu
        - Modèle
        - Écart
      * - Charge 22 %
        - 27,8 %
        - 28,3 %
        - +0,5 point
      * - Charge 52 %
        - 48,9 %
        - 48,7 %
        - −0,2 point
      * - Charge 72 %
        - 68,1 %
        - 68,1 %
        - moins de 0,1 point
      * - Charge 88 %
        - 85,7 %
        - 85,7 %
        - moins de 0,1 point
      * - Charge 12 % (hors courbe)
        - 22,4 %
        - 19,1 %
        - −3,3 points

   **Ce que disent les chiffres.** Entre les points saisis, l'interpolation reste à 0,5 point au plus. Sous le premier
   point, elle sous-estime la puissance.

   **Conclusion.** L'interpolation est validée sur une courbe type, pas sur une machine mesurée. Les auxiliaires,
   la saison et les indices normalisés (IPLV, SEER) ne sont pas contrôlés.

Voir aussi
----------

- :doc:`chiller` — le cycle au point nominal, et le modèle de Gordon & Ng qui tient compte des températures d'eau ;
- :doc:`compressor` — le rendement d'un compresseur à charge partielle ;
- :doc:`stockage_glace` — produire la glace la nuit pour réduire le groupe et la pointe.
