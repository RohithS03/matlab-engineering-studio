function [x, t, u, r, is_stable, warning_msg] = heat_equation_ftcs(L, T, Nx, Nt, alpha, u0_func, bc_left, bc_right)
% HEAT_EQUATION_FTCS Solves 1D Heat Equation u_t = alpha * u_xx via FTCS Finite Differences
%
% Inputs:
%   L        - Length of rod [0, L]
%   T        - Maximum simulation time [0, T]
%   Nx       - Number of spatial grid intervals
%   Nt       - Number of temporal grid intervals
%   alpha    - Thermal diffusivity coefficient
%   u0_func  - Initial condition function handle u(x, 0)
%   bc_left  - Left boundary condition u(0, t)
%   bc_right - Right boundary condition u(L, t)
%
% Outputs:
%   x           - Spatial grid vector
%   t           - Temporal grid vector
%   u           - Matrix of temperatures (Nt+1 x Nx+1)
%   r           - Numerical stability parameter r = alpha * dt / dx^2
%   is_stable   - Boolean flag indicating if r <= 0.5
%   warning_msg - Stability warning string

    dx = L / Nx;
    dt = T / Nt;
    x = linspace(0, L, Nx + 1)';
    t = linspace(0, T, Nt + 1)';
    
    r = (alpha * dt) / (dx^2);
    is_stable = (r <= 0.5);
    
    if ~is_stable
        warning_msg = sprintf('WARNING: Numerical stability parameter r = %.4f > 0.5! Solution may oscillate or diverge.', r);
    else
        warning_msg = sprintf('STABLE: Numerical stability parameter r = %.4f <= 0.5.', r);
    end
    
    u = zeros(Nt + 1, Nx + 1);
    
    % Set Initial Condition
    for i = 1:Nx+1
        u(1, i) = u0_func(x(i));
    end
    
    % Set Boundary Conditions
    u(:, 1) = bc_left;
    u(:, Nx+1) = bc_right;
    
    % Time Stepping FTCS Loop
    for n = 1:Nt
        for i = 2:Nx
            u(n+1, i) = u(n, i) + r * (u(n, i+1) - 2*u(n, i) + u(n, i-1));
        end
    end
end
