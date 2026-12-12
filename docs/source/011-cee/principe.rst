.. _cee_principe:

====================
Principe du calcul
====================

Une fonction suffit : ``calcul_CEE(fiche, date_engagement=..., **paramètres)``.
Elle rend le volume de certificats en **kWh cumac**, c'est-à-dire l'économie
d'énergie cumulée et actualisée sur la durée de vie de l'équipement, telle que
la fiche officielle la forfaitise. Les paramètres portent le nom de ceux de la
fiche (puissance, surface, zone climatique…).

Un compresseur d'air basse pression de 100 kW (fiche IND-UT-120) :

.. code-block:: python

   from CEE.CEE import calcul_CEE

   def mwh(kwh):
       return f"{kwh / 1000:,.1f} MWh cumac".replace(",", " ")

   kwh = calcul_CEE("IND-UT-120", date_engagement="2026-09-28",
                    puissance_nominale=100)
   print(mwh(kwh))

Sortie réelle :

.. code-block:: text

   1 930.0 MWh cumac

.. figure:: ../images/schema_cee_principe.svg
   :alt: Chaîne du calcul CEE : fiche et date, version en vigueur, forfait, bonification, prix
   :align: center
   :width: 700px

   Chaîne du calcul pour ce compresseur. La date choisit la version de la fiche (A14-1) ; le forfait,
   multiplié par les paramètres, donne 1 930,0 MWh cumac ; une bonification facultative le modifie
   (article 4 : × 2, soit 3 860,0) ; le prix interne de 5 €/MWh cumac donne 9 650 € sans bonification.
   Les nombres sont recalculés par ``calcul_CEE`` au tracé.

Ce que rend le calcul
---------------------

``return_details=True`` rend un dictionnaire : titre officiel, volume, montant en euros, version de la fiche en vigueur à la date et date de fin de la fiche.

.. code-block:: python

   d = calcul_CEE("IND-UT-120", return_details=True, date_engagement="2026-09-28",
                  puissance_nominale=100)
   for cle in ("titre", "MWh_cumac", "euro", "version_en_vigueur",
               "date_fin_fiche", "applicable"):
       print(f"{cle:20} {d[cle]}")

Sortie réelle :

.. code-block:: text

   titre                Compresseur d'air basse pression à vis ou centrifuge
   MWh_cumac            1930.0
   euro                 9650.0
   version_en_vigueur   A14-1
   date_fin_fiche       None
   applicable           True

Le montant en euros vient du prix interne ``CEE.CEE.euro_MWhcumac`` (5 €/MWh cumac par défaut). **Ce n'est pas un prix de marché** : le renseigner avant tout chiffrage (voir la variante ci-dessous). **Piège** : après un simple ``import CEE``, écrire ``CEE.euro_MWhcumac = 8`` ne change rien, sans message. Passez par ``from CEE import CEE``, comme dans la variante.
 La zone climatique se donne par ``zone=H1`` / ``H2`` / ``H3`` ou par le département (``departement=69``, ``departement=2A``), selon la répartition officielle du ministère.
 Le calcul donne un **montant**, il ne vérifie pas l'**éligibilité** : les conditions techniques de la fiche (performances minimales, qualification du professionnel, pièces justificatives) restent à contrôler sur la fiche officielle. Une valeur hors des tableaux de la fiche lève une ``ValueError`` explicite plutôt que de rendre 0.

Bonifications
-------------

Les bonifications de l'arrêté du 29 décembre 2014 (« Coup de pouce », zones non interconnectées, chaleur fatale…) multiplient ou complètent le volume de base. On les liste pour une fiche et une date, puis on en applique une par son identifiant. Exemple : l'article 4 double le volume d'une opération réalisée en zone non interconnectée (outre-mer) :

.. code-block:: python

   from CEE.bonifications import bonifications_possibles

   print(bonifications_possibles("IND-UT-120", "2026-09-28"))
   d = calcul_CEE("IND-UT-120", return_details=True, date_engagement="2026-09-28",
                  puissance_nominale=100, bonification="4")
   print(mwh(d["kWh_cumac_base"]), "->", mwh(d["kWh_cumac"]),
         "| article", d["bonification"]["article"])

Sortie réelle :

.. code-block:: text

   ['4', '6.annexes_2_3']
   1 930.0 MWh cumac -> 3 860.0 MWh cumac | article arrêté du 29/12/2014, art. 4

Cet appel affiche aussi un avertissement ``DebutNonEtabliWarning`` : « le texte consolidé au 01/04/2026 ne date pas son début ; valeur du texte consolidé, qu'une version antérieure de l'article a pu fixer autrement ». Pour une opération ancienne, vérifiez la version de l'article en vigueur à sa date.

