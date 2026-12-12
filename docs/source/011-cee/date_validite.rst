.. _cee_date_validite:

==============================
Date d'engagement et validité
==============================

Une fiche ne couvre que les opérations **engagées** pendant sa période de
validité. La date qui fait foi est la **date d'engagement** : acceptation du
devis ou signature du bon de commande. Hors de cette période, l'opération ne
donne droit à aucun certificat, et le calcul rend **0 MWh cumac** avec une
alerte ``FicheNonApplicableWarning``.

Les dates de début et de fin des 277 fiches publiées depuis le 01/01/2015
(en vigueur **et** supprimées) viennent des sources officielles : page du
ministère, catalogue des fiches, texte de chaque fiche et Journal officiel.
Une fin ``None`` signifie qu'aucune fin n'est connue : la fiche vaut sans
limite.

La fiche IND-UT-136 (systèmes moto-régulés) est abrogée au 01/08/2025. La veille, elle s'applique ; le jour même, non :

.. code-block:: python

   from CEE.CEE import calcul_CEE

   def mwh(kwh):
       return f"{kwh / 1000:,.1f} MWh cumac".replace(",", " ")

   import warnings
   from CEE.validite import validite_fiche

   for date in ("2025-07-31", "2025-08-01"):
       v = validite_fiche("IND-UT-136", date)
       print(date, v["statut"], v["date_fin"])

Sortie réelle :

.. code-block:: text

   2025-07-31 applicable 2025-07-31
   2025-08-01 abrogee 2025-07-31

Calcul hors période
-------------------

Le calcul rend 0 et l'alerte dit pourquoi :

.. code-block:: python

   with warnings.catch_warnings(record=True) as alertes:
       warnings.simplefilter("always")
       kwh = calcul_CEE("IND-UT-136", date_engagement="2025-08-01",
                        fonctionnement="3*8h_ArrWE", Equipement_type="fan",
                        puissance_nominale=100)
   print(kwh)
   print(alertes[0].message)

Sortie réelle :

.. code-block:: text

   0.0
   la fiche IND-UT-136 (Systèmes moto-régulés) n'est plus applicable au 01/08/2025 : elle couvre les opérations engagées jusqu'au 31/07/2025 inclus (catalogue : « Abrogée au 01/08/2025 »). Résultat forcé à 0 MWh cumac.

Version en vigueur
------------------

Une fiche change de version (et parfois de barème) au fil des arrêtés. La version applicable dépend, elle aussi, de la date d'engagement :

.. code-block:: python

   from CEE.validite import version_en_vigueur

   for date in ("2026-08-31", "2026-09-01"):
       print(date, version_en_vigueur("BAR-TH-171", date))

Sortie réelle :

.. code-block:: text

   2026-08-31 A78-4
   2026-09-01 A82-5

