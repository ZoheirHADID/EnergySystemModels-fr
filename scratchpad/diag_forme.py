"""Verifier la forme diurne et le calage."""
import math
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

f = lambda h: math.sin(2.0 * math.pi * (h - 9.0) / 24.0)
print("forme actuelle sin(2pi(h-9)/24) :")
for h in (0, 3, 6, 9, 12, 15, 18, 21):
    print("  %2dh -> %+.3f" % (h, f(h)))
print("  min a 3h (%.3f), max a 15h (%+.3f)" % (f(3), f(15)))

# amplitude diurne en janvier : 0,5*(Tmax_hiver - Tmin_hiver)
th_min, th_max = -8.0, 12.0
amp = 0.5 * (th_max - th_min)
print("\namplitude diurne hiver : %.1f K" % amp)
print("=> avec cette amplitude, T varie de %.1f a %.1f autour de la moyenne"
      % (-amp, amp))

f2 = lambda h: math.cos(2.0 * math.pi * (h - 15.0) / 24.0)
print("\nforme alternative cos(2pi(h-15)/24) :")
for h in (0, 3, 6, 9, 12, 15, 18, 21):
    print("  %2dh -> %+.3f" % (h, f2(h)))
