# Numerical Methods Specifications & Formulations

---

## 1. 4th-Order Runge-Kutta (RK4) Algorithm

Solving first-order initial-value problem:
$$\frac{dy}{dx} = f(x,y), \quad y(x_0) = y_0$$

Step equations:
$$K_1 = h \cdot f(x_n, y_n)$$
$$K_2 = h \cdot f\left(x_n + \frac{h}{2}, y_n + \frac{K_1}{2}\right)$$
$$K_3 = h \cdot f\left(x_n + \frac{h}{2}, y_n + \frac{K_2}{2}\right)$$
$$K_4 = h \cdot f(x_n + h, y_n + K_3)$$
$$y_{n+1} = y_n + \frac{1}{6}(K_1 + 2K_2 + 2K_3 + K_4)$$
$$x_{n+1} = x_n + h$$

---

## 2. 1D Heat Equation FTCS Discretization

Forward-Time Central-Space scheme for $u_t = \alpha u_{xx}$:
$$u_i^{n+1} = u_i^n + r (u_{i+1}^n - 2u_i^n + u_{i-1}^n)$$
where $r = \frac{\alpha \Delta t}{\Delta x^2} \le 0.5$.

---

## 3. 1D Wave Equation Discretization

Explicit 2nd-order scheme for $u_{tt} = c^2 u_{xx}$:
$$u_i^{n+1} = 2(1 - C^2) u_i^n + C^2 (u_{i+1}^n + u_{i-1}^n) - u_i^{n-1}$$
where $C = \frac{c \Delta t}{\Delta x} \le 1.0$.
