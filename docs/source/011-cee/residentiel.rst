.. _cee_residentiel:

============
Résidentiel
============

Fiches BAR : isolation, chauffage, eau chaude, rénovation d'ampleur et
services dans les logements.

.. warning::

   **29 fiches ont été supprimées à l'automne 2026** : 27 le 29 octobre, BAR-TH-168 le
   4 novembre, BAR-TH-159 le 25 novembre. Pour un engagement postérieur, le calcul rend 0 avec
   une alerte (version 202612100005 ou plus récente). Liste et opérations encore admises :
   :ref:`cee_fiches_supprimees_2026`.

Tableau du secteur
------------------

**80 fiches** de ce secteur au catalogue (engagements possibles du 01/01/2015 au 28/09/2026 ; 56 ont un calcul codé), une ligne par fiche : nom, désignation, fonction Python, valeurs des paramètres et dates de validité.

La colonne **dates de validité** donne la période d'engagement : une opération n'ouvre droit à certificats que si elle est **engagée** entre ces deux jours. Les fiches **abrogées** restent au tableau (elles ont servi : un engagement antérieur à leur date de fin reste valable) et portent leur date de fin ; celles dont le calcul n'est pas codé sont marquées comme telles, avec « — » dans la colonne de la fonction. Règles détaillées : :doc:`date_validite`.

Les valeurs de l'avant-dernière colonne sont celles que **le code accepte** : ce sont les valeurs passées à ``calcul_CEE`` par les appels ci-dessous, exécutés à chaque construction de cette page (le banc compare la sortie publiée à la sortie réelle). Quand la docstring de la fiche ne cite aucune valeur, la cellule donne la **valeur testée** (``ex.``) et les bornes qu'elle énonce, plutôt qu'une liste inventée.

.. code-block:: python

   from CEE.CEE import calcul_CEE

   def mwh(kwh):
       return f"{kwh / 1000:,.1f} MWh cumac".replace(",", " ")

   print("BAR-EN-101 : " + mwh(calcul_CEE("BAR-EN-101", date_engagement="2026-09-28", surface=90, departement=69)))
   print("BAR-EN-102 : " + mwh(calcul_CEE("BAR-EN-102", date_engagement="2026-09-28", surface=90, departement=69)))
   print("BAR-EN-103 : " + mwh(calcul_CEE("BAR-EN-103", date_engagement="2026-09-28", surface=90, departement=69)))
   print("BAR-EN-104 : " + mwh(calcul_CEE("BAR-EN-104", date_engagement="2026-09-28", surface=2, departement=69)))
   print("BAR-EN-105 : " + mwh(calcul_CEE("BAR-EN-105", date_engagement="2026-09-28", surface=90, departement=69)))
   print("BAR-EN-106 : " + mwh(calcul_CEE("BAR-EN-106", date_engagement="2026-09-28", surface=90, type_logement='maison', etat_logement='existant')))
   print("BAR-EN-107 : " + mwh(calcul_CEE("BAR-EN-107", date_engagement="2026-09-28", surface=90, type_logement='maison', etat_logement='existant', resistance_thermique=4)))
   print("BAR-EN-108 : " + mwh(calcul_CEE("BAR-EN-108", date_engagement="2026-09-28", surface=90, departement=69, nombre_fermetures=2)))
   print("BAR-EN-109 : " + mwh(calcul_CEE("BAR-EN-109", date_engagement="2026-09-28", surface=90, type_logement='maison')))
   print("BAR-EN-110 : " + mwh(calcul_CEE("BAR-EN-110", date_engagement="2026-09-28", nombre_fenetres=8, departement=69)))
   print("BAR-EQ-115 : " + mwh(calcul_CEE("BAR-EQ-115", date_engagement="2026-09-28", type_logement='maison', surface_habitable=100, suivi_confort=False, departement=69, nombre_appartements=1)))
   print("BAR-SE-104 : " + mwh(calcul_CEE("BAR-SE-104", date_engagement="2026-09-28", nombre_appartements=40, departement=69)))
   print("BAR-SE-105 : " + mwh(calcul_CEE("BAR-SE-105", date_engagement="2026-09-28", duree_garantie=2, nombre_appartements=40, departement=69)))
   print("BAR-SE-106 : " + mwh(calcul_CEE("BAR-SE-106", date_engagement="2026-09-28", type_logement='appartement', usages=['chauffage_electrique', 'electricite_specifique'], departement=69)))
   print("BAR-SE-107 : " + mwh(calcul_CEE("BAR-SE-107", date_engagement="2026-09-28", nombre_logements=40, departement=69)))
   print("BAR-SE-108 : " + mwh(calcul_CEE("BAR-SE-108", date_engagement="2026-09-28", type_logement='appartement', departement=69)))
   print("BAR-TH-101 : " + mwh(calcul_CEE("BAR-TH-101", date_engagement="2026-09-28", zone='H1')))
   print("BAR-TH-102 : " + mwh(calcul_CEE("BAR-TH-102", date_engagement="2026-09-28", besoin_annuel=10000, taux_couverture=50, production_solaire_utile=5000)))
   print("BAR-TH-110 : " + mwh(calcul_CEE("BAR-TH-110", date_engagement="2026-09-28", nombre_radiateurs=10, type_logement='maison', departement=69)))
   print("BAR-TH-111 : " + mwh(calcul_CEE("BAR-TH-111", date_engagement="2026-09-28", surface_habitable=100, energie_chauffage='combustible', departement=69)))
   print("BAR-TH-112 : " + mwh(calcul_CEE("BAR-TH-112", date_engagement="2026-09-28", etas=130, departement=69)))
   print("BAR-TH-113 : " + mwh(calcul_CEE("BAR-TH-113", date_engagement="2026-09-28", zone='H1')))
   print("BAR-TH-116 : " + mwh(calcul_CEE("BAR-TH-116", date_engagement="2026-09-28", surface=100, type_logement='maison', departement=69)))
   print("BAR-TH-117 : " + mwh(calcul_CEE("BAR-TH-117", date_engagement="2026-09-28", nombre_robinets=10, type_logement='maison', departement=69)))
   print("BAR-TH-122 : " + mwh(calcul_CEE("BAR-TH-122", date_engagement="2026-09-28", nombre_appartements=40, puissance_chaudieres_equipees=200, puissance_chaufferie=300, avec_bar_th_150=False, departement=69)))
   print("BAR-TH-123 : " + mwh(calcul_CEE("BAR-TH-123", date_engagement="2026-09-28", nombre_appartements=40, departement=69)))
   print("BAR-TH-124 : " + mwh(calcul_CEE("BAR-TH-124", date_engagement="2026-09-28", surface=90, etat_logement='existant', territoire='reunion', departement=974)))
   print("BAR-TH-125 : " + mwh(calcul_CEE("BAR-TH-125", date_engagement="2026-09-28", type_installation='collectif', type_ventilation='autoreglable', nombre_logements=10, surface_habitable=700, departement=69)))
   print("BAR-TH-127 : " + mwh(calcul_CEE("BAR-TH-127", date_engagement="2026-09-28", type_installation='collectif', type_systeme='A', caisson='standard', nombre_logements=10, surface_habitable=700, departement=69)))
   print("BAR-TH-129 : " + mwh(calcul_CEE("BAR-TH-129", date_engagement="2026-09-28", type_logement='maison', scop=4.5, surface_chauffee=100, departement=69)))
   print("BAR-TH-130 : " + mwh(calcul_CEE("BAR-TH-130", date_engagement="2026-09-28", cef=15, sref=100, cep_max=50, mode_chauffage='electrique', mode_ecs='electrique')))
   print("BAR-TH-135 : " + mwh(calcul_CEE("BAR-TH-135", date_engagement="2026-09-28", besoin_annuel=10000, taux_couverture=60, type_appoint='individualise', etat_logement='existant', territoire='reunion', departement=974)))
   print("BAR-TH-137 : " + mwh(calcul_CEE("BAR-TH-137", date_engagement="2026-09-28", type_logement='appartement', nombre_appartements=40, surface_habitable=2800, departement=69)))
   print("BAR-TH-139 : " + mwh(calcul_CEE("BAR-TH-139", date_engagement="2026-09-28", puissance_nominale=5)))
   print("BAR-TH-141 : " + mwh(calcul_CEE("BAR-TH-141", date_engagement="2026-09-28", puissance_btu=9000, seer=7, classe='A++', nombre_climatiseurs=2)))
   print("BAR-TH-143 : " + mwh(calcul_CEE("BAR-TH-143", date_engagement="2026-09-28", zone='H1')))
   print("BAR-TH-148 : " + mwh(calcul_CEE("BAR-TH-148", date_engagement="2026-09-28", type_logement='maison')))
   print("BAR-TH-155 : " + mwh(calcul_CEE("BAR-TH-155", date_engagement="2026-09-28", nombre_appartements=40, type_systeme='A', extracteur='standard', departement=69)))
   print("BAR-TH-158 : " + mwh(calcul_CEE("BAR-TH-158", date_engagement="2026-09-28", nombre_emetteurs=10, type_logement='maison', departement=69)))
   print("BAR-TH-159 : " + mwh(calcul_CEE("BAR-TH-159", date_engagement="2026-09-28", type_logement='maison', etas=145, surface_chauffee=110, departement=69)))
   print("BAR-TH-161 : " + mwh(calcul_CEE("BAR-TH-161", date_engagement="2026-09-28", nombre_housses=50, diametre_nominal=32, temperature_fluide=100, departement=69, type_point='housse')))
   print("BAR-TH-162 : " + mwh(calcul_CEE("BAR-TH-162", date_engagement="2026-09-28")))
   print("BAR-TH-165 : " + mwh(calcul_CEE("BAR-TH-165", date_engagement="2026-09-28", chaleur_nette_utile=50000, puissance_nominale=20)))
   print("BAR-TH-168 : " + mwh(calcul_CEE("BAR-TH-168", date_engagement="2026-09-28", surface=4, usage='ecs', departement=69)))
   print("BAR-TH-169 : " + mwh(calcul_CEE("BAR-TH-169", date_engagement="2026-09-28", nombre_appartements=40, pacs=[(4.0, 0.6)], departement=69)))
   print("BAR-TH-170 : " + mwh(calcul_CEE("BAR-TH-170", date_engagement="2026-09-28", puissance_electrique=1000)))
   print("BAR-TH-171 : " + mwh(calcul_CEE("BAR-TH-171", date_engagement="2026-09-28", type_logement='maison', etas=145, surface_chauffee=110, zone='H2')))
   print("BAR-TH-172 : " + mwh(calcul_CEE("BAR-TH-172", date_engagement="2026-09-28", etas=145, surface_chauffee=110, departement=69, usage='chauffage')))
   print("BAR-TH-173 : " + mwh(calcul_CEE("BAR-TH-173", date_engagement="2026-09-28", nombre_emetteurs=8, type_logement='maison', departement=69)))
   print("BAR-TH-174 : " + mwh(calcul_CEE("BAR-TH-174", date_engagement="2026-09-28", sauts_classe=3, surface_habitable=100)))
   print("BAR-TH-175 : " + mwh(calcul_CEE("BAR-TH-175", date_engagement="2026-09-28", sauts_classe=3, surface_habitable=100)))
   print("BAR-TH-176 : " + mwh(calcul_CEE("BAR-TH-176", date_engagement="2026-09-28", type_logement='maison', volume_chauffe_eau=200, departement=69)))
   print("BAR-TH-177 : " + mwh(calcul_CEE("BAR-TH-177", date_engagement="2026-09-28", surface_habitable=100)))
   print("BAR-TH-178 : " + mwh(calcul_CEE("BAR-TH-178", date_engagement="2026-09-28", nombre_appartements=40, pacs=[{'puissance': 100, 'etas': 130}], puissance_chaufferie=300, usage='chauffage', departement=69)))
   print("BAR-TH-179 : " + mwh(calcul_CEE("BAR-TH-179", date_engagement="2026-09-28", nombre_appartements=40, pacs=[{'puissance': 100, 'etas': 130}], puissance_chaufferie=300, usage='chauffage', departement=69)))
   print("BAR-TH-180 : " + mwh(calcul_CEE("BAR-TH-180", date_engagement="2026-09-28", nombre_appartements=40, pacs=[{'puissance': 100, 'etas': 130}], puissance_chaufferie=300, usage='chauffage', departement=69)))

