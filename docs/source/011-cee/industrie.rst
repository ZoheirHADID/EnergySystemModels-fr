.. _cee_industrie:

==========
Industrie
==========

Utilités (moteurs, chaudières, froid, air comprimé, chaleur fatale),
bâtiment industriel et enveloppe outre-mer.

Variateur électronique de vitesse
---------------------------------

Sur une pompe de 75 kW (IND-UT-102), puis sur un ventilateur de 30 kW : le forfait par kW ne change pas, c'est la puissance qui fait le volume.

.. warning::

   **29 fiches ont été supprimées à l'automne 2026** : 27 le 29 octobre, BAR-TH-168 le
   4 novembre, BAR-TH-159 le 25 novembre. Pour un engagement postérieur, le calcul rend 0 avec
   une alerte (version 202612100005 ou plus récente). Liste et opérations encore admises :
   :ref:`cee_fiches_supprimees_2026`.

Tableau du secteur
------------------

**40 fiches** de ce secteur au catalogue (engagements possibles du 01/01/2015 au 28/09/2026 ; 32 ont un calcul codé), une ligne par fiche : nom, désignation, fonction Python, valeurs des paramètres et dates de validité.

La colonne **dates de validité** donne la période d'engagement : une opération n'ouvre droit à certificats que si elle est **engagée** entre ces deux jours. Les fiches **abrogées** restent au tableau (elles ont servi : un engagement antérieur à leur date de fin reste valable) et portent leur date de fin ; celles dont le calcul n'est pas codé sont marquées comme telles, avec « — » dans la colonne de la fonction. Règles détaillées : :doc:`date_validite`.

Les valeurs de l'avant-dernière colonne sont celles que **le code accepte** : ce sont les valeurs passées à ``calcul_CEE`` par les appels ci-dessous, exécutés à chaque construction de cette page (le banc compare la sortie publiée à la sortie réelle). Quand la docstring de la fiche ne cite aucune valeur, la cellule donne la **valeur testée** (``ex.``) et les bornes qu'elle énonce, plutôt qu'une liste inventée.

