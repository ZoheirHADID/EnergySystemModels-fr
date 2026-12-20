"""Confronte les recommandations du PDF de formation au contenu du livre.

Chaque motif est une recommandation du PDF ; on cherche dans TOUS les chapitres
si le livre la traite, et ou.
"""
import glob
import io
import re

RACINE = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters"
chapitres = {}
for chemin in glob.glob(RACINE + r"\*.tex"):
    texte = io.open(chemin, encoding="utf-8", errors="replace").read()
    chapitres[chemin.split("\\")[-1]] = texte

#: (libelle du PDF, motifs regex cherches dans le livre)
RECOMMANDATIONS = [
    ("taux de brassage au minimum", r"taux de brassage"),
    ("mode reduit hors production", r"hors production|mode r[ée]duit"),
    ("taux de renouvellement adapte", r"taux de renouvellement"),
    ("recuperation chaleur air vicie", r"r[ée]cup[ée]ration.*(chaleur|air)|air vic"),
    ("roue thermique risque contamination", r"roue thermique|r[ée]g[ée]n[ée]rat"),
    ("cascade de pression 15 Pa", r"cascade.*pression|15~.Pa|surpression"),
    ("reduire les fuites", r"fuites"),
    ("vitesse en CTA <= 2 m/s", r"2~m/s|vitesse.*CTA|section de passage"),
    ("etancheite des caissons", r"[ée]tanch[ée]it[ée]"),
    ("filtration classification ISO 16890", r"ISO 16890|ePM|M5|F7|G4"),
    ("changement periodique des filtres", r"(mois|ans).*(filtre)|fr[ée]quence.*(changement|remplacement)"),
    ("suivi dP des filtres / rondes", r"manom[èe]tre|delta.P.*filtre|ences.*filtre"),
    ("eviter 2x dP nominal", r"2\\?x|deux fois.*nominal|final"),
    ("perte de charge non lineaire", r"lin[ée]aire"),
    ("dimensionner au debit nominal", r"d[ée]bit nominal|sous-dimensionn"),
    ("filtres haute performance Eurovent", r"EUROVENT"),
    ("F7 en amont des echangeurs", r"F7.*amont|amont.*[ée]changeur"),
    ("batteries propres / 0,2 bar", r"0,2~bar|batterie.*encrass"),
    ("eau glacee plutot que glycol", r"glycol"),
    ("rendement ventilateur par type 80-87 %", r"aubes inclin[ée]es|80.*87"),
    ("transmission directe vs courroie", r"courroie"),
    ("moteurs IE4 / EC", r"IE4|moteur EC"),
    ("variateur de vitesse", r"variateur|loi cubique"),
    ("nettoyer les ventilateurs", r"nettoyer.*ventilateur|saliss"),
    ("humidificateur adiabatique", r"adiabatique"),
    ("laveur : traitement d'eau", r"laveur"),
    ("gaines circulaires plus etanches", r"gaines circulaires|circulaire"),
    ("limiter les accessoires (12 %/100 Pa)", r"accessoires|12\\?,?\\d*\\s*\\\\%"),
    ("equilibrer le reseau", r"[ée]quilibrage|autor[ée]gulant|IRIS"),
    ("isoler les gaines", r"isoler.*gaine|calorifuge"),
    ("challenger les consignes T/HR", r"consignes.*(temp[ée]rature|humidit)|challeng"),
    ("salle propre : flux unidirectionnel", r"unidirectionnel"),
    ("salle propre : sas obligatoire", r"sas"),
    ("classes A/B/C/D biocontamination", r"classe.~?A|biocontamination"),
]

print("%-42s %s" % ("recommandation du PDF", "chapitres qui la traitent"))
print("-" * 78)
for libelle, motif in RECOMMANDATIONS:
    trouves = [nom for nom, texte in chapitres.items()
               if re.search(motif, texte, re.IGNORECASE)]
    if trouves:
        print("[x] %-38s %s" % (libelle, ", ".join(sorted(trouves))[:44]))
    else:
        print("[ ] %-38s ABSENT" % libelle)