Les conditions d'une bonification (charte signée, catégorie de ménage, zone…) ne sont pas vérifiées : c'est à l'appelant de les affirmer, et ses paramètres passent par ``parametres_bonification={...}``. La source est l'arrêté consolidé au 01/04/2026, complété par les arrêtés de novembre 2026 pour le résidentiel (section suivante). Pour les autres fiches dont la bonification a changé depuis (IND-UT-141, TRA-EQ-114, 117, 128, 133…), une bonification lève ``SourcePerimeeError`` plutôt que d'appliquer un coefficient périmé. Le calcul sans bonification reste possible.

.. _cee_bonifications_2026_11:

Bonifications résidentielles depuis le 16 novembre 2026
-------------------------------------------------------

L'arrêté du 5 novembre 2026 crée trois catégories de ménages, selon le revenu fiscal de référence. Plafonds hors Île-de-France (Île-de-France entre parenthèses) :

.. list-table::
   :header-rows: 1
   :widths: 40 30 30

   * - Catégorie (``menage``)
     - 1 personne
     - 4 personnes
   * - ``"tres_modeste"``
     - moins de 17 363 € (24 031)
     - moins de 35 676 € (49 455)
   * - ``"precaire"``
     - moins de 22 259 € (29 253)
     - moins de 45 735 € (60 208)
   * - ``"autre"``
     - au-delà
     - au-delà

Exemple : une maison de 110 m² en zone H2 remplace sa chaudière gaz par une pompe à chaleur air/eau (BAR-TH-171).

.. code-block:: python

   def pac(bonification, jour="2026-11-20", **parametres):
       return calcul_CEE("BAR-TH-171", date_engagement=jour, type_logement="maison", etas=145,
                         surface_chauffee=110, zone="H2", bonification=bonification,
                         parametres_bonification=dict(energie_remplacee="gaz", **parametres))

   for menage in ("tres_modeste", "precaire", "autre"):
       print(f"{menage:12} :", mwh(pac("3-6.III.1.v2026-11", menage=menage, agrement_pac=True)))
   print("offre intégrée ADEME :", mwh(pac("3-6.IVbis.1.v2026-11", menage="precaire",
                                           agrement_pac=True, usage_pac="chauffage_ecs")))
   for essai in (dict(menage="autre"), dict(menage="modeste", agrement_pac=True)):
       try:
           pac("3-6.III.1.v2026-11", **essai)
       except ValueError as e:
           print("refusé :", str(e).split(" : ", 1)[1])

Sortie réelle :