.. code-block:: python

   from CEE.CEE import calcul_CEE

   def mwh(kwh):
       return f"{kwh / 1000:,.1f} MWh cumac".replace(",", " ")

   print("IND-BA-110 : " + mwh(calcul_CEE("IND-BA-110", date_engagement="2026-09-28", type_chauffage='convectif', fonctionnement='3*8h_ArrWE', hauteur=12, puissance_nominale=500, zone='H1')))
   print("IND-BA-113 : " + mwh(calcul_CEE("IND-BA-113", date_engagement="2026-09-28", surface=500, zone='H1')))
   print("IND-BA-114 : " + mwh(calcul_CEE("IND-BA-114", date_engagement="2026-09-28", surface=500)))
   print("IND-BA-117 : " + mwh(calcul_CEE("IND-BA-117", date_engagement="2026-09-28", type_appareil='radiant', fonctionnement='3*8h_ArrWE', puissance_nominale=50, zone='H1')))
   print("IND-EN-101 : " + mwh(calcul_CEE("IND-EN-101", date_engagement="2026-09-28", type_construction='existant', surface=200)))
   print("IND-EN-102 : " + mwh(calcul_CEE("IND-EN-102", date_engagement="2026-09-28", type_construction='existant', surface=200)))
   print("IND-UT-102 : " + mwh(calcul_CEE("IND-UT-102", date_engagement="2026-09-28", application='pompage', puissance_nominale=75)))
   print("IND-UT-103 : " + mwh(calcul_CEE("IND-UT-103", date_engagement="2026-09-28", fonctionnement='3*8h_ArrWE', Department=75, Heat_Use='chauffage de locaux', puissance_nominale=100)))
   print("IND-UT-104 : " + mwh(calcul_CEE("IND-UT-104", date_engagement="2026-09-28", fonctionnement='3*8h_ArrWE', puissance_nominale=5000)))
   print("IND-UT-105 : " + mwh(calcul_CEE("IND-UT-105", date_engagement="2026-09-28", fonctionnement='3*8h_ArrWE', puissance_nominale=5000)))
   print("IND-UT-113 : " + mwh(calcul_CEE("IND-UT-113", date_engagement="2026-09-28", type_condensation='air_sec', delta_T=10, fonctionnement='3*8h_ArrWE', puissance_nominale=500)))
   print("IND-UT-114 : " + mwh(calcul_CEE("IND-UT-114", date_engagement="2026-09-28", application='pompage', puissance_nominale=75)))
   print("IND-UT-115 : " + mwh(calcul_CEE("IND-UT-115", date_engagement="2026-09-28", puissance_nominale=500)))
   print("IND-UT-116 : " + mwh(calcul_CEE("IND-UT-116", date_engagement="2026-09-28", type_condensation='eau', puissance_nominale=500, zone='H1')))
   print("IND-UT-118 : " + mwh(calcul_CEE("IND-UT-118", date_engagement="2026-09-28", nature='recuperateur_fumees', fonctionnement='3*8h_ArrWE', puissance_nominale=5000, temperature_fumees=400)))
   print("IND-UT-120 : " + mwh(calcul_CEE("IND-UT-120", date_engagement="2026-09-28", puissance_nominale=100)))
   print("IND-UT-122 : " + mwh(calcul_CEE("IND-UT-122", date_engagement="2026-09-28", fonctionnement='3*8h_ArrWE', puissance_nominale=100)))
   print("IND-UT-124 : " + mwh(calcul_CEE("IND-UT-124", date_engagement="2026-09-28", nb_compresseurs=3, type_sequenceur='avec', puissance_nominale=100)))
   print("IND-UT-125 : " + mwh(calcul_CEE("IND-UT-125", date_engagement="2026-09-28", fonctionnement='3*8h_ArrWE', puissance_nominale=5000, zone='A')))
   print("IND-UT-127 : " + mwh(calcul_CEE("IND-UT-127", date_engagement="2026-09-28", type_transmission='poulie_courroie_synchrone', puissance_nominale=75)))
   print("IND-UT-129 : " + mwh(calcul_CEE("IND-UT-129", date_engagement="2026-09-28", nature='electrique_neuve', fonctionnement='3*8h_ArrWE', puissance_nominale=500)))
   print("IND-UT-130 : " + mwh(calcul_CEE("IND-UT-130", date_engagement="2026-09-28", fonctionnement='3*8h_ArrWE', puissance_nominale=5000)))
   print("IND-UT-131 : " + mwh(calcul_CEE("IND-UT-131", date_engagement="2026-09-28", fonctionnement='3*8h_ArrWE', Temperature=75, Geometry='plan', S=100)))
   print("IND-UT-132 : " + mwh(calcul_CEE("IND-UT-132", date_engagement="2026-09-28", puissance_utile=75)))
   print("IND-UT-133 : " + mwh(calcul_CEE("IND-UT-133", date_engagement="2026-09-28", heures_fonctionnement=2000, taux_freinage=0.30, puissance_utile=75)))
   print("IND-UT-134 : " + mwh(calcul_CEE("IND-UT-134", date_engagement="2026-09-28", fonctionnement='3*8h_ArrWE', duree_contrat=3, puissance_nominale=500, prix_mwh_cumac=5)))
   print("IND-UT-135 : " + mwh(calcul_CEE("IND-UT-135", date_engagement="2026-09-28", fonctionnement='3*8h_ArrWE', Department=75, Supply_Temperature=12, puissance_nominale=500)))
   print("IND-UT-137 : " + mwh(calcul_CEE("IND-UT-137", date_engagement="2026-09-28", Q=1000, Eelec=300)))
   print("IND-UT-138 : " + mwh(calcul_CEE("IND-UT-138", date_engagement="2026-09-28", D=5000, Precup=300, rendement=0.4, Pconso=50)))
   print("IND-UT-139 : " + mwh(calcul_CEE("IND-UT-139", date_engagement="2026-09-28", rendement=0.9, capacite_stockage=100, nb_cycles=200)))
   print("IND-UT-140 : " + mwh(calcul_CEE("IND-UT-140", date_engagement="2026-09-28", fonctionnement='3*8h_ArrWE', debit_air=10)))
   print("IND-UT-141 : " + mwh(calcul_CEE("IND-UT-141", date_engagement="2026-09-28", puissance_thermique_nominale=6, puissance_remplacee=5)))

Sorties de référence du secteur
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Sortie réelle :

