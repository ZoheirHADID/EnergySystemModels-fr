"""Ajoute les composants unitaires PV : item 5 complété et nouvel item 19.

Insertions textuelles ciblées, sur le fichier restauré (git) :
* item 5 : la phrase « Reste » est précédée du résultat des six nœuds ;
* item 19 : ajouté juste avant l'item 12 (bouteille de mélange).
"""
import io

P = "sprint/loop-energysystemmodels.md"
s = io.open(P, encoding="utf-8").read()

ANCRE = "**Reste** : page `EnergySystemModels-fr` (→ item 7) ; signaler le nœud au handbook"
assert s.count(ANCRE) == 1, s.count(ANCRE)
AJOUT = ("**Composants unitaires ✅ 2026-11-26 (it. 24)** : le schéma "
         "`schema_pv_installation.svg` (9 éléments) est couvert par **six nœuds** "
         "adossés à **`PV.Electrique`** (classes unitaires, aucune corrélation "
         "réécrite) — `GenerateurPV` (loi de maille en série, `Voco/Vmpo/Impo` lues "
         "sur la fiche Sandia, 989), `Onduleur` (rendement saisi, 990), "
         "`StockageBatterie` (capacité/SOC/puissances/rendement, 991), "
         "`NoeudElectrique` (somme des courants, 992), `Utilisation` (charges, 993), "
         "`Reseau` (injection/soutirage, 994) — reliés par un **port électrique** "
         "(kVA, sens par le signe ; une entrée fluide est refusée). Les éléments 3 et "
         "6 (protections DC/AC) restent **hors modèle**, dit au schéma et vérifié par "
         "test. Chaîne rejouée en scène : 2,000 kVA DC / 556,73 V / 3,59 A → "
         "1,920 kVA AC → nœud (déficit 0,080 kVA). Tests : "
         "`test/PV/test_electrique.py` (11), "
         "`test/PyqtSimulator/test_noeuds_electriques_pv.py` (13) ; six icônes "
         "propres ; doc `009-pv-solaire` (tableau des 9 éléments). ")
s = s.replace(ANCRE, AJOUT + "**Reste** : page `EnergySystemModels-fr` (→ item 7) ; "
                           "signaler les six nœuds au handbook")

ITEM19 = (
    "| 19 | **Schéma PV : ce qui reste hors des six nœuds (2026-11-26)** — suites de "
    "l'item 5. **(a)** Éléments **3 et 6** du schéma (protections DC : fusibles, "
    "sectionneur, parafoudre ; protections AC : disjoncteur, différentiel) restent "
    "**hors du modèle** : décider si l'on veut une classe de protection (calibre "
    "fondeur NF C 15-712-1, chute de tension de câble) ou si le choix reste au "
    "guide. **(b)** Le **nœud électrique (992) n'accepte que deux entrées** ; les "
    "branches aval se raccordent à sa **sortie** et sont relues par le nœud : choix "
    "à documenter ou à généraliser (socket multi-liens en entrée). **(c)** **Aucune "
    "dynamique horaire** : les six classes travaillent à un instant (kVA) ; le "
    "couplage avec le nœud **980 séries chronologiques** reste à faire, comme la "
    "coexistence de deux classes de batterie (`PV.Electrique.StockageBatterie` "
    "instantanée, `PV.StockageBatterie.Batterie` horaire) — à unifier. **(d)** Les "
    "pertes de **câble et de protection** ne sont pas modélisées (le schéma le dit) : "
    "à ajouter avec une résistance de ligne saisie si un projet le demande. Origine : "
    "mise en œuvre du schéma PV (six nœuds 989-994) | handbook / Zoheir | ouvert |\n")

ANCRE12 = "| 12 | **Bouteille de mélange / casse-pression hydraulique"
assert s.count(ANCRE12) == 1
s = s.replace(ANCRE12, ITEM19 + ANCRE12)
io.open(P, "w", encoding="utf-8", newline="").write(s)
print("item 5 complété et item 19 ajouté")
