.. _cee_agriculture:

============
Agriculture
============

Fiches AGRI : serres, élevage, séchage, tracteurs et moteurs agricoles.

.. warning::

   **29 fiches ont été supprimées à l'automne 2026** : 27 le 29 octobre, BAR-TH-168 le
   4 novembre, BAR-TH-159 le 25 novembre. Pour un engagement postérieur, le calcul rend 0 avec
   une alerte (version 202612100005 ou plus récente). Liste et opérations encore admises :
   :ref:`cee_fiches_supprimees_2026`.

   **AGRI-TH-108 (pompe à chaleur de serre) a un nouveau barème** à la même date :
   :ref:`cee_agri_th_108_2026`.

Tableau du secteur
------------------

**29 fiches** de ce secteur au catalogue (engagements possibles du 01/01/2015 au 28/09/2026 ; 25 ont un calcul codé), une ligne par fiche : nom, désignation, fonction Python, valeurs des paramètres et dates de validité.

La colonne **dates de validité** donne la période d'engagement : une opération n'ouvre droit à certificats que si elle est **engagée** entre ces deux jours. Les fiches **abrogées** restent au tableau (elles ont servi : un engagement antérieur à leur date de fin reste valable) et portent leur date de fin ; celles dont le calcul n'est pas codé sont marquées comme telles, avec « — » dans la colonne de la fonction. Règles détaillées : :doc:`date_validite`.

Les valeurs de l'avant-dernière colonne sont celles que **le code accepte** : ce sont les valeurs passées à ``calcul_CEE`` par les appels ci-dessous, exécutés à chaque construction de cette page (le banc compare la sortie publiée à la sortie réelle). Quand la docstring de la fiche ne cite aucune valeur, la cellule donne la **valeur testée** (``ex.``) et les bornes qu'elle énonce, plutôt qu'une liste inventée.

