.. _cee_reseaux_transport:

=====================
Réseaux et transport
=====================

Fiches RES (réseaux de chaleur, éclairage extérieur) et TRA (véhicules,
fret, logistique, navigation). Le tableau ci-dessous couvre les deux
secteurs de la taxonomie CEE, « Réseaux » et « Transport ».

.. warning::

   **29 fiches ont été supprimées à l'automne 2026** : 27 le 29 octobre, BAR-TH-168 le
   4 novembre, BAR-TH-159 le 25 novembre. Pour un engagement postérieur, le calcul rend 0 avec
   une alerte (version 202612100005 ou plus récente). Liste et opérations encore admises :
   :ref:`cee_fiches_supprimees_2026`.

Tableau du secteur
------------------

**57 fiches** de ce secteur au catalogue (engagements possibles du 01/01/2015 au 28/09/2026 ; 47 ont un calcul codé), une ligne par fiche (Réseaux 12 fiches dont 6 avec calcul · Transport 45 fiches dont 41 avec calcul) : nom, désignation, fonction Python, valeurs des paramètres et dates de validité.

La colonne **dates de validité** donne la période d'engagement : une opération n'ouvre droit à certificats que si elle est **engagée** entre ces deux jours. Les fiches **abrogées** restent au tableau (elles ont servi : un engagement antérieur à leur date de fin reste valable) et portent leur date de fin ; celles dont le calcul n'est pas codé sont marquées comme telles, avec « — » dans la colonne de la fonction. Règles détaillées : :doc:`date_validite`.

Les valeurs de l'avant-dernière colonne sont celles que **le code accepte** : ce sont les valeurs passées à ``calcul_CEE`` par les appels ci-dessous, exécutés à chaque construction de cette page (le banc compare la sortie publiée à la sortie réelle). Quand la docstring de la fiche ne cite aucune valeur, la cellule donne la **valeur testée** (``ex.``) et les bornes qu'elle énonce, plutôt qu'une liste inventée.

.. code-block:: python

   from CEE.CEE import calcul_CEE

   def mwh(kwh):
       return f"{kwh / 1000:,.1f} MWh cumac".replace(",", " ")

   print("RES-CH-103 : " + mwh(calcul_CEE("RES-CH-103", date_engagement="2026-09-28", secteur_activite='bureaux', surface_chauffee=5000, zone='H1')))
   print("RES-CH-104 : " + mwh(calcul_CEE("RES-CH-104", date_engagement="2026-09-28", nb_appartements=40, departement=59)))
   print("RES-CH-105 : " + mwh(calcul_CEE("RES-CH-105", date_engagement="2026-09-28", dn=100, longueur=500, duree_utilisation_mois=12)))
   print("RES-CH-106 : " + mwh(calcul_CEE("RES-CH-106", date_engagement="2026-09-28", norme_isolation='classe_4', fluide='eau_chaude', dn=100, longueur=500, duree_utilisation_mois=12)))
   print("RES-CH-108 : " + mwh(calcul_CEE("RES-CH-108", date_engagement="2026-09-28", chaleur_nette_kwh_an=500000)))
   print("RES-EC-104 : " + mwh(calcul_CEE("RES-EC-104", date_engagement="2026-09-28", nb_luminaires_gradation=100, nb_luminaires_gradation_detection=50)))
   print("TRA-EQ-101 : " + mwh(calcul_CEE("TRA-EQ-101", date_engagement="2026-09-28", longueur_uti='UTIinf9', nb_voyage_an=200, nb_uti=10)))
   print("TRA-EQ-103 : " + mwh(calcul_CEE("TRA-EQ-103", date_engagement="2026-09-28", categorie_vehicule='M1', nb_vehicules=3)))
   print("TRA-EQ-104 : " + mwh(calcul_CEE("TRA-EQ-104", date_engagement="2026-09-28", volume_diesel_l=10000, fuel_economy_diesel_pct=1.5)))
   print("TRA-EQ-106 : " + mwh(calcul_CEE("TRA-EQ-106", date_engagement="2026-09-28", kilometrage_annuel_moyen=50000, nb_pneus_classe_a=4, nb_pneus_classe_b=0, nb_pneus_classe_c=0)))
   print("TRA-EQ-107 : " + mwh(calcul_CEE("TRA-EQ-107", date_engagement="2026-09-28", type_bateau='Bateau DEK (1 000 t)', bassin_navigation='Seine', nb_voyage_uti=100)))
   print("TRA-EQ-108 : " + mwh(calcul_CEE("TRA-EQ-108", date_engagement="2026-09-28", type_ligne='Calais_Folkstone', nb_voyage_ligne=200)))
   print("TRA-EQ-109 : " + mwh(calcul_CEE("TRA-EQ-109", date_engagement="2026-09-28", bassin_navigation='seine', tkm_releve=1000000)))
   print("TRA-EQ-110 : " + mwh(calcul_CEE("TRA-EQ-110", date_engagement="2026-09-28", type_automoteur='dek', bassin_navigation='seine', tkm_releve=1000000)))
   print("TRA-EQ-111 : " + mwh(calcul_CEE("TRA-EQ-111", date_engagement="2026-09-28", rg_pondere=2.5)))
   print("TRA-EQ-113 : " + mwh(calcul_CEE("TRA-EQ-113", date_engagement="2026-09-28", volume_lubrifiant_m3=10, y1_pct=-0.5, y2_pct=1)))
   print("TRA-EQ-114 : " + mwh(calcul_CEE("TRA-EQ-114", date_engagement="2026-09-28", origine='neuf', categorie_vehicule='M1', nb_vehicules=3)))
   print("TRA-EQ-115 : " + mwh(calcul_CEE("TRA-EQ-115", date_engagement="2026-09-28", nb_vehicules=3)))
   print("TRA-EQ-117 : " + mwh(calcul_CEE("TRA-EQ-117", date_engagement="2026-09-28", origine='neuf', categorie_vehicule='M1', nb_vehicules=3)))
   print("TRA-EQ-118 : " + mwh(calcul_CEE("TRA-EQ-118", date_engagement="2026-09-28", navires=[{'facade': 'manche', 'art': 'trainants', 'longueur': 20, 'volume_m3': 10}], gain_pct=1.5)))
   print("TRA-EQ-119 : " + mwh(calcul_CEE("TRA-EQ-119", date_engagement="2026-09-28", type_acquisition='auxiliaire', gain=0.03, volume_auxiliaire_m3=1, concentration=0.001)))
   print("TRA-EQ-120 : " + mwh(calcul_CEE("TRA-EQ-120", date_engagement="2026-09-28", type_unite='automoteur', bassin_navigation='seine', port_en_lourd_t=400, tkm_releve=1000000)))
   print("TRA-EQ-121 : " + mwh(calcul_CEE("TRA-EQ-121", date_engagement="2026-09-28", mode_acquisition='location', nb_cycles=100)))
   print("TRA-EQ-122 : " + mwh(calcul_CEE("TRA-EQ-122", date_engagement="2026-09-28", nb_engins=3)))
   print("TRA-EQ-123 : " + mwh(calcul_CEE("TRA-EQ-123", date_engagement="2026-09-28", categorie_vehicule='M1', nb_simulateurs=2)))
   print("TRA-EQ-124 : " + mwh(calcul_CEE("TRA-EQ-124", date_engagement="2026-09-28", type_port='maritime', consommation_kwh=1000000)))
   print("TRA-EQ-125 : " + mwh(calcul_CEE("TRA-EQ-125", date_engagement="2026-09-28", type_vehicule='fret', nb_heures_moteur=500)))
   print("TRA-EQ-126 : " + mwh(calcul_CEE("TRA-EQ-126", date_engagement="2026-09-28", motorisation_initiale='thermique', type_bateau='plaisance', heures_relevees=200, puissance_initiale_kw=150)))
   print("TRA-EQ-127 : " + mwh(calcul_CEE("TRA-EQ-127", date_engagement="2026-09-28", motorisation='electrique', type_bateau='plaisance', heures_relevees=200, puissance_kw=50)))
   print("TRA-EQ-128 : " + mwh(calcul_CEE("TRA-EQ-128", date_engagement="2026-09-28", categorie_vehicule='autocar_standard', nb_vehicules=3)))
   print("TRA-EQ-129 : " + mwh(calcul_CEE("TRA-EQ-129", date_engagement="2026-09-28", operation='neuf', type_vehicule='porteur', nb_vehicules=3, ptac_t=19)))
   print("TRA-EQ-130 : " + mwh(calcul_CEE("TRA-EQ-130", date_engagement="2026-09-28", acquereur='autre_personne_morale', categorie_vehicule='L7e-C', nb_vehicules=3)))
   print("TRA-EQ-132 : " + mwh(calcul_CEE("TRA-EQ-132", date_engagement="2026-09-28", type_navire='art_trainant', longueur=20, nb_jours_mer=200)))
   print("TRA-EQ-133 : " + mwh(calcul_CEE("TRA-EQ-133", date_engagement="2026-09-28", nb_vehicules=3)))
   print("TRA-SE-101 : " + mwh(calcul_CEE("TRA-SE-101", date_engagement="2026-09-28", categorie_vehicule='N2', nb_personnes_formees=10)))
   print("TRA-SE-102 : " + mwh(calcul_CEE("TRA-SE-102", date_engagement="2026-09-28", categorie_vehicule='M1', nb_personnes_formees=10)))
   print("TRA-SE-105 : " + mwh(calcul_CEE("TRA-SE-105", date_engagement="2026-09-28", nb_pneumatiques=100)))
   print("TRA-SE-106 : " + mwh(calcul_CEE("TRA-SE-106", date_engagement="2026-09-28", type_unite='automoteur', bassin_navigation='seine', equipement='debitmetre', port_en_lourd_t=400, tkm_releve=1000000)))
   print("TRA-SE-107 : " + mwh(calcul_CEE("TRA-SE-107", date_engagement="2026-09-28", type_unite='automoteur', bassin_navigation='seine', port_en_lourd_t=400, tkm_releve=1000000)))
   print("TRA-SE-108 : " + mwh(calcul_CEE("TRA-SE-108", date_engagement="2026-09-28", nb_ensembles_articules=3, nb_porteurs=3)))
   print("TRA-SE-109 : " + mwh(calcul_CEE("TRA-SE-109", date_engagement="2026-09-28", nb_vehicules=3)))
   print("TRA-SE-110 : " + mwh(calcul_CEE("TRA-SE-110", date_engagement="2026-09-28", nb_ensembles_articules=3, nb_porteurs=3)))
   print("TRA-SE-111 : " + mwh(calcul_CEE("TRA-SE-111", date_engagement="2026-09-28", nb_vehicules=3)))
   print("TRA-SE-112 : " + mwh(calcul_CEE("TRA-SE-112", date_engagement="2026-09-28", nb_abonnements=100)))
   print("TRA-SE-113 : " + mwh(calcul_CEE("TRA-SE-113", date_engagement="2026-09-28", nb_cartes=100)))
   print("TRA-SE-116 : " + mwh(calcul_CEE("TRA-SE-116", date_engagement="2026-09-28", type_flux='existant', tkm=1000000, duree_contrat_mois=12)))
   print("TRA-SE-117 : " + mwh(calcul_CEE("TRA-SE-117", date_engagement="2026-09-28", type_flux='existant', trajets=[{'type_bateau': 'automoteur', 'port_en_lourd_t': 500, 'voie': 'seine', 'tkm': 1000000}], duree_contrat_mois=12)))

