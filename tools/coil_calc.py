#!/usr/bin/env python3
"""Tesla coil secondary/primary tuning helper.

Secondary inductance from Wheeler's formula, self-capacitance from Medhurst,
top-load capacitance of a toroid (empirical), resonant frequency, and the
primary capacitance needed to tune a given primary inductance to it.
Enter the dimensions of your own coil.

    python coil_calc.py --d 0.075 --h 0.30 --turns 900 --lp 12e-6
"""
import argparse, math

ap = argparse.ArgumentParser()
ap.add_argument("--d", type=float, default=0.075, help="secondary diameter [m]")
ap.add_argument("--h", type=float, default=0.30,  help="winding height [m]")
ap.add_argument("--turns", type=int, default=900, help="secondary turns")
ap.add_argument("--tor-d1", type=float, default=0.20, help="toroid major diameter [m] (0 = none)")
ap.add_argument("--tor-d2", type=float, default=0.05, help="toroid minor diameter [m]")
ap.add_argument("--lp", type=float, default=12e-6, help="primary inductance [H]")
a = ap.parse_args()

r_in, h_in = a.d / 2 / 0.0254, a.h / 0.0254
ls = (r_in**2 * a.turns**2) / (9 * r_in + 10 * h_in) * 1e-6          # Wheeler, inches -> uH
hd = a.h / a.d
c_self = (0.1126 * hd + 0.08 + 0.27 / math.sqrt(hd)) * a.d * 100 * 1e-12   # Medhurst (D in cm)
if a.tor_d1 > 0:
    d1, d2 = a.tor_d1 / 0.0254, a.tor_d2 / 0.0254
    c_top = ((1 + 0.2781 - d2 / d1) * 2.8 * math.sqrt(math.pi**2 * (d1 * d2) / 4)) * 1e-12
else:
    c_top = 0.0
fs = 1 / (2 * math.pi * math.sqrt(ls * (c_self + c_top)))
cp = 1 / ((2 * math.pi * fs) ** 2 * a.lp)

print(f"Secondary inductance : {ls*1e3:.2f} mH")
print(f"Self capacitance     : {c_self*1e12:.1f} pF, top load: {c_top*1e12:.1f} pF")
print(f"Resonant frequency   : {fs/1e3:.0f} kHz")
print(f"Primary capacitor    : {cp*1e9:.1f} nF to tune Lp = {a.lp*1e6:.1f} uH")
