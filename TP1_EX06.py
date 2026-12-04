import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

def System(t, x):
    dxdt = -x + 1
    return dxdt

t=np.arange(0,10,0.01)
solution1 = solve_ivp(System, [0, 10], [0], t_eval = t)
solution2 = solve_ivp(System, [0, 10], [2], t_eval = t)
x_0 = solution1.y[0]
x_2 = solution2.y[0]
e = x_0 - x_2
plt.plot(t, x_0, color ="red", label = "x(0) = 0")
plt.plot(t, x_2, "b", label = "x(0) = 2")
plt.plot(t, np.abs(e), "g", label = "Erreur x")
plt.xlabel("temps (s)")
plt.ylabel("x(t)")
plt.title("Courbe x(0) = 0 et x(0) = 2")
plt.legend()
plt.grid()
plt.show()