Sorties de référence du secteur
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Sortie réelle :

.. code-block:: text

   RES-CH-103 : 1 155.0 MWh cumac
   RES-CH-104 : 732.0 MWh cumac
   RES-CH-105 : 2 900.0 MWh cumac
   RES-CH-106 : 3 400.0 MWh cumac
   RES-CH-108 : 7 067.0 MWh cumac
   RES-EC-104 : 680.0 MWh cumac
   TRA-EQ-101 : 18 600.0 MWh cumac
   TRA-EQ-103 : 4.8 MWh cumac
   TRA-EQ-104 : 495.0 MWh cumac
   TRA-EQ-106 : 2.2 MWh cumac
   TRA-EQ-107 : 380.0 MWh cumac
   TRA-EQ-108 : 2 516.0 MWh cumac
   TRA-EQ-109 : 6 800.0 MWh cumac
   TRA-EQ-110 : 3 800.0 MWh cumac
   TRA-EQ-111 : 107.0 MWh cumac
   TRA-EQ-113 : 580.5 MWh cumac
   TRA-EQ-114 : 222.6 MWh cumac
   TRA-EQ-115 : 543.9 MWh cumac
   TRA-EQ-117 : 147.3 MWh cumac
   TRA-EQ-118 : 304.5 MWh cumac
   TRA-EQ-119 : 291.0 MWh cumac
   TRA-EQ-120 : 1 860.0 MWh cumac
   TRA-EQ-121 : 400.0 MWh cumac
   TRA-EQ-122 : 218.7 MWh cumac
   TRA-EQ-123 : 174.8 MWh cumac
   TRA-EQ-124 : 13 400.0 MWh cumac
   TRA-EQ-125 : 400.0 MWh cumac
   TRA-EQ-126 : 2 149.7 MWh cumac
   TRA-EQ-127 : 319.6 MWh cumac
   TRA-EQ-128 : 4 808.4 MWh cumac
   TRA-EQ-129 : 3 047.1 MWh cumac
   TRA-EQ-130 : 218.7 MWh cumac
   TRA-EQ-132 : 1 240.0 MWh cumac
   TRA-EQ-133 : 126.6 MWh cumac
   TRA-SE-101 : 124.0 MWh cumac
   TRA-SE-102 : 29.0 MWh cumac
   TRA-SE-105 : 36.0 MWh cumac
   TRA-SE-106 : 80.0 MWh cumac
   TRA-SE-107 : 50.0 MWh cumac
   TRA-SE-108 : 19.2 MWh cumac
   TRA-SE-109 : 1.7 MWh cumac
   TRA-SE-110 : 15.9 MWh cumac
   TRA-SE-111 : 1.3 MWh cumac
   TRA-SE-112 : 600.0 MWh cumac
   TRA-SE-113 : 75.0 MWh cumac
   TRA-SE-116 : 380.0 MWh cumac
   TRA-SE-117 : 278.2 MWh cumac

.. figure:: ../images/011_cee_reseaux_transport_fiches.svg
   :alt: MWh cumac des 47 fiches CEE des réseaux de chaleur et transports, colorées par famille

   Les 47 montants ci-dessus en barres (échelle log), colorés par famille :
   ``RES-CH`` (réseaux de chaleur, rouge), ``RES-EC`` (economiseurs, bleu),
   ``TRA-EQ`` (équipements de transport, vert), ``TRA-SE`` (systèmes, orange).
   Le plus gros montant (``TRA-EQ-101``, 18 600 MWh cumac) est plus de
   14 000 fois le plus petit (``TRA-SE-111``, 1,3 MWh cumac). Les montants
   dépendent des paramètres saisis par la page pour chaque fiche.