.. code-block:: python

   from CEE.CEE import calcul_CEE

   def mwh(kwh):
       return f"{kwh / 1000:,.1f} MWh cumac".replace(",", " ")

   print("AGRI-EQ-101 : " + mwh(calcul_CEE("AGRI-EQ-101", date_engagement="2026-09-28", type_serre='maraichere', surface=5000)))
   print("AGRI-EQ-102 : " + mwh(calcul_CEE("AGRI-EQ-102", date_engagement="2026-09-28", type_serre='maraichere', surface=5000)))
   print("AGRI-EQ-104 : " + mwh(calcul_CEE("AGRI-EQ-104", date_engagement="2026-09-28", type_serre='maraichere', surface=5000)))
   print("AGRI-EQ-105 : " + mwh(calcul_CEE("AGRI-EQ-105", date_engagement="2026-09-28", nombre_vehicules=3)))
   print("AGRI-EQ-106 : " + mwh(calcul_CEE("AGRI-EQ-106", date_engagement="2026-09-28", type_regulation='capteurs_thermiques', volume_cereales=2000)))
   print("AGRI-EQ-107 : " + mwh(calcul_CEE("AGRI-EQ-107", date_engagement="2026-09-28", type_serre='maraichere', surface=5000)))
   print("AGRI-EQ-108 : " + mwh(calcul_CEE("AGRI-EQ-108", date_engagement="2026-09-28", surface=5000)))
   print("AGRI-EQ-109 : " + mwh(calcul_CEE("AGRI-EQ-109", date_engagement="2026-09-28", type_paroi='double_paroi_etfe', type_serre='maraichere', surface=5000)))
   print("AGRI-EQ-111 : " + mwh(calcul_CEE("AGRI-EQ-111", date_engagement="2026-09-28", type_serre='maraichere', surface=5000)))
   print("AGRI-EQ-112 : " + mwh(calcul_CEE("AGRI-EQ-112", date_engagement="2026-09-28", type_serre='maraichere', surface=5000)))
   print("AGRI-SE-101 : " + mwh(calcul_CEE("AGRI-SE-101", date_engagement="2026-09-28", puissance_moteur_ch=150)))
   print("AGRI-TH-101 : " + mwh(calcul_CEE("AGRI-TH-101", date_engagement="2026-09-28", surface=5000)))
   print("AGRI-TH-102 : " + mwh(calcul_CEE("AGRI-TH-102", date_engagement="2026-09-28", surface=5000)))
   print("AGRI-TH-103 : " + mwh(calcul_CEE("AGRI-TH-103", date_engagement="2026-09-28", production_laitiere=500000)))
   print("AGRI-TH-104 : " + mwh(calcul_CEE("AGRI-TH-104", date_engagement="2026-09-28", duree_besoins_ponderee=3000, duree_fonctionnement_compresseurs=2000, puissance_systeme_recuperation=50, puissance_a_couvrir=100, puissance_compresseurs=150, puissance_deja_recuperee=0)))
   print("AGRI-TH-105 : " + mwh(calcul_CEE("AGRI-TH-105", date_engagement="2026-09-28", production_laitiere=500000)))
   print("AGRI-TH-108 : " + mwh(calcul_CEE("AGRI-TH-108", date_engagement="2026-09-28", type_serre='maraichere', surface=5000, puissance_thermique_nominale=200, efficacite_saisonniere=130, type_pac='basse')))
   print("AGRI-TH-109 : " + mwh(calcul_CEE("AGRI-TH-109", date_engagement="2026-09-28", type_serre='maraichere', surface=5000)))
   print("AGRI-TH-110 : " + mwh(calcul_CEE("AGRI-TH-110", date_engagement="2026-09-28", type_serre='maraichere', surface=5000, puissance_thermique_nominale=500)))
   print("AGRI-TH-113 : " + mwh(calcul_CEE("AGRI-TH-113", date_engagement="2026-09-28", surface=5000)))
   print("AGRI-TH-118 : " + mwh(calcul_CEE("AGRI-TH-118", date_engagement="2026-09-28", surface=5000)))
   print("AGRI-UT-101 : " + mwh(calcul_CEE("AGRI-UT-101", date_engagement="2026-09-28", application='pompage_irrigation', puissance_nominale=150)))
   print("AGRI-UT-102 : " + mwh(calcul_CEE("AGRI-UT-102", date_engagement="2026-09-28", application='pompe_irrigation', puissance_nominale=150)))
   print("AGRI-UT-103 : " + mwh(calcul_CEE("AGRI-UT-103", date_engagement="2026-09-28", puissance_electrique_nominale=150)))
   print("AGRI-UT-104 : " + mwh(calcul_CEE("AGRI-UT-104", date_engagement="2026-09-28", type_condensation='atmosphere', puissance_electrique_nominale=150, zone='H1')))

Sorties de référence du secteur
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Sortie réelle :

.. code-block:: text

   AGRI-EQ-101 : 415.0 MWh cumac
   AGRI-EQ-102 : 1 450.0 MWh cumac
   AGRI-EQ-104 : 240.0 MWh cumac
   AGRI-EQ-105 : 55.2 MWh cumac
   AGRI-EQ-106 : 20.0 MWh cumac
   AGRI-EQ-107 : 850.0 MWh cumac
   AGRI-EQ-108 : 1 950.0 MWh cumac
   AGRI-EQ-109 : 5 300.0 MWh cumac
   AGRI-EQ-111 : 1 800.0 MWh cumac
   AGRI-EQ-112 : 2 050.0 MWh cumac
   AGRI-SE-101 : 22.4 MWh cumac
   AGRI-TH-101 : 480.0 MWh cumac
   AGRI-TH-102 : 650.0 MWh cumac
   AGRI-TH-103 : 56.5 MWh cumac
   AGRI-TH-104 : 990.0 MWh cumac
   AGRI-TH-105 : 69.0 MWh cumac
   AGRI-TH-108 : 2 910.0 MWh cumac
   AGRI-TH-109 : 45.0 MWh cumac
   AGRI-TH-110 : 56.0 MWh cumac
   AGRI-TH-113 : 1 250.0 MWh cumac
   AGRI-TH-118 : 1 850.0 MWh cumac
   AGRI-UT-101 : 315.0 MWh cumac
   AGRI-UT-102 : 240.0 MWh cumac
   AGRI-UT-103 : 124.5 MWh cumac
   AGRI-UT-104 : 1 590.0 MWh cumac