.. code-block:: text

   tres_modeste : 546.0 MWh cumac
   precaire     : 327.6 MWh cumac
   autre        : 546.0 MWh cumac
   offre intégrée ADEME : 875.0 MWh cumac
   refusé : agrement_pac doit valoir True (modèle de PAC agréé à la date d'engagement, décret n° 2026-413 du 29 mai 2026) ; reçu None.
   refusé : menage = 'modeste' hors du texte (valeurs admises : 'tres_modeste', 'precaire', 'autre').

* **Le coefficient des ménages précaires est plus faible que celui des autres** (3 contre 5) : c'est écrit ainsi dans l'arrêté.
* **L'offre intégrée** remplace le coefficient, elle ne s'y ajoute pas. Elle est réservée aux ménages précaires ou très modestes, depuis le 17 novembre.
* **Les identifiants ont changé.** Jusqu'au 15 novembre 2026, ceux de l'ancien texte s'appliquent ; pour BAR-TH-171, modifiée par un arrêté du 29 mai 2026 non codé, toute bonification est refusée d'avril au 15 novembre.
* **Fin au 31 décembre 2026** pour BAR-TH-101, 143, 148 et 162.
* **Industrie, article 5-1** : le volume des opérations spécifiques éligibles est triplé, et non plus doublé, pour un engagement du 15 novembre au 31 décembre 2026.

Contrôle sur le texte de l'arrêté
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Les coefficients sont recopiés du texte, puis comparés à ceux du calcul, sur une base de 1 000 kWh cumac.

.. code-block:: python

   from CEE.bonifications import appliquer_bonification

   # (bonification, fiche) : très modeste, précaire, autre ; None = rien d'écrit dans le texte
   TEXTE = {("3-5-2.IV.v2026-11", "BAR-TH-174"): (2, None, None),
            ("3-5-2.IVbis.v2026-11", "BAR-TH-174"): (4, 3, 2), ("3-5-2.IVbis.v2026-11", "BAR-TH-175"): (4, 3, 2),
            ("3-6.III.1.v2026-11", "BAR-TH-171"): (5, 3, 5), ("3-6.III.1.v2026-11", "BAR-TH-172"): (5, 3, 5),
            ("3-6.III.2.v2026-11", "BAR-TH-143"): (5, 3, 4), ("3-6.III.3.v2026-11", "BAR-TH-137"): (2, None, 1.5),
            ("3-6.IV.1.v2026-11", "BAR-TH-112"): (5, 3, 4), ("3-6.IV.2.v2026-11", "BAR-TH-113"): (5, 3, 5),
            ("3-9.I.v2026-11", "BAR-TH-101"): (5, 3, 4), ("3-9.II.v2026-11", "BAR-TH-148"): (7, 4, 4),
            ("3-9.III.v2026-11", "BAR-TH-162"): (5, 3, 4)}
   GAZ, SOLAIRE = dict(energie_remplacee="gaz"), dict(sans_equipement_fossile=True)
   PAC = dict(agrement_pac=True, **GAZ)
   CONDITIONS = {"BAR-TH-171": PAC, "BAR-TH-172": PAC, "BAR-TH-137": GAZ, "BAR-TH-113": GAZ,
                 "BAR-TH-112": dict(energie_remplacee="charbon"), "BAR-TH-143": SOLAIRE, "BAR-TH-101": SOLAIRE,
                 "BAR-TH-162": SOLAIRE, "BAR-TH-148": dict(france_metropolitaine=True, **SOLAIRE)}
   identiques = 0
   for (ident, fiche), attendus in TEXTE.items():
       p = dict(CONDITIONS.get(fiche, {}))
       if ident == "3-5-2.IV.v2026-11":
           p["logement_social_ou_intermediaire"] = True
       for menage, attendu in zip(("tres_modeste", "precaire", "autre"), attendus):
           try:
               rendu = appliquer_bonification(ident, fiche, 1000, "2026-11-20",
                                              menage=menage, **p)["coefficient"]
           except ValueError as e:
               rendu = None if "aucun coefficient" in str(e) else e
           identiques += rendu == attendu
   print(identiques, "coefficients identiques sur", 3 * len(TEXTE))

Sortie réelle :

.. code-block:: text

   36 coefficients identiques sur 36

.. admonition:: Validation : articles 3-5-2, 3-6 et 3-9 de l'arrêté du 29 décembre 2014
   :class: validation

   **Source** : version consolidée publiée par l'INERIS (aida.ineris.fr), lue le 10/12/2026 ; elle intègre les arrêtés des 5, 6, 12 et 18 novembre 2026.
   **Montage** : code ci-dessus, engagement au 20/11/2026.

   .. list-table::
      :header-rows: 1
      :widths: 52 18 18 12

      * - Contrôle
        - Publié
        - Modèle
        - Écart
      * - Coefficients par fiche et par ménage (dont 3 cas sans coefficient écrit)
        - 36
        - 36 identiques
        - 0
      * - Offre intégrée, chauffage et eau chaude (MWh cumac)
        - 875
        - 875
        - 0

   **Conclusion.** Coefficients validés pour un engagement depuis le 16/11/2026. Ne sont pas contrôlés : le respect des conditions (charte, dépose de l'équipement, revenus), les bonifications du transport et celles d'avant le 16/11/2026.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 25 45 30

   * - Paramètre
     - Rôle
     - Valeurs
   * - ``fiche``
     - code de la fiche, avec ou sans tirets
     - ``"IND-UT-120"``, ``"ind_ut_120"``
   * - ``date_engagement``
     - date d'acceptation du devis ou de commande : elle fait foi
     - date, ``"AAAA-MM-JJ"`` ou ``"JJ/MM/AAAA"`` ; défaut : aujourd'hui
   * - ``return_details``
     - dictionnaire complet au lieu des kWh cumac
     - ``True`` / ``False``
   * - ``CEE.CEE.euro_MWhcumac``
     - prix du MWh cumac pour la colonne euro
     - €/MWh cumac, défaut 5
   * - ``bonification``
     - identifiant de la bonification à appliquer
     - ``"4"``, ``"3-7-6.I"``… (``bonifications_possibles``)
   * - ``parametres_bonification``
     - paramètres de la bonification
     - dict, ex. ``{"temperature_sortie_condenseur_C": 75}``

.. code-block:: python

   # variante : prix de marché renseigné, et même opération
   from CEE import CEE
   CEE.euro_MWhcumac = 8.5
   d = calcul_CEE("IND-UT-120", return_details=True, date_engagement="2026-09-28",
                  puissance_nominale=100)
   print(f"{d['MWh_cumac']:.0f} MWh cumac -> {d['euro']:,.0f} €".replace(",", " "))
   CEE.euro_MWhcumac = 5.0

Sortie réelle :

.. code-block:: text

   1930 MWh cumac -> 16 405 €

.. admonition:: Validation : fiche officielle IND-UT-120
   :class: validation

   **Source** : fiche IND-UT-120, version A14.1, section 5, copie publiée par l'ADEME, relue.
   **Montage** : premier exemple de la page, compresseur de 100 kW.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
      * - Volume
        - 19 300 × P = 1 930 000 kWh cumac
        - 1 930 000

   **Ce que disent les chiffres.** Le calcul applique le forfait de la fiche, sans autre
   hypothèse.

   **Conclusion.** Validé. Les 32 fiches industrielles sont contrôlées de la même façon
   dans :doc:`industrie`. Le doublement de l'article 4 n'a pas été relu dans l'arrêté du
   29 décembre 2014, et le prix en euros est une donnée à saisir, pas un résultat.