.. list-table::
   :header-rows: 1
   :widths: 12 22 16 37 13

   * - Nom de la fiche
     - Désignation
     - Fonction Python
     - Valeurs possibles des paramètres
     - Dates de validité
   * - ``RES-CH-101``
     - Valorisation de chaleur de récupération en réseau (France métropolitaine)
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 29/06/2015 au 31/03/2020
   * - ``RES-CH-103``
     - Réhabilitation d’un poste de livraison de chaleur d’un bâtiment tertiaire
     - ``CEE.RES_CH_103(…)``
     - ``secteur_activite`` : ``'bureaux'`` · ``surface_chauffee`` : ex. 5000 · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3``
     - en vigueur depuis le 29/06/2015, sans fin connue
   * - ``RES-CH-104``
     - Réhabilitation d’un poste de livraison de chaleur d’un bâtiment résidentiel
     - ``CEE.RES_CH_104(…)``
     - ``nb_appartements`` : ex. 40 · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 59
     - en vigueur depuis le 29/06/2015, sans fin connue
   * - ``RES-CH-105``
     - Passage d'un réseau de chaleur en basse température
     - ``CEE.RES_CH_105(…)``
     - ``dn`` : ex. 100 · ``longueur`` : ex. 500 · ``duree_utilisation_mois`` : ex. 12
     - en vigueur depuis le 14/12/2016, sans fin connue
   * - ``RES-CH-106``
     - Mise en place d’un calorifugeage des canalisations d’un réseau de chaleur
     - ``CEE.RES_CH_106(…)``
     - ``norme_isolation`` : ``'classe_4'`` · ``fluide`` : ``'eau_chaude'`` · ``dn`` : ex. 100 (>= 400 ; ≥ 400) · ``longueur`` : ex. 500 · ``duree_utilisation_mois`` : ex. 12
     - en vigueur, du 02/03/2017 au 28/02/2029
   * - ``RES-CH-107``
     - Isolation de points singuliers sur un réseau de chaleur
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 14/12/2016 au 31/07/2025
   * - ``RES-CH-108``
     - Récupération de chaleur fatale pour valorisation sur un réseau de chaleur ou vers un tiers (France métropolitaine)
     - ``CEE.RES_CH_108(…)``
     - ``chaleur_nette_kwh_an`` : ex. 500000
     - en vigueur, du 01/04/2020 au 30/09/2028
   * - ``RES-EC-101``
     - Système de régulation de tension en éclairage extérieur
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2015 au 31/03/2022
   * - ``RES-EC-102``
     - Système de maîtrise de la puissance réactive en éclairage extérieur
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2015 au 31/03/2022
   * - ``RES-EC-103``
     - Système de variation de puissance en éclairage extérieur
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2015 au 31/12/2024
   * - ``RES-EC-104``
     - Rénovation d’éclairage extérieur
     - ``CEE.RES_EC_104(…)``
     - ``nb_luminaires_gradation`` : ex. 100 · ``nb_luminaires_gradation_detection`` : ex. 50
     - en vigueur, du 01/01/2015 au 31/12/2029
   * - ``RES-EC-107``
     - Horloge astronomique pour l’éclairage extérieur
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2015 au 31/12/2021
   * - ``TRA-EQ-101``
     - Unité de transport intermodal pour le transport combiné rail-route
     - ``CEE.TRA_EQ_101(…)``
     - ``longueur_uti`` : ``'UTIinf9'``, ``'UTIsup9'`` (aussi pour moins de 9 m et plus de 30 t) · ``nb_voyage_an`` : ex. 200, par UTI · ``nb_uti`` : ex. 10
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``TRA-EQ-103``
     - Télématique embarquée pour le suivi de la conduite d’un véhicule
     - ``CEE.TRA_EQ_103(…)``
     - ``categorie_vehicule`` : ``'M1'`` · ``nb_vehicules`` : ex. 3
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``TRA-EQ-104``
     - Lubrifiant économiseur d’énergie pour véhicules légers
     - ``CEE.TRA_EQ_104(…)``
     - ``volume_diesel_l`` : ex. 10000 · ``fuel_economy_diesel_pct`` : ex. 1.5, en % · mêmes paramètres pour ``essence`` et ``mixte``
     - **supprimée le 29/10/2026**, ouverte depuis le 01/01/2015
   * - ``TRA-EQ-106``
     - Pneus de véhicules légers à basse résistance au roulement
     - ``CEE.TRA_EQ_106(…)``
     - ``kilometrage_annuel_moyen`` : ex. 50000 · ``nb_pneus_classe_a`` : ex. 4 · ``nb_pneus_classe_b`` : ex. 0 · ``nb_pneus_classe_c`` : ex. 0
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``TRA-EQ-107``
     - Unité de transport intermodal pour le transport combiné fluvial-route
     - ``CEE.TRA_EQ_107(…)``
     - ``type_bateau`` : ``'Bateau DEK (1 000 t)'``, ``'Bateau RHK (1 350 t)'``, ``'Bateau Grand Rhénan (2 500 t)'``, ``'Bateau Convois (4 400 t)'`` · ``bassin_navigation`` : ``'Seine'``, ``'Rhône'``, ``'Nord Pas-de-Calais'``, ``'Rhin/Moselle'``, ``'Interbassin'`` · ``nb_voyage_uti`` : voyages **par an**, ex. 100
     - en vigueur depuis le 31/07/2015, sans fin connue
   * - ``TRA-EQ-108``
     - Wagon d'autoroute ferroviaire
     - ``CEE.TRA_EQ_108(…)``
     - ``type_ligne`` : ``'Calais_Folkstone'``, ``'Autre'`` · ``nb_voyage_ligne`` : voyages du relevé de 6 mois, ex. 200 · ``distance_routiere_france``, ``distance_feroviaire_france`` : km, si ``'Autre'``
     - en vigueur depuis le 22/12/2015, sans fin connue
   * - ``TRA-EQ-109``
     - Barge fluviale
     - ``CEE.TRA_EQ_109(…)``
     - ``bassin_navigation`` : ``'seine'``, ``'rhone'``, ``'nord_pas_de_calais'``, ``'rhin_moselle'``, ``'interbassin'`` · ``tkm_releve`` : t.km du relevé de 6 mois, ex. 1000000
     - en vigueur depuis le 31/07/2015, sans fin connue
   * - ``TRA-EQ-110``
     - Automoteur fluvial
     - ``CEE.TRA_EQ_110(…)``
     - ``type_automoteur`` : ``'dek'`` · ``bassin_navigation`` : ``'seine'`` · ``tkm_releve`` : ex. 1000000
     - en vigueur depuis le 22/12/2015, sans fin connue
   * - ``TRA-EQ-111``
     - Groupes frigorifiques autonomes à haute efficacité énergétique pour camions, semi remorques, remorques et caisses mobiles frigorifiques
     - ``CEE.TRA_EQ_111(…)``
     - ``rg_pondere`` : ex. 2.5 (> 1,93 kWh frigorifiques par litre)
     - **supprimée le 29/10/2026**, ouverte depuis le 14/12/2016
   * - ``TRA-EQ-113``
     - Lubrifiant économiseur d’énergie pour des véhicules de transport de personnes ou de marchandises
     - ``CEE.TRA_EQ_113(…)``
     - ``volume_lubrifiant_m3`` : ex. 10 · ``y1_pct`` : huile de référence, négatif, ex. -0.5 · ``y2_pct`` : huile testée, ex. 1
     - **supprimée le 29/10/2026**, ouverte depuis le 01/01/2015
   * - ``TRA-EQ-114``
     - Achat ou location d’un véhicule léger électrique neuf ou opération de rétrofit électrique d’un véhicule léger, par une collectivité locale ou une autre personne morale
     - ``CEE.TRA_EQ_114(…)``
     - ``origine`` : ``'neuf'``, ``'retrofit'`` · ``categorie_vehicule`` : ``'M1'``, ``'N1'``, ``'N2'`` · ``nb_vehicules`` : ex. 3 · ``masse_ordre_marche_t`` : **en tonnes**, pour N1 et N2 · ``type_beneficiaire``, ``annee``, ``emission_co2_g_km`` : anciennes versions seulement
     - en vigueur, du 29/06/2015 au 31/12/2029
   * - ``TRA-EQ-115``
     - Véhicules de transport de marchandises optimisé
     - ``CEE.TRA_EQ_115(…)``
     - ``nb_vehicules`` : ex. 3
     - **supprimée le 29/10/2026**, ouverte depuis le 01/01/2015
   * - ``TRA-EQ-117``
     - Achat ou location d’un véhicule léger électrique neuf ou opération de rétrofit électrique d’un véhicule léger par des personnes physiques
     - ``CEE.TRA_EQ_117(…)``
     - ``origine`` : ``'neuf'``, ``'retrofit'`` · ``categorie_vehicule`` : ``'M1'``, ``'N1'``, ``'N2'`` · ``masse_ordre_marche_t`` : **en tonnes**, pour N1 et N2 · ``nb_vehicules`` : ex. 3 · ``emission_co2_g_km`` : anciennes versions seulement
     - en vigueur, du 29/06/2015 au 31/12/2029
   * - ``TRA-EQ-118``
     - Lubrifiant économiseur d’énergie pour la pêche professionnelle
     - ``CEE.TRA_EQ_118(…)``
     - ``navires`` : liste de dictionnaires ``facade``, ``art``, ``longueur``, ``volume_m3`` (lubrifiant) · ``gain_pct`` : ex. 1.5, en %
     - en vigueur depuis le 20/03/2015, sans fin connue
   * - ``TRA-EQ-119``
     - Optimisation de la combustion et de la propreté des moteurs Diesel
     - ``CEE.TRA_EQ_119(…)``
     - ``type_acquisition`` : ``'auxiliaire'``, ``'carburant_traite'`` · ``gain`` : fraction, ex. 0.03 · ``volume_auxiliaire_m3`` : ex. 1 · ``concentration`` : litres d'auxiliaire par litre de gazole, ex. 0.001 · ``volume_carburant_m3`` : si ``'carburant_traite'``
     - **supprimée le 29/10/2026**, ouverte depuis le 01/01/2015
   * - ``TRA-EQ-120``
     - Hélice avec tuyère sur une unité de transport fluvial
     - ``CEE.TRA_EQ_120(…)``
     - ``type_unite`` : ``'automoteur'``, ``'pousseur'`` · ``bassin_navigation`` : ``'seine'`` · automoteur : ``port_en_lourd_t``, ``tkm_releve`` · pousseur : ``puissance_kw``, ``km_releve`` (relevés de 6 mois)
     - en vigueur depuis le 22/12/2017, sans fin connue
   * - ``TRA-EQ-121``
     - Vélo à assistance électrique
     - ``CEE.TRA_EQ_121(…)``
     - ``mode_acquisition`` : ``'location'`` · ``nb_cycles`` : ex. 100
     - en vigueur, du 06/12/2018 au 30/06/2028
   * - ``TRA-EQ-122``
     - « Stop & Start » pour engins automoteurs non routiers neufs
     - ``CEE.TRA_EQ_122(…)``
     - ``nb_engins`` : ex. 3
     - **supprimée le 29/10/2026**, ouverte depuis le 31/01/2020
   * - ``TRA-EQ-123``
     - Simulateur de conduite
     - ``CEE.TRA_EQ_123(…)``
     - ``categorie_vehicule`` : ``'M1'`` · ``nb_simulateurs`` : ex. 2
     - **supprimée le 29/10/2026**, ouverte depuis le 10/01/2020
   * - ``TRA-EQ-124``
     - Branchement électrique des navires et bateaux à quai
     - ``CEE.TRA_EQ_124(…)``
     - ``type_port`` : ``'maritime'`` · ``consommation_kwh`` : ex. 1000000
     - en vigueur depuis le 03/08/2020, sans fin connue
   * - ``TRA-EQ-125``
     - « Stop & Start » pour véhicules ferroviaires
     - ``CEE.TRA_EQ_125(…)``
     - ``type_vehicule`` : ``'fret'`` · ``nb_heures_moteur`` : ex. 500
     - **supprimée le 29/10/2026**, ouverte depuis le 31/07/2021
   * - ``TRA-EQ-126``
     - Remotorisation en propulsion électrique ou hybride d’un bateau naviguant en eaux intérieures
     - ``CEE.TRA_EQ_126(…)``
     - ``motorisation_initiale`` : ``'thermique'``, ``'diesel_electrique'`` · ``type_bateau`` : ``'plaisance'`` · ``heures_relevees`` : ex. 200 · ``puissance_initiale_kw`` : ex. 150, ou ``puissance_initiale_ch``
     - en vigueur, du 23/02/2022 au 28/02/2027
   * - ``TRA-EQ-127``
     - Acquisition d’un bateau neuf à propulsion électrique ou hybride, naviguant en eaux intérieures
     - ``CEE.TRA_EQ_127(…)``
     - ``motorisation`` : ``'electrique'`` · ``type_bateau`` : ``'plaisance'`` · ``heures_relevees`` : ex. 200 · ``puissance_kw`` : ex. 50
     - en vigueur, du 01/10/2023 au 30/06/2028
   * - ``TRA-EQ-128``
     - Achat ou location d’un autocar ou d’un autobus électrique neuf ou réalisation d’une opération de rétrofit électrique d’autocar ou d’autobus
     - ``CEE.TRA_EQ_128(…)``
     - ``categorie_vehicule`` : ``'autocar_standard'``, ``'autobus_standard'`` · ``nb_vehicules`` : ex. 3 · ``commune_listee_annexe_I`` : ``True`` ou ``False``, pour un autobus · ``annee_engagement`` : anciennes versions seulement
     - en vigueur, du 29/12/2023 au 31/12/2029
   * - ``TRA-EQ-129``
     - Achat ou location d’un véhicule lourd électrique neuf de transport de marchandises ou issu d’une opération de rétrofit électrique
     - ``CEE.TRA_EQ_129(…)``
     - ``operation`` : ``'neuf'``, ``'retrofit'`` · ``type_vehicule`` : ``'porteur'``, ``'tracteur_routier'``, ``'benne_ordures_menageres'`` · ``nb_vehicules`` : ex. 3 · ``ptac_t`` : ex. 19, pour un porteur · ``commune_listee_annexe_I`` : ``True`` ou ``False``, pour une benne
     - en vigueur, du 01/01/2025 au 31/12/2029
   * - ``TRA-EQ-130``
     - Achat ou location d’un quadricycle électrique neuf
     - ``CEE.TRA_EQ_130(…)``
     - ``acquereur`` : ``'autre_personne_morale'`` · ``categorie_vehicule`` : ``'L7e-C'`` · ``nb_vehicules`` : ex. 3
     - en vigueur, du 01/01/2025 au 31/12/2029
   * - ``TRA-EQ-131``
     - Achat ou location, par une personne morale, de vélos-cargos neufs ou reconditionnés
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2025 au 30/09/2025
   * - ``TRA-EQ-132``
     - Appareil de mesure, d’analyse et d’optimisation de la consommation de carburant d’un navire de pêche
     - ``CEE.TRA_EQ_132(…)``
     - ``type_navire`` : ``'art_trainant'``, ``'art_dormant'``, ``'navire_ecole'`` · ``longueur`` : ex. 20, en m · ``nb_jours_mer`` : ex. 200
     - en vigueur, du 01/01/2025 au 31/12/2029
   * - ``TRA-EQ-133``
     - Achat ou location d’une voiture particulière électrique d’occasion
     - ``CEE.TRA_EQ_133(…)``
     - ``nb_vehicules`` : ex. 3
     - en vigueur, du 01/09/2026 au 31/08/2030
   * - ``TRA-SE-101``
     - Formation d’un chauffeur de transport à la conduite économe
     - ``CEE.TRA_SE_101(…)``
     - ``categorie_vehicule`` : ``'N2'`` · ``nb_personnes_formees`` : ex. 10
     - **supprimée le 29/10/2026**, ouverte depuis le 01/01/2015
   * - ``TRA-SE-102``
     - Formation d’un chauffeur de véhicule léger à la conduite économe
     - ``CEE.TRA_SE_102(…)``
     - ``categorie_vehicule`` : ``'M1'`` · ``nb_personnes_formees`` : ex. 10
     - **supprimée le 29/10/2026**, ouverte depuis le 01/01/2015
   * - ``TRA-SE-104``
     - Station de gonflage des pneumatiques
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2015 au 23/09/2026
   * - ``TRA-SE-105``
     - Recreusage des pneumatiques
     - ``CEE.TRA_SE_105(…)``
     - ``nb_pneumatiques`` : ex. 100
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``TRA-SE-106``
     - Mesure et optimisation des consommations de carburant pour une unité de transport fluvial
     - ``CEE.TRA_SE_106(…)``
     - ``type_unite`` : ``'automoteur'``, ``'pousseur'`` · ``bassin_navigation`` : ``'seine'`` · ``equipement`` : ``'debitmetre'``, ``'debitmetre_et_navigation'`` · automoteur : ``port_en_lourd_t``, ``tkm_releve`` · pousseur : ``puissance_kw``, ``km_releve`` (relevés de 6 mois)
     - en vigueur depuis le 31/07/2015, sans fin connue
   * - ``TRA-SE-107``
     - Carénage sur une unité de transport fluvial
     - ``CEE.TRA_SE_107(…)``
     - ``type_unite`` : ``'automoteur'``, ``'pousseur'``, ``'barge'`` · ``bassin_navigation`` : ``'seine'`` · automoteur : ``port_en_lourd_t``, ``tkm_releve`` · pousseur : ``puissance_kw``, ``km_releve`` (relevés de 6 mois)
     - **supprimée le 29/10/2026**, ouverte depuis le 22/12/2015
   * - ``TRA-SE-108``
     - Gestion externalisée de la globalité du poste pneumatique (Véhicules de transport de marchandises)
     - ``CEE.TRA_SE_108(…)``
     - ``nb_ensembles_articules`` : ex. 3 · ``nb_porteurs`` : ex. 3
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``TRA-SE-109``
     - Gestion externalisée de la globalité du poste pneumatique (Véhicules de transport de personnes)
     - ``CEE.TRA_SE_109(…)``
     - ``nb_vehicules`` : ex. 3
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``TRA-SE-110``
     - Gestion optimisée de la globalité du poste pneumatique (Véhicules de transport de marchandises)
     - ``CEE.TRA_SE_110(…)``
     - ``nb_ensembles_articules`` : ex. 3 · ``nb_porteurs`` : ex. 3
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``TRA-SE-111``
     - Gestion optimisée de la globalité du poste pneumatique (Véhicules de transport de personnes)
     - ``CEE.TRA_SE_111(…)``
     - ``nb_vehicules`` : ex. 3
     - **supprimée le 29/10/2026**, ouverte depuis le 01/01/2015
   * - ``TRA-SE-112``
     - Service d’autopartage en boucle
     - ``CEE.TRA_SE_112(…)``
     - ``nb_abonnements`` : ex. 100
     - **supprimée le 29/10/2026**, ouverte depuis le 20/03/2015
   * - ``TRA-SE-113``
     - Suivi des consommations de carburants grâce à des cartes privatives
     - ``CEE.TRA_SE_113(…)``
     - ``nb_cartes`` : ex. 100
     - **supprimée le 29/10/2026**, ouverte depuis le 01/01/2015
   * - ``TRA-SE-114``
     - Covoiturage de longue distance
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2023 au 05/09/2024
   * - ``TRA-SE-115``
     - Covoiturage de courte distance
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2023 au 31/01/2025
   * - ``TRA-SE-116``
     - Fret ferroviaire
     - ``CEE.TRA_SE_116(…)``
     - ``type_flux`` : ``'existant'``, ``'nouveau'`` · ``tkm`` : t.km du relevé, ex. 1000000 · ``duree_contrat_mois`` : 3 à 12 · ``categorie_nst`` : ``'01'``, ``'07'``, ``'autres'``…, pour un flux nouveau · ``traction_100_electrique`` : anciennes versions seulement
     - en vigueur, du 29/10/2022 au 31/12/2029
   * - ``TRA-SE-117``
     - Fret fluvial
     - ``CEE.TRA_SE_117(…)``
     - ``type_flux`` : ``'existant'``, ``'nouveau'`` · ``trajets`` : liste de dictionnaires ``type_bateau``, ``port_en_lourd_t`` ou ``puissance_kw``, ``voie``, ``tkm`` · ``duree_contrat_mois`` : 3 à 12
     - en vigueur, du 01/01/2025 au 31/12/2029

