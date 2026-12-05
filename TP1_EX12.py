import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

def U(t):
    return 1

def System_A(t, x):
    dxdt = - x + U(t)
    return dxdt

def System_B(t, x,a):
    dxdt = -2 * x + U(t)
    return dxdt

t=np.arange(0,10,0.01)


solution_A = solve_ivp(System_A,[0, 10], [0], t_eval = t)
solution_B= solve_ivp(System_B,[0, 10], [0], t_eval = t, args=(1,))
x_A = solution_A.y[0]
x_B = solution_B.y[0]


plt.plot(t, x_A,"b", label = 'System A')
plt.plot(t, x_B,"g", label = 'System B')

plt.xlabel("temps (s)")
plt.ylabel("x(t)")
plt.title("Comparaison entre Systeme A et Systeme B")
plt.legend()
plt.grid()
plt.show()
