import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

def U(t):
    return np.sin(t)

def System(t, x):
    dxdt = - x + U(t)
    return dxdt

t=np.arange(0,10,0.01)
omega = 1
u=np.sin(omega * t)


solution = solve_ivp(System,[0, 10], [0], t_eval = t)
x = solution.y[0]

plt.plot(t, x,"b", label = 'x')
plt.plot(t, u,"g", label = 'u')

plt.xlabel("temps (s)")
plt.ylabel("x(t)")
plt.title("Courbe x(t) avec U sinus")
plt.legend()
plt.grid()
plt.show()