RES-CH-104 : poste de livraison de chaleur
------------------------------------------

Réhabilitation d'un poste de livraison de chaleur desservant 40 appartements à Lille (RES-CH-104) :

.. code-block:: python

   from CEE.CEE import calcul_CEE

   def mwh(kwh):
       return f"{kwh / 1000:,.1f} MWh cumac".replace(",", " ")

   print(mwh(calcul_CEE("RES-CH-104", date_engagement="2026-09-28",
                        nb_appartements=40, departement=59)))

Sortie réelle :

.. code-block:: text

   732.0 MWh cumac

Voiture électrique d'occasion
-----------------------------

Trois véhicules achetés (TRA-EQ-133, applicable au 01/09/2026) :

.. code-block:: python

   print(mwh(calcul_CEE("TRA-EQ-133", date_engagement="2026-09-28",
                        nb_vehicules=3)))

Sortie réelle :

.. code-block:: text

   126.6 MWh cumac

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 25 45 30

   * - Paramètre
     - Rôle
     - Valeurs
   * - ``nb_appartements``
     - logements raccordés au poste
     - entier
   * - ``zone`` / ``departement``
     - zone climatique
     - ``"H1"``…``"H3"`` ou numéro

.. code-block:: python

   # variante : même poste à Marseille
   print(mwh(calcul_CEE("RES-CH-104", date_engagement="2026-09-28",
                        nb_appartements=40, departement=13)))

