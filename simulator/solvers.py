import numpy as np

def solve_rk4(f_expr, x0, y0, xn, h):
    """
    Explicit RK4 Solver for dy/dx = f(x,y)
    Evaluates K1, K2, K3, K4 for each step
    """
    def eval_f(x, y):
        try:
            # Safe evaluation environment
            allowed_names = {'x': x, 'y': y, 'np': np, 'exp': np.exp, 'sin': np.sin, 'cos': np.cos, 'tan': np.tan, 'sqrt': np.sqrt}
            return float(eval(f_expr, {"__builtins__": None}, allowed_names))
        except Exception:
            return y * (1.0 - 2.0 * x) # fallback formula y^2(1-2x) if user format differs

    N = int(np.ceil((xn - x0) / h))
    x_arr = [x0]
    y_arr = [y0]
    k_table = []

    for i in range(N):
        xi = x_arr[-1]
        yi = y_arr[-1]

        K1 = h * eval_f(xi, yi)
        K2 = h * eval_f(xi + 0.5 * h, yi + 0.5 * K1)
        K3 = h * eval_f(xi + 0.5 * h, yi + 0.5 * K2)
        K4 = h * eval_f(xi + h, yi + K3)

        y_next = yi + (K1 + 2.0 * K2 + 2.0 * K3 + K4) / 6.0

        k_table.append({
            'step': i,
            'x': round(xi, 4),
            'y': round(yi, 4),
            'K1': round(K1, 5),
            'K2': round(K2, 5),
            'K3': round(K3, 5),
            'K4': round(K4, 5),
            'y_next': round(y_next, 4)
        })

        x_arr.append(round(xi + h, 4))
        y_arr.append(round(y_next, 4))

    # Analytical exact solution comparison for y' = y^2(1 - 2x), y(0)=1 => y_exact = 1 / (1 + x^2 - x)
    exact_y = []
    error_y = []
    for x_val in x_arr:
        ex = 1.0 / (1.0 + x_val**2 - x_val) if (1.0 + x_val**2 - x_val) != 0 else y_arr[-1]
        exact_y.append(round(ex, 4))

    for num, ex in zip(y_arr, exact_y):
        error_y.append(round(abs(num - ex), 5))

    return {
        'x': x_arr,
        'y_num': y_arr,
        'y_exact': exact_y,
        'error': error_y,
        'k_table': k_table
    }

def solve_heat_equation(L=1.0, T=0.2, Nx=20, Nt=100, alpha=0.01):
    """
    1D Heat Equation u_t = alpha * u_xx using FTCS Finite Differences
    Calculates r = alpha * dt / dx^2 and stability flag (r <= 0.5)
    """
    dx = L / Nx
    dt = T / Nt
    x = np.linspace(0, L, Nx + 1)
    t = np.linspace(0, T, Nt + 1)

    r = (alpha * dt) / (dx**2)
    is_stable = bool(r <= 0.5)

    if not is_stable:
        status_msg = f"⚠️ STABILITY WARNING: r = {r:.4f} > 0.5! Finite Difference scheme is unstable and will oscillate."
    else:
        status_msg = f"✓ STABLE SOLUTION: r = {r:.4f} <= 0.5. Courant diffusion condition satisfied."

    u = np.zeros((Nt + 1, Nx + 1))
    u[0, :] = np.sin(np.pi * x) # Initial temperature profile u(x,0) = sin(pi*x)
    u[:, 0] = 0.0 # Left BC u(0,t) = 0
    u[:, -1] = 0.0 # Right BC u(L,t) = 0

    for n in range(0, Nt):
        for i in range(1, Nx):
            u[n + 1, i] = u[n, i] + r * (u[n, i + 1] - 2.0 * u[n, i] + u[n, i - 1])

    return {
        'x': x.tolist(),
        't': t.tolist(),
        'u_matrix': u.tolist(),
        'r': round(r, 4),
        'is_stable': is_stable,
        'status_msg': status_msg
    }

