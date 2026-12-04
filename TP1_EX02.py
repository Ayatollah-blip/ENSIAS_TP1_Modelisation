import numpy as np
import matplotlib.pyplot as plt

t=np.arange(0,10,0.01)
u = np.ones(len(t))
u2 = 2 * np.ones(len(t))
print(f'nombre de valeur : {len(t)}')
print(f'Premiere valeur : {t[0]}')
print(f'Derniere valuer : {t[-1]}')

plt.plot(t, u, color ="red", label = "u(t)=1")
plt.plot(t, u2,color="blue", label = "u(t)=2")
plt.xlabel("temps (s)")
plt.ylabel("u, u2")
plt.title("Courbe U(t) = 1 et u(t) = 2")
plt.legend()
plt.grid()
plt.show()
