import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

def System(t, x, a):
    dxdt = -a * x + 1
    return dxdt

t=np.arange(0,10,0.01)
ai = [0.5, 1, 2, 5]
for a in ai:
    solution = solve_ivp(System, [0, 10], [0], t_eval = t, args =(a,))
    x = solution.y[0]
    plt.plot(t, x, label = f'a = {a}')


plt.xlabel("temps (s)")
plt.ylabel("x(t)")
plt.title("Courbe x(t) avec diffrent valeur de a")
plt.legend()
plt.grid()
plt.show()
