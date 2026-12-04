import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

def System(t, x):
    dxdt = -x + 1
    return dxdt
def Analytical_Solution(t):
    return 1 - np.exp(-t)

t=np.arange(0,10,0.01)
solution = solve_ivp(System, [0, 10], [0], t_eval = t)
x_num = solution.y[0]
x_analytic = Analytical_Solution(t)
e = x_analytic - x_num
plt.plot(t, x_num, color ="red", label = "x numerique")
plt.plot(t, x_analytic, "b--", label = "x analytique")
plt.plot(t, np.abs(e), "g", label = "Erreur x")
plt.xlabel("temps (s)")
plt.ylabel("x(t)")
plt.title("Courbe solution numerique et analytique x(t)")
plt.legend()
plt.grid()
plt.show()
