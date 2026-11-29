"""Changement d'echelle : 120 kEUR pour 5 MW, transpose a 22 MW.

Un economiseur a condensation se dimensionne sur le debit de fumees et la
surface d'echange, donc sur la puissance de la chaudiere. Trois lois d'echelle
sont possibles ; on les donne toutes plutot que d'en choisir une en silence.
"""
PRIX_5MW = 120000.0
P_REF, P_CIBLE = 5000.0, 22000.0
RAPPORT = P_CIBLE / P_REF
print("rapport de puissance : %.2f" % RAPPORT)

# Marge recuperable par kW installe : 2 043 kW sur 22 MW = 9,3 %
# Sur 5 MW, la meme fraction donnerait 0,093 x 5 000 = 464 kW recuperes.
marge_5mw = 0.093 * P_REF
marge_22mw = 2043.0
print("marge recuperee : 5 MW -> %.0f kW ; 22 MW -> %.0f kW" % (marge_5mw, marge_22mw))
print("rapport des marges : %.2f" % (marge_22mw / marge_5mw))
print()

for nom, exposant in (("lineaire (€/kW constant)", 1.0),
                      ("lois 0,7 (classique process)", 0.7),
                      ("surface seule (0,67)", 0.67)):
    prix = PRIX_5MW * RAPPORT ** exposant
    print("%-30s -> %.0f kEUR ; retour a 552 kEUR/an : %.1f mois"
          % (nom, prix / 1000, prix / 552000 * 12))