.. code-block:: text

   IND-BA-110 : 3 600.0 MWh cumac
   IND-BA-113 : 1 700.0 MWh cumac
   IND-BA-114 : 8 550.0 MWh cumac
   IND-BA-117 : 97.5 MWh cumac
   IND-EN-101 : 54.0 MWh cumac
   IND-EN-102 : 320.0 MWh cumac
   IND-UT-102 : 930.0 MWh cumac
   IND-UT-103 : 1 970.0 MWh cumac
   IND-UT-104 : 4 950.0 MWh cumac
   IND-UT-105 : 8 000.0 MWh cumac
   IND-UT-113 : 2 100.0 MWh cumac
   IND-UT-114 : 1 335.0 MWh cumac
   IND-UT-115 : 750.0 MWh cumac
   IND-UT-116 : 5 850.0 MWh cumac
   IND-UT-118 : 15 500.0 MWh cumac
   IND-UT-120 : 1 930.0 MWh cumac
   IND-UT-122 : 680.0 MWh cumac
   IND-UT-124 : 300.0 MWh cumac
   IND-UT-125 : 1 100.0 MWh cumac
   IND-UT-127 : 61.5 MWh cumac
   IND-UT-129 : 18 000.0 MWh cumac
   IND-UT-130 : 5 000.0 MWh cumac
   IND-UT-131 : 390.0 MWh cumac
   IND-UT-132 : 64.5 MWh cumac
   IND-UT-133 : 416.2 MWh cumac
   IND-UT-134 : 127.4 MWh cumac
   IND-UT-135 : 11 100.0 MWh cumac
   IND-UT-137 : 7.7 MWh cumac
   IND-UT-138 : 4 946.9 MWh cumac
   IND-UT-139 : 254.4 MWh cumac
   IND-UT-140 : 0.5 MWh cumac
   IND-UT-141 : 43 000.0 MWh cumac

