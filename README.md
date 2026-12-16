# OpenFOAM13-CHT-HeatSink

Steady-state conjugate heat transfer (CHT) case of an air-cooled heat sink in the test section of a small
low-speed wind tunnel, solved with `foamMultiRun` and the k-ω SST turbulence model in OpenFOAM v13.

The case was used to compare topology-optimized and conventional pin fin and plate fin heat sinks in:

> S. Djabraian, F. Teichmann, S. Müller, *Topology Optimization of Air-Cooled Heat Sinks: Design Strategies,
> Numerical Simulation, and Experimental Validation*, arXiv:2612.24937 (2026).
> [doi.org/10.48550/arXiv.2612.24937](https://doi.org/10.48550/arXiv.2612.24937)

## Case setup

| | |
|---|---|
| Domain | Rectangular channel, 300 × 50 × 40 mm (length × width × height), hydraulic diameter 44.4 mm |
| Heat sink | 50 × 50 × 3 mm base plate in the channel floor, 85–135 mm downstream of the inlet, fins up to 38 mm high |
| Regions | `fluid` (air) and `solid` (AlSi12 heat sink), coupled at the wetted surface |
| Fluid | Air at constant properties: ρ = 1.204 kg/m³, c<sub>p</sub> = 1005 J/(kg K), μ = 1.8 × 10⁻⁵ Pa s, Pr = 0.71 |
| Solid | ρ = 2650 kg/m³, c<sub>v</sub> = 880 J/(kg K), k = 130 W/(m K) |
| Turbulence | RANS, k-ω SST |
| Inlet | U = 3.7 m/s, T = 294.65 K, turbulence intensity 2 %, mixing length 3.11 mm (Re ≈ 11 000) |
| Outlet | p = 0 Pa |
| Walls | No-slip, adiabatic |
| Heat load | 25 W, uniform over the bottom face of the base plate |
| Convergence | Residuals below 10⁻⁴, or at most 3000 iterations |

## Requirements

- [OpenFOAM v13](https://openfoam.org) (openfoam.org version)
- Python 3, for `extractData.py`
- A Fluent mesh (`.msh`) with the cell zones `fluid` and `solid` and the patches below

| Region | Patch | Description |
|---|---|---|
| fluid | `inlet` | Channel inlet |
| fluid | `outlet` | Channel outlet |
| fluid | `wall-channel` | Channel walls |
| solid | `heater` | Bottom face of the base plate |
| solid | `wall-hsside` | Side faces of the base plate |

The fluid–solid interface patches `fluid_to_solid` and `solid_to_fluid` are created by `splitMeshRegions`.

## Mesh

The fine meshes of all 14 heat sinks of the paper are available on Zenodo:
[doi.org/10.5281/zenodo.24110990](https://doi.org/10.5281/zenodo.24110990).
Decompress a mesh with `xz -d <design>.msh.xz`, e.g. `xz -d RF-4.msh.xz`, before running the case.

## Running the case

```sh
./Allrun RF-4.msh 16
```

The first argument is the path to the mesh, the second the number of cores (default 16). `Allrun` converts
the mesh, splits it into the two regions, runs `foamMultiRun` in parallel, and writes the results to
`results.csv`. `./Allclean` resets the case.

## Results

`results.csv` contains:

| Column | Description |
|---|---|
| `iterations` | Number of iterations run |
| `T_in`, `T_out` | Area-averaged temperature at the inlet and the outlet (K) |
| `T_heater` | Area-averaged temperature of the heated face (K) |
| `R_hs` | Thermal resistance, (T_heater − T_in) / 25 W (K/W) |
| `dp` | Pressure drop between inlet and outlet (Pa) |
| `Q_wall` | Heat transferred to the air through the interface (W), should equal 25 W |

For the RF-4 fine mesh, the case reaches the convergence criterion after 1633 iterations, with
R_hs = 1.477 K/W and Δp = 9.29 Pa.

## Citation

If you use this case or the mesh, please cite the paper above. GitHub's **Cite this repository** button
gives the reference of the paper in APA and BibTeX format.

## License

The case files are licensed under the [MIT License](LICENSE).
