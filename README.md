# FAULT-ANALYSIS-BY-ETAP-SOFTWARE
Objective : To calculate fault currents for symmetrical and unsymmetrical fault conditions

THEORY:
Abnormal behaviour conditions are caused in the system accidentally through insulation failure of equipment or flashover of lines initiated by a lightning stroke or through accidental faulty operation. The system must be protected against flow of heavy short circuit currents (which can cause permanent damage to major equipment) by disconnecting the faulty part of the system by means of circuit breakers operated by protective relaying. For proper choice of circuit breakers and protective relaying, we must estimate the magnitude of currents that would flow under short circuit conditions-this is the scope of fault analysis.
PROCEDURE:
1. File → New project → give file name (change unit system to metric).
2. Click on bus and drag to the file. Similarly draw required number of buses. Double click on bus & give the value of nominal voltage.
3. Click on transmission line. Draw required lines. Double click on transmission line, go to impedance (make it user defined). Give value of R, X & Y (if given) in +ve, –ve & zero sequence. Go to parameter → conductor library → make conductor type ACSR.
4. Click on generator and connect with desired bus. Go to rating, give the value of Active power in MW and power factor.
5. Click on load and connect with desired bus. Give the value of active power MW & reactive power MVAR.
6. For short circuit study select the faulted bus by right click on the bus, and select fault from popup menu as shown in figure.
7. Run short circuit analysis by click on Duty or in max, min for half cycle or 30 cycle fault.
8. Go to report manager and select the type of fault (LLL, LG, LL or LLG), to generate report according to the fault and analyse it.
OBSERVATION:
Three phase fault produces maximum current among all type of fault.
unsymmetrical faults reflect unbalanced currents in the system.
single line to ground fault is the most common type of fault in power system. Fault current values depend on system voltages and network impedance. ETAP software provides accurate and quick fault network calculation.
CONCLUSION: ETAP software offers a highly accurate and efficient platform for fault analysis, enabling precise short‑circuit current determination and optimal protection‑device coordination, thereby enhancing the overall safety and reliability of electrical networks.
