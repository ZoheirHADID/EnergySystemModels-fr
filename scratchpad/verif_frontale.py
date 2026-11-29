"""Verification de coherence : debit specifique d'un media A+ dans 6 cellules.

Un media A+ se caracterise par une ENERGIE SPECIFIQUE Eurovent faible, pas par
une grande surface. La question est : a quelle vitesse frontale doit-il
tourner pour tenir 20 000 m3/h en restant sous ~100 Pa ?
"""
QV_H = 20000.0
S_BRUTE = 6 * 0.592 ** 2
Q_SPEC = QV_H / S_BRUTE

print("6 cellules 592x592 : %.2f m2 de media pour %.0f m3/h" % (S_BRUTE, QV_H))
print("debit specifique   : %.0f m3/(m2.h) = %.2f m/s de vitesse frontale"
      % (Q_SPEC, Q_SPEC / 3600))
print()
print("Un media plisse A+ tient environ 0,9 m/s (3 400 m3/m2.h) a ~85 Pa.")
print("Vitesse ici : %.2f m/s, soit %.1f fois trop" % (Q_SPEC / 3600, Q_SPEC / 3400))
print("La loi en n = 2 donne %.0f Pa ; en n = 1 (media fibreux visqueux), %.0f Pa."
      % (85 * (Q_SPEC / 3400) ** 2, 85 * (Q_SPEC / 3400)))
print()
# Combien de cellules faudrait-il a 0,9 m/s pour tenir la meme surface ?
essai = {
    "4 cellules 592x592": 4 * 0.592 ** 2,
    "6 cellules 592x592": 6 * 0.592 ** 2,
    "9 cellules 592x592": 9 * 0.592 ** 2,
    "12 cellules 592x592": 12 * 0.592 ** 2,
}
for nom, s in essai.items():
    q = QV_H / s
    print("%-20s %.2f m2  %.0f m3/(m2.h)  %.2f m/s  dP(n=2) = %5.0f Pa"
          % (nom, s, q, q / 3600, 85 * (q / 3400) ** 2))
