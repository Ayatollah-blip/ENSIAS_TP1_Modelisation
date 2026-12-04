import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

def System(t, x, b):
    dxdt = - x + b
    return dxdt

t=np.arange(0,10,0.01)
bai = [0.5, 1, 2, 5]
for b in bai:
    solution = solve_ivp(System, [0, 10], [0], t_eval = t, args =(b,))
    x = solution.y[0]
    plt.plot(t, x, label = f'b = {b}')


plt.xlabel("temps (s)")
plt.ylabel("x(t)")
plt.title("Courbe x(t) avec diffrent valeur de b")
plt.legend()
plt.grid()
plt.show()
