import numpy as np
import matplotlib.pyplot as plt

def analytical_Solution(t):
    return 1-np.exp(-t)



t=np.arange(0,10,0.01)
x = analytical_Solution(t)
print(f'x[1] = {x[1]}')
print(f'x[2] = {x[2]}')
print(f'x[5] = {x[5]}')
print(f'x[10] = {x[10]}')

plt.plot(t, x, color ="red", label = "x(t)")
plt.xlabel("temps (s)")
plt.ylabel("x(t)")
plt.title("Courbe Analytique x(t)")
plt.legend()
plt.grid()
plt.show()