.. figure:: ../images/011_cee_agriculture_fiches.svg
   :alt: MWh cumac des 25 fiches CEE du secteur agriculture, colorées par famille, du plus petit au plus grand

   Les 25 montants ci-dessus en barres (échelle log), colorés par famille :
   ``AGRI-EQ`` (équipements, vert), ``AGRI-SE`` (systèmes énergétiques, orange),
   ``AGRI-TH`` (thermique, rouge), ``AGRI-UT`` (utilités, bleu). Le plus gros
   montant (``AGRI-EQ-109``, 5 300 MWh cumac) est 265 fois le plus petit
   (``AGRI-EQ-106``, 20 MWh cumac). Les montants dépendent des paramètres
   saisis par la page pour chaque fiche (valeurs de référence).

.. list-table::
   :header-rows: 1
   :widths: 12 22 16 37 13

   * - Nom de la fiche
     - Désignation
     - Fonction Python
     - Valeurs possibles des paramètres
     - Dates de validité
   * - ``AGRI-EQ-101``
     - Module d’intégration de température installé sur un ordinateur climatique
     - ``CEE.AGRI_EQ_101(…)``
     - ``type_serre`` : ``'maraichere'``, ``'horticole'`` · ``surface`` : ex. 5000
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``AGRI-EQ-102``
     - Double écran thermique
     - ``CEE.AGRI_EQ_102(…)``
     - ``type_serre`` : ``'maraichere'``, ``'horticole'`` · ``surface`` : ex. 5000
     - en vigueur, du 01/01/2015 au 31/03/2030
   * - ``AGRI-EQ-104``
     - Ecrans thermiques latéraux
     - ``CEE.AGRI_EQ_104(…)``
     - ``type_serre`` : ``'maraichere'``, ``'horticole'`` · ``surface`` : ex. 5000
     - en vigueur, du 01/01/2015 au 31/12/2029
   * - ``AGRI-EQ-105``
     - Stop & Start pour véhicules agricoles à moteur
     - ``CEE.AGRI_EQ_105(…)``
     - ``nombre_vehicules`` : ex. 3
     - **supprimée le 29/10/2026**, ouverte depuis le 19/12/2018
   * - ``AGRI-EQ-106``
     - Régulation de la ventilation des silos et des installations de stockage en vrac de céréales
     - ``CEE.AGRI_EQ_106(…)``
     - ``type_regulation`` : ``'capteurs_thermiques'``, ``'capteurs_thermiques_et_vitesse'`` · ``volume_cereales`` : ex. 2000
     - **supprimée le 29/10/2026**, ouverte depuis le 10/01/2020
   * - ``AGRI-EQ-107``
     - Isolation des parois de serre
     - ``CEE.AGRI_EQ_107(…)``
     - ``type_serre`` : ``'maraichere'``, ``'horticole'`` · ``surface`` : ex. 5000
     - en vigueur depuis le 31/07/2021, sans fin connue
   * - ``AGRI-EQ-108``
     - Stockage d’eau pour une serre bioclimatique
     - ``CEE.AGRI_EQ_108(…)``
     - ``surface`` : ex. 5000
     - en vigueur, du 31/07/2021 au 31/12/2028
   * - ``AGRI-EQ-109``
     - Couverture performante de serre
     - ``CEE.AGRI_EQ_109(…)``
     - ``type_paroi`` : ``'double_paroi_etfe'``, ``'double_paroi_verre_etfe'``, ``'simple_paroi_verre'``, ``'double_paroi_verre'`` · ``type_serre`` : ``'maraichere'``, ``'horticole'`` · ``surface`` : ex. 5000
     - en vigueur, du 31/07/2021 au 31/12/2028
   * - ``AGRI-EQ-110``
     - Séchage solaire par insufflation des produits et co-produits agricoles et forestiers utilisant des panneaux solaires hybrides
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 31/07/2021 au 23/09/2026
   * - ``AGRI-EQ-111``
     - Simple écran thermique
     - ``CEE.AGRI_EQ_111(…)``
     - ``type_serre`` : ``'maraichere'``, ``'horticole'`` · ``surface`` : ex. 5000
     - en vigueur, du 31/08/2024 au 31/07/2029
   * - ``AGRI-EQ-112``
     - Double paroi gonflable
     - ``CEE.AGRI_EQ_112(…)``
     - ``type_serre`` : ``'maraichere'``, ``'horticole'`` · ``surface`` : ex. 5000
     - en vigueur, du 01/01/2025 au 31/08/2030
   * - ``AGRI-SE-101``
     - Contrôle et préconisations de réglage du moteur d’un tracteur
     - ``CEE.AGRI_SE_101(…)``
     - ``puissance_moteur_ch`` : ex. 150
     - en vigueur, du 22/12/2015 au 31/03/2027
   * - ``AGRI-TH-101``
     - Dispositif de stockage d’eau chaude de type « Open Buffer »
     - ``CEE.AGRI_TH_101(…)``
     - ``surface`` : ex. 5000
     - en vigueur, du 01/01/2015 au 31/12/2029
   * - ``AGRI-TH-102``
     - Dispositif de stockage d’eau chaude
     - ``CEE.AGRI_TH_102(…)``
     - ``surface`` : ex. 5000
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``AGRI-TH-103``
     - Pré-refroidisseur de lait
     - ``CEE.AGRI_TH_103(…)``
     - ``production_laitiere`` : ex. 500000
     - en vigueur depuis le 20/03/2015, sans fin connue
   * - ``AGRI-TH-104``
     - Système de récupération de chaleur sur un groupe de production de froid hors tanks à lait
     - ``CEE.AGRI_TH_104(…)``
     - ``duree_besoins_ponderee`` : ex. 3000 · ``duree_fonctionnement_compresseurs`` : ex. 2000 · ``puissance_systeme_recuperation`` : ex. 50 · ``puissance_a_couvrir`` : ex. 100 · ``puissance_compresseurs`` : ex. 150 · ``puissance_deja_recuperee`` : ex. 0 · ``filiere`` : anciennes versions seulement
     - en vigueur depuis le 29/06/2015, sans fin connue
   * - ``AGRI-TH-105``
     - Récupérateur de chaleur sur tank à lait
     - ``CEE.AGRI_TH_105(…)``
     - ``production_laitiere`` : ex. 500000
     - en vigueur depuis le 29/06/2015, sans fin connue
   * - ``AGRI-TH-108``
     - Pompe à chaleur de type air/eau ou eau/eau
     - ``CEE.AGRI_TH_108(…)``
     - ``type_serre`` : ``'maraichere'``, ``'horticole'`` · ``surface`` : ex. 5000 · ``puissance_thermique_nominale`` : ex. 200 · jusqu'à 400 kW : ``efficacite_saisonniere`` (ex. 130, en %) et ``type_pac`` (``'basse'``, ``'moyenne'``, ``'haute'``) · au-delà : ``cop``
     - **nouveau barème le 29/10/2026** (voir :ref:`cee_agri_th_108_2026`), en vigueur du 20/03/2015 au 30/09/2031
   * - ``AGRI-TH-109``
     - Récupérateur de chaleur à condensation pour serres horticoles
     - ``CEE.AGRI_TH_109(…)``
     - ``type_serre`` : ``'maraichere'``, ``'horticole'`` · ``surface`` : ex. 5000
     - en vigueur, du 01/01/2015 au 30/06/2028
   * - ``AGRI-TH-110``
     - Chaudière à haute performance énergétique pour serres horticoles
     - ``CEE.AGRI_TH_110(…)``
     - ``type_serre`` : ``'maraichere'``, ``'horticole'`` · ``surface`` : ex. 5000 · ``puissance_thermique_nominale`` : ex. 500 (> 400)
     - en vigueur, du 01/01/2015 au 30/06/2028
   * - ``AGRI-TH-113``
     - Échangeur récupérateur de chaleur air/air dans un bâtiment d’élevage de volailles
     - ``CEE.AGRI_TH_113(…)``
     - ``surface`` : ex. 5000
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``AGRI-TH-116``
     - Récupération de chaleur fatale issue d’un procédé industriel pour le chauffage d’une serre ou d’un bâtiment d’élevage
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 31/07/2015 au 31/03/2020
   * - ``AGRI-TH-117``
     - Déshumidificateur thermodynamique pour serres
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2015 au 02/06/2026
   * - ``AGRI-TH-118``
     - Double tube de chauffage pour serres
     - ``CEE.AGRI_TH_118(…)``
     - ``surface`` : ex. 5000
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``AGRI-TH-119``
     - Système de déshumidification avec air extérieur
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 06/12/2018 au 02/06/2026
   * - ``AGRI-UT-101``
     - Moto-variateur synchrone à aimants permanents ou à reluctance
     - ``CEE.AGRI_UT_101(…)``
     - ``application`` : ``'pompage_irrigation'``, ``'ventilation_batiments_elevage'``, ``'ventilation_serre'``, ``'pompe_vide_traite'``, ``'chaufferie_serre'``, ``'autres'`` · ``puissance_nominale`` : ex. 150
     - en vigueur depuis le 20/03/2015, sans fin connue
   * - ``AGRI-UT-102``
     - Système de variation électronique de vitesse sur un moteur asynchrone
     - ``CEE.AGRI_UT_102(…)``
     - ``application`` : ``'pompe_irrigation'``, ``'ventilateur_batiments_elevage'``, ``'ventilation_serre'``, ``'pompe_vide_traite'``, ``'chauffage_serre'``, ``'autres'`` · ``puissance_nominale`` : ex. 150
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``AGRI-UT-103``
     - Système de régulation sur un groupe de production de froid permettant d’avoir une basse pression flottante
     - ``CEE.AGRI_UT_103(…)``
     - ``puissance_electrique_nominale`` : ex. 150
     - en vigueur depuis le 22/12/2015, sans fin connue
   * - ``AGRI-UT-104``
     - Système de régulation sur un groupe de production de froid permettant d’avoir une haute pression flottante
     - ``CEE.AGRI_UT_104(…)``
     - ``type_condensation`` : ``'atmosphere'``, ``'eau_seule'`` · ``puissance_electrique_nominale`` : ex. 150 · ``zone`` ou ``departement``
     - en vigueur depuis le 20/10/2016, sans fin connue

