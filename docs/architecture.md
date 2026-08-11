# System Architecture: MATLAB Engineering Mathematics & Simulation Studio

This document outlines the architecture of the **MATLAB Engineering Mathematics & Simulation Studio** platform.

---

## Dual Architecture Overview

```
+-------------------------------------------------------------+
|                 Native MATLAB Desktop App                   |
|   (app/EngineeringStudio.m, algorithms/*.m, tests/*.m)   |
+------------------------------+------------------------------+
                               |
                               v
+-------------------------------------------------------------+
|                 Interactive Web Simulator                   |
|   - Flask REST API Backend (simulator/server.py)             |
|   - Numerical Solvers (simulator/solvers.py)                |
|   - Responsive UI (simulator/static/app.js & Plotly 3D)      |
+-------------------------------------------------------------+
```

---

## Algorithms Package (`algorithms/`)

1. [`complex_analysis.m`](file:///d:/R%20O%20H%20I%20T%20H/GitHub_Repos/matlab-engineering-studio/algorithms/complex_analysis.m): Cauchy-Riemann condition checker & residue calculator.
2. [`transforms.m`](file:///d:/R%20O%20H%20I%20T%20H/GitHub_Repos/matlab-engineering-studio/algorithms/transforms.m): Fourier & Z-transform calculator.
3. [`rk4_solver.m`](file:///d:/R%20O%20H%20I%20T%20H/GitHub_Repos/matlab-engineering-studio/algorithms/rk4_solver.m): Explicit RK4 IVP solver with $K_1-K_4$ breakdown.
4. [`heat_equation_ftcs.m`](file:///d:/R%20O%20H%20I%20T%20H/GitHub_Repos/matlab-engineering-studio/algorithms/heat_equation_ftcs.m): 1D Heat equation solver with $r \le 0.5$ stability check.
5. [`wave_equation_solver.m`](file:///d:/R%20O%20H%20I%20T%20H/GitHub_Repos/matlab-engineering-studio/algorithms/wave_equation_solver.m): 1D Wave equation solver with CFL Courant condition.
6. [`statistics_analysis.m`](file:///d:/R%20O%20H%20I%20T%20H/GitHub_Repos/matlab-engineering-studio/algorithms/statistics_analysis.m): Descriptive statistics & linear regression.
7. [`reliability_mttf.m`](file:///d:/R%20O%20H%20I%20T%20H/GitHub_Repos/matlab-engineering-studio/algorithms/reliability_mttf.m): MTTF reliability component calculator.
8. [`markov_chains.m`](file:///d:/R%20O%20H%20I%20T%20H/GitHub_Repos/matlab-engineering-studio/algorithms/markov_chains.m): Stochastic transition matrix validator & stationary vector solver.
9. [`linear_optimization.m`](file:///d:/R%20O%20H%20I%20T%20H/GitHub_Repos/matlab-engineering-studio/algorithms/linear_optimization.m): 2D Linear Programming feasible region solver.
