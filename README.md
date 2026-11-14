<h1 align="center">⚡ Short-Circuit Fault Analysis of a 5-Bus Power System using ETAP</h1>

<p align="center">
  Symmetrical and unsymmetrical fault currents (3-Phase, L-G, L-L, L-L-G) calculated in <b>ETAP</b> to <b>IEC 60909</b>, and verified with a <b>Python</b> sequence-network calculation.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Software-ETAP%207.1-0B6E4F?style=flat" />
  <img src="https://img.shields.io/badge/Standard-IEC%2060909-1F6FEB?style=flat" />
  <img src="https://img.shields.io/badge/Method-Symmetrical%20Components-6E40C9?style=flat" />
  <img src="https://img.shields.io/badge/Verification-Python%20%7C%20NumPy-3776AB?style=flat&logo=python&logoColor=white" />
</p>

<p align="center">
  <img src="images/single-line-diagram-fault-at-bus3.jpg" alt="ETAP single-line diagram with fault at Bus 3" width="640" />
</p>

---

## 🎯 Objective

To calculate the fault currents for **symmetrical** and **unsymmetrical** fault conditions in a 5-bus power system, so that circuit breakers and protective relays can be rated correctly.

---

## 📖 Theory (in short)

A **fault** is an abnormal condition caused by insulation failure, a lightning flashover or a wrong operation. It lets a very large short-circuit current flow, which can permanently damage generators, transformers and lines. The faulty section must be cut off by **circuit breakers** operated by **protective relays**. To choose these devices, we first need to know how large the fault current can be. That is the purpose of fault analysis.

Unbalanced faults are solved with **symmetrical components**: the network is split into positive (Z₁), negative (Z₂) and zero (Z₀) sequence networks, which are connected differently for each fault type.

| Fault type | Type | Fault current | How common |
|---|---|---|---|
| **3-Phase (L-L-L)** | Symmetrical | I<sub>f</sub> = E / Z₁ | ~5% |
| **Line-to-Ground (L-G)** | Unsymmetrical | I<sub>f</sub> = 3E / (Z₁ + Z₂ + Z₀) | ~70–80% |
| **Line-to-Line (L-L)** | Unsymmetrical | I<sub>f</sub> = √3·E / (Z₁ + Z₂) | ~15% |
| **Double Line-to-Ground (L-L-G)** | Unsymmetrical | I<sub>a1</sub> = E / (Z₁ + Z₂‖Z₀) | ~10% |

Here *E = c·U<sub>n</sub>/√3* is the pre-fault phase voltage. **IEC 60909** uses a voltage factor **c = 1.1** to give the maximum fault current.

📄 Full theory, derivations and lab procedure: [`docs/lab_manual_theory_and_procedure.pdf`](docs/lab_manual_theory_and_procedure.pdf)

---

## 🔌 System Data

