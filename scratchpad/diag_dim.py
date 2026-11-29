"""Verification de la forme des correlations (analyse dimensionnelle + valeurs)."""
import math

# --- 1. Est-ce que h = 0.36 (k/De) Re^0.55 Pr^(1/3) donne un h plausible ? ---
k = 0.5981        # W/m.K, eau 26 degC
De = 0.0086748    # m
rho = 998.3
v = 0.2418
mu = 0.0010015
cp = 4183.4
Re = rho * v * De / mu
Pr = cp * mu / k
h = 0.36 * (k / De) * Re ** 0.55 * Pr ** (1.0 / 3.0)
print("Re =", round(Re), " Pr =", round(Pr, 2))
print("h (0.36 k/De Re^0.55 Pr^1/3) =", round(h, 1), "W/m2.K")

# --- 2. Comparaison avec le coefficient cote tubes, meme fluide ---
Dint = 0.0104
v_t = 0.73
Re_t = rho * v_t * Dint / mu
f = (0.79 * math.log(Re_t) - 1.64) ** -2
Nu_t = ((f / 8) * (Re_t - 1000) * Pr) / (1 + 12.7 * math.sqrt(f / 8) * (Pr ** (2 / 3) - 1))
print("Re tubes =", round(Re_t), " Nu =", round(Nu_t), " h_tubes =", round(Nu_t * k / Dint, 1))

# --- 3. Ce que donne un U plausible pour ce materiel : 1,2 m2, eau/eau ---
for h_s in (h, 2000, 3000, 4000):
    U = 1 / (1 / (Nu_t * k / Dint * 1.7) + 0.0008 / 15 + 1 / h_s)
    print("  h_cal =", round(h_s, 0), "-> U =", round(U, 0), "W/m2.K")
