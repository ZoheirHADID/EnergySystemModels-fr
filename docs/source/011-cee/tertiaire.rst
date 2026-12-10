.. _cee_tertiaire:

==========
Tertiaire
==========

Fiches BAT : enveloppe, équipements, chauffage, climatisation et services
des bâtiments tertiaires. Beaucoup appliquent un facteur selon le secteur
d'activité du bâtiment.

.. warning::

   **29 fiches ont été supprimées à l'automne 2026** : 27 le 29 octobre, BAR-TH-168 le
   4 novembre, BAR-TH-159 le 25 novembre. Pour un engagement postérieur, le calcul rend 0 avec
   une alerte (version 202612100005 ou plus récente). Liste et opérations encore admises :
   :ref:`cee_fiches_supprimees_2026`.

   **15 fiches tertiaires BAT-TH sont modifiées depuis le 28 novembre 2026** : entrepôts et
   locaux de stockage exclus, montants à vérifier (:ref:`cee_fiches_modifiees_2026`).

Tableau du secteur
------------------

**71 fiches** de ce secteur au catalogue (engagements possibles du 01/01/2015 au 28/09/2026 ; 54 ont un calcul codé), une ligne par fiche : nom, désignation, fonction Python, valeurs des paramètres et dates de validité.

La colonne **dates de validité** donne la période d'engagement : une opération n'ouvre droit à certificats que si elle est **engagée** entre ces deux jours. Les fiches **abrogées** restent au tableau (elles ont servi : un engagement antérieur à leur date de fin reste valable) et portent leur date de fin ; celles dont le calcul n'est pas codé sont marquées comme telles, avec « — » dans la colonne de la fonction. Règles détaillées : :doc:`date_validite`.

Les valeurs de l'avant-dernière colonne sont celles que **le code accepte** : ce sont les valeurs passées à ``calcul_CEE`` par les appels ci-dessous, exécutés à chaque construction de cette page (le banc compare la sortie publiée à la sortie réelle). Quand la docstring de la fiche ne cite aucune valeur, la cellule donne la **valeur testée** (``ex.``) et les bornes qu'elle énonce, plutôt qu'une liste inventée.

.. code-block:: python

   from CEE.CEE import calcul_CEE

   def mwh(kwh):
       return f"{kwh / 1000:,.1f} MWh cumac".replace(",", " ")

   print("BAT-EN-101 : " + mwh(calcul_CEE("BAT-EN-101", date_engagement="2026-09-28", surface=400, zone='H1', secteur_activite='sante')))
   print("BAT-EN-102 : " + mwh(calcul_CEE("BAT-EN-102", date_engagement="2026-09-28", surface=400, zone='H1', energie_chauffage='combustible', secteur_activite='bureaux')))
   print("BAT-EN-103 : " + mwh(calcul_CEE("BAT-EN-103", date_engagement="2026-09-28", surface=400, zone='H1', secteur_activite='bureaux')))
   print("BAT-EN-104 : " + mwh(calcul_CEE("BAT-EN-104", date_engagement="2026-09-28", surface=400, zone='H1', secteur_activite='bureaux', energie_chauffage='combustible')))
   print("BAT-EN-106 : " + mwh(calcul_CEE("BAT-EN-106", date_engagement="2026-09-28", surface=400, secteur_activite='bureaux', batiment='existant')))
   print("BAT-EN-107 : " + mwh(calcul_CEE("BAT-EN-107", date_engagement="2026-09-28", surface=400, zone='H1', energie_chauffage='combustible', secteur_activite='bureaux')))
   print("BAT-EN-108 : " + mwh(calcul_CEE("BAT-EN-108", date_engagement="2026-09-28", surface=400, secteur_activite='bureaux', batiment='existant')))
   print("BAT-EN-109 : " + mwh(calcul_CEE("BAT-EN-109", date_engagement="2026-09-28", surface=400, secteur_activite='bureaux', batiment='existant', territoire='reunion')))
   print("BAT-EN-110 : " + mwh(calcul_CEE("BAT-EN-110", date_engagement="2026-09-28", surface=400, facteur_solaire=0.3, batiment='existant', secteur_activite='bureaux', territoire='reunion')))
   print("BAT-EN-111 : " + mwh(calcul_CEE("BAT-EN-111", date_engagement="2026-09-28", surface=400, zone='H1', secteur_activite='bureaux')))
   print("BAT-EN-112 : " + mwh(calcul_CEE("BAT-EN-112", date_engagement="2026-09-28", surface=400, zone='H1')))
   print("BAT-EN-113 : " + mwh(calcul_CEE("BAT-EN-113", date_engagement="2026-09-28", surface=400, zone='H1', secteur_activite='bureaux')))
   print("BAT-EQ-117 : " + mwh(calcul_CEE("BAT-EQ-117", date_engagement="2026-09-28", cas=1, puissance_positive=100)))
   print("BAT-EQ-123 : " + mwh(calcul_CEE("BAT-EQ-123", date_engagement="2026-09-28", puissance_nominale=100, application='chauffage_pompage')))
   print("BAT-EQ-124 : " + mwh(calcul_CEE("BAT-EQ-124", date_engagement="2026-09-28", longueur=20)))
   print("BAT-EQ-125 : " + mwh(calcul_CEE("BAT-EQ-125", date_engagement="2026-09-28", longueur=20, type_meuble='simple')))
   print("BAT-EQ-129 : " + mwh(calcul_CEE("BAT-EQ-129", date_engagement="2026-09-28", surface=400, zone='H1', secteur_activite='commerces')))
   print("BAT-EQ-130 : " + mwh(calcul_CEE("BAT-EQ-130", date_engagement="2026-09-28", puissance_nominale=100, systeme='eau', delta_t=8, application='climatisation_confort')))
   print("BAT-EQ-131 : " + mwh(calcul_CEE("BAT-EQ-131", date_engagement="2026-09-28", surface=400, secteur_activite='bureaux', localisation='metropole')))
   print("BAT-EQ-134 : " + mwh(calcul_CEE("BAT-EQ-134", date_engagement="2026-09-28", longueur=20, classe_energetique='A', type_meuble='armoire_verticale')))
   print("BAT-EQ-135 : " + mwh(calcul_CEE("BAT-EQ-135", date_engagement="2026-09-28", puissance_nominale=150)))
   print("BAT-SE-103 : " + mwh(calcul_CEE("BAT-SE-103", date_engagement="2026-09-28", surface=400, zone='H1')))
   print("BAT-SE-104 : " + mwh(calcul_CEE("BAT-SE-104", date_engagement="2026-09-28", surface=400, duree_garantie=3, zone='H1', postes='climatisation', secteur_activite='bureaux')))
   print("BAT-SE-105 : " + mwh(calcul_CEE("BAT-SE-105", date_engagement="2026-09-28", surface=400, zone='H1', secteur_activite='bureaux')))
   print("BAT-TH-103 : " + mwh(calcul_CEE("BAT-TH-103", date_engagement="2026-09-28", surface=400, zone='H1', secteur_activite='bureaux')))
   print("BAT-TH-105 : " + mwh(calcul_CEE("BAT-TH-105", date_engagement="2026-09-28", surface=400, zone='H1', secteur_activite='bureaux')))
   print("BAT-TH-108 : " + mwh(calcul_CEE("BAT-TH-108", date_engagement="2026-09-28", surface=400, zone='H1', secteur_activite='bureaux', energie_chauffage='combustible')))
   print("BAT-TH-109 : " + mwh(calcul_CEE("BAT-TH-109", date_engagement="2026-09-28", surface=400, zone='H1', secteur_activite='bureaux')))
   print("BAT-TH-110 : " + mwh(calcul_CEE("BAT-TH-110", date_engagement="2026-09-28", surface=400, usage='chauffage', zone='H1', secteur_activite='bureaux', coefficient_r=0.8, puissance_equipee=None, puissance_chaufferie=None)))
   print("BAT-TH-111 : " + mwh(calcul_CEE("BAT-TH-111", date_engagement="2026-09-28", besoin_annuel=100000, taux_couverture=50, production_solaire_utile=None)))
   print("BAT-TH-112 : " + mwh(calcul_CEE("BAT-TH-112", date_engagement="2026-09-28", puissance_nominale=100, application='climatisation')))
   print("BAT-TH-115 : " + mwh(calcul_CEE("BAT-TH-115", date_engagement="2026-09-28", secteur_activite='bureaux', classe_energetique='A', puissance_frigorifique=8.21, puissance_btu=None)))
   print("BAT-TH-116 : " + mwh(calcul_CEE("BAT-TH-116", date_engagement="2026-09-28", surfaces={'chauffage': 400}, classe='A', zone='H1', secteur_activite='bureaux')))
   print("BAT-TH-121 : " + mwh(calcul_CEE("BAT-TH-121", date_engagement="2026-09-28", besoin_annuel=100000, taux_couverture=60, type_chauffe_eau='collectif_centralise')))
   print("BAT-TH-122 : " + mwh(calcul_CEE("BAT-TH-122", date_engagement="2026-09-28", surface=400, secteur_activite='bureaux')))
   print("BAT-TH-125 : " + mwh(calcul_CEE("BAT-TH-125", date_engagement="2026-09-28", surface=400, type_ventilation='debit_constant', zone='H1', secteur_activite='bureaux')))
   print("BAT-TH-126 : " + mwh(calcul_CEE("BAT-TH-126", date_engagement="2026-09-28", surface=400, type_ventilation='debit_constant', zone='H1', secteur_activite='bureaux')))
   print("BAT-TH-127 : " + mwh(calcul_CEE("BAT-TH-127", date_engagement="2026-09-28", surface=400, puissance_souscrite=100, zone='H1', secteur_activite='bureaux', usage='chauffage')))
   print("BAT-TH-134 : " + mwh(calcul_CEE("BAT-TH-134", date_engagement="2026-09-28", puissance_nominale=100, application='climatisation_confort', condensation='atmosphere', departement=69)))
   print("BAT-TH-135 : " + mwh(calcul_CEE("BAT-TH-135", date_engagement="2026-09-28", puissance_nominale=100, application='climatisation_confort')))
   print("BAT-TH-139 : " + mwh(calcul_CEE("BAT-TH-139", date_engagement="2026-09-28", duree_annuelle=2000, puissance_recuperee=100, puissance_compresseurs=300, puissance_deja_recuperee=0)))
   print("BAT-TH-142 : " + mwh(calcul_CEE("BAT-TH-142", date_engagement="2026-09-28", zone='H2', puissance_convectif=120, puissance_radiatif=40)))
   print("BAT-TH-143 : " + mwh(calcul_CEE("BAT-TH-143", date_engagement="2026-09-28", zone='H1', secteur_activite='bureaux_restauration_commerces', surface_chauffee=400, surface_rafraichie=400)))
   print("BAT-TH-145 : " + mwh(calcul_CEE("BAT-TH-145", date_engagement="2026-09-28", puissance_nominale=100, application='climatisation_confort')))
   print("BAT-TH-153 : " + mwh(calcul_CEE("BAT-TH-153", date_engagement="2026-09-28", delta_t=10, puissance_nominale=100)))
   print("BAT-TH-154 : " + mwh(calcul_CEE("BAT-TH-154", date_engagement="2026-09-28", nombre_unites=10, efficacite=0.8, debits='egaux', usage='hotellerie', departement=69)))
   print("BAT-TH-156 : " + mwh(calcul_CEE("BAT-TH-156", date_engagement="2026-09-28", puissance_compresseurs=300, temperature_consigne=16, departement=69, secteur='hors_datacenter')))
   print("BAT-TH-157 : " + mwh(calcul_CEE("BAT-TH-157", date_engagement="2026-09-28", chaleur_utile=100000, puissance_chaudiere=500)))
   print("BAT-TH-158 : " + mwh(calcul_CEE("BAT-TH-158", date_engagement="2026-09-28", surface=400, zone='H1', secteur_activite='bureaux', puissance_calorifique=100, rooftop=False)))
   print("BAT-TH-159 : " + mwh(calcul_CEE("BAT-TH-159", date_engagement="2026-09-28", puissance_thermique=100, zone='H1', secteur_activite='bureaux')))
   print("BAT-TH-161 : " + mwh(calcul_CEE("BAT-TH-161", date_engagement="2026-09-28", puissance_nominale=900, nombre_groupes=2)))
   print("BAT-TH-162 : " + mwh(calcul_CEE("BAT-TH-162", date_engagement="2026-09-28", surface=400, puissance_thermique=100, usage='chauffage', zone='H1', secteur_activite='bureaux', etas=130, cop=None, puissance_chaufferie=300, coefficient_r=None)))
   print("BAT-TH-163 : " + mwh(calcul_CEE("BAT-TH-163", date_engagement="2026-09-28", surface=400, puissance_thermique=100, zone='H1', secteur_activite='bureaux', etas=130, cop=None, puissance_chaufferie=300, coefficient_r=None)))
   print("BAT-TH-164 : " + mwh(calcul_CEE("BAT-TH-164", date_engagement="2026-09-28", surface=400, puissance_thermique=100, zone='H1', secteur_activite='bureaux', etas=130, cop=None, puissance_chaufferie=300, coefficient_r=None)))

