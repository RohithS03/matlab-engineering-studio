function [x, y, k_table, error_arr] = rk4_solver(f_handle, exact_handle, x0, y0, xn, h)
% RK4_SOLVER Solves First-Order IVP y' = f(x,y) using explicit RK4 method
%
% Inputs:
%   f_handle     - Function handle @(x,y)
%   exact_handle - Function handle for exact analytical solution @(x) (or [])
%   x0, y0       - Initial condition y(x0) = y0
%   xn           - Final value of x
%   h            - Step size
%
% Outputs:
%   x            - Vector of x grid points
%   y            - Vector of numerical y solutions
%   k_table      - Matrix containing per-step [i, x_i, y_i, K1, K2, K3, K4, y_next]
%   error_arr    - Absolute error vs exact solution (if exact_handle provided)

    N = ceil((xn - x0) / h);
    x = zeros(N + 1, 1);
    y = zeros(N + 1, 1);
    k_table = zeros(N, 8);
    
    x(1) = x0;
    y(1) = y0;
    
    for i = 1:N
        xi = x(i);
        yi = y(i);
        
        K1 = h * f_handle(xi, yi);
        K2 = h * f_handle(xi + h/2, yi + K1/2);
        K3 = h * f_handle(xi + h/2, yi + K2/2);
        K4 = h * f_handle(xi + h, yi + K3);
        
        y_next = yi + (K1 + 2*K2 + 2*K3 + K4) / 6;
        
        k_table(i, :) = [i-1, xi, yi, K1, K2, K3, K4, y_next];
        
        x(i+1) = xi + h;
        y(i+1) = y_next;
    end
    
    if ~isempty(exact_handle)
        y_exact = arrayfun(exact_handle, x);
        error_arr = abs(y - y_exact);
    else
        error_arr = [];
    end
end
