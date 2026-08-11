function [x, t, u, C, is_stable, warning_msg] = wave_equation_solver(L, T, Nx, Nt, c, u0_func, v0_func)
% WAVE_EQUATION_SOLVER Solves 1D Wave Equation u_tt = c^2 * u_xx using Finite Difference
%
% Inputs:
%   L       - Domain length [0, L]
%   T       - Final time [0, T]
%   Nx      - Spatial grid intervals
%   Nt      - Temporal grid intervals
%   c       - Wave speed
%   u0_func - Initial displacement function handle u(x, 0)
%   v0_func - Initial velocity function handle u_t(x, 0)
%
% Outputs:
%   x           - Spatial grid vector
%   t           - Temporal grid vector
%   u           - Matrix of wave displacements (Nt+1 x Nx+1)
%   C           - Courant CFL number C = c * dt / dx
%   is_stable   - Boolean flag (C <= 1.0)
%   warning_msg - Stability string

    dx = L / Nx;
    dt = T / Nt;
    x = linspace(0, L, Nx + 1)';
    t = linspace(0, T, Nt + 1)';
    
    C = (c * dt) / dx;
    is_stable = (C <= 1.0);
    
    if ~is_stable
        warning_msg = sprintf('WARNING: CFL Courant number C = %.4f > 1.0! Unstable wave solution.', C);
    else
        warning_msg = sprintf('STABLE: Courant number C = %.4f <= 1.0.', C);
    end
    
    u = zeros(Nt + 1, Nx + 1);
    
    % Step 1: Initial Condition t = 0
    for i = 1:Nx+1
        u(1, i) = u0_func(x(i));
    end
    
    % Fixed Boundary Conditions at boundaries x = 0 and x = L
    u(:, 1) = 0;
    u(:, Nx+1) = 0;
    
    % Step 2: First Time Step t = dt (n = 2) using Taylor expansion with v0
    r2 = C^2;
    for i = 2:Nx
        u(2, i) = u(1, i) + dt * v0_func(x(i)) + 0.5 * r2 * (u(1, i+1) - 2*u(1, i) + u(1, i-1));
    end
    
    % Step 3: Main Finite Difference Time Stepping Loop
    for n = 2:Nt
        for i = 2:Nx
            u(n+1, i) = 2*(1 - r2)*u(n, i) + r2*(u(n, i+1) + u(n, i-1)) - u(n-1, i);
        end
    end
end
