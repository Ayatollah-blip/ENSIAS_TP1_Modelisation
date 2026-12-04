import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

def U(t):
    return 1

def System(t, x,a):
    dxdt = - x**a + U(t)
    return dxdt

t=np.arange(0,10,0.01)


solution = solve_ivp(System,[0, 10], [0], t_eval = t, args=(3,))
solution_old = solve_ivp(System,[0, 10], [0], t_eval = t, args=(1,))
x = solution.y[0]
x_old = solution_old.y[0]

u = np.ones_like(t)
plt.plot(t, x,"b", label = 'x to the power 3')
plt.plot(t, x_old,"g", label = 'x to the power of 1')

plt.xlabel("temps (s)")
plt.ylabel("x(t)")
plt.title("Courbe x(t) to the power of 3 in comparaison to xto the power of 1")
plt.legend()
plt.grid()
plt.show()
