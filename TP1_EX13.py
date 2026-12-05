import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

def U(t,b):
    return b

def System(t, x, a, b):
    dxdt = -a* x + U(t,b)
    return dxdt

try:
    
    t=np.arange(0,10,0.01)


    a= int(input("Entrer la valeur de a\n"))
    b = int(input("Entrer la valeur de b\n"))

    solution = solve_ivp(lambda t,x:System(t,x,a,b),[0, 10], [0], t_eval = t)
    x = solution.y[0]
    u = np.array([U(ti, b) for ti in t])

    plt.plot(t, x,"b", label = 'Etat x(t)')
    plt.plot(t, u,"g", label = 'Entre u(t)')

    plt.xlabel("temps (s)")
    plt.ylabel("x(t)")
    plt.title("Comparaison entre Systeme A et Systeme B")
    plt.legend()
    plt.grid()
    plt.show()
except ValueError as e:
    print(e)
