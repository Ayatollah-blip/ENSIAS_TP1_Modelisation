import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

def U(t):
    if (t>=2):
        return 1
    else:
        return 0

def System(t, x):
    dxdt = - x + U(t)
    return dxdt

t=np.arange(0,10,0.01)
u=np.zeros_like(t)
u[t>=2]= 1

solution = solve_ivp(System,[0, 10], [0], t_eval = t)
x = solution.y[0]

plt.plot(t, x,"b", label = 'x')
plt.plot(t, u,"g", label = 'x')

plt.xlabel("temps (s)")
plt.ylabel("x(t)")
plt.title("Courbe x(t) avec U echlon")
plt.legend()
plt.grid()
plt.show()
