from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from solvers import (
    solve_rk4,
    solve_heat_equation,
    solve_wave_equation,
    solve_statistics,
    solve_reliability,
    solve_markov,
    solve_optimization
)

app = Flask(__name__, static_folder='static')
CORS(app)

VIVA_BANK = [
    {
        "id": 1,
        "module": "Fourier & Z-Transforms",
        "question": "What is the physical significance of the Fourier Transform?",
        "answer": "The Fourier Transform decomposes a time-domain continuous signal into its continuous constituent frequency spectrum components."
    },
    {
        "id": 2,
        "module": "Numerical ODE Solver",
        "question": "Why is the 4th-Order Runge-Kutta (RK4) method preferred over Euler's method?",
        "answer": "Euler's method has a local truncation error of O(h^2) and global error of O(h). RK4 evaluates four slope estimates (K1, K2, K3, K4) per step, achieving a local error of O(h^5) and global error of O(h^4), yielding dramatically higher numerical accuracy."
    },
    {
        "id": 3,
        "module": "PDE Simulation",
        "question": "What is the stability requirement for the 1D Heat Equation FTCS Finite-Difference scheme?",
        "answer": "The dimensionless stability parameter r = (alpha * dt) / (dx^2) MUST satisfy r <= 0.5. If r > 0.5, errors amplify exponentially and the numerical solution diverges."
    },
    {
        "id": 4,
        "module": "Markov Chains",
        "question": "What defines a valid stochastic transition matrix in a Markov chain?",
        "answer": "A square matrix P where every entry P_ij >= 0 represents state transition probability, and every row sum sum_j(P_ij) = 1.0."
    },
    {
        "id": 5,
        "module": "Optimization",
        "question": "What is the Fundamental Theorem of Linear Programming?",
        "answer": "If a linear programming problem has a finite optimal solution over a convex feasible region, that optimal solution occurs at least at one of the corner point vertices."
    }
]

EXPERIMENTS_REGISTRY = [
    {"id": 1, "module": "Mathematical Analysis", "name": "Complex Function & Cauchy-Riemann Analysis", "difficulty": "Intermediate"},
    {"id": 2, "module": "Transform Analysis", "name": "Fourier & Inverse Fourier Spectrum", "difficulty": "Intermediate"},
    {"id": 3, "module": "Transform Analysis", "name": "Z-Transform & Pole-Zero Analysis", "difficulty": "Intermediate"},
    {"id": 4, "module": "Numerical ODE Solver", "name": "RK4 First-Order Initial Value Problem", "difficulty": "Advanced"},
    {"id": 5, "module": "PDE Simulation", "name": "1D Thermal Heat Equation (FTCS)", "difficulty": "Advanced"},
    {"id": 6, "module": "PDE Simulation", "name": "1D Elastic Wave Equation (CFL)", "difficulty": "Advanced"},
    {"id": 7, "module": "Statistical Analysis", "name": "Descriptive Statistics & Linear Regression", "difficulty": "Beginner"},
    {"id": 8, "module": "Reliability Analysis", "name": "MTTF Component Failure Analysis", "difficulty": "Intermediate"},
    {"id": 9, "module": "Markov Chains", "name": "State Transitions & Stationary Probability", "difficulty": "Advanced"},
    {"id": 10, "module": "Optimization", "name": "Linear Programming Feasible Region", "difficulty": "Advanced"}
]

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

@app.route('/<path:path>')
def static_files(path):
    return send_from_directory('static', path)

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({
        'status': 'online',
        'platform': 'MATLAB Engineering Mathematics & Simulation Studio',
        'version': '1.0.0'
    })

@app.route('/api/experiments', methods=['GET'])
def get_experiments():
    return jsonify({'total': len(EXPERIMENTS_REGISTRY), 'experiments': EXPERIMENTS_REGISTRY})

@app.route('/api/compute/rk4', methods=['POST'])
def compute_rk4():
    data = request.json or {}
    f_expr = data.get('f_expr', 'y * (1 - 2*x)')
    x0 = float(data.get('x0', 0.0))
    y0 = float(data.get('y0', 1.0))
    xn = float(data.get('xn', 1.0))
    h = float(data.get('h', 0.1))

    res = solve_rk4(f_expr, x0, y0, xn, h)
    return jsonify(res)

@app.route('/api/compute/heat', methods=['POST'])
def compute_heat():
    data = request.json or {}
    L = float(data.get('L', 1.0))
    T = float(data.get('T', 0.2))
    Nx = int(data.get('Nx', 20))
    Nt = int(data.get('Nt', 100))
    alpha = float(data.get('alpha', 0.01))

    res = solve_heat_equation(L, T, Nx, Nt, alpha)
    return jsonify(res)

@app.route('/api/compute/wave', methods=['POST'])
def compute_wave():
    data = request.json or {}
    L = float(data.get('L', 1.0))
    T = float(data.get('T', 1.0))
    Nx = int(data.get('Nx', 20))
    Nt = int(data.get('Nt', 100))
    c = float(data.get('c', 1.0))

    res = solve_wave_equation(L, T, Nx, Nt, c)
    return jsonify(res)

@app.route('/api/compute/statistics', methods=['POST'])
def compute_stats():
    data = request.json or {}
    x = data.get('x', [12, 15, 18, 22, 25, 29, 31, 35, 38, 42])
    y = data.get('y', [30, 35, 42, 50, 58, 64, 70, 78, 85, 92])

    res = solve_statistics(x, y)
    return jsonify(res)

@app.route('/api/compute/reliability', methods=['POST'])
def compute_reliability():
    data = request.json or {}
    intervals = data.get('intervals', [100, 300, 500, 700, 900])
    frequencies = data.get('frequencies', [10, 25, 40, 15, 10])

    res = solve_reliability(intervals, frequencies)
    return jsonify(res)

@app.route('/api/compute/markov', methods=['POST'])
def compute_markov():
    data = request.json or {}
    P = data.get('P', [[0.7, 0.3], [0.4, 0.6]])
    n_steps = int(data.get('n_steps', 5))

    res = solve_markov(P, n_steps)
    return jsonify(res)

@app.route('/api/compute/optimization', methods=['POST'])
def compute_optimization():
    data = request.json or {}
    c1 = float(data.get('c1', 3.0))
    c2 = float(data.get('c2', 5.0))
    is_max = bool(data.get('is_max', True))

    res = solve_optimization(c1, c2, is_max=is_max)
    return jsonify(res)

@app.route('/api/viva/questions', methods=['GET'])
def get_viva():
    return jsonify({'total': len(VIVA_BANK), 'questions': VIVA_BANK})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5001))
    app.run(host='0.0.0.0', port=port, debug=True)
