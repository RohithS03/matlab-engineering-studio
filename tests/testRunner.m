function testRunner()
% TESTRUNNER Runs native MATLAB algorithm unit tests for Studio solvers

    fprintf('\n[Test Suite] Running MATLAB Engineering Studio Solver Tests...\n\n');
    passed = 0;
    total = 0;

    % Test 1: RK4 Solver
    total = total + 1;
    f = @(x,y) y;
    exact = @(x) exp(x);
    [x, y, k_table, err] = rk4_solver(f, exact, 0, 1, 1, 0.1);
    if abs(y(end) - exp(1)) < 1e-4
        fprintf('  [PASS] Test 1: RK4 Solver (exp(1) accuracy < 1e-4)\n');
        passed = passed + 1;
    else
        fprintf('  [FAIL] Test 1: RK4 Solver error too high\n');
    end

    % Test 2: Heat Equation FTCS Stability
    total = total + 1;
    [x_h, t_h, u_h, r_h, is_stable, msg] = heat_equation_ftcs(1, 0.1, 10, 100, 0.01, @(x) sin(pi*x), 0, 0);
    if is_stable
        fprintf('  [PASS] Test 2: Heat Equation FTCS (r = %.4f <= 0.5 Stable)\n', r_h);
        passed = passed + 1;
    else
        fprintf('  [FAIL] Test 2: Heat Equation FTCS\n');
    end

    % Test 3: Wave Equation CFL
    total = total + 1;
    [x_w, t_w, u_w, C_w, w_stable, w_msg] = wave_equation_solver(1, 0.5, 20, 100, 1.0, @(x) sin(pi*x), @(x) 0);
    if w_stable
        fprintf('  [PASS] Test 3: Wave Equation Solver (CFL C = %.4f <= 1.0 Stable)\n', C_w);
        passed = passed + 1;
    else
        fprintf('  [FAIL] Test 3: Wave Equation Solver\n');
    end

    % Test 4: Markov Chain Stationary Distribution
    total = total + 1;
    P = [0.7 0.3 ; 0.4 0.6];
    res_m = markov_chains(P, 5);
    if abs(sum(res_m.stationary_vector) - 1.0) < 1e-4
        fprintf('  [PASS] Test 4: Markov Stationary Vector (sum = 1.0)\n');
        passed = passed + 1;
    else
        fprintf('  [FAIL] Test 4: Markov Chain Solver\n');
    end

    % Test 5: Linear Optimization
    total = total + 1;
    c = [3, 5];
    A = [1 1 ; 2 1];
    b = [10 ; 15];
    res_lp = linear_optimization(c, A, b, true);
    if abs(res_lp.optimal_z - 50.0) < 1e-4
        fprintf('  [PASS] Test 5: Linear Programming Optimization (Max Z = 50.0)\n');
        passed = passed + 1;
    else
        fprintf('  [FAIL] Test 5: Linear Optimization\n');
    end

    fprintf('\n------------------------------------------------------------------------\n');
    fprintf('Test Summary: %d / %d Tests Passed Successfully!\n', passed, total);
    fprintf('------------------------------------------------------------------------\n');
end