Sorties de référence du secteur
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Sortie réelle :

.. code-block:: text

   BAR-EN-101 : 153.0 MWh cumac
   BAR-EN-102 : 144.0 MWh cumac
   BAR-EN-103 : 99.0 MWh cumac
   BAR-EN-104 : 7.6 MWh cumac
   BAR-EN-105 : 108.0 MWh cumac
   BAR-EN-106 : 28.8 MWh cumac
   BAR-EN-107 : 21.6 MWh cumac
   BAR-EN-108 : 45.9 MWh cumac
   BAR-EN-109 : 36.0 MWh cumac
   BAR-EN-110 : 56.8 MWh cumac
   BAR-EQ-115 : 4.2 MWh cumac
   BAR-SE-104 : 392.0 MWh cumac
   BAR-SE-105 : 96.0 MWh cumac
   BAR-SE-106 : 0.2 MWh cumac
   BAR-SE-107 : 520.0 MWh cumac
   BAR-SE-108 : 12.2 MWh cumac
   BAR-TH-101 : 18.5 MWh cumac
   BAR-TH-102 : 98.0 MWh cumac
   BAR-TH-110 : 17.0 MWh cumac
   BAR-TH-111 : 3.3 MWh cumac
   BAR-TH-112 : 35.3 MWh cumac
   BAR-TH-113 : 41.3 MWh cumac
   BAR-TH-116 : 30.0 MWh cumac
   BAR-TH-117 : 17.0 MWh cumac
   BAR-TH-122 : 652.0 MWh cumac
   BAR-TH-123 : 256.0 MWh cumac
   BAR-TH-124 : 387.0 MWh cumac
   BAR-TH-125 : 230.0 MWh cumac
   BAR-TH-127 : 198.4 MWh cumac
   BAR-TH-129 : 80.2 MWh cumac
   BAR-TH-130 : 12.1 MWh cumac
   BAR-TH-135 : 88.8 MWh cumac
   BAR-TH-137 : 1 908.0 MWh cumac
   BAR-TH-139 : 73.0 MWh cumac
   BAR-TH-141 : 8.0 MWh cumac
   BAR-TH-143 : 134.8 MWh cumac
   BAR-TH-148 : 14.7 MWh cumac
   BAR-TH-155 : 658.4 MWh cumac
   BAR-TH-158 : 18.0 MWh cumac
   BAR-TH-159 : 128.9 MWh cumac
   BAR-TH-161 : 585.0 MWh cumac
   BAR-TH-162 : 20.9 MWh cumac
   BAR-TH-165 : 240.0 MWh cumac
   BAR-TH-168 : 24.0 MWh cumac
   BAR-TH-169 : 1 284.0 MWh cumac
   BAR-TH-170 : 82 300.0 MWh cumac
   BAR-TH-171 : 109.2 MWh cumac
   BAR-TH-172 : 121.7 MWh cumac
   BAR-TH-173 : 25.6 MWh cumac
   BAR-TH-174 : 447.9 MWh cumac
   BAR-TH-175 : 447.9 MWh cumac
   BAR-TH-176 : 9.4 MWh cumac
   BAR-TH-177 : 210.0 MWh cumac
   BAR-TH-178 : 1 533.3 MWh cumac
   BAR-TH-179 : 1 426.7 MWh cumac
   BAR-TH-180 : 1 426.7 MWh cumac