Sortie réelle :

.. code-block:: text

   448.0 MWh cumac

Pièges
------

.. code-block:: python

   ref = dict(date_engagement="2026-09-28")

   # 1. masse du véhicule utilitaire en tonnes, pas en kg
   utilitaire = dict(origine="neuf", categorie_vehicule="N1", nb_vehicules=1)
   print("TRA-EQ-114, masse_ordre_marche_t = 1.5 ->", mwh(calcul_CEE(
       "TRA-EQ-114", masse_ordre_marche_t=1.5, **utilitaire, **ref)))
   # 2. relevé de 6 mois : doublé par le calcul, sauf pour TRA-EQ-101 et TRA-EQ-107
   print("TRA-EQ-108, 100 voyages en 6 mois ->", mwh(calcul_CEE(
       "TRA-EQ-108", type_ligne="Calais_Folkstone", nb_voyage_ligne=100, **ref)))
   print("TRA-EQ-107, 100 voyages en 6 mois ->", mwh(calcul_CEE(
       "TRA-EQ-107", type_bateau="Bateau DEK (1 000 t)", bassin_navigation="Seine", nb_voyage_uti=2 * 100, **ref)))
   # 3. concentration : litres d'auxiliaire par litre de gazole
   auxiliaire = dict(type_acquisition="auxiliaire", gain=0.03, volume_auxiliaire_m3=1)
   print("TRA-EQ-119, concentration = 0.001 ->", mwh(calcul_CEE(
       "TRA-EQ-119", concentration=0.001, **auxiliaire, **ref)))
   # 4. cas refusés
   for fiche, p in (("TRA-EQ-114", dict(masse_ordre_marche_t=1500, **utilitaire)),
                    ("TRA-EQ-119", dict(concentration=1000, **auxiliaire)),
                    ("TRA-EQ-107", dict(type_bateau="1000 t", bassin_navigation="Seine", nb_voyage_uti=200)),
                    ("TRA-EQ-129", dict(operation="neuf", type_vehicule="porteur", nb_vehicules=1, ptac_t=3.5)),
                    ("RES-CH-105", dict(dn=110, longueur=500, duree_utilisation_mois=12)),
                    ("TRA-SE-116", dict(type_flux="existant", tkm=1000000, duree_contrat_mois=24))):
       try:
           calcul_CEE(fiche, **p, **ref)
       except ValueError as e:
           print("refusé :", e)

Sortie réelle :

