import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

def System(t, T, P_t, hA, T_ext, C):
    dTdt = (P_t - hA * ( T - T_ext))/C
    return dTdt

try:
    
    t=np.arange(0,500,0.01)


    C = 1000
    hA_1 = 10
    hA_2 = 100
    T_ext = 20
    P_t_1 = 100
    P_t_2 = 200
    T_0 = 20

    solution_1 = solve_ivp(lambda t,T:System(t, T, P_t_1, hA_1, T_ext, C),[0, 500], [T_0], t_eval = t)
    solution_3 = solve_ivp(lambda t,T:System(t, T, P_t_1, hA_2, T_ext, C),[0, 500], [T_0], t_eval = t)

    solution_2 = solve_ivp(lambda t,T:System(t, T, P_t_2, hA_1, T_ext, C),[0, 500], [T_0], t_eval = t)
    solution_4 = solve_ivp(lambda t,T:System(t, T, P_t_2, hA_2, T_ext, C),[0, 500], [T_0], t_eval = t)

    T_1 = solution_1.y[0]
    T_2 = solution_2.y[0]
    T_3 = solution_3.y[0]
    T_4 = solution_4.y[0]

    plt.plot(t, T_1,"b", label = 'Temperature T(t) avec P(T) = 100 et hA = 10')
    plt.plot(t, T_3,"r--", label = 'Temperature T(t) avec P(T) = 100 et hA = 100')

    plt.plot(t, T_2,"g", label = 'Temperature T(t) avec P(T) = 200 et hA = 10')
    plt.plot(t, T_4,"y--", label = 'Temperature T(t) avec P(T) = 200 et hA = 100')

    plt.xlabel("temps (s)")
    plt.ylabel("Temperature")
    plt.title("Réponse thermique à un échelon de puissance P = 100 W")
    plt.legend()
    plt.grid()
    plt.show()
except ValueError as e:
    print(e)
