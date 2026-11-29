    page_secteur("agriculture", "Agriculture")
    page_secteur("reseaux_transport", "Réseaux")

    page("industrie", """
.. _cee_industrie:

==========
Industrie
==========

Utilités (moteurs, chaudières, froid, air comprimé, chaleur fatale),
bâtiment industriel et enveloppe outre-mer.
""", [
        (None, "Variateur électronique de vitesse sur une pompe de 75 kW "
               "(IND-UT-102) :", IMPORTS + """
print(mwh(calcul_CEE("IND-UT-102", date_engagement="2026-09-28",
                     application="pompage", puissance_nominale=75)))
""", None),
        ("Chaudière industrielle électrique",
         """Fiche IND-UT-141, créée par l'arrêté du 1er septembre 2026 :
         8 600 000 kWh cumac par MW installé, puissance plafonnée par le
         besoin de chaleur et par les chaudières remplacées.""", """
d = calcul_CEE("IND-UT-141", return_details=True, date_engagement="2026-09-28",
               puissance_thermique_nominale=6, puissance_remplacee=5)
print(d["P_retenue_MW"], "MW retenus :", mwh(d["kWh_cumac"]))
""", """La bonification α de cette fiche n'est pas appliquée (formule non
relevée)."""),
        ("Paramètres à personnaliser", perso([
            ("``application``", "usage du moteur", "``\"pompage\"``, "
             "``\"ventilation\"``, ``\"compresseur d'air\"``, "
             "``\"compresseur frigorifique\"``, ``\"autres\"``"),
            ("``puissance_nominale``", "puissance du moteur", "kW, ≤ 3 000"),
        ]), """
# variante : même variateur sur un ventilateur de 30 kW
print(mwh(calcul_CEE("IND-UT-102", date_engagement="2026-09-28",
                     application="ventilation", puissance_nominale=30)))
""", None),
    ], (("Industrie",), ref))

    page("residentiel", """
.. _cee_residentiel:

============
Résidentiel
============

Fiches BAR : isolation, chauffage, eau chaude, rénovation d'ampleur et
services dans les logements.
""", [
        (None, "Isolation de 90 m² de combles à Lyon (BAR-EN-101) :",
         IMPORTS + """
print(mwh(calcul_CEE("BAR-EN-101", date_engagement="2026-09-28",
                     surface=90, departement=69)))
""", None),
        ("Pompe à chaleur air/eau",
         "Maison de 110 m², Etas de 145 %, en zone H2 (BAR-TH-171) :", """
print(mwh(calcul_CEE("BAR-TH-171", date_engagement="2026-09-28",
                     type_logement="maison", etas=145,
                     surface_chauffee=110, zone="H2")))
""", None),
        ("Paramètres à personnaliser", perso([
            ("``type_logement``", "maison ou appartement",
             "``\"maison\"``, ``\"appartement\"``"),
            ("``etas``", "efficacité énergétique saisonnière", "%, ≥ 111"),
            ("``surface_chauffee``", "surface chauffée par la PAC", "m²"),
            ("``zone`` / ``departement``", "zone climatique",
             "``\"H1\"``…``\"H3\"`` ou numéro"),
        ]), """
# variante : appartement de 45 m² à Marseille
print(mwh(calcul_CEE("BAR-TH-171", date_engagement="2026-09-28",
                     type_logement="appartement", etas=130,
                     surface_chauffee=45, departement=13)))
""", """Les fiches d'isolation BAR-EN-101 à 107 sont abrogées au 01/05/2027 :
une opération engagée à partir de cette date rend 0."""),
    ], (("Résidentiel",), ref))

    page("tertiaire", """
.. _cee_tertiaire:

==========
Tertiaire
==========

Fiches BAT : enveloppe, équipements, chauffage, climatisation et services
des bâtiments tertiaires. Beaucoup appliquent un facteur selon le secteur
d'activité du bâtiment.
""", [
        (None, "Isolation de 400 m² de toiture d'un établissement de santé "
               "en zone H1 (BAT-EN-101) :", IMPORTS + """
print(mwh(calcul_CEE("BAT-EN-101", date_engagement="2026-09-28",
                     surface=400, zone="H1", secteur_activite="sante")))
""", None),
        ("Déstratification d'air",
         "Local chauffé par 120 kW convectifs et 40 kW radiants, zone H2 "
         "(BAT-TH-142) :", """
print(mwh(calcul_CEE("BAT-TH-142", date_engagement="2026-09-28", zone="H2",
                     puissance_convectif=120, puissance_radiatif=40)))
""", None),
        ("Paramètres à personnaliser", perso([
            ("``surface``", "surface d'isolant", "m²"),
            ("``zone`` / ``departement``", "zone climatique",
             "``\"H1\"``…``\"H3\"`` ou numéro"),
            ("``secteur_activite``", "secteur du bâtiment", "``\"bureaux\"``, "
             "``\"enseignement\"``, ``\"commerces\"``, "
             "``\"hotellerie_restauration\"``, ``\"sante\"``, ``\"autres\"``"),
        ]), """
# variante : mêmes 400 m² sur des bureaux
print(mwh(calcul_CEE("BAT-EN-101", date_engagement="2026-09-28",
                     surface=400, zone="H1", secteur_activite="bureaux")))
""", None),
    ], (("Tertiaire",), ref))

    page("agriculture", """
.. _cee_agriculture:

============
Agriculture
============

Fiches AGRI : serres, élevage, séchage, tracteurs et moteurs agricoles.
""", [
        (None, "Double écran thermique sur 5 000 m² de serre maraîchère "
               "(AGRI-EQ-102) :", IMPORTS + """
print(mwh(calcul_CEE("AGRI-EQ-102", date_engagement="2026-09-28",
                     type_serre="maraichere", surface=5000)))
""", None),
        ("Paramètres à personnaliser", perso([
            ("``type_serre``", "type de serre",
             "``\"maraichere\"``, ``\"horticole\"``"),
            ("``surface``", "surface de serre équipée", "m²"),
        ]), """
# variante : même équipement en serre horticole
print(mwh(calcul_CEE("AGRI-EQ-102", date_engagement="2026-09-28",
                     type_serre="horticole", surface=5000)))
""", None),
    ], (("Agriculture",), ref))

    page("reseaux_transport", """
.. _cee_reseaux_transport:

=====================
Réseaux et transport
=====================

Fiches RES (réseaux de chaleur, éclairage extérieur) et TRA (véhicules,
fret, logistique, navigation).
""", [
        (None, "Réhabilitation d'un poste de livraison de chaleur desservant "
               "40 appartements à Lille (RES-CH-104) :", IMPORTS + """
print(mwh(calcul_CEE("RES-CH-104", date_engagement="2026-09-28",
                     nb_appartements=40, departement=59)))
""", None),
        ("Voiture électrique d'occasion",
         "Trois véhicules achetés (TRA-EQ-133, applicable au 01/09/2026) :", """
print(mwh(calcul_CEE("TRA-EQ-133", date_engagement="2026-09-28",
                     nb_vehicules=3)))
""", None),
        ("Paramètres à personnaliser", perso([
            ("``nb_appartements``", "logements raccordés au poste", "entier"),
            ("``zone`` / ``departement``", "zone climatique",
             "``\"H1\"``…``\"H3\"`` ou numéro"),
        ]), """
# variante : même poste à Marseille
print(mwh(calcul_CEE("RES-CH-104", date_engagement="2026-09-28",
                     nb_appartements=40, departement=13)))
""", None),
    ], (("Réseaux", "Transport"), ref))