.. code-block:: text

   TRA-EQ-114, masse_ordre_marche_t = 1.5 -> 116.0 MWh cumac
   TRA-EQ-108, 100 voyages en 6 mois -> 1 258.0 MWh cumac
   TRA-EQ-107, 100 voyages en 6 mois -> 760.0 MWh cumac
   TRA-EQ-119, concentration = 0.001 -> 291.0 MWh cumac
   refusé : TRA-EQ-114 : masse_ordre_marche_t = 1500 ; la masse est en TONNES (1 500 kg -> 1.5) et un véhicule N1 ou N2 ne dépasse pas 12 t.
   refusé : TRA-EQ-119 : concentration = 1000 ; Z est le rapport litres d'auxiliaire / litres de gazole traités, inférieur à 1 (1 L pour 1 000 L -> 0.001).
   refusé : TRA-EQ-107 : type_bateau = '1000 t' inconnu. Valeurs admises : 'Bateau DEK (1 000 t)', 'Bateau RHK (1 350 t)', 'Bateau Grand Rhénan (2 500 t)', 'Bateau Convois (4 400 t)'.
   refusé : TRA-EQ-129 : ptac_t = 3.5 hors des tranches de la fiche.
   refusé : RES-CH-105 : dn = 110 inconnu. Valeurs admises : 32, 40, 50, 65, 80, 100, 125, 150, 175, 200, 250, 300, 350, 400, 450, 500, 550, 600, 700, 800, 900, 1000.
   refusé : TRA-SE-116 : duree_contrat_mois = 24 ; la fiche exige 3 à 12 mois.

1. **Masse en tonnes.** La carte grise donne des kilogrammes : divisez par 1 000. Une masse
   saisie en kg est refusée.
2. **Voyages.** Pour TRA-EQ-101 et 107, saisissez les voyages **par an**, soit deux fois le
   relevé de 6 mois. Les autres fiches fluviales et TRA-EQ-108 attendent le relevé et le
   doublent.
3. **Concentration.** Pour un dosage de 1 pour 1 000, saisissez 0,001. Une valeur de 1 ou
   plus est refusée.
4. **TRA-EQ-101 et 107 : texte exact.** Un type de bateau mal écrit est refusé, avec la liste
   des valeurs admises.

Avant la version 202612100005, ces saisies donnaient un volume faux ou une erreur Python :
vérifiez vos anciens calculs.

Contrôle sur les fiches officielles
-----------------------------------

Ce bloc recopie les montants de la section 5 des fiches officielles et les compare au
calcul. Il n'est utile que pour vérifier la bibliothèque, par exemple après une mise à
jour.