Sorties de référence du secteur
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Sortie réelle :

.. code-block:: text

   BAT-EN-101 : 1 248.0 MWh cumac
   BAT-EN-102 : 1 152.0 MWh cumac
   BAT-EN-103 : 1 248.0 MWh cumac
   BAT-EN-104 : 1 272.0 MWh cumac
   BAT-EN-106 : 560.0 MWh cumac
   BAT-EN-107 : 672.0 MWh cumac
   BAT-EN-108 : 368.0 MWh cumac
   BAT-EN-109 : 480.0 MWh cumac
   BAT-EN-110 : 440.0 MWh cumac
   BAT-EN-111 : 1 320.0 MWh cumac
   BAT-EN-112 : 64.0 MWh cumac
   BAT-EN-113 : 1 416.0 MWh cumac
   BAT-EQ-117 : 730.0 MWh cumac
   BAT-EQ-123 : 1 370.0 MWh cumac
   BAT-EQ-124 : 512.0 MWh cumac
   BAT-EQ-125 : 134.0 MWh cumac
   BAT-EQ-129 : 3 800.0 MWh cumac
   BAT-EQ-130 : 50.0 MWh cumac
   BAT-EQ-131 : 8 550.0 MWh cumac
   BAT-EQ-134 : 876.0 MWh cumac
   BAT-EQ-135 : 465.0 MWh cumac
   BAT-SE-103 : 48.0 MWh cumac
   BAT-SE-104 : 17.4 MWh cumac
   BAT-SE-105 : 62.4 MWh cumac
   BAT-TH-103 : 100.8 MWh cumac
   BAT-TH-105 : 26.9 MWh cumac
   BAT-TH-108 : 29.0 MWh cumac
   BAT-TH-109 : 30.4 MWh cumac
   BAT-TH-110 : 57.6 MWh cumac
   BAT-TH-111 : 980.0 MWh cumac
   BAT-TH-112 : 99.0 MWh cumac
   BAT-TH-115 : 2.6 MWh cumac
   BAT-TH-116 : 158.4 MWh cumac
   BAT-TH-121 : 516.0 MWh cumac
   BAT-TH-122 : 224.0 MWh cumac
   BAT-TH-125 : 64.0 MWh cumac
   BAT-TH-126 : 163.2 MWh cumac
   BAT-TH-127 : 211.2 MWh cumac
   BAT-TH-134 : 200.0 MWh cumac
   BAT-TH-135 : 250.0 MWh cumac
   BAT-TH-139 : 1 980.0 MWh cumac
   BAT-TH-142 : 604.0 MWh cumac
   BAT-TH-143 : 22.3 MWh cumac
   BAT-TH-145 : 31.0 MWh cumac
   BAT-TH-153 : 1 500.0 MWh cumac
   BAT-TH-154 : 132.0 MWh cumac
   BAT-TH-156 : 1 530.0 MWh cumac
   BAT-TH-157 : 480.0 MWh cumac
   BAT-TH-158 : 417.6 MWh cumac
   BAT-TH-159 : 780.0 MWh cumac
   BAT-TH-161 : 335.6 MWh cumac
   BAT-TH-162 : 240.0 MWh cumac
   BAT-TH-163 : 192.0 MWh cumac
   BAT-TH-164 : 192.0 MWh cumac