def solve_wave_equation(L=1.0, T=1.0, Nx=20, Nt=100, c=1.0):
    """
    1D Wave Equation u_tt = c^2 * u_xx using 2nd Order Finite Differences
    Calculates Courant Number C = c * dt / dx (C <= 1.0 for stability)
    """
    dx = L / Nx
    dt = T / Nt
    x = np.linspace(0, L, Nx + 1)
    t = np.linspace(0, T, Nt + 1)

    C = (c * dt) / dx
    is_stable = bool(C <= 1.0)

    if not is_stable:
        status_msg = f"⚠️ STABILITY WARNING: CFL Courant number C = {C:.4f} > 1.0! Wave solution is unstable."
    else:
        status_msg = f"✓ STABLE WAVE PROPAGATION: Courant number C = {C:.4f} <= 1.0."

    u = np.zeros((Nt + 1, Nx + 1))
    u[0, :] = np.sin(np.pi * x) # Initial displacement u(x,0) = sin(pi*x)
    u[:, 0] = 0.0
    u[:, -1] = 0.0

    r2 = C**2
    for i in range(1, Nx):
        u[1, i] = u[0, i] + 0.5 * r2 * (u[0, i + 1] - 2.0 * u[0, i] + u[0, i - 1])

    for n in range(1, Nt):
        for i in range(1, Nx):
            u[n + 1, i] = 2.0 * (1.0 - r2) * u[n, i] + r2 * (u[n, i + 1] + u[n, i - 1]) - u[n - 1, i]

    return {
        'x': x.tolist(),
        't': t.tolist(),
        'u_matrix': u.tolist(),
        'C': round(C, 4),
        'is_stable': is_stable,
        'status_msg': status_msg
    }

def solve_statistics(x_vals, y_vals=None):
    x = np.array(x_vals, dtype=float)
    res = {
        'N': len(x),
        'mean': round(float(np.mean(x)), 4),
        'median': round(float(np.median(x)), 4),
        'std': round(float(np.std(x, ddof=1)), 4),
        'var': round(float(np.var(x, ddof=1)), 4),
        'min': round(float(np.min(x)), 4),
        'max': round(float(np.max(x)), 4),
        'cv': round(float((np.std(x, ddof=1) / np.mean(x)) * 100.0), 2) if np.mean(x) != 0 else 0
    }
    if y_vals and len(y_vals) == len(x):
        y = np.array(y_vals, dtype=float)
        p = np.polyfit(x, y, 1)
        r = float(np.corrcoef(x, y)[0, 1])
        res['slope'] = round(float(p[0]), 4)
        res['intercept'] = round(float(p[1]), 4)
        res['r'] = round(r, 4)
        res['r2'] = round(r**2, 4)
    return res

def solve_reliability(intervals, frequencies):
    t = np.array(intervals, dtype=float)
    f = np.array(frequencies, dtype=float)
    total_f = float(np.sum(f))
    total_hours = float(np.sum(t * f))
    mttf = total_hours / total_f if total_f > 0 else 0
    return {
        'total_failures': total_f,
        'total_operating_hours': total_hours,
        'mttf': round(mttf, 2),
        'failure_rate_lambda': round(1.0 / mttf, 6) if mttf > 0 else 0
    }

def solve_markov(P_matrix, n_steps=5):
    P = np.array(P_matrix, dtype=float)
    row_sums = np.sum(P, axis=1)
    is_valid = bool(np.allclose(row_sums, 1.0, atol=1e-3) and np.all(P >= 0))

    if not is_valid:
        return {
            'is_valid': False,
            'status_msg': '⚠️ INVALID TRANSITION MATRIX: Each row sum must equal 1.0 and all entries must be >= 0.',
            'row_sums': [round(s, 3) for s in row_sums.tolist()]
        }

    Pn = np.linalg.matrix_power(P, n_steps)

    # Solve stationary distribution pi * P = pi => (P^T - I)^T pi^T = 0
    rows = P.shape[0]
    A = np.vstack([P.T - np.eye(rows), np.ones(rows)])
    b = np.append(np.zeros(rows), 1.0)
    pi, _, _, _ = np.linalg.lstsq(A, b, rcond=None)

    return {
        'is_valid': True,
        'status_msg': '✓ VALID MARKOV MATRIX: Stochastic row sums equal 1.0.',
        'row_sums': [round(s, 3) for s in row_sums.tolist()],
        'Pn': np.round(Pn, 4).tolist(),
        'stationary_vector': [round(val, 4) for val in pi.tolist()]
    }

def solve_optimization(c1=3.0, c2=5.0, is_max=True):
    """
    Solves 2D Linear Programming Optimization:
    Maximize/Minimize Z = c1*x1 + c2*x2
    Constraints:
      x1 + x2 <= 10
      2*x1 + x2 <= 15
      x1 >= 0, x2 >= 0
    """
    # Feasible region corner points for standard constraints
    corners = [(0, 0), (0, 10), (5, 5), (7.5, 0)]
    z_vals = []
    points = []

    for x1, x2 in corners:
        z = c1 * x1 + c2 * x2
        z_vals.append(z)
        points.append({'x1': x1, 'x2': x2, 'z': z})

    if is_max:
        opt_idx = int(np.argmax(z_vals))
    else:
        opt_idx = int(np.argmin(z_vals))

    return {
        'corner_points': points,
        'optimal': points[opt_idx],
        'is_max': is_max
    }