.. code-block:: python

   Z = ["H1", "H2", "H3"]
   BASSINS = ["seine", "rhone", "nord_pas_de_calais", "rhin_moselle", "interbassin"]
   cas = []                         # (fiche, paramètres, kWh cumac de la fiche officielle)
   def ajoute(fiche, kwh, **p):
       cas.append((fiche, p, kwh))

   # réseaux de chaleur, éclairage extérieur
   for s, m in dict(bureaux=210, enseignement=140, sante=200, commerces=170, hotellerie_restauration=260, autres=140).items():
       for z, k in zip(Z, (1.1, .9, .6)):
           ajoute("RES-CH-103", m * k * 1000, secteur_activite=s, surface_chauffee=1000, zone=z)
   for z, m in zip(Z, (18300, 15200, 11200)):
       ajoute("RES-CH-104", m * 10, nb_appartements=10, zone=z)
   MOIS = {12: 1, 11: .92, 10: .83, 9: .75, 8: .67, 7: .58, 6: .5}
   DN105 = {32: 3200, 40: 3500, 50: 3900, 65: 4500, 80: 5000, 100: 5800, 125: 6500, 150: 7200, 175: 8000, 200: 8700, 250: 10000,
            300: 11300, 350: 12600, 400: 13800, 450: 14900, 500: 16100, 550: 17300, 600: 18400, 700: 20700, 800: 22900, 900: 25300, 1000: 27800}
   DN106 = (32, 40, 50, 60, 65, 80, 100, 125, 150, 175, 200, 250, 300, 350, 400)
   VAPEUR = (8700, 10800, 13000, None, 13600, 15900, 19700, 21400, 24900, 28400, 31700, 38400, 41600, 43000, 44800)
   CALO = {("classe_4", "eau_chaude"): (3300, 3800, 4500, 5000, 5300, 6000, 6800, 7600, 8400, 9100, 9800, 11100, 12300, 13400, 14600),
           ("classe_4", "eau_surchauffee"): (5000, 5900, 6800, 7700, 8100, 9100, 10400, 11700, 12900, 14000, 15100, 17000, 18800, 20600, 22400),
           ("series_1_2_3", "eau_chaude"): (3800, 4400, 4900, 5400, 5700, 6500, 7500, 8300, 9100, 10100, 11000, 12900, 14300, 16200, 17800),
           ("series_1_2_3", "eau_surchauffee"): (5800, 6700, 7600, 8300, 8700, 10000, 11500, 12800, 14000, 15500, 16900, 19900, 22000, 24900, 27300),
           ("classe_4", "vapeur"): VAPEUR, ("series_1_2_3", "vapeur"): VAPEUR}
   for n, k in MOIS.items():
       for dn, m in DN105.items():
           ajoute("RES-CH-105", m * k * 100, dn=dn, longueur=100, duree_utilisation_mois=n)
       for (norme, fluide), ligne in CALO.items():
           for dn, m in zip(DN106, ligne):
               if m:
                   ajoute("RES-CH-106", m * k * 100, norme_isolation=norme, fluide=fluide, dn=dn, longueur=100, duree_utilisation_mois=n)
   ajoute("RES-CH-108", 500000 * 14.134, chaleur_nette_kwh_an=500000)
   ajoute("RES-EC-104", 4000 * 100 + 5600 * 50, nb_luminaires_gradation=100, nb_luminaires_gradation_detection=50)

   # montants par unité : fiche, paramètre de nombre, {paramètres: montant}
   def unites(fiche, nombre, nom, table):
       for v, m in table.items():
           ajoute(fiche, m * 3, **{nombre: 3, nom: v})
   unites("TRA-EQ-103", "nb_vehicules", "categorie_vehicule", dict(M1=1600, N1=2700, N2=27000, N3=27000, M2=19900, M3=19900))
   unites("TRA-EQ-121", "nb_cycles", "mode_acquisition", dict(achat=8700, location=4000))
   unites("TRA-EQ-123", "nb_simulateurs", "categorie_vehicule", dict(M1=87400, N1=87400, M2=39000, M3=39000, N2=39000, N3=39000))
   unites("TRA-EQ-124", "consommation_kwh", "type_port", dict(maritime=13.4, fluvial=45))
   unites("TRA-EQ-125", "nb_heures_moteur", "type_vehicule", dict(fret=800, travaux_voies=1800, manoeuvres_triage=950))
   unites("TRA-SE-101", "nb_personnes_formees", "categorie_vehicule", dict(N2=12400, N3=12400, M2=9100, M3=9100))
   unites("TRA-SE-102", "nb_personnes_formees", "categorie_vehicule", dict(M1=2900, N1=2400))
   unites("TRA-EQ-101", "nb_voyage_an", "longueur_uti", dict(UTIinf9=9300 * 2, UTIsup9=18500 * 2))
   cas = [(f, dict(p, nb_uti=2) if f == "TRA-EQ-101" else p, o) for f, p, o in cas]
   for f, n, m in (("TRA-EQ-115", "nb_vehicules", 181300), ("TRA-EQ-122", "nb_engins", 72900), ("TRA-EQ-133", "nb_vehicules", 42200),
                   ("TRA-SE-105", "nb_pneumatiques", 360), ("TRA-SE-109", "nb_vehicules", 580), ("TRA-SE-111", "nb_vehicules", 430),
                   ("TRA-SE-112", "nb_abonnements", 6000), ("TRA-SE-113", "nb_cartes", 750)):
       ajoute(f, m * 3, **{n: 3})
   for f, articule, porteur in (("TRA-SE-108", 4700, 1700), ("TRA-SE-110", 3900, 1400)):
       ajoute(f, articule * 3, nb_ensembles_articules=3)
       ajoute(f, porteur * 3, nb_porteurs=3)

   # lubrifiants, pneumatiques, groupes frigorifiques
   for v, p, k in (("volume_diesel_l", "fuel_economy_diesel_pct", 33), ("volume_essence_l", "fuel_economy_essence_pct", 19.4),
                   ("volume_mixte_l", "fuel_economy_mixte_pct", 29.1)):
       ajoute("TRA-EQ-104", k * 1000 * 1.5, **{v: 1000, p: 1.5})
   for c, k in (("a", .011), ("b", .008), ("c", .006)):
       ajoute("TRA-EQ-106", k * 4 * 50000, kilometrage_annuel_moyen=50000, **{"nb_pneus_classe_" + c: 4})
   ajoute("TRA-EQ-111", 187700 * (2.5 - 1.93), rg_pondere=2.5)
   ajoute("TRA-EQ-113", 38700 * 10 * 1.5, volume_lubrifiant_m3=10, y1_pct=-.5, y2_pct=1)
   PECHE = {(8, 11.9): (10100, 4500, 12700, 3700, 7400, 1100, 11300, 2600), (12, 15.9): (12400, 6000, 14000, 6100, 13200, 6100, 0, 6100),
            (16, 19.9): (13700, 5700, 18500, 6100, 19100, 3600, 17400, 5800), (20, 23.9): (20300, 5800, 18900, 6400, 13600, 6200, 18800, 6200),
            (24, 30): (23700, 0, 29500, 7900, 16800, 6500, 22900, 7000)}
   FACADES = [(f, a) for f in ("manche", "atlantique", "mediterranee", "dom") for a in ("trainants", "dormants")]
   for longueurs, ligne in PECHE.items():
       for L in longueurs:
           for (f, a), g in zip(FACADES, ligne):
               ajoute("TRA-EQ-118", 1.5 * g * 10, gain_pct=1.5, navires=[dict(facade=f, art=a, longueur=L, volume_m3=10)])
   ajoute("TRA-EQ-119", 9700 * 1 / .001 * .03, type_acquisition="auxiliaire", gain=.03, volume_auxiliaire_m3=1, concentration=.001)
   ajoute("TRA-EQ-119", 9700 * 1000 * .03, type_acquisition="carburant_traite", gain=.03, volume_carburant_m3=1000)

   # fluvial et ferroviaire : le relevé de 6 mois est multiplié par 2
   for b, *gains in (("Seine", 3800, 7900, 8500, 9000), ("Rhône", 3200, 7500, 7800, 8500), ("Nord Pas-de-Calais", 3300, 4000, 4700, 8300),
                     ("Rhin/Moselle", 1200, 2600, 4100, 6500), ("Interbassin", 2900, 5500, 6300, 8000)):
       for t, g in zip(("DEK (1 000 t)", "RHK (1 350 t)", "Grand Rhénan (2 500 t)", "Convois (4 400 t)"), gains):
           ajoute("TRA-EQ-107", g * 200, type_bateau="Bateau " + t, bassin_navigation=b, nb_voyage_uti=200)       # 200 voyages par an
   ajoute("TRA-EQ-108", 6290 * 2 * 100, type_ligne="Calais_Folkstone", nb_voyage_ligne=100)
   ajoute("TRA-EQ-108", (145 * 800 - 72 * 900) * 2 * 100, type_ligne="Autre", nb_voyage_ligne=100,
          distance_routiere_france=800, distance_feroviaire_france=900)
   for b, g in zip(BASSINS, (3.4, 3.3, 3.2, 2.7, 3.1)):
       ajoute("TRA-EQ-109", g * 2 * 1000, bassin_navigation=b, tkm_releve=1000)
   for t, ligne in dict(freycinet=(1.2, .8, 1.2, .6, .9), campinois=(1.5, 1.3, 1.5, .7, 1.2), dek=(1.9, 1.7, 1.7, 1.1, 1.6),
                        rhk=(3.1, 3, 2, 1.5, 2.5), grand_rhenan=(3.3, 3.1, 2.2, 2, 2.7)).items():
       for b, g in zip(BASSINS, ligne):
           ajoute("TRA-EQ-110", g * 2 * 1000, type_automoteur=t, bassin_navigation=b, tkm_releve=1000)
   PORT = ((251, 400), (401, 650), (651, 1000), (1001, 1500), (1501, 3000))     # port en lourd, t
   KW = ((295, 590), (591, 880), (881, 2000))                                  # puissance du pousseur
   FLUVIAL = {
       "TRA-EQ-120": (((.93, 1.06, .94, 1.11, 1.02), (.86, .93, .87, 1.1, .95), (.75, .8, .8, .97, .83), (.41, .45, .73, .85, .59), (.37, .42, .68, .73, .52)),
                      ((460, 490, 360, None, 440), (710, 750, 500, None, 650), (900, 870, 700, 1500, 980)), {}, 1),
       "TRA-SE-106": (((.8, .91, .81, .95, .87), (.74, .8, .74, .94, .81), (.65, .69, .68, .83, .71), (.36, .38, .63, .73, .52), (.32, .36, .58, .63, .47)),
                      ((400, 420, 310, None, 370), (610, 650, 430, None, 560), (770, 750, 600, 1300, 840)), dict(equipement="debitmetre"), .05),
       "TRA-SE-107": (((.025, .028, .025, .03, .027), (.023, .025, .023, .029, .025), (.02, .021, .021, .026, .022), (.011, .012, .02, .023, .016), (.009, .011, .018, .019, .014)),
                      ((12, 13, 10, None, 12), (19, 20, 13, None, 18), (24, 23, 19, 39, 26)), {}, 1)}
   for f, (automoteurs, pousseurs, plus, y) in FLUVIAL.items():
       for type_unite, tailles, nom, releve, table in (("automoteur", PORT, "port_en_lourd_t", "tkm_releve", automoteurs),
                                                       ("pousseur", KW, "puissance_kw", "km_releve", pousseurs)):
           for bornes, ligne in zip(tailles, table):
               for x in bornes:
                   for b, g in zip(BASSINS, ligne):
                       if g:
                           ajoute(f, g * y * 2 * 1000, type_unite=type_unite, bassin_navigation=b, **{nom: x, releve: 1000}, **plus)
   ajoute("TRA-SE-106", .8 * .07 * 2 * 1000, type_unite="automoteur", bassin_navigation="seine", port_en_lourd_t=400,
          tkm_releve=1000, equipement="debitmetre_et_navigation")
   for b, g in zip(BASSINS, (.009, .01, .01, .014, .011)):
       ajoute("TRA-SE-107", g * 2 * 1000, type_unite="barge", bassin_navigation=b, tkm_releve=1000)
   for mot, (a, b, c) in dict(thermique=(147.567, 103.285, 71.655), diesel_electrique=(54.024, 40.809, 29.212)).items():
       for t, k in dict(reception_privatif=a, travail=a, petit_passagers=b, restaurant=c, promenade=c, automoteur=c, plaisance=c, peniche_hotel=c).items():
           for R in (200, 300):                                                 # réception : plafond de 275 h
               ajoute("TRA-EQ-126", k * (min(R, 275) if t == "reception_privatif" else R) * 150, motorisation_initiale=mot,
                      type_bateau=t, heures_relevees=R, puissance_initiale_kw=150)
   for mot, (a, b, c, d) in dict(electrique=(121.59, 79.21, 43.85, 31.96), hybride_serie=(113.26, 70.88, 35.52, 23.63),
                                 hybride_parallele=(59.66, 38.69, 21.19, 15.3)).items():
       for t, k in dict(reception=a, travail=a, petit_passagers=b, restaurant=c, promenade=c, automoteur=c, croisiere_hebergement=c,
                        peniche_hotel=c, plaisance=d).items():
           for R in (200, 300):
               ajoute("TRA-EQ-127", k * (min(R, 275) if t == "reception" else R) * 50, motorisation=mot, type_bateau=t,
                      heures_relevees=R, puissance_kw=50)

   # véhicules électriques
   for f, o, m1, vul in (("TRA-EQ-114", "neuf", 74200, (116000, 125400, 172600)), ("TRA-EQ-114", "retrofit", 59800, (93400, 101000, 139000)),
                         ("TRA-EQ-117", "neuf", 49100, (70200, 75800, 104400)), ("TRA-EQ-117", "retrofit", 39500, (56500, 61100, 84100))):
       ajoute(f, m1, origine=o, categorie_vehicule="M1", nb_vehicules=1)
       for masse, i in ((1.2, 0), (1.55, 0), (1.56, 1), (2, 1), (2.01, 2)):
           ajoute(f, vul[i], origine=o, categorie_vehicule="N1", nb_vehicules=1, masse_ordre_marche_t=masse)
   for c, m in dict(autocar_retrofit=1049900, autocar_standard=1602800, autocar_grande_capacite=2564500).items():
       ajoute("TRA-EQ-128", m, categorie_vehicule=c, nb_vehicules=1)
   for c, petite, grande in (("autobus_retrofit", 1538500, 769200), ("autobus_standard", 2350700, 1175300), ("autobus_grande_capacite", 3291000, 1645500)):
       ajoute("TRA-EQ-128", petite, categorie_vehicule=c, nb_vehicules=1, commune_listee_annexe_I=False)
       ajoute("TRA-EQ-128", grande, categorie_vehicule=c, nb_vehicules=1, commune_listee_annexe_I=True)
   for o, ms, petite, grande in (("neuf", (222300, 433100, 671500, 824000, 1015700, 1918500), 1572900, 786500),
                                 ("retrofit", (132100, 257300, 425600, 522200, 643700, 1216000), 996900, 498500)):
       for t, i in ((3.6, 0), (4.25, 1), (7.4, 1), (7.5, 2), (12, 2), (12.1, 3), (18.9, 3), (19, 4), (25.9, 4), (26, 5)):
           ajoute("TRA-EQ-129", ms[i], operation=o, type_vehicule="porteur", nb_vehicules=1, ptac_t=t)
       ajoute("TRA-EQ-129", ms[5], operation=o, type_vehicule="tracteur_routier", nb_vehicules=1)
       ajoute("TRA-EQ-129", petite, operation=o, type_vehicule="benne_ordures_menageres", nb_vehicules=1, commune_listee_annexe_I=False)
       ajoute("TRA-EQ-129", grande, operation=o, type_vehicule="benne_ordures_menageres", nb_vehicules=1, commune_listee_annexe_I=True)
   for a, l7, l6 in (("particulier_vendeur_loueur", 36400, 19000), ("collectivite_etat", 86100, 48800), ("autre_personne_morale", 72900, 41300)):
       ajoute("TRA-EQ-130", l7, acquereur=a, categorie_vehicule="L7e-C", nb_vehicules=1)
       ajoute("TRA-EQ-130", l6, acquereur=a, categorie_vehicule="L6e-B", nb_vehicules=1)
   for t, ms in dict(art_trainant=(2600, 6200, 7800), art_dormant=(1000, 1800, 4000), navire_ecole=(1400, 2600)).items():
       for L, m in zip((16, 20, 24), ms):
           ajoute("TRA-EQ-132", m * 200, type_navire=t, longueur=L, nb_jours_mer=200)

   # fret ferroviaire et fluvial : durée du contrat / durée du relevé (6 mois au plus)
   for C, k in ((3, 1), (6, 1), (12, 2)):
       ajoute("TRA-SE-116", .19 * k * 1e6, type_flux="existant", tkm=1e6, duree_contrat_mois=C)
       for nst, m in {"01": .172, "03": .172, "04": .172, "09": .172, "07": .142, "08": .142, "12": .142, "autres": .105}.items():
           ajoute("TRA-SE-116", m * k * 1e6, type_flux="nouveau", categorie_nst=nst, tkm=1e6, duree_contrat_mois=C)
   VOIES = ("seine", "petite_oise_oise", "rhone_saone", "rhin", "moselle", "canal_grand_gabarit", "canal_moyen_gabarit")
   BATEAUX = [("automoteur", "port_en_lourd_t", t) for t in ((399,), (400, 649), (650, 999), (1000, 1499), (1500, 2999), (3000,))]
   BATEAUX += [("pousseur", "puissance_kw", t) for t in ((879,), (880,))]
   GA = {"existant": ((.1156, .1541, .1043, .293, .1005, .2753, .1748), (.1391, .1522, .1353, .293, .1325, .293, .1794),
                      (.1823, .2133, .1794, .293, .1776, .293, .1841), (.2217, .2311, .1982, .1738, .1964, .1428, .293),
                      (.2358, .2321, .2067, .2123, .217, .1926, None), (.2508, None, .293, None, .2396, .1926, None),
                      (.1735, None, .1725, None, None, None, .212), (.2514, None, .2458, .2449, .2458, .2449, .2749)),
         "nouveau": ((.1133, .151, .1022, .2872, .0985, .2698, .1713), (.1363, .1492, .1326, .2872, .1298, .2872, .1759),
                     (.1786, .209, .1759, .2872, .174, .2872, .1805), (.2173, .2265, .1943, .1703, .1924, .14, .2872),
                     (.2311, .2274, .2026, .2081, .2127, .1887, None), (.2458, None, .2872, None, .2348, .1887, None),
                     (.17, None, .1691, None, None, None, .2078), (.2464, None, .2409, .24, .2409, .24, .2694))}
   for flux, table in GA.items():
       for (t, nom, tailles), ligne in zip(BATEAUX, table):
           for x in tailles:
               for voie, g in zip(VOIES, ligne):
                   if g:
                       ajoute("TRA-SE-117", g * 2 * 1e6, type_flux=flux, duree_contrat_mois=12,
                              trajets=[{"type_bateau": t, nom: x, "voie": voie, "tkm": 1e6}])

   ecarts = [(f, p, o) for f, p, o in cas
             if abs(calcul_CEE(f, date_engagement="2026-09-28", **p) - o) > 1e-6 * o]
   print(len(cas), "montants,", len({c[0] for c in cas}), "fiches,", len(ecarts), "écart")

