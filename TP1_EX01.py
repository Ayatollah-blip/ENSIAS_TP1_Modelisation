import numpy as np
import matplotlib.pyplot as plt

t=np.arange(0,10,0.01)

print(f'nombre de valeur : {len(t)}')
print(f'Premiere valeur : {t[0]}')
print(f'Derniere valuer : {t[-1]}')

plt.plot(t)
plt.xlabel("temps (s)")
plt.ylabel("t")
plt.title("Vecteur temps")
plt.grid()
plt.show()