.. figure:: ../images/011_cee_industrie_fiches.svg
   :alt: MWh cumac des 31 fiches CEE du secteur industrie, du plus petit au plus grand

   Les 31 montants ci-dessus en barres, sur une échelle logarithmique (ils
   s'étalent de 0,5 à 43 000 MWh cumac). Le grand écart est l'essentiel : la
   plus grosse fiche, ``IND-UT-141`` (43 000 MWh cumac avec 6 MW thermiques),
   vaut à elle seule **33 fois** la somme des dix plus petites (1 287 MWh cumac).
   Les montants dépendent des paramètres saisis — la page les rejoue à chaque
   construction sur des valeurs de référence, pas sur un cas réel.

.. list-table::
   :header-rows: 1
   :widths: 12 22 16 37 13

   * - Nom de la fiche
     - Désignation
     - Fonction Python
     - Valeurs possibles des paramètres
     - Dates de validité
   * - ``IND-BA-110``
     - Déstratificateur ou brasseur d'air
     - ``CEE.IND_BA_110(…)``
     - ``type_chauffage`` : ``'convectif'`` · ``fonctionnement`` : ``'3*8h_ArrWE'`` · ``hauteur`` : ex. 12 · ``puissance_nominale`` : ex. 500 · ``zone`` : ``'H1'`` · ``Department`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3``
     - en vigueur, du 01/01/2015 au 31/07/2030
   * - ``IND-BA-112``
     - Système de récupération de chaleur sur une tour aéroréfrigérante
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2015 au 31/07/2025
   * - ``IND-BA-113``
     - Lanterneaux d’éclairage zénithal (France Métropolitaine)
     - ``CEE.IND_BA_113(…)``
     - ``surface`` : ex. 500 · ``zone`` : ``'H1'`` · ``Department`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3``
     - en vigueur depuis le 26/07/2017, sans fin connue
   * - ``IND-BA-114``
     - Conduits de lumière naturelle
     - ``CEE.IND_BA_114(…)``
     - ``surface`` : ex. 500 · ``zone_geographique`` : ``"metropole"``, ``"outremer"``
     - **supprimée le 29/10/2026**, ouverte depuis le 20/03/2015
   * - ``IND-BA-115``
     - Tubes à LED à éclairage hémisphérique
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 29/06/2015 au 31/03/2019
   * - ``IND-BA-116``
     - Luminaires à modules LED
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 22/12/2017 au 24/02/2026
   * - ``IND-BA-117``
     - Chauffage décentralisé performant
     - ``CEE.IND_BA_117(…)``
     - ``type_appareil`` : ``'radiant'`` · ``fonctionnement`` : ``'3*8h_ArrWE'`` · ``puissance_nominale`` : ex. 50 · ``zone`` : ``'H1'`` · ``Department`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3``
     - **supprimée le 29/10/2026**, ouverte depuis le 22/12/2017
   * - ``IND-EN-101``
     - Isolation des murs (France d’outre-mer)
     - ``CEE.IND_EN_101(…)``
     - ``type_construction`` : ``'existant'`` · ``surface`` : ex. 200
     - en vigueur depuis le 20/10/2016, sans fin connue
   * - ``IND-EN-102``
     - Isolation de combles ou de toitures (France d’outre-mer)
     - ``CEE.IND_EN_102(…)``
     - ``type_construction`` : ``'existant'`` · ``surface`` : ex. 200
     - en vigueur, du 22/12/2015 au 30/04/2027
   * - ``IND-UT-102``
     - Système de variation électronique de vitesse sur un moteur asynchrone
     - ``CEE.IND_UT_102(…)``
     - ``application`` : ``'pompage'`` · ``puissance_nominale`` : ex. 75
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``IND-UT-103``
     - Système de récupération de chaleur sur un compresseur d’air
     - ``CEE.IND_UT_103(…)``
     - ``fonctionnement`` : ``'3*8h_ArrWE'`` · ``Department`` : ex. 75 · ``Heat_Use`` : ``'chauffage de locaux'`` · ``puissance_nominale`` : ex. 100
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``IND-UT-104``
     - Économiseur sur les effluents gazeux d’une chaudière de production de vapeur
     - ``CEE.IND_UT_104(…)``
     - ``fonctionnement`` : ``'3*8h_ArrWE'`` · ``puissance_nominale`` : ex. 5000
     - **supprimée le 29/10/2026**, ouverte depuis le 01/01/2015
   * - ``IND-UT-105``
     - Brûleur micromodulant sur chaudière industrielle
     - ``CEE.IND_UT_105(…)``
     - ``fonctionnement`` : ``'3*8h_ArrWE'`` · ``puissance_nominale`` : ex. 5000
     - **supprimée le 29/10/2026**, ouverte depuis le 01/01/2015
   * - ``IND-UT-112``
     - Moteur haut rendement de classe IE2
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2015 au 31/03/2022
   * - ``IND-UT-113``
     - Système de condensation frigorifique à haute efficacité
     - ``CEE.IND_UT_113(…)``
     - ``type_condensation`` : ``'air_sec'`` · ``delta_T`` : ex. 10 · ``fonctionnement`` : ``'3*8h_ArrWE'`` · ``puissance_nominale`` : ex. 500
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``IND-UT-114``
     - Moto-variateur synchrone à aimants permanents ou à reluctance
     - ``CEE.IND_UT_114(…)``
     - ``application`` : ``'pompage'`` · ``puissance_nominale`` : ex. 75
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``IND-UT-115``
     - Système de régulation sur un groupe de production de froid permettant d’avoir une basse pression flottante
     - ``CEE.IND_UT_115(…)``
     - ``puissance_nominale`` : ex. 500
     - en vigueur depuis le 20/03/2015, sans fin connue
   * - ``IND-UT-116``
     - Système de régulation sur un groupe de production de froid permettant d’avoir une haute pression flottante
     - ``CEE.IND_UT_116(…)``
     - ``type_condensation`` : ``'eau'`` · ``puissance_nominale`` : ex. 500 · ``zone`` : ``'H1'`` · ``Department`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3``
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``IND-UT-117``
     - Système de récupération de chaleur sur un groupe de production de froid
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2015 au 31/07/2025
   * - ``IND-UT-118``
     - Brûleur avec dispositif de récupération de chaleur sur un four industriel
     - ``CEE.IND_UT_118(…)``
     - ``nature`` : ``'recuperateur_fumees'`` · ``fonctionnement`` : ``'3*8h_ArrWE'`` · ``puissance_nominale`` : ex. 5000 · ``temperature_fumees`` : ex. 400
     - **supprimée le 29/10/2026**, ouverte depuis le 01/01/2015
   * - ``IND-UT-120``
     - Compresseur d’air basse pression à vis ou centrifuge
     - ``CEE.IND_UT_120(…)``
     - ``puissance_nominale`` : ex. 100
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``IND-UT-121``
     - Matelas pour l’isolation de points singuliers
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2015 au 31/07/2025
   * - ``IND-UT-122``
     - Sécheur d'air comprimé à adsorption utilisant un apport calorifique pour sa régénération
     - ``CEE.IND_UT_122(…)``
     - ``fonctionnement`` : ``'3*8h_ArrWE'`` · ``puissance_nominale`` : ex. 100
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``IND-UT-123``
     - Moteur premium de classe IE3
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2015 au 31/08/2022
   * - ``IND-UT-124``
     - Séquenceur électronique pour le pilotage d’une centrale de production d’air comprimé
     - ``CEE.IND_UT_124(…)``
     - ``nb_compresseurs`` : ex. 3 · ``type_sequenceur`` : ``'avec'`` · ``puissance_nominale`` : ex. 100
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``IND-UT-125``
     - Traitement d’eau performant sur chaudière de production de vapeur
     - ``CEE.IND_UT_125(…)``
     - ``fonctionnement`` : ``'3*8h_ArrWE'`` · ``puissance_nominale`` : ex. 5000 · ``zone`` : ``'A'`` · ``Department`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3``
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``IND-UT-127``
     - Système de transmission performant
     - ``CEE.IND_UT_127(…)``
     - ``type_transmission`` : ``'poulie_courroie_synchrone'`` · ``puissance_nominale`` : ex. 75
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``IND-UT-129``
     - Presse à injecter tout électrique ou hybride
     - ``CEE.IND_UT_129(…)``
     - ``nature`` : ``'electrique_neuve'`` · ``fonctionnement`` : ``'3*8h_ArrWE'`` · ``puissance_nominale`` : ex. 500
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``IND-UT-130``
     - Condenseur sur les effluents gazeux d’une chaudière de production de vapeur
     - ``CEE.IND_UT_130(…)``
     - ``fonctionnement`` : ``'3*8h_ArrWE'`` · ``puissance_nominale`` : ex. 5000
     - **supprimée le 29/10/2026**, ouverte depuis le 22/12/2015
   * - ``IND-UT-131``
     - Isolation thermique des parois planes ou cylindriques sur des installations industrielles (France métropolitaine)
     - ``CEE.IND_UT_131(…)``
     - ``fonctionnement`` : ``'3*8h_ArrWE'`` · ``Temperature`` : ex. 75 · ``Geometry`` : ``'plan'`` · ``S`` : ex. 100 · ``D`` : valeur testée non publiée · ``L`` : valeur testée non publiée
     - en vigueur depuis le 14/12/2016, sans fin connue
   * - ``IND-UT-132``
     - Moteur asynchrone de classe IE4
     - ``CEE.IND_UT_132(…)``
     - ``puissance_utile`` : ex. 75
     - en vigueur depuis le 26/07/2017, sans fin connue
   * - ``IND-UT-133``
     - Système électronique de pilotage d’un moteur électrique avec récupération d’énergie
     - ``CEE.IND_UT_133(…)``
     - ``heures_fonctionnement`` : ex. 2000 · ``taux_freinage`` : fraction, ex. 0.30 (pour 30 %) · ``puissance_utile`` : ex. 75
     - en vigueur depuis le 06/12/2018, sans fin connue
   * - ``IND-UT-134``
     - Système de mesurage d’indicateurs de performance énergétique
     - ``CEE.IND_UT_134(…)``
     - ``fonctionnement`` : ``'3*8h_ArrWE'`` · ``duree_contrat`` : ex. 3 · ``puissance_nominale`` : ex. 500
     - en vigueur depuis le 06/12/2018, sans fin connue
   * - ``IND-UT-135``
     - Freecooling par eau de refroidissement en substitution d'un groupe froid
     - ``CEE.IND_UT_135(…)``
     - ``fonctionnement`` : ``'3*8h_ArrWE'`` · ``Department`` : ex. 75 · ``Supply_Temperature`` : ex. 12 · ``puissance_nominale`` : ex. 500
     - en vigueur depuis le 31/07/2019, sans fin connue
   * - ``IND-UT-136``
     - Systèmes moto-régulés
     - ``CEE.IND_UT_136(…)``
     - ``fonctionnement`` : valeur testée non publiée · ``Equipement_type`` : valeur testée non publiée · ``puissance_nominale`` : valeur testée non publiée
     - abrogée, du 31/07/2019 au 31/07/2025
   * - ``IND-UT-137``
     - Système de pompe(s) à chaleur en rehausse de température de chaleur fatale récupérée
     - ``CEE.IND_UT_137(…)``
     - ``Q`` : ex. 1000 · ``Eelec`` : ex. 300
     - en vigueur, du 01/01/2025 au 31/12/2030
   * - ``IND-UT-138``
     - Conversion de chaleur fatale en électricité ou en air comprimé
     - ``CEE.IND_UT_138(…)``
     - ``D`` : ex. 5000 · ``Precup`` : ex. 300 · ``rendement`` : ex. 0.4 · ``Pconso`` : ex. 50
     - en vigueur, du 01/01/2025 au 31/12/2029
   * - ``IND-UT-139``
     - Système de stockage de chaleur fatale
     - ``CEE.IND_UT_139(…)``
     - ``rendement`` : ex. 0.9 · ``capacite_stockage`` : ex. 100 · ``nb_cycles`` : ex. 200
     - en vigueur, du 01/01/2025 au 31/08/2030
   * - ``IND-UT-140``
     - Mise en veille automatique d’une machine utilisant de l’air comprimé
     - ``CEE.IND_UT_140(…)``
     - ``fonctionnement`` : ``'3*8h_ArrWE'`` · ``debit_air`` : ex. 10
     - en vigueur, du 01/01/2025 au 31/12/2029
   * - ``IND-UT-141``
     - Chaudière industrielle électrique
     - ``CEE.IND_UT_141(…)``
     - ``puissance_thermique_nominale`` : ex. 6 · ``puissance_remplacee`` : ex. 5 · ``besoin_chaleur_max`` : valeur testée non publiée
     - en vigueur, du 05/09/2026 au 31/08/2031

Les fiches ``IND-UT-102``, ``IND-UT-141`` sont détaillées en fin de page, avec un cas concret et sa sortie.

IND-UT-102 — Variateur sur un ventilateur
-----------------------------------------

Le même variateur, sur une ventilation de 30 kW : le forfait par kW ne change pas, c'est la puissance qui fait le volume.

.. code-block:: python

   from CEE.CEE import calcul_CEE

   def mwh(kwh):
       return f"{kwh / 1000:,.1f} MWh cumac".replace(",", " ")

   # variante : même variateur sur un ventilateur de 30 kW
   print("pompage    ", mwh(calcul_CEE("IND-UT-102", date_engagement="2026-09-28",
                                       application="pompage", puissance_nominale=75)))
   print("ventilation", mwh(calcul_CEE("IND-UT-102", date_engagement="2026-09-28",
                                       application="ventilation", puissance_nominale=30)))

Sortie réelle :

.. code-block:: text

   pompage     930.0 MWh cumac
   ventilation 366.0 MWh cumac

IND-UT-141 — Chaudière électrique plafonnée
-------------------------------------------

Fiche créée par l'arrêté du 1er septembre 2026 : 8 600 000 kWh cumac par MW installé, puissance plafonnée par le besoin de chaleur et par les chaudières remplacées. Ici 6 MW demandés, 5 MW de chaudières remplacées : la puissance retenue est la plus petite des deux.

.. code-block:: python

   d = calcul_CEE("IND-UT-141", return_details=True, date_engagement="2026-09-28",
                  puissance_thermique_nominale=6, puissance_remplacee=5)
   print(d["P_retenue_MW"], "MW retenus :", mwh(d["kWh_cumac"]))

Sortie réelle :

.. code-block:: text

   5.0 MW retenus : 43 000.0 MWh cumac

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 25 45 30

   * - Paramètre
     - Rôle
     - Valeurs
   * - ``application``
     - usage du moteur
     - ``"pompage"``, ``"ventilation"``, ``"compresseur d'air"``, ``"compresseur frigorifique"``, ``"autres"``
   * - ``puissance_nominale``
     - puissance du moteur
     - kW, ≤ 3 000

Pièges
------

* **IND-UT-133, 138 et 139** : ``taux_freinage`` et ``rendement`` sont des **fractions**
  (0,30 pour 30 %), alors que les fiches les expriment en %. Une valeur hors de 0 à 1 est
  refusée.
* **IND-UT-131** : il n'y a pas de forfait entre 10 et 40 °C ; le calcul est refusé.
* **IND-UT-135** : ``Supply_Temperature`` est la consigne au départ du groupe froid. La
  fiche couvre 12 à 21 °C ; hors de cette plage, le calcul est refusé.

Contrôle sur les fiches officielles
-----------------------------------

Ce bloc recopie les montants de la section 5 des fiches officielles et les compare au
calcul. Il n'est utile que pour vérifier la bibliothèque, par exemple après une mise à
jour.

.. code-block:: python

   from itertools import product

   MODES = ["1*8h", "2*8h", "3*8h_ArrWE", "3*8h_sansArrWE"]
   COEF = dict(zip(MODES, [1, 2.2, 3, 4.2]))
   ZONES, DEPT = ["H1", "H2", "H3"], {"H1": 75, "H2": 44, "H3": 13}
   P = 100                                   # kW, m² ou m : une même taille partout

   cas = []                                  # (fiche, paramètres, kWh cumac de la fiche officielle)
   def ajoute(fiche, montant, taille="puissance_nominale", **p):
       cas.append((fiche, {taille: P, **p}, montant * P))

   def par_mode(fiche, montants, **p):
       for mode, m in zip(MODES, montants):
           ajoute(fiche, m, fonctionnement=mode, **p)

   for z, conv, rad in zip(ZONES, (7200, 8000, 8500), (2500, 2800, 3000)):
       ajoute("IND-BA-110", conv, type_chauffage="convectif", zone=z)
       ajoute("IND-BA-110", rad, type_chauffage="radiatif", zone=z)
   for z, m in zip(ZONES, (3400, 4000, 6400)):
       ajoute("IND-BA-113", m, "surface", zone=z)
   ajoute("IND-BA-114", 17100, "surface", zone_geographique="metropole")
   ajoute("IND-BA-114", 17100 * 1.5, "surface", zone_geographique="outremer")
   for a, ms in {"radiant": (650, 740, 790), "aerotherme_non_modulant": (1300, 1100, 590),
                 "aerotherme_modulant": (2100, 1700, 1000)}.items():
       for (z, m), mode in product(zip(ZONES, ms), MODES):
           ajoute("IND-BA-117", m * COEF[mode], type_appareil=a, zone=z, fonctionnement=mode)
   for f, (ex, neuf) in {"IND-EN-101": (270, 240), "IND-EN-102": (1600, 1400)}.items():
       ajoute(f, ex, "surface", type_construction="existant")
       ajoute(f, neuf, "surface", type_construction="neuf")
   usages = ["pompage", "ventilation", "compresseur d'air", "compresseur frigorifique", "autres"]
   for u, m102, m114 in zip(usages, (12400, 12200, 11900, 7100, 5500), (17800, 17600, 9200, 14500, 11400)):
       ajoute("IND-UT-102", m102, application=u)
       ajoute("IND-UT-114", m114, application=u)
   for z, ms in zip(ZONES, ((6400, 15900, 19700, 26700), (6000, 15000, 18600, 25200), (5000, 12600, 15600, 21100))):
       par_mode("IND-UT-103", ms, Department=DEPT[z], Heat_Use="chauffage de locaux")
   par_mode("IND-UT-103", (10300, 25600, 31800, 43100), Department=75, Heat_Use="procédé industriel")
   par_mode("IND-UT-104", (330, 720, 990, 1400))
   par_mode("IND-UT-105", (550, 1200, 1600, 2300))
   par_mode("IND-UT-122", (2300, 5000, 6800, 9500))
   par_mode("IND-UT-130", (340, 740, 1000, 1400))
   serie = (790, 1100, 1400, 1700, 2000, 2400, 2800, 3100, 3600, 4000, 4400, 4900, 5400)
   for t, haut, ms in (("eau", 8, (680, 1000, 1400)), ("air_sec", 12, serie), ("air_humide", 22, serie)):
       for (k, m), mode in product(enumerate(ms), MODES):
           ajoute("IND-UT-113", m * COEF[mode], type_condensation=t, delta_T=haut - k, fonctionnement=mode)
   ajoute("IND-UT-115", 1500)
   for z, atm, eau in zip(ZONES, (14300, 14300, 13500), (11700, 11700, 10400)):
       ajoute("IND-UT-116", atm, type_condensation="atmosphere", zone=z)
       ajoute("IND-UT-116", eau, type_condensation="eau", zone=z)
   par_mode("IND-UT-118", (1000, 2300, 3100, 4300), nature="recuperateur_fumees")
   for n, ms in (("auto_recuperateur", (1600, 2500, 4100, 5800)), ("regeneratif", (2300, 3500, 5600, 7800))):
       for (T, m), mode in product(zip((750, 1000, 1250, 1251), ms), MODES):
           ajoute("IND-UT-118", m * COEF[mode], nature=n, temperature_fumees=T, fonctionnement=mode)
   ajoute("IND-UT-120", 19300)
   for k, sans, avec in zip(range(2, 9), (560, 1100, 1700, 2200, 2700, 3200, 3700),
                            (2400, 3000, 3600, 4100, 4600, 5100, 5600)):
       ajoute("IND-UT-124", sans, nb_compresseurs=k, type_sequenceur="sans")
       ajoute("IND-UT-124", avec, nb_compresseurs=k, type_sequenceur="avec")
   for z, ms in zip("ABCD", ((70, 160, 220, 300), (230, 520, 700, 990), (460, 1000, 1400, 2000), (650, 1400, 1900, 2700))):
       par_mode("IND-UT-125", ms, zone=z)
   ajoute("IND-UT-127", 820, type_transmission="poulie_courroie_synchrone")
   ajoute("IND-UT-127", 1900, type_transmission="transmission_directe")
   for n, ms in {"electrique_neuve": (12000, 26300, 36000, 50300), "hybride2_neuve": (7700, 17000, 23100, 32400),
                 "hybride1_neuve": (4500, 9900, 13500, 18900), "transfo_hybride2": (4200, 9200, 12600, 17600),
                 "transfo_hybride1": (2800, 6200, 8400, 11700)}.items():
       par_mode("IND-UT-129", ms, nature=n)
   for (T, plan), mode in product(zip((-50, 0, 75, 200, 350), (450, 400, 1300, 2050, 1850)), MODES):
       cas.append(("IND-UT-131", dict(fonctionnement=mode, Temperature=T, Geometry="plan", S=P), plan * COEF[mode] * P))
   for (T, lin), mode in product(zip((-50, 0, 75, 200, 350), (300, 180, 1050, 1900, 1850)), MODES):
       cas.append(("IND-UT-131", dict(fonctionnement=mode, Temperature=T, Geometry="cylindre", D=100, L=P), lin * COEF[mode] * P))
   for p, kwh in ((0.5, 4900 * 0.5 + 2600), (75, 700 * 75 + 12000), (500, 1600 * 500)):
       cas.append(("IND-UT-132", dict(puissance_utile=p), kwh))
   cas.append(("IND-UT-133", dict(heures_fonctionnement=2000, taux_freinage=0.30, puissance_utile=75), 2000 * 0.30 * 9.25 * 75))
   for (an, F), mode in product(zip(range(1, 7), (1, 1.96, 2.89, 3.78, 4.63, 5.45)), MODES):
       ajoute("IND-UT-134", 29.4 * COEF[mode] * F, duree_contrat=an, fonctionnement=mode)
   for z, ms in zip(ZONES, ((7400, 9900, 12300), (4900, 8200, 11500), (3300, 5800, 9000))):
       for (T, m), mode in product(zip((12, 15, 18), ms), MODES):
           ajoute("IND-UT-135", m * COEF[mode], Department=DEPT[z], Supply_Temperature=T, fonctionnement=mode)
   cas.append(("IND-UT-137", dict(Q=1000, Eelec=300), 10.986 * (1000 - 300)))
   cas.append(("IND-UT-138", dict(D=5000, Precup=300, rendement=0.4, Pconso=50), 14.134 * 5000 * (300 * 0.4 - 50)))
   cas.append(("IND-UT-139", dict(rendement=0.9, capacite_stockage=100, nb_cycles=200), 14.134 * 0.9 * 100 * 200))
   for mode, m in zip(MODES, (71, 57, 45, 30)):
       cas.append(("IND-UT-140", dict(fonctionnement=mode, debit_air=1000), m * 1000))
   cas.append(("IND-UT-141", dict(puissance_thermique_nominale=6, puissance_remplacee=5), 8_600_000 * 5))

   ecarts = [(fiche, p) for fiche, p, officiel in cas
             if abs(calcul_CEE(fiche, date_engagement="2026-09-28", **p) - officiel) > 1e-6 * officiel]
   print(len(cas), "montants,", len({c[0] for c in cas}), "fiches,", len(ecarts), "écart")

   # cas refusés
   for fiche, p in (("IND-UT-131", dict(fonctionnement="1*8h", Temperature=25, Geometry="plan", S=100)),
                    ("IND-UT-133", dict(heures_fonctionnement=2000, taux_freinage=30, puissance_utile=75)),
                    ("IND-UT-135", dict(fonctionnement="1*8h", Department=75, Supply_Temperature=25, puissance_nominale=100)),
                    ("IND-UT-138", dict(D=5000, Precup=300, rendement=40, Pconso=50)),
                    ("IND-UT-139", dict(rendement=90, capacite_stockage=100, nb_cycles=200))):
       try:
           calcul_CEE(fiche, date_engagement="2026-09-28", **p)
       except ValueError as e:
           print("refusé :", e)

Sortie réelle :

.. code-block:: text

   417 montants, 32 fiches, 0 écart
   refusé : IND-UT-131 vA37-2 : température du fluide 25.0 °C hors des plages de la fiche (-80 < T <= 10 ou T > 40).
   refusé : IND-UT-133 : taux_freinage = 30 est une fraction entre 0 et 1 (0.05 pour 5 %).
   refusé : IND-UT-135 : Supply_Temperature = 25 °C hors de la plage de la fiche, 12 à 21 °C (température de consigne du réseau hydraulique, au départ du groupe froid).
   refusé : IND-UT-138 : rendement = 40 est une fraction entre 0 et 1 (0.12 pour 12 %).
   refusé : IND-UT-139 : rendement = 90 est une fraction entre 0 et 1 (0.9 pour 90 %).

.. admonition:: Validation : 417 montants des fiches officielles
   :class: validation

   **Source** : section 5 (« Montant de certificats en kWh cumac ») des 32 fiches
   d'opérations standardisées du secteur industrie, copies publiées par l'ADEME
   (calculateur-cee.ademe.fr), relues.
   **Montage** : section « Contrôle sur les fiches officielles » (code exécuté),
   engagement au 28/09/2026.

   .. list-table::
      :header-rows: 1

      * - Fiche
        - Publié (kWh cumac)
        - Modèle
      * - IND-UT-102, pompage
        - 12 400 par kW
        - 12 400
      * - IND-UT-129, presse électrique, 3x8 avec arrêt
        - 36 000 par kW
        - 36 000
      * - IND-UT-134, 3x8 avec arrêt, 3 ans
        - 29,4 × 3 × 2,89 par kW
        - identique
      * - IND-UT-141
        - 8 600 000 par MW
        - 8 600 000
      * - 32 fiches, 417 montants
        - section 5
        - aucun écart

   **Ce que disent les chiffres.** Le contrôle porte sur les montants : zones, modes de
   fonctionnement, usages, tranches de puissance et de température.

   **Conclusion.** Montants du secteur validés à cette date. Pour IND-UT-139, la copie lue
   est la version A62.1 et non la A73-2 en vigueur. L'éligibilité et les anciennes versions
   ne sont pas contrôlées ici.