Quand la bibliothèque code plusieurs barèmes, elle prend celui de la version en vigueur. Exemple : la fiche TRA-EQ-108 (wagon d'autoroute ferroviaire) double son forfait avec la version A37-6 du 01/04/2020. Si les coefficients codés ne sont pas ceux de la version en vigueur, une alerte ``VersionFicheWarning`` le signale.

Fiches applicables à une date
-----------------------------

.. code-block:: python

   from CEE.validite import fiches_applicables

   for date in ("2020-01-01", "2026-09-28"):
       print(date, len(fiches_applicables(date)), "fiches")
   print(len(fiches_applicables("2026-09-28", secteur="Industrie")),
         "en industrie au 28/09/2026")

Sortie réelle :

.. code-block:: text

   2020-01-01 199 fiches
   2026-09-28 214 fiches
   32 en industrie au 28/09/2026

.. figure:: ../images/011_cee_fiches_applicables.svg
   :alt: Nombre de fiches CEE applicables chaque mois de 2015 à 2026, total et industrie
   :align: center
   :width: 640px

   ``fiches_applicables`` au 1er de chaque mois, de janvier 2015 à décembre 2026. Le total culmine à
   232 fiches au 01/01/2025. Le 29/10/2026, 27 fiches cessent de s'appliquer (214 → 187) : il en reste
   185 au 01/12/2026, dont 26 en industrie.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 25 45 30

   * - Paramètre
     - Rôle
     - Valeurs
   * - ``date_engagement``
     - date qui fait foi
     - date, datetime, ``"AAAA-MM-JJ"``, ``"JJ/MM/AAAA"``
   * - ``date_execution``, ``date_commande``
     - synonymes de ``date_engagement`` (un seul des trois)
     - idem
   * - ``secteur``
     - filtre de ``fiches_applicables``
     - ``"Industrie"``, ``"Résidentiel"``, ``"Tertiaire"``, ``"Agriculture"``, ``"Réseaux"``, ``"Transport"``

.. code-block:: python

   # variante : même opération, date de commande au format français
   kwh = calcul_CEE("IND-UT-136", date_commande="15/07/2025",
                    fonctionnement="3*8h_ArrWE", Equipement_type="fan",
                    puissance_nominale=100)
   print(mwh(kwh))

Sortie réelle :

.. code-block:: text

   2 330.0 MWh cumac

Pièges :

* sans date, la date du jour fait foi : un calcul refait plus tard peut changer ou tomber à 0 ; toujours passer ``date_engagement`` ;
* le volume rendu est celui de la fiche **hors bonification**, sauf si ``bonification=`` est passé (voir :doc:`principe`).

.. _cee_fiches_supprimees_2026:

29 fiches supprimées à l'automne 2026
-------------------------------------

Trois arrêtés suppriment des fiches dès le lendemain de leur publication. Une opération
déjà engagée ne reste admise que si le demandeur l'a déclarée au ministère dans le délai :

.. list-table::
   :header-rows: 1
   :widths: 30 25 45

   * - Fiches
     - Supprimées le
     - Opérations encore admises
   * - 27 fiches (liste ci-dessous)
     - 29/10/2026
     - déclarées dans les 20 jours suivant le 28/10/2026 (17/11/2026)
   * - BAR-TH-168, solaire thermique
     - 04/11/2026
     - déclarées dans les 10 jours suivant le 03/11/2026 (13/11/2026)
   * - BAR-TH-159, PAC hybride
     - 25/11/2026
     - déclarées dans les 30 jours suivant le 24/11/2026 (24/12/2026), et achevées dans les
       six mois

Après ces dates, ``calcul_CEE`` rend 0 et dit pourquoi. Il faut la version 202612100005 de la
bibliothèque, ou une plus récente : les précédentes rendent un montant sans alerte.

.. code-block:: python

   import warnings
   from CEE.CEE import calcul_CEE
   from CEE.validite import validite_fiche

   SUPPRIMEES = dict.fromkeys("""
       AGRI-EQ-105 AGRI-EQ-106 BAR-EN-110 BAR-SE-105 BAR-TH-122 BAT-EN-111 BAT-SE-104
       IND-BA-114 IND-BA-117 IND-UT-104 IND-UT-105 IND-UT-118 IND-UT-130 TRA-EQ-104
       TRA-EQ-111 TRA-EQ-113 TRA-EQ-115 TRA-EQ-119 TRA-EQ-122 TRA-EQ-123 TRA-EQ-125
       TRA-SE-101 TRA-SE-102 TRA-SE-107 TRA-SE-111 TRA-SE-112 TRA-SE-113
   """.split(), "2026-10-28")                       # dernier jour d'engagement
   SUPPRIMEES.update({"BAR-TH-168": "2026-11-03", "BAR-TH-159": "2026-11-24"})

   identiques = [f for f, fin in SUPPRIMEES.items() if validite_fiche(f)["date_fin"] == fin]
   print(len(identiques), "dates de fin identiques sur", len(SUPPRIMEES))

   simulateur = dict(categorie_vehicule="M1", nb_simulateurs=3)
   for jour in ("2026-10-28", "2026-10-29"):
       with warnings.catch_warnings(record=True) as alertes:
           warnings.simplefilter("always")
           kwh = calcul_CEE("TRA-EQ-123", date_engagement=jour, **simulateur)
       print(jour, "|", round(kwh), "kWh cumac |", [a.category.__name__ for a in alertes])

Sortie réelle :

.. code-block:: text

   29 dates de fin identiques sur 29
   2026-10-28 | 262200 kWh cumac | []
   2026-10-29 | 0 kWh cumac | ['FicheNonApplicableWarning']

Le texte de l'alerte cite l'arrêté et la condition pour rester admis. Si votre opération a été
déclarée à temps, calculez-la avec sa date d'engagement réelle, antérieure à la suppression.

À la même période, AGRI-TH-108 change de barème (:ref:`cee_agri_th_108_2026`), et les
bonifications résidentielles changent pour les opérations engagées depuis le 16 novembre 2026
(:ref:`cee_bonifications_2026_11`). Celles du transport changent aussi, mais ne sont pas
codées : le calcul les refuse.

.. _cee_fiches_modifiees_2026:

15 fiches tertiaires modifiées depuis le 28 novembre 2026
---------------------------------------------------------

Un arrêté du 20 novembre 2026 (JO du 27, NOR ECOR2624789A) remplace 15 fiches : BAT-TH-103,
105, 108, 109, 110, 116, 122, 125, 126, 127, 143, 158, 162, 163 et 164.

* **Exclus** : entrepôts logistiques, réserves, entrepôts frigorifiques ou non, locaux de
  stockage. Le calcul ne connaît pas l'usage des locaux : retirez ces opérations vous-même.
* **Anciennes fiches** : elles restent valables pour les opérations d'une liste transmise au
  ministère dans les 15 jours calendaires suivant la publication, soit vers le 12/12/2026.
* **Montants non vérifiés** : les articles ont été lus dans une copie publiée par un cabinet
  d'avocats, sans les fiches annexées. La liste des 15 fiches vient de la presse spécialisée.
  Comparez au texte du Journal officiel avant de chiffrer.

La bibliothèque garde l'ancien montant et le signale :

.. code-block:: python

   MODIFIEES = ["BAT-TH-%d" % n for n in (103, 105, 108, 109, 110, 116, 122, 125, 126, 127,
                                          143, 158, 162, 163, 164)]
   for jour in ("2026-11-27", "2026-11-28"):
       concernees = [f for f in MODIFIEES if "20/11/2026" in str(validite_fiche(f, jour)["version_en_vigueur"])]
       with warnings.catch_warnings(record=True) as alertes:
           warnings.simplefilter("always")
           kwh = calcul_CEE("BAT-TH-108", date_engagement=jour, surface=400, zone="H1",
                            secteur_activite="bureaux", energie_chauffage="combustible")
       print(jour, "|", len(concernees), "fiches signalées sur", len(MODIFIEES),
             "| BAT-TH-108 :", round(kwh), "kWh cumac |", [a.category.__name__ for a in alertes])

Sortie réelle :

.. code-block:: text

   2026-11-27 | 0 fiches signalées sur 15 | BAT-TH-108 : 29040 kWh cumac | []
   2026-11-28 | 15 fiches signalées sur 15 | BAT-TH-108 : 29040 kWh cumac | ['VersionFicheWarning']

Une date de fin n'est pas une abrogation
----------------------------------------

Depuis quelques années, les fiches portent une date limite. Une fiche qui se termine en
2030 est **en vigueur** aujourd'hui : regardez ``statut``, pas la seule présence d'une
date.

.. code-block:: python

   from CEE.validite import validite_fiche

   # Dernier jour d'engagement, d'après la phrase de chaque fiche
   TEXTE = {"IND-BA-110": "2030-07-31", "IND-EN-102": "2027-04-30", "IND-UT-137": "2030-12-31",
            "IND-UT-138": "2029-12-31", "IND-UT-140": "2029-12-31", "IND-UT-141": "2031-08-31"}
   for fiche, fin in TEXTE.items():
       v = validite_fiche(fiche, "2026-09-28")
       print(fiche, v["statut"], v["date_fin"], "identique" if str(v["date_fin"]) == fin else "ÉCART")

Sortie réelle :

.. code-block:: text

   IND-BA-110 applicable 2030-07-31 identique
   IND-EN-102 applicable 2027-04-30 identique
   IND-UT-137 applicable 2030-12-31 identique
   IND-UT-138 applicable 2029-12-31 identique
   IND-UT-140 applicable 2029-12-31 identique
   IND-UT-141 applicable 2031-08-31 identique

.. admonition:: Validation : dates écrites dans les fiches
   :class: validation

   **Source** : phrase « La présente fiche s'applique aux opérations engagées avant le… »
   (ou « est abrogée à compter du… ») de six fiches industrielles, copies publiées par
   l'ADEME et, pour IND-UT-137 (version A84.3), par l'INERIS ; relues.
   **Montage** : ``validite_fiche``, bloc ci-dessus.

   .. list-table::
      :header-rows: 1

      * - Fiche
        - Texte de la fiche
        - Dernier jour rendu
      * - IND-BA-110
        - avant le 1er août 2030
        - 31/07/2030
      * - IND-EN-102
        - abrogée à compter du 1er mai 2027
        - 30/04/2027
      * - IND-UT-137
        - avant le 1er janvier 2031
        - 31/12/2030
      * - IND-UT-138, IND-UT-140
        - avant le 1er janvier 2030
        - 31/12/2029
      * - IND-UT-141
        - avant le 1er septembre 2031
        - 31/08/2031

   **Ce que disent les chiffres.** Le dernier jour d'engagement est bien la veille de la
   date écrite.

   **Conclusion.** Validé sur six fiches. Les dates de fin des 29 fiches supprimées
   à l'automne 2026 le sont aussi, plus haut. Les dates de début et les autres fiches n'ont pas
   été relues.