.. list-table::
   :header-rows: 1
   :widths: 12 22 16 37 13

   * - Nom de la fiche
     - Désignation
     - Fonction Python
     - Valeurs possibles des paramètres
     - Dates de validité
   * - ``BAT-EN-101``
     - Isolation de combles ou de toitures
     - ``CEE.BAT_EN_101(…)``
     - ``surface`` : ex. 400 · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``secteur_activite`` : ``'sante'``
     - en vigueur, du 01/01/2015 au 30/04/2027
   * - ``BAT-EN-102``
     - Isolation des murs
     - ``CEE.BAT_EN_102(…)``
     - ``surface`` : ex. 400 · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``energie_chauffage`` : ``'combustible'`` · ``secteur_activite`` : ``'bureaux'``
     - en vigueur, du 01/01/2015 au 30/04/2027
   * - ``BAT-EN-103``
     - Isolation d’un plancher
     - ``CEE.BAT_EN_103(…)``
     - ``surface`` : ex. 400 · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``secteur_activite`` : ``'bureaux'``
     - en vigueur, du 01/01/2015 au 30/04/2027
   * - ``BAT-EN-104``
     - Fenêtre ou porte-fenêtre complète avec vitrage isolant
     - ``CEE.BAT_EN_104(…)``
     - ``surface`` : ex. 400 · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``secteur_activite`` : ``'bureaux'`` · ``energie_chauffage`` : ``'combustible'``
     - en vigueur, du 01/01/2015 au 30/06/2028
   * - ``BAT-EN-106``
     - Isolation de combles ou de toitures (France d’outre-mer)
     - ``CEE.BAT_EN_106(…)``
     - ``surface`` : ex. 400 · ``secteur_activite`` : ``'bureaux'`` · ``batiment`` : ``'existant'``
     - en vigueur, du 22/12/2015 au 30/04/2027
   * - ``BAT-EN-107``
     - Isolation des toitures terrasses
     - ``CEE.BAT_EN_107(…)``
     - ``surface`` : ex. 400 · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``energie_chauffage`` : ``'combustible'`` · ``secteur_activite`` : ``'bureaux'``
     - en vigueur, du 01/01/2015 au 30/04/2027
   * - ``BAT-EN-108``
     - Isolation des murs (France d’outre-mer)
     - ``CEE.BAT_EN_108(…)``
     - ``surface`` : ex. 400 (<= 10 000) · ``secteur_activite`` : ``'bureaux'`` · ``batiment`` : ``'existant'``
     - en vigueur depuis le 22/12/2015, sans fin connue
   * - ``BAT-EN-109``
     - Réduction des apports solaires par la toiture (France d'outre mer)
     - ``CEE.BAT_EN_109(…)``
     - ``surface`` : ex. 400 (<= 10 000) · ``secteur_activite`` : ``'bureaux'`` · ``batiment`` : ``'existant'`` · ``territoire`` : ``'reunion'``
     - en vigueur depuis le 14/12/2016, sans fin connue
   * - ``BAT-EN-110``
     - Protections des baies contre le rayonnement solaire (France d’outre-mer)
     - ``CEE.BAT_EN_110(…)``
     - ``surface`` : ex. 400 (<= 10 000) · ``facteur_solaire`` : ex. 0.3 · ``batiment`` : ``'existant'`` · ``secteur_activite`` : ``'bureaux'`` · ``territoire`` : ``'reunion'``
     - en vigueur depuis le 02/03/2017, sans fin connue
   * - ``BAT-EN-111``
     - Fenêtre ou porte-fenêtre complète avec vitrage pariétodynamique (France métropolitaine)
     - ``CEE.BAT_EN_111(…)``
     - ``surface`` : ex. 400 · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``secteur_activite`` : ``'bureaux'``
     - **supprimée le 29/10/2026**, ouverte depuis le 31/07/2021
   * - ``BAT-EN-112``
     - Revêtements réflectifs en toiture
     - ``CEE.BAT_EN_112(…)``
     - ``surface`` : ex. 400 · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3``
     - en vigueur depuis le 31/07/2021, sans fin connue
   * - ``BAT-EN-113``
     - Façade rideau ou semi-rideau avec vitrage isolant
     - ``CEE.BAT_EN_113(…)``
     - ``surface`` : ex. 400 · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``secteur_activite`` : ``'bureaux'``
     - en vigueur, du 01/10/2023 au 30/09/2028
   * - ``BAT-EQ-111``
     - Luminaires à modules LED pour surfaces commerciales
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 29/06/2015 au 31/03/2019
   * - ``BAT-EQ-114``
     - Éclairage LED pour meubles frigorifiques verticaux
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 14/12/2016 au 31/03/2019
   * - ``BAT-EQ-116``
     - Lampe à LED de classe A+ (France d’outre- mer)
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2015 au 31/03/2019
   * - ``BAT-EQ-117``
     - Installation frigorifique utilisant du CO2 subcritique ou transcritique
     - ``CEE.BAT_EQ_117(…)``
     - ``cas`` : ex. 1 · ``puissance_positive`` : ex. 100 · ``puissance_negative`` : ex. 0 · ``option`` (cas 3) : ``'0'``, ``'1'``, ``'1bis'``, ``'2'`` · ``regime_sature`` (cas 3) : ``True``, ``False``
     - en vigueur, du 14/12/2016 au 31/03/2027
   * - ``BAT-EQ-123``
     - Moto-variateur synchrone à aimants permanents ou à reluctance
     - ``CEE.BAT_EQ_123(…)``
     - ``puissance_nominale`` : ex. 100 · ``application`` : ``'chauffage_pompage'``
     - en vigueur depuis le 02/06/2016, sans fin connue
   * - ``BAT-EQ-124``
     - Fermeture des meubles frigorifiques de vente à température positive
     - ``CEE.BAT_EQ_124(…)``
     - ``longueur`` : ex. 20
     - en vigueur depuis le 20/03/2015, sans fin connue
   * - ``BAT-EQ-125``
     - Fermeture des meubles frigorifiques de vente à température négative
     - ``CEE.BAT_EQ_125(…)``
     - ``longueur`` : ex. 20 · ``type_meuble`` : ``'simple'``
     - en vigueur depuis le 02/06/2016, sans fin connue
   * - ``BAT-EQ-126``
     - Lampe ou luminaire à modules LED pour l’éclairage d’accentuation
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 29/06/2015 au 31/03/2018
   * - ``BAT-EQ-127``
     - Luminaire d’éclairage général à modules LED
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2015 au 24/02/2026
   * - ``BAT-EQ-129``
     - Lanterneaux d’éclairage zénithal (France Métropolitaine)
     - ``CEE.BAT_EQ_129(…)``
     - ``surface`` : ex. 400 · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``secteur_activite`` : ``'commerces'``
     - en vigueur depuis le 26/07/2017, sans fin connue
   * - ``BAT-EQ-130``
     - Système de condensation frigorifique à haute efficacité
     - ``CEE.BAT_EQ_130(…)``
     - ``puissance_nominale`` : ex. 100 · ``systeme`` : ``'eau'`` · ``delta_t`` : ex. 8 · ``application`` : ``'climatisation_confort'``
     - en vigueur depuis le 02/06/2016, sans fin connue
   * - ``BAT-EQ-131``
     - Conduits de lumière naturelle
     - ``CEE.BAT_EQ_131(…)``
     - ``surface`` : ex. 400 · ``secteur_activite`` : ``'bureaux'`` · ``localisation`` : ``'metropole'``
     - en vigueur depuis le 20/03/2015, sans fin connue
   * - ``BAT-EQ-132``
     - Tubes à LED à éclairage hémisphérique
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 29/06/2015 au 31/03/2019
   * - ``BAT-EQ-133``
     - Systèmes hydro-économes (France métropolitaine)
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 31/07/2015 au 31/07/2025
   * - ``BAT-EQ-134``
     - Meuble frigorifique de vente performant avec groupe de production de froid intégré
     - ``CEE.BAT_EQ_134(…)``
     - ``longueur`` : ex. 20 · ``classe_energetique`` : ``'A'`` · ``type_meuble`` : ``'armoire_verticale'``
     - en vigueur, du 29/12/2021 au 31/12/2028
   * - ``BAT-EQ-135``
     - Dispositif performant d’alimentation sans interruption
     - ``CEE.BAT_EQ_135(…)``
     - ``puissance_nominale`` : ex. 150
     - en vigueur, du 31/08/2024 au 31/07/2029
   * - ``BAT-SE-103``
     - Réglage des organes d’équilibrage d’une installation de chauffage à eau chaude
     - ``CEE.BAT_SE_103(…)``
     - ``surface`` : ex. 400 · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3``
     - en vigueur depuis le 22/12/2015, sans fin connue
   * - ``BAT-SE-104``
     - Contrat de performance énergétique Services (CPE Services) Chauffage
     - ``CEE.BAT_SE_104(…)``
     - ``surface`` : ex. 400 · ``duree_garantie`` : ex. 3 (>= 2) · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``postes`` : ``'climatisation'`` · ``secteur_activite`` : ``'bureaux'``
     - **supprimée le 29/10/2026**, ouverte depuis le 31/07/2019
   * - ``BAT-SE-105``
     - Abaissement de la température de retour vers un réseau de chaleur
     - ``CEE.BAT_SE_105(…)``
     - ``surface`` : ex. 400 · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``secteur_activite`` : ``'bureaux'``
     - en vigueur depuis le 10/01/2020, sans fin connue
   * - ``BAT-TH-102``
     - Chaudière collective haute performance énergétique
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2015 au 31/12/2024
   * - ``BAT-TH-103``
     - Plancher chauffant hydraulique à basse température
     - ``CEE.BAT_TH_103(…)``
     - ``surface`` : ex. 400 · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``secteur_activite`` : ``'bureaux'``
     - en vigueur depuis le 31/07/2015, sans fin connue
   * - ``BAT-TH-104``
     - Robinet thermostatique
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2015 au 31/07/2025
   * - ``BAT-TH-105``
     - Radiateur basse température pour un chauffage central
     - ``CEE.BAT_TH_105(…)``
     - ``surface`` : ex. 400 · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``secteur_activite`` : ``'bureaux'``
     - en vigueur depuis le 29/06/2015, sans fin connue
   * - ``BAT-TH-106``
     - Isolation d’un réseau hydraulique de chauffage
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 29/06/2015 au 31/03/2018
   * - ``BAT-TH-108``
     - Système de régulation par programmation d’intermittence
     - ``CEE.BAT_TH_108(…)``
     - ``surface`` : ex. 400 (<= 10 000) · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``secteur_activite`` : ``'bureaux'`` · ``energie_chauffage`` : ``'combustible'``
     - en vigueur depuis le 02/06/2016, sans fin connue
   * - ``BAT-TH-109``
     - Optimiseur de relance en chauffage collectif comprenant une fonction auto-adaptative
     - ``CEE.BAT_TH_109(…)``
     - ``surface`` : ex. 400 · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``secteur_activite`` : ``'bureaux'``
     - en vigueur, du 02/06/2016 au 30/06/2028
   * - ``BAT-TH-110``
     - Récupérateur de chaleur à condensation
     - ``CEE.BAT_TH_110(…)``
     - ``surface`` : ex. 400 (<= 10 000) · ``usage`` : ``'chauffage'`` · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``secteur_activite`` : ``'bureaux'`` · ``coefficient_r`` : ex. 0.8 (<= 1 ; < 1) · ``puissance_equipee`` : laissé vide dans l'exemple · ``puissance_chaufferie`` : laissé vide dans l'exemple
     - en vigueur depuis le 20/03/2015, sans fin connue
   * - ``BAT-TH-111``
     - Chauffe-eau solaire collectif (France métropolitaine)
     - ``CEE.BAT_TH_111(…)``
     - ``besoin_annuel`` : ex. 100000 · ``taux_couverture`` : ex. 50 · ``production_solaire_utile`` : laissé vide dans l'exemple
     - en vigueur depuis le 31/07/2015, sans fin connue
   * - ``BAT-TH-112``
     - Système de variation électronique de vitesse sur un moteur asynchrone
     - ``CEE.BAT_TH_112(…)``
     - ``puissance_nominale`` : ex. 100 · ``application`` : ``'climatisation'``
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``BAT-TH-113``
     - Pompe à chaleur de type air/eau ou eau/eau
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2015 au 31/12/2025
   * - ``BAT-TH-115``
     - Climatiseur performant (France d'outre mer)
     - ``CEE.BAT_TH_115(…)``
     - ``secteur_activite`` : ``'bureaux'`` · ``classe_energetique`` : ``'A'`` · ``puissance_frigorifique`` : ex. 8.21 · ``puissance_btu`` : laissé vide dans l'exemple
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``BAT-TH-116``
     - Système de gestion technique du bâtiment pour le chauffage, l’eau chaude sanitaire, le refroidissement / climatisation, l’éclairage et les auxiliaires
     - ``CEE.BAT_TH_116(…)``
     - ``surfaces`` : ex. {'chauffage': 400} · ``classe`` : ``'A'`` · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``secteur_activite`` : ``'bureaux'``
     - en vigueur, du 20/03/2015 au 31/12/2029
   * - ``BAT-TH-119``
     - Isolation d’un réseau hydraulique d’eau chaude sanitaire
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 29/06/2015 au 31/03/2018
   * - ``BAT-TH-121``
     - Chauffe-eau solaire (France d'outre mer)
     - ``CEE.BAT_TH_121(…)``
     - ``besoin_annuel`` : ex. 100000 · ``taux_couverture`` : ex. 60 · ``type_chauffe_eau`` : ``'collectif_centralise'``
     - en vigueur depuis le 01/01/2015, sans fin connue
   * - ``BAT-TH-122``
     - Programmateur d’intermittence pour la climatisation (France d’outre-mer)
     - ``CEE.BAT_TH_122(…)``
     - ``surface`` : ex. 400 (< 10 000) · ``secteur_activite`` : ``'bureaux'``
     - en vigueur depuis le 02/06/2016, sans fin connue
   * - ``BAT-TH-125``
     - Ventilation mécanique simple flux à débit d’air constant ou modulé
     - ``CEE.BAT_TH_125(…)``
     - ``surface`` : ex. 400 · ``type_ventilation`` : ``'debit_constant'`` · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``secteur_activite`` : ``'bureaux'``
     - en vigueur depuis le 31/07/2015, sans fin connue
   * - ``BAT-TH-126``
     - Ventilation mécanique double flux avec échangeur à débit d’air constant ou modulé
     - ``CEE.BAT_TH_126(…)``
     - ``surface`` : ex. 400 · ``type_ventilation`` : ``'debit_constant'`` · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``secteur_activite`` : ``'bureaux'``
     - en vigueur depuis le 31/07/2015, sans fin connue
   * - ``BAT-TH-127``
     - Raccordement d'un bâtiment tertiaire à un réseau de chaleur
     - ``CEE.BAT_TH_127(…)``
     - ``surface`` : ex. 400 · ``puissance_souscrite`` : ex. 100 · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``secteur_activite`` : ``'bureaux'`` · ``usage`` : ``'chauffage'``
     - en vigueur, du 31/07/2015 au 31/12/2030
   * - ``BAT-TH-134``
     - Système de régulation sur un groupe de production de froid permettant d’avoir une haute pression flottante (France métropolitaine)
     - ``CEE.BAT_TH_134(…)``
     - ``puissance_nominale`` : ex. 100 · ``application`` : ``'climatisation_confort'`` · ``condensation`` : ``'atmosphere'`` · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur depuis le 02/06/2016, sans fin connue
   * - ``BAT-TH-135``
     - Système de régulation sur un groupe de production de froid permettant d’avoir une haute pression flottante (France d’outre-mer)
     - ``CEE.BAT_TH_135(…)``
     - ``puissance_nominale`` : ex. 100 · ``application`` : ``'climatisation_confort'``
     - en vigueur depuis le 26/07/2017, sans fin connue
   * - ``BAT-TH-139``
     - Système de récupération de chaleur sur un groupe de production de froid
     - ``CEE.BAT_TH_139(…)``
     - ``duree_annuelle`` : ex. 2000 · ``puissance_recuperee`` : ex. 100 · ``puissance_compresseurs`` : ex. 300 · ``puissance_deja_recuperee`` : ex. 0
     - en vigueur depuis le 29/06/2015, sans fin connue
   * - ``BAT-TH-140``
     - Pompe à chaleur à absorption de type air/eau ou eau/eau
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/01/2015 au 31/08/2025
   * - ``BAT-TH-141``
     - Pompe à chaleur à moteur gaz de type air/eau
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 20/03/2015 au 31/08/2025
   * - ``BAT-TH-142``
     - Système de déstratification d’air
     - ``CEE.BAT_TH_142(…)``
     - ``zone`` : ``'H2'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``puissance_convectif`` : ex. 120 · ``puissance_radiatif`` : ex. 40 · ``hauteur`` et ``type_batiment`` (``'sport_transport'``, ``'commerce_spectacle_loisirs_culte'``) : engagements avant le 01/08/2025 seulement
     - en vigueur, du 22/12/2015 au 31/07/2030
   * - ``BAT-TH-143``
     - Ventilo-convecteurs haute performance
     - ``CEE.BAT_TH_143(…)``
     - ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``secteur_activite`` : ``'bureaux_restauration_commerces'`` · ``surface_chauffee`` : ex. 400 (> 0) · ``surface_rafraichie`` : ex. 400 (> 0)
     - en vigueur depuis le 29/06/2015, sans fin connue
   * - ``BAT-TH-145``
     - Système de régulation sur un groupe de production de froid permettant d’avoir une basse pression flottante (France métropolitaine)
     - ``CEE.BAT_TH_145(…)``
     - ``puissance_nominale`` : ex. 100 · ``application`` : ``'climatisation_confort'``
     - en vigueur depuis le 20/10/2016, sans fin connue
   * - ``BAT-TH-146``
     - Isolation d’un réseau hydraulique de chauffage ou d’eau chaude sanitaire
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/04/2018 au 31/07/2025
   * - ``BAT-TH-153``
     - Système de confinement des allées froides et allées chaudes dans un Data Center
     - ``CEE.BAT_TH_153(…)``
     - ``delta_t`` : ex. 10 · ``puissance_nominale`` : ex. 100
     - en vigueur depuis le 06/12/2018, sans fin connue
   * - ``BAT-TH-154``
     - Récupération instantanée de chaleur sur eaux grises
     - ``CEE.BAT_TH_154(…)``
     - ``nombre_unites`` : ex. 10 · ``efficacite`` : ex. 0.8 · ``debits`` : ``'egaux'`` · ``usage`` : ``'hotellerie'`` · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69
     - en vigueur depuis le 06/12/2018, sans fin connue
   * - ``BAT-TH-155``
     - Isolation de points singuliers d’un réseau
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 06/12/2018 au 31/07/2025
   * - ``BAT-TH-156``
     - Freecooling par eau de refroidissement en substitution d'un groupe froid pour la climatisation
     - ``CEE.BAT_TH_156(…)``
     - ``puissance_compresseurs`` : ex. 300 · ``temperature_consigne`` : ex. 16 · ``zone`` : ``"H1"``, ``"H2"``, ``"H3"`` · ``departement`` : ex. 69 · ``secteur`` : ``'hors_datacenter'``
     - en vigueur depuis le 31/07/2019, sans fin connue
   * - ``BAT-TH-157``
     - Chaudière biomasse collective
     - ``CEE.BAT_TH_157(…)``
     - ``chaleur_utile`` : ex. 100000 · ``puissance_chaudiere`` : ex. 500
     - en vigueur, du 04/05/2020 au 31/03/2028
   * - ``BAT-TH-158``
     - Pompe à chaleur réversible de type air/air
     - ``CEE.BAT_TH_158(…)``
     - ``surface`` : ex. 400 · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``secteur_activite`` : ``'bureaux'`` · ``puissance_calorifique`` : ex. 100 · ``rooftop`` : ex. False
     - en vigueur, du 29/12/2021 au 31/12/2029
   * - ``BAT-TH-159``
     - Raccordement d’un bâtiment tertiaire à un réseau de froid
     - ``CEE.BAT_TH_159(…)``
     - ``puissance_thermique`` : ex. 100 · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``secteur_activite`` : ``'bureaux'``
     - en vigueur depuis le 29/12/2021, sans fin connue
   * - ``BAT-TH-160``
     - Vannes de régulation étanches à servomoteurs économes (France métropolitaine)
     - —
     - **abrogée** : aucun calcul codé
     - abrogée, du 01/10/2023 au 31/08/2024
   * - ``BAT-TH-161``
     - Maintien en température des groupes électrogènes de secours par pompe à chaleur de type air/eau
     - ``CEE.BAT_TH_161(…)``
     - ``puissance_nominale`` : ex. 900 · ``nombre_groupes`` : ex. 2
     - en vigueur, du 31/08/2024 au 31/07/2029
   * - ``BAT-TH-162``
     - Système géothermique
     - ``CEE.BAT_TH_162(…)``
     - ``surface`` : ex. 400 · ``puissance_thermique`` : ex. 100 · ``usage`` : ``'chauffage'`` · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``secteur_activite`` : ``'bureaux'`` · ``etas`` : ex. 130 · ``cop`` : laissé vide dans l'exemple · ``puissance_chaufferie`` : ex. 300 · ``coefficient_r`` : laissé vide dans l'exemple
     - en vigueur, du 01/01/2026 au 31/12/2030
   * - ``BAT-TH-163``
     - Pompe à chaleur collective de type air/eau
     - ``CEE.BAT_TH_163(…)``
     - ``surface`` : ex. 400 · ``puissance_thermique`` : ex. 100 · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``secteur_activite`` : ``'bureaux'`` · ``etas`` : ex. 130 · ``cop`` : laissé vide dans l'exemple · ``puissance_chaufferie`` : ex. 300 · ``coefficient_r`` : laissé vide dans l'exemple
     - en vigueur, du 01/01/2026 au 31/12/2030
   * - ``BAT-TH-164``
     - Pompe à chaleur collective de type eau/eau ou eau glycolée/eau
     - ``CEE.BAT_TH_164(…)``
     - ``surface`` : ex. 400 · ``puissance_thermique`` : ex. 100 · ``zone`` : ``'H1'`` · ``departement`` : numéro (69) ou code (``"2A"``) — cf. ``CEE.H1/H2/H3`` · ``secteur_activite`` : ``'bureaux'`` · ``etas`` : ex. 130 · ``cop`` : laissé vide dans l'exemple · ``puissance_chaufferie`` : ex. 300 · ``coefficient_r`` : laissé vide dans l'exemple
     - en vigueur, du 01/01/2026 au 31/12/2030

BAT-EN-101 : isolation d'une toiture
------------------------------------

Isolation de 400 m² de toiture d'un établissement de santé en zone H1 (BAT-EN-101) :

.. code-block:: python

   from CEE.CEE import calcul_CEE

   def mwh(kwh):
       return f"{kwh / 1000:,.1f} MWh cumac".replace(",", " ")

   print(mwh(calcul_CEE("BAT-EN-101", date_engagement="2026-09-28",
                        surface=400, zone="H1", secteur_activite="sante")))

Sortie réelle :

.. code-block:: text

   1 248.0 MWh cumac

Déstratification d'air
----------------------

Local chauffé par 120 kW convectifs et 40 kW radiants, zone H2 (BAT-TH-142) :

.. code-block:: python

   print(mwh(calcul_CEE("BAT-TH-142", date_engagement="2026-09-28", zone="H2",
                        puissance_convectif=120, puissance_radiatif=40)))

Sortie réelle :

.. code-block:: text

   604.0 MWh cumac

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 25 45 30

   * - Paramètre
     - Rôle
     - Valeurs
   * - ``surface``
     - surface d'isolant
     - m²
   * - ``zone`` / ``departement``
     - zone climatique
     - ``"H1"``…``"H3"`` ou numéro
   * - ``secteur_activite``
     - secteur du bâtiment
     - ``"bureaux"``, ``"enseignement"``, ``"commerces"``, ``"hotellerie_restauration"``, ``"sante"``, ``"autres"``

.. code-block:: python

   # variante : mêmes 400 m² sur des bureaux
   print(mwh(calcul_CEE("BAT-EN-101", date_engagement="2026-09-28",
                        surface=400, zone="H1", secteur_activite="bureaux")))

Sortie réelle :

.. code-block:: text

   624.0 MWh cumac

Gestion technique du bâtiment (BAT-TH-116)
------------------------------------------

.. warning::

   Pour l'usage ``ecs``, la bibliothèque applique un barème remplacé avant son entrée en
   vigueur. Seuls les bureaux sont justes. Les autres usages sont exacts. Calculez l'ECS
   avec la table ci-dessous.

La fiche A62.6 a été publiée deux fois sous le même numéro : le 30 août 2024, puis le
16 novembre 2024 avec une colonne ECS corrigée (arrêté du 24 octobre 2024, article 1er).
La seconde rédaction est celle qui s'applique depuis le 1er janvier 2025.

Hôtel de 1 000 m² en zone H1, système de classe A, chauffage et ECS :

.. code-block:: python

   # kWh cumac/m², rédaction du 16 novembre 2024
   ECS_116 = {"A": {"bureaux": 15, "enseignement": 30, "commerces": 32, "hotellerie_restauration": 87, "sante": 82},
              "B": {"bureaux": 7, "enseignement": 13, "commerces": 14, "hotellerie_restauration": 40, "sante": 38}}
   ZONE_116 = {"H1": 1.1, "H2": 0.9, "H3": 0.6}

   def gtb(surfaces, classe, zone, secteur_activite):
       """BAT-TH-116 avec la colonne ECS en vigueur (kWh cumac)."""
       autres = {u: s for u, s in surfaces.items() if u != "ecs"}
       total = ECS_116[classe][secteur_activite] * ZONE_116[zone] * surfaces.get("ecs", 0)
       if autres:
           total += calcul_CEE("BAT-TH-116", date_engagement="2026-09-28", surfaces=autres,
                               classe=classe, zone=zone, secteur_activite=secteur_activite)
       return total

   hotel = dict(surfaces={"chauffage": 1000, "ecs": 1000}, classe="A", zone="H1",
                secteur_activite="hotellerie_restauration")
   print("bibliothèque :", mwh(calcul_CEE("BAT-TH-116", date_engagement="2026-09-28", **hotel)))
   print("fiche en vigueur :", mwh(gtb(**hotel)))

Sortie réelle :

.. code-block:: text

   bibliothèque : 475.2 MWh cumac
   fiche en vigueur : 535.7 MWh cumac

Pièges
------

.. code-block:: python

   ref = dict(date_engagement="2026-09-28")

   # 1. un taux se saisit en %, une efficacité en fraction
   for T in (50, 0.5):
       print("BAT-TH-111, taux_couverture =", T, "->", mwh(calcul_CEE("BAT-TH-111", besoin_annuel=100000, taux_couverture=T, **ref)))
   # 2. pompe à chaleur : le facteur R saute à 40 % de la chaufferie
   for P in (119, 120):
       print("BAT-TH-163,", P, "kW sur 300 ->", mwh(calcul_CEE("BAT-TH-163", surface=400, puissance_thermique=P, zone="H1",
             secteur_activite="bureaux", etas=130, puissance_chaufferie=300, **ref)))
   # 3. cas refusés
   for fiche, p in (("BAT-TH-154", dict(nombre_unites=10, efficacite=80, debits="egaux", usage="hotellerie", zone="H1")),
                    ("BAT-TH-121", dict(besoin_annuel=100000, taux_couverture=0.6, type_chauffe_eau="individuel")),
                    ("BAT-EN-101", dict(surface=400, zone="H1", secteur_activite="bureau"))):
       try:
           calcul_CEE(fiche, **p, **ref)
       except ValueError as e:
           print("refusé :", e)

Sortie réelle :

.. code-block:: text

   BAT-TH-111, taux_couverture = 50 -> 980.0 MWh cumac
   BAT-TH-111, taux_couverture = 0.5 -> 9.8 MWh cumac
   BAT-TH-163, 119 kW sur 300 -> 228.5 MWh cumac
   BAT-TH-163, 120 kW sur 300 -> 576.0 MWh cumac
   refusé : BAT-TH-154 : efficacite = 80 > 1 ; l'exprimer en fraction (35 % -> 0,35).
   refusé : BAT-TH-121 : taux_couverture = 0.6 hors de ]50 ; 100] %.
   refusé : BAT-EN-101 : secteur_activite = 'bureau' inconnu. Valeurs admises : 'bureaux', 'enseignement', 'commerces', 'hotellerie_restauration', 'sante', 'autres'.

1. **BAT-TH-111 accepte 0,5 pour 50 %** et rend un volume 100 fois trop petit. Saisissez
   ``taux_couverture`` en pourcentage, ou donnez ``production_solaire_utile`` en kWh/an.
2. **Facteur R.** Sous 40 % de la puissance de la chaufferie (BAT-TH-162, 163, 164), R est
   le rapport des puissances ; à partir de 40 %, R = 1. Pour BAT-TH-110, le seuil est d'un
   tiers.
3. **Les noms de secteur changent d'une fiche à l'autre** : ``"commerces"`` pour
   BAT-EN-101, ``"commerce"`` pour BAT-EN-106. Le message d'erreur liste les valeurs admises.

Contrôle sur les fiches officielles
-----------------------------------

Ce bloc recopie les montants de la section 5 des fiches officielles et les compare au
calcul. Il n'est utile que pour vérifier la bibliothèque, par exemple après une mise à
jour.

.. code-block:: python

   from itertools import product

   Z = ["H1", "H2", "H3"]
   SECTEURS = ["bureaux", "enseignement", "commerces", "hotellerie_restauration", "sante", "autres"]
   cas = []                         # (fiche, paramètres, kWh cumac de la fiche officielle)
   def ajoute(fiche, montant, taille="surface", **p):
       cas.append((fiche, {taille: 100, **p}, montant * 100))

   # montant par zone × facteur du secteur
   for f, zones, facteurs in (
           ("BAT-EN-101", (2600, 2100, 1400), (.6, .6, .6, .7, 1.2, .6)),
           ("BAT-EN-103", (5200, 4200, 2800), (.6, .6, .6, .7, 1.2, .6)),
           ("BAT-EN-104", (5300, 4300, 2900), (.6, .6, .6, .7, 1.3, .6)),
           ("BAT-EN-113", (5900, 4800, 3200), (.6, .6, .6, .7, 1.3, .6)),
           ("BAT-SE-105", (130, 110, 72), (1.2, .8, .9, 1.3, 1, .8)),
           ("BAT-TH-103", (210, 170, 110), (1.2, .8, .9, 1.3, .9, .8)),
           ("BAT-TH-105", (56, 46, 31), (1.2, .8, .9, 1.3, 1, .8))):
       for (z, m), (s, k) in product(zip(Z, zones), zip(SECTEURS, facteurs)):
           ajoute(f, m * k, zone=z, secteur_activite=s)
   for f, elec, comb in (("BAT-EN-102", (3000, 2500, 1600), (4800, 3900, 2600)),
                         ("BAT-EN-107", (1800, 1500, 1000), (2800, 2300, 1500))):
       for (e, ms), (s, k) in product((("electricite", elec), ("combustible", comb)),
                                      zip(SECTEURS, (.6, .6, .6, .7, 1.3, .6))):
           for z, m in zip(Z, ms):
               ajoute(f, m * k, zone=z, secteur_activite=s, energie_chauffage=e)
   CLIM = ["bureaux", "commerce", "hotellerie", "enseignement", "sante", "autres"]
   for f, ex, neuf in (("BAT-EN-106", (1400, 1800, 2800, 1600, 2500, 1400), (1000, 1300, 2000, 1100, 1800, 1000)),
                       ("BAT-EN-108", (920, 760, 1400, 810, 1300, 760), (660, 540, 1000, 580, 960, 540))):
       for s, a, b in zip(CLIM, ex, neuf):
           ajoute(f, a, secteur_activite=s, batiment="existant")
           ajoute(f, b, secteur_activite=s, batiment="neuf")
   for s, a, b in zip(("bureaux", "commerces", "hotellerie", "enseignement", "sante"),
                      (1200, 1300, 2100, 1300, 2000), (860, 950, 1600, 900, 1400)):
       ajoute("BAT-EN-109", a, secteur_activite=s, batiment="existant", territoire="martinique")
       ajoute("BAT-EN-109", b, secteur_activite=s, batiment="neuf", territoire="reunion")
   for fs, ex, bc, autres in ((.4, 1100, 330, 760), (.25, 1600, 640, 1100)):
       ajoute("BAT-EN-110", ex, facteur_solaire=fs, batiment="existant")
       ajoute("BAT-EN-110", bc, facteur_solaire=fs, batiment="neuf", secteur_activite="bureaux", territoire="martinique")
       ajoute("BAT-EN-110", autres, facteur_solaire=fs, batiment="neuf", secteur_activite="bureaux", territoire="reunion")
   for s, ms in zip(SECTEURS, ((3300, 2800, 2100), (4000, 3500, 2500), (3300, 2900, 2100),
                               (3700, 3200, 2300), (6600, 5500, 3900), (3300, 2800, 2100))):
       for z, m in zip(Z, ms):
           ajoute("BAT-EN-111", m, zone=z, secteur_activite=s)
   for f, ms in (("BAT-EN-112", (160, 170, 270)), ("BAT-SE-103", (120, 100, 67))):
       for z, m in zip(Z, ms):
           ajoute(f, m, zone=z)

   # équipements et froid
   PN = "puissance_nominale"
   ajoute("BAT-EQ-117", 7300, "puissance_positive", cas=1)
   ajoute("BAT-EQ-117", 8400, "puissance_negative", cas=2)
   for o, sans, avec in (("0", 8500, 12500), ("1", 10300, 14100), ("1bis", 10300, 14100), ("2", 12700, 16300)):
       ajoute("BAT-EQ-117", sans, "puissance_positive", cas=3, option=o, regime_sature=False)
       ajoute("BAT-EQ-117", avec, "puissance_positive", cas=3, option=o, regime_sature=True)
   for a, m123, m112 in (("chauffage_pompage", 13700, 9600), ("ventilation", 16300, 11400),
                         ("refrigeration", 8000, 3900), ("climatisation", 2000, 990), ("autres", 2000, 990)):
       ajoute("BAT-EQ-123", m123, PN, application=a)
       ajoute("BAT-TH-112", m112, PN, application=a)
   ajoute("BAT-EQ-124", 25600, "longueur")
   for t, m in (("simple", 6700), ("double", 8200), ("combine", 4600)):
       ajoute("BAT-EQ-125", m, "longueur", type_meuble=t)
   for z, c, a in zip(Z, (9500, 10800, 16000), (3400, 4000, 6400)):
       ajoute("BAT-EQ-129", c, zone=z, secteur_activite="commerces")
       ajoute("BAT-EQ-129", a, zone=z, secteur_activite="autres")
   FROID = ["climatisation_confort", "climatisation_datacenter", "refrigeration"]
   serie = ((580, 2300, 1600), (790, 3100, 2200), (1000, 3900, 2800), (1200, 4800, 3400), (1500, 5800, 4000),
            (1700, 6800, 4700), (2000, 7800, 5300), (2300, 8900, 6000), (2600, 10100, 6800), (2900, 11300, 7500),
            (3200, 12600, 8300), (3600, 14000, 9100), (4000, 15500, 10000))
   for t, haut, lignes in (("eau", 8, ((500, 1900, 1300), (770, 3000, 2000), (1100, 4100, 2700))),
                           ("air_sec", 12, serie), ("evaporatif", 22, serie)):
       for k, ligne in enumerate(lignes):
           for a, m in zip(FROID, ligne):
               ajoute("BAT-EQ-130", m, PN, systeme=t, delta_t=haut - k, application=a)
   for (s, k), (l, kz) in product((("commerce", 1), ("bureaux", .75), ("autres", .6)), (("metropole", 1), ("outre_mer", 1.5))):
       ajoute("BAT-EQ-131", 28500 * k * kz, secteur_activite=s, localisation=l)
   for c, ms in zip("DCBA", ((22600, 6300, 18400, 9900), (31000, 8700, 30800, 14700),
                             (38200, 10500, 41200, 18800), (43800, 12100, 49400, 21900))):
       for t, m in zip(("armoire_verticale", "armoire_horizontale", "congelateur_vertical", "congelateur_horizontal"), ms):
           ajoute("BAT-EQ-134", m, "longueur", classe_energetique=c, type_meuble=t)
   for p, m in ((101, 3100), (200, 3100), (201, 2500)):
       cas.append(("BAT-EQ-135", {PN: p}, m * p))
   for a, ms in zip(FROID, (((2000, 670), (1800, 480), (1600, 290)), ((22800, 14500), (20500, 13900), (20200, 11300)),
                            ((19100, 13400), (17000, 12800), (16400, 10500)))):
       for z, (atm, eau) in zip(Z, ms):
           ajoute("BAT-TH-134", atm, PN, application=a, condensation="atmosphere", zone=z)
           ajoute("BAT-TH-134", eau, PN, application=a, condensation="eau", zone=z)
   for a, m in zip(FROID, (2500, 4700, 2700)):
       ajoute("BAT-TH-135", m, PN, application=a)
   ajoute("BAT-TH-145", 3600, PN, application="refrigeration")
   ajoute("BAT-TH-145", 310, PN, application="climatisation_confort")

   # services, régulation, gestion technique
   F_SE104 = {"eau_chaude_sanitaire": (.06, .14, .16, .38, .32, .52), "climatisation": (.28, .02, .25, .26, .13, .13),
              "electricite_specifique": (.78, .20, .82, 1.09, .32, .41)}
   durees = ((23, 19, 13), (34, 28, 18), (44, 36, 24), (54, 44, 30), (64, 52, 35), (73, 60, 40), (82, 67, 45), (90, 74, 49), (99, 81, 54))
   for (an, ms), i in product(enumerate(durees, 2), range(3)):
       ajoute("BAT-SE-104", ms[i], duree_garantie=an, zone=Z[i])
   for poste, fs in F_SE104.items():
       for s, k in zip(SECTEURS[:5] + ["sport_loisirs_culture"], fs):
           ajoute("BAT-SE-104", 23 * (1 + k), duree_garantie=2, zone="H1", postes=poste, secteur_activite=s)
   KZ = dict(zip(Z, (1.1, .9, .6)))
   for z, (s, comb, elec, m109) in product(Z, zip(SECTEURS, (66, 43, 47, 78, 54, 43), (37, 24, 27, 29, 31, 24), (69, 43, 55, 82, 53, 43))):
       ajoute("BAT-TH-108", comb * KZ[z], zone=z, secteur_activite=s, energie_chauffage="combustible")
       ajoute("BAT-TH-108", elec * KZ[z], zone=z, secteur_activite=s, energie_chauffage="electricite")
       ajoute("BAT-TH-109", m109 * KZ[z], zone=z, secteur_activite=s)
   for s, m in zip(CLIM, (560, 180, 340, 460, 210, 180)):
       ajoute("BAT-TH-122", m, secteur_activite=s)
   USAGES = ["chauffage", "refroidissement", "ecs", "eclairage", "auxiliaire"]
   GTB = {"A": ((360, 233, 15, 184, 19), (170, 60, 30, 46, 6), (520, 150, 32, None, 6), (400, 60, 87, 65, 6), (150, 60, 82, None, 19)),
          "B": ((240, 97, 7, 90, 8), (100, 23, 13, 21, 3), (250, 44, 14, None, 3), (200, 23, 40, 30, 3), (90, 23, 38, None, 9))}
   for c, z in product("AB", Z):
       for s, ligne in zip(SECTEURS, GTB[c]):
           for u, m in zip(USAGES, ligne):
               if m:
                   cas.append(("BAT-TH-116", dict(surfaces={u: 100}, classe=c, zone=z, secteur_activite=s), m * KZ[z] * 100))

   # chauffage, eau chaude, ventilation
   for u, zones, facteurs in (("chauffage", (150, 130, 80), (1.2, .8, .9, 1.4, 1, .8)),
                              ("chauffage_ecs", (190, 160, 120), (1.1, .7, .8, 1.6, 1.1, .7))):
       for (z, m), (s, k) in product(zip(Z, zones), zip(SECTEURS, facteurs)):
           ajoute("BAT-TH-110", m * k, usage=u, zone=z, secteur_activite=s, coefficient_r=1)
   cas.append(("BAT-TH-111", dict(besoin_annuel=1000, taux_couverture=50), 1000 * 50 * .196))
   for t, k in (("individuel", .148), ("collectif_centralise", .086)):
       cas.append(("BAT-TH-121", dict(besoin_annuel=1000, taux_couverture=60, type_chauffe_eau=t), k * 1000 * 60))
       cas.append(("BAT-TH-121", dict(besoin_annuel=1000, taux_couverture=95, type_chauffe_eau=t), k * 1000 * 90))
   KW = {2.05: .58, 2.64: .75, 3.52: 1, 4.40: 1.25, 5.28: 1.5, 6.16: 1.75, 7.03: 2, 8.21: 2.33}
   for s, ms in zip(SECTEURS, ((1100, 2000, 2700, 5100), (900, 1600, 2200, 4100), (1800, 3200, 4400, 8200),
                               (1300, 2300, 3200, 5900), (2000, 3700, 5100, 9500), (900, 1600, 2200, 4100))):
       for (c, m), (p, k) in product(zip(("A", "A+", "A++", "A+++"), ms), KW.items()):
           cas.append(("BAT-TH-115", dict(secteur_activite=s, classe_energetique=c, puissance_frigorifique=p), m * k))
   VMC = ["bureaux", "enseignement", "restauration", "autres", "etablissement_sportif", "salles_250m3"]
   for f, t, zones, facteurs in (
           ("BAT-TH-125", "modulee_proportionnelle", (770, 630, 420), (.48, 1, .59, .54)),
           ("BAT-TH-125", "modulee_presence", (690, 560, 380), (.4, 1, .45, .51)),
           ("BAT-TH-125", "debit_constant", (400, 330, 220), (.4, 1, .53, .58)),
           ("BAT-TH-126", "modulee_proportionnelle", (1000, 830, 560), (.53, 1, .68, .71, .22, 1.88)),
           ("BAT-TH-126", "modulee_presence", (970, 800, 530), (.51, 1, .63, .71, .17)),
           ("BAT-TH-126", "debit_constant", (850, 700, 460), (.48, 1, .61, .71, .52, 1.44))):
       for (z, m), (s, k) in product(zip(Z, zones), zip(VMC, facteurs)):
           ajoute(f, m * k, type_ventilation=t, zone=z, secteur_activite=s)
   for p, ch, ecs in ((400, (480, 310, 370, 540, 400, 310), (510, 360, 420, 680, 540, 330)),
                      (401, (370, 240, 280, 410, 310, 240), (390, 270, 320, 520, 410, 260))):
       for z, (s, a, b) in product(Z, zip(SECTEURS, ch, ecs)):
           ajoute("BAT-TH-127", a * KZ[z], puissance_souscrite=p, zone=z, secteur_activite=s, usage="chauffage")
           ajoute("BAT-TH-127", b * KZ[z], puissance_souscrite=p, zone=z, secteur_activite=s, usage="chauffage_ecs")
   for recup, retenue in ((100, 100), (900, 2 * 300 - 50)):      # écrêtage à 2 × Pcompresseurs - Pdéjà récupérée
       cas.append(("BAT-TH-139", dict(duree_annuelle=2000, puissance_recuperee=recup, puissance_compresseurs=300,
                                      puissance_deja_recuperee=50), 2000 * 9.9 * retenue))
   for z, conv, rad in zip(Z, (3900, 4500, 4600), (1400, 1600, 1600)):
       ajoute("BAT-TH-142", conv, "puissance_convectif", zone=z)
       ajoute("BAT-TH-142", rad, "puissance_radiatif", zone=z)
   for s, ch, fr in (("sante_hebergement", (2.30, 2.35, 2.35), (2.05, 2.10, 2.05)), ("hotels_hebergements", (2.2, 2.2, 2.2), (3.10, 3.35, 2.60)),
                     ("sante_sans_hebergement", (.65, .60, .65), (0, 0, .80)), ("bureaux_restauration_commerces", (.6, .6, .6), (1.85, 1.55, .95)),
                     ("autres", (.45, .45, .40), (0, 0, 0))):
       for i, z in enumerate(Z):
           ajoute("BAT-TH-143", (65, 57, 48)[i] * ch[i], "surface_chauffee", zone=z, secteur_activite=s)
           ajoute("BAT-TH-143", (9, 13, 24)[i] * fr[i], "surface_rafraichie", zone=z, secteur_activite=s)
   cas.append(("BAT-TH-153", dict(delta_t=10, puissance_nominale=100), 1500 * 10 * 100))
   DOUCHES = {"inegaux": {"hotellerie": (13000, 12200, 10900), "etablissement_sportif": (18100, 17100, 15300), "sante": (6400, 6000, 5300),
                          "camping": (72200, 67900, 60900), "coiffure": (33300, 27100, 17900)},
              "egaux": {"hotellerie": (16500, 15500, 13800), "etablissement_sportif": (22900, 21600, 19300), "sante": (8100, 7600, 6800),
                        "camping": (91400, 86000, 77000), "coiffure": (42100, 34300, 22700),
                        "piscine_bassin_filtres": (35, 32, 27), "piscine_bassin": (11, 10, 8)}}
   for d, table in DOUCHES.items():
       for u, ms in table.items():
           for z, m in zip(Z, ms):
               ajoute("BAT-TH-154", m * .4, "nombre_unites", efficacite=.4, debits=d, usage=u, zone=z)
   for (z, ms), (s, k) in product(zip(Z, ((5100, 6400), (4200, 5900), (3000, 4700))), (("hors_datacenter", 1), ("datacenter", 4.5))):
       for T, m in ((15, ms[0]), (18, ms[1]), (20, ms[1])):
           ajoute("BAT-TH-156", m * k, "puissance_compresseurs", temperature_consigne=T, zone=z, secteur=s)
   for p, k in ((500, 4.8), (501, 3.4)):
       ajoute("BAT-TH-157", k, "chaleur_utile", puissance_chaudiere=p)
   for s, m in (("datacenter", 26000), ("cafes_hotels_restaurants", 10400), ("sante", 26000), ("enseignement_recherche", 4900),
                ("sport_loisirs_culture", 19800), ("bureaux", 7800), ("commerces", 11300), ("autres", 4900)):
       for z, k in zip(Z, (1, 1.3, 1.8)):
           ajoute("BAT-TH-159", m * k, "puissance_thermique", zone=z, secteur_activite=s)
   for p, m in ((800, 167800), (1200, 167800), (1201, 279600)):
       cas.append(("BAT-TH-161", {PN: p}, m))

   # pompes à chaleur
   PAC = dict(zip(SECTEURS, (1.2, .8, .9, .7, 1.1, .7)))
   for (s, k), (p, ms) in product(PAC.items(), (({"puissance_calorifique": 12}, (860, 760, 620)),
                                                ({"puissance_calorifique": 13}, (870, 770, 630)), ({"rooftop": True}, (660, 540, 360)))):
       for z, m in zip(Z, ms):
           ajoute("BAT-TH-158", m * k, zone=z, secteur_activite=s, **p)
   GEO = ((dict(puissance_thermique=100, etas=111), (1400, 1100, 800), (1600, 1400, 1000)),
          (dict(puissance_thermique=100, etas=126), (1500, 1200, 800), (1800, 1500, 1100)),
          (dict(puissance_thermique=100, etas=175), (1600, 1300, 900), (1900, 1600, 1200)),
          (dict(puissance_thermique=500, cop=4), (1500, 1300, 800), (1800, 1500, 1100)),
          (dict(puissance_thermique=500, cop=5), (1600, 1300, 900), (1900, 1600, 1200)))
   for (s, k), (p, ch, ecs), i in product(PAC.items(), GEO, range(3)):
       ajoute("BAT-TH-162", ch[i] * k, usage="chauffage", zone=Z[i], secteur_activite=s, coefficient_r=1, **p)
       ajoute("BAT-TH-162", ecs[i] * k, usage="chauffage_ecs", zone=Z[i], secteur_activite=s, coefficient_r=1, **p)
   AIR = ((dict(puissance_thermique=100, etas=111), (1100, 900, 600)), (dict(puissance_thermique=100, etas=126), (1200, 1000, 700)),
          (dict(puissance_thermique=100, etas=175), (1300, 1000, 700)), (dict(puissance_thermique=500, cop=3.4), (1100, 900, 600)),
          (dict(puissance_thermique=500, cop=4.5), (1200, 1000, 700)))
   for f, (s, k), (p, ms) in product(("BAT-TH-163", "BAT-TH-164"), PAC.items(), AIR):
       for z, m in zip(Z, ms):
           ajoute(f, m * k, zone=z, secteur_activite=s, coefficient_r=1, **p)

   ecarts = [(f, p, o, calcul_CEE(f, date_engagement="2026-09-28", **p)) for f, p, o in cas]
   ecarts = [(f, p, o, c) for f, p, o, c in ecarts if abs(c - o) > 1e-6 * max(o, 1)]
   print(len(cas), "montants,", len({c[0] for c in cas}), "fiches,", len(ecarts), "écarts")
   for f, p, o, c in ecarts:
       if p["zone"] == "H1":
           print(f, p["classe"], p["secteur_activite"], *p["surfaces"], f": fiche {o / 110:.0f}, calcul {c / 110:.0f} kWh cumac/m²")

Sortie réelle :

.. code-block:: text

   1598 montants, 54 fiches, 24 écarts
   BAT-TH-116 A enseignement ecs : fiche 30, calcul 82 kWh cumac/m²
   BAT-TH-116 A commerces ecs : fiche 32, calcul 30 kWh cumac/m²
   BAT-TH-116 A hotellerie_restauration ecs : fiche 87, calcul 32 kWh cumac/m²
   BAT-TH-116 A sante ecs : fiche 82, calcul 87 kWh cumac/m²
   BAT-TH-116 B enseignement ecs : fiche 13, calcul 38 kWh cumac/m²
   BAT-TH-116 B commerces ecs : fiche 14, calcul 13 kWh cumac/m²
   BAT-TH-116 B hotellerie_restauration ecs : fiche 40, calcul 14 kWh cumac/m²
   BAT-TH-116 B sante ecs : fiche 38, calcul 40 kWh cumac/m²

.. admonition:: Validation : 1 598 montants des fiches officielles
   :class: validation

   **Source** : section 5 (« Montant de certificats en kWh cumac ») des 54 fiches
   d'opérations standardisées du secteur tertiaire, relues. Copies publiées par l'ADEME
   (calculateur-cee.ademe.fr) ; BAT-TH-127 vA79.5 : Journal officiel du 30 décembre 2025 ;
   BAT-TH-116 : Journal officiel des 30 août et 16 novembre 2024.
   **Montage** : section « Contrôle sur les fiches officielles » (code exécuté),
   engagement au 28/09/2026.

   .. list-table::
      :header-rows: 1
      :widths: 46 18 18 18

      * - Contrôle
        - Publié
        - Modèle
        - Écart
      * - BAT-EN-101, santé, H1 (kWh cumac/m²)
        - 2 600 × 1,2
        - 3 120
        - 0
      * - BAT-TH-127, bureaux, H1, chauffage, ≤ 400 kW
        - 480 × 1,1
        - 528
        - 0
      * - BAT-TH-116 A, hôtellerie, ECS, avant facteur de zone
        - 87
        - 32
        - −63 %
      * - BAT-TH-116 A, enseignement, ECS, avant facteur de zone
        - 30
        - 82
        - +173 %
      * - 53 autres fiches
        - 1 460 montants
        - 1 460 identiques
        - 0

   **Ce que disent les chiffres.** Les 24 écarts sont tous dans la colonne ECS de
   BAT-TH-116 : quatre secteurs, deux classes, trois zones. Le code suit la rédaction du
   30 août 2024, remplacée le 16 novembre 2024.

   **Conclusion.** Montants validés à cette date pour 53 fiches. BAT-TH-116 est validée
   hors ECS ; pour l'ECS, utilisez ``gtb``. L'éligibilité et les anciennes versions ne sont
   pas contrôlées ici, ni les 15 fiches modifiées le 28/11/2026
   (:ref:`cee_fiches_modifiees_2026`).
