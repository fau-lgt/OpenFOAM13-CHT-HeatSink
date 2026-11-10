"""
Reads the converged values from postProcessing/ and writes results.csv.
Run from the case directory after the simulation: python3 extractData.py

R_hs = (T_heater - T_in) / Q, with the area-averaged temperatures of the heated face and the inlet.
"""
import glob

Q = 25.0   # heat load (W), as set in 0/solid/T


def last_line(pattern):
    lines = [l for l in open(glob.glob(pattern)[0]) if l.strip() and not l.startswith("#")]
    return lines[-1].split()


inlet = last_line("postProcessing/fluid/patchAverage_inlet*/0/surfaceFieldValue.dat")     # time T p
outlet = last_line("postProcessing/fluid/patchAverage_outlet*/0/surfaceFieldValue.dat")   # time T p
heater = last_line("postProcessing/solid/patchAverage_heater*/0/surfaceFieldValue.dat")   # time T
wall = [l.split() for l in open(glob.glob("postProcessing/fluid/wallHeatFlux*/0/wallHeatFlux.dat")[0])
        if "fluid_to_solid" in l][-1]                                                     # time patch min max Q q

T_in, T_heater = float(inlet[1]), float(heater[1])
row = {
    "iterations": inlet[0],
    "T_in": T_in,
    "T_out": float(outlet[1]),
    "T_heater": T_heater,
    "R_hs": (T_heater - T_in) / Q,
    "dp": float(inlet[2]) - float(outlet[2]),
    "Q_wall": float(wall[4]),     # heat transferred to the air, should equal Q
}

with open("results.csv", "w") as f:
    f.write(",".join(row) + "\n")
    f.write(",".join(str(v) for v in row.values()) + "\n")
print(open("results.csv").read())
