"""
Hand-check of the ETAP short-circuit results at Bus 3 (IEC 60909).

Uses the positive, negative and zero sequence impedances that ETAP reports
at the faulted bus (Sequence Impedance Summary, page 9 of the report) and
the symmetrical-component fault equations to recompute the initial
symmetrical short-circuit current I"k for all four fault types.

Run:  python iec60909_fault_check.py
"""

import numpy as np

# ---------------------------------------------------------------------------
# Data from the ETAP report (fault at Bus 3)
# ---------------------------------------------------------------------------
U_N = 11_000.0          # nominal voltage, V (line-to-line)
C_FACTOR = 1.10         # IEC 60909 voltage factor c (user-defined in ETAP)

Z1 = complex(0.03376, 0.24877)   # positive sequence impedance, ohm
Z2 = complex(0.04296, 0.23953)   # negative sequence impedance, ohm
Z0 = complex(0.03332, 0.13758)   # zero sequence impedance, ohm

# ETAP results for comparison (kA rms)
ETAP = {"3-Phase": 27.827, "L-G": 32.979, "L-L": 24.480, "L-L-G": 31.636}

# ---------------------------------------------------------------------------
# Symmetrical-component fault equations
# ---------------------------------------------------------------------------
a = np.exp(2j * np.pi / 3)               # 120 degree operator
E = C_FACTOR * U_N / np.sqrt(3)          # pre-fault phase voltage, V

# 3-phase (symmetrical): only positive sequence network
i_3ph = abs(E / Z1)

# Line-to-ground: sequence networks in series, I_f = 3 * I_a1
i_lg = abs(3 * E / (Z1 + Z2 + Z0))

# Line-to-line: positive and negative networks in parallel-opposition
i_ll = abs(np.sqrt(3) * E / (Z1 + Z2))

# Double line-to-ground: Z2 and Z0 in parallel
i_a1 = E / (Z1 + Z2 * Z0 / (Z2 + Z0))
i_a2 = -i_a1 * Z0 / (Z2 + Z0)
i_a0 = -i_a1 * Z2 / (Z2 + Z0)
i_b = i_a0 + a**2 * i_a1 + a * i_a2
i_c = i_a0 + a * i_a1 + a**2 * i_a2
i_llg = max(abs(i_b), abs(i_c))          # ETAP reports the larger line current

calc = {"3-Phase": i_3ph, "L-G": i_lg, "L-L": i_ll, "L-L-G": i_llg}

print("Fault at Bus 3, 11 kV, c = 1.10 (IEC 60909)\n")
print(f"{'Fault':<8}{'Calculated (kA)':>17}{'ETAP (kA)':>12}{'Error (%)':>11}")
for fault, amps in calc.items():
    ka = amps / 1e3
    err = 100 * (ka - ETAP[fault]) / ETAP[fault]
    print(f"{fault:<8}{ka:>17.3f}{ETAP[fault]:>12.3f}{err:>11.3f}")

print(f"\nFault MVA (3-phase) = sqrt(3) x {U_N/1e3:.0f} kV x {i_3ph/1e3:.3f} kA"
      f" = {np.sqrt(3) * U_N * i_3ph / 1e6:.1f} MVA")