Sortie réelle :

.. code-block:: text

   1542 montants, 47 fiches, 0 écart

.. admonition:: Validation : 1 542 montants des fiches officielles
   :class: validation

   **Source** : section 5 (« Montant de certificats en kWh cumac ») des 47 fiches
   d'opérations standardisées calculées ici (6 réseaux, 41 transport), relues dans la
   version en vigueur au 28/09/2026 : 39 copies publiées par l'ADEME
   (calculateur-cee.ademe.fr) et 8 annexes d'arrêtés publiées par l'INERIS
   (aida.ineris.fr).
   **Montage** : section « Contrôle sur les fiches officielles » (code exécuté),
   engagement au 28/09/2026.

   .. list-table::
      :header-rows: 1
      :widths: 52 18 18 12

      * - Contrôle (kWh cumac)
        - Publié
        - Modèle
        - Écart
      * - RES-CH-104, H1, par appartement
        - 18 300
        - 18 300
        - 0
      * - TRA-EQ-114 vA83.5, utilitaire neuf de 1,56 t
        - 125 400
        - 125 400
        - 0
      * - TRA-SE-116 vA65.2, flux existant, 10⁶ t.km, contrat de 12 mois
        - 380 000
        - 380 000
        - 0
      * - Ensemble des 47 fiches
        - 1 542 montants
        - 1 542 identiques
        - 0

   **Ce que disent les chiffres.** Le contrôle porte sur les diamètres, les durées, les
   bassins, les types de véhicules et de bateaux, avec les tranches prises à leurs bornes.

   **Conclusion.** Montants validés à cette date. L'éligibilité, les bonifications et les
   anciennes versions ne sont pas contrôlées ici. 14 de ces fiches sont supprimées depuis
   le 29/10/2026.