The same 5-bus, 7-line network is used as in the [load flow study](https://github.com/Ananya-Poddar/LOAD-FLOW-SOLUTION-BY-MI-POWER-SOFTWARE).

**Standard:** IEC 60909  **Nominal voltage:** 11 kV  **Frequency:** 50 Hz  **Base:** 100 MVA  **c factor:** 1.10

### Generators

| ID | Bus | Rating | Xd″ | R/X | Grounding |
|---|---|---|---:|---:|---|
| Gen1 | Bus 1 (Swing) | 100 MVA, 11 kV | 19% | 0.05 | Wye, solidly grounded |
| Gen2 | Bus 4 (Voltage control) | 45 MVA, 11 kV | 19% | 0.05 | Wye, solidly grounded |

### Lines (% impedance on 100 MVA base)

| Line | From → To | R (%) | X (%) | Z (%) |
|---|---|---:|---:|---:|
| Line1 | Bus 1 → Bus 2 | 6.61 | 19.83 | 20.91 |
| Line3 | Bus 2 → Bus 3 | 0.83 | 2.48 | 2.61 |
| Line4 | Bus 4 → Bus 2 | 4.96 | 14.88 | 15.68 |
| Line5 | Bus 3 → Bus 5 | 6.61 | 19.83 | 20.91 |
| Line6 | Bus 4 → Bus 3 | 4.96 | 14.88 | 15.68 |
| Line7 | Bus 4 → Bus 5 | 3.31 | 9.92 | 10.45 |
| Line8 | Bus 1 → Bus 4 | 1.65 | 4.96 | 5.23 |

### Loads

| Load | Bus | P (MW) | Q (MVAr) | S (MVA) |
|---|---|---:|---:|---:|
| Load2 | Bus 2 | 45 | 15 | 47.43 |
| Load8 | Bus 3 | 40 | 5 | 40.31 |
| Load1 | Bus 4 | 20 | −20 | 28.28 |
| Load9 | Bus 5 | 60 | 10 | 60.83 |

---

## 📊 Results: Fault at Bus 3

### Fault Currents

| Fault type | Initial symmetrical I″k (kA rms) | Peak current i<sub>p</sub> (kA) | Steady-state I<sub>k</sub> (kA rms) |
|---|---:|---:|---:|
| 3-Phase | 27.827 | 65.825 | 27.827 |
| **Line-to-Ground** | **32.979** | **78.012** | **32.979** |
| Line-to-Line | 24.480 | 57.906 | 24.480 |
| Double Line-to-Ground | 31.636 | 74.834 | 31.636 |

**3-phase fault level:** √3 × 11 kV × 27.827 kA ≈ **530 MVA**

### Sequence Impedances at Bus 3

| Sequence | R (Ω) | X (Ω) | \|Z\| (Ω) |
|---|---:|---:|---:|
| Positive (Z₁) | 0.03376 | 0.24877 | 0.25105 |
| Negative (Z₂) | 0.04296 | 0.23953 | 0.24335 |
| Zero (Z₀) | 0.03332 | 0.13758 | 0.14156 |

### Fault Current Contributions (3-Phase Fault)

| From | To | kA (rms) | Voltage at "From" bus |
|---|---|---:|---:|
| Bus 2 | Bus 3 | 14.297 | 6.47% |
| Bus 4 | Bus 3 | 9.020 | 24.50% |
| Bus 5 | Bus 3 | 4.510 | 16.33% |
| **Total into Bus 3** | | **27.827** | **0%** |

During the 3-phase fault, the voltage at Bus 3 collapses to **0%**, and the healthy buses nearby also drop sharply (Bus 2 to 6.5%, Bus 4 to 24.5%, Bus 1 to 34.2%).

📄 Full ETAP output: [`results/etap_short_circuit_report.pdf`](results/etap_short_circuit_report.pdf)

---

## 🔍 Observations

- **The L-G fault gives the highest current here (32.98 kA), even more than the 3-phase fault (27.83 kA).** This is because the zero-sequence impedance at Bus 3 (0.142 Ω) is much smaller than the positive-sequence impedance (0.251 Ω), and both generators are **solidly grounded**. Usually the 3-phase fault is the worst case, but with solid grounding and low Z₀ the L-G fault can exceed it.
- **The order of fault severity is L-G > L-L-G > 3-Phase > L-L.**
- **The L-L fault is always the smallest of the four (≈ 0.88 × 3-phase)**, because it does not involve ground and has no zero-sequence path.
- **Bus 2 supplies about half of the fault current (14.3 kA)** because Line 3 (Bus 2 → Bus 3) has a very low impedance of only 2.61%.
- **The peak current is about 2.37 times I″k** (κ ≈ 1.67), which is the value breakers must withstand mechanically.
- **Unsymmetrical faults produce unbalanced phase voltages.** For the L-G fault, the faulted phase falls to 0% while the healthy phases stay at about 90–93%.

---

## ✅ Independent Verification in Python

The ETAP results were checked by hand using the sequence impedances at Bus 3 and the symmetrical-component equations, in [`verification/iec60909_fault_check.py`](verification/iec60909_fault_check.py).

```bash
pip install numpy
python verification/iec60909_fault_check.py
```

| Fault | Calculated (kA) | ETAP (kA) | Error |
|---|---:|---:|---:|
| 3-Phase | 27.827 | 27.827 | < 0.01% |
| L-G | 32.980 | 32.979 | < 0.01% |
| L-L | 24.480 | 24.480 | < 0.01% |
| L-L-G | 31.636 | 31.636 | < 0.01% |

All four fault currents **match ETAP**.

---

## 🛠️ Procedure in ETAP

1. **File → New Project**, give a file name and set the unit system to **Metric**.
2. Drag in the **buses** and set each one's nominal voltage (11 kV).
3. Draw the **transmission lines**. Set the impedance to *User Defined* and enter R, X and Y for the positive, negative and zero sequence. Choose **ACSR** in the conductor library.
4. Connect the **generators** and enter their MW rating and power factor.
5. Connect the **loads** and enter MW and MVAr.
6. Right-click the bus to be faulted (Bus 3) and select **Fault**.
7. Run **Short-Circuit Analysis** (IEC 60909, max values).
8. Open the **Report Manager**, choose the fault type (LLL, LG, LL or LLG) and generate the report.

---

## 🗂️ Repository Structure

```
.
├── docs/
│   └── lab_manual_theory_and_procedure.pdf   # Theory, fault equations, system data
├── images/
│   └── single-line-diagram-fault-at-bus3.jpg # ETAP SLD with fault results
├── results/
│   └── etap_short_circuit_report.pdf         # Full ETAP IEC 60909 report
├── verification/
│   └── iec60909_fault_check.py               # Python hand-check of fault currents
└── README.md
```

---

## 🏁 Conclusion

Fault currents for all four fault types at Bus 3 were calculated in ETAP to IEC 60909 and confirmed with an independent symmetrical-component calculation. In this solidly grounded system, the **single line-to-ground fault produces the highest current (32.98 kA)**, so it, and not only the 3-phase fault, must be considered when selecting breaker ratings and setting protective relays.

---

## 👩‍💻 Author

**Ananya Poddar**
B.Tech Electronics & Electrical Engineering, KIIT

[![GitHub](https://img.shields.io/badge/GitHub-Ananya--Poddar-181717?style=flat&logo=github)](https://github.com/Ananya-Poddar)
[![Email](https://img.shields.io/badge/Email-poddarananya0%40gmail.com-D14836?style=flat&logo=gmail&logoColor=white)](mailto:poddarananya0@gmail.com)
