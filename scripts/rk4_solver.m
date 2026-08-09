% Runge-Kutta 4th Order ODE Solver
function [t, y] = rk4_solver(f, tspan, y0, h)
    t = tspan(1):h:tspan(2);
    y = zeros(length(t), length(y0));
    y(1, :) = y0;
    
    for i = 1:(length(t) - 1)
        k1 = f(t(i), y(i, :));
        k2 = f(t(i) + 0.5*h, y(i, :) + 0.5*h*k1);
        k3 = f(t(i) + 0.5*h, y(i, :) + 0.5*h*k2);
        k4 = f(t(i) + h, y(i, :) + h*k3);
        y(i+1, :) = y(i, :) + (h/6)*(k1 + 2*k2 + 2*k3 + k4);
    end
end