AGRI-EQ-102 : double écran thermique
------------------------------------

Double écran thermique sur 5 000 m² de serre maraîchère (AGRI-EQ-102) :

.. code-block:: python

   from CEE.CEE import calcul_CEE

   def mwh(kwh):
       return f"{kwh / 1000:,.1f} MWh cumac".replace(",", " ")

   print(mwh(calcul_CEE("AGRI-EQ-102", date_engagement="2026-09-28",
                        type_serre="maraichere", surface=5000)))

Sortie réelle :

.. code-block:: text

   1 450.0 MWh cumac

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 25 45 30

   * - Paramètre
     - Rôle
     - Valeurs
   * - ``type_serre``
     - type de serre
     - ``"maraichere"``, ``"horticole"``
   * - ``surface``
     - surface de serre équipée
     - m²

.. code-block:: python

   # variante : même équipement en serre horticole
   print(mwh(calcul_CEE("AGRI-EQ-102", date_engagement="2026-09-28",
                        type_serre="horticole", surface=5000)))

Sortie réelle :

.. code-block:: text

   1 200.0 MWh cumac

.. _cee_agri_th_108_2026:

AGRI-TH-108 : pompe à chaleur de serre depuis le 29 octobre 2026
----------------------------------------------------------------

Un arrêté du 26 octobre 2026 (JO du 28) remplace la fiche : les montants par m² sont
environ triplés, et les conditions sont plus strictes. La date d'engagement choisit le
barème (version 202612100007 ou plus récente ; avant, le calcul rend l'ancien montant).

.. code-block:: python

   serre = dict(type_serre="maraichere", surface=20000)
   une_pac = dict(puissance_thermique_nominale=500, cop=4.1)
   for jour in ("2026-10-28", "2026-10-29"):
       print(jour, ":", mwh(calcul_CEE("AGRI-TH-108", date_engagement=jour, **une_pac, **serre)))

   # deux PAC en parallèle : une liste, dans le même ordre pour chaque grandeur
   print("500 + 350 kW :", mwh(calcul_CEE("AGRI-TH-108", date_engagement="2026-10-29",
         puissance_thermique_nominale=[500, 350], cop=[4.1, None],
         efficacite_saisonniere=[None, 130], type_pac=[None, "moyenne"], **serre)))
   for pac in (dict(puissance_thermique_nominale=200, efficacite_saisonniere=145, type_pac="moyenne"),
               dict(puissance_thermique_nominale=350, efficacite_saisonniere=120, type_pac="basse")):
       try:
           calcul_CEE("AGRI-TH-108", date_engagement="2026-10-29", **pac, **serre)
       except ValueError as e:
           print("refusé :", e)

Sortie réelle :

.. code-block:: text

   2026-10-28 : 7 800.0 MWh cumac
   2026-10-29 : 28 000.0 MWh cumac
   500 + 350 kW : 44 200.0 MWh cumac
   refusé : AGRI-TH-108 : PAC de 200 kW ; chaque PAC doit faire au moins 300 kW (section 3).
   refusé : AGRI-TH-108 : ηs = 120.0 % inférieure au minimum de 126 % exigé par la fiche pour une PAC basse température.

* **PAC différentes** : le montant par m² le plus faible s'applique à toute la surface.
* **Surface retenue** : au plus 20 m² par kW en serre maraîchère, 18 en horticole. Ici, 500 kW
  ne valorisent que 10 000 des 20 000 m².
* **Conditions à vérifier vous-même** : PAC air/eau seulement (l'eau/eau n'est plus admise),
  aucune chaudière à combustible conservée sauf secours, serre isolée, ballon d'au moins
  150 m³ par hectare retenu, puissance électrique souscrite supérieure à la puissance
  thermique des PAC.
* **Performance** : le COP est mesuré à 35 °C en sortie. L'Etas est pris à 35 °C si le réseau
  de la serre part à 35 °C au plus (``type_pac="basse"``, minimum 126 %), à 55 °C sinon
  (minimum 111 %).
* **PAC en série** : ne comptez que la dernière, celle qui alimente le circuit de chauffage.

Pièges
------

.. code-block:: python

   ref = dict(date_engagement="2026-09-28")

   # 1. la puissance du matériel limite la surface valorisée
   for surface in (2950, 20000):
       print("AGRI-TH-110, 500 kW,", surface, "m² ->", mwh(calcul_CEE(
           "AGRI-TH-110", type_serre="maraichere", surface=surface, puissance_thermique_nominale=500, **ref)))
   # 2. cas refusés
   for fiche, p in (("AGRI-UT-101", dict(application="pompe_irrigation", puissance_nominale=15)),
                    ("AGRI-SE-101", dict(puissance_moteur_ch=78.5)),
                    ("AGRI-TH-110", dict(type_serre="horticole", surface=5000, puissance_thermique_nominale=400))):
       try:
           calcul_CEE(fiche, **p, **ref)
       except ValueError as e:
           print("refusé :", e)

Sortie réelle :

.. code-block:: text

   AGRI-TH-110, 500 kW, 2950 m² -> 56.0 MWh cumac
   AGRI-TH-110, 500 kW, 20000 m² -> 56.0 MWh cumac
   refusé : AGRI-UT-101 : application = 'pompe_irrigation' inconnu. Valeurs admises : 'pompage_irrigation', 'ventilation_batiments_elevage', 'ventilation_serre', 'pompe_vide_traite', 'chaufferie_serre', 'autres'.
   refusé : AGRI-SE-101 : puissance_moteur_ch = 78.5 hors des tranches de la fiche.
   refusé : AGRI-TH-110 : puissance thermique nominale 400.0 kW ; la fiche ne vise que les chaudières de plus de 400 kW.

1. **Surface plafonnée.** Pour AGRI-TH-110, 500 kW valorisent au plus 2 950 m² de serre
   maraîchère. Une surface plus grande ne change rien au volume.
2. **Deux vocabulaires.** AGRI-UT-101 attend ``"pompage_irrigation"``, AGRI-UT-102
   ``"pompe_irrigation"``. Le message d'erreur donne la liste.
3. **Puissance du tracteur** : la fiche AGRI-SE-101 est écrite en chevaux entiers.
   Arrondissez avant de saisir.

Contrôle sur les fiches officielles
-----------------------------------

Ce bloc recopie les montants de la section 5 des fiches officielles et les compare au
calcul. Il n'est utile que pour vérifier la bibliothèque, par exemple après une mise à
jour.

.. code-block:: python

   cas = []                         # (fiche, paramètres, kWh cumac de la fiche officielle)
   def ajoute(fiche, kwh, **p):
       cas.append((fiche, p, kwh))
   SERRES = ("maraichere", "horticole")

   # montants par m² de serre (maraîchère, horticole)
   for f, ms in {"AGRI-EQ-101": (83, 70), "AGRI-EQ-102": (290, 240), "AGRI-EQ-104": (48, 22), "AGRI-EQ-107": (170, 92),
                 "AGRI-EQ-111": (360, 240), "AGRI-EQ-112": (410, 290), "AGRI-TH-109": (9, 86)}.items():
       for s, m in zip(SERRES, ms):
           ajoute(f, m * 5000, type_serre=s, surface=5000)
   for paroi, ms in dict(double_paroi_etfe=(1060, 490), double_paroi_verre_etfe=(1060, 490), simple_paroi_verre=(1060, 490),
                         double_paroi_verre=(1930, 900)).items():
       for s, m in zip(SERRES, ms):
           ajoute("AGRI-EQ-109", m * 5000, type_paroi=paroi, type_serre=s, surface=5000)

   # montant unique
   for f, nom, m in (("AGRI-EQ-105", "nombre_vehicules", 18400), ("AGRI-EQ-108", "surface", 390), ("AGRI-TH-101", "surface", 96),
                     ("AGRI-TH-102", "surface", 130), ("AGRI-TH-103", "production_laitiere", .113),
                     ("AGRI-TH-105", "production_laitiere", .138), ("AGRI-TH-113", "surface", 250), ("AGRI-TH-118", "surface", 370),
                     ("AGRI-UT-103", "puissance_electrique_nominale", 830)):
       ajoute(f, m * 100, **{nom: 100})
   for t, m in dict(capteurs_thermiques=10, capteurs_thermiques_et_vitesse=12).items():
       ajoute("AGRI-EQ-106", m * 2000, type_regulation=t, volume_cereales=2000)
   for ch, m in ((50, 8000), (78, 8000), (79, 16800), (133, 16800), (134, 22400), (300, 22400)):
       ajoute("AGRI-SE-101", m, puissance_moteur_ch=ch)

   # moteurs et groupes froids, par kW
   for a, m in dict(pompage_irrigation=2100, ventilation_batiments_elevage=18300, ventilation_serre=14900, pompe_vide_traite=2100,
                    chaufferie_serre=6400, autres=4500).items():
       ajoute("AGRI-UT-101", m * 15, application=a, puissance_nominale=15)
   for a, m in dict(pompe_irrigation=1600, ventilateur_batiments_elevage=19600, ventilation_serre=11500, pompe_vide_traite=2800,
                    chauffage_serre=7700, autres=2300).items():
       ajoute("AGRI-UT-102", m * 15, application=a, puissance_nominale=15)
   for z, air, eau in (("H1", 10600, 6200), ("H2", 10600, 6200), ("H3", 9700, 5400)):
       ajoute("AGRI-UT-104", air * 50, type_condensation="atmosphere", puissance_electrique_nominale=50, zone=z)
       ajoute("AGRI-UT-104", eau * 50, type_condensation="eau_seule", puissance_electrique_nominale=50, zone=z)

   # récupération de chaleur : M = D x 9,9 x P récupérée, limitée à 2 x P compresseurs - P déjà récupérée
   for besoins, comp, systeme, couvrir, pc, deja, D, P in ((3000, 2000, 50, 100, 150, 0, 2000, 50), (1500, 2000, 50, 100, 150, 0, 1500, 50),
                                                           (3000, 2000, 120, 100, 150, 0, 2000, 100), (3000, 2000, 400, 500, 150, 80, 2000, 220)):
       ajoute("AGRI-TH-104", D * 9.9 * P, duree_besoins_ponderee=besoins, duree_fonctionnement_compresseurs=comp,
              puissance_systeme_recuperation=systeme, puissance_a_couvrir=couvrir, puissance_compresseurs=pc, puissance_deja_recuperee=deja)

   # pompes à chaleur et chaudières : surface limitée selon la puissance
   for s, par_kw, bas, haut, cop34, cop4 in (("maraichere", 15, 800, 970, 780, 1040), ("horticole", 31, 380, 460, 370, 490)):
       for S in (1000, 50000):
           for eta, t, m in ((111, "moyenne", bas), (125, "haute", bas), (126, "moyenne", haut), (126, "basse", haut)):
               ajoute("AGRI-TH-108", m * min(S, par_kw * 400), type_serre=s, surface=S, puissance_thermique_nominale=400,
                      efficacite_saisonniere=eta, type_pac=t)
           for cop, m in ((3.4, cop34), (3.99, cop34), (4, cop4)):
               ajoute("AGRI-TH-108", m * min(S, par_kw * 500), type_serre=s, surface=S, puissance_thermique_nominale=500, cop=cop)
   for s, par_kw, m in (("maraichere", 5.9, 19), ("horticole", 31, 150)):
       for S in (1000, 50000):
           ajoute("AGRI-TH-110", m * min(S, par_kw * 500), type_serre=s, surface=S, puissance_thermique_nominale=500)

   def controle(jour):
       ecarts = [c for c in cas if abs(calcul_CEE(c[0], date_engagement=jour, **c[1]) - c[2]) > 1e-6 * c[2]]
       print(jour, ":", len(cas), "montants,", len({c[0] for c in cas}), "fiches,", len(ecarts), "écart")

   controle("2026-09-28")

   # AGRI-TH-108 depuis le 29/10/2026 (arrêté du 26/10/2026)
   cas.clear()
   for s, par_kw, eta111, eta140, cop34, cop4 in (("maraichere", 20, 2600, 2900, 2700, 2800),
                                                  ("horticole", 18, 1200, 1400, 1300, 1300)):
       for S in (1000, 50000):
           for eta, m in ((111, eta111), (139.9, eta111), (140, eta140)):
               ajoute("AGRI-TH-108", m * min(S, par_kw * 400), type_serre=s, surface=S, puissance_thermique_nominale=400,
                      efficacite_saisonniere=eta, type_pac="moyenne")
           for cop, m in ((3.4, cop34), (3.99, cop34), (4, cop4)):
               ajoute("AGRI-TH-108", m * min(S, par_kw * 500), type_serre=s, surface=S, puissance_thermique_nominale=500, cop=cop)
   controle("2026-10-29")

Sortie réelle :

.. code-block:: text

   2026-09-28 : 93 montants, 25 fiches, 0 écart
   2026-10-29 : 24 montants, 1 fiches, 0 écart

.. admonition:: Validation : 117 montants des fiches officielles
   :class: validation

   **Source** : section 5 (« Montant de certificats en kWh cumac ») des 25 fiches
   d'opérations standardisées agricoles calculées ici, relues dans la version en vigueur au
   28/09/2026 : 23 copies publiées par l'ADEME (calculateur-cee.ademe.fr) et 2 annexes
   d'arrêtés publiées par l'INERIS (aida.ineris.fr) pour AGRI-EQ-108 et 112. Nouveau barème
   d'AGRI-TH-108 : fiche annexée à l'arrêté du 26/10/2026, copie ADEME.
   **Montage** : section « Contrôle sur les fiches officielles » (code exécuté),
   engagement au 28/09/2026, puis au 29/10/2026 pour AGRI-TH-108.

   .. list-table::
      :header-rows: 1
      :widths: 52 18 18 12

      * - Contrôle (kWh cumac)
        - Publié
        - Modèle
        - Écart
      * - AGRI-EQ-102 vA65.2, serre maraîchère, par m²
        - 290
        - 290
        - 0
      * - AGRI-UT-104, condensation par rapport à l'atmosphère, H1, par kW
        - 10 600
        - 10 600
        - 0
      * - Ensemble des 25 fiches au 28/09/2026
        - 93 montants
        - 93 identiques
        - 0
      * - AGRI-TH-108 depuis le 29/10/2026, COP ≥ 4, serre maraîchère, par m²
        - 2 800
        - 2 800
        - 0
      * - AGRI-TH-108 depuis le 29/10/2026, ensemble
        - 24 montants
        - 24 identiques
        - 0

   **Ce que disent les chiffres.** Tous les montants sont justes au 28/09/2026, et le nouveau
   barème d'AGRI-TH-108 l'est au 29/10/2026. Deux fiches sont supprimées à cette date
   (AGRI-EQ-105 et 106).

   **Conclusion.** Montants validés à ces deux dates. L'éligibilité, les bonifications et les
   anciennes versions ne sont pas contrôlées ici.