.. figure:: ../images/011_cee_residentiel_fiches.svg
   :alt: MWh cumac des 56 fiches CEE du secteur résidentiel, colorées par famille, du plus petit au plus grand

   Les 56 montants ci-dessus en barres (échelle log), colorés par famille :
   ``BAR-EN`` (enveloppe, bleu), ``BAR-EQ`` (équipements, vert), ``BAR-SE``
   (systèmes énergétiques, orange), ``BAR-TH`` (thermique, rouge). Le plus gros
   montant (``BAR-TH-170``, 82 300 MWh cumac) est dû à un cas de référence à
   grande échelle ; le plus petit (``BAR-SE-106``, 0,2 MWh cumac) en est
   **plus de 400 000 fois** moins. Les montants dépendent des paramètres saisis
   par la page pour chaque fiche (valeurs de référence).

.. list-table::
   :header-rows: 1
   :widths: 12 22 16 37 13

   * - Nom de la fiche
     - Désignation
     - Fonction Python
     - Valeurs possibles des paramètres
     - Dates de validité
   * - ``BAR-EN-101``
     - Isolation de combles ou de toitures
     - ``CEE.BAR_EN_101(…)``
     - ``surface`` : ex. 90 · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur, du 01/01/2015 au 30/04/2027
   * - ``BAR-EN-102``
     - Isolation des murs
     - ``CEE.BAR_EN_102(…)``
     - ``surface`` : ex. 90 · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur, du 01/01/2015 au 30/04/2027
   * - ``BAR-EN-103``
     - Isolation d’un plancher
     - ``CEE.BAR_EN_103(…)``
     - ``surface`` : ex. 90 · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur, du 01/01/2015 au 30/04/2027
   * - ``BAR-EN-104``
     - Fenêtre ou porte-fenêtre complète avec vitrage isolant
     - ``CEE.BAR_EN_104(…)``
     - ``surface`` : ex. 2 · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur, du 01/01/2015 au 30/06/2028
   * - ``BAR-EN-105``
     - Isolation des toitures terrasses
     - ``CEE.BAR_EN_105(…)``
     - ``surface`` : ex. 90 · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur, du 01/01/2015 au 30/04/2027
   * - ``BAR-EN-106``
     - Isolation de combles ou de toitures (France d’outre-mer)
     - ``CEE.BAR_EN_106(…)``
     - ``surface`` : ex. 90 · ``type_logement`` : ``'maison'`` · ``etat_logement`` : ``'existant'``
     - en vigueur, du 20/03/2015 au 30/04/2027
   * - ``BAR-EN-107``
     - Isolation des murs (France d’outre-mer)
     - ``CEE.BAR_EN_107(…)``
     - ``surface`` : ex. 90 · ``type_logement`` : ``'maison'`` · ``etat_logement`` : ``'existant'`` · ``resistance_thermique`` : ex. 4
     - en vigueur, du 20/03/2015 au 30/04/2027
   * - ``BAR-EN-108``
     - Fermeture isolante
     - ``CEE.BAR_EN_108(…)``
     - ``surface`` : ex. 90 · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69 · ``nombre_fermetures`` : ex. 2
     - en vigueur, du 01/01/2015 au 30/06/2028
   * - ``BAR-EN-109``
     - Réduction des apports solaires par la toiture (France d'outre-mer)
     - ``CEE.BAR_EN_109(…)``
     - ``surface`` : ex. 90 · ``type_logement`` : ``'maison'``
     - en vigueur depuis le 14/12/2016, sans fin connue
   * - ``BAR-EN-110``
     - Fenêtre ou porte-fenêtre complète avec vitrage pariétodynamique
     - ``CEE.BAR_EN_110(…)``
     - ``nombre_fenetres`` : ex. 8 · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - **supprimée le 29/10/2026**, ouverte depuis le 24/07/2020
   * - ``BAR-EQ-101``
     - Lampe fluo-compacte de classe A
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2015 au 30/09/2017
   * - ``BAR-EQ-102``
     - Lave-linge ménager de classe A++ ou A+++
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 20/03/2015 au 31/08/2022
   * - ``BAR-EQ-103``
     - Appareil de réfrigération ménager de classe A++ ou A+++
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 20/03/2015 au 31/08/2022
   * - ``BAR-EQ-110``
     - Luminaire à modules LED avec dispositif de contrôle pour les parties communes
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 20/03/2015 au 24/02/2026
   * - ``BAR-EQ-111``
     - Lampe à LED de classe A+ (< 01/10/2017) Lampe de classe A++ (> 01/10/2017)
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2015 au 31/03/2022
   * - ``BAR-EQ-112``
     - Systèmes hydroéconomes (France métropolitaine)
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2015 au 30/04/2016
   * - ``BAR-EQ-113``
     - Dispositif d’affichage et d’interprétation des consommations pour un logement chauffé à l’électricité
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 31/07/2015 au 31/12/2018
   * - ``BAR-EQ-114``
     - Dispositif d’affichage et d’interprétation des consommations d’énergie pour un logement chauffé au combustible
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 31/07/2015 au 31/12/2018
   * - ``BAR-EQ-115``
     - Dispositif d’affichage et d’interprétation des consommations d’énergie
     - ``CEE.BAR_EQ_115(…)``
     - ``type_logement`` : ``'maison'`` · ``surface_habitable`` : ex. 100 · ``suivi_confort`` : ex. False · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69 · ``nombre_appartements`` : ex. 1
     - en vigueur depuis le 01/01/2019, sans fin connue
   * - ``BAR-SE-104``
     - Réglage des organes d’équilibrage d’une installation de chauffage à eau chaude
     - ``CEE.BAR_SE_104(…)``
     - ``nombre_appartements`` : ex. 40 · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur depuis le 22/12/2015, sans fin connue
   * - ``BAR-SE-105``
     - Contrat de Performance Energétique Services (CPE Services)
     - ``CEE.BAR_SE_105(…)``
     - ``duree_garantie`` : ex. 2 · ``nombre_appartements`` : ex. 40 · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - **supprimée le 29/10/2026**, ouverte depuis le 06/12/2018
   * - ``BAR-SE-106``
     - Service de suivi des consommations d’énergie
     - ``CEE.BAR_SE_106(…)``
     - ``type_logement`` : ``'appartement'`` · ``usages`` : ex. ['chauffage_electrique' · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur depuis le 10/01/2020, sans fin connue
   * - ``BAR-SE-107``
     - Abaissement de la température de retour vers un réseau de chaleur
     - ``CEE.BAR_SE_107(…)``
     - ``nombre_logements`` : ex. 40 · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur depuis le 31/12/2020, sans fin connue
   * - ``BAR-SE-108``
     - Désembouage d’un réseau hydraulique individuel de chauffage en France métropolitaine
     - ``CEE.BAR_SE_108(…)``
     - ``type_logement`` : ``'appartement'`` · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur, du 14/10/2022 au 31/07/2030
   * - ``BAR-SE-109``
     - Désembouage d’un réseau hydraulique de chauffage collectif en France métropolitaine
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/10/2023 au 08/02/2026
   * - ``BAR-TH-101``
     - Chauffe-eau solaire individuel (France métropolitaine)
     - ``CEE.BAR_TH_101(…)``
     - ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3``
     - en vigueur, du 31/07/2015 au 31/12/2030
   * - ``BAR-TH-102``
     - Chauffe-eau solaire collectif (France métropolitaine)
     - ``CEE.BAR_TH_102(…)``
     - ``besoin_annuel`` : ex. 10000 · ``taux_couverture`` : ex. 50 · ``production_solaire_utile`` : ex. 5000
     - en vigueur depuis le 31/07/2015, sans fin connue
   * - ``BAR-TH-104``
     - Pompe à chaleur de type air/eau ou eau/eau
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2015 au 31/12/2023
   * - ``BAR-TH-106``
     - Chaudière individuelle à haute performance énergétique
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2015 au 31/12/2023
   * - ``BAR-TH-107``
     - Chaudière collective haute performance énergétique
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2015 au 31/12/2024
   * - ``BAR-TH-107-SE``
     - Chaudière collective haute performance énergétique avec contrat assurant la conduite de l’installation
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2015 au 31/12/2024
   * - ``BAR-TH-110``
     - Radiateur basse température pour un chauffage central
     - ``CEE.BAR_TH_110(…)``
     - ``nombre_radiateurs`` : ex. 10 · ``type_logement`` : ``'maison'`` · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur depuis le 29/06/2015, sans fin connue
   * - ``BAR-TH-111``
     - Régulation par sonde de température extérieure
     - ``CEE.BAR_TH_111(…)``
     - ``surface_habitable`` : ex. 100 · ``energie_chauffage`` : ``'combustible'`` · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur depuis le 31/07/2015, sans fin connue
   * - ``BAR-TH-112``
     - Appareil indépendant de chauffage au bois
     - ``CEE.BAR_TH_112(…)``
     - ``etas`` : ex. 130 · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur, du 01/01/2015 au 30/09/2027
   * - ``BAR-TH-113``
     - Chaudière biomasse individuelle
     - ``CEE.BAR_TH_113(…)``
     - ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3``
     - en vigueur, du 01/01/2015 au 31/12/2030
   * - ``BAR-TH-115``
     - Isolation d’un réseau hydraulique de chauffage
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 29/06/2015 au 31/03/2018
   * - ``BAR-TH-116``
     - Plancher chauffant hydraulique à basse température
     - ``CEE.BAR_TH_116(…)``
     - ``surface`` : ex. 100 · ``type_logement`` : ``'maison'`` · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur depuis le 31/07/2015, sans fin connue
   * - ``BAR-TH-117``
     - Robinet thermostatique
     - ``CEE.BAR_TH_117(…)``
     - ``nombre_robinets`` : ex. 10 · ``type_logement`` : ``'maison'`` · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``BAR-TH-118``
     - Système de régulation par programmation d’intermittence
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2015 au 31/12/2023
   * - ``BAR-TH-121``
     - Système de comptage individuel d’énergie de chauffage
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 29/06/2015 au 30/09/2020
   * - ``BAR-TH-122``
     - Récupérateur de chaleur à condensation
     - ``CEE.BAR_TH_122(…)``
     - ``nombre_appartements`` : ex. 40 · ``puissance_chaudieres_equipees`` : ex. 200 · ``puissance_chaufferie`` : ex. 300 · ``avec_bar_th_150`` : ``True`` ou ``False`` · ``puissance_pac`` : kW, si ``avec_bar_th_150=True`` · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - **supprimée le 29/10/2026**, ouverte depuis le 20/03/2015
   * - ``BAR-TH-123``
     - Optimiseur de relance en chauffage collectif
     - ``CEE.BAR_TH_123(…)``
     - ``nombre_appartements`` : ex. 40 · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur, du 31/07/2015 au 30/06/2028
   * - ``BAR-TH-124``
     - Chauffe-eau solaire individuel (France d'outre mer)
     - ``CEE.BAR_TH_124(…)``
     - ``surface`` : ex. 90 · ``etat_logement`` : ``'existant'`` · ``territoire`` : ``'reunion'`` · ``departement`` : ex. 974
     - en vigueur, du 01/01/2015 au 31/12/2030
   * - ``BAR-TH-125``
     - Système de ventilation double flux autoréglable ou modulé à haute performance (France métropolitaine)
     - ``CEE.BAR_TH_125(…)``
     - ``type_installation`` : ``'collectif'`` · ``type_ventilation`` : ``'autoreglable'`` · ``nombre_logements`` : ex. 10 · ``surface_habitable`` : ex. 700 · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur, du 29/06/2015 au 30/06/2028
   * - ``BAR-TH-127``
     - Ventilation mécanique simple flux hygroréglable (France métropolitaine)
     - ``CEE.BAR_TH_127(…)``
     - ``type_installation`` : ``'collectif'`` · ``type_systeme`` : ``'A'`` · ``caisson`` : ``'standard'`` · ``nombre_logements`` : ex. 10 · ``surface_habitable`` : ex. 700 · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur, du 29/06/2015 au 30/06/2028
   * - ``BAR-TH-129``
     - Pompe à chaleur de type air/air
     - ``CEE.BAR_TH_129(…)``
     - ``type_logement`` : ``'maison'`` · ``scop`` : ex. 4.5 · ``surface_chauffee`` : ex. 100 · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``BAR-TH-130``
     - Surperformance énergétique pour un bâtiment neuf (France métropolitaine)
     - ``CEE.BAR_TH_130(…)``
     - ``cef`` : ex. 15 · ``sref`` : ex. 100 · ``cep_max`` : ex. 50 · ``mode_chauffage`` : ``'electrique'`` · ``mode_ecs`` : ``'electrique'`` · ``cef_max`` : remplace le calcul depuis ``cep_max``
     - en vigueur, du 26/07/2017 au 31/12/2027
   * - ``BAR-TH-131``
     - Isolation d’un réseau hydraulique d’eau chaude sanitaire
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 29/06/2015 au 31/03/2018
   * - ``BAR-TH-135``
     - Chauffe-eau solaire collectif (France d'outre mer)
     - ``CEE.BAR_TH_135(…)``
     - ``besoin_annuel`` : ex. 10000 · ``taux_couverture`` : ex. 60 · ``type_appoint`` : ``'individualise'`` · ``etat_logement`` : ``'existant'`` · ``territoire`` : ``'reunion'`` · ``departement`` : ex. 974
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``BAR-TH-137``
     - Raccordement d'un bâtiment résidentiel à un réseau de chaleur
     - ``CEE.BAR_TH_137(…)``
     - ``type_logement`` : ``'appartement'`` · ``nombre_appartements`` : ex. 40 · ``surface_habitable`` : ex. 2800 · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur, du 31/07/2015 au 31/12/2030
   * - ``BAR-TH-139``
     - Système de variation électronique de vitesse sur une pompe
     - ``CEE.BAR_TH_139(…)``
     - ``puissance_nominale`` : ex. 5
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``BAR-TH-141``
     - Climatiseur performant (France d'outre-mer)
     - ``CEE.BAR_TH_141(…)``
     - ``puissance_frigorifique`` : 2.05 ou 2.64 · ``puissance_btu`` : 7000 ou 9000, à la place des kW · ``seer`` : ex. 7 · ``classe`` : ``'A'``, ``'A+'``, ``'A++'``, ``'A+++'`` · ``nombre_climatiseurs`` : ex. 2
     - en vigueur, du 20/03/2015 au 31/07/2030
   * - ``BAR-TH-143``
     - Système solaire combiné (France métropolitaine)
     - ``CEE.BAR_TH_143(…)``
     - ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3``
     - en vigueur, du 02/03/2017 au 31/12/2030
   * - ``BAR-TH-145``
     - Rénovation globale d’un bâtiment résidentiel (France métropolitaine)
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 22/12/2015 au 31/10/2024
   * - ``BAR-TH-148``
     - Chauffe-eau thermodynamique à accumulation
     - ``CEE.BAR_TH_148(…)``
     - ``type_logement`` : ``'maison'`` · ``engagement_avant_26_09_2017`` : anciennes versions seulement
     - en vigueur, du 01/01/2015 au 31/12/2030
   * - ``BAR-TH-150``
     - Pompe à chaleur collective à absorption de type air/eau ou eau/eau
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2015 au 31/08/2025
   * - ``BAR-TH-155``
     - Ventilation hybride hygroréglable (France métropolitaine)
     - ``CEE.BAR_TH_155(…)``
     - ``nombre_appartements`` : ex. 40 · ``type_systeme`` : ``'A'`` · ``extracteur`` : ``'standard'`` · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur, du 29/06/2015 au 31/03/2027
   * - ``BAR-TH-158``
     - Émetteur électrique à régulation électronique à fonctions avancées
     - ``CEE.BAR_TH_158(…)``
     - ``nombre_emetteurs`` : ex. 10 · ``type_logement`` : ``'maison'`` · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur, du 20/03/2015 au 01/11/2030
   * - ``BAR-TH-159``
     - Pompe à chaleur hybride individuelle
     - ``CEE.BAR_TH_159(…)``
     - ``type_logement`` : ``'maison'`` · ``etas`` : ex. 145 · ``surface_chauffee`` : ex. 110 · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - **supprimée le 25/11/2026**, ouverte depuis le 26/07/2017
   * - ``BAR-TH-160``
     - Isolation d’un réseau hydraulique de chauffage ou d’eau chaude sanitaire
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/04/2018 au 31/07/2025
   * - ``BAR-TH-161``
     - Isolation de points singuliers d’un réseau
     - ``CEE.BAR_TH_161(…)``
     - ``nombre_housses`` : ex. 50 · ``diametre_nominal`` : ex. 32 · ``temperature_fluide`` : ex. 100 · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69 · ``type_point`` : ``'housse'``
     - en vigueur, du 06/12/2018 au 31/07/2030
   * - ``BAR-TH-162``
     - Système énergétique comportant des capteurs solaires photovoltaïques et thermiques à circulation d’eau (France métropolitaine)
     - ``CEE.BAR_TH_162(…)``
     - 
     - en vigueur depuis le 06/12/2018, sans fin connue
   * - ``BAR-TH-163``
     - Conduit d’évacuation des produits de combustion
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 24/05/2019 au 31/12/2024
   * - ``BAR-TH-164``
     - Rénovation globale d'une maison individuelle (France métropolitaine)
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 31/07/2019 au 31/12/2023
   * - ``BAR-TH-165``
     - Chaudière biomasse collective
     - ``CEE.BAR_TH_165(…)``
     - ``chaleur_nette_utile`` : ex. 50000 · ``puissance_nominale`` : ex. 20
     - en vigueur depuis le 04/05/2020, sans fin connue
   * - ``BAR-TH-166``
     - Pompe à chaleur collective de type air/eau ou eau/eau
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 31/07/2021 au 31/12/2025
   * - ``BAR-TH-167``
     - Chauffe-bain individuel à haut rendement ou à condensation (France métropolitaine)
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 31/07/2021 au 31/08/2025
   * - ``BAR-TH-168``
     - Dispositif solaire thermique (France métropolitaine)
     - ``CEE.BAR_TH_168(…)``
     - ``surface`` : ex. 4 · ``usage`` : ``'ecs'`` · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - **supprimée le 04/11/2026**, ouverte depuis le 29/12/2021
   * - ``BAR-TH-169``
     - Pompe à chaleur collective de type air/eau ou eau/eau pour l’eau chaude sanitaire
     - ``CEE.BAR_TH_169(…)``
     - ``nombre_appartements`` : ex. 40 · ``pacs`` : ex. [(4.0 · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur, du 05/08/2022 au 31/03/2030
   * - ``BAR-TH-170``
     - Récupération de chaleur fatale issue de serveurs informatiques pour l’eau chaude sanitaire collective
     - ``CEE.BAR_TH_170(…)``
     - ``puissance_electrique`` : ex. 1000
     - en vigueur, du 01/10/2023 au 30/06/2028
   * - ``BAR-TH-171``
     - Pompe à chaleur de type air/eau
     - ``CEE.BAR_TH_171(…)``
     - ``type_logement`` : ``'maison'`` · ``etas`` : ex. 145 · ``surface_chauffee`` : ex. 110 · ``zone`` : ``'H2'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``usage`` : valeur testée non publiée
     - en vigueur, du 01/01/2024 au 31/12/2030
   * - ``BAR-TH-172``
     - Pompe à chaleur de type eau/eau ou eau glycolée/eau
     - ``CEE.BAR_TH_172(…)``
     - ``etas`` : ex. 145 · ``surface_chauffee`` : ex. 110 · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69 · ``usage`` : ``'chauffage'``
     - en vigueur, du 01/01/2024 au 31/12/2030
   * - ``BAR-TH-173``
     - Système de régulation par programmation horaire pièce par pièce
     - ``CEE.BAR_TH_173(…)``
     - ``nombre_emetteurs`` : ex. 8 · ``type_logement`` : ``'maison'`` · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69 · ``classe_regulation`` (``'A'``, ``'B'``) et ``surface_chauffee`` : anciennes versions seulement
     - en vigueur, du 30/11/2023 au 31/12/2026
   * - ``BAR-TH-174``
     - Rénovation d’ampleur d’une maison individuelle (France métropolitaine)
     - ``CEE.BAR_TH_174(…)``
     - ``sauts_classe`` : ex. 3 · ``surface_habitable`` : ex. 100 · ``sauts_classe_etape1`` : seconde étape seulement
     - en vigueur, du 01/01/2024 au 31/12/2030
   * - ``BAR-TH-175``
     - Rénovation d’ampleur d’un appartement (France métropolitaine)
     - ``CEE.BAR_TH_175(…)``
     - ``sauts_classe`` : ex. 3 · ``surface_habitable`` : ex. 100 · ``sauts_classe_etape1`` : seconde étape seulement
     - en vigueur, du 01/01/2024 au 31/12/2030
   * - ``BAR-TH-176``
     - Système de régulation de la consommation d’un chauffe-eau électrique à effet Joule
     - ``CEE.BAR_TH_176(…)``
     - ``type_logement`` : ``'maison'`` · ``volume_chauffe_eau`` : ex. 200 · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur, du 29/12/2023 au 31/12/2028
   * - ``BAR-TH-177``
     - Rénovation globale d’un bâtiment résidentiel collectif (France métropolitaine)
     - ``CEE.BAR_TH_177(…)``
     - ``surface_habitable`` : ex. 100
     - en vigueur, du 01/11/2024 au 31/12/2030
   * - ``BAR-TH-178``
     - Système géothermique
     - ``CEE.BAR_TH_178(…)``
     - ``nombre_appartements`` : ex. 40 · ``pacs`` : ex. [{'puissance': 100 (<= 400 ; > 400) · ``puissance_chaufferie`` : ex. 300 (< 40) · ``usage`` : ``'chauffage'`` · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur, du 01/01/2026 au 31/12/2030
   * - ``BAR-TH-179``
     - Pompe à chaleur collective de type air/eau
     - ``CEE.BAR_TH_179(…)``
     - ``nombre_appartements`` : ex. 40 · ``pacs`` : ex. [{'puissance': 100 (<= 400) · ``puissance_chaufferie`` : ex. 300 · ``usage`` : ``'chauffage'`` · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur, du 01/01/2026 au 31/12/2030
   * - ``BAR-TH-180``
     - Pompe à chaleur collective de type eau/eau ou eau glycolée/eau
     - ``CEE.BAR_TH_180(…)``
     - ``nombre_appartements`` : ex. 40 · ``pacs`` : ex. [{'puissance': 100 · ``puissance_chaufferie`` : ex. 300 · ``usage`` : ``'chauffage'`` · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur, du 01/01/2026 au 31/12/2030

BAR-EN-101 : isolation de combles
---------------------------------

Isolation de 90 m² de combles à Lyon (BAR-EN-101) :

.. code-block:: python

   from CEE.CEE import calcul_CEE

   def mwh(kwh):
       return f"{kwh / 1000:,.1f} MWh cumac".replace(",", " ")

   print(mwh(calcul_CEE("BAR-EN-101", date_engagement="2026-09-28",
                        surface=90, departement=69)))

Sortie réelle :

.. code-block:: text

   153.0 MWh cumac

Pompe à chaleur air/eau
-----------------------

Maison de 110 m², Etas de 145 %, en zone H2 (BAR-TH-171) :

.. code-block:: python

   print(mwh(calcul_CEE("BAR-TH-171", date_engagement="2026-09-28",
                        type_logement="maison", etas=145,
                        surface_chauffee=110, zone="H2")))

Sortie réelle :

.. code-block:: text

   109.2 MWh cumac

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 25 45 30

   * - Paramètre
     - Rôle
     - Valeurs
   * - ``type_logement``
     - maison ou appartement
     - ``"maison"``, ``"appartement"``
   * - ``etas``
     - efficacité énergétique saisonnière
     - %, ≥ 111
   * - ``surface_chauffee``
     - surface chauffée par la PAC
     - m²
   * - ``zone`` / ``departement``
     - zone climatique
     - ``"H1"``…``"H3"`` ou numéro

.. code-block:: python

   # variante : appartement de 45 m² à Marseille
   print(mwh(calcul_CEE("BAR-TH-171", date_engagement="2026-09-28",
                        type_logement="appartement", etas=130,
                        surface_chauffee=45, departement=13)))

Sortie réelle :

.. code-block:: text

   23.9 MWh cumac

Les fiches d'isolation BAR-EN-101 à 107 sont abrogées au 01/05/2027 : une opération engagée à partir de cette date rend 0.

Pièges
------

.. code-block:: python

   ref = dict(date_engagement="2026-09-28")

   # 1. le facteur de surface change par paliers
   for S in (89, 90):
       print("BAR-TH-171,", S, "m² ->", mwh(calcul_CEE("BAR-TH-171", type_logement="maison", etas=145,
                                                       surface_chauffee=S, zone="H2", **ref)))
   # 2. un oui/non se saisit True ou False, jamais en texte
   ref122 = dict(nombre_appartements=40, puissance_chaudieres_equipees=200, puissance_chaufferie=300,
                 puissance_pac=100, zone="H1")
   for choix in (False, True):
       print("BAR-TH-122, avec_bar_th_150 =", choix, "->", mwh(calcul_CEE(
           "BAR-TH-122", avec_bar_th_150=choix, **ref122, **ref)))
   # 3. cas refusés
   for fiche, p in (("BAR-TH-122", dict(avec_bar_th_150="non", **ref122)),
                    ("BAR-TH-102", dict(besoin_annuel=10000, taux_couverture=0.5)),
                    ("BAR-TH-171", dict(type_logement="maison", etas=1.45, surface_chauffee=110, zone="H2")),
                    ("BAR-TH-173", dict(nombre_emetteurs=10, type_logement="maison", zone="H1")),
                    ("BAR-TH-141", dict(puissance_frigorifique=3.5, seer=7)),
                    ("BAR-TH-141", dict(puissance_btu=9000, puissance_frigorifique=2.05, seer=7))):
       try:
           calcul_CEE(fiche, **p, **ref)
       except ValueError as e:
           print("refusé :", e)

Sortie réelle :

.. code-block:: text

   BAR-TH-171, 89 m² -> 76.4 MWh cumac
   BAR-TH-171, 90 m² -> 109.2 MWh cumac
   BAR-TH-122, avec_bar_th_150 = False -> 652.0 MWh cumac
   BAR-TH-122, avec_bar_th_150 = True -> 434.7 MWh cumac
   refusé : BAR-TH-122 : avec_bar_th_150 = 'non' doit valoir True ou False.
   refusé : BAR-TH-102 : taux_couverture = 0.5 est attendu en % (50 pour 50 %), pas en fraction.
   refusé : BAR-TH-171 : etas = 1.45 semble exprimé en fraction ; la fiche l'exprime en % (ex. 126 pour 126 %).
   refusé : BAR-TH-173 : nombre_emetteurs = 10 ; la fiche exige 2 <= N < 10.
   refusé : BAR-TH-141 : puissance_frigorifique = 3.5 inconnu. Valeurs admises : 2.05, 2.64.
   refusé : BAR-TH-141 : puissance_frigorifique = 2.05 kW incohérente avec puissance_btu = 9000 BTU/h (2.64 kW).

1. **Surface.** À 89 m², le volume perd 30 % par rapport à 90 m². Saisissez la surface
   habitable réellement chauffée par la pompe à chaleur, pas une valeur arrondie.
2. **Oui / non.** ``avec_bar_th_150`` attend ``True`` ou ``False`` ; un texte comme
   ``"non"`` est refusé.
3. **Pourcentages.** ``taux_couverture`` et ``etas`` se saisissent en % : une fraction est
   refusée.
4. **BAR-TH-141 : une seule puissance suffit.** Donnez ``puissance_btu`` (9 000 ou 7 000)
   ou ``puissance_frigorifique`` (2,64 ou 2,05 kW). Si vous donnez les deux, elles doivent
   désigner le même climatiseur.
5. **BAR-TH-174 et 175 : vérifiez la classe avant travaux.** Pour un engagement à partir du
   1er septembre 2026 (version A86-4), le logement doit être de classe **E, F ou G avant
   travaux**. Le calcul ne le vérifie pas : les montants, eux, n'ont pas changé.

Contrôle sur les fiches officielles
-----------------------------------

Ce bloc recopie les montants de la section 5 des fiches officielles et les compare au
calcul. Il n'est utile que pour vérifier la bibliothèque, par exemple après une mise à
jour.

.. code-block:: python

   from itertools import product

   Z = ["H1", "H2", "H3"]
   MAISON = {34: .3, 35: .5, 60: .6, 70: .7, 90: 1, 110: 1.1, 130: 1.1, 131: 1.6}       # facteur de surface, aux bornes
   APPART = {34: .5, 35: .7, 60: 1, 70: 1.2, 90: 1.5, 110: 1.9, 130: 1.9, 131: 2.5}
   cas = []                         # (fiche, paramètres, kWh cumac de la fiche officielle)
   def ajoute(fiche, kwh, **p):
       cas.append((fiche, p, kwh))
   def par_zone(fiche, montants, facteur=1, **p):
       for z, m in zip(Z, montants):
           ajoute(fiche, m * facteur, zone=z, **p)

   # enveloppe
   for f, ms in (("BAR-EN-101", (1700, 1400, 920)), ("BAR-EN-102", (1600, 1300, 880)), ("BAR-EN-103", (1100, 890, 590)),
                 ("BAR-EN-104", (3800, 3100, 2100)), ("BAR-EN-105", (1200, 1000, 670)), ("BAR-EN-108", (510, 420, 280))):
       par_zone(f, ms, 10, surface=10)
   for t, m106, m107, m109 in (("maison", (320, 210), (200, 240, 130, 150), 400), ("collectif", (380, 250), (240, 280, 160, 180), 520)):
       for i, e in enumerate(("existant", "neuf")):
           ajoute("BAR-EN-106", m106[i] * 10, surface=10, type_logement=t, etat_logement=e)
           for j, R in ((0, .5), (0, 1.19), (1, 1.2)):
               ajoute("BAR-EN-107", m107[2 * i + j] * 10, surface=10, type_logement=t, etat_logement=e, resistance_thermique=R)
       ajoute("BAR-EN-109", m109 * 10, surface=10, type_logement=t)
   par_zone("BAR-EN-110", (7100, 6000, 4200), 10, nombre_fenetres=10)

   # services
   for t, ms, facteurs, fixe in (("maison", (4400, 3700, 2700), MAISON, 650), ("appartement", (2600, 2200, 1700), APPART, 410)):
       for (z, m), (S, k), (suivi, c) in product(zip(Z, ms), facteurs.items(), ((True, 1), (False, .8))):
           ajoute("BAR-EQ-115", m * c * k + fixe, type_logement=t, surface_habitable=S, suivi_confort=suivi, zone=z)
   par_zone("BAR-SE-104", (9800, 8000, 5300), 10, nombre_appartements=10)
   for an, ms in enumerate(((2400, 2000, 1500), (3500, 2900, 2200), (4600, 3800, 2800), (5600, 4700, 3400), (6600, 5500, 4100),
                            (7600, 6300, 4700), (8500, 7100, 5200), (9400, 7800, 5800), (10200, 8500, 6300)), 2):
       par_zone("BAR-SE-105", ms, 10, duree_garantie=an, nombre_appartements=10)
   for t, elec, gaz, spe in (("maison", (400, 340, 250), (620, 510, 380), 90), ("appartement", (160, 140, 110), (340, 290, 220), 60)):
       for z, e, g in zip(Z, elec, gaz):
           ajoute("BAR-SE-106", e + spe, type_logement=t, usages=["chauffage_electrique", "electricite_specifique"], zone=z)
           ajoute("BAR-SE-106", g + spe, type_logement=t, usages=["chauffage_gaz", "electricite_specifique"], zone=z)
           ajoute("BAR-SE-106", spe, type_logement=t, usages=["electricite_specifique"], zone=z)
   par_zone("BAR-SE-107", (13000, 10900, 8500), 10, nombre_logements=10)
   par_zone("BAR-SE-108", (23600, 19700, 14100), type_logement="maison")
   par_zone("BAR-SE-108", (12200, 10200, 7300), type_logement="appartement")

   # émetteurs, régulation, ventilation
   TROIS = ["maison", "appartement_chauffage_individuel", "appartement_chauffage_collectif"]
   for f, n, table in (("BAR-TH-110", "nombre_radiateurs", ((1700, 1100, 1000), (1400, 880, 850), (910, 590, 560))),
                       ("BAR-TH-116", "surface", ((300, 210, 280), (250, 170, 230), (160, 110, 150))),
                       ("BAR-TH-117", "nombre_robinets", ((1700, 1200, 1600), (1400, 980, 1300), (930, 650, 890)))):
       for (z, ms), i in product(zip(Z, table), range(3)):
           ajoute(f, ms[i] * 10, zone=z, type_logement=TROIS[i], **{n: 10})
   for S, k in MAISON.items():
       par_zone("BAR-TH-111", (2200, 1800, 1200), k, surface_habitable=S, energie_chauffage="electricite")
       par_zone("BAR-TH-111", (3300, 2700, 1800), k, surface_habitable=S, energie_chauffage="combustible")
       par_zone("BAR-TH-125", (39700, 32500, 21600), k, type_installation="individuel", type_ventilation="autoreglable", surface_habitable=S)
       par_zone("BAR-TH-125", (42000, 34400, 22900), k, type_installation="individuel", type_ventilation="modulee", surface_habitable=S)
       for t, R in (("A", .9), ("B", 1)):
           par_zone("BAR-TH-127", (31600, 25900, 17200), k * R, type_installation="individuel", type_systeme=t,
                    caisson="basse_consommation", surface_habitable=S)
   par_zone("BAR-TH-123", (6400, 5200, 3500), 10, nombre_appartements=10)
   par_zone("BAR-TH-125", (23000, 18800, 12500), 10, type_installation="collectif", nombre_logements=10)
   for t, Rs in (("A", (.96, .91, .76)), ("B", (1, .95, .78))):
       for c, R in zip(("basse_consommation", "standard", "basse_pression"), Rs):
           par_zone("BAR-TH-127", (21800, 17800, 11900), 10 * R, type_installation="collectif", type_systeme=t, caisson=c, nombre_logements=10)
   for t, c, R in (("A", "basse_consommation", .98), ("A", "standard", .93), ("B", "basse_consommation", 1), ("B", "standard", .95)):
       par_zone("BAR-TH-155", (17700, 14500, 9700), 10 * R, nombre_appartements=10, type_systeme=t, extracteur=c)
   for t, m158, m173 in (("maison", (1800, 1500, 1100), (3200, 2600, 1900)), ("appartement", (1500, 1200, 900), (2500, 2100, 1500))):
       par_zone("BAR-TH-158", m158, 5, nombre_emetteurs=5, type_logement=t)
       par_zone("BAR-TH-173", m173, 5, nombre_emetteurs=5, type_logement=t)
   for DNs, froid, chaud in (((20, 65), (11700, 10500, 8800), (12900, 11600, 9700)), ((66, 100), (25100, 22700, 18900), (27800, 25100, 20900)),
                             ((101,), (40900, 37000, 30800), (45400, 41000, 34100))):
       for DN in DNs:
           par_zone("BAR-TH-161", froid, 10, nombre_housses=10, diametre_nominal=DN, temperature_fluide=120)
           par_zone("BAR-TH-161", chaud, 10, nombre_housses=10, diametre_nominal=DN, temperature_fluide=121)

   # solaire, biomasse, eau chaude, froid
   par_zone("BAR-TH-101", (18500, 21000, 24200))
   ajoute("BAR-TH-102", 1000 * 50 * .196, besoin_annuel=1000, taux_couverture=50)
   for etas, ms in ((66, (9400, 7700, 5100)), (72, (23500, 19300, 12800)), (80, (35300, 28900, 19200))):
       par_zone("BAR-TH-112", ms, etas=etas)
   par_zone("BAR-TH-113", (41300, 33800, 26300))
   for t, ex, neuf in (("guadeloupe", 5300, 2600), ("martinique", 5300, 2600), ("mayotte", 5300, 2600), ("reunion", 4300, 2100), ("guyane", 5400, 3000)):
       ajoute("BAR-TH-124", ex * 4, surface=4, etat_logement="existant", territoire=t)
       ajoute("BAR-TH-124", neuf * 4, surface=4, etat_logement="neuf", territoire=t)
       for a, k in (("individualise", .148), ("centralise", .086)):
           for T, retenu in ((60, 60), (95, 90)):
               base = dict(besoin_annuel=1000, taux_couverture=T, type_appoint=a, territoire=t)
               ajoute("BAR-TH-135", k * 1000 * retenu, etat_logement="existant", **base)
               ajoute("BAR-TH-135", k * 1000 * (retenu - (44 if t == "guyane" else 50)), etat_logement="neuf", **base)
   ajoute("BAR-TH-139", 14600 * 5, puissance_nominale=5)
   for btu, ms in ((7000, (1300, 2500, 3400, 6300)), (9000, (1600, 2900, 4000, 7400))):
       for seer, m in zip((5.1, 5.6, 6.1, 8.5), ms):
           ajoute("BAR-TH-141", m, puissance_btu=btu, seer=seer)
   par_zone("BAR-TH-143", (134800, 121000, 100500))
   ajoute("BAR-TH-148", 14700, type_logement="maison")
   ajoute("BAR-TH-148", 11800, type_logement="appartement")
   ajoute("BAR-TH-162", 20900)
   ajoute("BAR-TH-165", 50000 * 4.8, chaleur_nette_utile=50000, puissance_nominale=500)
   ajoute("BAR-TH-165", 50000 * 3.4, chaleur_nette_utile=50000, puissance_nominale=501)
   par_zone("BAR-TH-168", (6000, 7200, 9600), 4, surface=4, usage="ecs")
   par_zone("BAR-TH-168", (14000, 12700, 10300), 4, surface=4, usage="ecs_chauffage")
   ajoute("BAR-TH-170", 82300 * 10, puissance_electrique=10)
   for t, ms in (("maison", (9000, 8600, 8000)), ("appartement", (7100, 7100, 6500))):
       for V, k in ((10, .96), (150, .96), (151, 1.04)):
           par_zone("BAR-TH-176", ms, k, type_logement=t, volume_chauffe_eau=V)

   # chaufferies, réseaux, bâtiment entier
   for P, R in ((90, 90 / 300), (100, 1)):
       par_zone("BAR-TH-122", (16300, 14000, 10200), 10 * R, nombre_appartements=10, puissance_chaudieres_equipees=P, puissance_chaufferie=300)
   for ch, ecs, k in (("electrique", "electrique", 1 / 2.3), ("combustible", "combustible", .9 + .1 / 2.3),
                      ("combustible", "electrique", .65 + .35 / 2.3), ("electrique", "combustible", .6 + .4 / 2.3)):
       ajoute("BAR-TH-130", (50 * k - 15) * 100 * 17.984, cef=15, sref=100, cep_max=50, mode_chauffage=ch, mode_ecs=ecs)
   par_zone("BAR-TH-137", (47700, 39500, 30800), 10, type_logement="appartement", nombre_appartements=10)
   for S, k in ((69, .5), (70, .7), (90, 1), (200, 1)):
       par_zone("BAR-TH-137", (48300, 40200, 29600), k, type_logement="maison", surface_habitable=S)
   for (n, m), (S, k) in product(((2, 360200), (3, 447900), (4, 568600), (5, 568600)),
                                 ((34, .4), (35, .5), (60, .8), (90, 1), (110, 1.2), (130, 1.2), (131, 1.3))):
       ajoute("BAR-TH-174", m * k, sauts_classe=n, surface_habitable=S)
       ajoute("BAR-TH-175", m * k, sauts_classe=n, surface_habitable=S)
   ajoute("BAR-TH-174", 447900 - 360200, sauts_classe=1, sauts_classe_etape1=2, surface_habitable=100)     # seconde étape
   ajoute("BAR-TH-175", 447900 - 360200, sauts_classe=1, sauts_classe_etape1=2, surface_habitable=100)
   ajoute("BAR-TH-177", 2100 * 100, surface_habitable=100)

   # pompes à chaleur
   for S, k in APPART.items():
       par_zone("BAR-TH-129", (21300, 17400, 11600), k, type_logement="appartement", scop=3.9, surface_chauffee=S)
   for S, k in MAISON.items():
       par_zone("BAR-TH-129", (77900, 63700, 42500), k, type_logement="maison", scop=3.9, surface_chauffee=S)
       par_zone("BAR-TH-129", (80200, 65600, 43700), k, type_logement="maison", scop=4.3, surface_chauffee=S)
   HYBRIDE = (("appartement", APPART, ((39600, 33900, 25600), (48200, 41300, 31200), (55900, 47900, 36200),
                                       (62600, 53600, 40500), (68400, 58600, 44200), (73400, 62900, 47500))),
              ("maison", {69: .5, 70: .7, 90: 1, 110: 1.1, 130: 1.1, 131: 1.6},
               ((74100, 62800, 45600), (90300, 76500, 55400), (104800, 88800, 64400),
                (117200, 99400, 72000), (128000, 108500, 78700), (137500, 116600, 84500))))
   for t, facteurs, table in HYBRIDE:
       for (etas, ms), (S, k) in product(zip((111, 120, 130, 140, 150, 160), table), facteurs.items()):
           par_zone("BAR-TH-159", ms, k, type_logement=t, etas=etas, surface_chauffee=S)
   for cop, ms in zip((2.8, 3.2, 3.6, 4, 4.4, 4.8), ((49200, 46800, 44000), (51000, 48500, 45500), (52400, 49800, 46800),
                                                     (53500, 50900, 47800), (54400, 51800, 48600), (55000, 52300, 49200))):
       par_zone("BAR-TH-169", ms, 10 * .5, nombre_appartements=10, pacs=[(cop, .5)])
   KZ = (1.2, 1, .7)
   GRAND = {69: .5, 70: .7, 90: 1, 200: 1}
   for t, facteurs, bas, haut in (("appartement", {34: .5, 35: .7, 60: 1, 200: 1}, 48700, 58900), ("maison", GRAND, 90900, 109200)):
       for (S, k), (etas, m) in product(facteurs.items(), ((111, bas), (139, bas), (140, haut))):
           par_zone("BAR-TH-171", KZ, m * k, type_logement=t, etas=etas, surface_chauffee=S)
   for (S, k), (etas, m) in product(GRAND.items(), ((111, 101400), (169, 101400), (170, 119400))):
       par_zone("BAR-TH-172", KZ, m * k, etas=etas, surface_chauffee=S)
   GEO = {"chauffage": ((108700, 90600, 64700), (115000, 95900, 68500), (120300, 100300, 71600), (123900, 103300, 73800), (126200, 105100, 75100)),
          "chauffage_ecs": ((157900, 137400, 108600), (167100, 145300, 115000), (174800, 152000, 120200), (180000, 156600, 123900), (183200, 159400, 126100))}
   GEO_COP = {"chauffage": ((118500, 98800, 70600), (122300, 101900, 72800), (125400, 104500, 74600), (127800, 106500, 76100)),
              "chauffage_ecs": ((172200, 149800, 118500), (177700, 154600, 122200), (182100, 158400, 125300), (185700, 161500, 127800))}
   COLL = {"chauffage": ((100000, 84000, 60000), (107000, 89000, 64000), (112000, 93000, 67000), (115000, 96000, 69000), (117000, 97000, 70000)),
           "chauffage_ecs": ((146000, 127000, 100000), (155000, 135000, 107000), (163000, 142000, 112000), (167000, 146000, 115000), (170000, 148000, 117000))}
   for u in GEO:
       for f, table in (("BAR-TH-178", GEO[u]), ("BAR-TH-179", COLL[u]), ("BAR-TH-180", COLL[u])):
           for etas, ms in zip((111, 126, 150, 175, 190), table):
               for P, R in ((119, 119 / 300), (120, 1)):
                   par_zone(f, ms, 10 * R, nombre_appartements=10, pacs=[dict(puissance=P, etas=etas)], puissance_chaufferie=300, usage=u)
       for cop, ms in zip((4, 4.5, 5, 5.5), GEO_COP[u]):
           par_zone("BAR-TH-178", ms, 10, nombre_appartements=10, pacs=[dict(puissance=500, cop=cop)], puissance_chaufferie=600, usage=u)

   ecarts = [(f, p, o) for f, p, o in cas
             if abs(calcul_CEE(f, date_engagement="2026-09-28", **p) - o) > 1e-6 * o]
   print(len(cas), "montants,", len({c[0] for c in cas}), "fiches,", len(ecarts), "écart")

Sortie réelle :

.. code-block:: text

   1287 montants, 56 fiches, 0 écart

.. admonition:: Validation : 1 287 montants des fiches officielles
   :class: validation

   **Source** : section 5 (« Montant de certificats en kWh cumac ») des 56 fiches
   d'opérations standardisées du secteur résidentiel, relues dans la version en vigueur au
   28/09/2026. 43 copies publiées par l'ADEME (calculateur-cee.ademe.fr), 12 annexes
   d'arrêtés publiées par l'INERIS (aida.ineris.fr), BAR-TH-135 publiée par l'ATEE.
   **Montage** : section « Contrôle sur les fiches officielles » (code exécuté),
   engagement au 28/09/2026.

   .. list-table::
      :header-rows: 1
      :widths: 52 18 18 12

      * - Contrôle (kWh cumac)
        - Publié
        - Modèle
        - Écart
      * - BAR-EN-101, H1, par m²
        - 1 700
        - 1 700
        - 0
      * - BAR-TH-171 vA82.5, maison de 110 m², Etas 145 %, H2
        - 109 200
        - 109 200
        - 0
      * - BAR-TH-174 (JO du 23/08/2026), 3 sauts de classe, 100 m²
        - 447 900
        - 447 900
        - 0
      * - Ensemble des 56 fiches
        - 1 287 montants
        - 1 287 identiques
        - 0

   **Ce que disent les chiffres.** Le contrôle porte sur les zones, les types de logement,
   les classes de performance, et les paliers de surface pris de part et d'autre de leurs
   bornes.

   **Conclusion.** Montants du secteur validés à cette date. L'éligibilité, les
   bonifications et les anciennes versions ne sont pas contrôlées ici.
