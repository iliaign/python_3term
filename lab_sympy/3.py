import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

x = sp.Symbol('x')
y = sp.Function('y')


diffeq = sp.Eq(y(x).diff(x), -2 * y(x))
ics = {y(0): sp.sqrt(2)}


sol_sympy = sp.dsolve(diffeq, y(x), ics=ics)
print(f"Символьное решение (SymPy): {sol_sympy}")

y_sympy_func = sp.lambdify(x, sol_sympy.rhs, 'numpy')

def ode_system(x, y):
    return -2 * y

x_span = (0, 10)
y0 = [np.sqrt(2)] 

sol_scipy = solve_ivp(ode_system, x_span, y0, t_eval=np.linspace(0, 10, 100))

x_vals = np.linspace(0, 10, 200)
y_vals_sympy = y_sympy_func(x_vals)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

ax1.plot(x_vals, y_vals_sympy, label='SymPy (точное)', color='blue', linewidth=2)
ax1.plot(sol_scipy.t, sol_scipy.y[0], '--', label='SciPy (численное)', color='red', linewidth=2)
ax1.set_title('Решения дифференциального уравнения')
ax1.set_xlabel('x')
ax1.set_ylabel('y(x)')
ax1.legend()
ax1.grid(True)
y_vals_scipy_interp = np.interp(x_vals, sol_scipy.t, sol_scipy.y[0])
diff = y_vals_sympy - y_vals_scipy_interp

ax2.plot(x_vals, diff, color='green')
ax2.set_title('Разность решений (SymPy - SciPy)')
ax2.set_xlabel('x')
ax2.set_ylabel('Ошибка')
ax2.grid(True)

plt.tight_layout()
plt.show()