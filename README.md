# MATLAB Engineering Mathematics & Simulation Studio

> **Analyze. Compute. Simulate. Visualize. Understand.**

A complete, professional computational laboratory platform unifying engineering mathematics, numerical methods, PDE simulations, statistical analysis, and optimization into a single interactive studio.

---

## 13 Integrated Studio Modules

1. **Mathematical Analysis**: Cauchy-Riemann condition verification, harmonic functions, residues, and analyticity checks.
2. **Transform Analysis**: Symbolic & numerical Fourier, Inverse Fourier, Z-Transform, and Inverse Z-Transform.
3. **Numerical ODE Solver**: Explicit 4th-Order Runge-Kutta (RK4) solver displaying step-by-step $K_1, K_2, K_3, K_4$ values and absolute error comparison vs exact analytical solutions.
4. **PDE Simulation (Heat Equation)**: 1D Thermal dissipation using FTCS finite-difference scheme with explicit numerical stability check $r = \frac{\alpha \Delta t}{\Delta x^2} \le 0.5$.
5. **PDE Simulation (Wave Equation)**: 1D Wave equation solver with CFL Courant number verification $C = \frac{c \Delta t}{\Delta x} \le 1.0$.
6. **Statistical Analysis**: Descriptive stats (mean, std, variance, CV), Pearson correlation $R$, and linear regression line $y = ax + b$.
7. **Reliability Analysis**: Component Mean Time To Failure (MTTF) calculator $\text{MTTF} = \frac{\sum (t_i \cdot f_i)}{\sum f_i}$.
8. **Markov Chains**: Stochastic transition matrix validator ($\sum P_{ij} = 1.0$), $n$-step state transitions $P^n$, and stationary probability distribution solver $\pi P = \pi$.
9. **Optimization**: 2D Linear Programming feasible region polygon solver & corner point evaluation.
10. **Experiment Library**: Centralized registry of 10 curriculum lab experiments.
11. **Visualization & Results Center**: 2D/3D Plotly surface charts & time-series evolution.
12. **MATLAB Source Code Viewer**: Annotated source viewer explaining intermediate solver loops.
13. **Viva Mode**: Interactive university viva Q&A portal.

---

## Codebase Architecture

```
matlab-engineering-studio/
├── algorithms/                 # Production MATLAB .m solver functions
│   ├── complex_analysis.m
│   ├── transforms.m
│   ├── rk4_solver.m
│   ├── heat_equation_ftcs.m
│   ├── wave_equation_solver.m
│   ├── statistics_analysis.m
│   ├── reliability_mttf.m
│   ├── markov_chains.m
│   └── linear_optimization.m
├── app/                        # Main MATLAB GUI Launcher
│   └── EngineeringStudio.m
├── experiments/                # Central Experiment Registry
│   └── registry.m
├── tests/                      # MATLAB Automated Unit Test Suite
│   └── testRunner.m
├── simulator/                  # Interactive Web Simulator Studio
│   ├── server.py               # Flask REST API
│   ├── solvers.py              # NumPy numerical solvers
│   ├── tests/test_solvers.py   # Solver unit tests (7/7 PASSED)
│   └── static/                 # Web Studio Frontend UI
├── docs/                       # Comprehensive Architecture & Theory Markdown Guides
└── README.md
```

---

## How to Run

### Option 1: Native MATLAB Desktop (R2022b+)
1. Open MATLAB and set current folder to `d:/R O H I T H/GitHub_Repos/matlab-engineering-studio`.
2. Run `EngineeringStudio` in command window to initialize the studio.
3. Run `testRunner` to execute automated test suite.

### Option 2: Interactive Web Simulator Studio
1. Open terminal and run Python backend:
   ```bash
   cd simulator
   python -m pip install -r requirements.txt
   python server.py
   ```
2. Open browser at `http://127.0.0.1:5001`.

---

## Suggested Resume Project Description

**MATLAB Engineering Mathematics & Simulation Studio**
- Designed and engineered a 13-module computational laboratory studio in MATLAB and Python unifying numerical ODE/PDE solvers, transform analysis, statistical modelling, and linear optimization.
- Implemented explicit 4th-Order Runge-Kutta (RK4) solver displaying $K_1-K_4$ intermediate steps and error bounds, FTCS 1D heat equation solver with stability check $r \le 0.5$, and 1D wave equation with CFL condition.
- Developed stochastic Markov chain stationary vector solver ($\pi P = \pi$), MTTF reliability engine, and linear programming feasible polygon optimizer.
- Built a web simulation studio (Python Flask, Plotly.js, Tailwind CSS) providing live 3D surface visualizations and university Viva QA mode.

---

## Suggested GitHub Description

*A unified MATLAB computational laboratory studio and simulation platform for numerical methods, RK4 ODEs, FTCS heat/wave PDEs, transforms, statistics, Markov chains, and linear optimization.*
